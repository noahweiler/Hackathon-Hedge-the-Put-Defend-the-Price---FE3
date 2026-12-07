"""Phase 11 — the combined book (brief item 6): is the total premium enough for the three contracts together?

Main world: each fund keeps its own GJR-t marginal (Phase 3 parameters, standardised-t shocks with its own nu), and
the three shock streams are joined by a Gaussian copula with the normal-score correlation of the standardised
residuals (`resid_corr.csv`, 5,535 common dates). Each fund's marginal distribution is therefore the Phase 8 one,
so the individual P*_i are consistent with the single-contract results.
Robustness world: joint filtered historical simulation. Same-date residual triples (common history since GLD's
inception) are bootstrapped together, which preserves joint tails such as crashes on the same day. Each column is
re-centred and scaled to unit variance on the common sample.
Each contract keeps its own proposed hedge (results_summary.csv), and W_book = sum_i W_i on each path, so
X_book = sum_i X_i and, exactly on the sample (population moments):
    P*_book = -E[X_book] + gamma/2 Var(X_book) = sum_i P*_i + gamma sum_{i<j} Cov(X_i, X_j).
"""
from __future__ import annotations

import itertools

import numpy as np
import pandas as pd
from scipy import stats

from .account import simulate_account
from .config import make_rng, project_path, tickers
from .model import load_params, load_residuals
from .robustness import L_and_psi, se_psi
from .simulate import generate_paths
from .strategies import Unhedged, WWBand
from .utils import save_table


def copula_corr(cfg: dict) -> np.ndarray:
    rc = pd.read_csv(project_path(cfg, "tables") / "resid_corr.csv")
    f = tickers(cfg)
    m = rc[rc["kind"] == "normal scores"].set_index("fund").loc[f, f].to_numpy(dtype=float)
    assert np.allclose(m, m.T) and np.all(np.linalg.eigvalsh(m) > 0)
    return m


def copula_shocks(cfg: dict, n: int, N: int) -> dict[str, np.ndarray]:
    """Standardised-t shocks per fund with Gaussian-copula dependence (seed_book)."""
    f = tickers(cfg)
    C = copula_corr(cfg)
    L = np.linalg.cholesky(C)
    G = make_rng(cfg, "seed_book").standard_normal((n, N, len(f))) @ L.T
    out = {}
    for i, fund in enumerate(f):
        nu = load_params(cfg, fund)["nu"]
        U = stats.norm.cdf(G[..., i])
        out[fund] = stats.t.ppf(U, nu) * np.sqrt((nu - 2.0) / nu)
    return out


def joint_fhs_shocks(cfg: dict, n: int, N: int) -> tuple[dict[str, np.ndarray], dict]:
    f = tickers(cfg)
    zs = pd.concat([load_residuals(cfg, x)["z_hat"].rename(x) for x in f], axis=1, join="inner").dropna()
    zs = (zs - zs.mean()) / zs.std(ddof=0)
    idx = make_rng(cfg, "seed_book").integers(0, len(zs), size=(n, N))
    arr = zs.to_numpy()
    info = {"first": str(zs.index.min().date()), "last": str(zs.index.max().date()), "n_dates": len(zs)}
    return {x: arr[idx, i] for i, x in enumerate(f)}, info


def run_world(cfg: dict, shocks: dict[str, np.ndarray], world: str) -> dict:
    from .evaluate import chosen_m
    from .network import NTBPolicy
    from .robustness import chosen_strategy

    out = {}
    for fund in tickers(cfg):
        P = cfg["funds"][fund]["P"]
        paths = generate_paths(cfg, fund, make_rng(cfg, "seed_book"), n_paths=shocks[fund].shape[0], z=shocks[fund])
        ch = chosen_strategy(cfg, fund)
        pols = {"unhedged": Unhedged(), "ww": WWBand(chosen_m(cfg, fund), cfg["c"], cfg["gamma"])}
        pols["chosen"] = NTBPolicy(cfg, fund) if ch == "ntb_network" else pols["ww"]
        for key, pol in pols.items():
            res = simulate_account(paths, pol, P, cfg["c"])
            if not np.abs(res["W"] - res["W_disc"]).max() < 1e-10:
                raise AssertionError(f"C7 failed in book world {world} {fund} {pol.name}")
            out[(fund, key)] = res["W"] - P
        out[(fund, "_name")] = ch
        del paths
        print(f"  {world}: {fund} done", flush=True)
    return out


def book_tables(cfg: dict, X: dict, world: str, info: str) -> tuple[list, list]:
    f, gam = tickers(cfg), cfg["gamma"]
    Ptot = sum(cfg["funds"][x]["P"] for x in f)
    rows, cov_rows = [], []
    for key, label in (("chosen", "each fund's proposed hedge"), ("ww", "WW band (tuned m) on each fund"),
                       ("unhedged", "unhedged")):
        Xs = {x: X[(x, key)] for x in f}
        Xb = sum(Xs.values())
        Lb, psi = L_and_psi(Xb, gam)  # L of X_book: P*_book = -E[X] + gamma/2 Var(X) = L(X)
        Pst = {x: float(-Xs[x].mean() + 0.5 * gam * Xs[x].var()) for x in f}
        covs = {}
        for a, b in itertools.combinations(f, 2):
            cv = float(np.mean((Xs[a] - Xs[a].mean()) * (Xs[b] - Xs[b].mean())))
            covs[(a, b)] = cv
            cov_rows.append({"world": world, "strategy_set": key, "pair": f"{a}-{b}", "cov_X": cv,
                             "corr_X": cv / (Xs[a].std() * Xs[b].std()), "gamma_cov": gam * cv})
        for x in f:
            cov_rows.append({"world": world, "strategy_set": key, "pair": f"{x} (own)", "cov_X": float(Xs[x].var()),
                             "corr_X": 1.0, "gamma_cov": np.nan, "P_star_i": Pst[x],
                             "se_P_star_i": se_psi(L_and_psi(Xs[x], gam)[1]), "P_i": cfg["funds"][x]["P"],
                             "strategy": X[(x, "_name")] if key == "chosen" else key})
        sum_Pst = sum(Pst.values())
        cov_term = gam * sum(covs.values())
        enough = Lb <= Ptot
        rows.append({"world": world, "world_detail": info, "strategy_set": key, "description": label,
                     "n_paths": len(Xb), "sum_P": Ptot, "P_star_book": Lb, "se_P_star_book": se_psi(psi),
                     "sum_P_star_i": sum_Pst, "gamma_sum_cov": cov_term,
                     "identity_gap": Lb - (sum_Pst + cov_term), "margin_sum_P_minus_P_star_book": Ptot - Lb,
                     "E_X_book": float(Xb.mean()), "SD_X_book": float(Xb.std()),
                     "diversification_vs_sum_P_star_i": sum_Pst - Lb,
                     "premium_enough": "yes" if enough else "no",
                     "write_again": "yes" if enough else f"no at {Ptot:.2f}; yes at >= {Lb:.2f}"})
    return rows, cov_rows


def book_backtest(cfg: dict) -> pd.DataFrame:
    """Historical check: sum of the three contracts' realised X on common start dates (Phase 10 tables)."""
    from .evaluate import chosen_m

    f = tickers(cfg)
    T = project_path(cfg, "tables")
    bts = {x: pd.read_csv(T / f"backtest_{x}.csv") for x in f}
    Ptot = sum(cfg["funds"][x]["P"] for x in f)
    sets = [("proposed hedge (2026 network, in-sample)", "insample", {x: "ntb_network" for x in f}),
            ("WW band (out-of-sample vol, in-sample m)", "oos", {x: f"ww_m{chosen_m(cfg, x):g}" for x in f}),
            ("unhedged (in-sample boundary)", "insample", {x: "unhedged" for x in f})]
    rows = []
    for label, variant, strat in sets:
        parts = []
        for x in f:
            b = bts[x]
            s_ = b[(b.variant == variant) & (b.strategy == strat[x])][["start", "X"]].set_index("start")
            parts.append(s_.rename(columns={"X": f"X_{x}"}))
        j = pd.concat(parts, axis=1, join="inner").dropna()
        Xb = j.sum(axis=1)
        corr = j.corr()
        cov = j.cov(ddof=0)  # population moments, so the identity below is exact
        gcov = cfg["gamma"] * sum(cov.loc[a, b] for a, b in itertools.combinations(j.columns, 2))
        sum_pi = sum(float(-j[c].mean() + 0.5 * cfg["gamma"] * j[c].var(ddof=0)) for c in j.columns)
        rows.append({"strategy_set": label, "variant": variant, "n_common_starts": len(j),
                     "first_start": j.index.min(), "last_start": j.index.max(),
                     "realised_mean_X_book": Xb.mean(), "realised_SD_X_book": Xb.std(),
                     "historical_P_star_book": float(-Xb.mean() + 0.5 * cfg["gamma"] * Xb.var(ddof=0)),
                     "historical_sum_P_star_i": sum_pi, "historical_gamma_sum_cov": float(gcov),
                     "realised_corr_VTI_XLK": corr.loc["X_VTI", "X_XLK"], "realised_corr_VTI_GLD": corr.loc["X_VTI", "X_GLD"],
                     "realised_corr_GLD_XLK": corr.loc["X_GLD", "X_XLK"],
                     "frac_book_W_negative": float((Xb < -Ptot).mean()),
                     "worst_X_book": Xb.min(), "worst_start": Xb.idxmin()})
    return pd.DataFrame(rows)


def plot_book(cfg: dict) -> None:
    """book_premium: P*_book = sum of own P*_i + gamma sum Cov against sum P, per world and hedge set.
    book_correlation: correlation of hedged outcomes X_i, X_j per pair: model worlds vs history, with the daily
    shock correlation the model starts from as a grey reference. Notes that belong in a caption (unhedged book
    values, sample sizes, SEs) are in outputs/figures_report/README.md, written by the report stage."""
    import matplotlib.pyplot as plt

    from .plotting import NEUTRAL, SERIES, SMALL, TEXT, TEXT_2, WIDTH, apply_style, num, save_fig

    apply_style()
    T = project_path(cfg, "tables")
    f = tickers(cfg)
    book = pd.read_csv(T / "book.csv")
    cov = pd.read_csv(T / "book_cov.csv")
    bb = pd.read_csv(T / "book_backtest.csv")
    sumP = float(book["sum_P"].iloc[0])
    fund_col = {x: SERIES[i] for i, x in enumerate(f)}

    # ---- Figure 1: premium decomposition ---------------------------------------------------------
    bars = [("gaussian copula", "chosen", "proposed hedges\n(network)"), ("gaussian copula", "ww", "WW band"),
            ("joint FHS", "chosen", "proposed hedges\n(network)"), ("joint FHS", "ww", "WW band")]
    xs = [0.0, 1.0, 2.6, 3.6]
    fig, ax = plt.subplots(figsize=(WIDTH, 4.0))
    for x, (w, ss, lab) in zip(xs, bars):
        own = cov[(cov.world == w) & (cov.strategy_set == ss) & cov["pair"].str.endswith("(own)")]
        g = cov[(cov.world == w) & (cov.strategy_set == ss) & ~cov["pair"].str.endswith("(own)")]
        row = book[(book.world == w) & (book.strategy_set == ss)].iloc[0]
        bottom = 0.0
        for fund in f:
            v = float(own[own["pair"] == f"{fund} (own)"]["P_star_i"].iloc[0])
            ax.bar(x, v, 0.6, bottom=bottom, color=fund_col[fund], edgecolor="white", linewidth=1.0,
                   label=f"{fund}: own $P^*_i$" if x == 0 else None)
            if x in (0.0, 2.6):
                ax.text(x, bottom + v / 2, f"{v:.2f}", ha="center", va="center", color="white", fontsize=SMALL)
            bottom += v
        gc = float(g["gamma_cov"].sum())
        ax.bar(x, gc, 0.6, bottom=bottom, color=NEUTRAL, edgecolor="white", linewidth=1.0,
               label=r"$\gamma\,\Sigma_{i<j}\,\mathrm{Cov}(X_i, X_j)$: co-movement" if x == 0 else None)
        ax.text(x + 0.33, bottom + gc / 2, f"+{gc:.2f}", ha="left", va="center", color=TEXT_2, fontsize=SMALL)
        tot, se = float(row["P_star_book"]), float(row["se_P_star_book"])
        assert abs(bottom + gc - tot) < 1e-9
        ok = tot <= sumP
        ax.text(x, max(tot, sumP) + 0.3, f"{tot:.2f}\n{'enough' if ok else 'not enough'} ({num(sumP - tot, '+.2f')})",
                ha="center", va="bottom", color=TEXT, fontsize=8, linespacing=1.15)  # clear of the sum-of-P line
        ax.annotate(lab, (x, 0), xycoords=("data", "axes fraction"), xytext=(0, -4), textcoords="offset points",
                    ha="center", va="top", color=TEXT_2, fontsize=SMALL, linespacing=1.1)
    ax.hlines(sumP, -0.6, 4.0, color=TEXT, lw=0.8, ls="--")
    ax.text(4.05, sumP, f"premium\nreceived\n$\\Sigma P$ = \\${sumP:.2f}", va="center", ha="left", color=TEXT,
            fontsize=8, linespacing=1.15)
    for xc, lab in ((0.5, "Gaussian copula (main model)"), (3.1, "joint FHS (historical joint shocks)")):
        ax.annotate(lab, (xc, 0), xycoords=("data", "axes fraction"), xytext=(0, -27), textcoords="offset points",
                    ha="center", va="top", color=TEXT, fontsize=9)
    ax.set_xticks([])
    ax.grid(axis="x", visible=False)
    ax.set_xlim(-0.6, 4.9)
    ax.set_ylim(0, max(book.loc[book.strategy_set != "unhedged", "P_star_book"]) * 1.22)
    ax.set_ylabel(r"required premium $P^*$  (\$, three contracts)")
    ax.legend(loc="upper left", ncol=2)
    ax.set_title(r"The three contracts as one book: required premium $P^*_{\mathrm{book}}$ vs premium received")
    fig.tight_layout()
    save_fig(cfg, fig, "book_premium")

    # ---- Figure 2: correlation of hedged outcomes, model vs history ----------------------------------
    rc = pd.read_csv(T / "resid_corr.csv")
    rc = rc[rc["kind"] == "normal scores"].set_index("fund")
    hist = bb[bb["strategy_set"].str.startswith("proposed")].iloc[0]
    pairs = list(itertools.combinations(f, 2))
    order = sorted(pairs, key=lambda ab: -float(rc.loc[ab[0], ab[1]]))
    series = [("daily shock correlation (model input)", NEUTRAL,
               lambda a, b: float(rc.loc[a, b])),
              ("hedged $X$: Gaussian copula", SERIES[0],
               lambda a, b: float(cov[(cov.world == "gaussian copula") & (cov.strategy_set == "chosen")
                                      & (cov["pair"] == f"{a}-{b}")]["corr_X"].iloc[0])),
              ("hedged $X$: joint FHS", SERIES[1],
               lambda a, b: float(cov[(cov.world == "joint FHS") & (cov.strategy_set == "chosen")
                                      & (cov["pair"] == f"{a}-{b}")]["corr_X"].iloc[0])),
              (f"hedged $X$: history ({int(hist['n_common_starts'])} monthly starts, "
               f"{str(hist['first_start'])[:4]}–{str(hist['last_start'])[:4]})", SERIES[2],
               lambda a, b: float(hist[f"realised_corr_{a}_{b}" if f"realised_corr_{a}_{b}" in hist.index
                                       else f"realised_corr_{b}_{a}"]))]
    fig, ax = plt.subplots(figsize=(WIDTH, 3.4))
    wbar = 0.19
    for k, (lab, col, get) in enumerate(series):
        for i, (a, b) in enumerate(order):
            v = get(a, b)
            x = i + (k - 1.5) * (wbar + 0.02)
            ax.bar(x, v, wbar, color=col, edgecolor="white", linewidth=0.8, label=lab if i == 0 else None)
            ax.text(x, max(v, 0) + 0.015, num(0.0 if abs(v) < 0.005 else v), ha="center", va="bottom",
                    color=TEXT, fontsize=7)
    ax.axhline(0, color=TEXT_2, lw=0.5)
    ax.set_xticks(range(len(order)), [f"{a} – {b}" for a, b in order])
    ax.tick_params(axis="x", length=0)
    ax.grid(axis="x", visible=False)
    ax.set_ylim(min(-0.05, ax.get_ylim()[0]), 1.08)
    ax.set_ylabel("correlation")
    ax.legend(loc="upper right")
    ax.set_title("Proposed hedges: correlation of the three contracts' outcomes, model vs history")
    fig.tight_layout()
    save_fig(cfg, fig, "book_correlation")


def run(cfg: dict, simulate: bool = True, backtest: bool = True) -> pd.DataFrame:
    """simulate: the two simulated book worlds (book.csv, book_cov.csv). backtest: the historical book check on the
    Phase 10 tables (book_backtest.csv). The two parts are independent; run_all runs both."""
    N, n = cfg["N"], cfg["sim"]["n_paths"]
    if simulate:
        rows, cov_rows = [], []
        sh = copula_shocks(cfg, n, N)
        X = run_world(cfg, sh, "gaussian copula")
        del sh
        r, c = book_tables(cfg, X, "gaussian copula", "GJR-t marginals; normal-score residual correlation")
        rows += r
        cov_rows += c
        sh, info = joint_fhs_shocks(cfg, n, N)
        X = run_world(cfg, sh, "joint FHS")
        del sh
        r, c = book_tables(cfg, X, "joint FHS", f"same-date residual triples {info['first']}..{info['last']} "
                                                f"({info['n_dates']} dates)")
        rows += r
        cov_rows += c
        save_table(cfg, pd.DataFrame(rows), "book")
        save_table(cfg, pd.DataFrame(cov_rows), "book_cov")
    book = pd.read_csv(project_path(cfg, "tables") / "book.csv")
    print(book[["world", "strategy_set", "sum_P", "P_star_book", "se_P_star_book", "sum_P_star_i", "gamma_sum_cov",
                "premium_enough", "write_again"]].round(3).to_string(index=False))
    if backtest:
        bb = book_backtest(cfg)
        save_table(cfg, bb, "book_backtest")
        print(bb.round(3).to_string(index=False))
        plot_book(cfg)
    return book
