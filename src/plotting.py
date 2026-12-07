"""Shared matplotlib style for the report figures.

Publication style: serif text with matching STIX math (so σ₁, b_t, P* are typeset, not spelled), regular-weight
titles, thin dark axes on the left and bottom only, light grid, figure widths fixed to a report text width so the
type is the same size in every figure once placed. Every figure is written twice: PNG at 300 dpi (slides, GitHub) and
vector PDF (LaTeX / print).

Palette: validated categorical order (light mode) from the dataviz method: fixed order, never cycled; text in text
inks, not series colours.
"""
from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from .config import project_path  # noqa: E402

SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
TEXT = "#191919"
TEXT_2 = "#555555"
AXIS = "#3d3d3d"
GRID = "#e6e6e6"
NEUTRAL = "#9a9a9a"
SEQ_BLUE = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]
CRISIS_SHADE = "#efefef"

WIDTH = 6.5          # inches: full text width of a letter/A4 report with 1-inch margins
SMALL = 7.5          # annotation font size (pt); body 9, titles 10


def apply_style() -> None:
    plt.rcdefaults()
    plt.rcParams.update({
        # type
        "font.family": "serif", "font.serif": ["STIXGeneral", "Times New Roman", "DejaVu Serif"],
        "mathtext.fontset": "stix", "axes.unicode_minus": True,
        "font.size": 9.0, "axes.titlesize": 10.0, "axes.titleweight": "normal", "axes.titlelocation": "left",
        "axes.titlepad": 6.0, "axes.labelsize": 9.0, "xtick.labelsize": 8.0, "ytick.labelsize": 8.0,
        "legend.fontsize": 8.0, "figure.titlesize": 10.0, "figure.titleweight": "normal",
        # ink
        "text.color": TEXT, "axes.titlecolor": TEXT, "axes.labelcolor": TEXT,
        "xtick.color": AXIS, "ytick.color": AXIS, "xtick.labelcolor": TEXT, "ytick.labelcolor": TEXT,
        # axes and grid
        "axes.edgecolor": AXIS, "axes.linewidth": 0.7, "axes.spines.top": False, "axes.spines.right": False,
        "xtick.direction": "out", "ytick.direction": "out", "xtick.major.size": 3.0, "ytick.major.size": 3.0,
        "xtick.major.width": 0.7, "ytick.major.width": 0.7, "xtick.minor.size": 1.8, "ytick.minor.size": 1.8,
        "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5, "axes.axisbelow": True,
        # marks and legend
        "lines.linewidth": 1.2, "lines.markersize": 4.0, "patch.linewidth": 0.0,
        "legend.frameon": False, "legend.handlelength": 1.8, "legend.borderaxespad": 0.3,
        "axes.prop_cycle": plt.cycler(color=SERIES),
        # output
        "figure.dpi": 110, "savefig.dpi": 300, "savefig.bbox": "tight", "savefig.pad_inches": 0.04,
        "pdf.fonttype": 42, "ps.fonttype": 42,  # embed TrueType: text stays text in the PDF
    })


def num(v: float, spec: str = ".2f") -> str:
    """Format a number with a typographic minus sign (U+2212), as in typeset text."""
    return format(v, spec).replace("-", "\u2212")


def strategy_label(s: str) -> str:
    """Readable name of a strategy code for figure text."""
    if s == "ntb_network":
        return "no-transaction-band network"
    if s.startswith("ww_m"):
        return f"WW band, $m = {s[4:]}$"
    if s.startswith("delta_k"):
        return f"delta hedge every {s[7:]} days" if s[7:] != "1" else "daily delta hedge"
    return s


def panel_label(ax, s: str, x: float = 0.0, y: float = 1.0) -> None:
    """Bold (a), (b), ... in the top-left corner above the axes, the convention for multi-panel figures."""
    ax.annotate(s, (x, y), xycoords="axes fraction", xytext=(0, 5), textcoords="offset points",
                ha="left", va="bottom", fontsize=10, fontweight="bold", color=TEXT, annotation_clip=False)


def save_fig(cfg: dict, fig, name: str):
    out = project_path(cfg, "figures")
    path = out / f"{name}.png"
    fig.savefig(path)
    fig.savefig(out / f"{name}.pdf", metadata={"CreationDate": None})  # no timestamp: same figure, same bytes
    plt.close(fig)
    return path
