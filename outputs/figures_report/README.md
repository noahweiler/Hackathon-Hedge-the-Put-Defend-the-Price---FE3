# Report figures

Copied from `outputs/figures/` by `python run_all.py --stage report` (`src/report.py::REPORT_FIGURES`). Do not edit here: rerun the stage. Each figure is given as a 300-dpi PNG (slides, web) and a vector PDF (LaTeX, print); both are drawn at 6.5 in wide, the text width of a report with 1-inch margins, so include them at `width=\textwidth` and the type matches across figures. Every other figure in `outputs/figures/` is appendix material.

**Figure 1.** `cond_vol_VTI.png` / `cond_vol_VTI.pdf` · report section: Model (brief §4)

Annualised one-day conditional volatility of VTI from the GJR-GARCH(1,1,1)-t fit to daily total returns up to 19 Nov 2026. Volatility clusters and spikes (2008, 2020), which a constant-volatility model cannot reproduce. The dot is the one-step forecast σ₁ at the cutoff; the dashed line is the long-run level σ_L. GLD and XLK versions are in outputs/figures (appendix).

![Figure 1](cond_vol_VTI.png)

**Figure 2.** `frontier_VTI.png` / `frontier_VTI.pdf` · report section: 1. How we hedge and why

VTI: expected trading cost E[C] against residual risk SD(W) for every candidate strategy on the same 100,000 test paths (common random numbers). Blue: Whalley-Wilmott band over the m grid (ring: tuned m*); orange: delta hedging every k days; green: the no-transaction-band network. The unhedged position (E[C] = 0) is off scale; its SD(W) is printed in the panel.

![Figure 2](frontier_VTI.png)

**Figure 3.** `frontier_GLD.png` / `frontier_GLD.pdf` · report section: 1. How we hedge and why

GLD: expected trading cost E[C] against residual risk SD(W) for every candidate strategy on the same 100,000 test paths (common random numbers). Blue: Whalley-Wilmott band over the m grid (ring: tuned m*); orange: delta hedging every k days; green: the no-transaction-band network. The unhedged position (E[C] = 0) is off scale; its SD(W) is printed in the panel.

![Figure 3](frontier_GLD.png)

**Figure 4.** `frontier_XLK.png` / `frontier_XLK.pdf` · report section: 1. How we hedge and why

XLK: expected trading cost E[C] against residual risk SD(W) for every candidate strategy on the same 100,000 test paths (common random numbers). Blue: Whalley-Wilmott band over the m grid (ring: tuned m*); orange: delta hedging every k days; green: the no-transaction-band network. The unhedged position (E[C] = 0) is off scale; its SD(W) is printed in the panel.

![Figure 4](frontier_XLK.png)

**Figure 5.** `learned_band_VTI.png` / `learned_band_VTI.pdf` · report section: 1. How we hedge and why

VTI: the network's no-transaction band (shaded) around the pricer delta Δ_t(I), next to the Whalley-Wilmott band (dashed) at three dates, with volatility at its long-run level and previous position equal to Δ. Inside the band the hedge is left unchanged; outside it the position moves to the nearest edge. Grey: states where the holder exercises (I ≤ b_t), never reached alive. Far below the strike early in the contract (panel a, I < 70) the state is rarely visited and the network extrapolates.

![Figure 5](learned_band_VTI.png)

**Figure 6.** `X_hist_VTI.png` / `X_hist_VTI.pdf` · report section: 2-3. Risk left; P* vs P

VTI: distribution of the writer's result X = W − P on 100,000 test paths, unhedged vs the proposed hedge, density on a log scale over the full range (nothing clipped). The legend gives E[X], SD(X) and the required premium `P* = −E[X] + (γ/2) Var(X)`. Dotted line: W = 0, where the premium is used up.

![Figure 6](X_hist_VTI.png)

**Figure 7.** `X_hist_GLD.png` / `X_hist_GLD.pdf` · report section: 2-3. Risk left; P* vs P

GLD: distribution of the writer's result X = W − P on 100,000 test paths, unhedged vs the proposed hedge, density on a log scale over the full range (nothing clipped). The legend gives E[X], SD(X) and the required premium `P* = −E[X] + (γ/2) Var(X)`. Dotted line: W = 0, where the premium is used up.

![Figure 7](X_hist_GLD.png)

**Figure 8.** `X_hist_XLK.png` / `X_hist_XLK.pdf` · report section: 2-3. Risk left; P* vs P

XLK: distribution of the writer's result X = W − P on 100,000 test paths, unhedged vs the proposed hedge, density on a log scale over the full range (nothing clipped). The legend gives E[X], SD(X) and the required premium `P* = −E[X] + (γ/2) Var(X)`. Dotted line: W = 0, where the premium is used up.

![Figure 8](X_hist_XLK.png)

**Figure 9.** `backtest_X_VTI.png` / `backtest_X_VTI.pdf` · report section: 4. Why believe the numbers (backtest)

VTI: historical backtest. (a) Realised X of every one-year contract started monthly (index rescaled to 100 at each start, same K and B), crises shaded. (b) Its z-score against the model's predicted mean and SD for that start (5,000 simulated paths); dotted lines at ±2. Out-of-sample variants use only data before each start; contracts overlap, so about one independent observation per year.

![Figure 9](backtest_X_VTI.png)

**Figure 10.** `backtest_X_GLD.png` / `backtest_X_GLD.pdf` · report section: 4. Why believe the numbers (backtest)

GLD: historical backtest. (a) Realised X of every one-year contract started monthly (index rescaled to 100 at each start, same K and B), crises shaded. (b) Its z-score against the model's predicted mean and SD for that start (5,000 simulated paths); dotted lines at ±2. Out-of-sample variants use only data before each start; contracts overlap, so about one independent observation per year.

![Figure 10](backtest_X_GLD.png)

**Figure 11.** `backtest_X_XLK.png` / `backtest_X_XLK.pdf` · report section: 4. Why believe the numbers (backtest)

XLK: historical backtest. (a) Realised X of every one-year contract started monthly (index rescaled to 100 at each start, same K and B), crises shaded. (b) Its z-score against the model's predicted mean and SD for that start (5,000 simulated paths); dotted lines at ±2. Out-of-sample variants use only data before each start; contracts overlap, so about one independent observation per year.

![Figure 11](backtest_X_XLK.png)

**Figure 12.** `error_vs_gap_XLK.png` / `error_vs_gap_XLK.pdf` · report section: 5. When not to rely on the hedge

XLK: each test path's outcome X under the proposed hedge against (a) its largest one-day fall and (b) its peak annualised volatility while the contract is alive (log x-axes). Orange: all worst-1% paths; blue line: median X within 40 quantile bins; dotted line: worst-1% threshold. The worst outcomes are large one-day gaps that no daily hedge can remove.

![Figure 12](error_vs_gap_XLK.png)

**Figure 13.** `book_premium.png` / `book_premium.pdf` · report section: 6. The three contracts together

Required premium for the three contracts held together, `P*_book = Σ_i P*_i + γ Σ_{i<j} Cov(X_i, X_j)` (exact on 100,000 joint paths per world), split into each fund's own `P*_i` and the co-movement add-on, under the Gaussian copula (main model) and joint filtered historical simulation, for the proposed hedges and the WW bands. Dashed line: the premium received, Σ P = $12.67. Simulation SE of each total ≤ 0.07. Unhedged book (off scale): 35.42 (copula), 53.88 (joint FHS).

![Figure 13](book_premium.png)

**Figure 14.** `book_correlation.png` / `book_correlation.pdf` · report section: 6. The three contracts together

Correlation of the hedged outcomes X_i, X_j per pair under the proposed hedges: Gaussian copula, joint FHS and the historical backtest (realised X on common monthly start dates), next to the daily shock correlation the model starts from (grey). The historical contracts overlap (about 18 independent years), so the historical values are imprecise.

![Figure 14](book_correlation.png)
