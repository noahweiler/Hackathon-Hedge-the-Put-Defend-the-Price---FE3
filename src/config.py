"""Load config.yaml, resolve project paths, and create seeded random generators.

Every constant and seed lives in config.yaml. Functions elsewhere take `cfg` (a dict) as an
argument so robustness runs can pass a modified copy (see `load_config(overrides=...)`).
"""
from __future__ import annotations

import copy
import datetime as dt
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "config.yaml"

_REQUIRED_TOP = [
    "trade_date", "final_date", "N", "data_cutoff", "r", "c", "gamma", "K", "funds",
    "sim", "pricer", "band", "delta_k", "network", "backtest", "paths", "data",
]
_REQUIRED_SEEDS = ["seed_train", "seed_test", "seed_robust", "seed_book", "seed_torch", "seed_boot", "seed_backtest"]


def _deep_update(base: dict, upd: dict) -> dict:
    for k, v in upd.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            _deep_update(base[k], v)
        else:
            base[k] = v
    return base


def _validate(cfg: dict) -> None:
    missing = [k for k in _REQUIRED_TOP if k not in cfg]
    if missing:
        raise KeyError(f"config.yaml missing keys: {missing}")
    for k in ("trade_date", "final_date", "data_cutoff"):
        if not isinstance(cfg[k], dt.date):
            raise TypeError(f"config '{k}' must be a YYYY-MM-DD date, got {cfg[k]!r}")
    if cfg["data_cutoff"] > cfg["trade_date"]:
        raise ValueError("data_cutoff is after trade_date: estimates would use future data")
    for fund, spec in cfg["funds"].items():
        for key in ("S0", "B", "P"):
            if key not in spec:
                raise KeyError(f"fund {fund} missing '{key}'")
    seeds = [cfg["sim"][s] for s in _REQUIRED_SEEDS]
    if len(set(seeds)) != len(seeds):
        raise ValueError(f"seeds must be distinct: {seeds}")


def load_config(path: str | Path | None = None, overrides: dict | None = None) -> dict:
    """Read config.yaml (or `path`), apply nested `overrides`, validate, return a dict."""
    with open(path or CONFIG_PATH) as f:
        cfg = yaml.safe_load(f)
    if overrides:
        cfg = _deep_update(copy.deepcopy(cfg), overrides)
    _validate(cfg)
    return cfg


def project_path(cfg: dict, key: str, create: bool = True) -> Path:
    """Absolute path for cfg['paths'][key] (e.g. 'raw', 'clean', 'tables'), created if needed."""
    p = ROOT / cfg["paths"][key]
    if create:
        p.mkdir(parents=True, exist_ok=True)
    return p


def tickers(cfg: dict) -> list[str]:
    return list(cfg["funds"].keys())


def make_rng(cfg: dict, seed_name: str) -> np.random.Generator:
    """The only way code in this project should obtain numpy randomness."""
    return np.random.default_rng(cfg["sim"][seed_name])


def seed_torch(cfg: dict) -> None:
    import torch  # lazy: torch is only needed in Phase 7

    torch.manual_seed(cfg["sim"]["seed_torch"])
