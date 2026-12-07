"""Phase 3 — volatility model (GJR-GARCH(1,1,1)-t on daily total returns) and
Phase 4 — distribution forecast (projected ex-dates and per-event yields).

The fitted constant mean is discarded in simulation: the brief fixes the drift at r (no risk premia).
Parameters are stored in decimal units:  omega [decimal^2], alpha, theta (arch's gamma), beta, nu.
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from .config import make_rng, project_path, tickers
from .data import load_clean
from .utils import save_table

MODEL_SPECS = {
    "gjr_t": dict(vol="GARCH", p=1, o=1, q=1, dist="t"),
    "garch_t": dict(vol="GARCH", p=1, o=0, q=1, dist="t"),
    "gjr_normal": dict(vol="GARCH", p=1, o=1, q=1, dist="normal"),
    "const_normal": dict(vol="Constant", dist="normal"),
}


# ----------------------------------------------------------------------------------------------
# Fitting
# ----------------------------------------------------------------------------------------------
def fit(R: pd.Series, spec: str = "gjr_t"):
    """Fit an arch model to 100*R (percent returns) with a constant mean."""
    from arch import arch_model

    y = 100.0 * R.dropna()
    am = arch_model(y, mean="Constant", rescale=False, **MODEL_SPECS[spec])
    return am.fit(disp="off", show_warning=False, options={"maxiter": 2000})


def params_from_fit(res) -> dict:
    """Decimal-unit GJR-t parameters and derived quantities from an arch result."""
    p, se = res.params, res.std_err
    out = {
        "mu": p["mu"] / 100.0, "omega": p["omega"] / 1e4, "alpha": p["alpha[1]"],
        "theta": p.get("gamma[1]", 0.0), "beta": p["beta[1]"], "nu": p.get("nu", np.inf),
        "se_mu": se["mu"] / 100.0, "se_omega": se["omega"] / 1e4, "se_alpha": se["alpha[1]"],
        "se_theta": se.get("gamma[1]", np.nan), "se_beta": se["beta[1]"], "se_nu": se.get("nu", np.nan),
    }
    out["phi"] = out["alpha"] + out["theta"] / 2.0 + out["beta"]
    out["sigma2_L"] = out["omega"] / (1.0 - out["phi"]) if out["phi"] < 1 else np.inf
    fc = res.forecast(horizon=1, reindex=False).variance.iloc[-1, 0] / 1e4
    out["sigma1"] = float(np.sqrt(fc))
    out["z0"] = float(res.std_resid.iloc[-1])
    out["loglik"] = float(res.loglikelihood)
    out["aic"], out["bic"] = float(res.aic), float(res.bic)
    out["n_obs"] = int(res.nobs)
    out["converged"] = bool(res.convergence_flag == 0)
    idx = res.resid.index
    out["sample_first"], out["sample_last"] = str(idx.min().date()), str(idx.max().date())
    return {k: (float(v) if isinstance(v, (np.floating, float, int)) and not isinstance(v, bool) else v)
            for k, v in out.items()}


def fit_fund(cfg: dict, fund: str, start=None, end=None, spec: str = "gjr_t"):
    """Fit on the fund's total returns in [start, end] (end defaults to the data cutoff)."""
    df = load_clean(cfg, fund)
    end = pd.Timestamp(end or cfg["data_cutoff"])
    assert end <= pd.Timestamp(cfg["data_cutoff"]), "estimation may not use data after the cutoff"
    R = df["total_return"].loc[:end]
    if start is not None:
        R = R.loc[pd.Timestamp(start):]
    res = fit(R, spec)
    return res, params_from_fit(res) if spec != "const_normal" else None


def standardised_residuals(res) -> pd.DataFrame:
    z = res.std_resid.dropna()
    zhat = (z - z.mean()) / z.std(ddof=0)
    return pd.DataFrame({"std_resid": z, "z_hat": zhat})


def save_params(cfg: dict, fund: str, params: dict, tag: str = "") -> None:
    path = project_path(cfg, "models") / f"gjr_{fund}{tag}.json"
    path.write_text(json.dumps(params, indent=2))


def load_params(cfg: dict, fund: str, tag: str = "") -> dict:
    return json.loads((project_path(cfg, "models") / f"gjr_{fund}{tag}.json").read_text())


def load_residuals(cfg: dict, fund: str) -> pd.DataFrame:
    return pd.read_csv(project_path(cfg, "models") / f"resid_{fund}.csv", index_col="date", parse_dates=["date"])


# ----------------------------------------------------------------------------------------------
# Derived quantities
# ----------------------------------------------------------------------------------------------
def sigma_bar2(sig2_next, n, phi: float, sigma2_L: float):
    """Expected average daily variance over the remaining n steps, known at close t:
    sigma_L^2 + (sigma_{t+1}^2 - sigma_L^2) (1 - phi^n) / (n (1 - phi)); n = 0 -> sigma_{t+1}^2."""
    n = np.asarray(n, dtype=float)
    eps = 1.0 - phi
    if abs(eps) < 1e-6:
        # Near the stationarity boundary (only short-sample backtest refits) the usual form cancels badly.
        # Exact rewrite: sigma_bar^2 = sigma^2 frac + omega (1 - frac)/eps with omega = sigma_L^2 eps, expanded in eps.
        omega = sigma2_L * eps
        m = np.maximum(n, 1.0) - 1.0
        frac = 1.0 - m * eps / 2.0 + m * (m - 1.0) * eps * eps / 6.0
        tail = m / 2.0 - m * (m - 1.0) * eps / 6.0
        return np.where(n > 0, np.asarray(sig2_next) * frac + omega * tail, np.asarray(sig2_next))
    with np.errstate(divide="ignore", invalid="ignore"):
        frac = np.where(n > 0, (1.0 - phi ** n) / (np.maximum(n, 1.0) * (1.0 - phi)), 1.0)
    return sigma2_L + (np.asarray(sig2_next) - sigma2_L) * frac


def gbm_vols(R: pd.Series, cfg: dict) -> list[dict]:
    """Constant daily vol of total log returns over windows, and EWMA at the cutoff."""
    lr = np.log1p(R.dropna())
    rows = []
    for name, n in cfg["model"]["gbm_windows"].items():
        x = lr.tail(n)
        rows.append({"estimator": f"GBM {name}", "first": x.index.min().date(), "last": x.index.max().date(),
                     "n_obs": len(x), "daily_vol": float(x.std(ddof=1))})
    rows.append({"estimator": "GBM full sample", "first": lr.index.min().date(), "last": lr.index.max().date(),
                 "n_obs": len(lr), "daily_vol": float(lr.std(ddof=1))})
    lam = cfg["model"]["ewma_lambda"]
    s2 = float(lr.iloc[:30].var(ddof=1))
    for x in lr.to_numpy():
        s2 = lam * s2 + (1.0 - lam) * x * x
    rows.append({"estimator": f"EWMA lambda={lam}", "first": lr.index.min().date(), "last": lr.index.max().date(),
                 "n_obs": len(lr), "daily_vol": float(np.sqrt(s2))})
    return rows


# ----------------------------------------------------------------------------------------------
# C3 helper: per-step martingale test with a multiple-testing-aware threshold
# ----------------------------------------------------------------------------------------------
def martingale_test(ratio: np.ndarray, family_alpha: float, mask: np.ndarray | None = None) -> dict:
    """ratio[:, j] should have mean 1 for every step j. Returns z-scores summary.

    Pass if max_j |z_j| < Bonferroni threshold Phi^{-1}(1 - family_alpha / (2 n_steps)).
    Also reports the count beyond 3 SE (expected n_steps * 0.0027 by chance) and a chi-square over steps.
    """
    from scipy import stats

    if mask is None:
        mask = np.ones_like(ratio, dtype=bool)
    n = mask.sum(axis=0)
    x = np.where(mask, ratio - 1.0, 0.0)
    mean = x.sum(axis=0) / n
    var = (np.where(mask, (ratio - 1.0 - mean) ** 2, 0.0)).sum(axis=0) / (n - 1)
    z = mean / np.sqrt(var / n)
    k = len(z)
    thr = stats.norm.ppf(1 - family_alpha / (2 * k))
    chi2 = float((z ** 2).sum())
    return {"n_steps": k, "min_paths_per_step": int(n.min()), "max_abs_z": float(np.abs(z).max()),
            "argmax_step": int(np.abs(z).argmax()) + 1, "bonferroni_threshold": float(thr),
            "n_beyond_3se": int((np.abs(z) > 3).sum()), "expected_beyond_3se": float(k * 2 * stats.norm.sf(3)),
            "chi2": chi2, "chi2_p": float(stats.chi2.sf(chi2, k)), "max_abs_mean_dev": float(np.abs(mean).max()),
            "pass": bool(np.abs(z).max() < thr)}


# ----------------------------------------------------------------------------------------------
# Phase 3 stage
# ----------------------------------------------------------------------------------------------
def run_phase3(cfg: dict) -> dict:
    from statsmodels.stats.diagnostic import acorr_ljungbox

    from . import simulate as S

    N = cfg["N"]
    lags = cfg["model"]["ljung_box_lags"]
    rows_par, rows_diag, rows_cmp, rows_gbm, rows_mart = [], [], [], [], []
    resid = {}
    fits = {}
    for fund in tickers(cfg):
        df = load_clean(cfg, fund)
        R = df["total_return"].dropna()
        res, p = fit_fund(cfg, fund)
        fits[fund] = (res, p)
        save_params(cfg, fund, p)
        rz = standardised_residuals(res)
        rz.index.name = "date"
        rz.to_csv(project_path(cfg, "models") / f"resid_{fund}.csv", date_format="%Y-%m-%d")
        resid[fund] = rz["z_hat"]

        # parameter table (decimal units)
        for name, unit in [("mu", "daily, decimal (discarded in simulation)"), ("omega", "daily variance, decimal^2"),
                           ("alpha", ""), ("theta", "asymmetry (arch gamma[1])"), ("beta", ""),
                           ("nu", "Student-t degrees of freedom")]:
            est, se = p[name], p[f"se_{name}"]
            rows_par.append({"fund": fund, "param": name, "estimate": est, "robust_se": se,
                             "t_stat": est / se if se else np.nan, "units": unit})
        ann = np.sqrt(252.0)
        for name, val, unit in [
            ("phi = alpha + theta/2 + beta", p["phi"], "persistence"),
            ("half-life of variance shock (days)", np.log(0.5) / np.log(p["phi"]), "trading days"),
            ("sigma_L annualised", np.sqrt(p["sigma2_L"]) * ann, "x sqrt(252)"),
            ("sigma_1 annualised (forecast at cutoff)", p["sigma1"] * ann, "x sqrt(252)"),
            ("sigma_bar_0 annualised (expected avg over contract)",
             np.sqrt(sigma_bar2(p["sigma1"] ** 2, N, p["phi"], p["sigma2_L"])) * ann, "x sqrt(252)"),
            ("z_0 (last standardised residual)", p["z0"], ""),
            ("log-likelihood", p["loglik"], "percent-return units"), ("n_obs", p["n_obs"], ""),
            ("converged", float(p["converged"]), "1 = optimizer converged"),
        ]:
            rows_par.append({"fund": fund, "param": name, "estimate": val, "robust_se": np.nan, "t_stat": np.nan,
                             "units": unit})

        # model comparison
        for spec in MODEL_SPECS:
            r_ = res if spec == "gjr_t" else fit(R, spec)
            rows_cmp.append({"fund": fund, "model": spec, "loglik": r_.loglikelihood, "n_params": len(r_.params),
                             "aic": r_.aic, "bic": r_.bic, "converged": r_.convergence_flag == 0})

        # Ljung-Box on squared demeaned returns, z_hat^2, and levels
        for label, x in [("R^2 (demeaned)", (R - R.mean()) ** 2), ("z_hat^2", rz["z_hat"] ** 2),
                         ("R (levels)", R), ("z_hat (levels)", rz["z_hat"])]:
            lb = acorr_ljungbox(x.to_numpy(), lags=lags, return_df=True)
            for lag, rr in lb.iterrows():
                rows_diag.append({"fund": fund, "series": label, "test": f"Ljung-Box lag {lag}",
                                  "statistic": rr["lb_stat"], "p_value": rr["lb_pvalue"]})
        rows_diag.append({"fund": fund, "series": "z_hat", "test": "excess kurtosis",
                          "statistic": float(rz["z_hat"].kurt()), "p_value": np.nan})
        rows_diag.append({"fund": fund, "series": "z_hat", "test": "skewness",
                          "statistic": float(rz["z_hat"].skew()), "p_value": np.nan})

        # GBM / EWMA vols
        for r_ in gbm_vols(R, cfg):
            rows_gbm.append({"fund": fund, **r_, "annual_vol": r_["daily_vol"] * ann})
        for name, dv in [("GJR sigma_1 (one-step forecast)", p["sigma1"]),
                         ("GJR sigma_L (long run)", np.sqrt(p["sigma2_L"])),
                         ("GJR sigma_bar_0 (expected avg over contract)",
                          float(np.sqrt(sigma_bar2(p["sigma1"] ** 2, N, p["phi"], p["sigma2_L"]))))]:
            rows_gbm.append({"fund": fund, "estimator": name, "first": p["sample_first"], "last": p["sample_last"],
                             "n_obs": p["n_obs"], "daily_vol": dv, "annual_vol": dv * ann})

        # simulated floor hits + C3 on the shocks (test seed, as used in Phase 6)
        rng = make_rng(cfg, "seed_test")
        z = S.draw_shocks(rng, cfg["sim"]["n_paths"], N, "t", nu=p["nu"])
        sig = S.gjr_variance_paths(z, p["sigma1"], p["omega"], p["alpha"], p["theta"], p["beta"])
        g, hit = S.gross_returns(z, sig, cfg["sim"]["zmin_clip"])
        floor_frac = float(hit.mean())
        hist_cv = res.conditional_volatility / 100.0 * ann
        path_max = sig[:, :-1].max(axis=1) * ann
        lab = "simulated 1+sigma*z (test seed, 100k x 251)"
        rows_diag += [
            {"fund": fund, "series": lab, "test": "fraction of floor hits", "statistic": floor_frac, "p_value": np.nan},
            {"fund": fund, "series": lab, "test": "count of floor hits", "statistic": int(hit.sum()), "p_value": np.nan},
            {"fund": fund, "series": lab, "test": "paths with >= 1 floor hit", "statistic": int(hit.any(axis=1).sum()),
             "p_value": np.nan},
            {"fund": fund, "series": "historical in-sample sigma_t", "test": "max annualised conditional vol",
             "statistic": float(hist_cv.max()), "p_value": np.nan},
            {"fund": fund, "series": "simulated sigma_t", "test": "median of per-path max annualised sigma",
             "statistic": float(np.median(path_max)), "p_value": np.nan},
            {"fund": fund, "series": "simulated sigma_t", "test": "99th pct of per-path max annualised sigma",
             "statistic": float(np.quantile(path_max, 0.99)), "p_value": np.nan},
            {"fund": fund, "series": "simulated sigma_t", "test": "fraction of paths whose max sigma > historical max",
             "statistic": float((path_max > hist_cv.max()).mean()), "p_value": np.nan},
        ]
        m = martingale_test(g, cfg["model"]["c3_family_alpha"])
        rows_mart.append({"fund": fund, "source": "Phase 3: gross shocks 1+sigma*z (test seed)", **m})
        p["floor_hit_fraction"] = floor_frac
        save_params(cfg, fund, p)
        del z, sig, g, hit, path_max

    # residual correlation on common dates
    Z = pd.DataFrame(resid).dropna()
    from scipy import stats

    ns = Z.rank().apply(lambda c: stats.norm.ppf(c / (len(c) + 1)))
    corr_rows = []
    for kind, mat in [("pearson z_hat", Z.corr()), ("normal scores", ns.corr())]:
        for f in mat.index:
            corr_rows.append({"kind": kind, "fund": f, **{g_: mat.at[f, g_] for g_ in mat.columns},
                              "first_common": Z.index.min().date(), "last_common": Z.index.max().date(),
                              "n_common": len(Z)})

    save_table(cfg, pd.DataFrame(rows_par), "garch_params")
    save_table(cfg, pd.DataFrame(rows_diag), "vol_diagnostics")
    save_table(cfg, pd.DataFrame(rows_cmp), "model_comparison")
    save_table(cfg, pd.DataFrame(rows_gbm), "gbm_vols")
    save_table(cfg, pd.DataFrame(corr_rows), "resid_corr")
    save_table(cfg, pd.DataFrame(rows_mart), "martingale_check")
    plot_cond_vol(cfg, fits)

    summ = pd.DataFrame(rows_par)
    print(summ[summ["param"].isin(["omega", "alpha", "theta", "beta", "nu", "phi = alpha + theta/2 + beta",
                                   "sigma_L annualised", "sigma_1 annualised (forecast at cutoff)",
                                   "sigma_bar_0 annualised (expected avg over contract)"])]
          .pivot(index="param", columns="fund", values="estimate").to_string())
    print("\nModel comparison (AIC):")
    print(pd.DataFrame(rows_cmp).pivot(index="model", columns="fund", values="aic").round(1).to_string())
    print("\nC3 (shocks):")
    print(pd.DataFrame(rows_mart)[["fund", "max_abs_z", "bonferroni_threshold", "n_beyond_3se", "chi2_p", "pass"]]
          .to_string(index=False))
    print("\nResidual correlations (Pearson z_hat):")
    print(Z.corr().round(3).to_string())
    return fits


def plot_cond_vol(cfg: dict, fits: dict) -> None:
    import matplotlib.pyplot as plt

    from .plotting import NEUTRAL, SERIES, SMALL, TEXT_2, WIDTH, apply_style, save_fig

    apply_style()
    ann = np.sqrt(252.0)
    for fund, (res, p) in fits.items():
        cv = res.conditional_volatility / 100.0 * ann * 100.0  # percent per year
        fig, ax = plt.subplots(figsize=(WIDTH, 2.5))
        ax.plot(cv.index, cv.values, color=SERIES[0], lw=0.7)
        sl = np.sqrt(p["sigma2_L"]) * ann * 100
        ax.axhline(sl, color=NEUTRAL, lw=0.9, ls="--")
        s1 = p["sigma1"] * ann * 100
        ax.plot([pd.Timestamp(cfg["data_cutoff"])], [s1], "o", color=SERIES[1], ms=5, mec="white", mew=1.0,
                zorder=5)
        # labels in the right margin, stacked so they never collide with the series or each other
        hi, lo = (("s1", s1), ("sL", sl)) if s1 >= sl else (("sL", sl), ("s1", s1))
        text = {"s1": f"$\\sigma_1$ = {s1:.1f}%\n(forecast, 19 Nov 2026)", "sL": f"$\\sigma_L$ = {sl:.1f}%\n(long run)"}
        for (name, y), dy in ((hi, 6), (lo, -6)):
            ax.annotate(text[name], xy=(1.0, y), xycoords=("axes fraction", "data"), xytext=(6, dy),
                        textcoords="offset points", va="bottom" if dy > 0 else "top", ha="left",
                        color=TEXT_2, fontsize=SMALL, annotation_clip=False, linespacing=1.15)
        ax.set_ylabel("conditional volatility (% p.a.)")
        ax.set_ylim(bottom=0)
        ax.set_xlim(cv.index[0], pd.Timestamp(cfg["data_cutoff"]) + pd.Timedelta(days=120))
        ax.set_title(f"{fund}: GJR-GARCH(1,1,1)-$t$ conditional volatility, {cv.index[0].year}–{p['sample_last'][:4]}")
        save_fig(cfg, fig, f"cond_vol_{fund}")


# ----------------------------------------------------------------------------------------------
# Phase 4 — distribution forecast
# ----------------------------------------------------------------------------------------------
def load_contract_calendar(cfg: dict) -> pd.DataFrame:
    return pd.read_csv(project_path(cfg, "clean") / "contract_calendar.csv", parse_dates=["date"])


def project_dividends(df: pd.DataFrame, asof, cal: pd.DataFrame, S0: float, lookback_years: int = 1,
                      fund: str = "", combine_duplicates: bool = False) -> pd.DataFrame:
    """Projected ex-dates inside a contract calendar and per-event yields from last year's matching event.

    Uses only distributions with ex-date in (asof - lookback, asof]. Each is moved +1 year and then to the first
    contract trading day on/after that date; events that land on t = 0 or after the last date are dropped.
    q_e = d_e / close before ex (the per-event yield applied to the simulated cum-distribution value).
    """
    from .data import event_yields

    asof = pd.Timestamp(asof)
    ev = event_yields(df.loc[:asof])
    ev = ev[(ev.index > asof - pd.DateOffset(years=lookback_years)) & (ev.index <= asof)]
    dates = pd.DatetimeIndex(cal["date"])
    rows = []
    for d, r in ev.iterrows():
        target = d + pd.DateOffset(years=1)
        i = int(dates.searchsorted(target))
        if i >= len(dates) or i == 0:
            continue
        rows.append({"fund": fund, "hist_ex_date": d.date(), "hist_dividend": r["dividend"],
                     "hist_close_before_ex": r["close_before_ex"], "q": r["yield"],
                     "projected_raw": target.date(), "t": int(cal["t"].iloc[i]), "date": dates[i].date(),
                     "u": float(cal["u"].iloc[i]), "days_moved": int((dates[i] - target).days),
                     "delta_fixed_dollar_alt": 100.0 * r["dividend"] / S0})
    out = pd.DataFrame(rows, columns=["fund", "hist_ex_date", "hist_dividend", "hist_close_before_ex", "q",
                                      "projected_raw", "t", "date", "u", "days_moved", "delta_fixed_dollar_alt"])
    if out["t"].duplicated().any():
        if not combine_duplicates:
            raise ValueError(f"{fund}: two projected events on the same trading day")
        # Historical backtest only: events landing on the same day are combined, (1 - q) = prod(1 - q_i).
        agg = out.groupby("t", as_index=False).agg(
            {**{c: "first" for c in out.columns if c not in ("t", "q", "hist_dividend", "delta_fixed_dollar_alt")},
             "q": lambda x: 1.0 - np.prod(1.0 - x.to_numpy()), "hist_dividend": "sum", "delta_fixed_dollar_alt": "sum"})
        out = agg[out.columns]
    return out


def q_array(schedule: pd.DataFrame, N: int) -> np.ndarray:
    """q[t] for t = 0..N (zero except on projected ex-dates)."""
    q = np.zeros(N + 1)
    for t, qe in zip(schedule["t"], schedule["q"]):
        q[int(t)] = qe
    return q


def dividend_schedule(cfg: dict, fund: str) -> pd.DataFrame:
    """The Phase 4 schedule for the 2026 contract (read from outputs/tables/dividend_schedule.csv)."""
    s = pd.read_csv(project_path(cfg, "tables") / "dividend_schedule.csv")
    return s[s["fund"] == fund].reset_index(drop=True)


def run_phase4(cfg: dict) -> pd.DataFrame:
    cal = load_contract_calendar(cfg)
    parts = []
    for fund in tickers(cfg):
        df = load_clean(cfg, fund)
        s = project_dividends(df, cfg["data_cutoff"], cal, cfg["funds"][fund]["S0"],
                              cfg["model"]["dividend_lookback_years"], fund)
        parts.append(s)
    sched = pd.concat([p for p in parts if len(p)], ignore_index=True)
    save_table(cfg, sched, "dividend_schedule")
    summ = []
    for fund in tickers(cfg):
        s = sched[sched["fund"] == fund]
        summ.append({"fund": fund, "n_events": len(s), "sum_q": s["q"].sum(),
                     "sum_fixed_dollar_alt_over_100": s["delta_fixed_dollar_alt"].sum() / 100.0,
                     "event_dates": ";".join(str(d) for d in s["date"])})
    summ = pd.DataFrame(summ)
    save_table(cfg, summ, "dividend_schedule_summary")
    print("\nProjected distribution schedule:")
    print(sched[["fund", "hist_ex_date", "hist_dividend", "q", "projected_raw", "date", "t", "days_moved",
                 "delta_fixed_dollar_alt"]].to_string(index=False))
    print(summ.to_string(index=False))
    return sched
