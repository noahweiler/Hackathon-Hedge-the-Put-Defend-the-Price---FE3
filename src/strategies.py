"""Phase 7 — hedging strategies. Interface (vectorised over paths):
    policy(t, I_t, H_prev, Delta_t, Gamma_t, sigma_t, sigma_bar_t) -> H_t
The simulator overrides with H_t = 0 at tau and after.
"""
from __future__ import annotations

import numpy as np


class Unhedged:
    name = "unhedged"

    def __call__(self, t, I, Hp, D, G, sig, sbar):
        return np.zeros_like(I)


class DeltaK:
    """H_t = Delta_t if t mod k == 0, else H_{t-1} (t = 0 always rebalances)."""

    def __init__(self, k: int):
        self.k = k
        self.name = f"delta_k{k}"

    def __call__(self, t, I, Hp, D, G, sig, sbar):
        return np.asarray(D, dtype=float) if t % self.k == 0 else Hp


class WWBand:
    """Whalley-Wilmott no-trade band around Delta: h = m (3 c I Gamma^2 / (2 gamma))^(1/3)."""

    def __init__(self, m: float, c: float, gamma: float):
        self.m, self.c, self.gamma = m, c, gamma
        self.name = f"ww_m{m:g}"

    def half_width(self, I, G):
        return self.m * np.cbrt(3.0 * self.c * I * np.asarray(G, dtype=float) ** 2 / (2.0 * self.gamma))

    def __call__(self, t, I, Hp, D, G, sig, sbar):
        D = np.asarray(D, dtype=float)
        h = self.half_width(I, G)
        return np.clip(Hp, D - h, D + h)


# ----------------------------------------------------------------------------------------------
# Metrics shared by tuning and evaluation
# ----------------------------------------------------------------------------------------------
def objective(W: np.ndarray, gamma: float) -> float:
    """L = -E[W] + gamma/2 Var(W) (population variance over simulated paths)."""
    return float(-W.mean() + 0.5 * gamma * W.var())


def summary(res: dict, P: float, gamma: float) -> dict:
    W, X = res["W"], res["W"] - P
    return {"E_C": float(res["C"].mean()), "SD_W": float(W.std()), "E_W": float(W.mean()),
            "L": objective(W, gamma), "P_star": float(-X.mean() + 0.5 * gamma * X.var()),
            "mean_trades": float(res["n_trades"].mean())}


# ----------------------------------------------------------------------------------------------
# WW band tuning on the train seed (Phase 7)
# ----------------------------------------------------------------------------------------------
def tune_band(cfg: dict) -> dict:
    import pandas as pd

    from .account import simulate_account
    from .config import make_rng, tickers
    from .simulate import generate_paths
    from .utils import save_table

    c, gam = cfg["c"], cfg["gamma"]
    chosen = {}
    for fund in tickers(cfg):
        P = cfg["funds"][fund]["P"]
        paths = generate_paths(cfg, fund, make_rng(cfg, "seed_train"))
        rows = []
        for m in cfg["band"]["m_grid"]:
            res = simulate_account(paths, WWBand(m, c, gam), P, c)
            rows.append({"fund": fund, "m": m, **summary(res, P, gam)})
        df = pd.DataFrame(rows)
        j = int(df["L"].idxmin())
        df["chosen"] = False
        df.loc[j, "chosen"] = True
        df["seed"] = "train (seed_train)"
        m_star = float(df.loc[j, "m"])
        edge = m_star in (min(cfg["band"]["m_grid"]), max(cfg["band"]["m_grid"]))
        df["note"] = "optimum at the edge of m_grid" if edge else ""
        save_table(cfg, df, f"band_tuning_{fund}")
        chosen[fund] = m_star
        print(f"\n{fund}: band tuning on train seed (chosen m = {m_star}{' - EDGE OF GRID' if edge else ''})")
        print(df[["m", "E_C", "SD_W", "E_W", "L", "P_star", "mean_trades"]].round(4).to_string(index=False))
        del paths
    return chosen
