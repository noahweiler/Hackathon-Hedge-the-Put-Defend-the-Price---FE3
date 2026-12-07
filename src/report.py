"""Phases 12-13: numbers for the deck and the report, read only from outputs/tables.

slide1_summary.csv (+ .md): slide 1 after the title (brief §7). One row per fund and one book row: the hedge in one
    sentence, E[C], SD(W), E[W], L, P*, P, margin, verdict and "write again".
report_numbers.md: a registry of every headline number. Each entry has a stable key, the value as it should be quoted,
    and its source (file, row, column), so any number in the report or deck can be traced and reproduced. The slide 1
    to file mapping is its first section.
No number here is computed from anything other than the tables written by earlier stages.
"""
from __future__ import annotations

import json

import pandas as pd

from .config import project_path, tickers
from .utils import save_table


def _t(cfg: dict, name: str) -> pd.DataFrame:
    return pd.read_csv(project_path(cfg, "tables") / f"{name}.csv")


def _one(df: pd.DataFrame, **where) -> pd.Series:
    m = pd.Series(True, index=df.index)
    for k, v in where.items():
        m &= df[k] == v
    if m.sum() != 1:
        raise KeyError(f"expected one row for {where}, found {int(m.sum())}")
    return df[m].iloc[0]


# ----------------------------------------------------------------------------------------------
# Slide 1
# ----------------------------------------------------------------------------------------------
MODEL_WORLDS = ("vol stress", "shocks", "constant vol", "window")


def slide1_summary(cfg: dict) -> pd.DataFrame:
    rs = _t(cfg, "results_summary").set_index("fund")
    rows = []
    for f in tickers(cfg):
        r = rs.loc[f]
        rb = _t(cfg, f"robustness_{f}")
        mw = rb[rb["group"].isin(MODEL_WORLDS)]
        verdict = (f"P* = {r.P_star:.2f} {'≤' if r.premium_enough == 'yes' else '>'} P = {r.P:.2f}: premium "
                   f"{'enough' if r.premium_enough == 'yes' else 'not enough'} (margin {r.margin:+.2f}, "
                   f"SE {r.se_P_star:.2f})")
        rows.append({"item": f, "hedge": r.hedge, "E_C": r.E_C, "SD_W": r.SD_W, "E_W": r.E_W, "L": r.L,
                     "P_star": r.P_star, "se_P_star": r.se_P_star, "P": r.P, "margin_P_minus_P_star": r.margin,
                     "premium_enough": r.premium_enough, "write_again": r.write_again, "verdict": verdict,
                     "unhedged_P_star": r.unhedged_P_star,
                     "P_star_min_model_worlds": float(mw["P_star_chosen"].min()),
                     "P_star_max_model_worlds": float(mw["P_star_chosen"].max()),
                     "source": f"results_summary.csv (fund={f}); model-world range: robustness_{f}.csv "
                               f"(groups {', '.join(MODEL_WORLDS)})"})
    bk = _one(_t(cfg, "book"), world="gaussian copula", strategy_set="chosen")
    bf = _one(_t(cfg, "book"), world="joint FHS", strategy_set="chosen")
    sum_P = bk.sum_P
    verdict = (f"P*_book = {bk.P_star_book:.2f} {'≤' if bk.premium_enough == 'yes' else '>'} ΣP = {sum_P:.2f}: "
               f"premium {'enough' if bk.premium_enough == 'yes' else 'not enough'} for the three together "
               f"(margin {sum_P - bk.P_star_book:+.2f}, SE {bk.se_P_star_book:.2f})")
    rows.append({"item": "Book (VTI + GLD + XLK)", "hedge": "each contract keeps its own proposed hedge",
                 "E_C": float(rs["E_C"].sum()), "SD_W": bk.SD_X_book, "E_W": bk.E_X_book + sum_P,
                 "L": bk.P_star_book - sum_P, "P_star": bk.P_star_book, "se_P_star": bk.se_P_star_book, "P": sum_P,
                 "margin_P_minus_P_star": sum_P - bk.P_star_book, "premium_enough": bk.premium_enough,
                 "write_again": bk.write_again, "verdict": verdict,
                 "unhedged_P_star": _one(_t(cfg, "book"), world="gaussian copula", strategy_set="unhedged").P_star_book,
                 "P_star_min_model_worlds": min(bk.P_star_book, bf.P_star_book),
                 "P_star_max_model_worlds": max(bk.P_star_book, bf.P_star_book),
                 "source": "book.csv (world=gaussian copula, strategy_set=chosen); E_C = sum of results_summary.csv "
                           "E_C (additive; the copula keeps each fund's Phase 8 marginal); model-world range: "
                           "gaussian copula and joint FHS rows of book.csv"})
    return pd.DataFrame(rows)


def breakeven_vol(cfg: dict) -> pd.DataFrame:
    """Vol multiplier k at which the proposed hedge's P*(k) equals P, by linear interpolation between the Phase 9
    vol-stress worlds (k = 0.75, 1 = base, 1.25; true sigma_1 and sigma_L scaled by k, the desk keeps its model).
    Approximate: P*(k) is not exactly linear. NaN outside [0.75, 1.25]."""
    rows = []
    for f in tickers(cfg):
        rb = _t(cfg, f"robustness_{f}")
        P = float(rb["P"].iloc[0])
        pts = [(1.0, float(_one(rb, group="base")["P_star_chosen"]))]
        for k in cfg["robust"]["vol_stress"]:
            pts.append((float(k), float(_one(rb, group="vol stress", world=f"vol x {k:g}")["P_star_chosen"])))
        pts.sort()
        ks, ps = [k for k, _ in pts], [v for _, v in pts]
        kb = float("nan")
        for (k0, p0), (k1, p1) in zip(pts[:-1], pts[1:]):
            if (p0 - P) * (p1 - P) <= 0 and p1 != p0:
                kb = k0 + (P - p0) * (k1 - k0) / (p1 - p0)
        rows.append({"fund": f, "P": P, **{f"P_star_vol_x{k:g}": v for k, v in zip(ks, ps)},
                     "breakeven_vol_mult": kb,
                     "method": "linear interpolation between the Phase 9 vol-stress rows and the base row "
                               "(robustness_{fund}.csv); approximate"})
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------------------------
# Registry
# ----------------------------------------------------------------------------------------------
class Registry:
    """Rows: key, value as quoted, fmt, source file, row selector (column=value pairs), column."""

    def __init__(self):
        self.rows: list[dict] = []
        self.section = ""

    def sec(self, name: str):
        self.section = name

    def add(self, key: str, value, fmt: str, file: str, where: dict, col: str, note: str = ""):
        shown = value if isinstance(value, str) else format(float(value), fmt)
        self.rows.append({"section": self.section, "key": key, "value": shown, "fmt": fmt, "file": file,
                          "where": json.dumps(where, ensure_ascii=False), "column": col, "note": note})

    def from_row(self, key: str, df: pd.DataFrame, file: str, cols: dict, note: str = "", **where):
        r = _one(df, **where)
        for c, fmt in cols.items():
            self.add(f"{key}.{c}", r[c], fmt, file, where, c, note)

    def frame(self) -> pd.DataFrame:
        return pd.DataFrame(self.rows)

    def markdown(self) -> str:
        out = ["# Report and deck numbers", "",
               "Every number quoted in the report or the deck, with the file, row and column it comes from. "
               "All files are in `outputs/tables/`. They are written by `python run_all.py --stage all`; this "
               "registry (`report_numbers.md`, `report_numbers.csv`) and `slide1_summary.csv` are written by "
               "`--stage report` and read nothing else. Values are shown as they should be quoted. The csv files "
               "keep full precision. Test `test_report_numbers_trace_to_sources` re-derives every value from its "
               "source.", ""]
        for sec in dict.fromkeys(r["section"] for r in self.rows):
            out += [f"## {sec}", "", "| Key | Value | File | Row | Column | Note |", "|---|---|---|---|---|---|"]
            for r in self.rows:
                if r["section"] == sec:
                    row = ", ".join(f"{k}={v}" for k, v in json.loads(r["where"]).items()) or "all"
                    out.append(f"| `{r['key']}` | {r['value']} | `{r['file']}` | {row} | `{r['column']}` | "
                               f"{r['note']} |")
            out.append("")
        return "\n".join(out)


def report_numbers(cfg: dict, slide1: pd.DataFrame) -> Registry:
    R = Registry()
    F = tickers(cfg)

    R.sec("Slide 1 (after the title): per fund and book")
    for _, r in slide1.iterrows():
        k = r["item"].split(" ")[0].lower() if r["item"].startswith("Book") else r["item"]
        for c, fmt in (("E_C", ".2f"), ("SD_W", ".2f"), ("E_W", ".2f"), ("L", ".2f"), ("P_star", ".2f"),
                       ("se_P_star", ".3f"), ("P", ".2f"), ("margin_P_minus_P_star", "+.2f"),
                       ("P_star_min_model_worlds", ".2f"), ("P_star_max_model_worlds", ".2f")):
            R.add(f"slide1.{k}.{c}", r[c], fmt, "slide1_summary.csv", {"item": r["item"]}, c)
        R.add(f"slide1.{k}.write_again", r["write_again"], "", "slide1_summary.csv", {"item": r["item"]},
              "write_again")
        R.add(f"slide1.{k}.hedge", r["hedge"], "", "slide1_summary.csv", {"item": r["item"]}, "hedge")

    R.sec("Data and model (Phases 2-4)")
    ds = _t(cfg, "data_summary")
    for f in F:
        R.from_row(f"data.{f}", ds, "data_summary.csv", {"first_date": "", "last_date": "", "n_obs": ".0f",
                                                        "close_last": ".2f", "trailing_12m_yield_on_S0": ".4f",
                                                        "sd_annualised_sqrt252": ".3f"}, series=f)
    gp = _t(cfg, "garch_params")
    for f in F:
        for p, fmt in (("alpha", ".4f"), ("theta", ".4f"), ("beta", ".4f"), ("nu", ".2f"),
                       ("phi = alpha + theta/2 + beta", ".4f"), ("half-life of variance shock (days)", ".0f"),
                       ("sigma_1 annualised (forecast at cutoff)", ".3f"), ("sigma_L annualised", ".3f"),
                       ("sigma_bar_0 annualised (expected avg over contract)", ".3f")):
            R.from_row(f"model.{f}.{p.split(' ')[0]}", gp, "garch_params.csv", {"estimate": fmt}, fund=f, param=p)
    vd = _t(cfg, "vol_diagnostics")
    for _, r in vd.iterrows():
        key = f"diag.{r['fund']}.{r['series']}.{r['test']}".replace(" ", "_")
        row = {"fund": r["fund"], "series": r["series"], "test": r["test"]}
        R.add(f"{key}.statistic", r["statistic"], ".4g", "vol_diagnostics.csv", row, "statistic")
        if pd.notna(r["p_value"]):
            R.add(f"{key}.p_value", r["p_value"], ".3g", "vol_diagnostics.csv", row, "p_value")
    mc = _t(cfg, "model_comparison")
    for _, r in mc.iterrows():
        R.from_row(f"model_comparison.{r['fund']}.{r['model']}", mc, "model_comparison.csv",
                   {"loglik": ".1f", "aic": ".1f", "bic": ".1f"}, fund=r["fund"], model=r["model"])
    rc = _t(cfg, "resid_corr")
    for a, b in (("VTI", "GLD"), ("VTI", "XLK"), ("GLD", "XLK")):
        R.from_row(f"model.corr_normal_scores.{a}_{b}", rc, "resid_corr.csv", {b: ".3f"}, kind="normal scores",
                   fund=a)

    R.sec("Hedge results on the test seed (Phase 8)")
    for f in F:
        res = _t(cfg, f"results_{f}")
        for s in res["strategy"]:
            R.from_row(f"results.{f}.{s}", res, f"results_{f}.csv",
                       {"E_C": ".3f", "SD_W": ".2f", "E_W": ".2f", "L": ".3f", "P_star": ".2f", "se_P_star": ".3f"},
                       strategy=s)
        r0 = _one(res, strategy="unhedged")
        for c in ("P_knock_out", "P_early_exercise", "P_exercised_at_N", "P_expired_OTM", "mean_tau"):
            R.add(f"results.{f}.{c}", r0[c], ".3f" if c != "mean_tau" else ".0f", f"results_{f}.csv",
                  {"strategy": "unhedged"}, c, "same for every strategy (hedge-independent paths)")
        pdf = _t(cfg, f"paired_diffs_{f}")
        chosen = _one(_t(cfg, "results_summary"), fund=f).chosen_strategy
        ww = [s for s in res["strategy"] if s.startswith("ww_m")]
        for b in ww + ["delta_k1"]:
            m = pdf[(pdf.strategy_a == chosen) & (pdf.strategy_b == b)]
            if len(m) == 1:
                R.from_row(f"paired.{f}.{chosen}_vs_{b}", pdf, f"paired_diffs_{f}.csv",
                           {"L_a_minus_L_b": "+.3f", "se_paired": ".3f", "z": ".1f"}, strategy_a=chosen, strategy_b=b)

    R.sec("Robustness and loss attribution (Phase 9)")
    for f in F:
        rb = _t(cfg, f"robustness_{f}")
        for _, r in rb.iterrows():
            key = f"robust.{f}.{r['group']}.{r['world']}".replace(" ", "_")
            for c, fmt in (("P_star_chosen", ".2f"), ("se_P_star_chosen", ".3f"), ("change_chosen", "+.2f"),
                           ("L_net_minus_L_ww", "+.3f")):
                if pd.notna(r[c]):
                    R.add(f"{key}.{c}", r[c], fmt, f"robustness_{f}.csv", {"world": r["world"]}, c)
        at = _t(cfg, f"attribution_{f}")
        for _, r in at[at.section == "by_exit"].iterrows():
            for c in ("share", "share_of_var", "share_of_worst"):
                R.add(f"attrib.{f}.{r['item'].replace(' ', '_')}.{c}", r[c], ".2f", f"attribution_{f}.csv",
                      {"section": "by_exit", "item": r["item"]}, c)
        cg = _one(at, section="variance_decomposition", item="corr(G, D payoff)")
        R.add(f"attrib.{f}.corr_G_payoff", cg["value"], ".2f", f"attribution_{f}.csv",
              {"section": "variance_decomposition", "item": "corr(G, D payoff)"}, "value")
        for _, r in at[at.section == "by_largest_fall"].iterrows():
            R.add(f"attrib.{f}.fall[{r['item'].split(':')[0]}].p_worst_1pct", r["p_worst_1pct"], ".3f",
                  f"attribution_{f}.csv", {"section": "by_largest_fall", "item": r["item"]}, "p_worst_1pct")
        R.add(f"attrib.{f}.conclusion", "(text)", "ref", f"attribution_{f}.csv", {"section": "conclusion"}, "text",
              "plain-words summary")

    bv = _t(cfg, "breakeven_vol")
    for f in F:
        R.from_row(f"breakeven_vol.{f}", bv, "breakeven_vol.csv", {"breakeven_vol_mult": ".2f"},
                   note="vol multiplier at which P* = P (approximate interpolation)", fund=f)

    R.sec("Historical backtest (Phase 10)")
    bs = _t(cfg, "backtest_summary")
    for _, r in bs.iterrows():
        key = f"backtest.{r['fund']}.{r['variant']}.{r['strategy']}.{r['sample']}".replace(" ", "_")
        row = {"fund": r["fund"], "variant": r["variant"], "strategy": r["strategy"], "sample": r["sample"]}
        for c, fmt in (("n_contracts", ".0f"), ("n_nonoverlapping_years", ".0f"), ("mean_X", ".2f"), ("sd_X", ".2f"),
                       ("mean_pred_sd_X", ".2f"), ("realised_over_pred_sd", ".2f"), ("mean_z", ".2f"),
                       ("sd_z", ".2f"), ("frac_abs_z_gt_2", ".3f"), ("frac_W_negative", ".3f"),
                       ("mean_pred_P_W_negative", ".3f"), ("historical_P_star", ".2f"), ("worst_X", ".2f"),
                       ("mean_C", ".3f")):
            R.add(f"{key}.{c}", r[c], fmt, "backtest_summary.csv", row, c)
        R.add(f"{key}.worst_start", str(r["worst_start"]), "", "backtest_summary.csv", row, "worst_start")
    nv = _t(cfg, "backtest_network_vs_ww")
    for _, r in nv.iterrows():
        R.from_row(f"backtest_network_vs_ww.{r['fund']}.{r['variant']}", nv, "backtest_network_vs_ww.csv",
                   {"mean_diff_X": "+.2f", "pred_mean_diff_X": "+.2f", "mean_diff_X_january": "+.2f",
                    "se_mean_diff_X_january": ".2f", "mean_excess_return": ".3f", "corr_diff_excess_return": "+.2f",
                    "slope_january": "+.1f", "se_slope_january": ".1f", "intercept_january": "+.2f",
                    "se_intercept_january": ".2f", "sd_X_network": ".2f", "sd_X_ww": ".2f"},
                   note="X(network) - X(WW band) per contract vs the fund's realised excess return",
                   fund=r["fund"], variant=r["variant"])
    R.add("backtest.provenance", "(table)", "ref", "backtest_provenance.csv", {}, "all",
          "data and dates behind every estimate in every backtest variant")

    R.sec("Combined book (Phase 11)")
    bk = _t(cfg, "book")
    for _, r in bk.iterrows():
        key = f"book.{r['world']}.{r['strategy_set']}".replace(" ", "_")
        row = {"world": r["world"], "strategy_set": r["strategy_set"]}
        for c, fmt in (("sum_P", ".2f"), ("P_star_book", ".2f"), ("se_P_star_book", ".3f"), ("sum_P_star_i", ".2f"),
                       ("gamma_sum_cov", "+.2f"), ("diversification_vs_sum_P_star_i", "+.2f"),
                       ("margin_sum_P_minus_P_star_book", "+.2f"), ("SD_X_book", ".2f")):
            R.add(f"{key}.{c}", r[c], fmt, "book.csv", row, c)
        R.add(f"{key}.write_again", r["write_again"], "", "book.csv", row, "write_again")
    bc = _t(cfg, "book_cov")
    for _, r in bc[bc["pair"].str.contains("-") & ~bc["pair"].str.contains("own")].iterrows():
        key = f"book_cov.{r['world']}.{r['strategy_set']}.{r['pair']}".replace(" ", "_")
        row = {"world": r["world"], "strategy_set": r["strategy_set"], "pair": r["pair"]}
        R.add(f"{key}.corr_X", r["corr_X"], ".3f", "book_cov.csv", row, "corr_X")
        R.add(f"{key}.gamma_cov", r["gamma_cov"], "+.3f", "book_cov.csv", row, "gamma_cov")
    bb = _t(cfg, "book_backtest")
    for _, r in bb.iterrows():
        key = f"book_backtest.{r['variant']}.{r['strategy_set'].split(' (')[0]}".replace(" ", "_")
        row = {"strategy_set": r["strategy_set"]}
        for c, fmt in (("n_common_starts", ".0f"), ("realised_mean_X_book", ".2f"), ("realised_SD_X_book", ".2f"),
                       ("historical_P_star_book", ".2f"), ("realised_corr_VTI_XLK", ".2f"),
                       ("realised_corr_VTI_GLD", ".2f"), ("realised_corr_GLD_XLK", ".2f"),
                       ("historical_sum_P_star_i", ".2f"), ("historical_gamma_sum_cov", "+.2f"),
                       ("frac_book_W_negative", ".3f"), ("worst_X_book", ".2f")):
            R.add(f"{key}.{c}", r[c], fmt, "book_backtest.csv", row, c)
        R.add(f"{key}.worst_start", str(r["worst_start"]), "", "book_backtest.csv", row, "worst_start")
    return R


# Figures for the report body (brief §6 items), copied to outputs/figures_report/ with an index. All other figures stay
# in outputs/figures/ for the appendix.
REPORT_FIGURES = [
    ("cond_vol_VTI", "Model (brief §4)",
     "Annualised one-day conditional volatility of VTI from the GJR-GARCH(1,1,1)-t fit to daily total returns up to "
     "19 Nov 2026. Volatility clusters and spikes (2008, 2020), which a constant-volatility model cannot reproduce. "
     "The dot is the one-step forecast σ₁ at the cutoff; the dashed line is the long-run level σ_L. GLD and XLK "
     "versions are in outputs/figures (appendix)."),
    *[(f"frontier_{f}", "1. How we hedge and why",
       f"{f}: expected trading cost E[C] against residual risk SD(W) for every candidate strategy on the same 100,000 "
       "test paths (common random numbers). Blue: Whalley-Wilmott band over the m grid (ring: tuned m*); orange: "
       "delta hedging every k days; green: the no-transaction-band network. The unhedged position (E[C] = 0) is off "
       "scale; its SD(W) is printed in the panel.") for f in ("VTI", "GLD", "XLK")],
    ("learned_band_VTI", "1. How we hedge and why",
     "VTI: the network's no-transaction band (shaded) around the pricer delta Δ_t(I), next to the Whalley-Wilmott band "
     "(dashed) at three dates, with volatility at its long-run level and previous position equal to Δ. Inside the "
     "band the hedge is left unchanged; outside it the position moves to the nearest edge. Grey: states where the "
     "holder exercises (I ≤ b_t), never reached alive. Far below the strike early in the contract (panel a, I < 70) "
     "the state is rarely visited and the network extrapolates."),
    *[(f"X_hist_{f}", "2-3. Risk left; P* vs P",
       f"{f}: distribution of the writer's result X = W − P on 100,000 test paths, unhedged vs the proposed hedge, "
       "density on a log scale over the full range (nothing clipped). The legend gives E[X], SD(X) and the required "
       "premium `P* = −E[X] + (γ/2) Var(X)`. Dotted line: W = 0, where the premium is used up.")
      for f in ("VTI", "GLD", "XLK")],
    *[(f"backtest_X_{f}", "4. Why believe the numbers (backtest)",
       f"{f}: historical backtest. (a) Realised X of every one-year contract started monthly (index rescaled to "
       "100 at each start, same K and B), crises shaded. (b) Its z-score against the model's predicted mean and SD "
       "for that start (5,000 simulated paths); dotted lines at ±2. Out-of-sample variants use only data before "
       "each start; contracts overlap, so about one independent observation per year.") for f in ("VTI", "GLD", "XLK")],
    ("error_vs_gap_XLK", "5. When not to rely on the hedge",
     "XLK: each test path's outcome X under the proposed hedge against (a) its largest one-day fall and (b) its peak "
     "annualised volatility while the contract is alive (log x-axes). Orange: all worst-1% paths; blue line: median "
     "X within 40 quantile bins; dotted line: worst-1% threshold. The worst outcomes are large one-day gaps that no "
     "daily hedge can remove."),
    ("book_premium", "6. The three contracts together",
     "Required premium for the three contracts held together, `P*_book = Σ_i P*_i + γ Σ_{i<j} Cov(X_i, X_j)` (exact "
     "on 100,000 joint paths per world), split into each fund's own `P*_i` and the co-movement add-on, under the Gaussian "
     "copula (main model) and joint filtered historical simulation, for the proposed hedges and the WW bands. Dashed "
     "line: the premium received, Σ P = $12.67. {book_note}"),
    ("book_correlation", "6. The three contracts together",
     "Correlation of the hedged outcomes X_i, X_j per pair under the proposed hedges: Gaussian copula, joint FHS and "
     "the historical backtest (realised X on common monthly start dates), next to the daily shock correlation the "
     "model starts from (grey). The historical contracts overlap (about 18 independent years), so the historical "
     "values are imprecise."),
]


def _caption_notes(cfg: dict) -> dict:
    """Numbers for captions, read from the tables so the captions never go stale."""
    T = project_path(cfg, "tables")
    book = pd.read_csv(T / "book.csv")
    un = book[book.strategy_set == "unhedged"].set_index("world")["P_star_book"]
    se = book.loc[book.strategy_set != "unhedged", "se_P_star_book"].max()
    return {"book_note": f"Simulation SE of each total ≤ {se:.2f}. Unhedged book (off scale): "
                         f"{un['gaussian copula']:.2f} (copula), {un['joint FHS']:.2f} (joint FHS)."}


def _fill(cap: str, notes: dict) -> str:
    """Fill {name} placeholders only (captions contain literal braces such as Σ_{i<j})."""
    for k, v in notes.items():
        cap = cap.replace("{" + k + "}", v)
    return cap


def copy_report_figures(cfg: dict) -> list[str]:
    import shutil

    src = project_path(cfg, "figures")
    dst = src.parent / "figures_report"
    dst.mkdir(exist_ok=True)
    for old in [*dst.glob("*.png"), *dst.glob("*.pdf")]:  # the folder holds exactly the current selection
        old.unlink()
    notes = _caption_notes(cfg)
    lines = ["# Report figures", "",
             "Copied from `outputs/figures/` by `python run_all.py --stage report` (`src/report.py::REPORT_FIGURES`). "
             "Do not edit here: rerun the stage. Each figure is given as a 300-dpi PNG (slides, web) and a vector PDF "
             "(LaTeX, print); both are drawn at 6.5 in wide, the text width of a report with 1-inch margins, so "
             "include them at `width=\\textwidth` and the type matches across figures. Every other figure in "
             "`outputs/figures/` is appendix material.", ""]
    for i, (name, sec, cap) in enumerate(REPORT_FIGURES, 1):
        for ext in ("png", "pdf"):
            if not (src / f"{name}.{ext}").exists():
                raise FileNotFoundError(f"report figure missing: {src / f'{name}.{ext}'}")
            shutil.copy2(src / f"{name}.{ext}", dst / f"{name}.{ext}")
        lines += [f"**Figure {i}.** `{name}.png` / `{name}.pdf` · report section: {sec}", "",
                  _fill(cap, notes), "", f"![Figure {i}]({name}.png)", ""]
    (dst / "README.md").write_text("\n".join(lines))
    return [f"{n}.png" for n, _, _ in REPORT_FIGURES]


def run(cfg: dict) -> None:
    copy_report_figures(cfg)
    save_table(cfg, breakeven_vol(cfg), "breakeven_vol")
    s1 = slide1_summary(cfg)
    save_table(cfg, s1, "slide1_summary")
    reg = report_numbers(cfg, s1)
    save_table(cfg, reg.frame(), "report_numbers", md=False)
    (project_path(cfg, "tables") / "report_numbers.md").write_text(reg.markdown())
    print(s1[["item", "E_C", "SD_W", "L", "P_star", "P", "margin_P_minus_P_star", "write_again"]].round(3)
          .to_string(index=False))
