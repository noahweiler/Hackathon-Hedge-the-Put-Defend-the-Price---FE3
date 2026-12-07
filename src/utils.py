"""Small output helpers: every table goes to outputs/tables as .csv (full precision) + .md copy."""
from __future__ import annotations

import math

import pandas as pd

from .config import project_path


def _fmt(v) -> str:
    if v is None:
        return ""
    if isinstance(v, float):
        if math.isnan(v):
            return ""
        if v != 0 and (abs(v) >= 1e6 or abs(v) < 1e-4):
            return f"{v:.4g}"
        return f"{v:.6g}"
    return str(v).replace("|", "\\|").replace("\n", " ")


def to_markdown(df: pd.DataFrame) -> str:
    cols = [str(c) for c in df.columns]
    lines = ["| " + " | ".join(cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for row in df.itertuples(index=False):
        lines.append("| " + " | ".join(_fmt(v) for v in row) + " |")
    return "\n".join(lines) + "\n"


def save_table(cfg: dict, df: pd.DataFrame, name: str, md: bool = True):
    """Write outputs/tables/{name}.csv (+ .md). Returns the csv path."""
    out = project_path(cfg, "tables")
    csv_path = out / f"{name}.csv"
    df.to_csv(csv_path, index=False)
    if md:
        (out / f"{name}.md").write_text(to_markdown(df))
    return csv_path
