"""Phase 7 — no-transaction band network (NTB).

H_t = clip(H_{t-1}, Delta_t - softplus(a_t), Delta_t + softplus(b_t)),  (a_t, b_t) = f_w(x_t)
x_t (standardised): (N-t)/N, ln(I_t/K), ln(B/I_t), Delta_t, Gamma_t I_t, sigma_{t+1}/sigma_L, H_{t-1}.

Trained on the exact objective L = -mean(W) + gamma/2 var(W), with W computed by the discounted form
(plan §1.4). Path events (knock-out, exercise, tau, payoff) do not depend on the policy, so they are
precomputed once from the GJR-t training pool; only H depends on the weights. H_tau = 0 is forced.
Evaluation is always done with the numpy simulator on the test seed (src/evaluate.py), never with this loss.
"""
from __future__ import annotations

import time

import numpy as np
import torch
from torch import nn

from .config import make_rng, project_path, seed_torch, tickers

N_FEAT = 7


class NTBNet(nn.Module):
    def __init__(self, hidden: int, layers: int):
        super().__init__()
        mods, d = [], N_FEAT
        for _ in range(layers):
            mods += [nn.Linear(d, hidden), nn.ReLU()]
            d = hidden
        mods.append(nn.Linear(d, 2))
        self.f = nn.Sequential(*mods)

    def forward(self, x):
        return self.f(x)


def raw_features(t: int, N: int, K: float, B: float, sigma_L: float, I, D, G, sig, Hp, xp=np):
    """Unstandardised features at close t (works for numpy arrays and torch tensors via xp)."""
    tt = xp.full_like(I, (N - t) / N)
    return xp.stack([tt, xp.log(I / K), xp.log(B / I), D, G * I, sig / sigma_L, Hp], -1)


# ----------------------------------------------------------------------------------------------
# Training pool: policy-independent path data as float32 tensors
# ----------------------------------------------------------------------------------------------
def build_pool(cfg: dict, fund: str, n_paths: int, rng, gen_kw: dict | None = None, P: float | None = None) -> dict:
    from .account import simulate_account
    from .simulate import generate_paths
    from .strategies import Unhedged

    paths = generate_paths(cfg, fund, rng, n_paths=n_paths, **(gen_kw or {}))
    ev = simulate_account(paths, Unhedged(), cfg["funds"][fund]["P"] if P is None else P, cfg["c"])  # events only
    I, dl, u = paths["I"], paths["delta"], paths["u"]
    Dt = np.exp(-paths["r"] * u)
    dS = Dt[None, 1:] * (I[:, 1:] + dl[:, 1:]) - Dt[None, :-1] * I[:, :-1]  # (n, N)
    cc = cfg["c"] * Dt[None, :] * I  # D_t c I_t, (n, N+1)
    pool = {
        "I": torch.from_numpy(I.astype(np.float32)), "D": torch.from_numpy(paths["Delta"]),
        "G": torch.from_numpy(paths["Gamma"]), "sig": torch.from_numpy(paths["sig"]),
        "dS": torch.from_numpy(dS.astype(np.float32)), "cc": torch.from_numpy(cc.astype(np.float32)),
        "tau": torch.from_numpy(ev["tau"].astype(np.int64)), "dpay": torch.from_numpy(ev["disc_payoff"].astype(np.float32)),
        "sigma_L": paths["sigma_L"], "B": paths["B"], "K": paths["K"],
    }
    return pool


def feature_stats(pool: dict, N: int) -> tuple[np.ndarray, np.ndarray]:
    """Mean/SD of each feature over alive path-steps (H_{t-1} uses Delta's statistics)."""
    n = pool["I"].shape[0]
    t_idx = torch.arange(N)
    alive = t_idx[None, :] < pool["tau"][:, None]
    I, D, G, sig = pool["I"][:, :N], pool["D"][:, :N], pool["G"][:, :N], pool["sig"][:, :N]
    tt = ((N - t_idx) / N).float().expand(n, N)
    feats = [tt, torch.log(I / pool["K"]), torch.log(pool["B"] / I), D, G * I, sig / pool["sigma_L"], D]
    mu, sd = [], []
    for f in feats:
        v = f[alive].double()
        mu.append(float(v.mean()))
        sd.append(float(v.std()) or 1.0)
    return np.array(mu, dtype=np.float32), np.array(sd, dtype=np.float32)


def pnl_torch(net: NTBNet, pool: dict, idx, P: float, N: int, mu, sd) -> torch.Tensor:
    """Differentiable W for the paths `idx` (discounted form; H_tau = 0 forced)."""
    I, D, G, sig = pool["I"][idx], pool["D"][idx], pool["G"][idx], pool["sig"][idx]
    dS, cc, tau = pool["dS"][idx], pool["cc"][idx], pool["tau"][idx]
    W = P - pool["dpay"][idx]
    Hp = torch.zeros(len(tau))
    K, B, sL = pool["K"], pool["B"], pool["sigma_L"]
    zero = torch.zeros(())
    for t in range(N):
        alive = t < tau
        x = raw_features(t, N, K, B, sL, I[:, t], D[:, t], G[:, t], sig[:, t], Hp, xp=torch)
        # Dead path-steps never affect W (H is forced to 0 below), but after a knock-out the simulated path
        # keeps evolving and I can underflow (e.g. XLK: I ~ 1e-37, so B/I = inf in float32). Their features
        # are zeroed so that 0 * inf = NaN cannot enter the weight gradients. Live steps are unchanged.
        x = torch.where(alive[:, None], (x - mu) / sd, zero)
        out = net(x)
        lo = D[:, t] - nn.functional.softplus(out[:, 0])
        hi = D[:, t] + nn.functional.softplus(out[:, 1])
        H = torch.minimum(torch.maximum(Hp, lo), hi)
        H = torch.where(alive, H, torch.zeros_like(H))
        W = W + H * dS[:, t] - cc[:, t] * torch.abs(H - Hp)
        Hp = H
    return W - cc[:, N] * torch.abs(Hp)


def ww_init_bias(pool: dict, m: float, c: float, gamma: float, N: int) -> float:
    G = pool["G"][:, :N].double()
    I = pool["I"][:, :N].double()
    alive = torch.arange(N)[None, :] < pool["tau"][:, None]
    h = m * torch.pow(3 * c * I * G ** 2 / (2 * gamma), 1 / 3)
    hm = float(h[alive].median().clamp(min=1e-4))
    return float(np.log(np.expm1(hm)))  # softplus^{-1}


# ----------------------------------------------------------------------------------------------
# Training
# ----------------------------------------------------------------------------------------------
def train(cfg: dict, fund: str, log_every: int = 100, iters: int | None = None, tag: str = "",
          gen_kw: dict | None = None, meta: dict | None = None) -> dict:
    """Train one NTB network. gen_kw overrides the training world (Phase 10: model fitted to data up to 2015);
    the model is saved as outputs/models/ntb_{fund}{tag}.pt."""
    nc = cfg["network"]
    N, gam, P = cfg["N"], cfg["gamma"], cfg["funds"][fund]["P"]
    seed_torch(cfg)
    torch.set_num_threads(nc.get("threads", 4))
    rng = make_rng(cfg, "seed_train")
    n_train, n_val = nc["train_pool"], nc["val_pool"]
    pool_all = build_pool(cfg, fund, n_train + n_val, rng, gen_kw)
    tr = {k: (v[:n_train] if torch.is_tensor(v) else v) for k, v in pool_all.items()}
    va = {k: (v[n_train:] if torch.is_tensor(v) else v) for k, v in pool_all.items()}
    del pool_all
    mu, sd = feature_stats(tr, N)
    mu_t, sd_t = torch.from_numpy(mu), torch.from_numpy(sd)

    net = NTBNet(nc["hidden"], nc["layers"])
    b0 = ww_init_bias(tr, 1.0, cfg["c"], gam, N)
    with torch.no_grad():
        last = net.f[-1]
        last.weight.mul_(0.01)
        last.bias.fill_(b0)
    opt = torch.optim.Adam(net.parameters(), lr=nc["lr"])
    gen = torch.Generator().manual_seed(cfg["sim"]["seed_torch"])

    def val_loss() -> float:
        with torch.no_grad():
            Ws = [pnl_torch(net, va, torch.arange(s, min(s + 25_000, n_val)), P, N, mu_t, sd_t)
                  for s in range(0, n_val, 25_000)]
            W = torch.cat(Ws).double()
            return float(-W.mean() + 0.5 * gam * W.var(unbiased=False))

    hist = {"iter": [], "train_loss": [], "val_iter": [], "val_loss": []}
    best = (val_loss(), 0, {k: v.clone() for k, v in net.state_dict().items()})
    hist["val_iter"].append(0)
    hist["val_loss"].append(best[0])
    t0 = time.time()
    n_iter = iters or nc["iters"]
    for it in range(1, n_iter + 1):
        idx = torch.randint(0, n_train, (nc["batch"],), generator=gen)
        W = pnl_torch(net, tr, idx, P, N, mu_t, sd_t)
        loss = -W.mean() + 0.5 * gam * W.var(unbiased=False)
        opt.zero_grad()
        loss.backward()
        if not torch.isfinite(loss) or not all(torch.isfinite(p.grad).all() for p in net.parameters()):
            raise FloatingPointError(f"{fund}: non-finite loss or gradient at iteration {it}")
        nn.utils.clip_grad_norm_(net.parameters(), nc["grad_clip"])
        opt.step()
        hist["iter"].append(it)
        hist["train_loss"].append(float(loss.detach()))
        if it % log_every == 0 or it == n_iter:
            vl = val_loss()
            hist["val_iter"].append(it)
            hist["val_loss"].append(vl)
            if vl < best[0]:
                best = (vl, it, {k: v.clone() for k, v in net.state_dict().items()})
            print(f"  {fund} iter {it:5d}  train L {float(loss.detach()):+.4f}  val L {vl:+.4f}  best {best[0]:+.4f}@{best[1]}"
                  f"  ({time.time() - t0:.0f}s)", flush=True)
    net.load_state_dict(best[2])
    model = {"state_dict": net.state_dict(), "mu": mu, "sd": sd, "hidden": nc["hidden"], "layers": nc["layers"],
             "sigma_L": tr["sigma_L"], "K": tr["K"], "B": tr["B"], "N": N, "best_val_L": best[0],
             "best_iter": best[1], "history": hist, "init_bias": b0, "train_seconds": time.time() - t0,
             "n_train": n_train, "n_val": n_val, "tag": tag, "meta": meta or {}}
    torch.save(model, project_path(cfg, "models") / f"ntb_{fund}{tag}.pt")
    return model


# ----------------------------------------------------------------------------------------------
# Policy wrapper for the numpy simulator
# ----------------------------------------------------------------------------------------------
class NTBPolicy:
    def __init__(self, cfg: dict, fund: str, model: dict | None = None, tag: str = ""):
        m = model or torch.load(project_path(cfg, "models") / f"ntb_{fund}{tag}.pt", weights_only=False)
        self.net = NTBNet(m["hidden"], m["layers"])
        self.net.load_state_dict(m["state_dict"])
        self.net.eval()
        self.mu, self.sd = m["mu"], m["sd"]
        self.N, self.K, self.B, self.sL = m["N"], m["K"], m["B"], m["sigma_L"]
        self.name = "ntb_network" + tag

    def widths(self, t, I, D, G, sig, Hp):
        x = raw_features(t, self.N, self.K, self.B, self.sL, np.asarray(I, float), np.asarray(D, float),
                         np.asarray(G, float), np.asarray(sig, float), np.asarray(Hp, float))
        x = ((x - self.mu) / self.sd).astype(np.float32)
        with torch.no_grad():
            out = self.net(torch.from_numpy(x)).double()
            w = nn.functional.softplus(out).numpy()
        return w[..., 0], w[..., 1]

    def __call__(self, t, I, Hp, D, G, sig, sbar):
        D = np.asarray(D, dtype=float)
        wl, wh = self.widths(t, I, D, G, sig, Hp)
        return np.clip(Hp, D - wl, D + wh)


# ----------------------------------------------------------------------------------------------
# Stage + figures
# ----------------------------------------------------------------------------------------------
def run(cfg: dict) -> None:
    import pandas as pd

    from .utils import save_table

    for fund in tickers(cfg):
        m = train(cfg, fund)
        plot_training(cfg, fund, m)
        plot_learned_band(cfg, fund)
    summarize(cfg)


def summarize(cfg: dict) -> None:
    """ntb_training_summary.csv from the saved models (validation L vs the tuned WW band, both on train seed)."""
    import pandas as pd

    from .utils import save_table

    rows = []
    for fund in tickers(cfg):
        m = torch.load(project_path(cfg, "models") / f"ntb_{fund}.pt", weights_only=False)
        bt = pd.read_csv(project_path(cfg, "tables") / f"band_tuning_{fund}.csv")
        ch = bt.loc[bt["chosen"]].iloc[0]
        rows.append({"fund": fund, "init_val_L": m["history"]["val_loss"][0], "best_val_L": m["best_val_L"],
                     "best_iter": m["best_iter"], "iters": m["history"]["iter"][-1],
                     "ww_m": ch["m"], "ww_train_L": ch["L"], "val_L_minus_ww_train_L": m["best_val_L"] - ch["L"],
                     "train_minutes": m["train_seconds"] / 60, "n_train": m["n_train"], "n_val": m["n_val"]})
    df = pd.DataFrame(rows)
    save_table(cfg, df, "ntb_training_summary")
    print(df.to_string(index=False))


def plot_training(cfg: dict, fund: str, m: dict) -> None:
    import matplotlib.pyplot as plt
    import pandas as pd

    from .plotting import NEUTRAL, SERIES, SMALL, TEXT_2, WIDTH, apply_style, num, save_fig

    apply_style()
    h = m["history"]
    fig, ax = plt.subplots(figsize=(WIDTH, 3.0))
    tl = pd.Series(h["train_loss"]).rolling(50, min_periods=1).mean()
    ax.plot(h["iter"], tl, color=SERIES[0], lw=0.9, label="training loss (batch, 50-iteration mean)")
    ax.plot(h["val_iter"], h["val_loss"], "o-", color=SERIES[1], lw=1.2, ms=3.5,
            label="validation loss (held-out paths)")
    bt = pd.read_csv(project_path(cfg, "tables") / f"band_tuning_{fund}.csv")
    ww = float(bt.loc[bt["chosen"], "L"].iloc[0])
    ax.axhline(ww, color=NEUTRAL, ls="--", lw=0.9)
    ax.annotate(f"Whalley–Wilmott band, tuned $m^*$ (training seed): $L = {num(ww, '.3f')}$", (1.0, ww),
                xycoords=("axes fraction", "data"), xytext=(-4, 4), textcoords="offset points", ha="right",
                color=TEXT_2, fontsize=SMALL)
    ax.axvline(m["best_iter"], color=TEXT_2, lw=0.6, ls=":")
    ax.set_xlabel("iteration")
    ax.set_ylabel(r"$L = -\mathrm{E}[W] + \frac{\gamma}{2}\,\mathrm{Var}(W)$")
    ax.set_title(f"{fund}: training the no-transaction-band network (best validation at iteration {m['best_iter']})")
    lo = min(float(tl.min()), min(h["val_loss"]), ww)
    hi = max(float(tl.max()), max(h["val_loss"]), ww)
    bottom = lo - 0.1 * (hi - lo)
    ax.set_ylim(bottom, bottom + (hi - bottom) / 0.62)  # headroom for the legend above the curves
    ax.legend(loc="upper right")
    save_fig(cfg, fig, f"ntb_training_{fund}")


def plot_learned_band(cfg: dict, fund: str) -> None:
    import matplotlib.pyplot as plt
    import pandas as pd

    from .model import load_params, sigma_bar2
    from .plotting import GRID, SERIES, SMALL, TEXT_2, WIDTH, apply_style, panel_label, save_fig
    from .pricer import load_tables, lookup
    from .strategies import WWBand

    apply_style()
    pol = NTBPolicy(cfg, fund)
    tab = load_tables(cfg, fund)
    p = load_params(cfg, fund)
    bt = pd.read_csv(project_path(cfg, "tables") / f"band_tuning_{fund}.csv")
    m_star = float(bt.loc[bt["chosen"], "m"].iloc[0])
    ww = WWBand(m_star, cfg["c"], cfg["gamma"])
    N = cfg["N"]
    sL = float(np.sqrt(p["sigma2_L"]))
    I = np.linspace(60, tab["B"] - 0.5, 300)
    fig, axes = plt.subplots(1, 3, figsize=(WIDTH, 2.7), sharey=True)
    for k, (ax, t) in enumerate(zip(axes, (10, 125, 240))):
        sb = np.full_like(I, np.sqrt(sigma_bar2(sL ** 2, N - t, p["phi"], p["sigma2_L"])))
        D, G, b = lookup(tab, t, I, sb)
        wl, wh = pol.widths(t, I, D, G, np.full_like(I, sL), D)
        h = ww.half_width(I, G)
        # States with I <= b_t are never alive (the holder exercises), so no training path reaches them and the
        # network's output there is meaningless extrapolation: grey the region out and do not draw the bands.
        live = I > b
        b_t = float(np.max(np.where(live, -np.inf, I))) if (~live).any() else None
        if b_t is not None:
            ax.axvspan(I[0], b_t, color=GRID, alpha=0.7, lw=0)
            ax.text(I[0] + 1.5, 0.92, f"holder\nexercises\n$I \\leq b_t \\approx {b_t:.0f}$", color=TEXT_2,
                    fontsize=SMALL, va="top", linespacing=1.15)
        Dm = np.where(live, D, np.nan)
        ax.fill_between(I, Dm - wl, Dm + wh, where=live, color=SERIES[1], alpha=0.28, lw=0,
                        label="network no-transaction band")
        ax.plot(I, Dm - h, color=SERIES[2], lw=0.9, ls="--", label=f"Whalley–Wilmott band ($m^* = {m_star:g}$)")
        ax.plot(I, Dm + h, color=SERIES[2], lw=0.9, ls="--")
        ax.plot(I, Dm, color=SERIES[0], lw=1.3, label=r"$\Delta_t(I)$ from the pricer")
        panel_label(ax, f"({'abc'[k]})")
        ax.set_title(f"$t$ = {t}", loc="center")
        ax.set_xlabel("index level $I$")
        ax.set_ylim(-1.15, 1.0)
    axes[0].set_ylabel("hedge position $H$ (units of $I$)")
    hl = axes[0].get_legend_handles_labels()
    order = [2, 0, 1]
    fig.legend([hl[0][i] for i in order], [hl[1][i] for i in order], loc="lower center", ncol=3,
               bbox_to_anchor=(0.5, -0.01))
    fig.suptitle(f"{fund}: learned no-transaction band vs Whalley–Wilmott band", x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    save_fig(cfg, fig, f"learned_band_{fund}")
