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

    from .plotting import SERIES, TEXT_2, apply_style, save_fig

    apply_style()
    fig, ax = plt.subplots(figsize=(6.8, 4.0))
    ww = tab[tab["strategy"].str.startswith("ww_m")].copy()
    ww["m"] = ww["strategy"].str[4:].astype(float)
    ww = ww.sort_values("m")
    ax.plot(ww["E_C"], ww["SD_W"], "o-", color=SERIES[0], lw=1.5, ms=5, label="WW band, m grid")
    for _, r in ww.iloc[[0, -1]].iterrows():
        ax.annotate(f"m={r['m']:g}", (r["E_C"], r["SD_W"]), xytext=(5, 3), textcoords="offset points",
                    color=TEXT_2, fontsize=8)
    dk = tab[tab["strategy"].str.startswith("delta_k")]
    ax.plot(dk["E_C"], dk["SD_W"], "s", color=SERIES[1], ms=7, mec="white", mew=1.2, label="delta every k days")
    for _, r in dk.iterrows():
        ax.annotate(f"k={r['strategy'][7:]}", (r["E_C"], r["SD_W"]), xytext=(5, -10), textcoords="offset points",
                    color=TEXT_2, fontsize=8)
    if "ntb_network" in set(tab["strategy"]):
        r = tab[tab["strategy"] == "ntb_network"].iloc[0]
        ax.plot([r["E_C"]], [r["SD_W"]], "D", color=SERIES[2], ms=8, mec="white", mew=1.2, label="NTB network")
    ch = tab[tab["strategy"] == chosen].iloc[0]
    ax.annotate("chosen", (ch["E_C"], ch["SD_W"]), xytext=(-12, 14), textcoords="offset points", ha="right",
                color=TEXT_2, fontsize=8.5, arrowprops=dict(arrowstyle="-", color=TEXT_2, lw=0.8))
    un = tab[tab["strategy"] == "unhedged"].iloc[0]
    ax.set_xlabel("expected trading cost E[C] ($ per contract)")
    ax.set_ylabel("SD(W) ($ per contract)")
    ax.set_title(f"{fund}: cost vs residual risk (test seed); unhedged SD(W) = {un['SD_W']:.2f} at E[C] = 0")
    ax.set_xlim(left=0)
    ax.legend(loc="upper right")
    save_fig(cfg, fig, f"frontier_{fund}")


def plot_X_hist(cfg: dict, fund: str, ev: dict, chosen: str, P: float, gam: float) -> None:
    import matplotlib.pyplot as plt

    from .plotting import SERIES, TEXT_2, apply_style, save_fig

    apply_style()
    Xu = ev["Ws"]["unhedged"] - P
    Xc = ev["Ws"][chosen] - P
    lo, hi = np.quantile(np.concatenate([Xu, Xc]), [0.002, 0.999])
    bins = np.linspace(lo, hi, 120)
    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    for X, col, lab in [(Xu, SERIES[1], "unhedged"), (Xc, SERIES[0], f"chosen hedge ({chosen})")]:
        Ps = -X.mean() + 0.5 * gam * X.var()
        ax.hist(np.clip(X, lo, hi), bins=bins, histtype="step", lw=1.5, color=col, density=True,
                label=f"{lab}: E[X] = {X.mean():.2f}, SD = {X.std():.2f}, P* = {Ps:.2f}")
    ax.axvline(-P, color=TEXT_2, lw=0.8, ls=":")
    ax.annotate(f"X = −P = −{P:.2f}", (-P, 1.0), xycoords=("data", "axes fraction"), xytext=(4, -12),
                textcoords="offset points", color=TEXT_2, fontsize=8)
    ax.set_xlabel("X = W − P ($ per contract; tails beyond the 0.2%/99.9% quantiles piled at the edges)")
    ax.set_ylabel("density")
    ax.set_title(f"{fund}: distribution of X on 100,000 test paths")
    ax.legend(loc="upper left", fontsize=8)
    save_fig(cfg, fig, f"X_hist_{fund}")
