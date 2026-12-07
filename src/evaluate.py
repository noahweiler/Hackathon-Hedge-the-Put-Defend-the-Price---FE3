"""Phase 8 — evaluation on the test seed (brief §6 items 2 and 3).

All strategies run on the SAME 100k test paths (common random numbers). For each fund x strategy:
E[C], SD(W), E[W], L, P*, P, margin P - P*, with standard errors (analytic for means; paired bootstrap,
`eval.n_boot` resamples, for SD, L, P*, and for differences in L between strategies).
Note P* = P + L, so the margin P - P* = -L and "premium enough" <=> L <= 0.
"""
from __future__ import annotations

import hashlib

import numpy as np
import pandas as pd

from .account import EXIT_NAMES, simulate_account
from .config import make_rng, project_path, tickers
from .simulate import generate_paths
from .strategies import DeltaK, Unhedged, WWBand
from .utils import save_table


def chosen_m(cfg: dict, fund: str) -> float:
    bt = pd.read_csv(project_path(cfg, "tables") / f"band_tuning_{fund}.csv")
    return float(bt.loc[bt["chosen"], "m"].iloc[0])


def describe(name: str, cfg: dict, fund: str) -> str:
    if name == "unhedged":
        return "No hedge (H_t = 0)"
    if name.startswith("delta_k"):
        k = int(name[len("delta_k"):])
        return f"Hold Δ units of the fund (short), rebalanced every {k} trading day{'s' if k > 1 else ''}"
    if name.startswith("ww_m"):
        return (f"Short the fund, trading only when the position leaves a Whalley–Wilmott no-trade band around Δ "
                f"(multiplier m = {float(name[4:]):g})")
    if name == "ntb_network":
        return ("Short the fund, trading only when the position leaves a no-trade band around Δ whose width is set "
                "by a trained neural network (inputs: time, moneyness, distance to knock-out, Δ, Γ, vol, position)")
    return name


def strategy_set(cfg: dict, fund: str, include_network: bool = True, all_m: bool = False) -> list:
    c, gam = cfg["c"], cfg["gamma"]
    pols = [Unhedged()] + [DeltaK(k) for k in cfg["delta_k"]]
    ms = cfg["band"]["m_grid"] if all_m else [chosen_m(cfg, fund)]
    pols += [WWBand(m, c, gam) for m in ms]
    if include_network and (project_path(cfg, "models") / f"ntb_{fund}.pt").exists():
        from .network import NTBPolicy

        pols.append(NTBPolicy(cfg, fund))
    return pols


def metrics_with_se(Ws: dict[str, np.ndarray], Cs: dict[str, np.ndarray], P: float, gamma: float,
                    rng: np.random.Generator, n_boot: int) -> pd.DataFrame:
    names = list(Ws)
    n = len(next(iter(Ws.values())))
    W = np.stack([Ws[k] for k in names])  # (S, n)
    boot = {"SD_W": [], "L": [], "P_star": []}
    for _ in range(n_boot):
        idx = rng.integers(0, n, n)
        Wb = W[:, idx]
        m, v = Wb.mean(1), Wb.var(1)
        boot["SD_W"].append(np.sqrt(v))
        boot["L"].append(-m + 0.5 * gamma * v)
        boot["P_star"].append(P - m + 0.5 * gamma * v)
    rows = []
    for j, k in enumerate(names):
        w, cst = Ws[k], Cs[k]
        L = float(-w.mean() + 0.5 * gamma * w.var())
        rows.append({"strategy": k, "E_C": cst.mean(), "se_E_C": cst.std(ddof=1) / np.sqrt(n),
                     "SD_W": w.std(), "se_SD_W": float(np.std([b[j] for b in boot["SD_W"]], ddof=1)),
                     "E_W": w.mean(), "se_E_W": w.std(ddof=1) / np.sqrt(n),
                     "L": L, "se_L": float(np.std([b[j] for b in boot["L"]], ddof=1)),
                     "P_star": P + L, "se_P_star": float(np.std([b[j] for b in boot["P_star"]], ddof=1)),
                     "P": P, "margin_P_minus_Pstar": -L})
    L_boot = np.array(boot["L"])  # (n_boot, S)
    return pd.DataFrame(rows), L_boot, names


def paired_differences(df: pd.DataFrame, L_boot: np.ndarray, names: list[str]) -> pd.DataFrame:
    rows = []
    for a in range(len(names)):
        for b in range(len(names)):
            if a == b:
                continue
            d = float(df.loc[a, "L"] - df.loc[b, "L"])
            se = float(np.std(L_boot[:, a] - L_boot[:, b], ddof=1))
            rows.append({"strategy_a": names[a], "strategy_b": names[b], "L_a_minus_L_b": d, "se_paired": se,
                         "z": d / se if se > 0 else np.nan})
    return pd.DataFrame(rows)


def paths_fingerprint(paths: dict) -> str:
    h = hashlib.sha256()
    for k in ("I", "delta", "bound"):
        h.update(np.ascontiguousarray(paths[k]).tobytes())
    return h.hexdigest()[:16]


def evaluate_fund(cfg: dict, fund: str, seed_name: str = "seed_test", paths: dict | None = None,
                  include_network: bool = True, all_m: bool = True, keep: tuple = ()) -> dict:
    P, gam, c = cfg["funds"][fund]["P"], cfg["gamma"], cfg["c"]
    paths = paths or generate_paths(cfg, fund, make_rng(cfg, seed_name))
    fp = paths_fingerprint(paths)
    Ws, Cs, res_keep, ev = {}, {}, {}, None
    for pol in strategy_set(cfg, fund, include_network, all_m):
        res = simulate_account(paths, pol, P, c)
        err = float(np.abs(res["W"] - res["W_disc"]).max())
        if err >= 1e-10:
            raise AssertionError(f"C7 failed for {fund}/{pol.name}: {err}")
        if ev is None:
            ev = (res["tau"].copy(), res["exit"].copy())
        same = bool(np.array_equal(ev[0], res["tau"]) and np.array_equal(ev[1], res["exit"]))
        if not same:
            raise AssertionError(f"C10 failed: {pol.name} saw different exit events")
        Ws[pol.name], Cs[pol.name] = res["W"], res["C"]
        if pol.name in keep or "all" in keep:
            res_keep[pol.name] = res
    return {"Ws": Ws, "Cs": Cs, "tau": ev[0], "exit": ev[1], "fingerprint": fp, "res": res_keep, "paths": paths}


def go_no_go(tab: pd.DataFrame, diffs: pd.DataFrame, ww_name: str) -> tuple[str, str]:
    """Plan rule (D14): the network is the proposed hedge iff its test L is <= the WW band's L within 2 SE
    (L_net - L_ww <= 2 SE of the paired difference); otherwise the WW band."""
    if "ntb_network" not in set(tab["strategy"]):
        return ww_name, "network not available"
    d = diffs[(diffs.strategy_a == "ntb_network") & (diffs.strategy_b == ww_name)].iloc[0]
    if d["L_a_minus_L_b"] <= 2 * d["se_paired"]:
        sig = "significantly better" if d["L_a_minus_L_b"] < -2 * d["se_paired"] else "not significantly different"
        return "ntb_network", (f"network L - WW L = {d['L_a_minus_L_b']:+.4f} (paired SE {d['se_paired']:.4f}, "
                               f"z = {d['z']:+.1f}): network {sig}; proposed per plan rule")
    return ww_name, (f"network L - WW L = {d['L_a_minus_L_b']:+.4f} (paired SE {d['se_paired']:.4f}): worse by more "
                     f"than 2 SE; WW band proposed")


def run(cfg: dict) -> pd.DataFrame:
    gam = cfg["gamma"]
    summ, c10_rows = [], []
    for fund in tickers(cfg):
        P = cfg["funds"][fund]["P"]
        ev = evaluate_fund(cfg, fund, keep=("unhedged",))
        rng = make_rng(cfg, "seed_boot")
        tab, L_boot, names = metrics_with_se(ev["Ws"], ev["Cs"], P, gam, rng, cfg["eval"]["n_boot"])
        diffs = paired_differences(tab, L_boot, names)
        tau, ex = ev["tau"], ev["exit"]
        for k, nm in EXIT_NAMES.items():
            tab[f"P_{nm.replace(' ', '_').replace('-', '_')}"] = float((ex == k).mean())
        tab["mean_tau"] = float(tau.mean())
        tab["description"] = [describe(s, cfg, fund) for s in tab["strategy"]]
        tab.insert(0, "fund", fund)
        tab["test_paths_fingerprint"] = ev["fingerprint"]
        m_star = chosen_m(cfg, fund)
        ww_name = f"ww_m{m_star:g}"
        chosen, reason = go_no_go(tab, diffs, ww_name)
        core = tab[tab["strategy"].isin(["unhedged", *[f"delta_k{k}" for k in cfg["delta_k"]], ww_name,
                                          "ntb_network"])].copy()
        core["chosen"] = core["strategy"] == chosen
        save_table(cfg, core.drop(columns=["test_paths_fingerprint"]), f"results_{fund}")
        save_table(cfg, tab, f"results_all_{fund}", md=False)
        save_table(cfg, diffs.assign(fund=fund), f"paired_diffs_{fund}")
        r_ch = tab[tab["strategy"] == chosen].iloc[0]
        r_un = tab[tab["strategy"] == "unhedged"].iloc[0]
        enough = r_ch["P_star"] <= P
        clear = abs(r_ch["margin_P_minus_Pstar"]) > 2 * r_ch["se_P_star"]
        write_again = "yes" if enough else f"no at {P:.2f}; yes at >= {r_ch['P_star']:.2f}"
        summ.append({"fund": fund, "chosen_strategy": chosen, "hedge": describe(chosen, cfg, fund), "P": P,
                     "P_star": r_ch["P_star"], "se_P_star": r_ch["se_P_star"], "margin": r_ch["margin_P_minus_Pstar"],
                     "premium_enough": "yes" if enough else "no",
                     "margin_beyond_2se": "yes" if clear else "no (within simulation noise)",
                     "write_again": write_again, "E_C": r_ch["E_C"], "SD_W": r_ch["SD_W"], "E_W": r_ch["E_W"],
                     "L": r_ch["L"], "unhedged_E_W": r_un["E_W"], "unhedged_SD_W": r_un["SD_W"],
                     "unhedged_L": r_un["L"], "unhedged_P_star": r_un["P_star"], "go_no_go": reason})
        c10_rows.append({"fund": fund, "n_strategies": len(names), "paths_fingerprint": ev["fingerprint"],
                         "identical_exit_events": True})
        plot_frontier(cfg, fund, tab, chosen)
        plot_X_hist(cfg, fund, ev, chosen, P, gam)
        pd.set_option("display.width", 250)
        print(f"\n{fund} (P = {P}): chosen = {chosen} — {reason}")
        print(core[["strategy", "E_C", "SD_W", "se_SD_W", "E_W", "L", "se_L", "P_star", "se_P_star",
                    "margin_P_minus_Pstar"]].round(4).to_string(index=False))
        del ev
    s = pd.DataFrame(summ)
    save_table(cfg, s, "results_summary")
    save_table(cfg, pd.DataFrame(c10_rows), "eval_c10")
    print("\n", s[["fund", "chosen_strategy", "P", "P_star", "se_P_star", "margin", "premium_enough",
                   "margin_beyond_2se", "write_again"]].round(4).to_string(index=False))
    return s


# ----------------------------------------------------------------------------------------------
# Figures
# ----------------------------------------------------------------------------------------------
def plot_frontier(cfg: dict, fund: str, tab: pd.DataFrame, chosen: str) -> None:
    import matplotlib.pyplot as plt

    from .plotting import SERIES, SMALL, TEXT, TEXT_2, WIDTH, apply_style, save_fig

    apply_style()
    fig, ax = plt.subplots(figsize=(WIDTH, 3.6))
    ww = tab[tab["strategy"].str.startswith("ww_m")].copy()
    ww["m"] = ww["strategy"].str[4:].astype(float)
    ww = ww.sort_values("m")
    ax.plot(ww["E_C"], ww["SD_W"], "o-", color=SERIES[0], lw=1.2, ms=4, label="Whalley–Wilmott band, $m$ grid")
    for _, r in ww.iloc[[0, -1]].iterrows():
        ax.annotate(f"$m$ = {r['m']:g}", (r["E_C"], r["SD_W"]), xytext=(5, 3), textcoords="offset points",
                    color=TEXT_2, fontsize=SMALL)
    m_star = chosen_m(cfg, fund)
    r = ww[ww["m"] == m_star].iloc[0]
    ax.plot([r["E_C"]], [r["SD_W"]], "o", ms=9, mfc="none", mec=SERIES[0], mew=1.0,
            label=f"WW band, tuned $m^* = {m_star:g}$")
    dk = tab[tab["strategy"].str.startswith("delta_k")]
    ax.plot(dk["E_C"], dk["SD_W"], "s", color=SERIES[1], ms=5.5, mec="white", mew=0.8,
            label="delta hedge every $k$ days")
    for _, r in dk.iterrows():
        ax.annotate(f"$k$ = {r['strategy'][7:]}", (r["E_C"], r["SD_W"]), xytext=(0, 6), textcoords="offset points",
                    ha="center", color=TEXT_2, fontsize=SMALL)
    if "ntb_network" in set(tab["strategy"]):
        r = tab[tab["strategy"] == "ntb_network"].iloc[0]
        ax.plot([r["E_C"]], [r["SD_W"]], "D", color=SERIES[2], ms=6.5, mec="white", mew=0.8,
                label="no-transaction-band network")
    ch = tab[tab["strategy"] == chosen].iloc[0]
    ax.annotate("proposed", (ch["E_C"], ch["SD_W"]), xytext=(-14, -2), textcoords="offset points", ha="right",
                va="center", color=TEXT, fontsize=SMALL, arrowprops=dict(arrowstyle="-", color=TEXT_2, lw=0.6))
    un = tab[tab["strategy"] == "unhedged"].iloc[0]
    ax.plot([], [], ls="none", label=f"unhedged (off scale): SD($W$) = {un['SD_W']:.2f} at E[$C$] = 0")
    ax.set_xlabel(r"expected trading cost E[$C$]  (\$ per contract)")
    ax.set_ylabel(r"residual risk SD($W$)  (\$ per contract)")
    ax.set_title(f"{fund}: trading cost vs residual risk, 100,000 test paths")
    ax.set_xlim(left=0)
    ax.legend(loc="upper right")
    save_fig(cfg, fig, f"frontier_{fund}")


def plot_X_hist(cfg: dict, fund: str, ev: dict, chosen: str, P: float, gam: float) -> None:
    """Both distributions on one log-density axis over the full range, so the unhedged tail (rare, large losses) and
    the hedged body are visible at once; nothing is clipped or piled."""
    import matplotlib.pyplot as plt

    from .plotting import SERIES, SMALL, TEXT_2, WIDTH, apply_style, num, save_fig, strategy_label

    apply_style()
    Xu = ev["Ws"]["unhedged"] - P
    Xc = ev["Ws"][chosen] - P
    lo = float(np.floor(min(Xu.min(), Xc.min())))
    hi = float(np.ceil(max(Xu.max(), Xc.max())))
    bins = np.arange(lo, hi + 0.25, 0.25)
    fig, ax = plt.subplots(figsize=(WIDTH, 3.4))
    for X, col, lab in ((Xu, SERIES[1], "unhedged"), (Xc, SERIES[0], f"proposed hedge ({strategy_label(chosen)})")):
        Ps = -X.mean() + 0.5 * gam * X.var()
        d, _ = np.histogram(X, bins=bins, density=True)
        d = np.where(d > 0, d, np.nan)
        ax.stairs(d, bins, color=col, lw=1.0, fill=False,
                  label=f"{lab}:  E[$X$] = {num(X.mean())},  SD($X$) = {X.std():.2f},  $P^* = {Ps:.2f}$")
        ax.stairs(np.nan_to_num(d, nan=1e-6), bins, baseline=1e-6, color=col, alpha=0.12, fill=True)
    ax.set_yscale("log")
    ax.set_ylim(1e-5, None)
    ax.axvline(-P, color=TEXT_2, lw=0.7, ls=":")
    ax.annotate(f"$W$ = 0\n(premium $P$ = {P:.2f} used up)", (-P, 0.02), xycoords=("data", "axes fraction"),
                xytext=(-4, 0), textcoords="offset points", va="bottom", ha="right", color=TEXT_2, fontsize=SMALL,
                linespacing=1.15, bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none", alpha=0.85))
    ax.set_xlim(lo, hi)
    ax.set_xlabel(r"writer's result $X = W - P$  (\$ per contract)")
    ax.set_ylabel("density (log scale)")
    ax.set_title(f"{fund}: distribution of the writer's result, 100,000 test paths")
    ax.legend(loc="upper left")
    save_fig(cfg, fig, f"X_hist_{fund}")
