"""Phase 5 — grid dynamic programme for the knock-out American put: value, Delta, Gamma, exercise boundary.

Dynamics inside the pricer (one table level = one constant daily vol s):
    I_{t+1} = I_t exp(r (u_{t+1}-u_t)) (1 - q_{t+1}) exp(s z - s^2/2),  z ~ N(0,1)

Backward induction on a uniform ln(I) grid from logI_min to ln(B):
    V_N(I) = (K - I)^+ (I < B);  C_t(I) = e^{-r du} E[V_{t+1}(I_{t+1})];  V_t = max(K - I, C_t) for t >= 1;  V_0 = C_0.
    V_{t+1} = 0 for I >= B (knock-out), K - I below the grid.

Numerics (DECISIONS D09; deviations from the plan's text are documented there):
  * Gauss-Hermite quadrature with `gh_nodes` nodes.
  * Natural cubic-spline interpolation of V_{t+1} in ln I (the plan's linear interpolation adds a systematic
    +h^2/12 V'' bias per step that fails check C4 by up to 70x at 500 nodes).
  * The knock-out jump is integrated exactly: the top node stores the left limit V(B-), the integrand is extended
    smoothly (linearly, C^2 for a natural spline) past ln B, and the Gaussian mass beyond ln B of that extension is
    subtracted in closed form:  E[(V_L + D_L (Y - ln B)) 1{Y >= ln B}] = V_L Phi(-d) + D_L s (phi(d) - d Phi(-d)).
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.interpolate import CubicSpline
from scipy.stats import norm

from .config import make_rng, project_path, tickers


def vol_levels(cfg: dict, n_levels: int | None = None) -> np.ndarray:
    pc = cfg["pricer"]
    n = n_levels or pc["n_vol_levels"]
    return np.exp(np.linspace(np.log(pc["daily_vol_min"]), np.log(pc["daily_vol_max"]), n))


def gh_rule(m: int) -> tuple[np.ndarray, np.ndarray]:
    z, w = np.polynomial.hermite_e.hermegauss(m)
    return z, w / w.sum()


def solve_grid(s: float, *, K: float, r: float, du: np.ndarray, q: np.ndarray, n: int, gh: int, logI_min: float,
               B: float | None, american: bool = True, x_max: float | None = None, I0: float = 100.0) -> dict:
    """Solve one vol level. du[t] = u_{t+1} - u_t (t = 0..N-1); q[t] = ex-date yield at close t (t = 0..N).

    B = None: no barrier (grid top x_max, V = 0 above). american = False: no early exercise.
    Returns grid x, V0 (at I0), Delta/Gamma arrays (N+1, n) in I-units, bound (N+1,), V_t-monotonicity diagnostics.
    """
    N = len(du)
    top = np.log(B) if B is not None else x_max
    x = np.linspace(logI_min, top, n)
    I = np.exp(x)
    zk, wk = gh_rule(gh)
    disc = np.exp(-r * du)
    # European deep-ITM asymptote below grid: K e^{-r(u_N-u_{t+1})} - I_{t+1} prod_{j>t+1}(1-q_j)
    df_to_N = np.exp(-r * np.concatenate([np.cumsum(du[::-1])[::-1], [0.0]]))  # index t: e^{-r(u_N - u_t)}
    div_after = np.concatenate([np.cumprod((1 - q[::-1]))[::-1][1:], [1.0]])     # index t: prod_{j>t} (1-q_j)

    Delta = np.empty((N + 1, n), dtype=np.float32)
    Gamma = np.empty((N + 1, n), dtype=np.float32)
    bound = np.full(N + 1, np.nan)
    V = np.maximum(K - I, 0.0)  # V_N; at the top node this is the left limit (K-B)^+ = 0
    bound[N] = K
    Delta[N], Gamma[N] = _greeks(V, I)
    max_increase, n_exercise_nonconnected = 0.0, 0
    for t in range(N - 1, -1, -1):
        if t == N - 1:
            # first step exact: V_N = (K - I)^+ (zero above K < B, so the knock-out is irrelevant at N) ->
            # one-step lognormal put. Avoids spline ringing on the payoff kink when s < grid spacing.
            F = I * np.exp(r * du[t]) * (1.0 - q[t + 1])
            d1 = (np.log(F / K) + 0.5 * s * s) / s
            C = disc[t] * (K * norm.cdf(-(d1 - s)) - F * norm.cdf(-d1))
        else:
            mu = x + r * du[t] + np.log1p(-q[t + 1]) - 0.5 * s * s
            y = mu[:, None] + s * zk[None, :]
            cs = CubicSpline(x, V, bc_type="natural")
            Vy = cs(y)
            if B is not None:
                VL, DL = V[-1], float(cs(top, 1))
                Vy = np.where(y >= top, VL + DL * (y - top), Vy)
            else:
                Vy = np.where(y > top, 0.0, Vy)
            low = (K - np.exp(y)) if american else (K * df_to_N[t + 1] - np.exp(y) * div_after[t + 1])
            Vy = np.where(y < x[0], low, Vy)
            EV = Vy @ wk
            if B is not None:
                d = (top - mu) / s
                EV = EV - (VL * norm.sf(d) + DL * s * (norm.pdf(d) - d * norm.sf(d)))
            C = disc[t] * EV
        if t >= 1 and american:
            exer = (K - I) >= C
            V = np.maximum(K - I, C)
            bound[t] = _boundary(I, K - I - C, exer)
            idx = np.where(exer)[0]
            if len(idx) and (np.diff(idx) > 1).any():
                n_exercise_nonconnected += 1
        else:
            V = C
            if t >= 1:
                bound[t] = np.nan
        Delta[t], Gamma[t] = _greeks(V, I)
        max_increase = max(max_increase, float(np.diff(V).max()))
    V0 = float(CubicSpline(x, V, bc_type="natural")(np.log(I0)))
    return {"x": x, "V0": V0, "Vgrid0": V, "Delta": Delta, "Gamma": Gamma, "bound": bound,
            "max_V_increase_in_I": max_increase, "n_exercise_nonconnected": n_exercise_nonconnected}


def _greeks(V: np.ndarray, I: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Central differences in I (not ln I) on the non-uniform I grid; one-sided at the ends."""
    D = np.empty_like(V)
    G = np.zeros_like(V)
    D[1:-1] = (V[2:] - V[:-2]) / (I[2:] - I[:-2])
    D[0] = (V[1] - V[0]) / (I[1] - I[0])
    D[-1] = (V[-1] - V[-2]) / (I[-1] - I[-2])
    G[1:-1] = 2.0 * ((V[2:] - V[1:-1]) / (I[2:] - I[1:-1]) - (V[1:-1] - V[:-2]) / (I[1:-1] - I[:-2])) / (I[2:] - I[:-2])
    G[0], G[-1] = G[1], G[-2]
    return D, G


def _boundary(I: np.ndarray, g: np.ndarray, exer: np.ndarray) -> float:
    """Largest I with K - I >= C (linear interpolation of the crossing of g = K - I - C)."""
    idx = np.where(exer)[0]
    if len(idx) == 0:
        return float(I[0])  # no exercise on the grid: boundary below grid minimum
    i = idx[-1]
    if i >= len(I) - 1:
        return float(I[-1])
    g0, g1 = g[i], g[i + 1]
    return float(I[i] + (I[i + 1] - I[i]) * g0 / (g0 - g1))


# ----------------------------------------------------------------------------------------------
# Tables over vol levels
# ----------------------------------------------------------------------------------------------
def build_tables(cfg: dict, fund: str, du: np.ndarray, q: np.ndarray, r: float | None = None,
                 n_logI: int | None = None, n_levels: int | None = None, gh: int | None = None,
                 B: float | None = None) -> dict:
    pc = cfg["pricer"]
    levels = vol_levels(cfg, n_levels)
    B = B if B is not None else cfg["funds"][fund]["B"]
    kw = dict(K=cfg["K"], r=cfg["r"] if r is None else r, du=du, q=q, n=n_logI or pc["n_logI"],
              gh=gh or pc["gh_nodes"], logI_min=pc["logI_min"], B=B, american=True)
    sols = [solve_grid(s, **kw) for s in levels]
    return {
        "fund": fund, "B": float(B), "K": float(cfg["K"]), "levels": levels, "x": sols[0]["x"],
        "Delta": np.stack([s_["Delta"] for s_ in sols]), "Gamma": np.stack([s_["Gamma"] for s_ in sols]),
        "bound": np.stack([s_["bound"] for s_ in sols]), "V0": np.array([s_["V0"] for s_ in sols]),
        "max_V_increase_in_I": max(s_["max_V_increase_in_I"] for s_ in sols),
        "n_exercise_nonconnected": sum(s_["n_exercise_nonconnected"] for s_ in sols),
    }


def save_tables(cfg: dict, tab: dict, tag: str = "") -> None:
    np.savez(project_path(cfg, "models") / f"pricer_{tab['fund']}{tag}.npz",
             **{k: v for k, v in tab.items() if k not in ("fund",)}, fund=tab["fund"])


def load_tables(cfg: dict, fund: str, tag: str = "") -> dict:
    with np.load(project_path(cfg, "models") / f"pricer_{fund}{tag}.npz") as z:
        tab = {k: z[k] for k in z.files}
    tab["fund"] = str(tab["fund"])
    tab["B"], tab["K"] = float(tab["B"]), float(tab["K"])
    return tab


def lookup(tab: dict, t: int, I: np.ndarray, sbar: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(Delta, Gamma, b) at close t for arrays of I and sigma_bar (daily): bilinear in (ln s, ln I).

    sigma_bar outside the table range is clamped to the end levels. Delta = Gamma = 0 for I >= B;
    Delta = -1, Gamma = 0 below the grid minimum (deep in the exercise region).
    """
    lv = np.log(tab["levels"])
    ls = np.clip(np.log(np.asarray(sbar, dtype=float)), lv[0], lv[-1])
    fs = (ls - lv[0]) / (lv[1] - lv[0])
    j = np.minimum(fs.astype(np.int64), len(lv) - 2)
    ws = fs - j
    x = tab["x"]
    h = x[1] - x[0]
    lx = np.log(np.asarray(I, dtype=float))
    fx = np.clip((lx - x[0]) / h, 0.0, len(x) - 1.0)
    i = np.minimum(fx.astype(np.int64), len(x) - 2)
    wx = fx - i
    out = []
    for arr in (tab["Delta"], tab["Gamma"]):
        a = arr[:, t, :]
        v = ((1 - ws) * ((1 - wx) * a[j, i] + wx * a[j, i + 1]) + ws * ((1 - wx) * a[j + 1, i] + wx * a[j + 1, i + 1]))
        out.append(v.astype(float))
    D, G = out
    alive = lx < np.log(tab["B"])
    below = lx < x[0]
    D = np.where(alive, np.where(below, -1.0, D), 0.0)
    G = np.where(alive & ~below, G, 0.0)
    bnd = tab["bound"][:, t]
    b = (1 - ws) * bnd[j] + ws * bnd[j + 1]
    return D, G, b


def V0_at(tab: dict, sbar: float) -> float:
    """V0 interpolated linearly in ln s."""
    return float(np.interp(np.log(sbar), np.log(tab["levels"]), tab["V0"]))


# ----------------------------------------------------------------------------------------------
# Validation helpers
# ----------------------------------------------------------------------------------------------
def bs_put_lognormal(I0: float, K: float, r: float, uN: float, v: float) -> float:
    d1 = (np.log(I0 / K) + r * uN + v / 2) / np.sqrt(v)
    d2 = d1 - np.sqrt(v)
    return float(K * np.exp(-r * uN) * norm.cdf(-d2) - I0 * norm.cdf(-d1))


def mc_gbm_value(rng, s: float, *, K, r, u, q, B, bound, n_paths, I0=100.0, chunk=100_000) -> tuple[float, float]:
    """MC value under the pricer's GBM: daily knock-out (t>=1), exercise at I_t <= b_t, auto-exercise at N."""
    N = len(u) - 1
    du = np.diff(u)
    pay = []
    for start in range(0, n_paths, chunk):
        m = min(chunk, n_paths - start)
        I = np.full(m, I0)
        alive = np.ones(m, dtype=bool)
        pv = np.zeros(m)
        for t in range(1, N + 1):
            z = rng.standard_normal(m)
            I = I * np.exp(r * du[t - 1]) * (1 - q[t]) * np.exp(s * z - 0.5 * s * s)
            ko = alive & (I >= B)
            alive &= ~ko
            ex = alive & ((I <= bound[t]) if t < N else (I < K))
            pv[ex] = np.exp(-r * u[t]) * (K - I[ex])
            alive &= ~ex
        pay.append(pv)
    pay = np.concatenate(pay)
    return float(pay.mean()), float(pay.std(ddof=1) / np.sqrt(len(pay)))


def unexplained_boundary_drops(bound: np.ndarray, du: np.ndarray, ex_t: list[int], runup: int,
                               tol: float = 1e-9) -> list[int]:
    """Steps t (1..N-2) where b_{t+1} < b_t that are explained neither by a calendar gap next to the step
    (du[t] or du[t+1] longer than one day: interest accrues per calendar day, vol per trading day) nor by an
    ex-date within `runup` trading days after t (the holder waits for the ex-date drop). Approved revision, D09."""
    N = len(du)
    one_day = du.min()
    out = []
    for t in range(1, N - 1):
        if bound[t] - bound[t + 1] > tol:
            gap = max(du[t], du[t + 1]) > 1.5 * one_day
            div = any(0 < te - t <= runup for te in ex_t)
            if not (gap or div):
                out.append(t)
    return out


def monotonicity_checks(cfg: dict, fund: str, tab: dict, du: np.ndarray, q: np.ndarray) -> list[dict]:
    pc = cfg["pricer"]
    K, N = cfg["K"], cfg["N"]
    tolD, tolV = pc["tol_delta"], pc["tol_V"]
    ex_t = [int(t) for t in np.where(q > 0)[0]]
    rows = []
    base = {"fund": fund, "level": "all", "abs_diff": np.nan, "rel_diff": np.nan}
    rows.append({**base, "check": "mono/V_decreasing_in_I", "value": tab["max_V_increase_in_I"], "reference": tolV,
                 "detail": "max over levels and t of V_t(I_{i+1}) - V_t(I_i)",
                 "pass": bool(tab["max_V_increase_in_I"] <= tolV)})
    dmin, dmax = float(tab["Delta"].min()), float(tab["Delta"].max())
    rows.append({**base, "check": "mono/Delta_in_[-1,0]", "value": dmax, "reference": tolD,
                 "detail": f"Delta range {dmin:+.6f}..{dmax:+.6f} (tolerance {tolD})",
                 "pass": bool(dmin >= -1 - tolD and dmax <= tolD)})
    bmax = float(np.nanmax(tab["bound"][:, 1:N]))
    rows.append({**base, "check": "mono/b_below_K", "value": bmax, "reference": K, "detail": "max b_t over t<N",
                 "pass": bool(bmax < K)})
    meaningful = np.where(tab["V0"] >= 0.05)[0]
    unexplained = {int(j): unexplained_boundary_drops(tab["bound"][j], du, ex_t, pc["ex_runup_days"])
                   for j in meaningful}
    n_un = sum(len(v) for v in unexplained.values())
    rows.append({**base, "check": "mono/b_drops_explained", "value": n_un, "reference": 0,
                 "detail": f"decreases of b_t not next to a calendar gap or within {pc['ex_runup_days']} days before "
                           f"an ex-date; levels with V0>=0.05; examples: "
                           f"{[(round(tab['levels'][j] * np.sqrt(252), 3), v[:3]) for j, v in unexplained.items() if v][:3]}",
                 "pass": n_un == 0})
    # theory check (strict): with uniform time steps and no dividends the dynamics are time-homogeneous, so the
    # American put boundary must be non-decreasing in t; any decrease would be a numerical defect.
    n_nd, uni = 0, np.full_like(du, du.mean())
    for s in tab["levels"][meaningful][:: max(1, len(meaningful) // 5)]:
        sol = solve_grid(s, K=K, r=cfg["r"], du=uni, q=np.zeros_like(q), n=pc["n_logI"], gh=pc["gh_nodes"],
                         logI_min=pc["logI_min"], B=tab["B"], american=True)
        b = sol["bound"]
        n_nd += int(((b[1:N - 1] - b[2:N]) > 1e-9).sum())
    rows.append({**base, "check": "mono/b_nondecreasing_uniform_calendar", "value": n_nd, "reference": 0,
                 "detail": "uniform du, q = 0 (time-homogeneous): number of decreases of b_t over ~6 levels",
                 "pass": n_nd == 0})
    return rows


# ----------------------------------------------------------------------------------------------
# Stage
# ----------------------------------------------------------------------------------------------
def contract_inputs(cfg: dict, fund: str) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    from .model import dividend_schedule, load_contract_calendar, q_array

    cal = load_contract_calendar(cfg)
    u = cal["u"].to_numpy()
    q = q_array(dividend_schedule(cfg, fund), cfg["N"])
    return u, np.diff(u), q


def run(cfg: dict) -> None:
    from .model import load_params, sigma_bar2
    from .utils import save_table

    pc = cfg["pricer"]
    rows_val, rows_sum = [], []
    K, r = cfg["K"], cfg["r"]
    for fund in tickers(cfg):
        u, du, q = contract_inputs(cfg, fund)
        B = cfg["funds"][fund]["B"]
        tab = build_tables(cfg, fund, du, q)
        save_tables(cfg, tab)
        p = load_params(cfg, fund)
        sbar0 = float(np.sqrt(sigma_bar2(p["sigma1"] ** 2, cfg["N"], p["phi"], p["sigma2_L"])))
        D0, G0, b0 = lookup(tab, 0, np.array([100.0]), np.array([sbar0]))
        rows_sum.append({"fund": fund, "sigma_bar_0_daily": sbar0, "sigma_bar_0_annual": sbar0 * np.sqrt(252),
                         "V0_at_sigma_bar_0": V0_at(tab, sbar0), "premium_P": cfg["funds"][fund]["P"],
                         "Delta_0_at_I100": float(D0[0]), "Gamma_0_at_I100": float(G0[0]),
                         "b_1": float(lookup(tab, 1, np.array([100.0]), np.array([sbar0]))[2][0]),
                         "b_125": float(lookup(tab, 125, np.array([100.0]), np.array([sbar0]))[2][0]),
                         "b_250": float(lookup(tab, 250, np.array([100.0]), np.array([sbar0]))[2][0]),
                         "max_V_increase_in_I": tab["max_V_increase_in_I"],
                         "Delta_min": float(tab["Delta"].min()), "Delta_max": float(tab["Delta"].max()),
                         "n_exercise_region_not_connected": tab["n_exercise_nonconnected"]})
        rows_val += monotonicity_checks(cfg, fund, tab, du, q)

        # C6: grid convergence at every level with V0 >= 0.05
        lv = tab["levels"]
        kw = dict(K=K, r=r, du=du, q=q, logI_min=pc["logI_min"], B=B, american=True)
        for jl, s in enumerate(lv):
            if tab["V0"][jl] < 0.05:
                continue
            base = tab["V0"][jl]
            v_n2 = solve_grid(s, n=2 * pc["n_logI"], gh=pc["gh_nodes"], **kw)["V0"]
            v_g2 = solve_grid(s, n=pc["n_logI"], gh=2 * pc["gh_nodes"] - 1, **kw)["V0"]
            for lab, v in ((f"n_logI {pc['n_logI']}->{2 * pc['n_logI']}", v_n2),
                           (f"gh_nodes {pc['gh_nodes']}->{2 * pc['gh_nodes'] - 1}", v_g2)):
                rows_val.append({"check": "C6", "fund": fund, "level": s, "value": v, "reference": base,
                                 "abs_diff": v - base, "rel_diff": v / base - 1, "detail": lab,
                                 "pass": bool(abs(v / base - 1) < 0.005)})

        # C5: MC under the same GBM with barrier + exercise rule, at the level nearest sigma_bar_0
        jl = int(np.argmin(np.abs(np.log(lv) - np.log(sbar0))))
        rng = make_rng(cfg, "seed_robust")
        mc, se = mc_gbm_value(rng, lv[jl], K=K, r=r, u=u, q=q, B=B, bound=tab["bound"][jl],
                              n_paths=cfg["pricer"]["mc_paths"])
        zsc = (mc - tab["V0"][jl]) / se
        rows_val.append({"check": "C5", "fund": fund, "level": lv[jl], "value": mc, "reference": tab["V0"][jl],
                         "abs_diff": mc - tab["V0"][jl], "rel_diff": mc / tab["V0"][jl] - 1,
                         "detail": f"MC {cfg['pricer']['mc_paths']} paths, SE={se:.5f}, z={zsc:+.2f}",
                         "pass": bool(abs(zsc) < 3)})

    # C4: European limit (no barrier, no exercise, no dividends) vs lognormal closed form, same ln-I spacing
    u, du, _ = contract_inputs(cfg, tickers(cfg)[0])
    h = (np.log(cfg["funds"][tickers(cfg)[0]]["B"]) - pc["logI_min"]) / (pc["n_logI"] - 1)
    x_max = pc["logI_min"] + h * np.ceil((np.log(pc["euro_I_max"]) - pc["logI_min"]) / h)
    n_eu = int(round((x_max - pc["logI_min"]) / h)) + 1
    for s in vol_levels(cfg):
        v = solve_grid(s, K=K, r=r, du=du, q=np.zeros(len(u)), n=n_eu, gh=pc["gh_nodes"], logI_min=pc["logI_min"],
                       B=None, american=False, x_max=x_max)["V0"]
        cf = bs_put_lognormal(100.0, K, r, u[-1], cfg["N"] * s * s)
        rows_val.append({"check": "C4", "fund": "-", "level": s, "value": v, "reference": cf, "abs_diff": v - cf,
                         "rel_diff": v / cf - 1 if cf > 1e-12 else np.nan,
                         "detail": f"European, no barrier, no dividends; {n_eu} nodes, same spacing",
                         "pass": bool(abs(v - cf) < 1e-3)})

    val = pd.DataFrame(rows_val)
    save_table(cfg, val, "pricer_validation")
    save_table(cfg, pd.DataFrame(rows_sum), "pricer_summary")
    plot_pricer(cfg)
    pd.set_option("display.width", 220)
    print(pd.DataFrame(rows_sum).round(5).to_string(index=False))
    print("\nC4 worst |error|:", float(val.loc[val.check == "C4", "abs_diff"].abs().max()))
    print("C6 worst |rel change|:", float(val.loc[val.check == "C6", "rel_diff"].abs().max()))
    print(val[val.check.str.startswith(("C5", "mono"))][["check", "fund", "value", "reference", "detail", "pass"]]
          .to_string(index=False, max_colwidth=90))
    if not val["pass"].all():
        print("\nFAILED pricer checks:")
        print(val[~val["pass"]].to_string(index=False))


def plot_pricer(cfg: dict) -> None:
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap

    from .model import load_params, sigma_bar2
    from .plotting import NEUTRAL, SEQ_BLUE, SERIES, SMALL, TEXT_2, WIDTH, apply_style, save_fig

    apply_style()
    N = cfg["N"]
    for fund in tickers(cfg):
        tab = load_tables(cfg, fund)
        p = load_params(cfg, fund)
        sbar0 = float(np.sqrt(sigma_bar2(p["sigma1"] ** 2, N, p["phi"], p["sigma2_L"])))
        ann = np.sqrt(252)
        # boundary figure: b_t for three vol levels (sigma_bar_0 and +/- 25%)
        fig, ax = plt.subplots(figsize=(WIDTH, 3.0))
        t = np.arange(1, N + 1)
        for k, (mult, lab) in enumerate([(0.75, r"$\sigma = 0.75\,\bar\sigma_0$"), (1.0, r"$\sigma = \bar\sigma_0$"),
                                         (1.25, r"$\sigma = 1.25\,\bar\sigma_0$")]):
            b = np.array([lookup(tab, tt, np.array([100.0]), np.array([sbar0 * mult]))[2][0] for tt in t])
            ax.plot(t, b, color=SERIES[k], lw=1.2, label=f"{lab} ({sbar0 * mult * ann:.0%} p.a.)")
        ax.axhline(cfg["K"], color=NEUTRAL, lw=0.9, ls="--")
        ax.annotate(f"strike $K$ = {cfg['K']}", (0.01, cfg["K"]), xycoords=("axes fraction", "data"),
                    xytext=(0, 3), textcoords="offset points", color=TEXT_2, fontsize=SMALL)
        ax.set_xlabel("trading day $t$")
        ax.set_ylabel("exercise boundary $b_t$ (index level)")
        ax.set_title(f"{fund}: early-exercise boundary (holder exercises when $I_t \\leq b_t$)")
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=3)
        save_fig(cfg, fig, f"boundary_{fund}")

        # delta surface at the level nearest sigma_bar_0
        jl = int(np.argmin(np.abs(np.log(tab["levels"]) - np.log(sbar0))))
        D = tab["Delta"][jl]  # (N+1, n)
        I = np.exp(tab["x"])
        keep = I >= 40
        cmap = LinearSegmentedColormap.from_list("seq", SEQ_BLUE[::-1])  # dark = -1, light = 0
        fig, ax = plt.subplots(figsize=(WIDTH, 3.3))
        im = ax.pcolormesh(np.arange(N + 1), I[keep], D[:, keep].T, cmap=cmap, vmin=-1, vmax=0, shading="auto",
                           rasterized=True)
        bnd = tab["bound"][jl]
        ax.plot(np.arange(1, N + 1), bnd[1:], color=SERIES[1], lw=1.3, label="exercise boundary $b_t$")
        ax.axhline(cfg["K"], color="white", lw=0.7, ls="--")
        ax.set_ylim(I[keep][0], tab["B"])
        ax.set_xlabel("trading day $t$")
        ax.set_ylabel("index level $I$")
        ax.set_title(f"{fund}: put delta $\\Delta_t(I)$ at $\\sigma$ = {tab['levels'][jl] * ann:.0%} p.a. "
                     f"(knock-out at $B$ = {tab['B']:.0f})")
        ax.grid(False)
        cb = fig.colorbar(im, ax=ax, pad=0.02)
        cb.set_label(r"$\Delta$ (units of $I$ per option)")
        cb.outline.set_linewidth(0.5)
        cb.ax.tick_params(labelsize=8)
        ax.annotate(f"strike $K$ = {cfg['K']}", (0.01, cfg["K"]), xycoords=("axes fraction", "data"), xytext=(0, 3),
                    textcoords="offset points", color="white", fontsize=SMALL)
        ax.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="none", framealpha=0.92)
        save_fig(cfg, fig, f"delta_surface_{fund}")
