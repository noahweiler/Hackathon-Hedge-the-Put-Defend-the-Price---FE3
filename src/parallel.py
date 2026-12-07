"""Per-fund workers for `run_all.py --jobs N`: the slow per-fund work (network training, the out-of-sample network and
the backtest) runs in separate processes. Each worker loads the config itself and writes exactly the files the
sequential stage would write. Results do not depend on the process layout: every random stream is seeded per fund and
stage, and torch uses a fixed number of threads (config network.threads).
"""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp


def train_network(config_path: str | None, fund: str) -> str:
    from . import network
    from .config import load_config

    cfg = load_config(config_path)
    m = network.train(cfg, fund)
    network.plot_training(cfg, fund, m)
    network.plot_learned_band(cfg, fund)
    return fund


def backtest_fund(config_path: str | None, fund: str) -> str:
    from . import backtest
    from .config import ROOT, load_config

    cfg = load_config(config_path)
    if not (ROOT / cfg["paths"]["models"] / f"ntb_{fund}{backtest.OOS_TAG}.pt").exists():
        backtest.train_oos_network(cfg, fund)
    backtest.run(cfg, [fund], finalize_after=False)
    return fund


def per_fund(worker, config_path: str | None, funds: list[str], jobs: int) -> None:
    """Run worker(config_path, fund) for every fund, `jobs` at a time; re-raise the first failure."""
    with ProcessPoolExecutor(max_workers=jobs, mp_context=mp.get_context("spawn")) as ex:
        futs = [ex.submit(worker, config_path, f) for f in funds]
        for f in futs:
            print(f"  worker done: {f.result()}", flush=True)
