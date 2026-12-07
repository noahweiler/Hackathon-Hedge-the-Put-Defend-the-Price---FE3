"""Shared matplotlib style for report figures (static PNGs for a PDF report).

Palette: validated reference categorical order (light mode) from the dataviz method — fixed order,
never cycled; text in text inks, not series colours; recessive grid; thin 2px-equivalent lines.
"""
from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from .config import project_path  # noqa: E402

SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
TEXT = "#191919"
TEXT_2 = "#666666"
GRID = "#e6e6e6"
NEUTRAL = "#9a9a9a"
SEQ_BLUE = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]
CRISIS_SHADE = "#efefef"


def apply_style() -> None:
    plt.rcParams.update({
        "figure.dpi": 110, "savefig.dpi": 160, "savefig.bbox": "tight",
        "font.size": 9.5, "axes.titlesize": 10.5, "axes.titleweight": "bold", "axes.titlelocation": "left",
        "axes.edgecolor": GRID, "axes.labelcolor": TEXT_2, "axes.titlecolor": TEXT,
        "xtick.color": TEXT_2, "ytick.color": TEXT_2, "text.color": TEXT,
        "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
        "axes.spines.top": False, "axes.spines.right": False,
        "lines.linewidth": 1.5, "legend.frameon": False, "legend.fontsize": 8.5,
        "axes.prop_cycle": plt.cycler(color=SERIES),
    })


def save_fig(cfg: dict, fig, name: str):
    path = project_path(cfg, "figures") / f"{name}.png"
    fig.savefig(path)
    plt.close(fig)
    return path
