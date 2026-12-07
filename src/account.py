"""Phase 6 — event logic and the hedging account (brief §3), in two independent forms.

At each close t >= 1 for paths still alive, in this order (IMPLEMENTATION_PLAN §3 Phase 6):
  1. accrue interest; credit/debit H_{t-1} delta_t
  2. I_t >= B          -> knock-out: tau = t, trade to H_t = 0 (with cost), payoff 0
  3. else t = N        -> tau = N, trade to 0, pay (K - I_N)^+
  4. else I_t <= b_t   -> holder exercises: tau = t, trade to 0, pay K - I_t
  5. else              -> trade to the strategy's target H_t, pay the cost
After tau: H = 0, cash accrues at r to N.

Form A (literal recursion, brief §3):  M_0 = P - H_0 I_0 - c I_0 |H_0|;
   M_t = e^{r du} M_{t-1} + H_{t-1} delta_t - (H_t - H_{t-1}) I_t - c I_t |H_t - H_{t-1}|  (- payoff at tau);
   W = e^{-r u_N} M_N.
Form B (discounted, plan §1.4):  W = P + G - C_tilde - D_tau payoff,
   G = sum_t H_{t-1} [D_t (I_t + delta_t) - D_{t-1} I_{t-1}],  C_tilde = sum_t D_t c I_t |dH_t|.
"""
from __future__ import annotations

import numpy as np

EXIT_NAMES = {0: "knock-out", 1: "early exercise", 2: "exercised at N", 3: "expired OTM"}


def simulate_account(paths: dict, policy, P: float, c: float, bound: np.ndarray | None = None,
                     exercise: str = "boundary", record_H: bool = False) -> dict:
    """Run one strategy on precomputed paths. policy(t, I_t, H_prev, Delta_t, Gamma_t, sigma_t, sbar_t) -> H_t.

    exercise: 'boundary' (I_t <= b_t, default), 'never' (European: only at N), 'level:<x>' (I_t <= x).
    """
    I, delta, u, du = paths["I"], paths["delta"], paths["u"], paths["du"]
    r, B, K = paths["r"], paths["B"], paths["K"]
    bound = paths["bound"] if bound is None else bound
    n, N1 = I.shape
    N = N1 - 1
    D = np.exp(-r * u)
    growth = np.exp(r * du)

    alive = np.ones(n, dtype=bool)
    tau = np.full(n, N, dtype=np.int16)
    exit_type = np.full(n, -1, dtype=np.int8)
    Hs = np.zeros((n, N1), dtype=np.float32) if record_H else None

    # t = 0: first trade (no knock-out or exercise check at t = 0)
    H = np.asarray(policy(0, I[:, 0], np.zeros(n), paths["Delta"][:, 0], paths["Gamma"][:, 0], paths["sig"][:, 0],
                          paths["sbar"][:, 0]), dtype=float)
    cost = c * I[:, 0] * np.abs(H)
    M = P - H * I[:, 0] - cost
    C = cost.copy()
    Ct = D[0] * cost
    G = np.zeros(n)
    dpay = np.zeros(n)
    n_trades = (H != 0).astype(np.int32)
    if record_H:
        Hs[:, 0] = H

    for t in range(1, N1):
        It, dt_ = I[:, t], delta[:, t]
        M = growth[t - 1] * M + H * dt_
        G += H * (D[t] * (It + dt_) - D[t - 1] * I[:, t - 1])
        if alive.any():
            ko = alive & (It >= B)
            if t == N:
                end_N = alive & ~ko
                ex = np.zeros(n, dtype=bool)
            else:
                end_N = np.zeros(n, dtype=bool)
                if exercise == "boundary":
                    ex = alive & ~ko & (It <= bound[:, t])
                elif exercise == "never":
                    ex = np.zeros(n, dtype=bool)
                elif exercise.startswith("level:"):
                    ex = alive & ~ko & (It <= float(exercise.split(":")[1]))
                else:
                    raise ValueError(exercise)
            cont = alive & ~ko & ~end_N & ~ex
            target = np.asarray(policy(t, It, H, paths["Delta"][:, t], paths["Gamma"][:, t], paths["sig"][:, t],
                                       paths["sbar"][:, t]), dtype=float) if t < N else np.zeros(n)
            Hn = np.where(cont, target, 0.0)
            dH = Hn - H
            cost = c * It * np.abs(dH)
            M = M - dH * It - cost
            C += cost
            Ct += D[t] * cost
            n_trades += (dH != 0)
            pay = np.zeros(n)
            pay[ex] = K - It[ex]
            pay[end_N] = np.maximum(K - It[end_N], 0.0)
            M = M - pay
            dpay += D[t] * pay
            ending = ko | ex | end_N
            tau[ending] = t
            exit_type[ko] = 0
            exit_type[ex] = 1
            exit_type[end_N & (It < K)] = 2
            exit_type[end_N & (It >= K)] = 3
            alive = cont
            H = Hn
        if record_H:
            Hs[:, t] = H
    W = D[N] * M
    W_disc = P + G - Ct - dpay
    out = {"W": W, "W_disc": W_disc, "X": W - P, "C": C, "Ctilde": Ct, "G": G, "disc_payoff": dpay, "tau": tau,
           "exit": exit_type, "n_trades": n_trades}
    if record_H:
        out["H"] = Hs
    return out
