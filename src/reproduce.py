"""Phase 12, check C11: a clean rerun from the frozen raw data reproduces every table exactly.

    python -m src.reproduce --dest DIR [--jobs 3]       # fresh copy, full rerun, diff
    python -m src.reproduce --dest DIR --diff-only      # diff an existing rerun

1. Fresh copy: only the code (run_all.py, config.yaml, requirements.txt, pytest.ini, src/, tests/) and the frozen raw
   data (data/raw/) are copied to DIR. There is no data/clean, no outputs and no trained model or pricer table.
2. `python run_all.py --stage all --jobs N` runs in DIR.
3. Every file in this project's outputs/tables is compared with the rerun's copy:
   - csv files cell by cell as text, so equal text means bit-identical floats; columns listed in VOLATILE are
     wall-clock timings and are excluded;
   - other files byte for byte.
   The result is outputs/tables/rerun_diff.csv, which test C11 reads.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

from .config import ROOT, load_config, project_path

COPY = ["run_all.py", "config.yaml", "requirements.txt", "pytest.ini", "src", "tests", "data/raw"]
VOLATILE = {"ntb_training_summary.csv": ["train_minutes"]}          # wall-clock time, not a result
SKIP = {"rerun_diff.csv", "rerun_diff.md", "ntb_training_summary.md"}  # this report; md copy of a timed table


def fresh_copy(dest: Path) -> None:
    if dest.exists():
        raise FileExistsError(f"{dest} exists; give a new directory so the rerun starts clean")
    dest.mkdir(parents=True)
    ign = shutil.ignore_patterns("__pycache__", "*.pyc", ".pytest_cache", ".DS_Store")
    for item in COPY:
        src = ROOT / item
        if not src.exists():  # tests/ and pytest.ini are not in the public repository; the rerun does not need them
            print(f"  not present, not copied: {item}")
            continue
        if src.is_dir():
            shutil.copytree(src, dest / item, ignore=ign)
        else:
            (dest / item).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest / item)


def rerun(dest: Path, jobs: int) -> float:
    t0 = time.time()
    log = dest / "rerun.log"
    with open(log, "w") as fh:
        p = subprocess.run([sys.executable, "run_all.py", "--stage", "all", "--jobs", str(jobs)], cwd=dest,
                           stdout=fh, stderr=subprocess.STDOUT)
    if p.returncode != 0:
        raise RuntimeError(f"clean rerun failed (exit {p.returncode}); see {log}")
    return time.time() - t0


def _num(s: pd.Series) -> pd.Series:
    return pd.to_numeric(s, errors="coerce")


def compare_file(a: Path, b: Path) -> dict:
    out = {"in_project": a.exists(), "in_rerun": b.exists(), "n_rows": np.nan, "n_cols": np.nan,
           "n_cells_different": np.nan, "max_abs_diff": np.nan, "excluded_columns": ""}
    if not (a.exists() and b.exists()):
        return {**out, "identical": False}
    if a.suffix != ".csv":
        return {**out, "identical": a.read_bytes() == b.read_bytes()}
    da = pd.read_csv(a, dtype=str, keep_default_na=False)
    db = pd.read_csv(b, dtype=str, keep_default_na=False)
    drop = VOLATILE.get(a.name, [])
    da, db = da.drop(columns=drop, errors="ignore"), db.drop(columns=drop, errors="ignore")
    out.update(n_rows=len(da), n_cols=da.shape[1], excluded_columns=";".join(drop))
    if list(da.columns) != list(db.columns) or da.shape != db.shape:
        return {**out, "identical": False, "n_cells_different": np.nan}
    diff = da.to_numpy() != db.to_numpy()
    mad = 0.0
    for j, c in enumerate(da.columns):
        if diff[:, j].any():
            x, y = _num(da[c]), _num(db[c])
            d = (x - y).abs()
            mad = max(mad, float(d.max()) if d.notna().any() else np.inf)
    return {**out, "identical": not diff.any(), "n_cells_different": int(diff.sum()), "max_abs_diff": mad}


def diff_tables(cfg: dict, dest: Path, seconds: float | None = None) -> pd.DataFrame:
    here = project_path(cfg, "tables")
    there = dest / cfg["paths"]["tables"]
    names = sorted({p.name for p in here.iterdir() if p.is_file()} | {p.name for p in there.iterdir() if p.is_file()})
    rows = [{"file": n, **compare_file(here / n, there / n)} for n in names if n not in SKIP]
    df = pd.DataFrame(rows)
    df["rerun_dir"] = str(dest)
    df["rerun_minutes"] = np.nan if seconds is None else seconds / 60
    from .utils import save_table

    save_table(cfg, df, "rerun_diff")
    return df


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dest", required=True)
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--diff-only", action="store_true")
    a = ap.parse_args(argv)
    cfg = load_config()
    dest = Path(a.dest).resolve()
    secs = None
    if not a.diff_only:
        fresh_copy(dest)
        secs = rerun(dest, a.jobs)
    df = diff_tables(cfg, dest, secs)
    bad = df[~df["identical"]]
    print(f"{len(df)} files compared; {len(bad)} differ")
    if len(bad):
        print(bad.to_string(index=False))
    return 0 if bad.empty else 1


if __name__ == "__main__":
    sys.exit(main())
