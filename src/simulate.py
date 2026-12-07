"""Path generation (Phase 3 shocks; Phase 6 full paths; Phase 11 joint paths).

Model per trading step t -> t+1 (IMPLEMENTATION_PLAN §3 Phase 3):
    I_{t+1} + delta_{t+1} = I_t * exp(r (u_{t+1} - u_t)) * (1 + sigma_{t+1} z_{t+1})
    sigma_{t+1}^2 = omega + (alpha + theta 1{z_t < 0}) sigma_t^2 z_t^2 + beta sigma_t^2
z: standardised Student-t (mean 0, var 1), FHS residuals, or N(0,1) (GBM).

Array convention (n_paths x n_steps), step j = 0..N-1 is the move from close j to close j+1:
    z[:, j]     = z_{j+1}       (realised at close j+1)
    sig[:, j]   = sigma_{j+1}   (known at close j)   -- sig has N+1 columns: sig[:, N] = sigma_{N+1}
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def std_t(rng: np.random.Generator, nu: float, size) -> np.ndarray:
    """Standardised Student-t draws: mean 0, variance 1 (requires nu > 2)."""
    return rng.standard_t(nu, size=size) * np.sqrt((nu - 2.0) / nu)


def draw_shocks(rng: np.random.Generator, n_paths: int, n_steps: int, kind: str = "t", nu: float | None = None,
                pool: np.ndarray | None = None) -> np.ndarray:
    if kind == "t":
        return std_t(rng, nu, (n_paths, n_steps))
    if kind == "fhs":
        return pool[rng.integers(0, len(pool), size=(n_paths, n_steps))]
    if kind == "normal":
        return rng.standard_normal((n_paths, n_steps))
    raise ValueError(kind)


def gjr_variance_paths(z: np.ndarray, sigma1: float, omega: float, alpha: float, theta: float,
                       beta: float) -> np.ndarray:
    """sigma[:, j] = sigma_{j+1}, j = 0..n_steps (sigma_1 known at close 0)."""
    n_paths, n_steps = z.shape
    sig2 = np.empty((n_paths, n_steps + 1))
    sig2[:, 0] = sigma1 ** 2
    for j in range(n_steps):
        zj = z[:, j]
        sig2[:, j + 1] = omega + (alpha + theta * (zj < 0)) * sig2[:, j] * zj * zj + beta * sig2[:, j]
    return np.sqrt(sig2)


def gross_returns(z: np.ndarray, sig: np.ndarray, zmin_clip: float) -> tuple[np.ndarray, np.ndarray]:
    """1 + sigma_{j+1} z_{j+1}, floored at 1 + zmin_clip. Returns (gross, floor_hit mask)."""
    g = 1.0 + sig[:, :-1] * z
    floor = 1.0 + zmin_clip
    hit = g < floor
    return np.maximum(g, floor), hit


# ----------------------------------------------------------------------------------------------
# Phase 6 — full paths with distributions and precomputed pricer lookups (hedge-independent)
# ----------------------------------------------------------------------------------------------
def hedger_filter(I: np.ndarray, delta: np.ndarray, du: np.ndarray, r: float, hp: dict) -> np.ndarray:
    """The desk's GJR filter run on realised simple excess returns (Phase 9: hedge fixed, world varies).

    eps_{j+1} = (I_{j+1} + delta_{j+1}) / (I_j e^{r du_j}) - 1,
    sigma_{j+2}^2 = omega + (alpha + theta 1{eps_{j+1} < 0}) eps_{j+1}^2 + beta sigma_{j+1}^2,  sigma_1 = hp['sigma1'].
    In the world the desk's model describes, eps = sigma z exactly (except on floored returns), so the filter
    reproduces the simulated sigma path. Returns sig with N+1 columns (sig[:, j] = sigma_{j+1}).
    """
    n, n1 = I.shape
    eps = (I[:, 1:] + delta[:, 1:]) / (I[:, :-1] * np.exp(r * du)[None, :]) - 1.0
    s2 = np.empty((n, n1))
    s2[:, 0] = hp["sigma1"] ** 2
    for j in range(n1 - 1):
        e = eps[:, j]
        s2[:, j + 1] = hp["omega"] + (hp["alpha"] + hp["theta"] * (e < 0)) * e * e + hp["beta"] * s2[:, j]
    return np.sqrt(s2)


def generate_paths(cfg: dict, fund: str, rng: np.random.Generator, n_paths: int | None = None, kind: str = "t",
                   params: dict | None = None, pool: np.ndarray | None = None, tab: dict | None = None,
                   gbm_s: float | None = None, z: np.ndarray | None = None, sigma1: float | None = None,
                   r: float | None = None, bound_vol_mult: float = 1.0, hedger: dict | None = None,
                   contract: tuple | None = None) -> dict:
    """Simulate n_paths x (N+1) paths for one fund and precompute everything the hedge may use at each close.

    kind: 't' (GJR, standardised-t shocks), 'fhs' (GJR, bootstrapped z_hat from `pool`), 'gbm' (lognormal,
    constant daily vol gbm_s - the pricer's own dynamics), or pass pre-drawn shocks `z` (joint book simulation).
    Shocks are drawn first, in one call, so the test seed reproduces Phase 3's draws.
    Returned arrays (column t = close t, t = 0..N):
        I, delta (float64); sig = sigma_{t+1} known at t; sbar = sqrt(sigma_bar_t^2); Delta, Gamma, bound at
        close t from the pricer table (lookup at sbar_t * bound_vol_mult for the boundary).
    hedger: if given (the desk's GJR parameters incl. sigma1), sig/sbar - and so every lookup, the hedge and the
        holder's boundary - come from the desk's filter on realised returns (`hedger_filter`), not from the
        world's true vol; the true vol path is returned as sig_true. Default (None): the hedge sees the world's
        own conditional vol (Phases 6-8, where world and desk model coincide).
    contract: optional (u, du, q) for a different contract calendar / distribution schedule (Phase 10: historical
        contracts); default is the 2026 contract from config.
    """
    from .model import load_params, sigma_bar2
    from .pricer import contract_inputs, load_tables, lookup

    N = cfg["N"]
    n = n_paths or cfg["sim"]["n_paths"]
    p = params or load_params(cfg, fund)
    tab = tab or load_tables(cfg, fund)
    u, du, q = contract_inputs(cfg, fund) if contract is None else contract
    rr = cfg["r"] if r is None else r

    if z is None:
        if kind == "gbm":
            z = draw_shocks(rng, n, N, "normal")
        else:
            z = draw_shocks(rng, n, N, kind, nu=p["nu"], pool=pool)
    if kind == "gbm":
        sig = np.full((n, N + 1), gbm_s)
        g = np.exp(gbm_s * z - 0.5 * gbm_s * gbm_s)
        hit = np.zeros_like(g, dtype=bool)
    else:
        s1 = p["sigma1"] if sigma1 is None else sigma1
        sig = gjr_variance_paths(z, s1, p["omega"], p["alpha"], p["theta"], p["beta"])
        g, hit = gross_returns(z, sig, cfg["sim"]["zmin_clip"])
    del z

    I = np.empty((n, N + 1))
    delta = np.zeros((n, N + 1))
    I[:, 0] = 100.0
    growth = np.exp(rr * du)
    for t in range(1, N + 1):
        Y = I[:, t - 1] * growth[t - 1] * g[:, t - 1]
        if q[t] > 0:
            delta[:, t] = q[t] * Y
            I[:, t] = (1.0 - q[t]) * Y
        else:
            I[:, t] = Y
    del g

    sig_true = None
    view = p
    if hedger is not None:
        sig_true = sig
        sig = hedger_filter(I, delta, du, rr, hedger)
        view = hedger
    if kind == "gbm" and hedger is None:
        sbar = np.full((n, N + 1), gbm_s, dtype=np.float32)
    else:
        n_left = (N - np.arange(N + 1)).astype(float)
        sbar = np.sqrt(sigma_bar2(sig ** 2, n_left[None, :], view["phi"], view["sigma2_L"])).astype(np.float32)
    Dl = np.zeros((n, N + 1), dtype=np.float32)
    Gm = np.zeros((n, N + 1), dtype=np.float32)
    bd = np.zeros((n, N + 1))
    for t in range(N):
        D_, G_, _ = lookup(tab, t, I[:, t], sbar[:, t])
        Dl[:, t], Gm[:, t] = D_, G_
        bd[:, t] = lookup(tab, t, I[:, t], sbar[:, t] * bound_vol_mult)[2]
    bd[:, N] = cfg["K"]
    lv = tab["levels"]
    clamp_hi = float((sbar[:, :N] > lv[-1]).mean())
    clamp_lo = float((sbar[:, :N] < lv[0]).mean())
    return {"fund": fund, "kind": kind, "n": n, "I": I, "delta": delta, "sig": sig.astype(np.float32), "sbar": sbar,
            "Delta": Dl, "Gamma": Gm, "bound": bd, "u": u, "du": du, "q": q, "r": rr, "B": float(tab["B"]),
            "K": float(cfg["K"]), "sigma_L": float(np.sqrt(view["sigma2_L"])), "floor_hits": int(hit.sum()),
            "floor_hit_paths": hit.any(1), "clamp_hi": clamp_hi, "clamp_lo": clamp_lo, "gbm_s": gbm_s,
            "sig_true": None if sig_true is None else sig_true.astype(np.float32)}


# ----------------------------------------------------------------------------------------------
# Phase 6 stage: simulator + account checks (C3 on full paths, C7, C8, C9, unhedged identities)
# ----------------------------------------------------------------------------------------------
def run_phase6(cfg: dict) -> pd.DataFrame:
    from .account import simulate_account
    from .config import make_rng, tickers
    from .model import load_params, martingale_test, sigma_bar2
    from .pricer import load_tables
    from .strategies import DeltaK, Unhedged, WWBand
    from .utils import save_table

    rows = []
    c, gam = cfg["c"], cfg["gamma"]
    for fund in tickers(cfg):
        P = cfg["funds"][fund]["P"]
        tab = load_tables(cfg, fund)
        paths = generate_paths(cfg, fund, make_rng(cfg, "seed_test"))
        n, N = paths["n"], cfg["N"]
        # C3 on full paths: (I_{t+1} + delta_{t+1}) / (e^{r du} I_t)
        ratio = (paths["I"][:, 1:] + paths["delta"][:, 1:]) / (np.exp(paths["r"] * paths["du"])[None, :] * paths["I"][:, :-1])
        m = martingale_test(ratio, cfg["model"]["c3_family_alpha"])
        rows.append({"check": "C3", "fund": fund, "world": "GJR-t test seed", "value": m["max_abs_z"],
                     "reference": m["bonferroni_threshold"], "pass": m["pass"],
                     "detail": f"max|z| over {m['n_steps']} steps; beyond 3SE: {m['n_beyond_3se']} "
                               f"(exp {m['expected_beyond_3se']:.2f}); chi2 p={m['chi2_p']:.3f}"})
        del ratio
        ex_t = np.where(paths["q"] > 0)[0]
        if len(ex_t):
            qerr = max(float(np.abs(paths["delta"][:, t] / (paths["I"][:, t] + paths["delta"][:, t]) - paths["q"][t]).max())
                       for t in ex_t)
            rows.append({"check": "ex-date identity", "fund": fund, "world": "GJR-t test seed", "value": qerr,
                         "reference": 1e-12, "pass": qerr < 1e-12,
                         "detail": "max |delta_t/(I_t+delta_t) - q_t| on projected ex-dates"})
        rows.append({"check": "info: floor hits", "fund": fund, "world": "GJR-t test seed",
                     "value": paths["floor_hits"], "reference": np.nan, "pass": True,
                     "detail": "same draws as Phase 3 (vol_diagnostics.csv)"})
        rows.append({"check": "info: sigma_bar clamped to table max", "fund": fund, "world": "GJR-t test seed",
                     "value": paths["clamp_hi"], "reference": np.nan, "pass": True,
                     "detail": f"fraction of path-steps t<N (all paths) with sigma_bar > {tab['levels'][-1]:.3f}/day; "
                               f"below min: {paths['clamp_lo']:.2e}"})
        # C7 for each basic strategy + unhedged identities
        for pol in [Unhedged(), DeltaK(1), DeltaK(3), DeltaK(5), WWBand(1.0, c, gam)]:
            res = simulate_account(paths, pol, P, c)
            err = float(np.abs(res["W"] - res["W_disc"]).max())
            rows.append({"check": "C7", "fund": fund, "world": "GJR-t test seed", "value": err, "reference": 1e-10,
                         "pass": err < 1e-10 and bool((res["exit"] >= 0).all()),
                         "detail": f"{pol.name}: max |W_recursion - W_discounted|; E[W]={res['W'].mean():.4f}, "
                                   f"SD(W)={res['W'].std():.4f}, E[C]={res['C'].mean():.4f}"})
            if pol.name == "unhedged":
                e2 = float(np.abs(res["W"] - (P - res["disc_payoff"])).max())
                rows.append({"check": "unhedged identity", "fund": fund, "world": "GJR-t test seed",
                             "value": max(e2, float(np.abs(res["C"]).max())), "reference": 1e-10,
                             "pass": e2 < 1e-10 and float(np.abs(res["C"]).max()) == 0.0,
                             "detail": "max |W - (P - D_tau payoff)| and max |C| (must be 0)"})
                for k, nm in {0: "knock-out", 1: "early exercise", 2: "exercised at N", 3: "expired OTM"}.items():
                    rows.append({"check": f"info: P({nm})", "fund": fund, "world": "GJR-t test seed",
                                 "value": float((res["exit"] == k).mean()), "reference": np.nan, "pass": True,
                                 "detail": f"mean tau = {res['tau'].mean():.1f}"})
        del paths

        # C8 / C9 under the pricer's own GBM at the table level nearest sigma_bar_0
        p = load_params(cfg, fund)
        sbar0 = float(np.sqrt(sigma_bar2(p["sigma1"] ** 2, N, p["phi"], p["sigma2_L"])))
        jl = int(np.argmin(np.abs(np.log(tab["levels"]) - np.log(sbar0))))
        s = float(tab["levels"][jl])
        gp = generate_paths(cfg, fund, make_rng(cfg, "seed_robust"), kind="gbm", gbm_s=s)
        un = simulate_account(gp, Unhedged(), P, c)
        mean, se = un["disc_payoff"].mean(), un["disc_payoff"].std(ddof=1) / np.sqrt(gp["n"])
        z = (mean - tab["V0"][jl]) / se
        rows.append({"check": "C8", "fund": fund, "world": f"GBM s={s:.5f}/day", "value": mean,
                     "reference": float(tab["V0"][jl]), "pass": abs(z) < 3,
                     "detail": f"unhedged mean discounted payoff vs grid V0; SE={se:.5f}, z={z:+.2f}"})
        dl = simulate_account(gp, DeltaK(1), P, 0.0)
        ratio_sd = dl["W"].std() / un["W"].std()
        rows.append({"check": "C9", "fund": fund, "world": f"GBM s={s:.5f}/day, c=0", "value": float(dl["W"].std()),
                     "reference": float(un["W"].std()), "pass": ratio_sd < 0.25,
                     "detail": f"daily delta SD(W) / unhedged SD(W) = {ratio_sd:.3f} (pass if < 0.25, set before run); "
                               f"E[W] delta={dl['W'].mean():.4f} vs unhedged {un['W'].mean():.4f}"})
        err = max(float(np.abs(un["W"] - un["W_disc"]).max()), float(np.abs(dl["W"] - dl["W_disc"]).max()))
        rows.append({"check": "C7", "fund": fund, "world": f"GBM s={s:.5f}/day", "value": err, "reference": 1e-10,
                     "pass": err < 1e-10, "detail": "unhedged and daily delta (c=0)"})
        del gp

    out = pd.DataFrame(rows)
    save_table(cfg, out, "sim_checks")
    pd.set_option("display.width", 230)
    print(out[["check", "fund", "value", "reference", "pass", "detail"]].to_string(index=False, max_colwidth=110))
    if not out["pass"].all():
        print("\nFAILED simulator/account checks:")
        print(out[~out["pass"]].to_string(index=False))
    return out
