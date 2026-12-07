"""Phase 9 — robustness and loss attribution (brief item 5: when to rely on the hedge and when not).

Robustness: the hedge is FIXED and the world varies. Fixed means the pricer tables, the tuned m, the network
weights, and the desk's GJR filter fitted to data up to the cutoff. In every world the hedge's vol inputs come
from the desk's filter run on that world's realised returns (`simulate.hedger_filter`): sigma_{t+1} and sigma_bar_t,
hence Delta, Gamma and the holder's boundary b_t. So a world with higher vol is only discovered through returns, as
on a real desk. In the base world this filter reproduces the true vol exactly except on floored returns (tested).
All worlds use seed_robust. Worlds driven by the base t shocks reuse the same draws (common random numbers), so their
change vs base has a paired standard error; the other worlds are independent of the base draws.

Standard errors here use the delta method (influence function of L), not the bootstrap. The base test seed result
cross-checks the two (`attribution_{fund}.csv`, section se_check).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .account import EXIT_NAMES, simulate_account
from .config import make_rng, project_path, tickers
from .model import fit_fund, load_params, load_residuals
from .simulate import draw_shocks, generate_paths
from .strategies import DeltaK, Unhedged, WWBand
from .utils import save_table

ANN = np.sqrt(252.0)


# ----------------------------------------------------------------------------------------------
# Statistics
# ----------------------------------------------------------------------------------------------
def L_and_psi(W: np.ndarray, gamma: float) -> tuple[float, np.ndarray]:
    """L = -mean(W) + gamma/2 var(W) and its per-path influence function (for delta-method SEs)."""
    m = W.mean()
    d = W - m
    v = float(np.mean(d * d))
    return float(-m + 0.5 * gamma * v), -d + 0.5 * gamma * (d * d - v)


def se_psi(psi: np.ndarray) -> float:
    return float(psi.std(ddof=1) / np.sqrt(len(psi)))


# ----------------------------------------------------------------------------------------------
# Strategies (fixed) and worlds
# ----------------------------------------------------------------------------------------------
def fixed_strategies(cfg: dict, fund: str) -> list:
    from .evaluate import chosen_m
    from .network import NTBPolicy

    return [Unhedged(), DeltaK(1), WWBand(chosen_m(cfg, fund), cfg["c"], cfg["gamma"]), NTBPolicy(cfg, fund)]


def chosen_strategy(cfg: dict, fund: str) -> str:
    s = pd.read_csv(project_path(cfg, "tables") / "results_summary.csv").set_index("fund")
    return str(s.loc[fund, "chosen_strategy"])


def run_strategies(cfg: dict, fund: str, paths: dict, pols: list, exercise: str = "boundary",
                   bound: np.ndarray | None = None) -> dict:
    """W and C per strategy on one path set, plus the (strategy-independent) exit events. Asserts C7."""
    P, c = cfg["funds"][fund]["P"], cfg["c"]
    out, ev = {}, None
    for pol in pols:
        res = simulate_account(paths, pol, P, c, bound=bound, exercise=exercise)
        err = float(np.abs(res["W"] - res["W_disc"]).max())
        if not err < 1e-10:
            raise AssertionError(f"C7 failed in robustness world {fund}/{pol.name}: {err}")
        out[pol.name] = {"W": res["W"], "C": res["C"]}
        if ev is None:
            ev = (res["tau"], res["exit"])
    out["_exit"] = ev[1]
    return out


def _slice(out: dict, sl) -> dict:
    return {k: ({"W": v["W"][sl], "C": v["C"][sl]} if not k.startswith("_") else v[sl]) for k, v in out.items()}


def _concat(a: dict, b: dict) -> dict:
    return {k: ({"W": np.concatenate([v["W"], b[k]["W"]]), "C": np.concatenate([v["C"], b[k]["C"]])}
                if not k.startswith("_") else np.concatenate([v, b[k]])) for k, v in a.items()}


def pricer_variant(cfg: dict, fund: str, tag: str, **kw) -> dict:
    """Refined pricer tables for the precision rows (cached as outputs/models/pricer_{fund}{tag}.npz)."""
    from .pricer import build_tables, contract_inputs, load_tables, save_tables

    path = project_path(cfg, "models") / f"pricer_{fund}{tag}.npz"
    if not path.exists():
        _, du, q = contract_inputs(cfg, fund)
        tab = build_tables(cfg, fund, du, q, **kw)
        save_tables(cfg, tab, tag)
    return load_tables(cfg, fund, tag)


def bounds_from_paths(paths: dict, tab: dict, mult: float, K: float) -> np.ndarray:
    """Holder's boundary looked up at sigma_bar * mult on existing paths (exercise-rule variants)."""
    from .pricer import lookup

    n, N1 = paths["I"].shape
    bd = np.empty((n, N1))
    for t in range(N1 - 1):
        bd[:, t] = lookup(tab, t, paths["I"][:, t], paths["sbar"][:, t] * mult)[2]
    bd[:, N1 - 1] = K
    return bd


# ----------------------------------------------------------------------------------------------
# Robustness table
# ----------------------------------------------------------------------------------------------
def _row(cfg, fund, group, world, desc, out, names, chosen, base=None, paired=False,
         nested=False) -> tuple[dict, dict]:
    gam, P = cfg["gamma"], cfg["funds"][fund]["P"]
    st = {k: L_and_psi(out[k]["W"], gam) for k in names}
    ww = [k for k in names if k.startswith("ww_m")][0]
    n = len(out[names[0]]["W"])
    row = {"fund": fund, "group": group, "world": world, "description": desc, "n_paths": n, "P": P}
    for k in names:
        row[f"P_star_{k if not k.startswith('ww_m') else 'ww'}"] = P + st[k][0]
    Lc, psic = st[chosen]
    row.update({"chosen": chosen, "P_star_chosen": P + Lc, "se_P_star_chosen": se_psi(psic),
                "E_C_chosen": float(out[chosen]["C"].mean())})
    if base is not None:
        for k, lab in ((chosen, "chosen"), ("unhedged", "unhedged")):
            Lb, psib = base["stats"][k]
            row[f"change_{lab}"] = st[k][0] - Lb
            if nested:  # one sample contains the other: Var(L_small - L_large) = se_small^2 - se_large^2
                row[f"se_change_{lab}"] = float(np.sqrt(abs(se_psi(st[k][1]) ** 2 - se_psi(psib) ** 2)))
            elif paired and len(psib) == n:  # same draws, path by path (common random numbers)
                row[f"se_change_{lab}"] = se_psi(st[k][1] - psib)
            else:  # independent draws
                row[f"se_change_{lab}"] = float(np.hypot(se_psi(st[k][1]), se_psi(psib)))
    else:
        for lab in ("chosen", "unhedged"):
            row[f"change_{lab}"], row[f"se_change_{lab}"] = 0.0, 0.0
    row["L_net_minus_L_ww"] = st["ntb_network"][0] - st[ww][0]
    row["se_net_minus_ww"] = se_psi(st["ntb_network"][1] - st[ww][1])
    ex = out["_exit"]
    for code, nm in EXIT_NAMES.items():
        row[f"P_{nm.replace(' ', '_').replace('-', '_')}"] = float((ex == code).mean())
    row["verdict"] = verdict(row, P, cfg["robust"]["material_change"])
    return row, {"stats": st}


def verdict(row: dict, P: float, material: float = 0.0) -> str:
    enough = row["P_star_chosen"] <= P
    parts = [f"P* = {row['P_star_chosen']:.2f} {'<=' if enough else '>'} P = {P:.2f}: premium "
             f"{'enough' if enough else 'NOT enough'}"]
    if row["group"] not in ("base", "reference"):
        d, s = row["change_chosen"], row["se_change_chosen"]
        parts.append("no material change vs base (within 2 SE or below the materiality threshold)"
                     if abs(d) <= max(2 * s, material) else
                     f"P* {'up' if d > 0 else 'down'} {abs(d):.2f} vs base ({d / P:+.0%} of P)")
    dn, sn = row["L_net_minus_L_ww"], row["se_net_minus_ww"]
    parts.append(f"network {'beats' if dn < -2 * sn else 'loses to' if dn > 2 * sn else 'ties'} WW band "
                 f"(L diff {dn:+.3f}, SE {sn:.3f})")
    return "; ".join(parts)


def robustness_fund(cfg: dict, fund: str) -> pd.DataFrame:
    rc, N, K = cfg["robust"], cfg["N"], float(cfg["K"])
    n = cfg["sim"]["n_paths"]
    chosen = chosen_strategy(cfg, fund)
    base_p = load_params(cfg, fund)
    pols = fixed_strategies(cfg, fund)
    names = [p.name for p in pols]
    rows = []

    def add(group, world, desc, out, base=None, paired=False, nested=False):
        r, st = _row(cfg, fund, group, world, desc, out, names, chosen, base, paired, nested)
        rows.append(r)
        print(f"  {fund} {world:<28s} {r['verdict']}", flush=True)
        return st

    # Reference: Phase 8 result on the test seed (hedge sees the world's own vol; bootstrap SEs there).
    ra = pd.read_csv(project_path(cfg, "tables") / f"results_all_{fund}.csv").set_index("strategy")
    ref = {"fund": fund, "group": "reference", "world": "Phase 8 (test seed)",
           "description": "GJR-t, test seed, hedge uses the simulated conditional vol", "n_paths": n,
           "P": cfg["funds"][fund]["P"], "chosen": chosen}
    for k in names:
        ref[f"P_star_{k if not k.startswith('ww_m') else 'ww'}"] = float(ra.loc[k, "P_star"])
    ref.update({"P_star_chosen": float(ra.loc[chosen, "P_star"]), "se_P_star_chosen": float(ra.loc[chosen, "se_P_star"]),
                "E_C_chosen": float(ra.loc[chosen, "E_C"]), "change_chosen": np.nan, "se_change_chosen": np.nan,
                "change_unhedged": np.nan, "se_change_unhedged": np.nan, "verdict": ""})
    d = pd.read_csv(project_path(cfg, "tables") / f"paired_diffs_{fund}.csv")
    ww = [k for k in names if k.startswith("ww_m")][0]
    dd = d[(d.strategy_a == "ntb_network") & (d.strategy_b == ww)].iloc[0]
    ref["L_net_minus_L_ww"], ref["se_net_minus_ww"] = float(dd["L_a_minus_L_b"]), float(dd["se_paired"])
    for c_ in ra.columns:
        if c_.startswith("P_") and c_ != "P_star":
            ref[c_] = float(ra.loc[chosen, c_])
    ref["verdict"] = verdict(ref, ref["P"], cfg["robust"]["material_change"])
    rows.append(ref)

    # Base (seed_robust, desk filter): shocks for 2n paths, first n are the base; all CRN worlds reuse them.
    big = max(rc["n_paths_variants"])
    z = draw_shocks(make_rng(cfg, "seed_robust"), big, N, "t", nu=base_p["nu"])
    dummy = make_rng(cfg, "seed_robust")  # not used when z is passed
    paths = generate_paths(cfg, fund, dummy, n_paths=n, z=z[:n], hedger=base_p)
    base_out = run_strategies(cfg, fund, paths, pols)
    base = add("base", "base (GJR-t, desk filter)", "GJR-t as fitted; hedge vol from the desk's filter", base_out)

    # Exercise-rule variants on the base paths (CRN).
    lvl = rc["exercise_level"]
    add("exercise", "never early", "holder never exercises early (European-style)",
        run_strategies(cfg, fund, paths, pols, exercise="never"), base, paired=True)
    add("exercise", f"exercise at I <= {lvl:g}", f"holder exercises as soon as I_t <= {lvl:g}",
        run_strategies(cfg, fund, paths, pols, exercise=f"level:{lvl}"), base, paired=True)
    from .pricer import load_tables

    tab0 = load_tables(cfg, fund)
    for m in rc["bound_vol_mult"]:
        bd = bounds_from_paths(paths, tab0, m, K)
        add("exercise", f"boundary at {m - 1:+.0%} vol", f"holder's boundary b_t computed at sigma_bar x {m:g}",
            run_strategies(cfg, fund, paths, pols, bound=bd), base, paired=True)
    del paths

    # Precision: number of paths (nested in the same draws), pricer grid and vol levels.
    for nv in rc["n_paths_variants"]:
        if nv < n:
            add("precision", f"{nv:,} paths", f"first {nv:,} of the base paths", _slice(base_out, slice(0, nv)),
                base, nested=True)
        elif nv > n:
            p2 = generate_paths(cfg, fund, dummy, n_paths=nv - n, z=z[n:nv], hedger=base_p)
            out2 = _concat(base_out, run_strategies(cfg, fund, p2, pols))
            del p2
            add("precision", f"{nv:,} paths", f"base paths plus {nv - n:,} more from the same draws", out2, base,
                nested=True)
    for tag, kw, desc in ((f"_n{rc['pricer_n_logI']}", {"n_logI": rc["pricer_n_logI"]},
                           f"pricer grid {rc['pricer_n_logI']} nodes in ln I (base {cfg['pricer']['n_logI']})"),
                          (f"_v{rc['pricer_n_vol_levels']}", {"n_levels": rc["pricer_n_vol_levels"]},
                           f"pricer {rc['pricer_n_vol_levels']} vol levels (base {cfg['pricer']['n_vol_levels']})")):
        tab = pricer_variant(cfg, fund, tag, **kw)
        pv = generate_paths(cfg, fund, dummy, n_paths=n, z=z[:n], tab=tab, hedger=base_p)
        add("precision", desc.split(" (")[0], desc, run_strategies(cfg, fund, pv, pols), base, paired=True)
        del pv, tab

    # Vol stress: sigma_1 and sigma_L scaled (omega by the square), same shocks.
    for k in rc["vol_stress"]:
        ps = dict(base_p, omega=base_p["omega"] * k * k, sigma1=base_p["sigma1"] * k,
                  sigma2_L=base_p["sigma2_L"] * k * k)
        pv = generate_paths(cfg, fund, dummy, n_paths=n, z=z[:n], params=ps, hedger=base_p)
        add("vol stress", f"vol x {k:g}", f"true sigma_1 and sigma_L x {k:g} (omega x {k * k:g}); desk keeps its model",
            run_strategies(cfg, fund, pv, pols), base, paired=True)
        del pv
    del z

    # Shock distribution: filtered historical simulation (bootstrapped z_hat, re-centred, unit variance).
    pool = load_residuals(cfg, fund)["z_hat"].to_numpy()
    pv = generate_paths(cfg, fund, make_rng(cfg, "seed_robust"), n_paths=n, kind="fhs", pool=pool, hedger=base_p)
    add("shocks", "FHS (bootstrapped residuals)", "GJR recursion with bootstrapped standardised residuals",
        run_strategies(cfg, fund, pv, pols), base)
    del pv

    # Constant-vol worlds (lognormal, the pricer's own dynamics) at historical vols.
    gv = pd.read_csv(project_path(cfg, "tables") / "gbm_vols.csv")
    for est in ("GBM full sample", "GBM 1y"):
        s = float(gv[(gv.fund == fund) & (gv.estimator == est)]["daily_vol"].iloc[0])
        pv = generate_paths(cfg, fund, make_rng(cfg, "seed_robust"), n_paths=n, kind="gbm", gbm_s=s, hedger=base_p)
        add("constant vol", f"{est} ({s * ANN:.0%}/yr)", f"lognormal constant vol {s * ANN:.1%}/yr",
            run_strategies(cfg, fund, pv, pols), base)
        del pv

    # Estimation window: GJR-t refit on the last 5y / 10y before the cutoff.
    cut = pd.Timestamp(cfg["data_cutoff"])
    for yrs in rc["window_years"]:
        _, pw = fit_fund(cfg, fund, start=cut - pd.DateOffset(years=yrs))
        zw = draw_shocks(make_rng(cfg, "seed_robust"), n, N, "t", nu=pw["nu"])
        pv = generate_paths(cfg, fund, dummy, n_paths=n, z=zw, params=pw, hedger=base_p)
        add("window", f"GJR refit last {yrs}y",
            f"world = GJR-t refit on {pw['sample_first']}..{pw['sample_last']} (sigma_1 {pw['sigma1'] * ANN:.0%}, "
            f"sigma_L {np.sqrt(pw['sigma2_L']) * ANN:.0%}/yr, persistence {pw['phi']:.3f})",
            run_strategies(cfg, fund, pv, pols), base)
        del pv, zw

    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------------------------
# Loss attribution on the base test paths (Phase 8 paths, chosen strategy)
# ----------------------------------------------------------------------------------------------
def path_features(paths: dict, tau: np.ndarray, cfg: dict) -> pd.DataFrame:
    rc = cfg["robust"]
    I, dl, du, r = paths["I"], paths["delta"], paths["du"], paths["r"]
    n, N1 = I.shape
    N = N1 - 1
    eps = (I[:, 1:] + dl[:, 1:]) / (I[:, :-1] * np.exp(r * du)[None, :]) - 1.0  # return into close j+1
    step_alive = np.arange(1, N + 1)[None, :] <= tau[:, None].astype(int)
    e = np.where(step_alive, eps, np.nan)
    j_big = np.nanargmax(np.abs(e), 1)
    close_alive = np.arange(N1)[None, :] < tau[:, None].astype(int)
    sig = np.where(close_alive, paths["sig"].astype(float), np.nan)
    late = np.arange(N1)[None, :] >= int(np.ceil(2 * N / 3))
    lnK = np.abs(np.log(I / paths["K"]))
    lnB = np.log(paths["B"] / I)
    return pd.DataFrame({
        "largest_fall": -np.nanmin(e, 1), "largest_rise": np.nanmax(e, 1),
        "move_on_biggest_day": e[np.arange(n), j_big],
        "max_vol_ann": np.nanmax(sig, 1) * ANN, "vol_jump": np.nanmax(sig, 1) / paths["sig"][:, 0],
        "days_near_K_last_third": (close_alive & late & (lnK < rc["near_K_logdist"])).sum(1),
        "days_near_B": (close_alive & (lnB < rc["near_B_logdist"])).sum(1),
        "tau": tau.astype(int),
    })


def attribution_fund(cfg: dict, fund: str) -> tuple[pd.DataFrame, dict]:
    from .evaluate import paths_fingerprint

    P, gam, rc = cfg["funds"][fund]["P"], cfg["gamma"], cfg["robust"]
    chosen = chosen_strategy(cfg, fund)
    paths = generate_paths(cfg, fund, make_rng(cfg, "seed_test"))
    c10 = pd.read_csv(project_path(cfg, "tables") / "eval_c10.csv").set_index("fund")
    assert paths_fingerprint(paths) == c10.loc[fund, "paths_fingerprint"], "attribution paths differ from Phase 8"
    pol = {p.name: p for p in fixed_strategies(cfg, fund)}[chosen]
    res = simulate_account(paths, pol, P, cfg["c"])
    X = res["W"] - P
    G, Ct, Dp = res["G"], res["Ctilde"], res["disc_payoff"]
    assert np.abs(X - (G - Ct - Dp)).max() < 1e-10
    feats = path_features(paths, res["tau"], cfg)
    feats["X"], feats["exit"] = X, res["exit"]
    rows = []

    def add(section, item, **v):
        rows.append({"fund": fund, "strategy": chosen, "section": section, "item": item, **v})

    # 1. X by exit type
    xm, ss = X.mean(), np.sum((X - X.mean()) ** 2)
    q = np.quantile(X, rc["tail_quantile"])
    worst = X <= q
    for code, nm in EXIT_NAMES.items():
        g = res["exit"] == code
        add("by_exit", nm, n=int(g.sum()), share=float(g.mean()), mean_X=float(X[g].mean()) if g.any() else np.nan,
            sd_X=float(X[g].std()) if g.sum() > 1 else np.nan,
            share_of_var=float(np.sum((X[g] - xm) ** 2) / ss), share_of_worst=float((g & worst).sum() / worst.sum()))
    # 2. variance decomposition X = G - C~ - D_tau payoff
    cv = np.cov(np.vstack([G, Ct, Dp]), bias=True)
    vX = float(X.var())
    terms = {"Var(G) hedge gains": cv[0, 0], "Var(C~) trading costs": cv[1, 1], "Var(D payoff) payoff": cv[2, 2],
             "-2 Cov(G, C~)": -2 * cv[0, 1], "-2 Cov(G, D payoff)": -2 * cv[0, 2], "+2 Cov(C~, D payoff)": 2 * cv[1, 2]}
    for k, v in terms.items():
        add("variance_decomposition", k, value=float(v), share_of_var=float(v / vX))
    add("variance_decomposition", "Var(X) total", value=vX, share_of_var=float(sum(terms.values()) / vX))
    add("variance_decomposition", "corr(G, D payoff)", value=float(cv[0, 2] / np.sqrt(cv[0, 0] * cv[2, 2])))
    # 3. worst 1% vs median paths
    rk = pd.Series(X).rank(pct=True).to_numpy()
    med = np.abs(rk - 0.5) <= 0.005
    for f in ("largest_fall", "largest_rise", "move_on_biggest_day", "max_vol_ann", "vol_jump",
              "days_near_K_last_third", "days_near_B", "tau"):
        add("worst_vs_median", f, worst_1pct=float(feats[f][worst].median()), median_paths=float(feats[f][med].median()),
            all_paths=float(feats[f].median()), worst_1pct_mean=float(feats[f][worst].mean()),
            median_paths_mean=float(feats[f][med].mean()), all_paths_mean=float(feats[f].mean()))
    add("worst_vs_median", "X", worst_1pct=float(np.median(X[worst])), median_paths=float(np.median(X[med])),
        all_paths=float(np.median(X)))
    # 4. X conditional on the largest one-day fall
    fall = feats["largest_fall"].to_numpy()
    edges = np.quantile(fall, [0, 0.5, 0.9, 0.99, 0.999, 1.0])
    for a, b, pa, pb in zip(edges[:-1], edges[1:], (0, 50, 90, 99, 99.9), (50, 90, 99, 99.9, 100)):
        g = (fall >= a) & (fall <= b)
        add("by_largest_fall", f"pct {pa:g}-{pb:g}: fall {a:.1%}-{b:.1%}", n=int(g.sum()), mean_X=float(X[g].mean()),
            sd_X=float(X[g].std()), p_worst_1pct=float(worst[g].mean()))
    # 5. SE cross-check: delta method on these paths vs the Phase 8 bootstrap
    L, psi = L_and_psi(res["W"], gam)
    ra = pd.read_csv(project_path(cfg, "tables") / f"results_all_{fund}.csv").set_index("strategy")
    add("se_check", "se(P*) delta method vs Phase 8 bootstrap", value=se_psi(psi),
        reference=float(ra.loc[chosen, "se_P_star"]), P_star=P + L, P_star_phase8=float(ra.loc[chosen, "P_star"]))
    # 6. conclusion in plain words
    g90, g99 = np.quantile(fall, [0.9, 0.99])
    vj99 = np.quantile(feats["vol_jump"], 0.99)
    p_small, p_big = worst[fall <= g90].mean(), worst[fall > g99].mean()
    sh_big = (worst & (fall > g99)).sum() / worst.sum()
    p_vj = worst[feats["vol_jump"].to_numpy() > vj99].mean()
    wv = {r["item"]: r for r in rows if r["section"] == "worst_vs_median"}
    nk = wv["days_near_K_last_third"]
    text = (f"{fund}, {chosen}: the hedge works when moves are diffusive. On paths whose largest one-day fall stays "
            f"below {g90:.1%} (90% of paths) only {p_small:.2%} of outcomes are in the worst 1%. It does not protect "
            f"against gaps: on the 1% of paths with a one-day fall above {g99:.1%}, {p_big:.0%} end in the worst 1% "
            f"(they are {sh_big:.0%} of the worst 1%). Vol spikes matter too: paths whose vol rises above "
            f"{vj99:.1f}x its starting level (top 1%) end in the worst 1% {p_vj:.0%} of the time. Worst-1% paths have a "
            f"median peak vol of {wv['max_vol_ann']['worst_1pct']:.0%}/yr vs {wv['max_vol_ann']['median_paths']:.0%} "
            f"for median outcomes, and spend on average {nk['worst_1pct_mean']:.1f} vs {nk['median_paths_mean']:.1f} "
            f"days within 5% of K in the last third of the contract.")
    add("conclusion", "plain words", text=text)
    print("  " + text, flush=True)
    return pd.DataFrame(rows), {"paths": paths, "res": res, "feats": feats, "worst": worst, "q": q, "chosen": chosen}


# ----------------------------------------------------------------------------------------------
# Figures
# ----------------------------------------------------------------------------------------------
def plot_tail_paths(cfg: dict, fund: str, a: dict) -> None:
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    from .plotting import NEUTRAL, SERIES, SMALL, TEXT_2, WIDTH, apply_style, panel_label, save_fig, strategy_label

    apply_style()
    paths, feats, X = a["paths"], a["feats"], a["feats"]["X"].to_numpy()
    k = cfg["robust"]["n_tail_paths_plot"]
    order = np.argsort(X)
    worst_idx = order[:k]
    mid = order[len(X) // 2 - k // 2: len(X) // 2 - k // 2 + k]
    tau = feats["tau"].to_numpy()
    t = np.arange(paths["I"].shape[1])
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(WIDTH, 4.8), sharex=True, gridspec_kw={"height_ratios": [3, 2]})
    for idx, col, lw in ((mid, NEUTRAL, 0.6), (worst_idx, SERIES[1], 0.8)):
        for i in idx:
            m = t <= tau[i]
            ax1.plot(t[m], paths["I"][i, m], color=col, lw=lw, alpha=0.85)
            ax2.plot(t[m], paths["sig"][i, m] * ANN, color=col, lw=lw, alpha=0.85)
    for lev, lab in ((paths["K"], f"$K$ = {paths['K']:g}"), (paths["B"], f"$B$ = {paths['B']:g}")):
        ax1.axhline(lev, color=TEXT_2, lw=0.7, ls="--")
        ax1.annotate(lab, (1.0, lev), xycoords=("axes fraction", "data"), xytext=(3, 0), textcoords="offset points",
                     va="center", color=TEXT_2, fontsize=SMALL)
    ax1.set_ylabel("index level $I_t$")
    ax2.set_ylabel(r"volatility $\sigma_{t+1}$ (p.a.)")
    ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0%}"))
    ax2.set_xlabel(r"trading day $t$ (each path drawn until it ends at $\tau$)")
    handles = [Line2D([], [], color=SERIES[1], lw=1.0, label=f"{k} worst outcomes (lowest $X$)"),
               Line2D([], [], color=NEUTRAL, lw=1.0, label=f"{k} median outcomes")]
    ax1.legend(handles=handles, loc="lower left", frameon=True, facecolor="white", edgecolor="none", framealpha=0.9)
    panel_label(ax1, "(a)")
    panel_label(ax2, "(b)")
    fig.suptitle(f"{fund}: worst vs median test paths under the proposed hedge ({strategy_label(a['chosen'])})",
                 x=0.01, ha="left")
    fig.tight_layout()
    save_fig(cfg, fig, f"tail_paths_{fund}")


def plot_error_vs_gap(cfg: dict, fund: str, a: dict) -> None:
    import matplotlib.pyplot as plt
    from matplotlib.ticker import LogLocator

    from .plotting import NEUTRAL, SERIES, SMALL, TEXT_2, WIDTH, apply_style, num, panel_label, save_fig, strategy_label

    apply_style()
    feats, worst, q = a["feats"], a["worst"], a["q"]
    X = feats["X"].to_numpy()
    rng = np.random.default_rng(0)  # plotting subsample only; no estimate depends on it
    sub = rng.choice(len(X), size=min(20_000, len(X)), replace=False)
    fig, axes = plt.subplots(1, 2, figsize=(WIDTH, 2.9), sharey=True)
    for k, (ax, f, lab) in enumerate(((axes[0], "largest_fall", "largest one-day fall while alive"),
                                      (axes[1], "max_vol_ann", "peak volatility while alive (p.a.)"))):
        x = feats[f].to_numpy()
        s = sub[~worst[sub]]
        ax.scatter(x[s], X[s], s=1.5, color=NEUTRAL, alpha=0.3, lw=0, rasterized=True,
                   label="other paths (20,000 shown)")
        w = np.flatnonzero(worst)
        ax.scatter(x[w], X[w], s=2.5, color=SERIES[1], alpha=0.8, lw=0, rasterized=True,
                   label="worst 1% (all)")
        edges = np.quantile(x, np.linspace(0, 1, 41))
        mids, meds = [], []
        for a_, b_ in zip(edges[:-1], edges[1:]):
            g = (x >= a_) & (x <= b_)
            mids.append(np.median(x[g]))
            meds.append(np.median(X[g]))
        ax.plot(mids, meds, color=SERIES[0], lw=1.4, label="median $X$ by quantile bin")
        ax.axhline(q, color=TEXT_2, lw=0.7, ls=":")
        ax.set_xlabel(lab)
        ax.set_xscale("log")  # before the formatters: set_xscale resets them
        ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v * 100:g}%"))
        ax.xaxis.set_minor_formatter(plt.NullFormatter())
        if f == "max_vol_ann":  # range spans less than a decade: label 1-2-5 steps
            ax.xaxis.set_major_locator(LogLocator(base=10, subs=(1.0, 2.0, 5.0)))
        panel_label(ax, f"({'ab'[k]})")
    axes[0].annotate(f"worst-1% threshold $X$ = {num(q)}", (0.02, q), xycoords=("axes fraction", "data"),
                     xytext=(0, -10), textcoords="offset points", color=TEXT_2, fontsize=SMALL)
    axes[0].set_ylabel(r"$X = W - P$  (\$ per contract)")
    axes[0].set_ylim(X.min() - 0.5, np.quantile(X, 0.9995) + 0.5)  # every worst-1% path is inside the frame
    hl = axes[0].get_legend_handles_labels()
    fig.legend(*hl, loc="lower center", ncol=3, markerscale=4, bbox_to_anchor=(0.5, -0.01))
    fig.suptitle(f"{fund}: outcome vs gap size and volatility peak, proposed hedge ({strategy_label(a['chosen'])})",
                 x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    save_fig(cfg, fig, f"error_vs_gap_{fund}")


# ----------------------------------------------------------------------------------------------
# Stage
# ----------------------------------------------------------------------------------------------
def reverdict(cfg: dict) -> None:
    """Recompute the verdict strings of saved robustness tables (text only; numbers unchanged)."""
    for fund in tickers(cfg):
        path = project_path(cfg, "tables") / f"robustness_{fund}.csv"
        df = pd.read_csv(path, float_precision="round_trip")  # exact parse: re-saving must not move a bit
        df["verdict"] = [verdict(r, r["P"], cfg["robust"]["material_change"]) for r in df.to_dict("records")]
        save_table(cfg, df, f"robustness_{fund}")


def run(cfg: dict) -> None:
    for fund in tickers(cfg):
        print(f"\n== {fund}: robustness (hedge fixed, world varies)", flush=True)
        df = robustness_fund(cfg, fund)
        save_table(cfg, df, f"robustness_{fund}")
        print(f"\n== {fund}: loss attribution", flush=True)
        att, a = attribution_fund(cfg, fund)
        save_table(cfg, att, f"attribution_{fund}")
        plot_tail_paths(cfg, fund, a)
        plot_error_vs_gap(cfg, fund, a)
        del a
