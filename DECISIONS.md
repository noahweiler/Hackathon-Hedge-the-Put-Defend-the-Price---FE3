# DECISIONS — Hedging three short knock-out American puts (VTI, GLD, XLK)

Decision log for the hackathon "Hedge the Put, Defend the Price" (`hedging_brief.pdf`).
The implementation follows `IMPLEMENTATION_PLAN.md`. Every number in the report and deck is written
to `outputs/` by code; nothing is hand-typed.

## 1. How to run

```bash
pip install -r requirements.txt          # Python 3.13; exact versions used are pinned
python run_all.py --stage all --jobs 3   # every stage, in order, from frozen data in data/raw/ (89 min measured, 10-core laptop)
python run_all.py --stage all            # same outputs, one process (about 3 h: trainings and backtest run fund by fund)
python run_all.py --stage data           # one stage: data | model | pricer | sim | strategies | eval | robust |
                                         #            backtest | book | report
python run_all.py --stage data --refresh-data   # re-download raw data (new dated files) instead of using frozen ones
pytest                                   # all validation checks (tests/test_checks.py)
pytest -m phase2                         # checks of one phase
python -m src.reproduce --dest /tmp/rerun_X     # C11: fresh copy of code + frozen data, full rerun, table diff
```

`tests/` and `pytest.ini` are kept out of the GitHub repository (team decision); the two `pytest` lines need them.
`src.reproduce` copies them only when present, so C11 also runs from a clone of the repository.

`--jobs` only changes how many processes run the per-fund work: every random stream is seeded per fund and
stage, and torch uses a fixed thread count (`network.threads`), so the outputs are identical either way.
Every number quoted in the report or deck is listed, with its file, row and column, in
`outputs/tables/report_numbers.md` (written by `--stage report`); slide 1 is `outputs/tables/slide1_summary.csv`.

All constants and random seeds are in `config.yaml`. Raw downloads are frozen in `data/raw/`
(file names carry the download date; `data/raw/MANIFEST.csv` records source, query, time and SHA-256).

## 2. Output → producer

| Output | Produced by | Status |
|---|---|---|
| `data/raw/{TICKER}_{date}.csv`, `data/raw/DTB3_{date}.csv`, `data/raw/MANIFEST.csv` | `src/data.py::download_yahoo`, `download_fred`, `write_manifest` | produced (Phase 2) |
| `data/clean/{TICKER}.csv` (close, dividend, split, total return) | `src/data.py::clean_prices` | produced (Phase 2) |
| `data/clean/DTB3.csv` (discount yield → continuously compounded rate) | `src/data.py::clean_fred` | produced (Phase 2) |
| `data/clean/contract_calendar.csv` (t, date, u_t, early close) | `src/data.py::contract_calendar` | produced (Phase 2) |
| `outputs/tables/data_checks.csv` | `src/data.py::run_checks` | produced (Phase 2) |
| `outputs/tables/data_summary.csv` | `src/data.py::data_summary` | produced (Phase 2) |
| `outputs/tables/data_calendar_exceptions.csv` | `src/data.py::run_checks` | produced (Phase 2) |
| `outputs/tables/data_flags.csv` (\|R\|>15%, stale runs, dividend-yield outliers) | `src/data.py::run_checks` | produced (Phase 2) |
| `outputs/tables/last_distributions.csv` | `src/data.py::last_distributions` | produced (Phase 2) |
| `garch_params.csv`, `vol_diagnostics.csv`, `model_comparison.csv`, `gbm_vols.csv`, `resid_corr.csv`, `martingale_check.csv` (Phase 3 rows), `cond_vol_{fund}.png`; `outputs/models/gjr_{fund}.json`, `resid_{fund}.csv` | `src/model.py::run_phase3` | produced (Phase 3) |
| `dividend_schedule.csv`, `dividend_schedule_summary.csv` | `src/model.py::run_phase4`, `project_dividends` | produced (Phase 4) |
| `pricer_validation.csv`, `pricer_summary.csv`, `boundary_{fund}.png`, `delta_surface_{fund}.png`; `outputs/models/pricer_{fund}.npz` | `src/pricer.py::run`, `build_tables`, `plot_pricer` | produced (Phase 5) |
| `sim_checks.csv` (C3 full paths, C7, C8, C9, unhedged identity, exit frequencies, σ̄ clamping) | `src/simulate.py::run_phase6` (paths: `generate_paths`; account: `src/account.py::simulate_account`) | produced (Phase 6) |
| `band_tuning_{fund}.csv`; `ntb_training_summary.csv`, `ntb_training_{fund}.png`, `learned_band_{fund}.png`, `models/ntb_{fund}.pt` | `src/strategies.py::tune_band`; `src/network.py::train`, `summarize`, `plot_training`, `plot_learned_band` | produced (Phase 7) |
| `results_{fund}.csv` (+ `.md`), `results_all_{fund}.csv`, `paired_diffs_{fund}.csv`, `results_summary.csv`, `eval_c10.csv`, `frontier_{fund}.png`, `X_hist_{fund}.png` | `src/evaluate.py::run` (`evaluate_fund`, `metrics_with_se`, `paired_differences`, `go_no_go`) | produced (Phase 8) |
| `robustness_{fund}.csv`, `attribution_{fund}.csv`, `tail_paths_{fund}.png`, `error_vs_gap_{fund}.png`; `outputs/models/pricer_{fund}_n1000.npz`, `pricer_{fund}_v60.npz` (precision variants) | `src/robustness.py::run` (`robustness_fund`, `attribution_fund`, `plot_tail_paths`, `plot_error_vs_gap`, `reverdict`); desk filter `src/simulate.py::hedger_filter` | produced (Phase 9) |
| `backtest_{fund}.csv`, `backtest_params_{fund}.csv`, `backtest_summary.csv`, `backtest_provenance.csv`, `backtest_network_vs_ww.csv`, `backtest_X_{fund}.png`; `outputs/models/ntb_{fund}_oos2015.pt` | `src/backtest.py::run` (`run_fund`, `finalize`, `summarize`, `provenance`, `network_vs_ww`, `plot_backtest`, `train_oos_network`); per-fund workers `src/parallel.py` | produced (Phase 10) |
| `book.csv`, `book_cov.csv`, `book_backtest.csv`, `book_premium.png`, `book_correlation.png` | `src/book.py::run` (`copula_shocks`, `joint_fhs_shocks`, `run_world`, `book_tables`, `book_backtest`, `plot_book`) | produced (Phase 11) |
| `slide1_summary.csv` (+ `.md`), `report_numbers.md`, `report_numbers.csv` (every quotable number → file, row, column) | `src/report.py::run` (`--stage report`) | produced (Phase 13) |
| `outputs/figures_report/` (the 14 figures for the report body, each as 300-dpi PNG and vector PDF, + `README.md` with numbered captions and the report section of each; all other figures are appendix material) | `src/report.py::copy_report_figures` (`REPORT_FIGURES`; `--stage report`) | produced (Phase 13) |
| `rerun_diff.csv` (C11: clean rerun vs these outputs) | `python -m src.reproduce --dest DIR` (`src/reproduce.py`) | produced (Phase 12) |

(Tables are in `outputs/tables/` as `.csv` plus a `.md` copy; figures in `outputs/figures/`.)

## 3. Decision log

Entry format: Decision / Alternatives / Test / Result / Status. Plan-reserved IDs D01–D18 are used for the
decisions named in `IMPLEMENTATION_PLAN.md` §5; additional decisions are numbered from D19.

### 2026-12-06 — D10: Paths and seeds (seed part; path count reviewed in Phase 9)
**Decision:** All randomness comes from `src/config.py::make_rng(cfg, name)` = `np.random.default_rng(cfg['sim'][name])`
with separate, fixed seeds per purpose: train 1001 (band tuning, network training), test 2002 (all reported
results), robust 3003, book 4004, torch 5005 (`seed_torch`). 100,000 paths per run (`sim.n_paths`).
**Alternatives:** one global seed (rejected: tuning and reporting on the same paths would bias $L$ downward);
`np.random.seed` legacy global state (rejected: hidden coupling between modules).
**Test:** `tests/test_checks.py::test_seeds_distinct_and_reproducible` (same seed → identical draws; seeds distinct;
config validation rejects duplicates).
**Result:** passes. Path-count adequacy to be tested in Phase 9 (50k vs 100k vs 200k).
**Status:** kept.

### 2026-12-06 — D19: Software environment and version pinning
**Decision:** `requirements.txt` pins the exact versions used (numpy 2.5.3, pandas 3.0.6, scipy 1.18.1,
yfinance 1.8.0, arch 9.0.0, pandas_market_calendars 5.7.0, torch 2.14.0, matplotlib 3.11.2, pyyaml 6.0.3,
pytest 9.2.0, requests 2.34.2) on Python 3.13.15 (macOS). yfinance, arch, pandas_market_calendars and pytest were
installed into the existing base environment (a dry run showed no existing package would be changed).
**Alternatives:** minimum-version (`>=`) pins (rejected: check C11 requires identical outputs on rerun, and numerical
results of `arch` optimisation can shift across versions); a separate virtual environment inside the project folder
(rejected: the folder is OneDrive-synced).
**Test:** C11 (Phase 12) clean rerun.
**Result:** pending C11.
**Status:** kept.

### 2026-12-06 — D20: Configuration additions and no hard-coded constants
**Decision:** `config.yaml` holds the plan's initial values unchanged plus two new sections: `paths` (directory layout)
and `data` (Yahoo start date, raw-data vintage, exchange calendar, FRED series/URL, T-bill day count, data-check
thresholds: |R|>15% flag, S0 tolerance 0.005, dividend-yield outlier factor 3, stale-run length 3, documented
calendar exceptions = none). `load_config(overrides=...)` deep-copies and overrides any key, so robustness runs pass a
modified config instead of editing code. Config validation refuses a `data_cutoff` later than `trade_date`.
**Alternatives:** constants in module headers (rejected by plan §2: "nothing hard-coded elsewhere").
**Test:** `test_config_matches_brief` (config vs an independent transcription of the brief, incl. ΣP = 12.67),
`test_cutoff_is_trade_date_and_guarded`, `test_overrides_do_not_mutate_base`.
**Result:** all pass.
**Status:** kept.

### 2026-12-06 — D01: Price series = Yahoo `Close`, not `Adj Close`
**Decision:** $S_t$ is Yahoo's `Close` downloaded with `auto_adjust=False` (split-adjusted, not distribution-adjusted, as the
brief defines $S_t$). Distributions come separately from Yahoo's `Dividends` column (cash per share on the ex-date, same
split-adjusted basis). `Adj Close` is kept in the raw file for reference but never used. Total return
$R_t = (S_t + d_t)/S_{t-1} - 1$.
**Alternatives:** `Adj Close` (rejected: distribution-adjusted, so $I_t$ and $\delta_t$ would be double-counted and the
contract's knock-out/strike would be tested on the wrong level); `auto_adjust=True` (same problem).
**Test:** C1 `test_c1_s0_matches_config` (Close on 19 Nov 2026 equals the brief's $S_0$ to the cent);
`test_split_adjusted_no_jump`; `test_total_return_definition`; `outputs/tables/data_checks.csv` (`C1.S0`, `D.split_adjusted`).
**Result:** Close on 2026-11-19: VTI 352.410004, GLD 335.179993, XLK 160.690002 → all equal $S_0$ to the cent.
Splits: VTI 2:1 on 2008-06-18 (R = −0.74%), XLK 2:1 on 2025-12-05 (R = +0.73%), no jump; per-event dividend yields are
smooth across both splits (XLK 0.128% → 0.151%; VTI 0.465% → 0.471%), so dividends are on the split-adjusted basis.
Yahoo's `Capital Gains` column is zero for all three funds, so $d_t$ = `Dividends`.
**Status:** kept.

### 2026-12-06 — D02: Data cutoff = close of Thu 19 Nov 2026
**Decision:** Every download query ends at the cutoff (Yahoo `end=2026-11-20` exclusive; FRED `coed=2026-11-19`), so no
later observation is downloaded, stored or used. `clean_prices`/`clean_fred` truncate again as a second guard and
report how many rows they dropped. `load_config` refuses a `data_cutoff` later than `trade_date`.
**Alternatives:** download everything and truncate in code (rejected: later data would sit on disk and could leak into
an estimate by accident).
**Test:** `test_c1_truncated_at_cutoff` (raw and clean files, all series), `test_cutoff_is_trade_date_and_guarded`,
`data_checks.csv` rows `C1.cutoff`.
**Result:** rows after the cutoff in every raw file: 0. Last date: VTI, GLD, XLK, DTB3 all 2026-11-19.
**Status:** kept.

### 2026-12-06 — D18: External data — FRED DTB3 as the historical short rate (backtest only)
**Decision:** The backtest's historical cash rate is the 3-month Treasury bill secondary-market rate, discount basis.
**Citation:** Board of Governors of the Federal Reserve System (US), *3-Month Treasury Bill Secondary Market Rate,
Discount Basis* [DTB3], retrieved from FRED, Federal Reserve Bank of St. Louis,
https://fred.stlouisfed.org/series/DTB3 (download URL and SHA-256 in `data/raw/MANIFEST.csv`), downloaded 2026-12-06,
observations 1954-01-04 to 2026-11-19 (19,014 rows; 802 holiday blanks forward-filled).
**Why a 3-month bill is "the historical short rate":** it is the standard risk-free short-rate proxy with negligible
credit and liquidity premia, it is published daily, and it covers the whole backtest span (XLK history from 1998).
Converted from the discount yield $d$ to a continuously compounded rate: $P_{bill} = 1 - d\cdot 91/360$,
$r^{cc} = -\ln P_{bill}\cdot 365/91$ (`src/data.py::tbill_to_cc`).
**Alternatives:** effective fed funds (DFF; overnight, more policy-implementation noise, not an investable cash rate for
the desk); SOFR (starts 2018, does not cover the backtest); 4-week bill DTB4WK (starts 2001, misses XLK 1998–2001);
the constant brief rate 3.71% (rejected: the brief asks for the historical short rate).
**Test:** `test_dtb3_conversion` (formula vs independent computation; 5% discount → 5.102% cc; no gaps after fill);
`data_checks.csv` rows `D.fred_*`.
**Result:** range −0.05% (2015, 2020: 8 small negative days, genuine) to 17.14% (1981). At the cutoff DTB3 = 4.16%
→ $r^{cc}$ = 4.240%. Note: this is above the brief's fixed $r$ = 3.71%; the brief's $r$ governs the forward problem, DTB3
is used only in the Phase 10 backtest.
**Status:** kept.

### 2026-12-06 — D21: Frozen raw data and vintage pinning
**Decision:** Raw downloads are saved once as `data/raw/{SERIES}_{downloaddate}.csv` and never re-downloaded unless
`--refresh-data` is passed. `config.yaml: data.raw_vintage: 2026-12-06` pins which files every run uses.
`data/raw/MANIFEST.csv` records source, exact query, library version, UTC download time, row count, date span and
SHA-256 for each file. Yahoo's local-midnight timestamps are stored as calendar dates (YYYY-MM-DD).
**Alternatives:** download on every run (rejected: Yahoo revises history, e.g. re-adjusts for later splits, so outputs
would not reproduce).
**Test:** `test_raw_files_frozen_and_hashed` (file hashes = manifest), `test_clean_reproduces_from_frozen_raw`;
rerun of `--stage data` from frozen files.
**Result:** second run used the frozen files and reproduced all clean files and output tables byte-for-byte.
**Status:** kept.

### 2026-12-06 — D22: Trading calendar = NYSE (XNYS) from `pandas_market_calendars`
**Decision:** Contract dates $t=0..N$ = XNYS sessions from 2026-11-19 to 2027-11-19 inclusive, early-close sessions
included; $u_t$ = calendar days since the trade date / 365. The same calendar is used to audit the historical data.
The 2027 holiday schedule was published by NYSE before the trade date, so it is information available at the cutoff.
**Alternatives:** a hand-typed holiday list (error-prone); Yahoo's own dates (unavailable for future dates).
**Test:** `test_c1_contract_calendar`, `test_no_duplicate_or_missing_dates_vs_exchange`; `data_checks.csv` rows
`C1.calendar_*`, `C1.uN`, `D.calendar_*`; exceptions list `outputs/tables/data_calendar_exceptions.csv`.
**Result:** 252 dates (= N+1), first 2026-11-19, last 2027-11-19, $u_N$ = 1 exactly. Early closes: 2026-11-27,
2026-12-24. Historical data vs XNYS: 0 missing and 0 extra dates for VTI (from 2001-06-15), GLD (from 2004-11-18) and
XLK (from 1998-12-22); no exceptions needed (`data.calendar_exceptions: []`).
**Status:** kept.

### 2026-12-06 — D23: Data-check design and inspection of flagged observations
**Decision:** Each check in `outputs/tables/data_checks.csv` is PASS / FAIL / FLAG / INFO. Any FAIL stops the stage and
the clean files are not written. FLAGs are for human inspection and are listed with detail in
`outputs/tables/data_flags.csv`: $|R_t|$ > 15%, runs of ≥3 identical closes, per-event dividend yields more than 3× above or
below the fund's median. GLD (a grantor trust) must have zero distributions (`data.no_distribution_funds`).
**Alternatives:** silently repairing anomalies (rejected: the brief says check the data before trusting it, and the plan
says stop and report).
**Test:** `test_data_checks_table_has_no_fail`, `test_gld_no_distributions`; flags inspected by hand (below).
**Result:** no FAIL. Six FLAGs, all judged genuine:
- XLK 2001-01-03, R = +16.1%: the Fed's surprise inter-meeting rate cut (Nasdaq rose ~14% that day). Kept.
- XLK dividend-yield outliers: 1999-12-17 ($0.0005, tiny early payout); 2004-12-17 ($0.209, 1.95%, consistent with
  pass-through of Microsoft's 2004 $3 special dividend); 2007-06-15 ($0.009) and 2008-03-20 ($0.003), small payouts;
  2026-09-21 ($0.221, 0.117%): a normal quarterly payment that falls just below 1/3 of the full-history median because
  tech yields have fallen. Kept. Only the 2026-09-21 event is inside the 12-month window used for the Phase 4
  projection, and it is consistent with the other three events in that window (0.119%–0.151%).
- Not flagged but noted: GLD −10.27% on 2026-01-30, its largest one-day fall, on record volume (86.6M shares vs
  ~28–70M on the surrounding days), so a genuine move. GLD closes the cutoff day at its 12-month low (335.18 vs a peak
  of 495.90 on 2026-01-29); 12-month realised vol: GLD 29.0%, XLK 28.7%, VTI 14.0% (`data_summary.csv`).
- No stale-close runs, no zero-volume days, no negative dividends.
- Yahoo's VTI history begins 2001-06-15; the ETF launched in May 2001, so its first few weeks are missing from Yahoo
  (no rows to recover). Immaterial for estimation (25 years remain); recorded for completeness.
**Open item for the team:** compare the last 8 VTI and XLK distributions (`outputs/tables/last_distributions.csv`)
with the issuer websites (Vanguard, SPDR/State Street).
**Status:** kept.

### 2026-12-06 — D03: Volatility estimated on daily total returns
**Decision:** GJR-GARCH is fitted to $R_t = (S_t+d_t)/S_{t-1}-1$ (price plus distribution) for each fund's full Yahoo
history up to 2026-11-19 (VTI from 2001-06-18, GLD from 2004-11-19, XLK from 1998-12-23).
**Alternatives:** price returns (rejected: ex-date drops of 0.1–0.5% would show up as spurious negative shocks and,
through θ, as volatility; the brief's drift condition is on the total return $I+\delta$).
**Test:** `src/model.py::fit_fund`; `test_gjr_refit_reproduces_stored_params`.
**Result:** see D04. **Status:** kept.

### 2026-12-06 — D04: GJR-GARCH(1,1,1) with standardised Student-t shocks as the main model
**Decision:** `arch_model(100*R, mean='Constant', vol='GARCH', p=1, o=1, q=1, dist='t')`, robust (Bollerslev–Wooldridge)
SEs; parameters stored in decimal units in `outputs/models/gjr_{fund}.json`. The fitted mean is discarded in
simulation (drift = $r$ by the brief).
**Alternatives:** GARCH(1,1)-t, GJR-normal, constant-vol normal (all fitted, `model_comparison.csv`); EGARCH and
regime models not tried (time).
**Test:** C2 `test_c2_garch_converged_persistence_floor`, `test_simulated_variance_matches_gjr_expectation`
(simulated $E[\sigma^2_{t+1}]$ = $\sigma_L^2+\phi^t(\sigma_1^2-\sigma_L^2)$ at t=1,2,5,21 within 4 SE, so
$\phi=\alpha+\theta/2+\beta$ holds with standardised-t shocks), `test_sigma_bar_formula_vs_brute_force`;
`garch_params.csv`, `vol_diagnostics.csv`, `gbm_vols.csv`, `outputs/figures/cond_vol_{fund}.png`.
**Result:**
- AIC (lower is better), GJR-t / GARCH-t / GJR-normal / const-normal: VTI 16,931.9 / 17,157.4 / 17,177.9 / 20,470.1;
  GLD 15,747.0 / 15,764.3 / 16,093.3 / 17,298.3; XLK 23,428.9 / 23,556.3 / 23,630.6 / 26,889.7. GJR-t is best for all three.
- All fits converged; φ = 0.9821 (VTI), 0.9966 (GLD), 0.9941 (XLK) < 1; ν = 7.2, 5.5, 7.9.
- Annualised vols, σ₁ (forecast at cutoff) / σ_L (long run) / σ̄₀ (expected average over the contract):
  VTI 28.1% / 16.8% / 19.8%; GLD 24.9% / 24.1% / 24.6%; XLK 47.2% / 27.6% / 39.1%. For comparison, GBM 1y / 5y / full
  sample / EWMA(0.94): VTI 14.1 / 17.7 / 19.1 / 21.0%; GLD 29.3 / 19.3 / 18.4 / 28.0%; XLK 28.9 / 26.5 / 26.0 / 39.4%.
- Ljung–Box on squared demeaned returns rejects strongly (p≈0, clustering is there to model); on $\hat z^2$ no remaining
  clustering for VTI (p=0.38 lag 10) and XLK (p=0.21), some for GLD (p=0.002 lag 10, 0.017 lag 20).
  Standardised residuals keep excess kurtosis 1.5–2.6 and negative skew, which supports t shocks.
**Weak points (for the red team, tested in Phase 9):**
1. VTI α sits on its zero bound (1.9e-11): all of VTI's ARCH response comes from negative shocks (θ = 0.21). Boundary
   SEs are not reliable.
2. GLD θ < 0 (−0.036, t = −4.3): gold's volatility rises more after *up* moves ("inverse leverage"). α+θ = 0.028 ≥ 0, so
   variance stays positive.
3. GLD's φ = 0.9966 (half-life ≈ 200 days) makes σ_L = 24.1% well above GLD's full-sample vol of 18.4%; the long-run level
   is poorly pinned down near a unit root. σ̄₀ = 24.6% sits between the long sample (18%) and the last year (29%).
4. **The simulated volatility tail is heavier than history.** Fraction of the 100k test paths whose maximum σ_t over the
   year exceeds the highest in-sample conditional vol (VTI 119.8%, GLD 53.8%, XLK 123.4%): VTI 1.7%, GLD 8.3%, XLK 7.1%;
   99th percentile of the per-path maximum σ: VTI 144%, GLD 96%, XLK 251% annualised. Fat-tailed shocks in a
   near-integrated GJR recursion compound. This will feed SD(W) and $P^*$ directly; Phase 9 compares FHS, GBM and
   vol-stress worlds to size its effect.
**Status:** kept (main model), with the weak points above carried into Phase 9.

### 2026-12-06 — D05: Simple-return shocks with a floor
**Decision:** Shocks enter as $1+\sigma z$ (so $E_t[I_{t+1}+\delta_{t+1}] = e^{r\Delta u}I_t$ holds exactly), floored at
$1 + $ `zmin_clip` $= 0.05$. "Floor hits ≈ 0" in C2 is operationalised as a fraction below 1e-5 of simulated path-steps.
**This threshold was set after seeing the counts below**, because the plan only says "should be ~0"; the raw counts are
reported so a reader can judge.
**Alternatives:** log-return t shocks (rejected: $E[e^{\sigma z}]$ is infinite under a t law, so no drift correction
exists); normal shocks (rejected by AIC, D04).
**Test:** `test_c2_garch_converged_persistence_floor`; `vol_diagnostics.csv` rows "count of floor hits".
**Result:** floor hits on the test seed (100,000 × 251 = 25.1M path-steps): VTI 16 (6.4e-7), GLD 0, XLK 106 (4.2e-6). They
occur only on the explosive-volatility paths of D04 point 4, where daily σ exceeds ~50%.
**Status:** kept.

### 2026-12-06 — D24: How check C3 (martingale per step) is tested
**Decision:** The plan's C3 asks that the per-step sample mean of $(I_{t+1}+\delta_{t+1})/(e^{r\Delta u}I_t)$ equal 1
"within 3 SE" for each of the 251 steps. Taken literally that is 251 tests at the 0.27% level, so about 0.68 steps are
expected to fail by chance. The test therefore uses a family-wise level of 1% (Bonferroni): pass if
$\max_t |z_t| < \Phi^{-1}(1-0.01/502) = 4.11$. The table also reports the count beyond 3 SE (vs 0.68 expected) and a
χ²(251) test over all steps. **This design was fixed before C3 was first run** (`config.yaml: model.c3_family_alpha`).
**Alternatives:** the literal per-step 3 SE rule (rejected: it would fail by construction on most seeds).
**Test:** `src/model.py::martingale_test`; `test_c3_martingale_shocks` (Phase 3, on $1+\sigma z$); Phase 6 repeats it on full
paths with dividends; `outputs/tables/martingale_check.csv`.
**Result (Phase 3):** max |z| = 3.01 (VTI), 3.56 (GLD), 3.16 (XLK), all < 4.11. Exactly one step per fund lies beyond 3 SE
(0.68 expected), so **the literal rule would have flagged all three funds**; χ² p-values 0.66, 0.19, 0.51.
**Status:** kept.

### 2026-12-06 — Note: residual correlations (input to D17, Phase 11)
Standardised-residual correlations on 5,535 common dates (2004-11-19 to 2026-11-19): VTI–XLK 0.876, VTI–GLD 0.091,
GLD–XLK 0.053 (Pearson on $\hat z$); normal-score correlations 0.873 / 0.090 / 0.053 (`resid_corr.csv`).

### 2026-12-06 — D06: Distribution projection and per-event yields
**Decision:** Each ex-date in the 12 months before the cutoff, (2025-11-19, 2026-11-19], is moved forward one year and then
to the first contract trading day on or after that date. Its size is the per-event yield $q_e = d_e/S_{\text{close before ex}}$
of last year's matching event. In simulation, on a projected ex-date: cum value $Y = I_{t-1}e^{r\Delta u}(1+\sigma z)$,
$\delta_t = q_eY$, $I_t=(1-q_e)Y$, so $E[I_t+\delta_t]=e^{r\Delta u}I_{t-1}$ holds exactly. GLD: no events.
**Alternatives:** fixed dollar amounts $\delta = 100\,d_e/S_0$ (same dates). Proportional yields were kept because
distributions scale with the fund's price level (an ETF passes through its holdings' dividends) and because they keep the
pricer's dynamics proportional in $I$. A dividend-growth adjustment was not used: one year of data cannot identify it,
and the size is immaterial.
**Test:** `test_dividend_schedule` (only cutoff-known events; t in 1..N; dates on the contract calendar; moved 0–3 days;
$q$ recomputed from clean data; Dec 2026 event present; GLD empty). Phase 6 C3 checks the ex-date identity on paths.
**Result:** (`dividend_schedule.csv`) VTI: t = 22 (2026-12-22, q = 0.2829%), 86 (2027-03-29, 0.3123%), 149 (2027-06-28,
0.2868%), 213 (2027-09-28, 0.2517%); XLK: t = 22 (2026-12-22, 0.1515%), 83 (2027-03-23, 0.1242%), 145 (2027-06-22, 0.1191%),
208 (2027-09-21, 0.1166%). Total yield over the contract: VTI 1.134% (fixed-dollar alternative at $I$=100: 1.121%), XLK
0.511% (0.520%). **Materiality of the alternative:** about 0.01 index points of total distributions over the year,
negligible next to $P$ (3.20 and 6.43).
**Status:** kept.

### 2026-12-07 — D09: Pricer numerics (grid/quadrature/interpolation)
**Decision (approved by the team 2026-12-07):** the plan's grid DP at the plan's resolution (500 ln-I nodes, 41 Gauss–Hermite
nodes, 30 vol levels), with three numerical changes to the plan's method text:
1. Natural cubic-spline interpolation of $V_{t+1}$ in ln I instead of linear.
2. Exact treatment of the knock-out jump. The top node stores the left limit $V(B^-)$, the integrand is extended
   linearly past ln B, and the Gaussian mass of that extension beyond ln B is subtracted in closed form.
3. The first backward step ($t=N-1$) is taken in closed form (one-step lognormal put; exact because $B>K$).
**Why (prototype evidence, scratch scripts, before the production code):**
- Plan method (linear interpolation, 500 nodes) vs the European closed form (C4, tolerance 1e-3): errors +0.074 at s=0.01
  daily (10% of the price), +0.033 at s=0.006, +0.067 at s=0.015. Even 4000 nodes leave +0.0012. With barrier and early
  exercise: +58% at s=0.006, +1.2–2.2% at typical vols. **The plan's method as written would fail C4.**
- Cubic interpolation with plain GH: gh 41→81 changed V₀ by −0.50% (XLK-like case), right at the C6 limit, because GH
  cannot integrate the knock-out jump. Change 2 reduces that to 0.000%.
- Without change 3, Δ reached +0.0036 at t = 250 for vol < 6.4%/yr (spline ringing on the payoff kink when s is below the
  grid spacing). With change 3, max Δ = +0.0002.
- PCHIP (monotone cubic) was tried: similar to cubic at typical vols, worse at low vol (+0.51% vs +0.24% at s = 0.006).
  Dead end.
**Result (production `src/pricer.py`, last run):** C4 worst |error| 8.0e-6. C6 worst relative change 0.012% (500→1000
nodes, 41→81 GH, every level with V₀ ≥ 0.05). C5 MC (500k paths, seed_robust) z = +1.17 (VTI), +1.48 (GLD), +1.65
(XLK). The three funds share one seed, so these are not independent; an independent-seed 1M-path rerun gives
z = −0.23 (VTI), +0.76 (XLK). V decreasing in I within 4.2e-4; Δ in [−1.00055, +0.00017]; $b_t < K$.
V₀ at σ̄₀: VTI 1.563, GLD 2.432, XLK 5.717 (premiums 3.20, 3.04, 6.43).
**Open issue: Phase 5 stopped on a failing check.** The plan asks for "$b_t$ non-decreasing in t (approximately)". I
formalised it as: "decreases of $b_t$ only at steps before a weekend/holiday (interest accrues per calendar day, vol per
trading day) or within 25 trading days before an ex-date (the holder waits for the ex-date drop)". That formalisation
**failed** in 3 places, all in Thanksgiving week 2026 (t=4 Wed → t=5 Fri → Mon, consecutive 2- and 3-day gaps):
GLD at 2 vol levels (drops of 0.008 and 0.0035 index points) and VTI's no-dividend variant at 1 level.
Diagnostic run (not yet a test): with a uniform calendar and no dividends, $b_t$ is exactly non-decreasing at every
level (0 decreases, 23 levels), as theory requires for time-homogeneous dynamics. On the real calendar, $b_4 - b_5$
ranges from −0.016 to +0.008 across levels. Proposed revision (not applied, needs approval): make "non-decreasing under
a uniform calendar with q = 0" the strict test, and on the real calendar allow decreases at steps next to any calendar
gap or before an ex-date.
**Team decision (2026-12-07):** both approved: (i) numerical changes 1–3; (ii) the revised boundary check, now two
checks in `src/pricer.py::monotonicity_checks`:
- `mono/b_nondecreasing_uniform_calendar` (strict, from theory): uniform time steps, q = 0, ~6 vol levels, 0 decreases allowed.
- `mono/b_drops_explained`: on the real calendar, a decrease must sit next to a calendar gap (du[t] or du[t+1] longer
  than one day) or within 25 trading days before an ex-date.
**Result after revision:** all 15 monotonicity rows pass (0 unexplained drops; 0 decreases under the uniform calendar),
C4/C5/C6 unchanged. Tests: `pytest -m phase5` (8 tests, including an independent closed-form recomputation, an
independent-seed MC for GLD, lookup consistency, and bit-identical table reproduction).
**Status:** kept.

### 2026-12-07 — D07: Pricer volatility under GARCH = σ̄_t, tabulated over 30 vol levels
**Decision:** Δ, Γ and the exercise boundary come from a GBM grid DP at constant daily vol $s$, tabulated over 30 levels
log-spaced in [0.003, 0.05] daily (4.8%–79%/yr). At close $t$ the hedge and the exercise rule use the level
$\bar\sigma_t$ = expected average GJR variance over the remaining life (D04 formula), known at $t$. Lookup is bilinear
in $(\ln s, \ln I)$, and $\bar\sigma_t$ outside the table is clamped to the end levels (clamp frequency reported in Phase 6).
**Alternatives:** constant σ for the whole life (ignores the known decay from σ₁ toward σ_L); a 2-D grid in $(I, \sigma^2)$
(exact for GJR, but the cost and complexity are not justified before the simple version is tested); network-only (Phase 7).
**Test:** Phase 9 exercise-rule and vol-stress variants; `src/pricer.py::lookup` tests.
**Result:** at $t=0$, σ̄₀ = 19.8% (VTI), 24.6% (GLD), 39.1% (XLK) → Δ₀(100) = −0.166, −0.208, −0.326 and
V₀ = 1.563, 2.432, 5.717 (`pricer_summary.csv`).
**Status:** kept (to be stress-tested in Phase 9).

### 2026-12-07 — D08: Holder's exercise rule = rational exercise at the grid boundary b_t(σ̄_t)
**Decision:** The holder exercises at the first close $t \ge 1$ (alive, not knocked out) with $I_t \le b_t(\bar\sigma_t)$,
the optimal-stopping boundary of the pricer at the vol level the market expects. Exercise is automatic at $N$ if ITM.
The rule uses only information at close $t$ and is identical for the hedged and unhedged books.
**Why:** an institutional holder is assumed to exercise (close to) value-maximisingly; for the writer this is the
conservative assumption among "reasonable" rules (any other rule transfers value to the writer in expectation).
**Notable feature:** with dividends, the boundary collapses in the ~15 trading days before each projected ex-date. The
holder waits to collect the ex-date drop in $I$, because q·I outweighs a few days' interest on K − I
(`boundary_VTI.png`, `boundary_XLK.png`). On the day before XLK's 2027-06-22 ex-date, b falls to 7.3, matching the
break-even $I^* = K\,r\Delta u/(q + r\Delta u) ≈ 6.7$.
**Alternatives tested in Phase 9:** never early (European), exercise as soon as $I_t \le 80$, boundary computed at ±25% vol.
**Status:** kept (variants pending Phase 9).

### 2026-12-07 — D25: Simulator design — hedge-independent paths, event order, account in two forms
**Decision:** For each fund and seed, paths ($I$, $\delta$, $\sigma_{t+1}$, $\bar\sigma_t$, and the pricer lookups
Δ, Γ, $b_t$ at every close) are generated once and reused for every strategy (common random numbers). The path stops
being used at τ. Event order at each close $t\ge1$ is the plan's: accrue and pay the distribution on $H_{t-1}$ →
knock-out if $I_t\ge B$ → at $N$ pay $(K-I_N)^+$ → exercise if $I_t\le b_t$ → otherwise trade to the strategy target.
`src/account.py` computes $W$ twice per path: by the brief's literal cash recursion, and by the discounted form
$W = P + G - \tilde C - D_\tau\,\text{payoff}$. The test seed draws shocks in the same order as Phase 3, so floor hits and
C3 coincide with the Phase 3 diagnostics. GBM worlds use the pricer's own lognormal dynamics. Δ and Γ are stored as
float32, $I$, δ, $b_t$ and all cash as float64.
**Alternatives:** simulating paths inside each strategy run (rejected: different noise per strategy would swamp the
differences between strategies).
**Test:** `pytest -m phase6`: C3 on full paths (incl. ex-dates) and an independent seed; C7 for 5 strategies × 3 funds
in the GJR world plus GBM, and for a *random* policy; a 2-step example worked by hand from the brief's formulas; C8; C9;
unhedged identity ($C=0$, $W = P - D_\tau\,$payoff). Output `sim_checks.csv`.
**Result:**
- C7 max |difference| ≈ 1.2e-12.
- C8 z = +0.70 (VTI), +0.64 (GLD), +1.01 (XLK).
- C9: daily-delta SD(W) / unhedged SD(W) at $c=0$ = 0.068, 0.065, 0.054. The pass threshold (< 0.25) for the plan's
  "≪" was fixed before the run.
- Exit frequencies (unhedged, GJR test seed): knock-out 48% / 51% / 51%, early exercise 12% / 17% / 20%, exercised at N
  1.3% / 1.8% / 1.7%, expired OTM 39% / 30% / 27% (VTI / GLD / XLK); mean τ = 170 / 158 / 144 days.
- σ̄ clamped to the table maximum (0.05/day = 79%/yr) on 0.11% (VTI), 0.25% (GLD) and 1.9% (XLK) of path-steps:
  the explosive-vol paths of D04, where the hedge then uses Greeks at 79%/yr.
**Status:** kept.

### 2026-12-07 — D11: Strategy set
**Decision:** Four strategy families, all through one interface `target(t, I_t, H_prev, Δ_t, Γ_t, σ_t, σ̄_t) → H_t`
(`src/strategies.py`, `src/network.py`); the simulator sets $H=0$ at τ and after.
- Unhedged ($H=0$), the benchmark.
- Delta every $k$ days, $k\in\{1,3,5\}$ (separate rows; $t=0$ always rebalances).
- Whalley–Wilmott band around Δ with half-width $h = m\,(3cI\Gamma^2/(2\gamma))^{1/3}$, $m$ tuned (D12).
- A no-transaction band network (D13).
All hedges trade the fund itself (short Δ units, since the short put has Δ<0 for the holder); no other instruments.
Δ, Γ come from the pricer tables (D07, D09) at the vol level σ̄_t.
**Why:** the brief asks for a hedge that trades off cost against risk under proportional costs. Delta-every-k is the
textbook baseline; the WW band is the classical asymptotically optimal rule for proportional costs under exponential
utility, and the network tests whether a state-dependent band can do better on the exact objective.
**Status:** kept.

### 2026-12-07 — D12: Tuning the WW multiplier m
**Decision:** $m$ is chosen per fund from `band.m_grid` = {0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1, 1.5, 2} by minimum $L$ on
the **train** seed (100,000 GJR-t paths, `seed_train`), and reported only on the **test** seed (Phase 8), so the
reported $L$ is not optimistically biased by the selection.
**Result (train seed, `band_tuning_{fund}.csv`):** $m^*$ = 0.75 (VTI), 1.0 (GLD), 0.75 (XLK); all interior to the
grid. Train-seed $L$ = −0.670 / −0.591 / +0.255, i.e. $P^*$ = 2.53 / 2.45 / 6.68 against $P$ = 3.20 / 3.04 / 6.43.
The optimum is flat: for GLD, $m$ = 0.75–1.5 are within 0.02 of each other.
**Alternatives:** a finer grid or continuous optimisation (not needed given the flat optimum); tuning on the test seed
(rejected: selection bias).
**Test:** `pytest -m phase7` checks that the chosen $m$ is the train-seed argmin, interior, and that $P^* = P + L$.
**Status:** kept.

### 2026-12-07 — D13: No-transaction band network (architecture, inputs, training)
**Decision:**
- **Rule:** $H_t = \mathrm{clip}(H_{t-1}, \Delta_t - \mathrm{softplus}(a_t), \Delta_t + \mathrm{softplus}(b_t))$ with $(a_t, b_t) = f_w(x_t)$.
- **Network $f_w$:** an MLP with 4 hidden layers × 32 ReLU units.
- **Inputs:** the plan's 7 inputs, $(N-t)/N$, $\ln(I_t/K)$, $\ln(B/I_t)$, $\Delta_t$, $\Gamma_t I_t$, $\sigma_{t+1}/\sigma_L$ and $H_{t-1}$. Each is standardised by its mean and SD over live training path-steps.
- **Initialisation:** output-layer weights ×0.01; output bias $=\mathrm{softplus}^{-1}$ of the median WW half-width at $m=1$. The network therefore starts close to a constant-width WW-like band.
- **Loss:** the exact objective $L$. $W$ is computed in torch by the discounted form (plan §1.4), with knock-out, exercise, τ and payoff precomputed because they do not depend on the hedge. $H_\tau = 0$ is forced.
- **Data:** 200,000 GJR-t training paths and 50,000 validation paths, disjoint and both drawn from `seed_train`.
- **Optimiser:** Adam (lr 1e-3), batch 8,192, gradient-norm clip 1.0, 2,000 iterations. Validation $L$ is computed every 100 iterations and the best weights are kept. Torch is seeded with `seed_torch` and uses 3 threads.
- **Evaluation:** only through the numpy simulator on the test seed (D14).

**Why:** the plan's design. The band form keeps the network close to a hedge we understand: it can only decide *when not to trade*, never take a position outside a band around Δ. Training on the exact $L$ avoids a proxy-loss mismatch.

**Result** (`ntb_training_summary.csv`, `ntb_training_{fund}.png`). Validation $L$ moved from its starting value to its best value as follows:

| Fund | Start | Best (iteration) | WW band, train-seed $L$ |
|---|---|---|---|
| VTI | −0.692 | −0.789 (1,000) | −0.670 |
| GLD | −0.553 | −0.659 (1,400) | −0.590 |
| XLK | +0.211 | +0.058 (1,100) | +0.255 |

These are different paths from the same seed stream as the WW figures, so the comparison is indicative only; the binding comparison is Phase 8 (D14). Validation $L$ is flat after ~300–1,000 iterations, with no sign of overfitting. Wall-clock time was ~31 min per fund. XLK's 595 min includes the machine sleeping overnight; up to iteration 1,500 it ran at the same pace as the others.

**What the network learned** (`learned_band_{fund}.png`):
- **Near the exercise boundary**, it lets the short shrink towards 0, because the hedge will be unwound at exercise anyway.
- **Near the barrier B**, for GLD especially, it widens the upper band: the liability is about to vanish, so buying back the short only adds cost.
- **XLK's band** extends further on the more-short side. This is consistent with the leverage effect in XLK's GJR fit (θ = 0.134: vol rises after falls), under which the variance-minimising hedge is more short than Δ computed at a fixed vol. This is an interpretation, not a tested mechanism.
- **In states no live path reaches** ($I \le b_t$, where the holder has exercised), the network's output is meaningless extrapolation; the figure greys this region out. At $t=10$ the band also balloons below $I\approx70$, a rarely visited state.

**Bug found and fixed during training (code defect, not a check):**
- **Symptom:** XLK's first run went NaN at iteration 11.
- **Cause:** after a knock-out the simulated path keeps evolving. On one path daily σ exploded (to 2.4/day) and repeated floored returns drove $I$ to ~1e-37, so $B/I$ overflowed float32 to inf. The forward pass masked that dead step, but 0 × inf = NaN entered the weight gradients.
- **Fix:** features on dead path-steps are set to 0 before the network sees them. The forward pass is bitwise identical (verified on the failing batch), so VTI and GLD, trained before the fix, are unaffected; the Phase 12 clean rerun re-checks this.
- **Guard:** training now raises an error on any non-finite loss or gradient instead of silently keeping the initial weights.

**Alternatives not pursued:** larger networks or more inputs (validation $L$ has plateaued, and time is limited); training on FHS or mixed worlds (Phase 9 tests the trained network in those worlds instead); a CVaR-type loss (not the brief's objective).

**Test:** `pytest -m phase7` (9 tests), with tolerances fixed before the trained networks were inspected:
- torch $W$ equals the numpy simulator's $W$ path by path on fresh paths, to 5.2e-5 (VTI), 1.4e-5 (GLD) and 3.3e-5 (XLK), against a 1e-3 tolerance;
- C7 holds for the network policy (≤ 1.1e-12);
- widths are finite and positive across live states;
- the initial width matches the WW $m=1$ median within 5%;
- the best weights are kept.

**Status:** trained. Proposed or not: D14.

### 2026-12-07 — D14: Go/no-go outcome (proposed hedge) and Phase 8 results
**Rule (plan Phase 7, applied literally):** the network is the proposed hedge if its test-seed $L$ is not worse than the
tuned WW band's by more than 2 paired SEs ($L_{net} - L_{WW} \le 2\,\mathrm{SE}$). Otherwise the WW band is proposed and the
network is recorded as an alternative tried. We also report whether the network is *significantly better*: this is the
stronger statement and the one the report should rely on.
**Outcome:** the **network is proposed for all three funds**. It is significantly better than the WW band in each:

| Fund | $L_{net} - L_{WW}$ | Paired SE | z |
|---|---|---|---|
| VTI | −0.114 | 0.006 | −20.9 |
| GLD | −0.048 | 0.003 | −14.5 |
| XLK | −0.172 | 0.007 | −23.6 |

**Results** (test seed, 100,000 GJR-t paths, all 14 strategies on identical paths; `results_{fund}.csv`, `results_summary.csv`):

| Fund | P | Unhedged P* | Daily Δ P* | WW band P* | **Network P\*** (SE) | Margin P − P* | Enough? |
|---|---|---|---|---|---|---|---|
| VTI | 3.20 | 5.39 | 3.41 | 2.57 | **2.45** (0.011) | +0.75 | yes; write again: yes |
| GLD | 3.04 | 3.77 | 3.29 | 2.45 | **2.40** (0.010) | +0.64 | yes; write again: yes |
| XLK | 6.43 | 17.83 | 7.35 | 6.65 | **6.48** (0.018) | −0.05 | **no** (beyond 2 SE); write again only at ≥ 6.48 |

**How the network wins, by fund** (E[C] = expected trading cost; network vs WW band):
- **VTI:** both lower risk (SD(W) 2.13 vs 2.33) and slightly lower cost (E[C] 0.318 vs 0.338).
- **GLD:** mainly lower cost (0.259 vs 0.322) at slightly higher risk (SD(W) 2.07 vs 2.04).
- **XLK:** both lower risk (SD(W) 3.61 vs 3.81) and lower cost (0.553 vs 0.575).

**Other findings:**
- **Daily delta hedging is worse than every band strategy.** Its cost (E[C] 1.20 / 1.26 / 1.45) exceeds the variance reduction it buys.
- **XLK is priced too low under our model and hedge**, by about 5 cents per contract (0.8% of P). The margin is beyond 2 SE of simulation noise but small next to model uncertainty, which Phase 9 tests.

The exit-event probabilities are the same for every strategy, because the paths are hedge-independent:

| Fund | Knock-out | Early exercise | Mean τ (days) |
|---|---|---|---|
| VTI | 48% | 12% | 170 |
| GLD | 51% | 17% | 158 |
| XLK | 51% | 20% | 144 |

**Test:** `pytest -m phase8` (6 tests):
- **C10:** every strategy saw the same exit events. Regenerating the paths from `seed_test` reproduces the stored fingerprint and the unhedged E[W] exactly.
- **Table identities:** $P^* = P + L$, margin $= -L$, $L = -E[W] + \tfrac{\gamma}{2}\mathrm{SD}(W)^2$, exit shares sum to 1.
- **Decision rule:** the chosen strategy follows the rule above.

Results were bit-identical across three reruns of the stage.

**Test correction (team-approved, 2026-12-07):** the first version of `test_results_tables_consistent` required every standard error to be > 0. That contradicts the test's own requirement that the unhedged book has E[C] = 0 exactly, which means se(E[C]) = 0. It failed on that entry alone (all other assertions passed); work stopped and the team approved the stricter form now in place: unhedged se(E[C]) = 0 exactly, every other SE > 0.

**Status:** network proposed for VTI, GLD and XLK. The XLK verdict is "premium not enough".

### 2026-12-07 — D15: Robustness design and results (Phase 9)
**Principle: hedge fixed, world varies.** The hedge is frozen in its Phase 7 state: network weights, tuned WW $m$, the pricer tables and the desk's GJR-t parameters. Only the world that generates the paths changes. The desk does not see the world's true conditional vol. It runs its own GJR filter on the realised returns of each world (`simulate.hedger_filter`), so in a misspecified world the hedge uses the vol estimate it would really have. This is why the **base** row (GJR-t as fitted, desk filter) differs slightly from the Phase 8 reference, where the hedge sees the simulated vol: P* 2.44 vs 2.45 (VTI), 2.39 vs 2.40 (GLD), 6.51 vs 6.48 (XLK).

**Statistics:**
- **Common random numbers.** The base and every CRN world reuse the same `seed_robust` shocks; this covers the exercise variants, pricer precision and vol stress. Changes vs base are therefore paired, with SE from the delta-method influence function $\psi = -d + \tfrac{\gamma}{2}(d^2 - v)$ applied to the per-path difference.
- **Unpaired worlds.** FHS, GBM and the refit windows have different shock laws, so their SE is the independent combination.
- **Nested precision rows.** The 50k-path and 200k-path rows share draws with the base, so SE(change) $= \sqrt{|\mathrm{se}_{small}^2 - \mathrm{se}_{large}^2|}$.
- **Materiality.** A change is called material only if it exceeds both 2 SE and **0.02 $/contract** (`robust.material_change`). Without this threshold, the verdict text announced statistically detectable changes of 0.00.
- **Cross-check of the delta-method SE.** On the Phase 8 paths it agrees with the Phase 8 bootstrap SE: 0.0114 vs 0.0114 (VTI), 0.0104 vs 0.0101 (GLD), 0.0199 vs 0.0180 (XLK). All ratios fall within the pre-set [0.85, 1.15].

**Results:** P* of the proposed hedge (the network) in each world, from `robustness_{fund}.csv`. **Bold** means P* > P, i.e. the premium is not enough.

| World | VTI | GLD | XLK |
|---|---|---|---|
| Premium P | 3.20 | 3.04 | 6.43 |
| Base (GJR-t, desk filter) | 2.44 | 2.39 | **6.51** |
| Holder never exercises early | 2.33 | 2.38 | 6.33 |
| Holder exercises as soon as I ≤ 80 | 1.65 | 1.66 | 3.82 |
| Holder's boundary at σ̄ × 0.75 / × 1.25 | 2.44 / 2.43 | 2.29 / 2.41 | **6.49 / 6.48** |
| Precision: largest \|change\| (50k / 200k paths, 1000-node grid, 60 vol levels) | 0.015 | 0.005 | 0.036 (< 2 SE) |
| True vol × 0.75 | 1.48 | 1.21 | 4.66 |
| True vol × 1.25 | **3.44** | **3.66** | **8.10** |
| FHS (bootstrapped residuals) | **3.68** | 2.41 | **7.78** |
| GBM, full-sample vol (19% / 18% / 26%) | 1.84 | 1.52 | 3.74 |
| GBM, last-year vol (14% / 29% / 29%) | 0.87 | **4.05** | 4.39 |
| GJR-t refit on last 5 years | 2.23 | 2.11 | 4.87 |
| GJR-t refit on last 10 years | 2.38 | 1.93 | 6.41 |

**Interpretation:**
- **Numerical precision is not an issue.** Halving or doubling the number of paths moves P* by at most 0.036 (XLK, within 2 SE). Doubling the pricer resolution moves it by ≤ 0.001.
- **The dominant uncertainty is the vol level and the tail shape, not the hedge.**
  - A 25% error in the vol level moves P* by about 1.0–1.9 $/contract, which exceeds the VTI and GLD margins (0.75, 0.64).
  - Heavier empirical tails (FHS) add 1.24 for VTI and 1.27 for XLK, but nothing material for GLD (+0.02, SE 0.014): for GLD the fitted t already matches the tails of the historical residuals, at least as far as this contract is concerned.
  - GLD's last-year vol (29%/yr vs 18% full sample) alone would make its premium insufficient.
- **The XLK verdict is fragile.** XLK is "not enough" by 0.05–0.08 in the base and the boundary variants. It becomes "enough" if the holder exercises less rationally, or under the 10-year refit (6.41, by 0.02). It is far from enough in high-vol or fat-tail worlds. We report "not enough at 6.43; write again at ≥ 6.48–6.51", with the caveat that model risk on XLK is of order ±1.5–2 $/contract.
- **Holder behaviour helps the writer.** Exercise follows the risk-neutral boundary from the pricer (D08). Any deviation lowers P*: the boundary is the holder's best response, so a sub-optimal holder transfers value to the writer.
  - Never exercising early saves 0.01–0.18.
  - Exercising at I ≤ 80 saves 0.7–2.7, because the holder gives up the put's remaining value.
  - Mis-estimating the boundary by ±25% vol changes little (≤ 0.11).
- **Network vs WW band.** The network beats the tuned WW band in every GJR-type world, including FHS, vol stress and refit windows: its L is lower by 0.016–0.27 with paired SE ≤ 0.010. It loses slightly, by 0.012–0.049 in L, in 4 of the 6 constant-vol GBM worlds (VTI and GLD at last-year vol, XLK at both vols), and for VTI and XLK when the holder exercises at I ≤ 80. The network learned to widen and narrow its band with the GJR vol state. In a world with no vol dynamics, that learned dependence is a small cost rather than a benefit. The proposal is unchanged: the data favour GJR over constant vol (D04), and the network's losses there are at most 0.05, against gains of 0.02–0.27 in the GJR worlds.

**Loss attribution** (Phase 8 test paths, proposed hedge; `attribution_{fund}.csv`, `tail_paths_{fund}.png`, `error_vs_gap_{fund}.png`):
- **Early exercise is the largest source of risk.** It occurs on 12% / 17% / 20% of paths (VTI / GLD / XLK) but contributes 43% / 46% / 41% of Var(X) and 66% / 64% / 56% of the worst-1% outcomes.
- **Hedge gains and the payoff are highly correlated.** $X = G - \tilde C - D_\tau\,\mathrm{payoff}$; corr(G, payoff) is 0.94 / 0.90 / 0.95, so the hedge removes most payoff variance. Trading-cost variance is < 1% of Var(X).
- **Gaps are what the hedge cannot handle.** On paths whose largest one-day fall is below the 90th percentile (6.6% / 6.9% / 11.3%), ≤ 0.1% of outcomes land in the worst 1%. On the 1% of paths with the largest one-day fall (> 14.3% / 12.0% / 23.5%), 57% / 44% / 41% do. The worst paths also have vol spikes far above the median paths' peak (`tail_paths_{fund}.png`).
- **Vol spikes are the second driver; time near the strike is not a major one.**
  - Paths in the top 1% of vol jump (peak above 4.7× / 2.5× / 4.1× the starting vol) end in the worst 1% 60% / 48% / 45% of the time.
  - Worst-1% paths have a median peak vol of 145% / 61% / 181% per year, against 28% / 28% / 47% for median outcomes.
  - Days within 5% of K in the last third of the contract average 3.3 vs 1.0 (VTI), 5.6 vs 2.4 (GLD) and 2.4 vs 2.3 (XLK) for worst-1% vs median outcomes.
  - Some of the worst paths gap *up* through B while the hedge is short shares, which is gap risk in the other direction (`tail_paths_{fund}.png`).
- **Consequence for the hedge.** No daily-rebalanced hedge can remove gap risk, because a gap happens between two rebalances. Gap risk is what the premium must pay for. This is why the FHS and vol-stress rows move P* so much more than any change to the hedging rule.

**Test:** `pytest -m phase9` (8 tests):
- in the base world the desk's filter, given the true parameters, reproduces the simulated vol exactly on every path that does not hit the return floor (> 99% of paths); deltas and index paths are unchanged;
- each robustness table has the 17 expected rows (by group); exit shares sum to 1; the chosen-strategy column is consistent; the base change is 0;
- every precision change is within max(2 SE, 0.02), a limit fixed before the run;
- attribution: exit counts, exit shares, shares of Var(X) and shares of the worst 1% each sum to the total; the variance decomposition closes; P* on the attribution paths equals Phase 8; the delta-method / bootstrap SE ratio is within [0.85, 1.15]; a conclusion is present.

Asserted inside the run itself: C7 for every strategy in every world; $X = G - \tilde C - D\,\mathrm{payoff}$ to 1e-10; the attribution paths carry the Phase 8 fingerprint.

**Status:** done. Phase 9 changes no Phase 8 verdict. It adds the main caveat for the report: the VTI and GLD margins are smaller than a 25% vol error, and the XLK verdict depends on the model window.

### 2026-12-07 — D16: Historical backtest design and results (Phase 10)
**Contracts:** brief §6.4, applied literally.
- **Starts:** one contract on the first trading day of every month, from fund inception + 3 years (burn-in for the vol filter and the dividend projection) to the last start with 251 trading days of data before the cutoff:

| Fund | Contracts | First start | Last start |
|---|---|---|---|
| VTI | 257 | 2004-07 | 2025-11 |
| GLD | 216 | 2007-12 | 2025-11 |
| XLK | 287 | 2002-01 | 2025-11 |

- **Non-overlapping subsample.** Contracts last a year, so monthly starts overlap. The January starts (21 / 18 / 24) form a non-overlapping subsample, and their number is the effective sample size.
- **Each contract:** I = 100 at its own start; same K and B; the fund's real closes and real distributions.
- **Cash** accrues at the DTB3 T-bill rate known at the previous close (D18) over calendar days. W = V_end / (growth of $1 of cash over the same dates), and X = W − P.
- **One simulator for both.** The historical account reuses the simulator unchanged. With r = 1 and an effective time $u_t = \sum_{j \le t} r_{j-1}\,\mathrm{days}_j/365$, its discount $e^{-u_t}$ is exactly 1/(cash growth). Both account forms therefore apply to historical rates, and C7 is asserted on every contract.
- **No look-ahead.** Every decision at close t uses closes up to t only. The vol filter's $\sigma_{t+1}$ uses returns up to t.

**Variants** (labelled in every table; `backtest_provenance.csv` lists data source, first/last date and in/out-of-sample label for each of the 18 estimates per fund):
- **`oos` (out-of-sample vol):**
  - GJR-t is refit every year on data up to 31 Dec of the year before the start (expanding window from inception).
  - The pricer table is built per contract from the rate $r_s$ at the start date and the distribution schedule projected from the previous 12 months. Resolution is reduced to 300 nodes × 15 vol levels (base 500 × 30) for speed; Phase 9 showed that doubling the resolution moves P* by ≤ 0.001.
  - Strategies: unhedged, delta-1/3/5, WW band. The band's m was tuned on the 2026 model, so these rows are labelled "in-sample in m".
- **`insample`:** full-sample GJR-t (data to 2026-11-19); adds the 2026 network.
- **Out-of-sample network (`ntb_network_oos2015`):**
  - Trained exactly as in D13, but on GJR-t fitted to data up to 2015-12-31.
  - Its template contract starts 2016-01-04, with the rate (0.16%) and the distributions known then.
  - Best validation L was reached at iteration 500 / 1,200 / 1,700.
  - It is used only on starts from 2016-01-01: 119 contracts, 10 of them January starts.
- **The model's own prediction for each contract:** 5,000 paths (`seed_backtest`) with that contract's parameters, σ₁, rate and schedule. This gives the predicted mean and SD of X, the standardised error z = (X − mean)/SD, and the predicted P(W < 0).

**Short-sample fits on the stationarity boundary.**
- **Where:** GLD's 2007, 2008, 2009 and 2012 fits and XLK's 2006 fit have φ = α + θ/2 + β = 1 to within 1e-6, so σ_L is infinite.
- **Fix:** `usable_params` sets φ = 1 − 1e-9 for σ̄ only; `sigma_bar2` then uses its stable φ → 1 limit, σ² + ω(n−1)/2. The path dynamics keep the fitted parameters, and the vol filter starts from the variance of the first 250 returns, which precede every start.
- **Why the test changed nothing:** the first implementation lost 3e-4 to cancellation in that limit and failed `test_backtest_boundary_limit`. The code was fixed; the test was not changed.

**Results** (`backtest_summary.csv`; all starts; "model SD" is the mean predicted SD; hist. P* = −mean X + γ/2 Var X over overlapping contracts, an illustration only):

| Fund | Strategy (variant) | n | Mean X | SD X | Model SD | Mean z | SD z | P(W<0) realised / model | Hist. P* |
|---|---|---|---|---|---|---|---|---|---|
| VTI | unhedged (oos) | 257 | −1.02 | 4.56 | 5.38 | +0.07 | 0.93 | 5.8% / 10.5% | 3.09 |
| VTI | WW m = 0.75 (oos) | 257 | −2.17 | 1.96 | 1.93 | −0.17 | 1.00 | 15.2% / 16.5% | 2.55 |
| VTI | network 2026 (in-sample) | 257 | −2.51 | 1.74 | 1.88 | −0.37 | 0.83 | 21.8% / 14.7% | 2.81 |
| VTI | WW (oos), starts ≥ 2016 | 119 | −1.89 | 1.28 | 2.00 | −0.09 | 0.60 | 9.2% / 13.6% | 2.05 |
| VTI | network to 2015 (oos), starts ≥ 2016 | 119 | −2.33 | 1.46 | 1.83 | −0.35 | 0.78 | 20.2% / 13.0% | 2.54 |
| GLD | unhedged (oos) | 216 | −0.37 | 1.88 | 3.91 | +0.25 | 0.56 | 4.2% / 13.4% | 0.72 |
| GLD | WW m = 1 (oos) | 216 | −1.37 | 1.50 | 1.71 | +0.19 | 0.79 | 9.7% / 20.2% | 1.59 |
| GLD | network 2026 (in-sample) | 216 | −1.21 | 1.43 | 1.81 | +0.16 | 0.72 | 7.9% / 14.9% | 1.42 |
| GLD | WW (oos), starts ≥ 2016 | 119 | −0.78 | 0.63 | 1.53 | +0.28 | 0.41 | 0% / 10.8% | 0.82 |
| GLD | network to 2015 (oos), starts ≥ 2016 | 119 | −0.71 | 0.56 | 1.52 | +0.31 | 0.37 | 0% / 10.2% | 0.74 |
| XLK | unhedged (oos) | 287 | −1.24 | 5.25 | 8.21 | +0.21 | 0.62 | 6.3% / 13.7% | 3.98 |
| XLK | WW m = 0.75 (oos) | 287 | −3.16 | 2.04 | 2.55 | +0.15 | 0.77 | 9.1% / 16.3% | 3.57 |
| XLK | network 2026 (in-sample) | 287 | −3.69 | 1.72 | 2.73 | −0.12 | 0.50 | 9.8% / 10.8% | 3.98 |
| XLK | WW (oos), starts ≥ 2016 | 119 | −3.20 | 1.45 | 2.79 | −0.08 | 0.48 | 4.2% / 10.3% | 3.41 |
| XLK | network to 2015 (oos), starts ≥ 2016 | 119 | −3.80 | 1.37 | 2.63 | −0.33 | 0.51 | 3.4% / 9.1% | 3.99 |

**What the backtest shows:**
1. **The model's risk numbers are right for VTI and conservative for GLD and XLK.**
   - For the hedged books, realised SD / model SD is 1.02 for VTI (WW, oos; SD of z 1.00), 0.88 for GLD and 0.80 for XLK.
   - After 2016 the ratio is 0.4–0.6 for all three: a calmer era than the model's long-run vol.
   - The January (non-overlapping) subsample gives SD of z = 1.25 / 0.94 / 0.95, from only 21 / 18 / 24 contracts. The VTI value is driven by the 2008 starts.
   - The exception is daily delta hedging on VTI: realised SD is 1.35× the model's. That strategy is not proposed.
2. **The worst contracts are the ones the attribution (D15) predicts: gaps and vol spikes the model cannot anticipate from a calm start.**
   - VTI and XLK, WW band: 2008 starts, with early exercise after the fall. VTI z reaches −5.3 on the June 2008 start, whose σ₁ (15%/yr) was an ordinary level months before the September–November crash.
   - VTI and XLK, network: the COVID crash. Starts from Nov 2019 to Apr 2020 are knocked out by the rebound while the hedge is short.
   - XLK, unhedged: 2002 starts.
   - GLD: the 2008 starts and the 2012–13 gold crash (early exercise).
   - About 5% of WW contracts have |z| > 2 (VTI 5.1%, XLK 5.2%, GLD 2.8%). For VTI the surprises are all on the downside (13 contracts below −2, none above +2). XLK has 9 above +2 (2003–04 starts, the post-dot-com rally) and 6 below −2. GLD has 1 above and 5 below.
3. **Realised means differ from the model's by the realised drift, which the brief tells us to exclude ("no risk premia").**
   - The funds beat T-bills over these contracts by +6.3% (VTI), +5.0% (GLD) and +9.5% (XLK) on average.
   - Equity contracts were knocked out more often than the model predicts: 66% (VTI) and 58% (XLK) of unhedged contracts, against model probabilities of 48% and 51% at the 2026 start.
   - A hedge that is short the fund loses that excess return. This is why the realised P(W < 0) of the network on VTI (22%) exceeds the model's (15%).
4. **Network vs WW band** (`backtest_network_vs_ww.csv`):
   - **Risk.** Historically the network had the lower SD in all three funds (1.74 vs 1.89, 1.43 vs 1.46, 1.72 vs 1.90 in-sample), as the simulation predicted.
   - **Mean.** For VTI and XLK it had the lower mean: −0.34 and −0.47 per contract, against a model-predicted difference of +0.03 and −0.02. As a result its historical P* is higher (2.81 vs 2.52; 3.98 vs 3.57). The out-of-sample network after 2016 shows the same pattern (−0.44, −0.60).
   - **Drift explains the gap.** Regress the per-contract difference on the fund's realised excess return to τ (January starts, classical SEs).
     - Slope: −6.8 (SE 0.8) for VTI and −4.8 (0.3) for XLK. The network behaves as if it held about 0.05–0.07 more index units short than the WW band.
     - Intercept (the difference at zero excess return): +0.13 (0.12) for VTI and −0.11 (0.07) for XLK. That is no difference beyond noise.
     - The out-of-sample network gives the same: slopes −5.2 and −3.7; intercepts −0.04 (0.22) and −0.09 (0.14).
   - **GLD.** The network is better (+0.16 in-sample, +0.07 out-of-sample), with a positive slope.
   - **Conclusion.** The network's simulated advantage (D14: 0.11–0.17 in L) is visible in history as lower risk, but it is not confirmed in the historical mean. Under the brief's objective (no risk premia), the network remains the better hedge. Historically, its larger short exposure cost the realised equity premium.
   - **Decision for the team.** Keep the network (consistent with the objective, as proposed in D14), or propose the WW band for VTI and XLK (simpler, and better in history because of drift)? The proposal is unchanged here, and the report should show this comparison.
5. **The unhedged book looks good on average** (mean X −1.0 for VTI) only because most contracts knocked out in rising markets. Its SD (4.6–5.3) and worst contracts (−27 VTI, −34 XLK) are what the hedge removes.

**Test:** `pytest -m phase10` (11 tests; criteria fixed before the results existed):
- the backtest's GJR filter reproduces arch's one-step forecast at the cutoff (rel 1e-6);
- the boundary limit of σ̄ is exact;
- contract starts are monthly with no gaps, within data and cutoff; January is the non-overlapping flag;
- the strategy sets per variant are as labelled;
- every out-of-sample parameter set uses data only up to 31 Dec of the previous year;
- the unhedged X equals an independent recomputation from raw closes and DTB3 ($-\mathrm{payoff}_\tau/\mathrm{growth}_\tau$, 1e-9; 12 contracts per fund);
- the provenance table covers every estimate in both variants.

`backtest_network_vs_ww.csv` was added after the results were seen, as a diagnosis. It is not a check.

**Status:** done. The out-of-sample network ran on all 2016+ contracts. The drift finding is a team decision (see 4).

### 2026-12-07 — D17: Combined book (Phase 11)
**Design:**
- **Main world: Gaussian copula.** Each fund keeps its Phase 3 GJR-t marginal (standardised-t shocks with its own ν). The three shock streams are joined by a Gaussian copula with the normal-score correlation of the standardised residuals (`resid_corr.csv`, 5,535 common dates 2004-11-19 … 2026-11-19): VTI–XLK 0.873, VTI–GLD 0.090, GLD–XLK 0.053.
  - Each marginal is therefore the Phase 8 one. The copula P*ᵢ reproduce Phase 8 within simulation error: 2.443 vs 2.452, 2.389 vs 2.397, 6.480 vs 6.482.
- **Robustness world: joint FHS.** Same-date residual triples on the common sample are bootstrapped together, each column re-standardised. This keeps joint tails, such as crashes on the same day.
- **Hedges and book P&L.** Each contract keeps its own proposed hedge (the network, D14), with W_book = Σ Wᵢ on every path. Hence, exactly on the sample, $P^*_{book} = \sum_i P^*_i + \gamma\sum_{i<j}\mathrm{Cov}(X_i, X_j)$.
- **Paths:** 100,000, seed `seed_book`.
- **Alternatives:**
  - a t-copula: one more parameter to defend, and joint FHS already tests joint tails;
  - a DCC model: time is short and the gain is uncertain;
  - jointly re-tuning m to minimise $L_{book}$: optional in the plan, and not done.

**Results** (`book.csv`, `book_cov.csv`):

| World | Hedges | P*_book (SE) | ΣP*ᵢ | γΣCov | ΣP | Enough? | Write the three again? |
|---|---|---|---|---|---|---|---|
| Gaussian copula | proposed (network) | **12.12** (0.04) | 11.31 | +0.81 | 12.67 | yes, margin +0.55 | yes |
| Gaussian copula | WW band | 12.60 (0.04) | 11.65 | +0.95 | 12.67 | yes, margin +0.07 | yes |
| Gaussian copula | unhedged | 35.42 (0.36) | 26.90 | +8.52 | 12.67 | no | only at ≥ 35.42 |
| Joint FHS | proposed (network) | **16.03** (0.06) | 14.26 | +1.77 | 12.67 | **no** | only at ≥ 16.03 |
| Joint FHS | WW band | 17.01 (0.07) | 14.88 | +2.13 | 12.67 | no | only at ≥ 17.01 |

**Why the book costs more than the sum of its parts.**
- **Correlated hedging errors.** The hedged outcomes of VTI and XLK remain correlated: corr(X_VTI, X_XLK) = 0.53 under the copula and 0.60 under joint FHS, because both books lose on the same equity gaps. That covariance adds +0.81 (copula) to +1.57 (FHS) to the required premium.
- **GLD adds almost nothing.** Its covariance with either equity fund is ≈ 0 under the copula and +0.09 / +0.10 (γ·Cov) under FHS.
- **Thin margin.** The book's margin (+0.55, 4% of ΣP) is smaller than the sum of the single-contract margins (+0.75 + 0.64 − 0.05 = +1.34). The three together are enough only because the VTI and GLD premiums carry the XLK shortfall and the VTI–XLK covariance.

**Historical check** (`book_backtest.csv`): the three contracts' realised X summed over the 216 common monthly starts (2007-12 … 2025-11).
- **Realised SD is below the simulation's.** For the proposed hedges, the realised SD of X_book is 3.80, against 5.48 in the copula world. This is consistent with the Phase 10 finding that the model is conservative for GLD and XLK.
- **Realised correlations are above the model's.** Realised correlations of the hedged X are VTI–XLK 0.76, VTI–GLD 0.47 and GLD–XLK 0.31, against 0.53 / 0.00 / 0.00 in the copula and 0.60 / 0.08 / 0.06 under joint FHS. The bad years coincided: on the common starts, 2008 starts are among the five worst contracts of every fund under both hedge sets. The network's other worst starts were COVID (VTI, XLK) and the 2012–13 gold crash (GLD).
  - A constant correlation of daily residuals does not capture that co-movement of one-year outcomes.
  - With an effective sample of about 18 years, these correlations are imprecise.
  - Lower SDs combined with higher correlations give a historical γΣCov of +0.73 for the network and +1.12 for the WW band on the common starts, against +0.81 and +0.95 in the copula world (`book_backtest.csv`, `historical_gamma_sum_cov`; the identity historical P*_book = Σ historical P*ᵢ + γΣCov is tested).
- **Losses and history.** The book lost its whole premium (W_book < 0) on 8.8% of starts, and its worst start was Feb 2008 (X_book −21.7; WW −25.9; unhedged −55.0). The historical P*_book over overlapping contracts is 9.40 (network), 9.11 (WW) and 10.77 (unhedged). It is below 12.67, but it includes the realised drift (D16) and only about 18 independent years.

**Verdict and advice:**
- **Write the three together again at 12.67: yes under the main model** (12.12, margin +0.55), **but the margin is within model risk.**
  - Joint FHS (16.03) and a 25% vol error (D15) each exceed it.
  - We would write the book again only if the committee accepts the GJR-t view. Otherwise the price should be ≥ 16.03, or the XLK premium raised.
- **Advice for the next deal:**
  1. Price XLK at ≥ 6.48–6.51 on its own.
  2. Charge the book for the VTI–XLK covariance (+0.8 to +1.8): the two equity puts are close to one risk.
  3. GLD diversifies the book and could be offered at a lower margin.

**Test:** `pytest -m phase11` (2 tests; criteria fixed before the results existed):
- copula shocks reproduce the target normal-score correlation (to 0.01) with unit-variance marginals;
- book tables:
  - the identity gap P*_book − (ΣP*ᵢ + γΣCov) is < 1e-9;
  - P*_book ≤ ΣP ⇔ "enough";
  - copula P*ᵢ are within 3.5 combined SE of Phase 8;
  - the book backtest has 3 strategy sets, each with > 100 common starts.

**Status:** done.

### 2026-12-07 — D27: Weakest points of the argument and what would fix them (red-team list, plan §7/§8)
This list prepares the team for the red team (brief §8). Each point has its evidence and the fix, done or possible.
1. **The premium verdicts sit inside model risk.**
   - The VTI and GLD margins (+0.75, +0.64) are smaller than the change in P* from a 25% error in the vol level (+1.00, +1.27; D15).
   - `breakeven_vol.csv` interpolates between the Phase 9 vol-stress rows. The premium stops being enough if true vol is ×1.19 (VTI) or ×1.13 (GLD) the model's; XLK is at break-even already (×0.99).
   - *Fix:* present P* as a range across model worlds; `slide1_summary.csv` carries min/max columns. Quote the break-even vol multiplier.
2. **Gap risk cannot be hedged, and the model may understate it.**
   - FHS lifts VTI's P* above its premium (3.68 vs 3.20).
   - The 2008 backtest contracts had z down to −5.3 (D16).
   - The attribution shows that the worst outcomes are one-day gaps and vol spikes (D15).
   - *Fix:* none for a daily hedge with only the fund. Say so, and price it: report the FHS row next to the base.
3. **The XLK "not enough" verdict is fragile.**
   - XLK is short by 0.05 (≈ 3 SE of simulation noise, but ≈ 0.8% of P). The verdict flips under the 10-year refit (6.41 ≤ 6.43) and under any sub-optimal exercise.
   - *Fix:* call XLK "priced at break-even; not enough under our base model". Recommend ≥ 6.5, plus a model-risk buffer, for a new deal.
4. **The network's advantage is shown in simulation, not in history.**
   - Historically it reduced risk but lost on mean for VTI and XLK. This is drift acting on a slightly larger short position (D16); drift-neutral, it ties the WW band.
   - It is also harder to explain than a band.
   - *Fix, done:* the out-of-sample network split and the drift regression (`backtest_network_vs_ww.csv`).
   - *Fix, still open:* a team decision on whether to keep it, or to propose the WW band for VTI and XLK. The WW band is within 0.05–0.17 of the network's simulated P* (D14).
5. **The book needs correlation assumptions we cannot pin down.**
   - The Gaussian copula says the book is enough (12.12 ≤ 12.67), but joint FHS says it is not (16.03).
   - The historical correlations of hedged outcomes (0.76 / 0.47 / 0.31) exceed the copula's (0.53 / 0.00 / 0.00) (D17).
   - *Fix:* present the book verdict as conditional on the dependence model. Charge for the VTI–XLK covariance.
6. **The backtest's effective sample is small.**
   - Monthly contracts overlap, leaving 18–24 independent years per fund and 10 for the out-of-sample network. The SDs of z and the realised correlations are imprecise.
   - *Fix, done:* report the January (non-overlapping) subsample next to all starts, with SEs where they are computed (D16).
7. **The exercise rule is an assumption.**
   - The holder follows the risk-neutral boundary (D08). Every deviation tested lowers P* (D15), so the assumption is conservative in P*, but it is untestable.
   - *Fix, done:* exercise variants in D15. The report should state the rule and the variants.

### 2026-12-07 — D26: Reproducibility (C11), deck and report numbers (Phases 12–13)
**Decisions:**
- **One command reproduces every output from the frozen raw data.** `python run_all.py --stage all` runs data → model → pricer → sim → strategies → eval → robust → backtest → book → report.
- **`--jobs N`.** It runs the per-fund network trainings and backtests in separate processes. Results do not depend on it, because every random stream is seeded per fund and stage and torch uses a fixed thread count.
- **C11 is a clean rerun in a fresh copy** (`python -m src.reproduce --dest DIR`).
  - **The copy:** only the code (`run_all.py`, `config.yaml`, `requirements.txt`, `pytest.ini`, `src/`, `tests/`) and `data/raw/`. There is no clean data, no outputs and no trained model or pricer table.
  - **The comparison:** every file in `outputs/tables` is compared, csv files cell by cell as text (equal text means bit-identical floats) and other files byte for byte.
  - **Excluded:** one column, `ntb_training_summary.train_minutes` (wall-clock time), plus that table's `.md` copy. The test asserts that nothing else is excluded.
  - **Output:** `rerun_diff.csv`; test `test_c11_seeds_reproduce_outputs` reads it.
  - **Alternative rejected:** re-running only cheap stages in a test. It cannot show that trained networks and the backtest reproduce.
- **Slide 1 (brief §7) is a table** (`slide1_summary.csv`). It has one row per fund and one book row: the hedge in one sentence, E[C], SD(W), E[W], L, P*, SE, P, margin, verdict, write again, unhedged P* and the P* range across model worlds.
  - The brief requires a PDF deck (title + 6 slides). The slides themselves are the team's write-up.
- **Every quotable number is registered.** `report_numbers.md`/`.csv` holds 2,158 entries: key, value as quoted, file, row selector, column.
  - Test `test_report_numbers_trace_to_sources` re-derives every value from its source cell.
  - `breakeven_vol.csv` (the vol multiplier at which P* = P, interpolated from the Phase 9 rows) and the historical γΣCov in `book_backtest.csv` were added so that D17/D27 quote only code output.

**Results:**
- **First clean rerun:** 12:12–13:41, 89 min with `--jobs 3` on a 10-core laptop. Strategies took 30 min and the backtest, including the out-of-sample network trainings, 47 min. **95 files compared, 0 differ.**
  - The network trainings reproduced bit for bit: the losses at every logged iteration match the original runs.
- **After the book/report additions:** both trees ran `--stage book` and `--stage report` with the final code. **97 files compared, 0 differ.**
- **Tests:** `pytest`: 93/93 pass, including C11.

**Found during C11 (fixed at the root, not in the check):**
- **What the early diff showed.** An early diff of the rerun showed about 100 cells per `robustness_{fund}.csv` differing by 1 ulp (relative 1e-16; e.g. `1.832062840072292` vs `1.8320628400722918`).
- **Cause.** In Phase 9 the verdict text was refreshed by `robustness.reverdict`. That function re-read the saved csv with pandas' default float parser, which is not round-trip exact, and saved it again. The pipeline itself was deterministic: the rerun's copies are what the code produces.
- **Fixes.**
  - `reverdict` now parses with `float_precision="round_trip"`.
  - The project's robustness tables were regenerated by running the robust stage, not copied from the rerun, so C11 still compares two independent productions. They then matched the rerun byte for byte.
- **No displayed number changed.**

**Test changes:**
- **Team-approved, after a failure.** `test_layout_and_stages` pinned the stage list and failed when the `report` stage was added. The team approved appending `report` (same exact-match strictness).
- **Syntax only.** `sum(1)` → `sum(axis=1)` in `test_robustness_table` (pandas deprecation; same assertion).
- **New tests:**
  - `test_slide1_summary`, `test_report_numbers_trace_to_sources`, `test_breakeven_vol` (phase 13);
  - `test_book_backtest_identity` (phase 11);
  - C11 (phase 12).

**Status:** done. All outputs reproduce from code and frozen data.

### 2026-12-07 — D28: Figure style for the report; contents of the GitHub repository

**Decision (figures):** all figures share one publication style (`src/plotting.py`); only presentation changed, no number:
- **Type and notation.** Serif text with matching STIX math, so symbols are typeset ($\sigma_1$, $b_t$, $P^*$, $\Delta_t(I)$) instead of spelled (`σ_1`, `b_t`); typographic minus signs; regular-weight titles; readable strategy names instead of code names (`ntb_network` → "no-trade-band network").
- **Size.** Every figure is drawn 6.5 in wide (report text width with 1-inch margins), so the type is the same size in every figure when included at `\textwidth`. Panel labels (a), (b), (c) on multi-panel figures.
- **Output.** Each figure is saved as 300-dpi PNG (slides, GitHub) and vector PDF (fonts embedded as TrueType). The report stage copies both into `outputs/figures_report/`, whose `README.md` now holds numbered captions. The explanatory footnotes that were inside the book figures moved into those captions; the numbers in them are read from `book.csv`.
- **One redesign, `X_hist_{fund}`.** Before: two stacked linear histograms clipped at the hedged 0.1% quantile, so the unhedged panel was a single spike with its tail piled into one bin. After: one axis, both distributions as log-density step histograms over the full range, with E[X], SD(X) and P* in the legend. The unhedged tail (rare losses to about −70) and the hedged body are now visible at once; nothing is clipped.

**How the figures were regenerated without touching a result:** a script re-drew every figure from the saved tables and models. Where a figure needs path-level data (X_hist, tail_paths, error_vs_gap), it re-simulated the Phase 8 test paths and checked them first:
- the paths fingerprint matches `eval_c10.csv`;
- E[W] matches `results_all_{fund}.csv` to 1e-9;
- the recomputed attribution table matches `attribution_{fund}.csv` cell for cell.

The SHA-256 of every file in `outputs/tables` and `outputs/models` was the same before and after. C11 (`rerun_diff.csv`) compares tables only, so it stays valid.

**Decision (repository):** at the team's request:
- the GitHub repository holds code, config, frozen and clean data, outputs (tables, figures, report figures, fitted models; the regenerable pricer grids `pricer_*.npz` stay ignored), `DECISIONS.md` and `AI_LOG.md`;
- `tests/`, `pytest.ini`, `IMPLEMENTATION_PLAN.md` and `hedging_brief.pdf` stay local;
- `src/reproduce.py` now skips absent items when making its fresh copy.

**Status:** done.
