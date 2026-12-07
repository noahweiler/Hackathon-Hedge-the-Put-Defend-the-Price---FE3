"""Pipeline entry point.

    python run_all.py --stage data            # Phase 2: load frozen raw data (download only if none), clean, check
    python run_all.py --stage data --refresh-data   # force a new download (new dated raw files)
    python run_all.py --stage all --jobs 3    # same outputs; trains and backtests the three funds in parallel
    python run_all.py --stage all             # every stage in order: data model pricer sim strategies eval robust
                                              #   backtest book report

Stages run in the order listed in STAGES. A stage that is not implemented yet stops `all`
with a clear message rather than skipping silently.
"""
from __future__ import annotations

import argparse
import sys
import time

from src.config import ROOT, load_config


def _stage_data(cfg, args):
    from src import data

    data.run(cfg, refresh=args.refresh_data)


def _stage_model(cfg, args):
    from src import model

    model.run_phase3(cfg)
    model.run_phase4(cfg)


def _stage_pricer(cfg, args):
    from src import pricer

    pricer.run(cfg)


def _stage_sim(cfg, args):
    from src import simulate

    simulate.run_phase6(cfg)


def _stage_strategies(cfg, args):
    from src import strategies

    strategies.tune_band(cfg)
    try:
        from src import network
    except ImportError:
        return
    if args.jobs > 1:
        from src.parallel import per_fund, train_network

        per_fund(train_network, args.config, list(cfg["funds"]), args.jobs)
        network.summarize(cfg)
    else:
        network.run(cfg)


def _stage_eval(cfg, args):
    from src import evaluate

    evaluate.run(cfg)


def _stage_robust(cfg, args):
    from src import robustness

    robustness.run(cfg)


def _stage_backtest(cfg, args):
    from src import backtest

    if args.jobs > 1:
        from src.parallel import backtest_fund, per_fund

        per_fund(backtest_fund, args.config, list(cfg["funds"]), args.jobs)
        backtest.finalize(cfg)
        return
    for f in cfg["funds"]:  # the out-of-sample network (data to 2015) is trained once per fund if missing
        if not (ROOT / cfg["paths"]["models"] / f"ntb_{f}{backtest.OOS_TAG}.pt").exists():
            backtest.train_oos_network(cfg, f)
    backtest.run(cfg)


def _stage_book(cfg, args):
    from src import book

    book.run(cfg)


def _stage_report(cfg, args):
    from src import report

    report.run(cfg)


def _not_yet(phase: str):
    def _f(cfg, args):
        raise NotImplementedError(f"stage not implemented yet ({phase})")

    return _f


STAGES = {
    "data": _stage_data,
    "model": _stage_model,
    "pricer": _stage_pricer,
    "sim": _stage_sim,
    "strategies": _stage_strategies,
    "eval": _stage_eval,
    "robust": _stage_robust,
    "backtest": _stage_backtest,
    "book": _stage_book,
    "report": _stage_report,
}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--stage", required=True, choices=[*STAGES, "all"])
    ap.add_argument("--config", default=None, help="path to config.yaml (default: project root)")
    ap.add_argument("--refresh-data", action="store_true", help="re-download raw data instead of using frozen files")
    ap.add_argument("--jobs", type=int, default=1,
                    help="processes for the per-fund network training and backtest (results do not depend on it)")
    args = ap.parse_args(argv)
    cfg = load_config(args.config)

    todo = list(STAGES) if args.stage == "all" else [args.stage]
    for name in todo:
        t0 = time.time()
        print(f"\n=== stage: {name} ===")
        try:
            STAGES[name](cfg, args)
        except NotImplementedError as e:
            print(f"STOP at stage '{name}': {e}")
            return 2
        print(f"=== stage {name} done in {time.time() - t0:.1f}s ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
