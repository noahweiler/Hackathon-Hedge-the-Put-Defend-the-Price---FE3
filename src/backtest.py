"""Phase 10 — historical backtest (brief item 4: does the model's distribution of X match reality?).

Contracts: for each fund, one contract starting on the first trading day of each month, from inception +
`burn_in_years` to the last start with N trading days of data before the cutoff. Each contract has I = 100 at its own
start, the same K and B, the fund's real closes and real distributions, and cash accruing daily at the historical
T-bill rate (DTB3, previous close's value) over calendar days. W = V_end / (growth of $1 cash), X = W - P.

The account simulator is reused unchanged: with r = 1 and u_t = sum_{j<=t} r_{j-1} (calendar days_j)/365, its
discount factor exp(-r u_t) is exactly 1 / (growth of $1 cash), so both of its forms (literal recursion and discounted)
apply to the historical rates (C7 is asserted per contract).

Variants (labels used in every table; provenance in backtest_provenance.csv):
  oos       GJR-t refit yearly on data up to 31 Dec of the year before the start (expanding window); strategies
            unhedged, delta-k, WW band (m tuned on the 2026 model: "in-sample in m").
  insample  full-sample GJR-t (data to the 2026 cutoff); adds the 2026 network.
  The `oos` variant also runs strategy ntb_network_oos2015 on contracts starting 2016 onwards: a network trained on
            the GJR model fitted to data up to 31 Dec 2015 only (vol filter as in `oos`).
For each contract and variant the model's own prediction of X (mean, SD) comes from `pred_paths` simulated paths
with that contract's parameters, giving standardised errors z = (X - E_hat[X]) / SD_hat(X).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .account import EXIT_NAMES, simulate_account
from .config import make_rng, project_path, tickers
from .data import load_clean
from .model import fit_fund, load_params, project_dividends, q_array, sigma_bar2
from .pricer import build_tables, lookup
from .simulate import generate_paths
from .strategies import DeltaK, Unhedged, WWBand
from .utils import save_table

ANN = np.sqrt(252.0)
OOS_TAG = "_oos2015"


# ----------------------------------------------------------------------------------------------
# Data helpers
# ----------------------------------------------------------------------------------------------
def load_rates(cfg: dict) -> pd.Series:
    d = pd.read_csv(project_path(cfg, "clean") / "DTB3.csv", index_col="date", parse_dates=True)
    return d["r_cc"].dropna()


def rate_on(rates: pd.Series, dates) -> np.ndarray:
    """T-bill rate known at each date's close (last DTB3 observation on or before the date)."""
    dates = pd.DatetimeIndex(dates)
    pos = rates.index.searchsorted(dates, side="right") - 1
    if (pos < 0).any():
        raise ValueError("no DTB3 observation on or before a requested date")
    return rates.to_numpy()[pos]


def gjr_filter(R: pd.Series, p: dict) -> pd.Series:
    """sigma_{d+1} known at close d, filtered with fixed GJR parameters through total returns R (decimal).

    eps_d = R_d - mu; sigma^2_{d+1} = omega + (alpha + theta 1{eps_d < 0}) eps_d^2 + beta sigma^2_d, started at the
    long-run variance (the start is forgotten at rate beta per day, i.e. within the burn-in).
    """
    e = (R.to_numpy() - p["mu"])
    s2 = np.empty(len(e) + 1)
    # start: long-run variance; for boundary fits (sigma_L infinite) the variance of the first 250 returns, which
    # precede every contract start (burn-in >= 3 years). The start is forgotten at rate beta per day either way.
    s2[0] = p["sigma2_L"] if not p.get("on_boundary") else float(np.var(e[:250]))
    om, al, th, be = p["omega"], p["alpha"], p["theta"], p["beta"]
    for i, x in enumerate(e):
        s2[i + 1] = om + (al + th * (x < 0.0)) * x * x + be * s2[i]
    return pd.Series(np.sqrt(s2[1:]), index=R.index)


def contract_starts(cfg: dict, df: pd.DataFrame) -> pd.DataFrame:
    idx, N = df.index, cfg["N"]
    first_ok = idx[0] + pd.DateOffset(years=cfg["backtest"]["burn_in_years"])
    firsts = pd.Series(idx, index=idx).groupby([idx.year, idx.month]).first()
    rows = []
    for d in firsts:
        if d < first_ok:
            continue
        p = idx.get_loc(d)
        if p + N > len(idx) - 1:
            continue
        rows.append({"start": d, "pos": int(p), "end": idx[p + N]})
    out = pd.DataFrame(rows)
    out["non_overlapping"] = out["start"].dt.month == 1  # one start per year (January)
    return out


def contract_calendar(df: pd.DataFrame, pos: int, N: int) -> pd.DataFrame:
    dates = df.index[pos: pos + N + 1]
    cd = np.diff(dates.values).astype("timedelta64[D]").astype(int)
    u = np.concatenate([[0.0], np.cumsum(cd) / 365.0])
    return pd.DataFrame({"t": np.arange(N + 1), "date": dates, "calendar_days": np.concatenate([[0], cd]), "u": u})


def contract_terms(cfg: dict, fund: str, df: pd.DataFrame, rates: pd.Series, pos: int, n_logI: int,
                   n_levels: int) -> dict:
    """Everything known at the start close: calendar, projected distributions, rate r_s, pricer table."""
    N = cfg["N"]
    cal = contract_calendar(df, pos, N)
    S0 = float(df["close"].iloc[pos])
    sched = project_dividends(df, cal["date"].iloc[0], cal, S0, cfg["model"]["dividend_lookback_years"], fund,
                              combine_duplicates=True)
    q = q_array(sched, N)
    u = cal["u"].to_numpy()
    r_s = float(rate_on(rates, [cal["date"].iloc[0]])[0])
    tab = build_tables(cfg, fund, np.diff(u), q, r=r_s, n_logI=n_logI, n_levels=n_levels)
    return {"cal": cal, "u": u, "du": np.diff(u), "q": q, "r_s": r_s, "tab": tab, "S0": S0, "sched": sched}


# ----------------------------------------------------------------------------------------------
# Out-of-sample network: trained on the model fitted to data up to oos_network_cutoff only
# ----------------------------------------------------------------------------------------------
def oos_template(cfg: dict, fund: str) -> tuple[dict, dict]:
    """Training world for the out-of-sample network: GJR-t fitted to data up to the cutoff (31 Dec 2015), a contract
    starting on the first trading day after it, rate and distribution projection as known at the cutoff."""
    bc = cfg["backtest"]
    cut = pd.Timestamp(bc["oos_network_cutoff"])
    df = load_clean(cfg, fund)
    _, p = fit_fund(cfg, fund, end=cut)
    pos = int(df.index.searchsorted(pd.Timestamp(bc["oos_network_first_start"])))
    cal = contract_calendar(df, pos, cfg["N"])
    S0 = float(df["close"].loc[:cut].iloc[-1])
    sched = project_dividends(df.loc[:cut], cut, cal, S0, cfg["model"]["dividend_lookback_years"], fund,
                              combine_duplicates=True)
    q = q_array(sched, cfg["N"])
    u = cal["u"].to_numpy()
    r = float(rate_on(load_rates(cfg), [cut])[0])
    tab = build_tables(cfg, fund, np.diff(u), q, r=r)
    gen_kw = {"params": p, "tab": tab, "contract": (u, np.diff(u), q), "r": r}
    meta = {"data_last": str(cut.date()), "gjr_sample": f"{p['sample_first']}..{p['sample_last']}",
            "template_start": str(cal["date"].iloc[0].date()), "r": r, "sigma1": p["sigma1"],
            "sigma_L": float(np.sqrt(p["sigma2_L"])), "n_distributions": int((q > 0).sum())}
    return gen_kw, meta


def train_oos_network(cfg: dict, fund: str) -> dict:
    from . import network as Nw

    gen_kw, meta = oos_template(cfg, fund)
    print(f"  {fund} OOS network world: {meta}", flush=True)
    return Nw.train(cfg, fund, tag=OOS_TAG, gen_kw=gen_kw, meta=meta)


# ----------------------------------------------------------------------------------------------
# Per-contract evaluation
# ----------------------------------------------------------------------------------------------
def usable_params(p: dict) -> dict:
    """Short-sample refits can sit on the stationarity boundary (|phi - 1| < 1e-6, e.g. GLD 2007-2012), where
    sigma_L^2 = omega / (1 - phi) is infinite. There phi is set to 1 - 1e-9 for sigma_bar only, and `sigma_bar2`
    evaluates its phi -> 1 limit, sigma_{t+1}^2 + omega (n-1)/2, stably. Path dynamics keep the fitted alpha, theta,
    beta."""
    q = dict(p)
    q["on_boundary"] = bool(abs(1.0 - p["phi"]) < 1e-6)
    if q["on_boundary"]:
        q["phi"] = 1.0 - 1e-9
    q["sigma2_L"] = q["omega"] / (1.0 - q["phi"])
    return q


def realised_path(df: pd.DataFrame, rates: pd.Series, pos: int, N: int) -> dict:
    """Real closes and distributions scaled to I_0 = 100; effective time u_t = cumulative realised T-bill accrual."""
    sl = slice(pos, pos + N + 1)
    close = df["close"].iloc[sl].to_numpy()
    dates = df.index[sl]
    I = 100.0 * close / close[0]
    delta = 100.0 * df["dividend"].iloc[sl].to_numpy() / close[0]
    delta[0] = 0.0  # a distribution on the start date belongs to the previous holder of the fund
    cd = np.diff(dates.values).astype("timedelta64[D]").astype(int)
    r_prev = rate_on(rates, dates[:-1])  # rate known at close t-1 applies over (t-1, t]
    A = np.concatenate([[0.0], np.cumsum(r_prev * cd / 365.0)])
    return {"I": I, "delta": delta, "A": A, "dates": dates}


def hedge_inputs(sig_series: pd.Series, dates, p: dict, N: int) -> tuple[np.ndarray, np.ndarray]:
    """sigma_{t+1} known at close t (filtered with p) and sigma_bar_t over the remaining N - t steps."""
    sig = sig_series.reindex(dates).to_numpy()
    if np.isnan(sig).any():
        raise ValueError("vol filter missing on a contract date")
    n_left = (N - np.arange(N + 1)).astype(float)
    sbar = np.sqrt(sigma_bar2(sig ** 2, n_left, p["phi"], p["sigma2_L"]))
    return sig, sbar


def hist_paths(real: dict, terms: dict, sig: np.ndarray, sbar: np.ndarray, K: float) -> dict:
    tab = terms["tab"]
    n1 = len(real["I"])
    D = np.zeros(n1, dtype=np.float32)
    G = np.zeros(n1, dtype=np.float32)
    bd = np.zeros(n1)
    for t in range(n1 - 1):
        d_, g_, b_ = lookup(tab, t, real["I"][t:t + 1], sbar[t:t + 1])
        D[t], G[t], bd[t] = d_[0], g_[0], b_[0]
    bd[-1] = K
    A = real["A"]
    return {"I": real["I"][None, :], "delta": real["delta"][None, :], "u": A, "du": np.diff(A), "r": 1.0,
            "B": float(tab["B"]), "K": K, "Delta": D[None, :], "Gamma": G[None, :],
            "sig": sig[None, :].astype(np.float32), "sbar": sbar[None, :].astype(np.float32), "bound": bd[None, :]}


def strategies_for(cfg: dict, fund: str) -> dict:
    from .evaluate import chosen_m
    from .network import NTBPolicy

    c, gam = cfg["c"], cfg["gamma"]
    base = [Unhedged()] + [DeltaK(k) for k in cfg["delta_k"]] + [WWBand(chosen_m(cfg, fund), c, gam)]
    return {"base": base, "net": NTBPolicy(cfg, fund), "net_oos": NTBPolicy(cfg, fund, tag=OOS_TAG)}


def run_fund(cfg: dict, fund: str, max_contracts: int | None = None) -> dict:
    bc, N, K, c = cfg["backtest"], cfg["N"], float(cfg["K"]), cfg["c"]
    P = cfg["funds"][fund]["P"]
    df = load_clean(cfg, fund)
    rates = load_rates(cfg)
    R = df["total_return"].dropna()
    starts = contract_starts(cfg, df)
    if max_contracts:
        starts = starts.iloc[:: max(1, len(starts) // max_contracts)].head(max_contracts)
    pols = strategies_for(cfg, fund)
    oos_first = pd.Timestamp(bc["oos_network_first_start"])

    p_full = usable_params(load_params(cfg, fund))
    sig_full = gjr_filter(R, p_full)
    p_oos, sig_oos, prows = {}, {}, []
    for Y in sorted(set(starts["start"].dt.year)):
        _, p = fit_fund(cfg, fund, end=pd.Timestamp(f"{Y - 1}-12-31"))
        pu = usable_params(p)
        p_oos[Y], sig_oos[Y] = pu, gjr_filter(R, pu)
        prows.append({"fund": fund, "contract_year": Y, "data_first": p["sample_first"], "data_last": p["sample_last"],
                      "n_obs": p["n_obs"], "converged": p["converged"], "omega": p["omega"], "alpha": p["alpha"],
                      "theta": p["theta"], "beta": p["beta"], "nu": p["nu"], "phi": p["phi"],
                      "on_stationarity_boundary": pu["on_boundary"],
                      "sigma_L_ann": float(np.sqrt(pu["sigma2_L"]) * ANN) if not pu["on_boundary"] else np.nan})
    rng = make_rng(cfg, "seed_backtest")
    rows = []
    for k, st in enumerate(starts.itertuples(index=False)):
        terms = contract_terms(cfg, fund, df, rates, st.pos, bc["pricer_n_logI"], bc["pricer_n_vol_levels"])
        real = realised_path(df, rates, st.pos, N)
        Y = st.start.year
        variants = [("oos", p_oos[Y], sig_oos[Y], pols["base"] + ([pols["net_oos"]] if st.start >= oos_first else [])),
                    ("insample", p_full, sig_full, pols["base"] + [pols["net"]])]
        for variant, p, sser, plist in variants:
            sig, sbar = hedge_inputs(sser, real["dates"], p, N)
            hp = hist_paths(real, terms, sig, sbar, K)
            sim = generate_paths(cfg, fund, rng, n_paths=bc["pred_paths"], params=dict(p, sigma1=float(sig[0])),
                                 tab=terms["tab"], contract=(terms["u"], terms["du"], terms["q"]), r=terms["r_s"])
            for pol in plist:
                res = simulate_account(hp, pol, P, c)
                if not abs(res["W"][0] - res["W_disc"][0]) < 1e-10:
                    raise AssertionError(f"C7 failed in backtest {fund} {st.start.date()} {pol.name}")
                pr = simulate_account(sim, pol, P, c)
                Xs = pr["W"] - P
                X = float(res["W"][0] - P)
                mu_, sd_ = float(Xs.mean()), float(Xs.std())
                rows.append({
                    "fund": fund, "start": st.start.date(), "end": st.end.date(), "non_overlapping": st.non_overlapping,
                    "variant": variant, "strategy": pol.name, "X": X, "W": float(res["W"][0]), "C": float(res["C"][0]),
                    "tau": int(res["tau"][0]), "exit": EXIT_NAMES[int(res["exit"][0])],
                    "pred_mean_X": mu_, "pred_sd_X": sd_, "z": (X - mu_) / sd_,
                    "pred_P_W_negative": float((Xs < -P).mean()), "pctile_in_model": float((Xs <= X).mean()),
                    "r_s": terms["r_s"], "sigma1_ann": float(sig[0] * ANN), "sbar0_ann": float(sbar[0] * ANN),
                    "params_on_boundary": p["on_boundary"], "n_dist_projected": int((terms["q"] > 0).sum()),
                    "n_dist_realised": int((real["delta"] > 0).sum()), "I_min": float(real["I"][: res["tau"][0] + 1].min()),
                    "I_at_tau": float(real["I"][res["tau"][0]]),
                    "largest_fall": float(-np.min((real["I"][1:] + real["delta"][1:]) / real["I"][:-1] - 1.0)),
                })
            del sim
        if (k + 1) % 25 == 0:
            print(f"  {fund}: {k + 1}/{len(starts)} contracts", flush=True)
    out = pd.DataFrame(rows)
    out["rank_worst"] = out.groupby(["variant", "strategy"])["X"].rank(method="first").astype(int)
    return {"contracts": out, "params": pd.DataFrame(prows)}


# ----------------------------------------------------------------------------------------------
# Summaries, provenance, figure
# ----------------------------------------------------------------------------------------------
def summarize(cfg: dict, contracts: pd.DataFrame) -> pd.DataFrame:
    gam = cfg["gamma"]
    oos_first = pd.Timestamp(cfg["backtest"]["oos_network_first_start"]).date()
    rows = []
    for (fund, variant, strat), g in contracts.groupby(["fund", "variant", "strategy"], sort=False):
        P = cfg["funds"][fund]["P"]
        samples = [("all starts", g), ("January starts (non-overlapping)", g[g["non_overlapping"]])]
        if variant == "oos":
            samples.append((f"starts from {oos_first}", g[g["start"] >= oos_first]))
        for label, s in samples:
            if len(s) == 0:
                continue
            w = s.loc[s["X"].idxmin()]
            rows.append({"fund": fund, "variant": variant, "strategy": strat, "sample": label, "n_contracts": len(s),
                         "n_nonoverlapping_years": int(s["non_overlapping"].sum()),
                         "mean_X": s["X"].mean(), "sd_X": s["X"].std(), "mean_pred_mean_X": s["pred_mean_X"].mean(),
                         "mean_pred_sd_X": s["pred_sd_X"].mean(), "realised_over_pred_sd": s["X"].std() / s["pred_sd_X"].mean(),
                         "mean_z": s["z"].mean(), "sd_z": s["z"].std(), "frac_abs_z_gt_2": float((s["z"].abs() > 2).mean()),
                         "frac_W_negative": float((s["X"] < -P).mean()), "mean_pred_P_W_negative": s["pred_P_W_negative"].mean(),
                         # -mean(X) + gamma/2 var(X) over historical contracts (overlapping; illustration only)
                         "historical_P_star": float(-s["X"].mean() + 0.5 * gam * s["X"].var(ddof=0)),
                         "worst_X": float(w["X"]), "worst_start": w["start"], "mean_C": s["C"].mean(),
                         "frac_knock_out": float((s["exit"] == "knock-out").mean()),
                         "frac_early_exercise": float((s["exit"] == "early exercise").mean())})
    return pd.DataFrame(rows)


def excess_return_to_tau(cfg: dict, fund: str, starts: pd.Series, taus: pd.Series) -> np.ndarray:
    """Realised total return of the fund from each start to its tau, over the growth of $1 of T-bill cash."""
    df, rates = load_clean(cfg, fund), load_rates(cfg)
    out = []
    for st, tau in zip(pd.to_datetime(starts), taus.astype(int)):
        pos = df.index.get_loc(st)
        tr = np.prod(1.0 + df["total_return"].iloc[pos + 1: pos + tau + 1].to_numpy())
        dts = df.index[pos: pos + tau + 1]
        cd = np.diff(dts.values).astype("timedelta64[D]").astype(int)
        out.append(tr / np.exp(np.sum(rate_on(rates, dts[:-1]) * cd / 365.0)) - 1.0)
    return np.asarray(out)


def _ols(x: np.ndarray, y: np.ndarray) -> tuple[float, float, float, float]:
    """Intercept, slope and their classical SEs."""
    Xm = np.column_stack([np.ones_like(x), x])
    beta, *_ = np.linalg.lstsq(Xm, y, rcond=None)
    res = y - Xm @ beta
    s2 = res @ res / (len(y) - 2)
    cov = s2 * np.linalg.inv(Xm.T @ Xm)
    return float(beta[0]), float(beta[1]), float(np.sqrt(cov[0, 0])), float(np.sqrt(cov[1, 1]))


def network_vs_ww(cfg: dict, contracts: pd.DataFrame) -> pd.DataFrame:
    """Per-contract X(network) - X(WW band) and how much of it is the realised drift.

    The model (no risk premia, as the brief requires) predicts a difference near 0. Historically the fund's total
    return beat T-bills, and a hedge with a different average position gains or loses that excess return. Regressing
    the difference on the fund's realised excess return to tau separates the two: the slope is the extra exposure to
    the fund (in $ per unit of excess return) and the intercept is the difference at zero excess return. SEs are from
    the non-overlapping January starts; all-starts values are point estimates (overlapping contracts)."""
    from .evaluate import chosen_m

    rows = []
    for fund in tickers(cfg):
        ww = f"ww_m{chosen_m(cfg, fund):g}"
        g = contracts[contracts.fund == fund]
        for variant, net in (("insample", "ntb_network"), ("oos", f"ntb_network{OOS_TAG}")):
            a = g[(g.variant == variant) & (g.strategy == net)].set_index("start")
            w = g[(g.variant == variant) & (g.strategy == ww)].set_index("start")
            j = a[["X", "pred_mean_X", "tau", "non_overlapping"]].join(w[["X", "pred_mean_X"]], rsuffix="_ww",
                                                                          how="inner")
            ex = excess_return_to_tau(cfg, fund, pd.Series(j.index), j["tau"])
            d = (j["X"] - j["X_ww"]).to_numpy()
            jan = j["non_overlapping"].to_numpy(dtype=bool)
            a0, b0, _, _ = _ols(ex, d)
            a1, b1, sa1, sb1 = _ols(ex[jan], d[jan])
            rows.append({"fund": fund, "variant": variant, "network": net, "ww": ww, "n_contracts": len(j),
                         "n_january": int(jan.sum()), "mean_diff_X": d.mean(),
                         "pred_mean_diff_X": float((j["pred_mean_X"] - j["pred_mean_X_ww"]).mean()),
                         "sd_diff_X": d.std(ddof=1), "mean_diff_X_january": d[jan].mean(),
                         "se_mean_diff_X_january": d[jan].std(ddof=1) / np.sqrt(jan.sum()),
                         "mean_excess_return": ex.mean(), "corr_diff_excess_return": float(np.corrcoef(d, ex)[0, 1]),
                         "slope_all": b0, "intercept_all": a0, "slope_january": b1, "se_slope_january": sb1,
                         "intercept_january": a1, "se_intercept_january": sa1,
                         "sd_X_network": float(j["X"].std()), "sd_X_ww": float(j["X_ww"].std())})
    return pd.DataFrame(rows)


def provenance(cfg: dict, contracts: pd.DataFrame, params: pd.DataFrame) -> pd.DataFrame:
    from .model import load_params as lp

    raw = cfg["data"]["raw_vintage"]
    rows = []
    for fund in contracts["fund"].unique():
        g = contracts[contracts.fund == fund]
        pr = params[params.fund == fund]
        s0, s1 = g["start"].min(), g["start"].max()
        full = lp(cfg, fund)
        bc = cfg["backtest"]
        ntb_oos_cut = str(bc["oos_network_cutoff"])
        def add(variant, est, source, first, last, label, note=""):
            rows.append({"fund": fund, "variant": variant, "estimate": est, "data_source": source,
                         "data_first": first, "data_last": last, "label_vs_contract_start": label, "note": note})
        src_px = f"Yahoo Finance daily close + distributions (data/raw/{fund}_{raw}.csv)"
        src_r = f"FRED DTB3 (data/raw/DTB3_{raw}.csv)"
        add("oos", "GJR-t parameters", src_px, pr["data_first"].min(), f"{pr['data_last'].min()} .. {pr['data_last'].max()}",
            "out-of-sample", "refit each year on data up to 31 Dec of the year before the start (expanding window)")
        add("oos", "sigma_{t+1} (vol filter)", src_px, pr["data_first"].min(), "each close t of the contract",
            "out-of-sample", "filter with that year's parameters; uses returns up to close t only")
        add("insample", "GJR-t parameters", src_px, full["sample_first"], full["sample_last"], "in-sample",
            "full sample to the 2026 cutoff, i.e. includes each contract's own life")
        add("insample", "sigma_{t+1} (vol filter)", src_px, full["sample_first"], "each close t of the contract",
            "in-sample (parameters)", "filter uses returns up to close t, but full-sample parameters")
        for v in ("oos", "insample"):
            add(v, "distribution schedule for the pricer", src_px, f"start - 1y ({s0} .. {s1} starts)", "start date",
                "out-of-sample", "last 12 months' distributions moved +1 year onto the contract calendar")
            add(v, "pricer rate r_s", src_r, "start date", "start date", "out-of-sample", "DTB3 at the start close")
            add(v, "pricer tables (Delta, Gamma, boundary)", "built per contract from r_s, the calendar and the schedule",
                "start date", "start date", "out-of-sample", f"{bc['pricer_n_logI']} nodes, {bc['pricer_n_vol_levels']} vol levels")
            add(v, "cash accrual", src_r, f"{s0}", str(g["end"].max()), "realised (not an estimate)",
                "DTB3 at the previous close, over calendar days")
            add(v, "band multiplier m", "simulation of the 2026 GJR-t model", full["sample_first"], full["sample_last"],
                "in-sample in m", "tuned on the 2026 train seed (D12)")
            add(v, "realised path (I, distributions)", src_px, str(s0), str(g["end"].max()), "realised (not an estimate)")
        add("insample", "network weights (ntb_network)", "simulation of the 2026 GJR-t model", full["sample_first"],
            full["sample_last"], "in-sample", "trained on the 2026 model (D13)")
        add("oos", f"network weights (ntb_network{OOS_TAG})", "simulation of a GJR-t model fitted to data up to the cutoff",
            pr["data_first"].min(), ntb_oos_cut, "out-of-sample for starts from " + str(bc["oos_network_first_start"]),
            "used only on contracts starting from that date")
    return pd.DataFrame(rows)


def plot_backtest(cfg: dict, fund: str, contracts: pd.DataFrame) -> None:
    import matplotlib.pyplot as plt

    from .plotting import CRISIS_SHADE, SERIES, TEXT_2, WIDTH, apply_style, panel_label, save_fig

    apply_style()
    from .evaluate import chosen_m

    P = cfg["funds"][fund]["P"]
    ww = f"ww_m{chosen_m(cfg, fund):g}"
    g = contracts[contracts.fund == fund].copy()
    g["start"] = pd.to_datetime(g["start"])
    series = [("oos", ww, SERIES[0], f"WW band ($m^* = {ww[4:]}$), out-of-sample volatility"),
              ("insample", "ntb_network", SERIES[2], "network trained on 2026 model (in-sample)"),
              ("oos", f"ntb_network{OOS_TAG}", SERIES[1], "network trained on data to 2015 (out-of-sample)")]
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(WIDTH, 5.0), sharex=True, gridspec_kw={"height_ratios": [3, 2]})
    for ax in (ax1, ax2):
        for a, b, lab in cfg["backtest"]["crisis_periods"]:
            ax.axvspan(pd.Timestamp(a), pd.Timestamp(b), color=CRISIS_SHADE, lw=0, zorder=0)
    for i, (a, b, lab) in enumerate(cfg["backtest"]["crisis_periods"]):  # staggered so adjacent labels do not collide
        ax1.annotate(lab, (pd.Timestamp(a), 1.0), xycoords=("data", "axes fraction"), xytext=(0, 2 + 8 * (i % 2)),
                     textcoords="offset points", color=TEXT_2, fontsize=6.5, va="bottom", annotation_clip=False)
    for v, s, col, lab in series:
        h = g[(g.variant == v) & (g.strategy == s)].sort_values("start")
        if len(h):
            ax1.plot(h["start"], h["X"], "-o", color=col, lw=0.8, ms=1.8, label=lab)
            ax2.plot(h["start"], h["z"], "-o", color=col, lw=0.8, ms=1.8)
    ax1.axhline(-P, color=TEXT_2, lw=0.7, ls=":")
    ax1.annotate("$W$ = 0", (1.0, -P), xycoords=("axes fraction", "data"), xytext=(-2, 3), textcoords="offset points",
                 ha="right", color=TEXT_2, fontsize=7)
    ax1.set_ylabel(r"realised $X = W - P$  (\$ per contract)")
    for y in (-2, 2):
        ax2.axhline(y, color=TEXT_2, lw=0.7, ls=":")
    ax2.axhline(0, color=TEXT_2, lw=0.5)
    ax2.set_ylabel(r"$z = (X - \hat{\mathrm{E}}[X]) \,/\, \widehat{\mathrm{SD}}(X)$")
    ax2.set_xlabel(f"contract start date (monthly starts; each contract runs {cfg['N']} trading days)")
    panel_label(ax1, "(a)", y=1.0)
    panel_label(ax2, "(b)")
    h_, l_ = ax1.get_legend_handles_labels()
    fig.legend(h_, l_, loc="lower center", bbox_to_anchor=(0.5, -0.005), ncol=2, columnspacing=1.5)
    fig.suptitle(f"{fund}: historical backtest of one-year contracts "
                 f"($I_0$ = 100 at each start, $K$ = {cfg['K']}, $B$ = {cfg['funds'][fund]['B']})", x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    save_fig(cfg, fig, f"backtest_X_{fund}")


def run(cfg: dict, funds: list[str] | None = None, finalize_after: bool = True) -> None:
    """Per-fund contract tables, then (once all funds exist) summary, provenance and figures. Funds can be run in
    separate processes with finalize_after=False, followed by finalize(cfg)."""
    for fund in funds or tickers(cfg):
        print(f"\n== {fund}: historical backtest", flush=True)
        r = run_fund(cfg, fund)
        save_table(cfg, r["contracts"], f"backtest_{fund}", md=False)
        save_table(cfg, r["params"], f"backtest_params_{fund}")
    if finalize_after:
        finalize(cfg)


def finalize(cfg: dict) -> None:
    """Combine the per-fund contract tables into the summary, provenance and figures."""
    T = project_path(cfg, "tables")
    contracts = pd.concat([pd.read_csv(T / f"backtest_{f}.csv") for f in tickers(cfg)], ignore_index=True)
    params = pd.concat([pd.read_csv(T / f"backtest_params_{f}.csv") for f in tickers(cfg)], ignore_index=True)
    contracts["start"] = pd.to_datetime(contracts["start"]).dt.date
    summ = summarize(cfg, contracts)
    save_table(cfg, summ, "backtest_summary")
    save_table(cfg, provenance(cfg, contracts, params), "backtest_provenance")
    nvw = network_vs_ww(cfg, contracts)
    save_table(cfg, nvw, "backtest_network_vs_ww")
    for f in tickers(cfg):
        plot_backtest(cfg, f, contracts)
    show = summ[summ["sample"] == "all starts"][["fund", "variant", "strategy", "n_contracts", "mean_X", "sd_X",
                                                 "mean_pred_sd_X", "mean_z", "sd_z", "frac_W_negative", "worst_X",
                                                 "worst_start"]]
    print(show.round(3).to_string(index=False))
