# DECISIONS — Hedging three short knock-out American puts (VTI, GLD, XLK)

Decision log for the hackathon "Hedge the Put, Defend the Price" (`hedging_brief.pdf`).
The implementation follows `IMPLEMENTATION_PLAN.md`. Every number in the report and deck is written
to `outputs/` by code; nothing is hand-typed.

## 1. How to run

```bash
pip install -r requirements.txt          # Python 3.13; exact versions used are pinned
python run_all.py --stage all            # every implemented stage, in order, from frozen data in data/raw/
python run_all.py --stage data           # one stage: data | model | pricer | sim | strategies | eval | robust | backtest | book
python run_all.py --stage data --refresh-data   # re-download raw data (new dated files) instead of using frozen ones
pytest                                   # all validation checks (tests/test_checks.py)
pytest -m phase2                         # checks of one phase
```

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
| `band_tuning_{fund}.csv`, `ntb_training_{fund}.png`, `learned_band_{fund}.png`, `models/ntb_{fund}.pt` | `src/strategies.py`, `src/network.py` | planned (Phase 7) |
| `results_{fund}.csv`, `results_summary.csv`, `frontier_{fund}.png`, `X_hist_{fund}.png` | `src/evaluate.py` | planned (Phase 8) |
| `robustness_{fund}.csv`, `attribution_{fund}.csv`, `tail_paths_{fund}.png`, `error_vs_gap_{fund}.png` | `src/robustness.py` | planned (Phase 9) |
| `backtest_{fund}.csv`, `backtest_summary.csv`, `backtest_provenance.csv`, `backtest_X_{fund}.png` | `src/backtest.py` | planned (Phase 10) |
| `book.csv`, `book_cov.csv`, `book_backtest.csv` | `src/book.py` | planned (Phase 11) |
| `slide1_summary.csv`, `report_numbers.md` | Phase 13 | planned |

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
