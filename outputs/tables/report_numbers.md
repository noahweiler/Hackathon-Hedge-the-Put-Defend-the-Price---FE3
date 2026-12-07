# Report and deck numbers

Every number quoted in the report or the deck, with the file, row and column it comes from. All files are in `outputs/tables/`. They are written by `python run_all.py --stage all`; this registry (`report_numbers.md`, `report_numbers.csv`) and `slide1_summary.csv` are written by `--stage report` and read nothing else. Values are shown as they should be quoted. The csv files keep full precision. Test `test_report_numbers_trace_to_sources` re-derives every value from its source.

## Slide 1 (after the title): per fund and book

| Key | Value | File | Row | Column | Note |
|---|---|---|---|---|---|
| `slide1.VTI.E_C` | 0.32 | `slide1_summary.csv` | item=VTI | `E_C` |  |
| `slide1.VTI.SD_W` | 2.13 | `slide1_summary.csv` | item=VTI | `SD_W` |  |
| `slide1.VTI.E_W` | 1.20 | `slide1_summary.csv` | item=VTI | `E_W` |  |
| `slide1.VTI.L` | -0.75 | `slide1_summary.csv` | item=VTI | `L` |  |
| `slide1.VTI.P_star` | 2.45 | `slide1_summary.csv` | item=VTI | `P_star` |  |
| `slide1.VTI.se_P_star` | 0.011 | `slide1_summary.csv` | item=VTI | `se_P_star` |  |
| `slide1.VTI.P` | 3.20 | `slide1_summary.csv` | item=VTI | `P` |  |
| `slide1.VTI.margin_P_minus_P_star` | +0.75 | `slide1_summary.csv` | item=VTI | `margin_P_minus_P_star` |  |
| `slide1.VTI.P_star_min_model_worlds` | 0.87 | `slide1_summary.csv` | item=VTI | `P_star_min_model_worlds` |  |
| `slide1.VTI.P_star_max_model_worlds` | 3.68 | `slide1_summary.csv` | item=VTI | `P_star_max_model_worlds` |  |
| `slide1.VTI.write_again` | yes | `slide1_summary.csv` | item=VTI | `write_again` |  |
| `slide1.VTI.hedge` | Short the fund, trading only when the position leaves a no-trade band around Δ whose width is set by a trained neural network (inputs: time, moneyness, distance to knock-out, Δ, Γ, vol, position) | `slide1_summary.csv` | item=VTI | `hedge` |  |
| `slide1.GLD.E_C` | 0.26 | `slide1_summary.csv` | item=GLD | `E_C` |  |
| `slide1.GLD.SD_W` | 2.07 | `slide1_summary.csv` | item=GLD | `SD_W` |  |
| `slide1.GLD.E_W` | 1.07 | `slide1_summary.csv` | item=GLD | `E_W` |  |
| `slide1.GLD.L` | -0.64 | `slide1_summary.csv` | item=GLD | `L` |  |
| `slide1.GLD.P_star` | 2.40 | `slide1_summary.csv` | item=GLD | `P_star` |  |
| `slide1.GLD.se_P_star` | 0.010 | `slide1_summary.csv` | item=GLD | `se_P_star` |  |
| `slide1.GLD.P` | 3.04 | `slide1_summary.csv` | item=GLD | `P` |  |
| `slide1.GLD.margin_P_minus_P_star` | +0.64 | `slide1_summary.csv` | item=GLD | `margin_P_minus_P_star` |  |
| `slide1.GLD.P_star_min_model_worlds` | 1.21 | `slide1_summary.csv` | item=GLD | `P_star_min_model_worlds` |  |
| `slide1.GLD.P_star_max_model_worlds` | 4.05 | `slide1_summary.csv` | item=GLD | `P_star_max_model_worlds` |  |
| `slide1.GLD.write_again` | yes | `slide1_summary.csv` | item=GLD | `write_again` |  |
| `slide1.GLD.hedge` | Short the fund, trading only when the position leaves a no-trade band around Δ whose width is set by a trained neural network (inputs: time, moneyness, distance to knock-out, Δ, Γ, vol, position) | `slide1_summary.csv` | item=GLD | `hedge` |  |
| `slide1.XLK.E_C` | 0.55 | `slide1_summary.csv` | item=XLK | `E_C` |  |
| `slide1.XLK.SD_W` | 3.61 | `slide1_summary.csv` | item=XLK | `SD_W` |  |
| `slide1.XLK.E_W` | 1.25 | `slide1_summary.csv` | item=XLK | `E_W` |  |
| `slide1.XLK.L` | 0.05 | `slide1_summary.csv` | item=XLK | `L` |  |
| `slide1.XLK.P_star` | 6.48 | `slide1_summary.csv` | item=XLK | `P_star` |  |
| `slide1.XLK.se_P_star` | 0.018 | `slide1_summary.csv` | item=XLK | `se_P_star` |  |
| `slide1.XLK.P` | 6.43 | `slide1_summary.csv` | item=XLK | `P` |  |
| `slide1.XLK.margin_P_minus_P_star` | -0.05 | `slide1_summary.csv` | item=XLK | `margin_P_minus_P_star` |  |
| `slide1.XLK.P_star_min_model_worlds` | 3.74 | `slide1_summary.csv` | item=XLK | `P_star_min_model_worlds` |  |
| `slide1.XLK.P_star_max_model_worlds` | 8.10 | `slide1_summary.csv` | item=XLK | `P_star_max_model_worlds` |  |
| `slide1.XLK.write_again` | no at 6.43; yes at >= 6.48 | `slide1_summary.csv` | item=XLK | `write_again` |  |
| `slide1.XLK.hedge` | Short the fund, trading only when the position leaves a no-trade band around Δ whose width is set by a trained neural network (inputs: time, moneyness, distance to knock-out, Δ, Γ, vol, position) | `slide1_summary.csv` | item=XLK | `hedge` |  |
| `slide1.book.E_C` | 1.13 | `slide1_summary.csv` | item=Book (VTI + GLD + XLK) | `E_C` |  |
| `slide1.book.SD_W` | 5.48 | `slide1_summary.csv` | item=Book (VTI + GLD + XLK) | `SD_W` |  |
| `slide1.book.E_W` | 3.54 | `slide1_summary.csv` | item=Book (VTI + GLD + XLK) | `E_W` |  |
| `slide1.book.L` | -0.55 | `slide1_summary.csv` | item=Book (VTI + GLD + XLK) | `L` |  |
| `slide1.book.P_star` | 12.12 | `slide1_summary.csv` | item=Book (VTI + GLD + XLK) | `P_star` |  |
| `slide1.book.se_P_star` | 0.039 | `slide1_summary.csv` | item=Book (VTI + GLD + XLK) | `se_P_star` |  |
| `slide1.book.P` | 12.67 | `slide1_summary.csv` | item=Book (VTI + GLD + XLK) | `P` |  |
| `slide1.book.margin_P_minus_P_star` | +0.55 | `slide1_summary.csv` | item=Book (VTI + GLD + XLK) | `margin_P_minus_P_star` |  |
| `slide1.book.P_star_min_model_worlds` | 12.12 | `slide1_summary.csv` | item=Book (VTI + GLD + XLK) | `P_star_min_model_worlds` |  |
| `slide1.book.P_star_max_model_worlds` | 16.03 | `slide1_summary.csv` | item=Book (VTI + GLD + XLK) | `P_star_max_model_worlds` |  |
| `slide1.book.write_again` | yes | `slide1_summary.csv` | item=Book (VTI + GLD + XLK) | `write_again` |  |
| `slide1.book.hedge` | each contract keeps its own proposed hedge | `slide1_summary.csv` | item=Book (VTI + GLD + XLK) | `hedge` |  |

## Data and model (Phases 2-4)

| Key | Value | File | Row | Column | Note |
|---|---|---|---|---|---|
| `data.VTI.first_date` | 2001-06-15 | `data_summary.csv` | series=VTI | `first_date` |  |
| `data.VTI.last_date` | 2026-11-19 | `data_summary.csv` | series=VTI | `last_date` |  |
| `data.VTI.n_obs` | 6396 | `data_summary.csv` | series=VTI | `n_obs` |  |
| `data.VTI.close_last` | 352.41 | `data_summary.csv` | series=VTI | `close_last` |  |
| `data.VTI.trailing_12m_yield_on_S0` | 0.0112 | `data_summary.csv` | series=VTI | `trailing_12m_yield_on_S0` |  |
| `data.VTI.sd_annualised_sqrt252` | 0.190 | `data_summary.csv` | series=VTI | `sd_annualised_sqrt252` |  |
| `data.GLD.first_date` | 2004-11-18 | `data_summary.csv` | series=GLD | `first_date` |  |
| `data.GLD.last_date` | 2026-11-19 | `data_summary.csv` | series=GLD | `last_date` |  |
| `data.GLD.n_obs` | 5536 | `data_summary.csv` | series=GLD | `n_obs` |  |
| `data.GLD.close_last` | 335.18 | `data_summary.csv` | series=GLD | `close_last` |  |
| `data.GLD.trailing_12m_yield_on_S0` | 0.0000 | `data_summary.csv` | series=GLD | `trailing_12m_yield_on_S0` |  |
| `data.GLD.sd_annualised_sqrt252` | 0.183 | `data_summary.csv` | series=GLD | `sd_annualised_sqrt252` |  |
| `data.XLK.first_date` | 1998-12-22 | `data_summary.csv` | series=XLK | `first_date` |  |
| `data.XLK.last_date` | 2026-11-19 | `data_summary.csv` | series=XLK | `last_date` |  |
| `data.XLK.n_obs` | 7021 | `data_summary.csv` | series=XLK | `n_obs` |  |
| `data.XLK.close_last` | 160.69 | `data_summary.csv` | series=XLK | `close_last` |  |
| `data.XLK.trailing_12m_yield_on_S0` | 0.0052 | `data_summary.csv` | series=XLK | `trailing_12m_yield_on_S0` |  |
| `data.XLK.sd_annualised_sqrt252` | 0.261 | `data_summary.csv` | series=XLK | `sd_annualised_sqrt252` |  |
| `model.VTI.alpha.estimate` | 0.0000 | `garch_params.csv` | fund=VTI, param=alpha | `estimate` |  |
| `model.VTI.theta.estimate` | 0.2078 | `garch_params.csv` | fund=VTI, param=theta | `estimate` |  |
| `model.VTI.beta.estimate` | 0.8782 | `garch_params.csv` | fund=VTI, param=beta | `estimate` |  |
| `model.VTI.nu.estimate` | 7.23 | `garch_params.csv` | fund=VTI, param=nu | `estimate` |  |
| `model.VTI.phi.estimate` | 0.9821 | `garch_params.csv` | fund=VTI, param=phi = alpha + theta/2 + beta | `estimate` |  |
| `model.VTI.half-life.estimate` | 38 | `garch_params.csv` | fund=VTI, param=half-life of variance shock (days) | `estimate` |  |
| `model.VTI.sigma_1.estimate` | 0.281 | `garch_params.csv` | fund=VTI, param=sigma_1 annualised (forecast at cutoff) | `estimate` |  |
| `model.VTI.sigma_L.estimate` | 0.168 | `garch_params.csv` | fund=VTI, param=sigma_L annualised | `estimate` |  |
| `model.VTI.sigma_bar_0.estimate` | 0.198 | `garch_params.csv` | fund=VTI, param=sigma_bar_0 annualised (expected avg over contract) | `estimate` |  |
| `model.GLD.alpha.estimate` | 0.0644 | `garch_params.csv` | fund=GLD, param=alpha | `estimate` |  |
| `model.GLD.theta.estimate` | -0.0359 | `garch_params.csv` | fund=GLD, param=theta | `estimate` |  |
| `model.GLD.beta.estimate` | 0.9502 | `garch_params.csv` | fund=GLD, param=beta | `estimate` |  |
| `model.GLD.nu.estimate` | 5.46 | `garch_params.csv` | fund=GLD, param=nu | `estimate` |  |
| `model.GLD.phi.estimate` | 0.9966 | `garch_params.csv` | fund=GLD, param=phi = alpha + theta/2 + beta | `estimate` |  |
| `model.GLD.half-life.estimate` | 202 | `garch_params.csv` | fund=GLD, param=half-life of variance shock (days) | `estimate` |  |
| `model.GLD.sigma_1.estimate` | 0.249 | `garch_params.csv` | fund=GLD, param=sigma_1 annualised (forecast at cutoff) | `estimate` |  |
| `model.GLD.sigma_L.estimate` | 0.241 | `garch_params.csv` | fund=GLD, param=sigma_L annualised | `estimate` |  |
| `model.GLD.sigma_bar_0.estimate` | 0.246 | `garch_params.csv` | fund=GLD, param=sigma_bar_0 annualised (expected avg over contract) | `estimate` |  |
| `model.XLK.alpha.estimate` | 0.0234 | `garch_params.csv` | fund=XLK, param=alpha | `estimate` |  |
| `model.XLK.theta.estimate` | 0.1344 | `garch_params.csv` | fund=XLK, param=theta | `estimate` |  |
| `model.XLK.beta.estimate` | 0.9035 | `garch_params.csv` | fund=XLK, param=beta | `estimate` |  |
| `model.XLK.nu.estimate` | 7.94 | `garch_params.csv` | fund=XLK, param=nu | `estimate` |  |
| `model.XLK.phi.estimate` | 0.9941 | `garch_params.csv` | fund=XLK, param=phi = alpha + theta/2 + beta | `estimate` |  |
| `model.XLK.half-life.estimate` | 117 | `garch_params.csv` | fund=XLK, param=half-life of variance shock (days) | `estimate` |  |
| `model.XLK.sigma_1.estimate` | 0.472 | `garch_params.csv` | fund=XLK, param=sigma_1 annualised (forecast at cutoff) | `estimate` |  |
| `model.XLK.sigma_L.estimate` | 0.276 | `garch_params.csv` | fund=XLK, param=sigma_L annualised | `estimate` |  |
| `model.XLK.sigma_bar_0.estimate` | 0.391 | `garch_params.csv` | fund=XLK, param=sigma_bar_0 annualised (expected avg over contract) | `estimate` |  |
| `diag.VTI.R^2_(demeaned).Ljung-Box_lag_10.statistic` | 5669 | `vol_diagnostics.csv` | fund=VTI, series=R^2 (demeaned), test=Ljung-Box lag 10 | `statistic` |  |
| `diag.VTI.R^2_(demeaned).Ljung-Box_lag_10.p_value` | 0 | `vol_diagnostics.csv` | fund=VTI, series=R^2 (demeaned), test=Ljung-Box lag 10 | `p_value` |  |
| `diag.VTI.R^2_(demeaned).Ljung-Box_lag_20.statistic` | 7998 | `vol_diagnostics.csv` | fund=VTI, series=R^2 (demeaned), test=Ljung-Box lag 20 | `statistic` |  |
| `diag.VTI.R^2_(demeaned).Ljung-Box_lag_20.p_value` | 0 | `vol_diagnostics.csv` | fund=VTI, series=R^2 (demeaned), test=Ljung-Box lag 20 | `p_value` |  |
| `diag.VTI.z_hat^2.Ljung-Box_lag_10.statistic` | 10.74 | `vol_diagnostics.csv` | fund=VTI, series=z_hat^2, test=Ljung-Box lag 10 | `statistic` |  |
| `diag.VTI.z_hat^2.Ljung-Box_lag_10.p_value` | 0.378 | `vol_diagnostics.csv` | fund=VTI, series=z_hat^2, test=Ljung-Box lag 10 | `p_value` |  |
| `diag.VTI.z_hat^2.Ljung-Box_lag_20.statistic` | 19.3 | `vol_diagnostics.csv` | fund=VTI, series=z_hat^2, test=Ljung-Box lag 20 | `statistic` |  |
| `diag.VTI.z_hat^2.Ljung-Box_lag_20.p_value` | 0.502 | `vol_diagnostics.csv` | fund=VTI, series=z_hat^2, test=Ljung-Box lag 20 | `p_value` |  |
| `diag.VTI.R_(levels).Ljung-Box_lag_10.statistic` | 85.91 | `vol_diagnostics.csv` | fund=VTI, series=R (levels), test=Ljung-Box lag 10 | `statistic` |  |
| `diag.VTI.R_(levels).Ljung-Box_lag_10.p_value` | 3.46e-14 | `vol_diagnostics.csv` | fund=VTI, series=R (levels), test=Ljung-Box lag 10 | `p_value` |  |
| `diag.VTI.R_(levels).Ljung-Box_lag_20.statistic` | 147.2 | `vol_diagnostics.csv` | fund=VTI, series=R (levels), test=Ljung-Box lag 20 | `statistic` |  |
| `diag.VTI.R_(levels).Ljung-Box_lag_20.p_value` | 2.11e-21 | `vol_diagnostics.csv` | fund=VTI, series=R (levels), test=Ljung-Box lag 20 | `p_value` |  |
| `diag.VTI.z_hat_(levels).Ljung-Box_lag_10.statistic` | 16.14 | `vol_diagnostics.csv` | fund=VTI, series=z_hat (levels), test=Ljung-Box lag 10 | `statistic` |  |
| `diag.VTI.z_hat_(levels).Ljung-Box_lag_10.p_value` | 0.0958 | `vol_diagnostics.csv` | fund=VTI, series=z_hat (levels), test=Ljung-Box lag 10 | `p_value` |  |
| `diag.VTI.z_hat_(levels).Ljung-Box_lag_20.statistic` | 32.37 | `vol_diagnostics.csv` | fund=VTI, series=z_hat (levels), test=Ljung-Box lag 20 | `statistic` |  |
| `diag.VTI.z_hat_(levels).Ljung-Box_lag_20.p_value` | 0.0395 | `vol_diagnostics.csv` | fund=VTI, series=z_hat (levels), test=Ljung-Box lag 20 | `p_value` |  |
| `diag.VTI.z_hat.excess_kurtosis.statistic` | 2.143 | `vol_diagnostics.csv` | fund=VTI, series=z_hat, test=excess kurtosis | `statistic` |  |
| `diag.VTI.z_hat.skewness.statistic` | -0.6221 | `vol_diagnostics.csv` | fund=VTI, series=z_hat, test=skewness | `statistic` |  |
| `diag.VTI.simulated_1+sigma*z_(test_seed,_100k_x_251).fraction_of_floor_hits.statistic` | 6.375e-07 | `vol_diagnostics.csv` | fund=VTI, series=simulated 1+sigma*z (test seed, 100k x 251), test=fraction of floor hits | `statistic` |  |
| `diag.VTI.simulated_1+sigma*z_(test_seed,_100k_x_251).count_of_floor_hits.statistic` | 16 | `vol_diagnostics.csv` | fund=VTI, series=simulated 1+sigma*z (test seed, 100k x 251), test=count of floor hits | `statistic` |  |
| `diag.VTI.simulated_1+sigma*z_(test_seed,_100k_x_251).paths_with_>=_1_floor_hit.statistic` | 8 | `vol_diagnostics.csv` | fund=VTI, series=simulated 1+sigma*z (test seed, 100k x 251), test=paths with >= 1 floor hit | `statistic` |  |
| `diag.VTI.historical_in-sample_sigma_t.max_annualised_conditional_vol.statistic` | 1.198 | `vol_diagnostics.csv` | fund=VTI, series=historical in-sample sigma_t, test=max annualised conditional vol | `statistic` |  |
| `diag.VTI.simulated_sigma_t.median_of_per-path_max_annualised_sigma.statistic` | 0.3517 | `vol_diagnostics.csv` | fund=VTI, series=simulated sigma_t, test=median of per-path max annualised sigma | `statistic` |  |
| `diag.VTI.simulated_sigma_t.99th_pct_of_per-path_max_annualised_sigma.statistic` | 1.439 | `vol_diagnostics.csv` | fund=VTI, series=simulated sigma_t, test=99th pct of per-path max annualised sigma | `statistic` |  |
| `diag.VTI.simulated_sigma_t.fraction_of_paths_whose_max_sigma_>_historical_max.statistic` | 0.01712 | `vol_diagnostics.csv` | fund=VTI, series=simulated sigma_t, test=fraction of paths whose max sigma > historical max | `statistic` |  |
| `diag.GLD.R^2_(demeaned).Ljung-Box_lag_10.statistic` | 768.2 | `vol_diagnostics.csv` | fund=GLD, series=R^2 (demeaned), test=Ljung-Box lag 10 | `statistic` |  |
| `diag.GLD.R^2_(demeaned).Ljung-Box_lag_10.p_value` | 1.43e-158 | `vol_diagnostics.csv` | fund=GLD, series=R^2 (demeaned), test=Ljung-Box lag 10 | `p_value` |  |
| `diag.GLD.R^2_(demeaned).Ljung-Box_lag_20.statistic` | 1263 | `vol_diagnostics.csv` | fund=GLD, series=R^2 (demeaned), test=Ljung-Box lag 20 | `statistic` |  |
| `diag.GLD.R^2_(demeaned).Ljung-Box_lag_20.p_value` | 2.33e-255 | `vol_diagnostics.csv` | fund=GLD, series=R^2 (demeaned), test=Ljung-Box lag 20 | `p_value` |  |
| `diag.GLD.z_hat^2.Ljung-Box_lag_10.statistic` | 27.33 | `vol_diagnostics.csv` | fund=GLD, series=z_hat^2, test=Ljung-Box lag 10 | `statistic` |  |
| `diag.GLD.z_hat^2.Ljung-Box_lag_10.p_value` | 0.00231 | `vol_diagnostics.csv` | fund=GLD, series=z_hat^2, test=Ljung-Box lag 10 | `p_value` |  |
| `diag.GLD.z_hat^2.Ljung-Box_lag_20.statistic` | 35.56 | `vol_diagnostics.csv` | fund=GLD, series=z_hat^2, test=Ljung-Box lag 20 | `statistic` |  |
| `diag.GLD.z_hat^2.Ljung-Box_lag_20.p_value` | 0.0173 | `vol_diagnostics.csv` | fund=GLD, series=z_hat^2, test=Ljung-Box lag 20 | `p_value` |  |
| `diag.GLD.R_(levels).Ljung-Box_lag_10.statistic` | 12.62 | `vol_diagnostics.csv` | fund=GLD, series=R (levels), test=Ljung-Box lag 10 | `statistic` |  |
| `diag.GLD.R_(levels).Ljung-Box_lag_10.p_value` | 0.246 | `vol_diagnostics.csv` | fund=GLD, series=R (levels), test=Ljung-Box lag 10 | `p_value` |  |
| `diag.GLD.R_(levels).Ljung-Box_lag_20.statistic` | 21.56 | `vol_diagnostics.csv` | fund=GLD, series=R (levels), test=Ljung-Box lag 20 | `statistic` |  |
| `diag.GLD.R_(levels).Ljung-Box_lag_20.p_value` | 0.365 | `vol_diagnostics.csv` | fund=GLD, series=R (levels), test=Ljung-Box lag 20 | `p_value` |  |
| `diag.GLD.z_hat_(levels).Ljung-Box_lag_10.statistic` | 4.95 | `vol_diagnostics.csv` | fund=GLD, series=z_hat (levels), test=Ljung-Box lag 10 | `statistic` |  |
| `diag.GLD.z_hat_(levels).Ljung-Box_lag_10.p_value` | 0.894 | `vol_diagnostics.csv` | fund=GLD, series=z_hat (levels), test=Ljung-Box lag 10 | `p_value` |  |
| `diag.GLD.z_hat_(levels).Ljung-Box_lag_20.statistic` | 11.8 | `vol_diagnostics.csv` | fund=GLD, series=z_hat (levels), test=Ljung-Box lag 20 | `statistic` |  |
| `diag.GLD.z_hat_(levels).Ljung-Box_lag_20.p_value` | 0.923 | `vol_diagnostics.csv` | fund=GLD, series=z_hat (levels), test=Ljung-Box lag 20 | `p_value` |  |
| `diag.GLD.z_hat.excess_kurtosis.statistic` | 2.63 | `vol_diagnostics.csv` | fund=GLD, series=z_hat, test=excess kurtosis | `statistic` |  |
| `diag.GLD.z_hat.skewness.statistic` | -0.2669 | `vol_diagnostics.csv` | fund=GLD, series=z_hat, test=skewness | `statistic` |  |
| `diag.GLD.simulated_1+sigma*z_(test_seed,_100k_x_251).fraction_of_floor_hits.statistic` | 0 | `vol_diagnostics.csv` | fund=GLD, series=simulated 1+sigma*z (test seed, 100k x 251), test=fraction of floor hits | `statistic` |  |
| `diag.GLD.simulated_1+sigma*z_(test_seed,_100k_x_251).count_of_floor_hits.statistic` | 0 | `vol_diagnostics.csv` | fund=GLD, series=simulated 1+sigma*z (test seed, 100k x 251), test=count of floor hits | `statistic` |  |
| `diag.GLD.simulated_1+sigma*z_(test_seed,_100k_x_251).paths_with_>=_1_floor_hit.statistic` | 0 | `vol_diagnostics.csv` | fund=GLD, series=simulated 1+sigma*z (test seed, 100k x 251), test=paths with >= 1 floor hit | `statistic` |  |
| `diag.GLD.historical_in-sample_sigma_t.max_annualised_conditional_vol.statistic` | 0.5378 | `vol_diagnostics.csv` | fund=GLD, series=historical in-sample sigma_t, test=max annualised conditional vol | `statistic` |  |
| `diag.GLD.simulated_sigma_t.median_of_per-path_max_annualised_sigma.statistic` | 0.3093 | `vol_diagnostics.csv` | fund=GLD, series=simulated sigma_t, test=median of per-path max annualised sigma | `statistic` |  |
| `diag.GLD.simulated_sigma_t.99th_pct_of_per-path_max_annualised_sigma.statistic` | 0.9572 | `vol_diagnostics.csv` | fund=GLD, series=simulated sigma_t, test=99th pct of per-path max annualised sigma | `statistic` |  |
| `diag.GLD.simulated_sigma_t.fraction_of_paths_whose_max_sigma_>_historical_max.statistic` | 0.08312 | `vol_diagnostics.csv` | fund=GLD, series=simulated sigma_t, test=fraction of paths whose max sigma > historical max | `statistic` |  |
| `diag.XLK.R^2_(demeaned).Ljung-Box_lag_10.statistic` | 3208 | `vol_diagnostics.csv` | fund=XLK, series=R^2 (demeaned), test=Ljung-Box lag 10 | `statistic` |  |
| `diag.XLK.R^2_(demeaned).Ljung-Box_lag_10.p_value` | 0 | `vol_diagnostics.csv` | fund=XLK, series=R^2 (demeaned), test=Ljung-Box lag 10 | `p_value` |  |
| `diag.XLK.R^2_(demeaned).Ljung-Box_lag_20.statistic` | 4829 | `vol_diagnostics.csv` | fund=XLK, series=R^2 (demeaned), test=Ljung-Box lag 20 | `statistic` |  |
| `diag.XLK.R^2_(demeaned).Ljung-Box_lag_20.p_value` | 0 | `vol_diagnostics.csv` | fund=XLK, series=R^2 (demeaned), test=Ljung-Box lag 20 | `p_value` |  |
| `diag.XLK.z_hat^2.Ljung-Box_lag_10.statistic` | 13.31 | `vol_diagnostics.csv` | fund=XLK, series=z_hat^2, test=Ljung-Box lag 10 | `statistic` |  |
| `diag.XLK.z_hat^2.Ljung-Box_lag_10.p_value` | 0.207 | `vol_diagnostics.csv` | fund=XLK, series=z_hat^2, test=Ljung-Box lag 10 | `p_value` |  |
| `diag.XLK.z_hat^2.Ljung-Box_lag_20.statistic` | 26.2 | `vol_diagnostics.csv` | fund=XLK, series=z_hat^2, test=Ljung-Box lag 20 | `statistic` |  |
| `diag.XLK.z_hat^2.Ljung-Box_lag_20.p_value` | 0.159 | `vol_diagnostics.csv` | fund=XLK, series=z_hat^2, test=Ljung-Box lag 20 | `p_value` |  |
| `diag.XLK.R_(levels).Ljung-Box_lag_10.statistic` | 77.62 | `vol_diagnostics.csv` | fund=XLK, series=R (levels), test=Ljung-Box lag 10 | `statistic` |  |
| `diag.XLK.R_(levels).Ljung-Box_lag_10.p_value` | 1.47e-12 | `vol_diagnostics.csv` | fund=XLK, series=R (levels), test=Ljung-Box lag 10 | `p_value` |  |
| `diag.XLK.R_(levels).Ljung-Box_lag_20.statistic` | 111.6 | `vol_diagnostics.csv` | fund=XLK, series=R (levels), test=Ljung-Box lag 20 | `statistic` |  |
| `diag.XLK.R_(levels).Ljung-Box_lag_20.p_value` | 9.97e-15 | `vol_diagnostics.csv` | fund=XLK, series=R (levels), test=Ljung-Box lag 20 | `p_value` |  |
| `diag.XLK.z_hat_(levels).Ljung-Box_lag_10.statistic` | 18.84 | `vol_diagnostics.csv` | fund=XLK, series=z_hat (levels), test=Ljung-Box lag 10 | `statistic` |  |
| `diag.XLK.z_hat_(levels).Ljung-Box_lag_10.p_value` | 0.0423 | `vol_diagnostics.csv` | fund=XLK, series=z_hat (levels), test=Ljung-Box lag 10 | `p_value` |  |
| `diag.XLK.z_hat_(levels).Ljung-Box_lag_20.statistic` | 26.31 | `vol_diagnostics.csv` | fund=XLK, series=z_hat (levels), test=Ljung-Box lag 20 | `statistic` |  |
| `diag.XLK.z_hat_(levels).Ljung-Box_lag_20.p_value` | 0.156 | `vol_diagnostics.csv` | fund=XLK, series=z_hat (levels), test=Ljung-Box lag 20 | `p_value` |  |
| `diag.XLK.z_hat.excess_kurtosis.statistic` | 1.53 | `vol_diagnostics.csv` | fund=XLK, series=z_hat, test=excess kurtosis | `statistic` |  |
| `diag.XLK.z_hat.skewness.statistic` | -0.3958 | `vol_diagnostics.csv` | fund=XLK, series=z_hat, test=skewness | `statistic` |  |
| `diag.XLK.simulated_1+sigma*z_(test_seed,_100k_x_251).fraction_of_floor_hits.statistic` | 4.223e-06 | `vol_diagnostics.csv` | fund=XLK, series=simulated 1+sigma*z (test seed, 100k x 251), test=fraction of floor hits | `statistic` |  |
| `diag.XLK.simulated_1+sigma*z_(test_seed,_100k_x_251).count_of_floor_hits.statistic` | 106 | `vol_diagnostics.csv` | fund=XLK, series=simulated 1+sigma*z (test seed, 100k x 251), test=count of floor hits | `statistic` |  |
| `diag.XLK.simulated_1+sigma*z_(test_seed,_100k_x_251).paths_with_>=_1_floor_hit.statistic` | 40 | `vol_diagnostics.csv` | fund=XLK, series=simulated 1+sigma*z (test seed, 100k x 251), test=paths with >= 1 floor hit | `statistic` |  |
| `diag.XLK.historical_in-sample_sigma_t.max_annualised_conditional_vol.statistic` | 1.234 | `vol_diagnostics.csv` | fund=XLK, series=historical in-sample sigma_t, test=max annualised conditional vol | `statistic` |  |
| `diag.XLK.simulated_sigma_t.median_of_per-path_max_annualised_sigma.statistic` | 0.572 | `vol_diagnostics.csv` | fund=XLK, series=simulated sigma_t, test=median of per-path max annualised sigma | `statistic` |  |
| `diag.XLK.simulated_sigma_t.99th_pct_of_per-path_max_annualised_sigma.statistic` | 2.503 | `vol_diagnostics.csv` | fund=XLK, series=simulated sigma_t, test=99th pct of per-path max annualised sigma | `statistic` |  |
| `diag.XLK.simulated_sigma_t.fraction_of_paths_whose_max_sigma_>_historical_max.statistic` | 0.0711 | `vol_diagnostics.csv` | fund=XLK, series=simulated sigma_t, test=fraction of paths whose max sigma > historical max | `statistic` |  |
| `model_comparison.VTI.gjr_t.loglik` | -8459.9 | `model_comparison.csv` | fund=VTI, model=gjr_t | `loglik` |  |
| `model_comparison.VTI.gjr_t.aic` | 16931.9 | `model_comparison.csv` | fund=VTI, model=gjr_t | `aic` |  |
| `model_comparison.VTI.gjr_t.bic` | 16972.5 | `model_comparison.csv` | fund=VTI, model=gjr_t | `bic` |  |
| `model_comparison.VTI.garch_t.loglik` | -8573.7 | `model_comparison.csv` | fund=VTI, model=garch_t | `loglik` |  |
| `model_comparison.VTI.garch_t.aic` | 17157.4 | `model_comparison.csv` | fund=VTI, model=garch_t | `aic` |  |
| `model_comparison.VTI.garch_t.bic` | 17191.2 | `model_comparison.csv` | fund=VTI, model=garch_t | `bic` |  |
| `model_comparison.VTI.gjr_normal.loglik` | -8584.0 | `model_comparison.csv` | fund=VTI, model=gjr_normal | `loglik` |  |
| `model_comparison.VTI.gjr_normal.aic` | 17177.9 | `model_comparison.csv` | fund=VTI, model=gjr_normal | `aic` |  |
| `model_comparison.VTI.gjr_normal.bic` | 17211.8 | `model_comparison.csv` | fund=VTI, model=gjr_normal | `bic` |  |
| `model_comparison.VTI.const_normal.loglik` | -10233.0 | `model_comparison.csv` | fund=VTI, model=const_normal | `loglik` |  |
| `model_comparison.VTI.const_normal.aic` | 20470.1 | `model_comparison.csv` | fund=VTI, model=const_normal | `aic` |  |
| `model_comparison.VTI.const_normal.bic` | 20483.6 | `model_comparison.csv` | fund=VTI, model=const_normal | `bic` |  |
| `model_comparison.GLD.gjr_t.loglik` | -7867.5 | `model_comparison.csv` | fund=GLD, model=gjr_t | `loglik` |  |
| `model_comparison.GLD.gjr_t.aic` | 15747.0 | `model_comparison.csv` | fund=GLD, model=gjr_t | `aic` |  |
| `model_comparison.GLD.gjr_t.bic` | 15786.7 | `model_comparison.csv` | fund=GLD, model=gjr_t | `bic` |  |
| `model_comparison.GLD.garch_t.loglik` | -7877.2 | `model_comparison.csv` | fund=GLD, model=garch_t | `loglik` |  |
| `model_comparison.GLD.garch_t.aic` | 15764.3 | `model_comparison.csv` | fund=GLD, model=garch_t | `aic` |  |
| `model_comparison.GLD.garch_t.bic` | 15797.4 | `model_comparison.csv` | fund=GLD, model=garch_t | `bic` |  |
| `model_comparison.GLD.gjr_normal.loglik` | -8041.6 | `model_comparison.csv` | fund=GLD, model=gjr_normal | `loglik` |  |
| `model_comparison.GLD.gjr_normal.aic` | 16093.3 | `model_comparison.csv` | fund=GLD, model=gjr_normal | `aic` |  |
| `model_comparison.GLD.gjr_normal.bic` | 16126.4 | `model_comparison.csv` | fund=GLD, model=gjr_normal | `bic` |  |
| `model_comparison.GLD.const_normal.loglik` | -8647.1 | `model_comparison.csv` | fund=GLD, model=const_normal | `loglik` |  |
| `model_comparison.GLD.const_normal.aic` | 17298.3 | `model_comparison.csv` | fund=GLD, model=const_normal | `aic` |  |
| `model_comparison.GLD.const_normal.bic` | 17311.5 | `model_comparison.csv` | fund=GLD, model=const_normal | `bic` |  |
| `model_comparison.XLK.gjr_t.loglik` | -11708.5 | `model_comparison.csv` | fund=XLK, model=gjr_t | `loglik` |  |
| `model_comparison.XLK.gjr_t.aic` | 23428.9 | `model_comparison.csv` | fund=XLK, model=gjr_t | `aic` |  |
| `model_comparison.XLK.gjr_t.bic` | 23470.1 | `model_comparison.csv` | fund=XLK, model=gjr_t | `bic` |  |
| `model_comparison.XLK.garch_t.loglik` | -11773.1 | `model_comparison.csv` | fund=XLK, model=garch_t | `loglik` |  |
| `model_comparison.XLK.garch_t.aic` | 23556.3 | `model_comparison.csv` | fund=XLK, model=garch_t | `aic` |  |
| `model_comparison.XLK.garch_t.bic` | 23590.5 | `model_comparison.csv` | fund=XLK, model=garch_t | `bic` |  |
| `model_comparison.XLK.gjr_normal.loglik` | -11810.3 | `model_comparison.csv` | fund=XLK, model=gjr_normal | `loglik` |  |
| `model_comparison.XLK.gjr_normal.aic` | 23630.6 | `model_comparison.csv` | fund=XLK, model=gjr_normal | `aic` |  |
| `model_comparison.XLK.gjr_normal.bic` | 23664.9 | `model_comparison.csv` | fund=XLK, model=gjr_normal | `bic` |  |
| `model_comparison.XLK.const_normal.loglik` | -13442.9 | `model_comparison.csv` | fund=XLK, model=const_normal | `loglik` |  |
| `model_comparison.XLK.const_normal.aic` | 26889.7 | `model_comparison.csv` | fund=XLK, model=const_normal | `aic` |  |
| `model_comparison.XLK.const_normal.bic` | 26903.4 | `model_comparison.csv` | fund=XLK, model=const_normal | `bic` |  |
| `model.corr_normal_scores.VTI_GLD.GLD` | 0.090 | `resid_corr.csv` | kind=normal scores, fund=VTI | `GLD` |  |
| `model.corr_normal_scores.VTI_XLK.XLK` | 0.873 | `resid_corr.csv` | kind=normal scores, fund=VTI | `XLK` |  |
| `model.corr_normal_scores.GLD_XLK.XLK` | 0.053 | `resid_corr.csv` | kind=normal scores, fund=GLD | `XLK` |  |

## Hedge results on the test seed (Phase 8)

| Key | Value | File | Row | Column | Note |
|---|---|---|---|---|---|
| `results.VTI.unhedged.E_C` | 0.000 | `results_VTI.csv` | strategy=unhedged | `E_C` |  |
| `results.VTI.unhedged.SD_W` | 6.05 | `results_VTI.csv` | strategy=unhedged | `SD_W` |  |
| `results.VTI.unhedged.E_W` | 1.47 | `results_VTI.csv` | strategy=unhedged | `E_W` |  |
| `results.VTI.unhedged.L` | 2.187 | `results_VTI.csv` | strategy=unhedged | `L` |  |
| `results.VTI.unhedged.P_star` | 5.39 | `results_VTI.csv` | strategy=unhedged | `P_star` |  |
| `results.VTI.unhedged.se_P_star` | 0.081 | `results_VTI.csv` | strategy=unhedged | `se_P_star` |  |
| `results.VTI.delta_k1.E_C` | 1.201 | `results_VTI.csv` | strategy=delta_k1 | `E_C` |  |
| `results.VTI.delta_k1.SD_W` | 2.31 | `results_VTI.csv` | strategy=delta_k1 | `SD_W` |  |
| `results.VTI.delta_k1.E_W` | 0.33 | `results_VTI.csv` | strategy=delta_k1 | `E_W` |  |
| `results.VTI.delta_k1.L` | 0.205 | `results_VTI.csv` | strategy=delta_k1 | `L` |  |
| `results.VTI.delta_k1.P_star` | 3.40 | `results_VTI.csv` | strategy=delta_k1 | `P_star` |  |
| `results.VTI.delta_k1.se_P_star` | 0.013 | `results_VTI.csv` | strategy=delta_k1 | `se_P_star` |  |
| `results.VTI.delta_k3.E_C` | 0.776 | `results_VTI.csv` | strategy=delta_k3 | `E_C` |  |
| `results.VTI.delta_k3.SD_W` | 2.26 | `results_VTI.csv` | strategy=delta_k3 | `SD_W` |  |
| `results.VTI.delta_k3.E_W` | 0.74 | `results_VTI.csv` | strategy=delta_k3 | `E_W` |  |
| `results.VTI.delta_k3.L` | -0.233 | `results_VTI.csv` | strategy=delta_k3 | `L` |  |
| `results.VTI.delta_k3.P_star` | 2.97 | `results_VTI.csv` | strategy=delta_k3 | `P_star` |  |
| `results.VTI.delta_k3.se_P_star` | 0.014 | `results_VTI.csv` | strategy=delta_k3 | `se_P_star` |  |
| `results.VTI.delta_k5.E_C` | 0.636 | `results_VTI.csv` | strategy=delta_k5 | `E_C` |  |
| `results.VTI.delta_k5.SD_W` | 2.32 | `results_VTI.csv` | strategy=delta_k5 | `SD_W` |  |
| `results.VTI.delta_k5.E_W` | 0.88 | `results_VTI.csv` | strategy=delta_k5 | `E_W` |  |
| `results.VTI.delta_k5.L` | -0.344 | `results_VTI.csv` | strategy=delta_k5 | `L` |  |
| `results.VTI.delta_k5.P_star` | 2.86 | `results_VTI.csv` | strategy=delta_k5 | `P_star` |  |
| `results.VTI.delta_k5.se_P_star` | 0.014 | `results_VTI.csv` | strategy=delta_k5 | `se_P_star` |  |
| `results.VTI.ww_m0.75.E_C` | 0.338 | `results_VTI.csv` | strategy=ww_m0.75 | `E_C` |  |
| `results.VTI.ww_m0.75.SD_W` | 2.33 | `results_VTI.csv` | strategy=ww_m0.75 | `SD_W` |  |
| `results.VTI.ww_m0.75.E_W` | 1.18 | `results_VTI.csv` | strategy=ww_m0.75 | `E_W` |  |
| `results.VTI.ww_m0.75.L` | -0.634 | `results_VTI.csv` | strategy=ww_m0.75 | `L` |  |
| `results.VTI.ww_m0.75.P_star` | 2.57 | `results_VTI.csv` | strategy=ww_m0.75 | `P_star` |  |
| `results.VTI.ww_m0.75.se_P_star` | 0.014 | `results_VTI.csv` | strategy=ww_m0.75 | `se_P_star` |  |
| `results.VTI.ntb_network.E_C` | 0.318 | `results_VTI.csv` | strategy=ntb_network | `E_C` |  |
| `results.VTI.ntb_network.SD_W` | 2.13 | `results_VTI.csv` | strategy=ntb_network | `SD_W` |  |
| `results.VTI.ntb_network.E_W` | 1.20 | `results_VTI.csv` | strategy=ntb_network | `E_W` |  |
| `results.VTI.ntb_network.L` | -0.748 | `results_VTI.csv` | strategy=ntb_network | `L` |  |
| `results.VTI.ntb_network.P_star` | 2.45 | `results_VTI.csv` | strategy=ntb_network | `P_star` |  |
| `results.VTI.ntb_network.se_P_star` | 0.011 | `results_VTI.csv` | strategy=ntb_network | `se_P_star` |  |
| `results.VTI.P_knock_out` | 0.479 | `results_VTI.csv` | strategy=unhedged | `P_knock_out` | same for every strategy (hedge-independent paths) |
| `results.VTI.P_early_exercise` | 0.119 | `results_VTI.csv` | strategy=unhedged | `P_early_exercise` | same for every strategy (hedge-independent paths) |
| `results.VTI.P_exercised_at_N` | 0.013 | `results_VTI.csv` | strategy=unhedged | `P_exercised_at_N` | same for every strategy (hedge-independent paths) |
| `results.VTI.P_expired_OTM` | 0.388 | `results_VTI.csv` | strategy=unhedged | `P_expired_OTM` | same for every strategy (hedge-independent paths) |
| `results.VTI.mean_tau` | 170 | `results_VTI.csv` | strategy=unhedged | `mean_tau` | same for every strategy (hedge-independent paths) |
| `paired.VTI.ntb_network_vs_ww_m0.75.L_a_minus_L_b` | -0.114 | `paired_diffs_VTI.csv` | strategy_a=ntb_network, strategy_b=ww_m0.75 | `L_a_minus_L_b` |  |
| `paired.VTI.ntb_network_vs_ww_m0.75.se_paired` | 0.005 | `paired_diffs_VTI.csv` | strategy_a=ntb_network, strategy_b=ww_m0.75 | `se_paired` |  |
| `paired.VTI.ntb_network_vs_ww_m0.75.z` | -20.9 | `paired_diffs_VTI.csv` | strategy_a=ntb_network, strategy_b=ww_m0.75 | `z` |  |
| `paired.VTI.ntb_network_vs_delta_k1.L_a_minus_L_b` | -0.953 | `paired_diffs_VTI.csv` | strategy_a=ntb_network, strategy_b=delta_k1 | `L_a_minus_L_b` |  |
| `paired.VTI.ntb_network_vs_delta_k1.se_paired` | 0.007 | `paired_diffs_VTI.csv` | strategy_a=ntb_network, strategy_b=delta_k1 | `se_paired` |  |
| `paired.VTI.ntb_network_vs_delta_k1.z` | -128.7 | `paired_diffs_VTI.csv` | strategy_a=ntb_network, strategy_b=delta_k1 | `z` |  |
| `results.GLD.unhedged.E_C` | 0.000 | `results_GLD.csv` | strategy=unhedged | `E_C` |  |
| `results.GLD.unhedged.SD_W` | 4.52 | `results_GLD.csv` | strategy=unhedged | `SD_W` |  |
| `results.GLD.unhedged.E_W` | 1.31 | `results_GLD.csv` | strategy=unhedged | `E_W` |  |
| `results.GLD.unhedged.L` | 0.735 | `results_GLD.csv` | strategy=unhedged | `L` |  |
| `results.GLD.unhedged.P_star` | 3.77 | `results_GLD.csv` | strategy=unhedged | `P_star` |  |
| `results.GLD.unhedged.se_P_star` | 0.039 | `results_GLD.csv` | strategy=unhedged | `se_P_star` |  |
| `results.GLD.delta_k1.E_C` | 1.259 | `results_GLD.csv` | strategy=delta_k1 | `E_C` |  |
| `results.GLD.delta_k1.SD_W` | 1.85 | `results_GLD.csv` | strategy=delta_k1 | `SD_W` |  |
| `results.GLD.delta_k1.E_W` | 0.09 | `results_GLD.csv` | strategy=delta_k1 | `E_W` |  |
| `results.GLD.delta_k1.L` | 0.249 | `results_GLD.csv` | strategy=delta_k1 | `L` |  |
| `results.GLD.delta_k1.P_star` | 3.29 | `results_GLD.csv` | strategy=delta_k1 | `P_star` |  |
| `results.GLD.delta_k1.se_P_star` | 0.009 | `results_GLD.csv` | strategy=delta_k1 | `se_P_star` |  |
| `results.GLD.delta_k3.E_C` | 0.834 | `results_GLD.csv` | strategy=delta_k3 | `E_C` |  |
| `results.GLD.delta_k3.SD_W` | 1.83 | `results_GLD.csv` | strategy=delta_k3 | `SD_W` |  |
| `results.GLD.delta_k3.E_W` | 0.51 | `results_GLD.csv` | strategy=delta_k3 | `E_W` |  |
| `results.GLD.delta_k3.L` | -0.178 | `results_GLD.csv` | strategy=delta_k3 | `L` |  |
| `results.GLD.delta_k3.P_star` | 2.86 | `results_GLD.csv` | strategy=delta_k3 | `P_star` |  |
| `results.GLD.delta_k3.se_P_star` | 0.009 | `results_GLD.csv` | strategy=delta_k3 | `se_P_star` |  |
| `results.GLD.delta_k5.E_C` | 0.697 | `results_GLD.csv` | strategy=delta_k5 | `E_C` |  |
| `results.GLD.delta_k5.SD_W` | 1.87 | `results_GLD.csv` | strategy=delta_k5 | `SD_W` |  |
| `results.GLD.delta_k5.E_W` | 0.65 | `results_GLD.csv` | strategy=delta_k5 | `E_W` |  |
| `results.GLD.delta_k5.L` | -0.294 | `results_GLD.csv` | strategy=delta_k5 | `L` |  |
| `results.GLD.delta_k5.P_star` | 2.75 | `results_GLD.csv` | strategy=delta_k5 | `P_star` |  |
| `results.GLD.delta_k5.se_P_star` | 0.009 | `results_GLD.csv` | strategy=delta_k5 | `se_P_star` |  |
| `results.GLD.ww_m1.E_C` | 0.322 | `results_GLD.csv` | strategy=ww_m1 | `E_C` |  |
| `results.GLD.ww_m1.SD_W` | 2.04 | `results_GLD.csv` | strategy=ww_m1 | `SD_W` |  |
| `results.GLD.ww_m1.E_W` | 1.01 | `results_GLD.csv` | strategy=ww_m1 | `E_W` |  |
| `results.GLD.ww_m1.L` | -0.594 | `results_GLD.csv` | strategy=ww_m1 | `L` |  |
| `results.GLD.ww_m1.P_star` | 2.45 | `results_GLD.csv` | strategy=ww_m1 | `P_star` |  |
| `results.GLD.ww_m1.se_P_star` | 0.009 | `results_GLD.csv` | strategy=ww_m1 | `se_P_star` |  |
| `results.GLD.ntb_network.E_C` | 0.259 | `results_GLD.csv` | strategy=ntb_network | `E_C` |  |
| `results.GLD.ntb_network.SD_W` | 2.07 | `results_GLD.csv` | strategy=ntb_network | `SD_W` |  |
| `results.GLD.ntb_network.E_W` | 1.07 | `results_GLD.csv` | strategy=ntb_network | `E_W` |  |
| `results.GLD.ntb_network.L` | -0.643 | `results_GLD.csv` | strategy=ntb_network | `L` |  |
| `results.GLD.ntb_network.P_star` | 2.40 | `results_GLD.csv` | strategy=ntb_network | `P_star` |  |
| `results.GLD.ntb_network.se_P_star` | 0.010 | `results_GLD.csv` | strategy=ntb_network | `se_P_star` |  |
| `results.GLD.P_knock_out` | 0.514 | `results_GLD.csv` | strategy=unhedged | `P_knock_out` | same for every strategy (hedge-independent paths) |
| `results.GLD.P_early_exercise` | 0.168 | `results_GLD.csv` | strategy=unhedged | `P_early_exercise` | same for every strategy (hedge-independent paths) |
| `results.GLD.P_exercised_at_N` | 0.018 | `results_GLD.csv` | strategy=unhedged | `P_exercised_at_N` | same for every strategy (hedge-independent paths) |
| `results.GLD.P_expired_OTM` | 0.300 | `results_GLD.csv` | strategy=unhedged | `P_expired_OTM` | same for every strategy (hedge-independent paths) |
| `results.GLD.mean_tau` | 158 | `results_GLD.csv` | strategy=unhedged | `mean_tau` | same for every strategy (hedge-independent paths) |
| `paired.GLD.ntb_network_vs_ww_m1.L_a_minus_L_b` | -0.048 | `paired_diffs_GLD.csv` | strategy_a=ntb_network, strategy_b=ww_m1 | `L_a_minus_L_b` |  |
| `paired.GLD.ntb_network_vs_ww_m1.se_paired` | 0.003 | `paired_diffs_GLD.csv` | strategy_a=ntb_network, strategy_b=ww_m1 | `se_paired` |  |
| `paired.GLD.ntb_network_vs_ww_m1.z` | -14.5 | `paired_diffs_GLD.csv` | strategy_a=ntb_network, strategy_b=ww_m1 | `z` |  |
| `paired.GLD.ntb_network_vs_delta_k1.L_a_minus_L_b` | -0.891 | `paired_diffs_GLD.csv` | strategy_a=ntb_network, strategy_b=delta_k1 | `L_a_minus_L_b` |  |
| `paired.GLD.ntb_network_vs_delta_k1.se_paired` | 0.006 | `paired_diffs_GLD.csv` | strategy_a=ntb_network, strategy_b=delta_k1 | `se_paired` |  |
| `paired.GLD.ntb_network_vs_delta_k1.z` | -150.0 | `paired_diffs_GLD.csv` | strategy_a=ntb_network, strategy_b=delta_k1 | `z` |  |
| `results.XLK.unhedged.E_C` | 0.000 | `results_XLK.csv` | strategy=unhedged | `E_C` |  |
| `results.XLK.unhedged.SD_W` | 11.48 | `results_XLK.csv` | strategy=unhedged | `SD_W` |  |
| `results.XLK.unhedged.E_W` | 1.79 | `results_XLK.csv` | strategy=unhedged | `E_W` |  |
| `results.XLK.unhedged.L` | 11.401 | `results_XLK.csv` | strategy=unhedged | `L` |  |
| `results.XLK.unhedged.P_star` | 17.83 | `results_XLK.csv` | strategy=unhedged | `P_star` |  |
| `results.XLK.unhedged.se_P_star` | 0.173 | `results_XLK.csv` | strategy=unhedged | `se_P_star` |  |
| `results.XLK.delta_k1.E_C` | 1.452 | `results_XLK.csv` | strategy=delta_k1 | `E_C` |  |
| `results.XLK.delta_k1.SD_W` | 3.57 | `results_XLK.csv` | strategy=delta_k1 | `SD_W` |  |
| `results.XLK.delta_k1.E_W` | 0.36 | `results_XLK.csv` | strategy=delta_k1 | `E_W` |  |
| `results.XLK.delta_k1.L` | 0.917 | `results_XLK.csv` | strategy=delta_k1 | `L` |  |
| `results.XLK.delta_k1.P_star` | 7.35 | `results_XLK.csv` | strategy=delta_k1 | `P_star` |  |
| `results.XLK.delta_k1.se_P_star` | 0.020 | `results_XLK.csv` | strategy=delta_k1 | `se_P_star` |  |
| `results.XLK.delta_k3.E_C` | 0.985 | `results_XLK.csv` | strategy=delta_k3 | `E_C` |  |
| `results.XLK.delta_k3.SD_W` | 3.66 | `results_XLK.csv` | strategy=delta_k3 | `SD_W` |  |
| `results.XLK.delta_k3.E_W` | 0.82 | `results_XLK.csv` | strategy=delta_k3 | `E_W` |  |
| `results.XLK.delta_k3.L` | 0.518 | `results_XLK.csv` | strategy=delta_k3 | `L` |  |
| `results.XLK.delta_k3.P_star` | 6.95 | `results_XLK.csv` | strategy=delta_k3 | `P_star` |  |
| `results.XLK.delta_k3.se_P_star` | 0.020 | `results_XLK.csv` | strategy=delta_k3 | `se_P_star` |  |
| `results.XLK.delta_k5.E_C` | 0.831 | `results_XLK.csv` | strategy=delta_k5 | `E_C` |  |
| `results.XLK.delta_k5.SD_W` | 3.77 | `results_XLK.csv` | strategy=delta_k5 | `SD_W` |  |
| `results.XLK.delta_k5.E_W` | 0.97 | `results_XLK.csv` | strategy=delta_k5 | `E_W` |  |
| `results.XLK.delta_k5.L` | 0.453 | `results_XLK.csv` | strategy=delta_k5 | `L` |  |
| `results.XLK.delta_k5.P_star` | 6.88 | `results_XLK.csv` | strategy=delta_k5 | `P_star` |  |
| `results.XLK.delta_k5.se_P_star` | 0.022 | `results_XLK.csv` | strategy=delta_k5 | `se_P_star` |  |
| `results.XLK.ww_m0.75.E_C` | 0.575 | `results_XLK.csv` | strategy=ww_m0.75 | `E_C` |  |
| `results.XLK.ww_m0.75.SD_W` | 3.81 | `results_XLK.csv` | strategy=ww_m0.75 | `SD_W` |  |
| `results.XLK.ww_m0.75.E_W` | 1.23 | `results_XLK.csv` | strategy=ww_m0.75 | `E_W` |  |
| `results.XLK.ww_m0.75.L` | 0.225 | `results_XLK.csv` | strategy=ww_m0.75 | `L` |  |
| `results.XLK.ww_m0.75.P_star` | 6.65 | `results_XLK.csv` | strategy=ww_m0.75 | `P_star` |  |
| `results.XLK.ww_m0.75.se_P_star` | 0.021 | `results_XLK.csv` | strategy=ww_m0.75 | `se_P_star` |  |
| `results.XLK.ntb_network.E_C` | 0.553 | `results_XLK.csv` | strategy=ntb_network | `E_C` |  |
| `results.XLK.ntb_network.SD_W` | 3.61 | `results_XLK.csv` | strategy=ntb_network | `SD_W` |  |
| `results.XLK.ntb_network.E_W` | 1.25 | `results_XLK.csv` | strategy=ntb_network | `E_W` |  |
| `results.XLK.ntb_network.L` | 0.052 | `results_XLK.csv` | strategy=ntb_network | `L` |  |
| `results.XLK.ntb_network.P_star` | 6.48 | `results_XLK.csv` | strategy=ntb_network | `P_star` |  |
| `results.XLK.ntb_network.se_P_star` | 0.018 | `results_XLK.csv` | strategy=ntb_network | `se_P_star` |  |
| `results.XLK.P_knock_out` | 0.513 | `results_XLK.csv` | strategy=unhedged | `P_knock_out` | same for every strategy (hedge-independent paths) |
| `results.XLK.P_early_exercise` | 0.203 | `results_XLK.csv` | strategy=unhedged | `P_early_exercise` | same for every strategy (hedge-independent paths) |
| `results.XLK.P_exercised_at_N` | 0.017 | `results_XLK.csv` | strategy=unhedged | `P_exercised_at_N` | same for every strategy (hedge-independent paths) |
| `results.XLK.P_expired_OTM` | 0.266 | `results_XLK.csv` | strategy=unhedged | `P_expired_OTM` | same for every strategy (hedge-independent paths) |
| `results.XLK.mean_tau` | 144 | `results_XLK.csv` | strategy=unhedged | `mean_tau` | same for every strategy (hedge-independent paths) |
| `paired.XLK.ntb_network_vs_ww_m0.75.L_a_minus_L_b` | -0.172 | `paired_diffs_XLK.csv` | strategy_a=ntb_network, strategy_b=ww_m0.75 | `L_a_minus_L_b` |  |
| `paired.XLK.ntb_network_vs_ww_m0.75.se_paired` | 0.007 | `paired_diffs_XLK.csv` | strategy_a=ntb_network, strategy_b=ww_m0.75 | `se_paired` |  |
| `paired.XLK.ntb_network_vs_ww_m0.75.z` | -23.6 | `paired_diffs_XLK.csv` | strategy_a=ntb_network, strategy_b=ww_m0.75 | `z` |  |
| `paired.XLK.ntb_network_vs_delta_k1.L_a_minus_L_b` | -0.865 | `paired_diffs_XLK.csv` | strategy_a=ntb_network, strategy_b=delta_k1 | `L_a_minus_L_b` |  |
| `paired.XLK.ntb_network_vs_delta_k1.se_paired` | 0.010 | `paired_diffs_XLK.csv` | strategy_a=ntb_network, strategy_b=delta_k1 | `se_paired` |  |
| `paired.XLK.ntb_network_vs_delta_k1.z` | -85.1 | `paired_diffs_XLK.csv` | strategy_a=ntb_network, strategy_b=delta_k1 | `z` |  |

## Robustness and loss attribution (Phase 9)

| Key | Value | File | Row | Column | Note |
|---|---|---|---|---|---|
| `robust.VTI.reference.Phase_8_(test_seed).P_star_chosen` | 2.45 | `robustness_VTI.csv` | world=Phase 8 (test seed) | `P_star_chosen` |  |
| `robust.VTI.reference.Phase_8_(test_seed).se_P_star_chosen` | 0.011 | `robustness_VTI.csv` | world=Phase 8 (test seed) | `se_P_star_chosen` |  |
| `robust.VTI.reference.Phase_8_(test_seed).L_net_minus_L_ww` | -0.114 | `robustness_VTI.csv` | world=Phase 8 (test seed) | `L_net_minus_L_ww` |  |
| `robust.VTI.base.base_(GJR-t,_desk_filter).P_star_chosen` | 2.44 | `robustness_VTI.csv` | world=base (GJR-t, desk filter) | `P_star_chosen` |  |
| `robust.VTI.base.base_(GJR-t,_desk_filter).se_P_star_chosen` | 0.011 | `robustness_VTI.csv` | world=base (GJR-t, desk filter) | `se_P_star_chosen` |  |
| `robust.VTI.base.base_(GJR-t,_desk_filter).change_chosen` | +0.00 | `robustness_VTI.csv` | world=base (GJR-t, desk filter) | `change_chosen` |  |
| `robust.VTI.base.base_(GJR-t,_desk_filter).L_net_minus_L_ww` | -0.109 | `robustness_VTI.csv` | world=base (GJR-t, desk filter) | `L_net_minus_L_ww` |  |
| `robust.VTI.exercise.never_early.P_star_chosen` | 2.33 | `robustness_VTI.csv` | world=never early | `P_star_chosen` |  |
| `robust.VTI.exercise.never_early.se_P_star_chosen` | 0.010 | `robustness_VTI.csv` | world=never early | `se_P_star_chosen` |  |
| `robust.VTI.exercise.never_early.change_chosen` | -0.11 | `robustness_VTI.csv` | world=never early | `change_chosen` |  |
| `robust.VTI.exercise.never_early.L_net_minus_L_ww` | -0.084 | `robustness_VTI.csv` | world=never early | `L_net_minus_L_ww` |  |
| `robust.VTI.exercise.exercise_at_I_<=_80.P_star_chosen` | 1.65 | `robustness_VTI.csv` | world=exercise at I <= 80 | `P_star_chosen` |  |
| `robust.VTI.exercise.exercise_at_I_<=_80.se_P_star_chosen` | 0.005 | `robustness_VTI.csv` | world=exercise at I <= 80 | `se_P_star_chosen` |  |
| `robust.VTI.exercise.exercise_at_I_<=_80.change_chosen` | -0.79 | `robustness_VTI.csv` | world=exercise at I <= 80 | `change_chosen` |  |
| `robust.VTI.exercise.exercise_at_I_<=_80.L_net_minus_L_ww` | +0.038 | `robustness_VTI.csv` | world=exercise at I <= 80 | `L_net_minus_L_ww` |  |
| `robust.VTI.exercise.boundary_at_-25%_vol.P_star_chosen` | 2.44 | `robustness_VTI.csv` | world=boundary at -25% vol | `P_star_chosen` |  |
| `robust.VTI.exercise.boundary_at_-25%_vol.se_P_star_chosen` | 0.011 | `robustness_VTI.csv` | world=boundary at -25% vol | `se_P_star_chosen` |  |
| `robust.VTI.exercise.boundary_at_-25%_vol.change_chosen` | -0.00 | `robustness_VTI.csv` | world=boundary at -25% vol | `change_chosen` |  |
| `robust.VTI.exercise.boundary_at_-25%_vol.L_net_minus_L_ww` | -0.098 | `robustness_VTI.csv` | world=boundary at -25% vol | `L_net_minus_L_ww` |  |
| `robust.VTI.exercise.boundary_at_+25%_vol.P_star_chosen` | 2.43 | `robustness_VTI.csv` | world=boundary at +25% vol | `P_star_chosen` |  |
| `robust.VTI.exercise.boundary_at_+25%_vol.se_P_star_chosen` | 0.011 | `robustness_VTI.csv` | world=boundary at +25% vol | `se_P_star_chosen` |  |
| `robust.VTI.exercise.boundary_at_+25%_vol.change_chosen` | -0.02 | `robustness_VTI.csv` | world=boundary at +25% vol | `change_chosen` |  |
| `robust.VTI.exercise.boundary_at_+25%_vol.L_net_minus_L_ww` | -0.111 | `robustness_VTI.csv` | world=boundary at +25% vol | `L_net_minus_L_ww` |  |
| `robust.VTI.precision.50,000_paths.P_star_chosen` | 2.43 | `robustness_VTI.csv` | world=50,000 paths | `P_star_chosen` |  |
| `robust.VTI.precision.50,000_paths.se_P_star_chosen` | 0.015 | `robustness_VTI.csv` | world=50,000 paths | `se_P_star_chosen` |  |
| `robust.VTI.precision.50,000_paths.change_chosen` | -0.01 | `robustness_VTI.csv` | world=50,000 paths | `change_chosen` |  |
| `robust.VTI.precision.50,000_paths.L_net_minus_L_ww` | -0.113 | `robustness_VTI.csv` | world=50,000 paths | `L_net_minus_L_ww` |  |
| `robust.VTI.precision.200,000_paths.P_star_chosen` | 2.43 | `robustness_VTI.csv` | world=200,000 paths | `P_star_chosen` |  |
| `robust.VTI.precision.200,000_paths.se_P_star_chosen` | 0.008 | `robustness_VTI.csv` | world=200,000 paths | `se_P_star_chosen` |  |
| `robust.VTI.precision.200,000_paths.change_chosen` | -0.01 | `robustness_VTI.csv` | world=200,000 paths | `change_chosen` |  |
| `robust.VTI.precision.200,000_paths.L_net_minus_L_ww` | -0.103 | `robustness_VTI.csv` | world=200,000 paths | `L_net_minus_L_ww` |  |
| `robust.VTI.precision.pricer_grid_1000_nodes_in_ln_I.P_star_chosen` | 2.44 | `robustness_VTI.csv` | world=pricer grid 1000 nodes in ln I | `P_star_chosen` |  |
| `robust.VTI.precision.pricer_grid_1000_nodes_in_ln_I.se_P_star_chosen` | 0.011 | `robustness_VTI.csv` | world=pricer grid 1000 nodes in ln I | `se_P_star_chosen` |  |
| `robust.VTI.precision.pricer_grid_1000_nodes_in_ln_I.change_chosen` | +0.00 | `robustness_VTI.csv` | world=pricer grid 1000 nodes in ln I | `change_chosen` |  |
| `robust.VTI.precision.pricer_grid_1000_nodes_in_ln_I.L_net_minus_L_ww` | -0.109 | `robustness_VTI.csv` | world=pricer grid 1000 nodes in ln I | `L_net_minus_L_ww` |  |
| `robust.VTI.precision.pricer_60_vol_levels.P_star_chosen` | 2.44 | `robustness_VTI.csv` | world=pricer 60 vol levels | `P_star_chosen` |  |
| `robust.VTI.precision.pricer_60_vol_levels.se_P_star_chosen` | 0.011 | `robustness_VTI.csv` | world=pricer 60 vol levels | `se_P_star_chosen` |  |
| `robust.VTI.precision.pricer_60_vol_levels.change_chosen` | +0.00 | `robustness_VTI.csv` | world=pricer 60 vol levels | `change_chosen` |  |
| `robust.VTI.precision.pricer_60_vol_levels.L_net_minus_L_ww` | -0.109 | `robustness_VTI.csv` | world=pricer 60 vol levels | `L_net_minus_L_ww` |  |
| `robust.VTI.vol_stress.vol_x_0.75.P_star_chosen` | 1.48 | `robustness_VTI.csv` | world=vol x 0.75 | `P_star_chosen` |  |
| `robust.VTI.vol_stress.vol_x_0.75.se_P_star_chosen` | 0.008 | `robustness_VTI.csv` | world=vol x 0.75 | `se_P_star_chosen` |  |
| `robust.VTI.vol_stress.vol_x_0.75.change_chosen` | -0.96 | `robustness_VTI.csv` | world=vol x 0.75 | `change_chosen` |  |
| `robust.VTI.vol_stress.vol_x_0.75.L_net_minus_L_ww` | -0.035 | `robustness_VTI.csv` | world=vol x 0.75 | `L_net_minus_L_ww` |  |
| `robust.VTI.vol_stress.vol_x_1.25.P_star_chosen` | 3.44 | `robustness_VTI.csv` | world=vol x 1.25 | `P_star_chosen` |  |
| `robust.VTI.vol_stress.vol_x_1.25.se_P_star_chosen` | 0.013 | `robustness_VTI.csv` | world=vol x 1.25 | `se_P_star_chosen` |  |
| `robust.VTI.vol_stress.vol_x_1.25.change_chosen` | +1.00 | `robustness_VTI.csv` | world=vol x 1.25 | `change_chosen` |  |
| `robust.VTI.vol_stress.vol_x_1.25.L_net_minus_L_ww` | -0.183 | `robustness_VTI.csv` | world=vol x 1.25 | `L_net_minus_L_ww` |  |
| `robust.VTI.shocks.FHS_(bootstrapped_residuals).P_star_chosen` | 3.68 | `robustness_VTI.csv` | world=FHS (bootstrapped residuals) | `P_star_chosen` |  |
| `robust.VTI.shocks.FHS_(bootstrapped_residuals).se_P_star_chosen` | 0.019 | `robustness_VTI.csv` | world=FHS (bootstrapped residuals) | `se_P_star_chosen` |  |
| `robust.VTI.shocks.FHS_(bootstrapped_residuals).change_chosen` | +1.24 | `robustness_VTI.csv` | world=FHS (bootstrapped residuals) | `change_chosen` |  |
| `robust.VTI.shocks.FHS_(bootstrapped_residuals).L_net_minus_L_ww` | -0.257 | `robustness_VTI.csv` | world=FHS (bootstrapped residuals) | `L_net_minus_L_ww` |  |
| `robust.VTI.constant_vol.GBM_full_sample_(19%/yr).P_star_chosen` | 1.83 | `robustness_VTI.csv` | world=GBM full sample (19%/yr) | `P_star_chosen` |  |
| `robust.VTI.constant_vol.GBM_full_sample_(19%/yr).se_P_star_chosen` | 0.003 | `robustness_VTI.csv` | world=GBM full sample (19%/yr) | `se_P_star_chosen` |  |
| `robust.VTI.constant_vol.GBM_full_sample_(19%/yr).change_chosen` | -0.61 | `robustness_VTI.csv` | world=GBM full sample (19%/yr) | `change_chosen` |  |
| `robust.VTI.constant_vol.GBM_full_sample_(19%/yr).L_net_minus_L_ww` | -0.035 | `robustness_VTI.csv` | world=GBM full sample (19%/yr) | `L_net_minus_L_ww` |  |
| `robust.VTI.constant_vol.GBM_1y_(14%/yr).P_star_chosen` | 0.87 | `robustness_VTI.csv` | world=GBM 1y (14%/yr) | `P_star_chosen` |  |
| `robust.VTI.constant_vol.GBM_1y_(14%/yr).se_P_star_chosen` | 0.003 | `robustness_VTI.csv` | world=GBM 1y (14%/yr) | `se_P_star_chosen` |  |
| `robust.VTI.constant_vol.GBM_1y_(14%/yr).change_chosen` | -1.57 | `robustness_VTI.csv` | world=GBM 1y (14%/yr) | `change_chosen` |  |
| `robust.VTI.constant_vol.GBM_1y_(14%/yr).L_net_minus_L_ww` | +0.049 | `robustness_VTI.csv` | world=GBM 1y (14%/yr) | `L_net_minus_L_ww` |  |
| `robust.VTI.window.GJR_refit_last_5y.P_star_chosen` | 2.23 | `robustness_VTI.csv` | world=GJR refit last 5y | `P_star_chosen` |  |
| `robust.VTI.window.GJR_refit_last_5y.se_P_star_chosen` | 0.008 | `robustness_VTI.csv` | world=GJR refit last 5y | `se_P_star_chosen` |  |
| `robust.VTI.window.GJR_refit_last_5y.change_chosen` | -0.21 | `robustness_VTI.csv` | world=GJR refit last 5y | `change_chosen` |  |
| `robust.VTI.window.GJR_refit_last_5y.L_net_minus_L_ww` | -0.075 | `robustness_VTI.csv` | world=GJR refit last 5y | `L_net_minus_L_ww` |  |
| `robust.VTI.window.GJR_refit_last_10y.P_star_chosen` | 2.38 | `robustness_VTI.csv` | world=GJR refit last 10y | `P_star_chosen` |  |
| `robust.VTI.window.GJR_refit_last_10y.se_P_star_chosen` | 0.012 | `robustness_VTI.csv` | world=GJR refit last 10y | `se_P_star_chosen` |  |
| `robust.VTI.window.GJR_refit_last_10y.change_chosen` | -0.06 | `robustness_VTI.csv` | world=GJR refit last 10y | `change_chosen` |  |
| `robust.VTI.window.GJR_refit_last_10y.L_net_minus_L_ww` | -0.092 | `robustness_VTI.csv` | world=GJR refit last 10y | `L_net_minus_L_ww` |  |
| `attrib.VTI.knock-out.share` | 0.48 | `attribution_VTI.csv` | section=by_exit, item=knock-out | `share` |  |
| `attrib.VTI.knock-out.share_of_var` | 0.23 | `attribution_VTI.csv` | section=by_exit, item=knock-out | `share_of_var` |  |
| `attrib.VTI.knock-out.share_of_worst` | 0.26 | `attribution_VTI.csv` | section=by_exit, item=knock-out | `share_of_worst` |  |
| `attrib.VTI.early_exercise.share` | 0.12 | `attribution_VTI.csv` | section=by_exit, item=early exercise | `share` |  |
| `attrib.VTI.early_exercise.share_of_var` | 0.43 | `attribution_VTI.csv` | section=by_exit, item=early exercise | `share_of_var` |  |
| `attrib.VTI.early_exercise.share_of_worst` | 0.66 | `attribution_VTI.csv` | section=by_exit, item=early exercise | `share_of_worst` |  |
| `attrib.VTI.exercised_at_N.share` | 0.01 | `attribution_VTI.csv` | section=by_exit, item=exercised at N | `share` |  |
| `attrib.VTI.exercised_at_N.share_of_var` | 0.02 | `attribution_VTI.csv` | section=by_exit, item=exercised at N | `share_of_var` |  |
| `attrib.VTI.exercised_at_N.share_of_worst` | 0.01 | `attribution_VTI.csv` | section=by_exit, item=exercised at N | `share_of_worst` |  |
| `attrib.VTI.expired_OTM.share` | 0.39 | `attribution_VTI.csv` | section=by_exit, item=expired OTM | `share` |  |
| `attrib.VTI.expired_OTM.share_of_var` | 0.31 | `attribution_VTI.csv` | section=by_exit, item=expired OTM | `share_of_var` |  |
| `attrib.VTI.expired_OTM.share_of_worst` | 0.07 | `attribution_VTI.csv` | section=by_exit, item=expired OTM | `share_of_worst` |  |
| `attrib.VTI.corr_G_payoff` | 0.94 | `attribution_VTI.csv` | section=variance_decomposition, item=corr(G, D payoff) | `value` |  |
| `attrib.VTI.fall[pct 0-50].p_worst_1pct` | 0.000 | `attribution_VTI.csv` | section=by_largest_fall, item=pct 0-50: fall -15.0%-3.3% | `p_worst_1pct` |  |
| `attrib.VTI.fall[pct 50-90].p_worst_1pct` | 0.000 | `attribution_VTI.csv` | section=by_largest_fall, item=pct 50-90: fall 3.3%-6.6% | `p_worst_1pct` |  |
| `attrib.VTI.fall[pct 90-99].p_worst_1pct` | 0.047 | `attribution_VTI.csv` | section=by_largest_fall, item=pct 90-99: fall 6.6%-14.3% | `p_worst_1pct` |  |
| `attrib.VTI.fall[pct 99-99.9].p_worst_1pct` | 0.532 | `attribution_VTI.csv` | section=by_largest_fall, item=pct 99-99.9: fall 14.3%-28.2% | `p_worst_1pct` |  |
| `attrib.VTI.fall[pct 99.9-100].p_worst_1pct` | 0.910 | `attribution_VTI.csv` | section=by_largest_fall, item=pct 99.9-100: fall 28.2%-80.1% | `p_worst_1pct` |  |
| `attrib.VTI.conclusion` | (text) | `attribution_VTI.csv` | section=conclusion | `text` | plain-words summary |
| `robust.GLD.reference.Phase_8_(test_seed).P_star_chosen` | 2.40 | `robustness_GLD.csv` | world=Phase 8 (test seed) | `P_star_chosen` |  |
| `robust.GLD.reference.Phase_8_(test_seed).se_P_star_chosen` | 0.010 | `robustness_GLD.csv` | world=Phase 8 (test seed) | `se_P_star_chosen` |  |
| `robust.GLD.reference.Phase_8_(test_seed).L_net_minus_L_ww` | -0.048 | `robustness_GLD.csv` | world=Phase 8 (test seed) | `L_net_minus_L_ww` |  |
| `robust.GLD.base.base_(GJR-t,_desk_filter).P_star_chosen` | 2.39 | `robustness_GLD.csv` | world=base (GJR-t, desk filter) | `P_star_chosen` |  |
| `robust.GLD.base.base_(GJR-t,_desk_filter).se_P_star_chosen` | 0.010 | `robustness_GLD.csv` | world=base (GJR-t, desk filter) | `se_P_star_chosen` |  |
| `robust.GLD.base.base_(GJR-t,_desk_filter).change_chosen` | +0.00 | `robustness_GLD.csv` | world=base (GJR-t, desk filter) | `change_chosen` |  |
| `robust.GLD.base.base_(GJR-t,_desk_filter).L_net_minus_L_ww` | -0.054 | `robustness_GLD.csv` | world=base (GJR-t, desk filter) | `L_net_minus_L_ww` |  |
| `robust.GLD.exercise.never_early.P_star_chosen` | 2.38 | `robustness_GLD.csv` | world=never early | `P_star_chosen` |  |
| `robust.GLD.exercise.never_early.se_P_star_chosen` | 0.011 | `robustness_GLD.csv` | world=never early | `se_P_star_chosen` |  |
| `robust.GLD.exercise.never_early.change_chosen` | -0.01 | `robustness_GLD.csv` | world=never early | `change_chosen` |  |
| `robust.GLD.exercise.never_early.L_net_minus_L_ww` | -0.030 | `robustness_GLD.csv` | world=never early | `L_net_minus_L_ww` |  |
| `robust.GLD.exercise.exercise_at_I_<=_80.P_star_chosen` | 1.66 | `robustness_GLD.csv` | world=exercise at I <= 80 | `P_star_chosen` |  |
| `robust.GLD.exercise.exercise_at_I_<=_80.se_P_star_chosen` | 0.005 | `robustness_GLD.csv` | world=exercise at I <= 80 | `se_P_star_chosen` |  |
| `robust.GLD.exercise.exercise_at_I_<=_80.change_chosen` | -0.73 | `robustness_GLD.csv` | world=exercise at I <= 80 | `change_chosen` |  |
| `robust.GLD.exercise.exercise_at_I_<=_80.L_net_minus_L_ww` | -0.090 | `robustness_GLD.csv` | world=exercise at I <= 80 | `L_net_minus_L_ww` |  |
| `robust.GLD.exercise.boundary_at_-25%_vol.P_star_chosen` | 2.29 | `robustness_GLD.csv` | world=boundary at -25% vol | `P_star_chosen` |  |
| `robust.GLD.exercise.boundary_at_-25%_vol.se_P_star_chosen` | 0.009 | `robustness_GLD.csv` | world=boundary at -25% vol | `se_P_star_chosen` |  |
| `robust.GLD.exercise.boundary_at_-25%_vol.change_chosen` | -0.10 | `robustness_GLD.csv` | world=boundary at -25% vol | `change_chosen` |  |
| `robust.GLD.exercise.boundary_at_-25%_vol.L_net_minus_L_ww` | -0.049 | `robustness_GLD.csv` | world=boundary at -25% vol | `L_net_minus_L_ww` |  |
| `robust.GLD.exercise.boundary_at_+25%_vol.P_star_chosen` | 2.41 | `robustness_GLD.csv` | world=boundary at +25% vol | `P_star_chosen` |  |
| `robust.GLD.exercise.boundary_at_+25%_vol.se_P_star_chosen` | 0.010 | `robustness_GLD.csv` | world=boundary at +25% vol | `se_P_star_chosen` |  |
| `robust.GLD.exercise.boundary_at_+25%_vol.change_chosen` | +0.02 | `robustness_GLD.csv` | world=boundary at +25% vol | `change_chosen` |  |
| `robust.GLD.exercise.boundary_at_+25%_vol.L_net_minus_L_ww` | -0.060 | `robustness_GLD.csv` | world=boundary at +25% vol | `L_net_minus_L_ww` |  |
| `robust.GLD.precision.50,000_paths.P_star_chosen` | 2.39 | `robustness_GLD.csv` | world=50,000 paths | `P_star_chosen` |  |
| `robust.GLD.precision.50,000_paths.se_P_star_chosen` | 0.014 | `robustness_GLD.csv` | world=50,000 paths | `se_P_star_chosen` |  |
| `robust.GLD.precision.50,000_paths.change_chosen` | -0.00 | `robustness_GLD.csv` | world=50,000 paths | `change_chosen` |  |
| `robust.GLD.precision.50,000_paths.L_net_minus_L_ww` | -0.053 | `robustness_GLD.csv` | world=50,000 paths | `L_net_minus_L_ww` |  |
| `robust.GLD.precision.200,000_paths.P_star_chosen` | 2.38 | `robustness_GLD.csv` | world=200,000 paths | `P_star_chosen` |  |
| `robust.GLD.precision.200,000_paths.se_P_star_chosen` | 0.007 | `robustness_GLD.csv` | world=200,000 paths | `se_P_star_chosen` |  |
| `robust.GLD.precision.200,000_paths.change_chosen` | -0.01 | `robustness_GLD.csv` | world=200,000 paths | `change_chosen` |  |
| `robust.GLD.precision.200,000_paths.L_net_minus_L_ww` | -0.055 | `robustness_GLD.csv` | world=200,000 paths | `L_net_minus_L_ww` |  |
| `robust.GLD.precision.pricer_grid_1000_nodes_in_ln_I.P_star_chosen` | 2.39 | `robustness_GLD.csv` | world=pricer grid 1000 nodes in ln I | `P_star_chosen` |  |
| `robust.GLD.precision.pricer_grid_1000_nodes_in_ln_I.se_P_star_chosen` | 0.010 | `robustness_GLD.csv` | world=pricer grid 1000 nodes in ln I | `se_P_star_chosen` |  |
| `robust.GLD.precision.pricer_grid_1000_nodes_in_ln_I.change_chosen` | +0.00 | `robustness_GLD.csv` | world=pricer grid 1000 nodes in ln I | `change_chosen` |  |
| `robust.GLD.precision.pricer_grid_1000_nodes_in_ln_I.L_net_minus_L_ww` | -0.055 | `robustness_GLD.csv` | world=pricer grid 1000 nodes in ln I | `L_net_minus_L_ww` |  |
| `robust.GLD.precision.pricer_60_vol_levels.P_star_chosen` | 2.39 | `robustness_GLD.csv` | world=pricer 60 vol levels | `P_star_chosen` |  |
| `robust.GLD.precision.pricer_60_vol_levels.se_P_star_chosen` | 0.010 | `robustness_GLD.csv` | world=pricer 60 vol levels | `se_P_star_chosen` |  |
| `robust.GLD.precision.pricer_60_vol_levels.change_chosen` | -0.00 | `robustness_GLD.csv` | world=pricer 60 vol levels | `change_chosen` |  |
| `robust.GLD.precision.pricer_60_vol_levels.L_net_minus_L_ww` | -0.053 | `robustness_GLD.csv` | world=pricer 60 vol levels | `L_net_minus_L_ww` |  |
| `robust.GLD.vol_stress.vol_x_0.75.P_star_chosen` | 1.21 | `robustness_GLD.csv` | world=vol x 0.75 | `P_star_chosen` |  |
| `robust.GLD.vol_stress.vol_x_0.75.se_P_star_chosen` | 0.007 | `robustness_GLD.csv` | world=vol x 0.75 | `se_P_star_chosen` |  |
| `robust.GLD.vol_stress.vol_x_0.75.change_chosen` | -1.18 | `robustness_GLD.csv` | world=vol x 0.75 | `change_chosen` |  |
| `robust.GLD.vol_stress.vol_x_0.75.L_net_minus_L_ww` | -0.070 | `robustness_GLD.csv` | world=vol x 0.75 | `L_net_minus_L_ww` |  |
| `robust.GLD.vol_stress.vol_x_1.25.P_star_chosen` | 3.66 | `robustness_GLD.csv` | world=vol x 1.25 | `P_star_chosen` |  |
| `robust.GLD.vol_stress.vol_x_1.25.se_P_star_chosen` | 0.013 | `robustness_GLD.csv` | world=vol x 1.25 | `se_P_star_chosen` |  |
| `robust.GLD.vol_stress.vol_x_1.25.change_chosen` | +1.27 | `robustness_GLD.csv` | world=vol x 1.25 | `change_chosen` |  |
| `robust.GLD.vol_stress.vol_x_1.25.L_net_minus_L_ww` | -0.016 | `robustness_GLD.csv` | world=vol x 1.25 | `L_net_minus_L_ww` |  |
| `robust.GLD.shocks.FHS_(bootstrapped_residuals).P_star_chosen` | 2.41 | `robustness_GLD.csv` | world=FHS (bootstrapped residuals) | `P_star_chosen` |  |
| `robust.GLD.shocks.FHS_(bootstrapped_residuals).se_P_star_chosen` | 0.010 | `robustness_GLD.csv` | world=FHS (bootstrapped residuals) | `se_P_star_chosen` |  |
| `robust.GLD.shocks.FHS_(bootstrapped_residuals).change_chosen` | +0.02 | `robustness_GLD.csv` | world=FHS (bootstrapped residuals) | `change_chosen` |  |
| `robust.GLD.shocks.FHS_(bootstrapped_residuals).L_net_minus_L_ww` | -0.041 | `robustness_GLD.csv` | world=FHS (bootstrapped residuals) | `L_net_minus_L_ww` |  |
| `robust.GLD.constant_vol.GBM_full_sample_(18%/yr).P_star_chosen` | 1.52 | `robustness_GLD.csv` | world=GBM full sample (18%/yr) | `P_star_chosen` |  |
| `robust.GLD.constant_vol.GBM_full_sample_(18%/yr).se_P_star_chosen` | 0.004 | `robustness_GLD.csv` | world=GBM full sample (18%/yr) | `se_P_star_chosen` |  |
| `robust.GLD.constant_vol.GBM_full_sample_(18%/yr).change_chosen` | -0.87 | `robustness_GLD.csv` | world=GBM full sample (18%/yr) | `change_chosen` |  |
| `robust.GLD.constant_vol.GBM_full_sample_(18%/yr).L_net_minus_L_ww` | -0.041 | `robustness_GLD.csv` | world=GBM full sample (18%/yr) | `L_net_minus_L_ww` |  |
| `robust.GLD.constant_vol.GBM_1y_(29%/yr).P_star_chosen` | 4.05 | `robustness_GLD.csv` | world=GBM 1y (29%/yr) | `P_star_chosen` |  |
| `robust.GLD.constant_vol.GBM_1y_(29%/yr).se_P_star_chosen` | 0.007 | `robustness_GLD.csv` | world=GBM 1y (29%/yr) | `se_P_star_chosen` |  |
| `robust.GLD.constant_vol.GBM_1y_(29%/yr).change_chosen` | +1.66 | `robustness_GLD.csv` | world=GBM 1y (29%/yr) | `change_chosen` |  |
| `robust.GLD.constant_vol.GBM_1y_(29%/yr).L_net_minus_L_ww` | +0.046 | `robustness_GLD.csv` | world=GBM 1y (29%/yr) | `L_net_minus_L_ww` |  |
| `robust.GLD.window.GJR_refit_last_5y.P_star_chosen` | 2.11 | `robustness_GLD.csv` | world=GJR refit last 5y | `P_star_chosen` |  |
| `robust.GLD.window.GJR_refit_last_5y.se_P_star_chosen` | 0.008 | `robustness_GLD.csv` | world=GJR refit last 5y | `se_P_star_chosen` |  |
| `robust.GLD.window.GJR_refit_last_5y.change_chosen` | -0.28 | `robustness_GLD.csv` | world=GJR refit last 5y | `change_chosen` |  |
| `robust.GLD.window.GJR_refit_last_5y.L_net_minus_L_ww` | -0.068 | `robustness_GLD.csv` | world=GJR refit last 5y | `L_net_minus_L_ww` |  |
| `robust.GLD.window.GJR_refit_last_10y.P_star_chosen` | 1.93 | `robustness_GLD.csv` | world=GJR refit last 10y | `P_star_chosen` |  |
| `robust.GLD.window.GJR_refit_last_10y.se_P_star_chosen` | 0.009 | `robustness_GLD.csv` | world=GJR refit last 10y | `se_P_star_chosen` |  |
| `robust.GLD.window.GJR_refit_last_10y.change_chosen` | -0.46 | `robustness_GLD.csv` | world=GJR refit last 10y | `change_chosen` |  |
| `robust.GLD.window.GJR_refit_last_10y.L_net_minus_L_ww` | -0.076 | `robustness_GLD.csv` | world=GJR refit last 10y | `L_net_minus_L_ww` |  |
| `attrib.GLD.knock-out.share` | 0.51 | `attribution_GLD.csv` | section=by_exit, item=knock-out | `share` |  |
| `attrib.GLD.knock-out.share_of_var` | 0.26 | `attribution_GLD.csv` | section=by_exit, item=knock-out | `share_of_var` |  |
| `attrib.GLD.knock-out.share_of_worst` | 0.32 | `attribution_GLD.csv` | section=by_exit, item=knock-out | `share_of_worst` |  |
| `attrib.GLD.early_exercise.share` | 0.17 | `attribution_GLD.csv` | section=by_exit, item=early exercise | `share` |  |
| `attrib.GLD.early_exercise.share_of_var` | 0.46 | `attribution_GLD.csv` | section=by_exit, item=early exercise | `share_of_var` |  |
| `attrib.GLD.early_exercise.share_of_worst` | 0.64 | `attribution_GLD.csv` | section=by_exit, item=early exercise | `share_of_worst` |  |
| `attrib.GLD.exercised_at_N.share` | 0.02 | `attribution_GLD.csv` | section=by_exit, item=exercised at N | `share` |  |
| `attrib.GLD.exercised_at_N.share_of_var` | 0.03 | `attribution_GLD.csv` | section=by_exit, item=exercised at N | `share_of_var` |  |
| `attrib.GLD.exercised_at_N.share_of_worst` | 0.01 | `attribution_GLD.csv` | section=by_exit, item=exercised at N | `share_of_worst` |  |
| `attrib.GLD.expired_OTM.share` | 0.30 | `attribution_GLD.csv` | section=by_exit, item=expired OTM | `share` |  |
| `attrib.GLD.expired_OTM.share_of_var` | 0.26 | `attribution_GLD.csv` | section=by_exit, item=expired OTM | `share_of_var` |  |
| `attrib.GLD.expired_OTM.share_of_worst` | 0.03 | `attribution_GLD.csv` | section=by_exit, item=expired OTM | `share_of_worst` |  |
| `attrib.GLD.corr_G_payoff` | 0.90 | `attribution_GLD.csv` | section=variance_decomposition, item=corr(G, D payoff) | `value` |  |
| `attrib.GLD.fall[pct 0-50].p_worst_1pct` | 0.000 | `attribution_GLD.csv` | section=by_largest_fall, item=pct 0-50: fall -32.2%-3.9% | `p_worst_1pct` |  |
| `attrib.GLD.fall[pct 50-90].p_worst_1pct` | 0.002 | `attribution_GLD.csv` | section=by_largest_fall, item=pct 50-90: fall 3.9%-6.9% | `p_worst_1pct` |  |
| `attrib.GLD.fall[pct 90-99].p_worst_1pct` | 0.053 | `attribution_GLD.csv` | section=by_largest_fall, item=pct 90-99: fall 6.9%-12.0% | `p_worst_1pct` |  |
| `attrib.GLD.fall[pct 99-99.9].p_worst_1pct` | 0.398 | `attribution_GLD.csv` | section=by_largest_fall, item=pct 99-99.9: fall 12.0%-19.8% | `p_worst_1pct` |  |
| `attrib.GLD.fall[pct 99.9-100].p_worst_1pct` | 0.800 | `attribution_GLD.csv` | section=by_largest_fall, item=pct 99.9-100: fall 19.8%-80.4% | `p_worst_1pct` |  |
| `attrib.GLD.conclusion` | (text) | `attribution_GLD.csv` | section=conclusion | `text` | plain-words summary |
| `robust.XLK.reference.Phase_8_(test_seed).P_star_chosen` | 6.48 | `robustness_XLK.csv` | world=Phase 8 (test seed) | `P_star_chosen` |  |
| `robust.XLK.reference.Phase_8_(test_seed).se_P_star_chosen` | 0.018 | `robustness_XLK.csv` | world=Phase 8 (test seed) | `se_P_star_chosen` |  |
| `robust.XLK.reference.Phase_8_(test_seed).L_net_minus_L_ww` | -0.172 | `robustness_XLK.csv` | world=Phase 8 (test seed) | `L_net_minus_L_ww` |  |
| `robust.XLK.base.base_(GJR-t,_desk_filter).P_star_chosen` | 6.51 | `robustness_XLK.csv` | world=base (GJR-t, desk filter) | `P_star_chosen` |  |
| `robust.XLK.base.base_(GJR-t,_desk_filter).se_P_star_chosen` | 0.020 | `robustness_XLK.csv` | world=base (GJR-t, desk filter) | `se_P_star_chosen` |  |
| `robust.XLK.base.base_(GJR-t,_desk_filter).change_chosen` | +0.00 | `robustness_XLK.csv` | world=base (GJR-t, desk filter) | `change_chosen` |  |
| `robust.XLK.base.base_(GJR-t,_desk_filter).L_net_minus_L_ww` | -0.171 | `robustness_XLK.csv` | world=base (GJR-t, desk filter) | `L_net_minus_L_ww` |  |
| `robust.XLK.exercise.never_early.P_star_chosen` | 6.33 | `robustness_XLK.csv` | world=never early | `P_star_chosen` |  |
| `robust.XLK.exercise.never_early.se_P_star_chosen` | 0.020 | `robustness_XLK.csv` | world=never early | `se_P_star_chosen` |  |
| `robust.XLK.exercise.never_early.change_chosen` | -0.18 | `robustness_XLK.csv` | world=never early | `change_chosen` |  |
| `robust.XLK.exercise.never_early.L_net_minus_L_ww` | -0.141 | `robustness_XLK.csv` | world=never early | `L_net_minus_L_ww` |  |
| `robust.XLK.exercise.exercise_at_I_<=_80.P_star_chosen` | 3.82 | `robustness_XLK.csv` | world=exercise at I <= 80 | `P_star_chosen` |  |
| `robust.XLK.exercise.exercise_at_I_<=_80.se_P_star_chosen` | 0.011 | `robustness_XLK.csv` | world=exercise at I <= 80 | `se_P_star_chosen` |  |
| `robust.XLK.exercise.exercise_at_I_<=_80.change_chosen` | -2.69 | `robustness_XLK.csv` | world=exercise at I <= 80 | `change_chosen` |  |
| `robust.XLK.exercise.exercise_at_I_<=_80.L_net_minus_L_ww` | +0.036 | `robustness_XLK.csv` | world=exercise at I <= 80 | `L_net_minus_L_ww` |  |
| `robust.XLK.exercise.boundary_at_-25%_vol.P_star_chosen` | 6.49 | `robustness_XLK.csv` | world=boundary at -25% vol | `P_star_chosen` |  |
| `robust.XLK.exercise.boundary_at_-25%_vol.se_P_star_chosen` | 0.020 | `robustness_XLK.csv` | world=boundary at -25% vol | `se_P_star_chosen` |  |
| `robust.XLK.exercise.boundary_at_-25%_vol.change_chosen` | -0.01 | `robustness_XLK.csv` | world=boundary at -25% vol | `change_chosen` |  |
| `robust.XLK.exercise.boundary_at_-25%_vol.L_net_minus_L_ww` | -0.155 | `robustness_XLK.csv` | world=boundary at -25% vol | `L_net_minus_L_ww` |  |
| `robust.XLK.exercise.boundary_at_+25%_vol.P_star_chosen` | 6.48 | `robustness_XLK.csv` | world=boundary at +25% vol | `P_star_chosen` |  |
| `robust.XLK.exercise.boundary_at_+25%_vol.se_P_star_chosen` | 0.020 | `robustness_XLK.csv` | world=boundary at +25% vol | `se_P_star_chosen` |  |
| `robust.XLK.exercise.boundary_at_+25%_vol.change_chosen` | -0.02 | `robustness_XLK.csv` | world=boundary at +25% vol | `change_chosen` |  |
| `robust.XLK.exercise.boundary_at_+25%_vol.L_net_minus_L_ww` | -0.172 | `robustness_XLK.csv` | world=boundary at +25% vol | `L_net_minus_L_ww` |  |
| `robust.XLK.precision.50,000_paths.P_star_chosen` | 6.47 | `robustness_XLK.csv` | world=50,000 paths | `P_star_chosen` |  |
| `robust.XLK.precision.50,000_paths.se_P_star_chosen` | 0.028 | `robustness_XLK.csv` | world=50,000 paths | `se_P_star_chosen` |  |
| `robust.XLK.precision.50,000_paths.change_chosen` | -0.04 | `robustness_XLK.csv` | world=50,000 paths | `change_chosen` |  |
| `robust.XLK.precision.50,000_paths.L_net_minus_L_ww` | -0.166 | `robustness_XLK.csv` | world=50,000 paths | `L_net_minus_L_ww` |  |
| `robust.XLK.precision.200,000_paths.P_star_chosen` | 6.50 | `robustness_XLK.csv` | world=200,000 paths | `P_star_chosen` |  |
| `robust.XLK.precision.200,000_paths.se_P_star_chosen` | 0.014 | `robustness_XLK.csv` | world=200,000 paths | `se_P_star_chosen` |  |
| `robust.XLK.precision.200,000_paths.change_chosen` | -0.01 | `robustness_XLK.csv` | world=200,000 paths | `change_chosen` |  |
| `robust.XLK.precision.200,000_paths.L_net_minus_L_ww` | -0.168 | `robustness_XLK.csv` | world=200,000 paths | `L_net_minus_L_ww` |  |
| `robust.XLK.precision.pricer_grid_1000_nodes_in_ln_I.P_star_chosen` | 6.51 | `robustness_XLK.csv` | world=pricer grid 1000 nodes in ln I | `P_star_chosen` |  |
| `robust.XLK.precision.pricer_grid_1000_nodes_in_ln_I.se_P_star_chosen` | 0.020 | `robustness_XLK.csv` | world=pricer grid 1000 nodes in ln I | `se_P_star_chosen` |  |
| `robust.XLK.precision.pricer_grid_1000_nodes_in_ln_I.change_chosen` | -0.00 | `robustness_XLK.csv` | world=pricer grid 1000 nodes in ln I | `change_chosen` |  |
| `robust.XLK.precision.pricer_grid_1000_nodes_in_ln_I.L_net_minus_L_ww` | -0.172 | `robustness_XLK.csv` | world=pricer grid 1000 nodes in ln I | `L_net_minus_L_ww` |  |
| `robust.XLK.precision.pricer_60_vol_levels.P_star_chosen` | 6.51 | `robustness_XLK.csv` | world=pricer 60 vol levels | `P_star_chosen` |  |
| `robust.XLK.precision.pricer_60_vol_levels.se_P_star_chosen` | 0.020 | `robustness_XLK.csv` | world=pricer 60 vol levels | `se_P_star_chosen` |  |
| `robust.XLK.precision.pricer_60_vol_levels.change_chosen` | +0.00 | `robustness_XLK.csv` | world=pricer 60 vol levels | `change_chosen` |  |
| `robust.XLK.precision.pricer_60_vol_levels.L_net_minus_L_ww` | -0.170 | `robustness_XLK.csv` | world=pricer 60 vol levels | `L_net_minus_L_ww` |  |
| `robust.XLK.vol_stress.vol_x_0.75.P_star_chosen` | 4.66 | `robustness_XLK.csv` | world=vol x 0.75 | `P_star_chosen` |  |
| `robust.XLK.vol_stress.vol_x_0.75.se_P_star_chosen` | 0.018 | `robustness_XLK.csv` | world=vol x 0.75 | `se_P_star_chosen` |  |
| `robust.XLK.vol_stress.vol_x_0.75.change_chosen` | -1.85 | `robustness_XLK.csv` | world=vol x 0.75 | `change_chosen` |  |
| `robust.XLK.vol_stress.vol_x_0.75.L_net_minus_L_ww` | -0.118 | `robustness_XLK.csv` | world=vol x 0.75 | `L_net_minus_L_ww` |  |
| `robust.XLK.vol_stress.vol_x_1.25.P_star_chosen` | 8.10 | `robustness_XLK.csv` | world=vol x 1.25 | `P_star_chosen` |  |
| `robust.XLK.vol_stress.vol_x_1.25.se_P_star_chosen` | 0.022 | `robustness_XLK.csv` | world=vol x 1.25 | `se_P_star_chosen` |  |
| `robust.XLK.vol_stress.vol_x_1.25.change_chosen` | +1.60 | `robustness_XLK.csv` | world=vol x 1.25 | `change_chosen` |  |
| `robust.XLK.vol_stress.vol_x_1.25.L_net_minus_L_ww` | -0.177 | `robustness_XLK.csv` | world=vol x 1.25 | `L_net_minus_L_ww` |  |
| `robust.XLK.shocks.FHS_(bootstrapped_residuals).P_star_chosen` | 7.78 | `robustness_XLK.csv` | world=FHS (bootstrapped residuals) | `P_star_chosen` |  |
| `robust.XLK.shocks.FHS_(bootstrapped_residuals).se_P_star_chosen` | 0.026 | `robustness_XLK.csv` | world=FHS (bootstrapped residuals) | `se_P_star_chosen` |  |
| `robust.XLK.shocks.FHS_(bootstrapped_residuals).change_chosen` | +1.27 | `robustness_XLK.csv` | world=FHS (bootstrapped residuals) | `change_chosen` |  |
| `robust.XLK.shocks.FHS_(bootstrapped_residuals).L_net_minus_L_ww` | -0.270 | `robustness_XLK.csv` | world=FHS (bootstrapped residuals) | `L_net_minus_L_ww` |  |
| `robust.XLK.constant_vol.GBM_full_sample_(26%/yr).P_star_chosen` | 3.74 | `robustness_XLK.csv` | world=GBM full sample (26%/yr) | `P_star_chosen` |  |
| `robust.XLK.constant_vol.GBM_full_sample_(26%/yr).se_P_star_chosen` | 0.004 | `robustness_XLK.csv` | world=GBM full sample (26%/yr) | `se_P_star_chosen` |  |
| `robust.XLK.constant_vol.GBM_full_sample_(26%/yr).change_chosen` | -2.77 | `robustness_XLK.csv` | world=GBM full sample (26%/yr) | `change_chosen` |  |
| `robust.XLK.constant_vol.GBM_full_sample_(26%/yr).L_net_minus_L_ww` | +0.037 | `robustness_XLK.csv` | world=GBM full sample (26%/yr) | `L_net_minus_L_ww` |  |
| `robust.XLK.constant_vol.GBM_1y_(29%/yr).P_star_chosen` | 4.39 | `robustness_XLK.csv` | world=GBM 1y (29%/yr) | `P_star_chosen` |  |
| `robust.XLK.constant_vol.GBM_1y_(29%/yr).se_P_star_chosen` | 0.004 | `robustness_XLK.csv` | world=GBM 1y (29%/yr) | `se_P_star_chosen` |  |
| `robust.XLK.constant_vol.GBM_1y_(29%/yr).change_chosen` | -2.12 | `robustness_XLK.csv` | world=GBM 1y (29%/yr) | `change_chosen` |  |
| `robust.XLK.constant_vol.GBM_1y_(29%/yr).L_net_minus_L_ww` | +0.012 | `robustness_XLK.csv` | world=GBM 1y (29%/yr) | `L_net_minus_L_ww` |  |
| `robust.XLK.window.GJR_refit_last_5y.P_star_chosen` | 4.87 | `robustness_XLK.csv` | world=GJR refit last 5y | `P_star_chosen` |  |
| `robust.XLK.window.GJR_refit_last_5y.se_P_star_chosen` | 0.008 | `robustness_XLK.csv` | world=GJR refit last 5y | `se_P_star_chosen` |  |
| `robust.XLK.window.GJR_refit_last_5y.change_chosen` | -1.64 | `robustness_XLK.csv` | world=GJR refit last 5y | `change_chosen` |  |
| `robust.XLK.window.GJR_refit_last_5y.L_net_minus_L_ww` | -0.109 | `robustness_XLK.csv` | world=GJR refit last 5y | `L_net_minus_L_ww` |  |
| `robust.XLK.window.GJR_refit_last_10y.P_star_chosen` | 6.41 | `robustness_XLK.csv` | world=GJR refit last 10y | `P_star_chosen` |  |
| `robust.XLK.window.GJR_refit_last_10y.se_P_star_chosen` | 0.023 | `robustness_XLK.csv` | world=GJR refit last 10y | `se_P_star_chosen` |  |
| `robust.XLK.window.GJR_refit_last_10y.change_chosen` | -0.10 | `robustness_XLK.csv` | world=GJR refit last 10y | `change_chosen` |  |
| `robust.XLK.window.GJR_refit_last_10y.L_net_minus_L_ww` | -0.186 | `robustness_XLK.csv` | world=GJR refit last 10y | `L_net_minus_L_ww` |  |
| `attrib.XLK.knock-out.share` | 0.51 | `attribution_XLK.csv` | section=by_exit, item=knock-out | `share` |  |
| `attrib.XLK.knock-out.share_of_var` | 0.30 | `attribution_XLK.csv` | section=by_exit, item=knock-out | `share_of_var` |  |
| `attrib.XLK.knock-out.share_of_worst` | 0.38 | `attribution_XLK.csv` | section=by_exit, item=knock-out | `share_of_worst` |  |
| `attrib.XLK.early_exercise.share` | 0.20 | `attribution_XLK.csv` | section=by_exit, item=early exercise | `share` |  |
| `attrib.XLK.early_exercise.share_of_var` | 0.41 | `attribution_XLK.csv` | section=by_exit, item=early exercise | `share_of_var` |  |
| `attrib.XLK.early_exercise.share_of_worst` | 0.56 | `attribution_XLK.csv` | section=by_exit, item=early exercise | `share_of_worst` |  |
| `attrib.XLK.exercised_at_N.share` | 0.02 | `attribution_XLK.csv` | section=by_exit, item=exercised at N | `share` |  |
| `attrib.XLK.exercised_at_N.share_of_var` | 0.03 | `attribution_XLK.csv` | section=by_exit, item=exercised at N | `share_of_var` |  |
| `attrib.XLK.exercised_at_N.share_of_worst` | 0.01 | `attribution_XLK.csv` | section=by_exit, item=exercised at N | `share_of_worst` |  |
| `attrib.XLK.expired_OTM.share` | 0.27 | `attribution_XLK.csv` | section=by_exit, item=expired OTM | `share` |  |
| `attrib.XLK.expired_OTM.share_of_var` | 0.26 | `attribution_XLK.csv` | section=by_exit, item=expired OTM | `share_of_var` |  |
| `attrib.XLK.expired_OTM.share_of_worst` | 0.05 | `attribution_XLK.csv` | section=by_exit, item=expired OTM | `share_of_worst` |  |
| `attrib.XLK.corr_G_payoff` | 0.95 | `attribution_XLK.csv` | section=variance_decomposition, item=corr(G, D payoff) | `value` |  |
| `attrib.XLK.fall[pct 0-50].p_worst_1pct` | 0.000 | `attribution_XLK.csv` | section=by_largest_fall, item=pct 0-50: fall -22.3%-5.6% | `p_worst_1pct` |  |
| `attrib.XLK.fall[pct 50-90].p_worst_1pct` | 0.001 | `attribution_XLK.csv` | section=by_largest_fall, item=pct 50-90: fall 5.6%-11.3% | `p_worst_1pct` |  |
| `attrib.XLK.fall[pct 90-99].p_worst_1pct` | 0.063 | `attribution_XLK.csv` | section=by_largest_fall, item=pct 90-99: fall 11.3%-23.5% | `p_worst_1pct` |  |
| `attrib.XLK.fall[pct 99-99.9].p_worst_1pct` | 0.377 | `attribution_XLK.csv` | section=by_largest_fall, item=pct 99-99.9: fall 23.5%-38.9% | `p_worst_1pct` |  |
| `attrib.XLK.fall[pct 99.9-100].p_worst_1pct` | 0.710 | `attribution_XLK.csv` | section=by_largest_fall, item=pct 99.9-100: fall 38.9%-85.7% | `p_worst_1pct` |  |
| `attrib.XLK.conclusion` | (text) | `attribution_XLK.csv` | section=conclusion | `text` | plain-words summary |
| `breakeven_vol.VTI.breakeven_vol_mult` | 1.19 | `breakeven_vol.csv` | fund=VTI | `breakeven_vol_mult` | vol multiplier at which P* = P (approximate interpolation) |
| `breakeven_vol.GLD.breakeven_vol_mult` | 1.13 | `breakeven_vol.csv` | fund=GLD | `breakeven_vol_mult` | vol multiplier at which P* = P (approximate interpolation) |
| `breakeven_vol.XLK.breakeven_vol_mult` | 0.99 | `breakeven_vol.csv` | fund=XLK | `breakeven_vol_mult` | vol multiplier at which P* = P (approximate interpolation) |

## Historical backtest (Phase 10)

| Key | Value | File | Row | Column | Note |
|---|---|---|---|---|---|
| `backtest.VTI.oos.unhedged.all_starts.n_contracts` | 257 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=all starts | `n_contracts` |  |
| `backtest.VTI.oos.unhedged.all_starts.n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.unhedged.all_starts.mean_X` | -1.02 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=all starts | `mean_X` |  |
| `backtest.VTI.oos.unhedged.all_starts.sd_X` | 4.56 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=all starts | `sd_X` |  |
| `backtest.VTI.oos.unhedged.all_starts.mean_pred_sd_X` | 5.38 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.unhedged.all_starts.realised_over_pred_sd` | 0.85 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.unhedged.all_starts.mean_z` | 0.07 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=all starts | `mean_z` |  |
| `backtest.VTI.oos.unhedged.all_starts.sd_z` | 0.93 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=all starts | `sd_z` |  |
| `backtest.VTI.oos.unhedged.all_starts.frac_abs_z_gt_2` | 0.043 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.unhedged.all_starts.frac_W_negative` | 0.058 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=all starts | `frac_W_negative` |  |
| `backtest.VTI.oos.unhedged.all_starts.mean_pred_P_W_negative` | 0.105 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.unhedged.all_starts.historical_P_star` | 3.09 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=all starts | `historical_P_star` |  |
| `backtest.VTI.oos.unhedged.all_starts.worst_X` | -26.95 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=all starts | `worst_X` |  |
| `backtest.VTI.oos.unhedged.all_starts.mean_C` | 0.000 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=all starts | `mean_C` |  |
| `backtest.VTI.oos.unhedged.all_starts.worst_start` | 2008-05-01 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=all starts | `worst_start` |  |
| `backtest.VTI.oos.unhedged.January_starts_(non-overlapping).n_contracts` | 21 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.VTI.oos.unhedged.January_starts_(non-overlapping).n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.unhedged.January_starts_(non-overlapping).mean_X` | -1.52 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.VTI.oos.unhedged.January_starts_(non-overlapping).sd_X` | 5.50 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.VTI.oos.unhedged.January_starts_(non-overlapping).mean_pred_sd_X` | 5.20 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.unhedged.January_starts_(non-overlapping).realised_over_pred_sd` | 1.06 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.unhedged.January_starts_(non-overlapping).mean_z` | -0.04 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.VTI.oos.unhedged.January_starts_(non-overlapping).sd_z` | 1.16 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.VTI.oos.unhedged.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.048 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.unhedged.January_starts_(non-overlapping).frac_W_negative` | 0.095 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.VTI.oos.unhedged.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.100 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.unhedged.January_starts_(non-overlapping).historical_P_star` | 4.40 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.VTI.oos.unhedged.January_starts_(non-overlapping).worst_X` | -24.48 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.VTI.oos.unhedged.January_starts_(non-overlapping).mean_C` | 0.000 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.VTI.oos.unhedged.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.VTI.oos.unhedged.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.VTI.oos.unhedged.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.unhedged.starts_from_2016-01-01.mean_X` | -0.14 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.VTI.oos.unhedged.starts_from_2016-01-01.sd_X` | 0.88 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.VTI.oos.unhedged.starts_from_2016-01-01.mean_pred_sd_X` | 5.26 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.unhedged.starts_from_2016-01-01.realised_over_pred_sd` | 0.17 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.unhedged.starts_from_2016-01-01.mean_z` | 0.24 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.VTI.oos.unhedged.starts_from_2016-01-01.sd_z` | 0.16 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.VTI.oos.unhedged.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.000 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.unhedged.starts_from_2016-01-01.frac_W_negative` | 0.025 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.VTI.oos.unhedged.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.097 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.unhedged.starts_from_2016-01-01.historical_P_star` | 0.22 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.VTI.oos.unhedged.starts_from_2016-01-01.worst_X` | -7.38 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.VTI.oos.unhedged.starts_from_2016-01-01.mean_C` | 0.000 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.VTI.oos.unhedged.starts_from_2016-01-01.worst_start` | 2022-01-03 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest.VTI.oos.delta_k1.all_starts.n_contracts` | 257 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=all starts | `n_contracts` |  |
| `backtest.VTI.oos.delta_k1.all_starts.n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.delta_k1.all_starts.mean_X` | -3.15 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=all starts | `mean_X` |  |
| `backtest.VTI.oos.delta_k1.all_starts.sd_X` | 2.68 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=all starts | `sd_X` |  |
| `backtest.VTI.oos.delta_k1.all_starts.mean_pred_sd_X` | 1.98 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.delta_k1.all_starts.realised_over_pred_sd` | 1.35 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.delta_k1.all_starts.mean_z` | -0.18 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=all starts | `mean_z` |  |
| `backtest.VTI.oos.delta_k1.all_starts.sd_z` | 1.34 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=all starts | `sd_z` |  |
| `backtest.VTI.oos.delta_k1.all_starts.frac_abs_z_gt_2` | 0.105 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.delta_k1.all_starts.frac_W_negative` | 0.319 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=all starts | `frac_W_negative` |  |
| `backtest.VTI.oos.delta_k1.all_starts.mean_pred_P_W_negative` | 0.298 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.delta_k1.all_starts.historical_P_star` | 3.87 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=all starts | `historical_P_star` |  |
| `backtest.VTI.oos.delta_k1.all_starts.worst_X` | -14.17 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=all starts | `worst_X` |  |
| `backtest.VTI.oos.delta_k1.all_starts.mean_C` | 1.082 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=all starts | `mean_C` |  |
| `backtest.VTI.oos.delta_k1.all_starts.worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=all starts | `worst_start` |  |
| `backtest.VTI.oos.delta_k1.January_starts_(non-overlapping).n_contracts` | 21 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.VTI.oos.delta_k1.January_starts_(non-overlapping).n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.delta_k1.January_starts_(non-overlapping).mean_X` | -3.63 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.VTI.oos.delta_k1.January_starts_(non-overlapping).sd_X` | 3.20 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.VTI.oos.delta_k1.January_starts_(non-overlapping).mean_pred_sd_X` | 1.94 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.delta_k1.January_starts_(non-overlapping).realised_over_pred_sd` | 1.65 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.delta_k1.January_starts_(non-overlapping).mean_z` | -0.49 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.VTI.oos.delta_k1.January_starts_(non-overlapping).sd_z` | 1.61 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.VTI.oos.delta_k1.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.190 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.delta_k1.January_starts_(non-overlapping).frac_W_negative` | 0.429 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.VTI.oos.delta_k1.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.277 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.delta_k1.January_starts_(non-overlapping).historical_P_star` | 4.61 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.VTI.oos.delta_k1.January_starts_(non-overlapping).worst_X` | -14.17 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.VTI.oos.delta_k1.January_starts_(non-overlapping).mean_C` | 1.204 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.VTI.oos.delta_k1.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.VTI.oos.delta_k1.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.VTI.oos.delta_k1.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.delta_k1.starts_from_2016-01-01.mean_X` | -2.69 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.VTI.oos.delta_k1.starts_from_2016-01-01.sd_X` | 1.93 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.VTI.oos.delta_k1.starts_from_2016-01-01.mean_pred_sd_X` | 2.01 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.delta_k1.starts_from_2016-01-01.realised_over_pred_sd` | 0.96 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.delta_k1.starts_from_2016-01-01.mean_z` | -0.04 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.VTI.oos.delta_k1.starts_from_2016-01-01.sd_z` | 0.92 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.VTI.oos.delta_k1.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.076 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.delta_k1.starts_from_2016-01-01.frac_W_negative` | 0.252 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.VTI.oos.delta_k1.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.250 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.delta_k1.starts_from_2016-01-01.historical_P_star` | 3.07 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.VTI.oos.delta_k1.starts_from_2016-01-01.worst_X` | -8.85 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.VTI.oos.delta_k1.starts_from_2016-01-01.mean_C` | 1.016 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.VTI.oos.delta_k1.starts_from_2016-01-01.worst_start` | 2021-12-01 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest.VTI.oos.delta_k3.all_starts.n_contracts` | 257 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=all starts | `n_contracts` |  |
| `backtest.VTI.oos.delta_k3.all_starts.n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.delta_k3.all_starts.mean_X` | -2.70 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=all starts | `mean_X` |  |
| `backtest.VTI.oos.delta_k3.all_starts.sd_X` | 2.15 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=all starts | `sd_X` |  |
| `backtest.VTI.oos.delta_k3.all_starts.mean_pred_sd_X` | 1.86 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.delta_k3.all_starts.realised_over_pred_sd` | 1.16 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.delta_k3.all_starts.mean_z` | -0.20 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=all starts | `mean_z` |  |
| `backtest.VTI.oos.delta_k3.all_starts.sd_z` | 1.16 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=all starts | `sd_z` |  |
| `backtest.VTI.oos.delta_k3.all_starts.frac_abs_z_gt_2` | 0.082 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.delta_k3.all_starts.frac_W_negative` | 0.265 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=all starts | `frac_W_negative` |  |
| `backtest.VTI.oos.delta_k3.all_starts.mean_pred_P_W_negative` | 0.213 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.delta_k3.all_starts.historical_P_star` | 3.16 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=all starts | `historical_P_star` |  |
| `backtest.VTI.oos.delta_k3.all_starts.worst_X` | -10.91 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=all starts | `worst_X` |  |
| `backtest.VTI.oos.delta_k3.all_starts.mean_C` | 0.705 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=all starts | `mean_C` |  |
| `backtest.VTI.oos.delta_k3.all_starts.worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=all starts | `worst_start` |  |
| `backtest.VTI.oos.delta_k3.January_starts_(non-overlapping).n_contracts` | 21 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.VTI.oos.delta_k3.January_starts_(non-overlapping).n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.delta_k3.January_starts_(non-overlapping).mean_X` | -3.21 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.VTI.oos.delta_k3.January_starts_(non-overlapping).sd_X` | 2.74 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.VTI.oos.delta_k3.January_starts_(non-overlapping).mean_pred_sd_X` | 1.82 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.delta_k3.January_starts_(non-overlapping).realised_over_pred_sd` | 1.50 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.delta_k3.January_starts_(non-overlapping).mean_z` | -0.55 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.VTI.oos.delta_k3.January_starts_(non-overlapping).sd_z` | 1.53 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.VTI.oos.delta_k3.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.190 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.delta_k3.January_starts_(non-overlapping).frac_W_negative` | 0.381 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.VTI.oos.delta_k3.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.198 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.delta_k3.January_starts_(non-overlapping).historical_P_star` | 3.92 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.VTI.oos.delta_k3.January_starts_(non-overlapping).worst_X` | -10.91 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.VTI.oos.delta_k3.January_starts_(non-overlapping).mean_C` | 0.783 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.VTI.oos.delta_k3.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.VTI.oos.delta_k3.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.VTI.oos.delta_k3.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.delta_k3.starts_from_2016-01-01.mean_X` | -2.35 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.VTI.oos.delta_k3.starts_from_2016-01-01.sd_X` | 1.61 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.VTI.oos.delta_k3.starts_from_2016-01-01.mean_pred_sd_X` | 1.93 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.delta_k3.starts_from_2016-01-01.realised_over_pred_sd` | 0.83 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.delta_k3.starts_from_2016-01-01.mean_z` | -0.09 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.VTI.oos.delta_k3.starts_from_2016-01-01.sd_z` | 0.79 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.VTI.oos.delta_k3.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.042 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.delta_k3.starts_from_2016-01-01.frac_W_negative` | 0.202 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.VTI.oos.delta_k3.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.175 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.delta_k3.starts_from_2016-01-01.historical_P_star` | 2.61 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.VTI.oos.delta_k3.starts_from_2016-01-01.worst_X` | -7.27 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.VTI.oos.delta_k3.starts_from_2016-01-01.mean_C` | 0.669 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.VTI.oos.delta_k3.starts_from_2016-01-01.worst_start` | 2021-11-01 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest.VTI.oos.delta_k5.all_starts.n_contracts` | 257 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=all starts | `n_contracts` |  |
| `backtest.VTI.oos.delta_k5.all_starts.n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.delta_k5.all_starts.mean_X` | -2.50 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=all starts | `mean_X` |  |
| `backtest.VTI.oos.delta_k5.all_starts.sd_X` | 2.06 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=all starts | `sd_X` |  |
| `backtest.VTI.oos.delta_k5.all_starts.mean_pred_sd_X` | 1.88 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.delta_k5.all_starts.realised_over_pred_sd` | 1.10 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.delta_k5.all_starts.mean_z` | -0.17 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=all starts | `mean_z` |  |
| `backtest.VTI.oos.delta_k5.all_starts.sd_z` | 1.09 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=all starts | `sd_z` |  |
| `backtest.VTI.oos.delta_k5.all_starts.frac_abs_z_gt_2` | 0.062 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.delta_k5.all_starts.frac_W_negative` | 0.237 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=all starts | `frac_W_negative` |  |
| `backtest.VTI.oos.delta_k5.all_starts.mean_pred_P_W_negative` | 0.192 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.delta_k5.all_starts.historical_P_star` | 2.93 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=all starts | `historical_P_star` |  |
| `backtest.VTI.oos.delta_k5.all_starts.worst_X` | -11.06 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=all starts | `worst_X` |  |
| `backtest.VTI.oos.delta_k5.all_starts.mean_C` | 0.570 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=all starts | `mean_C` |  |
| `backtest.VTI.oos.delta_k5.all_starts.worst_start` | 2008-02-01 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=all starts | `worst_start` |  |
| `backtest.VTI.oos.delta_k5.January_starts_(non-overlapping).n_contracts` | 21 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.VTI.oos.delta_k5.January_starts_(non-overlapping).n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.delta_k5.January_starts_(non-overlapping).mean_X` | -2.92 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.VTI.oos.delta_k5.January_starts_(non-overlapping).sd_X` | 2.50 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.VTI.oos.delta_k5.January_starts_(non-overlapping).mean_pred_sd_X` | 1.85 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.delta_k5.January_starts_(non-overlapping).realised_over_pred_sd` | 1.35 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.delta_k5.January_starts_(non-overlapping).mean_z` | -0.49 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.VTI.oos.delta_k5.January_starts_(non-overlapping).sd_z` | 1.42 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.VTI.oos.delta_k5.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.095 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.delta_k5.January_starts_(non-overlapping).frac_W_negative` | 0.333 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.VTI.oos.delta_k5.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.178 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.delta_k5.January_starts_(non-overlapping).historical_P_star` | 3.52 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.VTI.oos.delta_k5.January_starts_(non-overlapping).worst_X` | -10.42 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.VTI.oos.delta_k5.January_starts_(non-overlapping).mean_C` | 0.636 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.VTI.oos.delta_k5.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.VTI.oos.delta_k5.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.VTI.oos.delta_k5.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.delta_k5.starts_from_2016-01-01.mean_X` | -2.12 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.VTI.oos.delta_k5.starts_from_2016-01-01.sd_X` | 1.41 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.VTI.oos.delta_k5.starts_from_2016-01-01.mean_pred_sd_X` | 1.97 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.delta_k5.starts_from_2016-01-01.realised_over_pred_sd` | 0.72 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.delta_k5.starts_from_2016-01-01.mean_z` | -0.04 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.VTI.oos.delta_k5.starts_from_2016-01-01.sd_z` | 0.66 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.VTI.oos.delta_k5.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.017 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.delta_k5.starts_from_2016-01-01.frac_W_negative` | 0.202 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.VTI.oos.delta_k5.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.157 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.delta_k5.starts_from_2016-01-01.historical_P_star` | 2.32 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.VTI.oos.delta_k5.starts_from_2016-01-01.worst_X` | -6.66 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.VTI.oos.delta_k5.starts_from_2016-01-01.mean_C` | 0.544 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.VTI.oos.delta_k5.starts_from_2016-01-01.worst_start` | 2021-11-01 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest.VTI.oos.ww_m0.75.all_starts.n_contracts` | 257 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=all starts | `n_contracts` |  |
| `backtest.VTI.oos.ww_m0.75.all_starts.n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.ww_m0.75.all_starts.mean_X` | -2.17 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=all starts | `mean_X` |  |
| `backtest.VTI.oos.ww_m0.75.all_starts.sd_X` | 1.96 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=all starts | `sd_X` |  |
| `backtest.VTI.oos.ww_m0.75.all_starts.mean_pred_sd_X` | 1.93 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.ww_m0.75.all_starts.realised_over_pred_sd` | 1.02 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.ww_m0.75.all_starts.mean_z` | -0.17 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=all starts | `mean_z` |  |
| `backtest.VTI.oos.ww_m0.75.all_starts.sd_z` | 1.00 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=all starts | `sd_z` |  |
| `backtest.VTI.oos.ww_m0.75.all_starts.frac_abs_z_gt_2` | 0.051 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.ww_m0.75.all_starts.frac_W_negative` | 0.152 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=all starts | `frac_W_negative` |  |
| `backtest.VTI.oos.ww_m0.75.all_starts.mean_pred_P_W_negative` | 0.165 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.ww_m0.75.all_starts.historical_P_star` | 2.55 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=all starts | `historical_P_star` |  |
| `backtest.VTI.oos.ww_m0.75.all_starts.worst_X` | -10.27 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=all starts | `worst_X` |  |
| `backtest.VTI.oos.ww_m0.75.all_starts.mean_C` | 0.294 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=all starts | `mean_C` |  |
| `backtest.VTI.oos.ww_m0.75.all_starts.worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=all starts | `worst_start` |  |
| `backtest.VTI.oos.ww_m0.75.January_starts_(non-overlapping).n_contracts` | 21 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.VTI.oos.ww_m0.75.January_starts_(non-overlapping).n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.ww_m0.75.January_starts_(non-overlapping).mean_X` | -2.47 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.VTI.oos.ww_m0.75.January_starts_(non-overlapping).sd_X` | 2.36 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.VTI.oos.ww_m0.75.January_starts_(non-overlapping).mean_pred_sd_X` | 1.89 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.ww_m0.75.January_starts_(non-overlapping).realised_over_pred_sd` | 1.25 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.ww_m0.75.January_starts_(non-overlapping).mean_z` | -0.39 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.VTI.oos.ww_m0.75.January_starts_(non-overlapping).sd_z` | 1.25 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.VTI.oos.ww_m0.75.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.095 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.ww_m0.75.January_starts_(non-overlapping).frac_W_negative` | 0.238 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.VTI.oos.ww_m0.75.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.155 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.ww_m0.75.January_starts_(non-overlapping).historical_P_star` | 3.00 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.VTI.oos.ww_m0.75.January_starts_(non-overlapping).worst_X` | -10.27 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.VTI.oos.ww_m0.75.January_starts_(non-overlapping).mean_C` | 0.326 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.VTI.oos.ww_m0.75.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.VTI.oos.ww_m0.75.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.VTI.oos.ww_m0.75.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.ww_m0.75.starts_from_2016-01-01.mean_X` | -1.89 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.VTI.oos.ww_m0.75.starts_from_2016-01-01.sd_X` | 1.28 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.VTI.oos.ww_m0.75.starts_from_2016-01-01.mean_pred_sd_X` | 2.00 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.ww_m0.75.starts_from_2016-01-01.realised_over_pred_sd` | 0.64 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.ww_m0.75.starts_from_2016-01-01.mean_z` | -0.09 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.VTI.oos.ww_m0.75.starts_from_2016-01-01.sd_z` | 0.60 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.VTI.oos.ww_m0.75.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.017 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.ww_m0.75.starts_from_2016-01-01.frac_W_negative` | 0.092 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.VTI.oos.ww_m0.75.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.136 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.ww_m0.75.starts_from_2016-01-01.historical_P_star` | 2.05 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.VTI.oos.ww_m0.75.starts_from_2016-01-01.worst_X` | -6.27 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.VTI.oos.ww_m0.75.starts_from_2016-01-01.mean_C` | 0.289 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.VTI.oos.ww_m0.75.starts_from_2016-01-01.worst_start` | 2020-02-03 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest.VTI.insample.unhedged.all_starts.n_contracts` | 257 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=all starts | `n_contracts` |  |
| `backtest.VTI.insample.unhedged.all_starts.n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.VTI.insample.unhedged.all_starts.mean_X` | -1.03 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=all starts | `mean_X` |  |
| `backtest.VTI.insample.unhedged.all_starts.sd_X` | 4.60 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=all starts | `sd_X` |  |
| `backtest.VTI.insample.unhedged.all_starts.mean_pred_sd_X` | 5.42 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.VTI.insample.unhedged.all_starts.realised_over_pred_sd` | 0.85 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.VTI.insample.unhedged.all_starts.mean_z` | 0.08 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=all starts | `mean_z` |  |
| `backtest.VTI.insample.unhedged.all_starts.sd_z` | 0.84 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=all starts | `sd_z` |  |
| `backtest.VTI.insample.unhedged.all_starts.frac_abs_z_gt_2` | 0.039 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.VTI.insample.unhedged.all_starts.frac_W_negative` | 0.058 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=all starts | `frac_W_negative` |  |
| `backtest.VTI.insample.unhedged.all_starts.mean_pred_P_W_negative` | 0.103 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.VTI.insample.unhedged.all_starts.historical_P_star` | 3.14 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=all starts | `historical_P_star` |  |
| `backtest.VTI.insample.unhedged.all_starts.worst_X` | -26.95 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=all starts | `worst_X` |  |
| `backtest.VTI.insample.unhedged.all_starts.mean_C` | 0.000 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=all starts | `mean_C` |  |
| `backtest.VTI.insample.unhedged.all_starts.worst_start` | 2008-05-01 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=all starts | `worst_start` |  |
| `backtest.VTI.insample.unhedged.January_starts_(non-overlapping).n_contracts` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.VTI.insample.unhedged.January_starts_(non-overlapping).n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.VTI.insample.unhedged.January_starts_(non-overlapping).mean_X` | -1.52 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.VTI.insample.unhedged.January_starts_(non-overlapping).sd_X` | 5.50 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.VTI.insample.unhedged.January_starts_(non-overlapping).mean_pred_sd_X` | 5.17 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.VTI.insample.unhedged.January_starts_(non-overlapping).realised_over_pred_sd` | 1.06 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.VTI.insample.unhedged.January_starts_(non-overlapping).mean_z` | -0.03 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.VTI.insample.unhedged.January_starts_(non-overlapping).sd_z` | 1.05 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.VTI.insample.unhedged.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.048 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.VTI.insample.unhedged.January_starts_(non-overlapping).frac_W_negative` | 0.095 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.VTI.insample.unhedged.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.097 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.VTI.insample.unhedged.January_starts_(non-overlapping).historical_P_star` | 4.40 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.VTI.insample.unhedged.January_starts_(non-overlapping).worst_X` | -24.48 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.VTI.insample.unhedged.January_starts_(non-overlapping).mean_C` | 0.000 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.VTI.insample.unhedged.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.VTI.insample.delta_k1.all_starts.n_contracts` | 257 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=all starts | `n_contracts` |  |
| `backtest.VTI.insample.delta_k1.all_starts.n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.VTI.insample.delta_k1.all_starts.mean_X` | -3.18 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=all starts | `mean_X` |  |
| `backtest.VTI.insample.delta_k1.all_starts.sd_X` | 2.61 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=all starts | `sd_X` |  |
| `backtest.VTI.insample.delta_k1.all_starts.mean_pred_sd_X` | 1.99 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.VTI.insample.delta_k1.all_starts.realised_over_pred_sd` | 1.31 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.VTI.insample.delta_k1.all_starts.mean_z` | -0.21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=all starts | `mean_z` |  |
| `backtest.VTI.insample.delta_k1.all_starts.sd_z` | 1.25 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=all starts | `sd_z` |  |
| `backtest.VTI.insample.delta_k1.all_starts.frac_abs_z_gt_2` | 0.105 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.VTI.insample.delta_k1.all_starts.frac_W_negative` | 0.319 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=all starts | `frac_W_negative` |  |
| `backtest.VTI.insample.delta_k1.all_starts.mean_pred_P_W_negative` | 0.274 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.VTI.insample.delta_k1.all_starts.historical_P_star` | 3.86 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=all starts | `historical_P_star` |  |
| `backtest.VTI.insample.delta_k1.all_starts.worst_X` | -13.46 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=all starts | `worst_X` |  |
| `backtest.VTI.insample.delta_k1.all_starts.mean_C` | 1.108 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=all starts | `mean_C` |  |
| `backtest.VTI.insample.delta_k1.all_starts.worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=all starts | `worst_start` |  |
| `backtest.VTI.insample.delta_k1.January_starts_(non-overlapping).n_contracts` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.VTI.insample.delta_k1.January_starts_(non-overlapping).n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.VTI.insample.delta_k1.January_starts_(non-overlapping).mean_X` | -3.72 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.VTI.insample.delta_k1.January_starts_(non-overlapping).sd_X` | 3.16 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.VTI.insample.delta_k1.January_starts_(non-overlapping).mean_pred_sd_X` | 1.93 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.VTI.insample.delta_k1.January_starts_(non-overlapping).realised_over_pred_sd` | 1.64 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.VTI.insample.delta_k1.January_starts_(non-overlapping).mean_z` | -0.54 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.VTI.insample.delta_k1.January_starts_(non-overlapping).sd_z` | 1.55 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.VTI.insample.delta_k1.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.190 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.VTI.insample.delta_k1.January_starts_(non-overlapping).frac_W_negative` | 0.429 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.VTI.insample.delta_k1.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.251 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.VTI.insample.delta_k1.January_starts_(non-overlapping).historical_P_star` | 4.67 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.VTI.insample.delta_k1.January_starts_(non-overlapping).worst_X` | -13.46 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.VTI.insample.delta_k1.January_starts_(non-overlapping).mean_C` | 1.247 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.VTI.insample.delta_k1.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.VTI.insample.delta_k3.all_starts.n_contracts` | 257 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=all starts | `n_contracts` |  |
| `backtest.VTI.insample.delta_k3.all_starts.n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.VTI.insample.delta_k3.all_starts.mean_X` | -2.71 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=all starts | `mean_X` |  |
| `backtest.VTI.insample.delta_k3.all_starts.sd_X` | 2.09 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=all starts | `sd_X` |  |
| `backtest.VTI.insample.delta_k3.all_starts.mean_pred_sd_X` | 1.92 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.VTI.insample.delta_k3.all_starts.realised_over_pred_sd` | 1.09 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.VTI.insample.delta_k3.all_starts.mean_z` | -0.21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=all starts | `mean_z` |  |
| `backtest.VTI.insample.delta_k3.all_starts.sd_z` | 1.03 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=all starts | `sd_z` |  |
| `backtest.VTI.insample.delta_k3.all_starts.frac_abs_z_gt_2` | 0.082 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.VTI.insample.delta_k3.all_starts.frac_W_negative` | 0.261 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=all starts | `frac_W_negative` |  |
| `backtest.VTI.insample.delta_k3.all_starts.mean_pred_P_W_negative` | 0.194 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.VTI.insample.delta_k3.all_starts.historical_P_star` | 3.14 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=all starts | `historical_P_star` |  |
| `backtest.VTI.insample.delta_k3.all_starts.worst_X` | -10.37 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=all starts | `worst_X` |  |
| `backtest.VTI.insample.delta_k3.all_starts.mean_C` | 0.716 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=all starts | `mean_C` |  |
| `backtest.VTI.insample.delta_k3.all_starts.worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=all starts | `worst_start` |  |
| `backtest.VTI.insample.delta_k3.January_starts_(non-overlapping).n_contracts` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.VTI.insample.delta_k3.January_starts_(non-overlapping).n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.VTI.insample.delta_k3.January_starts_(non-overlapping).mean_X` | -3.27 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.VTI.insample.delta_k3.January_starts_(non-overlapping).sd_X` | 2.72 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.VTI.insample.delta_k3.January_starts_(non-overlapping).mean_pred_sd_X` | 1.85 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.VTI.insample.delta_k3.January_starts_(non-overlapping).realised_over_pred_sd` | 1.47 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.VTI.insample.delta_k3.January_starts_(non-overlapping).mean_z` | -0.57 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.VTI.insample.delta_k3.January_starts_(non-overlapping).sd_z` | 1.41 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.VTI.insample.delta_k3.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.190 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.VTI.insample.delta_k3.January_starts_(non-overlapping).frac_W_negative` | 0.381 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.VTI.insample.delta_k3.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.172 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.VTI.insample.delta_k3.January_starts_(non-overlapping).historical_P_star` | 3.98 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.VTI.insample.delta_k3.January_starts_(non-overlapping).worst_X` | -10.37 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.VTI.insample.delta_k3.January_starts_(non-overlapping).mean_C` | 0.803 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.VTI.insample.delta_k3.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.VTI.insample.delta_k5.all_starts.n_contracts` | 257 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=all starts | `n_contracts` |  |
| `backtest.VTI.insample.delta_k5.all_starts.n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.VTI.insample.delta_k5.all_starts.mean_X` | -2.51 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=all starts | `mean_X` |  |
| `backtest.VTI.insample.delta_k5.all_starts.sd_X` | 2.00 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=all starts | `sd_X` |  |
| `backtest.VTI.insample.delta_k5.all_starts.mean_pred_sd_X` | 1.97 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.VTI.insample.delta_k5.all_starts.realised_over_pred_sd` | 1.01 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.VTI.insample.delta_k5.all_starts.mean_z` | -0.17 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=all starts | `mean_z` |  |
| `backtest.VTI.insample.delta_k5.all_starts.sd_z` | 0.94 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=all starts | `sd_z` |  |
| `backtest.VTI.insample.delta_k5.all_starts.frac_abs_z_gt_2` | 0.062 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.VTI.insample.delta_k5.all_starts.frac_W_negative` | 0.237 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=all starts | `frac_W_negative` |  |
| `backtest.VTI.insample.delta_k5.all_starts.mean_pred_P_W_negative` | 0.173 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.VTI.insample.delta_k5.all_starts.historical_P_star` | 2.91 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=all starts | `historical_P_star` |  |
| `backtest.VTI.insample.delta_k5.all_starts.worst_X` | -10.49 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=all starts | `worst_X` |  |
| `backtest.VTI.insample.delta_k5.all_starts.mean_C` | 0.576 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=all starts | `mean_C` |  |
| `backtest.VTI.insample.delta_k5.all_starts.worst_start` | 2008-02-01 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=all starts | `worst_start` |  |
| `backtest.VTI.insample.delta_k5.January_starts_(non-overlapping).n_contracts` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.VTI.insample.delta_k5.January_starts_(non-overlapping).n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.VTI.insample.delta_k5.January_starts_(non-overlapping).mean_X` | -3.00 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.VTI.insample.delta_k5.January_starts_(non-overlapping).sd_X` | 2.50 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.VTI.insample.delta_k5.January_starts_(non-overlapping).mean_pred_sd_X` | 1.89 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.VTI.insample.delta_k5.January_starts_(non-overlapping).realised_over_pred_sd` | 1.32 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.VTI.insample.delta_k5.January_starts_(non-overlapping).mean_z` | -0.49 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.VTI.insample.delta_k5.January_starts_(non-overlapping).sd_z` | 1.26 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.VTI.insample.delta_k5.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.095 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.VTI.insample.delta_k5.January_starts_(non-overlapping).frac_W_negative` | 0.333 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.VTI.insample.delta_k5.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.151 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.VTI.insample.delta_k5.January_starts_(non-overlapping).historical_P_star` | 3.59 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.VTI.insample.delta_k5.January_starts_(non-overlapping).worst_X` | -10.01 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.VTI.insample.delta_k5.January_starts_(non-overlapping).mean_C` | 0.652 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.VTI.insample.delta_k5.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.VTI.insample.ww_m0.75.all_starts.n_contracts` | 257 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=all starts | `n_contracts` |  |
| `backtest.VTI.insample.ww_m0.75.all_starts.n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.VTI.insample.ww_m0.75.all_starts.mean_X` | -2.16 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=all starts | `mean_X` |  |
| `backtest.VTI.insample.ww_m0.75.all_starts.sd_X` | 1.89 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=all starts | `sd_X` |  |
| `backtest.VTI.insample.ww_m0.75.all_starts.mean_pred_sd_X` | 2.01 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.VTI.insample.ww_m0.75.all_starts.realised_over_pred_sd` | 0.94 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.VTI.insample.ww_m0.75.all_starts.mean_z` | -0.16 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=all starts | `mean_z` |  |
| `backtest.VTI.insample.ww_m0.75.all_starts.sd_z` | 0.87 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=all starts | `sd_z` |  |
| `backtest.VTI.insample.ww_m0.75.all_starts.frac_abs_z_gt_2` | 0.058 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.VTI.insample.ww_m0.75.all_starts.frac_W_negative` | 0.148 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=all starts | `frac_W_negative` |  |
| `backtest.VTI.insample.ww_m0.75.all_starts.mean_pred_P_W_negative` | 0.151 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.VTI.insample.ww_m0.75.all_starts.historical_P_star` | 2.52 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=all starts | `historical_P_star` |  |
| `backtest.VTI.insample.ww_m0.75.all_starts.worst_X` | -9.97 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=all starts | `worst_X` |  |
| `backtest.VTI.insample.ww_m0.75.all_starts.mean_C` | 0.292 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=all starts | `mean_C` |  |
| `backtest.VTI.insample.ww_m0.75.all_starts.worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=all starts | `worst_start` |  |
| `backtest.VTI.insample.ww_m0.75.January_starts_(non-overlapping).n_contracts` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.VTI.insample.ww_m0.75.January_starts_(non-overlapping).n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.VTI.insample.ww_m0.75.January_starts_(non-overlapping).mean_X` | -2.52 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.VTI.insample.ww_m0.75.January_starts_(non-overlapping).sd_X` | 2.40 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.VTI.insample.ww_m0.75.January_starts_(non-overlapping).mean_pred_sd_X` | 1.93 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.VTI.insample.ww_m0.75.January_starts_(non-overlapping).realised_over_pred_sd` | 1.24 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.VTI.insample.ww_m0.75.January_starts_(non-overlapping).mean_z` | -0.40 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.VTI.insample.ww_m0.75.January_starts_(non-overlapping).sd_z` | 1.14 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.VTI.insample.ww_m0.75.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.095 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.VTI.insample.ww_m0.75.January_starts_(non-overlapping).frac_W_negative` | 0.238 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.VTI.insample.ww_m0.75.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.130 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.VTI.insample.ww_m0.75.January_starts_(non-overlapping).historical_P_star` | 3.07 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.VTI.insample.ww_m0.75.January_starts_(non-overlapping).worst_X` | -9.97 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.VTI.insample.ww_m0.75.January_starts_(non-overlapping).mean_C` | 0.328 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.VTI.insample.ww_m0.75.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.VTI.insample.ntb_network.all_starts.n_contracts` | 257 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=all starts | `n_contracts` |  |
| `backtest.VTI.insample.ntb_network.all_starts.n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.VTI.insample.ntb_network.all_starts.mean_X` | -2.51 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=all starts | `mean_X` |  |
| `backtest.VTI.insample.ntb_network.all_starts.sd_X` | 1.74 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=all starts | `sd_X` |  |
| `backtest.VTI.insample.ntb_network.all_starts.mean_pred_sd_X` | 1.88 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.VTI.insample.ntb_network.all_starts.realised_over_pred_sd` | 0.93 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.VTI.insample.ntb_network.all_starts.mean_z` | -0.37 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=all starts | `mean_z` |  |
| `backtest.VTI.insample.ntb_network.all_starts.sd_z` | 0.83 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=all starts | `sd_z` |  |
| `backtest.VTI.insample.ntb_network.all_starts.frac_abs_z_gt_2` | 0.066 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.VTI.insample.ntb_network.all_starts.frac_W_negative` | 0.218 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=all starts | `frac_W_negative` |  |
| `backtest.VTI.insample.ntb_network.all_starts.mean_pred_P_W_negative` | 0.147 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.VTI.insample.ntb_network.all_starts.historical_P_star` | 2.81 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=all starts | `historical_P_star` |  |
| `backtest.VTI.insample.ntb_network.all_starts.worst_X` | -9.28 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=all starts | `worst_X` |  |
| `backtest.VTI.insample.ntb_network.all_starts.mean_C` | 0.287 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=all starts | `mean_C` |  |
| `backtest.VTI.insample.ntb_network.all_starts.worst_start` | 2008-11-03 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=all starts | `worst_start` |  |
| `backtest.VTI.insample.ntb_network.January_starts_(non-overlapping).n_contracts` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.VTI.insample.ntb_network.January_starts_(non-overlapping).n_nonoverlapping_years` | 21 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.VTI.insample.ntb_network.January_starts_(non-overlapping).mean_X` | -2.73 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.VTI.insample.ntb_network.January_starts_(non-overlapping).sd_X` | 2.34 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.VTI.insample.ntb_network.January_starts_(non-overlapping).mean_pred_sd_X` | 1.81 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.VTI.insample.ntb_network.January_starts_(non-overlapping).realised_over_pred_sd` | 1.29 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.VTI.insample.ntb_network.January_starts_(non-overlapping).mean_z` | -0.56 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.VTI.insample.ntb_network.January_starts_(non-overlapping).sd_z` | 1.19 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.VTI.insample.ntb_network.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.143 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.VTI.insample.ntb_network.January_starts_(non-overlapping).frac_W_negative` | 0.238 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.VTI.insample.ntb_network.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.122 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.VTI.insample.ntb_network.January_starts_(non-overlapping).historical_P_star` | 3.25 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.VTI.insample.ntb_network.January_starts_(non-overlapping).worst_X` | -7.91 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.VTI.insample.ntb_network.January_starts_(non-overlapping).mean_C` | 0.306 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.VTI.insample.ntb_network.January_starts_(non-overlapping).worst_start` | 2009-01-02 | `backtest_summary.csv` | fund=VTI, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.VTI.oos.ntb_network_oos2015.all_starts.n_contracts` | 119 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `n_contracts` |  |
| `backtest.VTI.oos.ntb_network_oos2015.all_starts.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.ntb_network_oos2015.all_starts.mean_X` | -2.33 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `mean_X` |  |
| `backtest.VTI.oos.ntb_network_oos2015.all_starts.sd_X` | 1.46 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `sd_X` |  |
| `backtest.VTI.oos.ntb_network_oos2015.all_starts.mean_pred_sd_X` | 1.83 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.ntb_network_oos2015.all_starts.realised_over_pred_sd` | 0.80 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.ntb_network_oos2015.all_starts.mean_z` | -0.35 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `mean_z` |  |
| `backtest.VTI.oos.ntb_network_oos2015.all_starts.sd_z` | 0.78 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `sd_z` |  |
| `backtest.VTI.oos.ntb_network_oos2015.all_starts.frac_abs_z_gt_2` | 0.034 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.ntb_network_oos2015.all_starts.frac_W_negative` | 0.202 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `frac_W_negative` |  |
| `backtest.VTI.oos.ntb_network_oos2015.all_starts.mean_pred_P_W_negative` | 0.130 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.ntb_network_oos2015.all_starts.historical_P_star` | 2.54 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `historical_P_star` |  |
| `backtest.VTI.oos.ntb_network_oos2015.all_starts.worst_X` | -7.79 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `worst_X` |  |
| `backtest.VTI.oos.ntb_network_oos2015.all_starts.mean_C` | 0.278 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `mean_C` |  |
| `backtest.VTI.oos.ntb_network_oos2015.all_starts.worst_start` | 2020-02-03 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `worst_start` |  |
| `backtest.VTI.oos.ntb_network_oos2015.January_starts_(non-overlapping).n_contracts` | 10 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.VTI.oos.ntb_network_oos2015.January_starts_(non-overlapping).n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.ntb_network_oos2015.January_starts_(non-overlapping).mean_X` | -2.67 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.VTI.oos.ntb_network_oos2015.January_starts_(non-overlapping).sd_X` | 2.09 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.VTI.oos.ntb_network_oos2015.January_starts_(non-overlapping).mean_pred_sd_X` | 1.84 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.ntb_network_oos2015.January_starts_(non-overlapping).realised_over_pred_sd` | 1.14 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.ntb_network_oos2015.January_starts_(non-overlapping).mean_z` | -0.57 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.VTI.oos.ntb_network_oos2015.January_starts_(non-overlapping).sd_z` | 1.23 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.VTI.oos.ntb_network_oos2015.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.100 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.ntb_network_oos2015.January_starts_(non-overlapping).frac_W_negative` | 0.300 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.VTI.oos.ntb_network_oos2015.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.123 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.ntb_network_oos2015.January_starts_(non-overlapping).historical_P_star` | 3.07 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.VTI.oos.ntb_network_oos2015.January_starts_(non-overlapping).worst_X` | -7.69 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.VTI.oos.ntb_network_oos2015.January_starts_(non-overlapping).mean_C` | 0.314 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.VTI.oos.ntb_network_oos2015.January_starts_(non-overlapping).worst_start` | 2020-01-02 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.VTI.oos.ntb_network_oos2015.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.VTI.oos.ntb_network_oos2015.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.VTI.oos.ntb_network_oos2015.starts_from_2016-01-01.mean_X` | -2.33 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.VTI.oos.ntb_network_oos2015.starts_from_2016-01-01.sd_X` | 1.46 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.VTI.oos.ntb_network_oos2015.starts_from_2016-01-01.mean_pred_sd_X` | 1.83 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.VTI.oos.ntb_network_oos2015.starts_from_2016-01-01.realised_over_pred_sd` | 0.80 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.VTI.oos.ntb_network_oos2015.starts_from_2016-01-01.mean_z` | -0.35 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.VTI.oos.ntb_network_oos2015.starts_from_2016-01-01.sd_z` | 0.78 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.VTI.oos.ntb_network_oos2015.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.034 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.VTI.oos.ntb_network_oos2015.starts_from_2016-01-01.frac_W_negative` | 0.202 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.VTI.oos.ntb_network_oos2015.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.130 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.VTI.oos.ntb_network_oos2015.starts_from_2016-01-01.historical_P_star` | 2.54 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.VTI.oos.ntb_network_oos2015.starts_from_2016-01-01.worst_X` | -7.79 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.VTI.oos.ntb_network_oos2015.starts_from_2016-01-01.mean_C` | 0.278 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.VTI.oos.ntb_network_oos2015.starts_from_2016-01-01.worst_start` | 2020-02-03 | `backtest_summary.csv` | fund=VTI, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest.GLD.oos.unhedged.all_starts.n_contracts` | 216 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=all starts | `n_contracts` |  |
| `backtest.GLD.oos.unhedged.all_starts.n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.unhedged.all_starts.mean_X` | -0.37 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=all starts | `mean_X` |  |
| `backtest.GLD.oos.unhedged.all_starts.sd_X` | 1.88 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=all starts | `sd_X` |  |
| `backtest.GLD.oos.unhedged.all_starts.mean_pred_sd_X` | 3.91 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.unhedged.all_starts.realised_over_pred_sd` | 0.48 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.unhedged.all_starts.mean_z` | 0.25 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=all starts | `mean_z` |  |
| `backtest.GLD.oos.unhedged.all_starts.sd_z` | 0.56 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=all starts | `sd_z` |  |
| `backtest.GLD.oos.unhedged.all_starts.frac_abs_z_gt_2` | 0.019 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.unhedged.all_starts.frac_W_negative` | 0.042 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=all starts | `frac_W_negative` |  |
| `backtest.GLD.oos.unhedged.all_starts.mean_pred_P_W_negative` | 0.134 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.unhedged.all_starts.historical_P_star` | 0.72 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=all starts | `historical_P_star` |  |
| `backtest.GLD.oos.unhedged.all_starts.worst_X` | -13.52 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=all starts | `worst_X` |  |
| `backtest.GLD.oos.unhedged.all_starts.mean_C` | 0.000 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=all starts | `mean_C` |  |
| `backtest.GLD.oos.unhedged.all_starts.worst_start` | 2013-02-01 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=all starts | `worst_start` |  |
| `backtest.GLD.oos.unhedged.January_starts_(non-overlapping).n_contracts` | 18 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.GLD.oos.unhedged.January_starts_(non-overlapping).n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.unhedged.January_starts_(non-overlapping).mean_X` | -0.72 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.GLD.oos.unhedged.January_starts_(non-overlapping).sd_X` | 3.05 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.GLD.oos.unhedged.January_starts_(non-overlapping).mean_pred_sd_X` | 4.10 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.unhedged.January_starts_(non-overlapping).realised_over_pred_sd` | 0.74 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.unhedged.January_starts_(non-overlapping).mean_z` | 0.12 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.GLD.oos.unhedged.January_starts_(non-overlapping).sd_z` | 1.02 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.GLD.oos.unhedged.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.056 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.unhedged.January_starts_(non-overlapping).frac_W_negative` | 0.056 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.GLD.oos.unhedged.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.137 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.unhedged.January_starts_(non-overlapping).historical_P_star` | 1.60 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.GLD.oos.unhedged.January_starts_(non-overlapping).worst_X` | -12.93 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.GLD.oos.unhedged.January_starts_(non-overlapping).mean_C` | 0.000 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.GLD.oos.unhedged.January_starts_(non-overlapping).worst_start` | 2013-01-02 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.GLD.oos.unhedged.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.GLD.oos.unhedged.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.unhedged.starts_from_2016-01-01.mean_X` | 0.00 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.GLD.oos.unhedged.starts_from_2016-01-01.sd_X` | 0.00 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.GLD.oos.unhedged.starts_from_2016-01-01.mean_pred_sd_X` | 3.13 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.unhedged.starts_from_2016-01-01.realised_over_pred_sd` | 0.00 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.unhedged.starts_from_2016-01-01.mean_z` | 0.31 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.GLD.oos.unhedged.starts_from_2016-01-01.sd_z` | 0.04 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.GLD.oos.unhedged.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.000 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.unhedged.starts_from_2016-01-01.frac_W_negative` | 0.000 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.GLD.oos.unhedged.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.104 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.unhedged.starts_from_2016-01-01.historical_P_star` | -0.00 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.GLD.oos.unhedged.starts_from_2016-01-01.worst_X` | -0.00 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.GLD.oos.unhedged.starts_from_2016-01-01.mean_C` | 0.000 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.GLD.oos.unhedged.starts_from_2016-01-01.worst_start` | 2021-03-01 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest.GLD.oos.delta_k1.all_starts.n_contracts` | 216 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=all starts | `n_contracts` |  |
| `backtest.GLD.oos.delta_k1.all_starts.n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.delta_k1.all_starts.mean_X` | -2.13 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=all starts | `mean_X` |  |
| `backtest.GLD.oos.delta_k1.all_starts.sd_X` | 1.54 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=all starts | `sd_X` |  |
| `backtest.GLD.oos.delta_k1.all_starts.mean_pred_sd_X` | 1.55 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.delta_k1.all_starts.realised_over_pred_sd` | 0.99 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.delta_k1.all_starts.mean_z` | 0.34 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=all starts | `mean_z` |  |
| `backtest.GLD.oos.delta_k1.all_starts.sd_z` | 0.90 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=all starts | `sd_z` |  |
| `backtest.GLD.oos.delta_k1.all_starts.frac_abs_z_gt_2` | 0.046 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.delta_k1.all_starts.frac_W_negative` | 0.144 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=all starts | `frac_W_negative` |  |
| `backtest.GLD.oos.delta_k1.all_starts.mean_pred_P_W_negative` | 0.321 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.delta_k1.all_starts.historical_P_star` | 2.36 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=all starts | `historical_P_star` |  |
| `backtest.GLD.oos.delta_k1.all_starts.worst_X` | -9.09 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=all starts | `worst_X` |  |
| `backtest.GLD.oos.delta_k1.all_starts.mean_C` | 0.850 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=all starts | `mean_C` |  |
| `backtest.GLD.oos.delta_k1.all_starts.worst_start` | 2008-03-03 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=all starts | `worst_start` |  |
| `backtest.GLD.oos.delta_k1.January_starts_(non-overlapping).n_contracts` | 18 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.GLD.oos.delta_k1.January_starts_(non-overlapping).n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.delta_k1.January_starts_(non-overlapping).mean_X` | -2.08 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.GLD.oos.delta_k1.January_starts_(non-overlapping).sd_X` | 1.19 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.GLD.oos.delta_k1.January_starts_(non-overlapping).mean_pred_sd_X` | 1.58 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.delta_k1.January_starts_(non-overlapping).realised_over_pred_sd` | 0.75 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.delta_k1.January_starts_(non-overlapping).mean_z` | 0.37 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.GLD.oos.delta_k1.January_starts_(non-overlapping).sd_z` | 0.87 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.GLD.oos.delta_k1.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.056 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.delta_k1.January_starts_(non-overlapping).frac_W_negative` | 0.222 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.GLD.oos.delta_k1.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.339 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.delta_k1.January_starts_(non-overlapping).historical_P_star` | 2.22 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.GLD.oos.delta_k1.January_starts_(non-overlapping).worst_X` | -5.45 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.GLD.oos.delta_k1.January_starts_(non-overlapping).mean_C` | 0.757 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.GLD.oos.delta_k1.January_starts_(non-overlapping).worst_start` | 2013-01-02 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.GLD.oos.delta_k1.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.GLD.oos.delta_k1.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.delta_k1.starts_from_2016-01-01.mean_X` | -1.34 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.GLD.oos.delta_k1.starts_from_2016-01-01.sd_X` | 0.64 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.GLD.oos.delta_k1.starts_from_2016-01-01.mean_pred_sd_X` | 1.46 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.delta_k1.starts_from_2016-01-01.realised_over_pred_sd` | 0.44 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.delta_k1.starts_from_2016-01-01.mean_z` | 0.52 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.GLD.oos.delta_k1.starts_from_2016-01-01.sd_z` | 0.44 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.GLD.oos.delta_k1.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.000 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.delta_k1.starts_from_2016-01-01.frac_W_negative` | 0.034 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.GLD.oos.delta_k1.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.186 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.delta_k1.starts_from_2016-01-01.historical_P_star` | 1.38 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.GLD.oos.delta_k1.starts_from_2016-01-01.worst_X` | -3.39 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.GLD.oos.delta_k1.starts_from_2016-01-01.mean_C` | 0.585 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.GLD.oos.delta_k1.starts_from_2016-01-01.worst_start` | 2020-03-02 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest.GLD.oos.delta_k3.all_starts.n_contracts` | 216 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=all starts | `n_contracts` |  |
| `backtest.GLD.oos.delta_k3.all_starts.n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.delta_k3.all_starts.mean_X` | -1.84 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=all starts | `mean_X` |  |
| `backtest.GLD.oos.delta_k3.all_starts.sd_X` | 1.47 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=all starts | `sd_X` |  |
| `backtest.GLD.oos.delta_k3.all_starts.mean_pred_sd_X` | 1.50 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.delta_k3.all_starts.realised_over_pred_sd` | 0.98 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.delta_k3.all_starts.mean_z` | 0.25 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=all starts | `mean_z` |  |
| `backtest.GLD.oos.delta_k3.all_starts.sd_z` | 0.87 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=all starts | `sd_z` |  |
| `backtest.GLD.oos.delta_k3.all_starts.frac_abs_z_gt_2` | 0.046 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.delta_k3.all_starts.frac_W_negative` | 0.120 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=all starts | `frac_W_negative` |  |
| `backtest.GLD.oos.delta_k3.all_starts.mean_pred_P_W_negative` | 0.243 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.delta_k3.all_starts.historical_P_star` | 2.06 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=all starts | `historical_P_star` |  |
| `backtest.GLD.oos.delta_k3.all_starts.worst_X` | -8.41 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=all starts | `worst_X` |  |
| `backtest.GLD.oos.delta_k3.all_starts.mean_C` | 0.560 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=all starts | `mean_C` |  |
| `backtest.GLD.oos.delta_k3.all_starts.worst_start` | 2008-02-01 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=all starts | `worst_start` |  |
| `backtest.GLD.oos.delta_k3.January_starts_(non-overlapping).n_contracts` | 18 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.GLD.oos.delta_k3.January_starts_(non-overlapping).n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.delta_k3.January_starts_(non-overlapping).mean_X` | -1.81 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.GLD.oos.delta_k3.January_starts_(non-overlapping).sd_X` | 1.11 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.GLD.oos.delta_k3.January_starts_(non-overlapping).mean_pred_sd_X` | 1.53 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.delta_k3.January_starts_(non-overlapping).realised_over_pred_sd` | 0.72 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.delta_k3.January_starts_(non-overlapping).mean_z` | 0.26 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.GLD.oos.delta_k3.January_starts_(non-overlapping).sd_z` | 0.89 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.GLD.oos.delta_k3.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.056 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.delta_k3.January_starts_(non-overlapping).frac_W_negative` | 0.111 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.GLD.oos.delta_k3.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.264 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.delta_k3.January_starts_(non-overlapping).historical_P_star` | 1.93 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.GLD.oos.delta_k3.January_starts_(non-overlapping).worst_X` | -4.70 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.GLD.oos.delta_k3.January_starts_(non-overlapping).mean_C` | 0.504 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.GLD.oos.delta_k3.January_starts_(non-overlapping).worst_start` | 2013-01-02 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.GLD.oos.delta_k3.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.GLD.oos.delta_k3.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.delta_k3.starts_from_2016-01-01.mean_X` | -1.16 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.GLD.oos.delta_k3.starts_from_2016-01-01.sd_X` | 0.63 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.GLD.oos.delta_k3.starts_from_2016-01-01.mean_pred_sd_X` | 1.36 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.delta_k3.starts_from_2016-01-01.realised_over_pred_sd` | 0.46 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.delta_k3.starts_from_2016-01-01.mean_z` | 0.40 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.GLD.oos.delta_k3.starts_from_2016-01-01.sd_z` | 0.49 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.GLD.oos.delta_k3.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.000 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.delta_k3.starts_from_2016-01-01.frac_W_negative` | 0.025 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.GLD.oos.delta_k3.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.127 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.delta_k3.starts_from_2016-01-01.historical_P_star` | 1.20 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.GLD.oos.delta_k3.starts_from_2016-01-01.worst_X` | -3.25 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.GLD.oos.delta_k3.starts_from_2016-01-01.mean_C` | 0.386 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.GLD.oos.delta_k3.starts_from_2016-01-01.worst_start` | 2020-03-02 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest.GLD.oos.delta_k5.all_starts.n_contracts` | 216 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=all starts | `n_contracts` |  |
| `backtest.GLD.oos.delta_k5.all_starts.n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.delta_k5.all_starts.mean_X` | -1.75 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=all starts | `mean_X` |  |
| `backtest.GLD.oos.delta_k5.all_starts.sd_X` | 1.40 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=all starts | `sd_X` |  |
| `backtest.GLD.oos.delta_k5.all_starts.mean_pred_sd_X` | 1.53 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.delta_k5.all_starts.realised_over_pred_sd` | 0.92 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.delta_k5.all_starts.mean_z` | 0.22 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=all starts | `mean_z` |  |
| `backtest.GLD.oos.delta_k5.all_starts.sd_z` | 0.82 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=all starts | `sd_z` |  |
| `backtest.GLD.oos.delta_k5.all_starts.frac_abs_z_gt_2` | 0.042 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.delta_k5.all_starts.frac_W_negative` | 0.120 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=all starts | `frac_W_negative` |  |
| `backtest.GLD.oos.delta_k5.all_starts.mean_pred_P_W_negative` | 0.225 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.delta_k5.all_starts.historical_P_star` | 1.94 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=all starts | `historical_P_star` |  |
| `backtest.GLD.oos.delta_k5.all_starts.worst_X` | -7.30 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=all starts | `worst_X` |  |
| `backtest.GLD.oos.delta_k5.all_starts.mean_C` | 0.479 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=all starts | `mean_C` |  |
| `backtest.GLD.oos.delta_k5.all_starts.worst_start` | 2008-11-03 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=all starts | `worst_start` |  |
| `backtest.GLD.oos.delta_k5.January_starts_(non-overlapping).n_contracts` | 18 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.GLD.oos.delta_k5.January_starts_(non-overlapping).n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.delta_k5.January_starts_(non-overlapping).mean_X` | -1.74 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.GLD.oos.delta_k5.January_starts_(non-overlapping).sd_X` | 1.21 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.GLD.oos.delta_k5.January_starts_(non-overlapping).mean_pred_sd_X` | 1.57 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.delta_k5.January_starts_(non-overlapping).realised_over_pred_sd` | 0.77 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.delta_k5.January_starts_(non-overlapping).mean_z` | 0.19 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.GLD.oos.delta_k5.January_starts_(non-overlapping).sd_z` | 1.00 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.GLD.oos.delta_k5.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.111 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.delta_k5.January_starts_(non-overlapping).frac_W_negative` | 0.111 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.GLD.oos.delta_k5.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.246 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.delta_k5.January_starts_(non-overlapping).historical_P_star` | 1.88 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.GLD.oos.delta_k5.January_starts_(non-overlapping).worst_X` | -5.13 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.GLD.oos.delta_k5.January_starts_(non-overlapping).mean_C` | 0.426 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.GLD.oos.delta_k5.January_starts_(non-overlapping).worst_start` | 2013-01-02 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.GLD.oos.delta_k5.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.GLD.oos.delta_k5.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.delta_k5.starts_from_2016-01-01.mean_X` | -1.12 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.GLD.oos.delta_k5.starts_from_2016-01-01.sd_X` | 0.64 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.GLD.oos.delta_k5.starts_from_2016-01-01.mean_pred_sd_X` | 1.37 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.delta_k5.starts_from_2016-01-01.realised_over_pred_sd` | 0.47 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.delta_k5.starts_from_2016-01-01.mean_z` | 0.33 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.GLD.oos.delta_k5.starts_from_2016-01-01.sd_z` | 0.49 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.GLD.oos.delta_k5.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.008 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.delta_k5.starts_from_2016-01-01.frac_W_negative` | 0.025 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.GLD.oos.delta_k5.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.114 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.delta_k5.starts_from_2016-01-01.historical_P_star` | 1.16 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.GLD.oos.delta_k5.starts_from_2016-01-01.worst_X` | -3.49 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.GLD.oos.delta_k5.starts_from_2016-01-01.mean_C` | 0.334 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.GLD.oos.delta_k5.starts_from_2016-01-01.worst_start` | 2020-03-02 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest.GLD.oos.ww_m1.all_starts.n_contracts` | 216 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=all starts | `n_contracts` |  |
| `backtest.GLD.oos.ww_m1.all_starts.n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.ww_m1.all_starts.mean_X` | -1.37 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=all starts | `mean_X` |  |
| `backtest.GLD.oos.ww_m1.all_starts.sd_X` | 1.50 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=all starts | `sd_X` |  |
| `backtest.GLD.oos.ww_m1.all_starts.mean_pred_sd_X` | 1.71 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.ww_m1.all_starts.realised_over_pred_sd` | 0.88 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.ww_m1.all_starts.mean_z` | 0.19 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=all starts | `mean_z` |  |
| `backtest.GLD.oos.ww_m1.all_starts.sd_z` | 0.79 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=all starts | `sd_z` |  |
| `backtest.GLD.oos.ww_m1.all_starts.frac_abs_z_gt_2` | 0.028 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.ww_m1.all_starts.frac_W_negative` | 0.097 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=all starts | `frac_W_negative` |  |
| `backtest.GLD.oos.ww_m1.all_starts.mean_pred_P_W_negative` | 0.202 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.ww_m1.all_starts.historical_P_star` | 1.59 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=all starts | `historical_P_star` |  |
| `backtest.GLD.oos.ww_m1.all_starts.worst_X` | -7.04 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=all starts | `worst_X` |  |
| `backtest.GLD.oos.ww_m1.all_starts.mean_C` | 0.201 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=all starts | `mean_C` |  |
| `backtest.GLD.oos.ww_m1.all_starts.worst_start` | 2008-03-03 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=all starts | `worst_start` |  |
| `backtest.GLD.oos.ww_m1.January_starts_(non-overlapping).n_contracts` | 18 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.GLD.oos.ww_m1.January_starts_(non-overlapping).n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.ww_m1.January_starts_(non-overlapping).mean_X` | -1.33 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.GLD.oos.ww_m1.January_starts_(non-overlapping).sd_X` | 1.49 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.GLD.oos.ww_m1.January_starts_(non-overlapping).mean_pred_sd_X` | 1.74 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.ww_m1.January_starts_(non-overlapping).realised_over_pred_sd` | 0.86 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.ww_m1.January_starts_(non-overlapping).mean_z` | 0.21 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.GLD.oos.ww_m1.January_starts_(non-overlapping).sd_z` | 0.94 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.GLD.oos.ww_m1.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.056 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.ww_m1.January_starts_(non-overlapping).frac_W_negative` | 0.111 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.GLD.oos.ww_m1.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.227 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.ww_m1.January_starts_(non-overlapping).historical_P_star` | 1.54 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.GLD.oos.ww_m1.January_starts_(non-overlapping).worst_X` | -5.47 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.GLD.oos.ww_m1.January_starts_(non-overlapping).mean_C` | 0.184 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.GLD.oos.ww_m1.January_starts_(non-overlapping).worst_start` | 2013-01-02 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.GLD.oos.ww_m1.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.GLD.oos.ww_m1.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.ww_m1.starts_from_2016-01-01.mean_X` | -0.78 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.GLD.oos.ww_m1.starts_from_2016-01-01.sd_X` | 0.63 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.GLD.oos.ww_m1.starts_from_2016-01-01.mean_pred_sd_X` | 1.53 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.ww_m1.starts_from_2016-01-01.realised_over_pred_sd` | 0.41 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.ww_m1.starts_from_2016-01-01.mean_z` | 0.28 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.GLD.oos.ww_m1.starts_from_2016-01-01.sd_z` | 0.41 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.GLD.oos.ww_m1.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.000 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.ww_m1.starts_from_2016-01-01.frac_W_negative` | 0.000 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.GLD.oos.ww_m1.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.108 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.ww_m1.starts_from_2016-01-01.historical_P_star` | 0.82 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.GLD.oos.ww_m1.starts_from_2016-01-01.worst_X` | -2.95 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.GLD.oos.ww_m1.starts_from_2016-01-01.mean_C` | 0.115 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.GLD.oos.ww_m1.starts_from_2016-01-01.worst_start` | 2020-03-02 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ww_m1, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest.GLD.insample.unhedged.all_starts.n_contracts` | 216 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=all starts | `n_contracts` |  |
| `backtest.GLD.insample.unhedged.all_starts.n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.GLD.insample.unhedged.all_starts.mean_X` | -0.37 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=all starts | `mean_X` |  |
| `backtest.GLD.insample.unhedged.all_starts.sd_X` | 1.88 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=all starts | `sd_X` |  |
| `backtest.GLD.insample.unhedged.all_starts.mean_pred_sd_X` | 3.75 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.GLD.insample.unhedged.all_starts.realised_over_pred_sd` | 0.50 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.GLD.insample.unhedged.all_starts.mean_z` | 0.23 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=all starts | `mean_z` |  |
| `backtest.GLD.insample.unhedged.all_starts.sd_z` | 0.57 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=all starts | `sd_z` |  |
| `backtest.GLD.insample.unhedged.all_starts.frac_abs_z_gt_2` | 0.023 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.GLD.insample.unhedged.all_starts.frac_W_negative` | 0.042 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=all starts | `frac_W_negative` |  |
| `backtest.GLD.insample.unhedged.all_starts.mean_pred_P_W_negative` | 0.123 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.GLD.insample.unhedged.all_starts.historical_P_star` | 0.72 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=all starts | `historical_P_star` |  |
| `backtest.GLD.insample.unhedged.all_starts.worst_X` | -13.52 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=all starts | `worst_X` |  |
| `backtest.GLD.insample.unhedged.all_starts.mean_C` | 0.000 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=all starts | `mean_C` |  |
| `backtest.GLD.insample.unhedged.all_starts.worst_start` | 2013-02-01 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=all starts | `worst_start` |  |
| `backtest.GLD.insample.unhedged.January_starts_(non-overlapping).n_contracts` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.GLD.insample.unhedged.January_starts_(non-overlapping).n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.GLD.insample.unhedged.January_starts_(non-overlapping).mean_X` | -0.65 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.GLD.insample.unhedged.January_starts_(non-overlapping).sd_X` | 2.78 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.GLD.insample.unhedged.January_starts_(non-overlapping).mean_pred_sd_X` | 3.83 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.GLD.insample.unhedged.January_starts_(non-overlapping).realised_over_pred_sd` | 0.72 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.GLD.insample.unhedged.January_starts_(non-overlapping).mean_z` | 0.13 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.GLD.insample.unhedged.January_starts_(non-overlapping).sd_z` | 0.90 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.GLD.insample.unhedged.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.056 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.GLD.insample.unhedged.January_starts_(non-overlapping).frac_W_negative` | 0.056 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.GLD.insample.unhedged.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.127 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.GLD.insample.unhedged.January_starts_(non-overlapping).historical_P_star` | 1.38 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.GLD.insample.unhedged.January_starts_(non-overlapping).worst_X` | -11.78 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.GLD.insample.unhedged.January_starts_(non-overlapping).mean_C` | 0.000 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.GLD.insample.unhedged.January_starts_(non-overlapping).worst_start` | 2013-01-02 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.GLD.insample.delta_k1.all_starts.n_contracts` | 216 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=all starts | `n_contracts` |  |
| `backtest.GLD.insample.delta_k1.all_starts.n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.GLD.insample.delta_k1.all_starts.mean_X` | -2.15 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=all starts | `mean_X` |  |
| `backtest.GLD.insample.delta_k1.all_starts.sd_X` | 1.57 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=all starts | `sd_X` |  |
| `backtest.GLD.insample.delta_k1.all_starts.mean_pred_sd_X` | 1.59 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.GLD.insample.delta_k1.all_starts.realised_over_pred_sd` | 0.99 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.GLD.insample.delta_k1.all_starts.mean_z` | 0.24 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=all starts | `mean_z` |  |
| `backtest.GLD.insample.delta_k1.all_starts.sd_z` | 0.87 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=all starts | `sd_z` |  |
| `backtest.GLD.insample.delta_k1.all_starts.frac_abs_z_gt_2` | 0.056 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.GLD.insample.delta_k1.all_starts.frac_W_negative` | 0.139 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=all starts | `frac_W_negative` |  |
| `backtest.GLD.insample.delta_k1.all_starts.mean_pred_P_W_negative` | 0.266 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.GLD.insample.delta_k1.all_starts.historical_P_star` | 2.39 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=all starts | `historical_P_star` |  |
| `backtest.GLD.insample.delta_k1.all_starts.worst_X` | -9.95 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=all starts | `worst_X` |  |
| `backtest.GLD.insample.delta_k1.all_starts.mean_C` | 0.860 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=all starts | `mean_C` |  |
| `backtest.GLD.insample.delta_k1.all_starts.worst_start` | 2008-03-03 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=all starts | `worst_start` |  |
| `backtest.GLD.insample.delta_k1.January_starts_(non-overlapping).n_contracts` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.GLD.insample.delta_k1.January_starts_(non-overlapping).n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.GLD.insample.delta_k1.January_starts_(non-overlapping).mean_X` | -2.02 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.GLD.insample.delta_k1.January_starts_(non-overlapping).sd_X` | 1.14 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.GLD.insample.delta_k1.January_starts_(non-overlapping).mean_pred_sd_X` | 1.60 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.GLD.insample.delta_k1.January_starts_(non-overlapping).realised_over_pred_sd` | 0.71 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.GLD.insample.delta_k1.January_starts_(non-overlapping).mean_z` | 0.29 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.GLD.insample.delta_k1.January_starts_(non-overlapping).sd_z` | 0.83 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.GLD.insample.delta_k1.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.056 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.GLD.insample.delta_k1.January_starts_(non-overlapping).frac_W_negative` | 0.167 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.GLD.insample.delta_k1.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.279 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.GLD.insample.delta_k1.January_starts_(non-overlapping).historical_P_star` | 2.14 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.GLD.insample.delta_k1.January_starts_(non-overlapping).worst_X` | -5.51 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.GLD.insample.delta_k1.January_starts_(non-overlapping).mean_C` | 0.754 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.GLD.insample.delta_k1.January_starts_(non-overlapping).worst_start` | 2013-01-02 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.GLD.insample.delta_k3.all_starts.n_contracts` | 216 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=all starts | `n_contracts` |  |
| `backtest.GLD.insample.delta_k3.all_starts.n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.GLD.insample.delta_k3.all_starts.mean_X` | -1.85 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=all starts | `mean_X` |  |
| `backtest.GLD.insample.delta_k3.all_starts.sd_X` | 1.48 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=all starts | `sd_X` |  |
| `backtest.GLD.insample.delta_k3.all_starts.mean_pred_sd_X` | 1.53 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.GLD.insample.delta_k3.all_starts.realised_over_pred_sd` | 0.97 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.GLD.insample.delta_k3.all_starts.mean_z` | 0.16 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=all starts | `mean_z` |  |
| `backtest.GLD.insample.delta_k3.all_starts.sd_z` | 0.84 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=all starts | `sd_z` |  |
| `backtest.GLD.insample.delta_k3.all_starts.frac_abs_z_gt_2` | 0.051 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.GLD.insample.delta_k3.all_starts.frac_W_negative` | 0.120 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=all starts | `frac_W_negative` |  |
| `backtest.GLD.insample.delta_k3.all_starts.mean_pred_P_W_negative` | 0.196 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.GLD.insample.delta_k3.all_starts.historical_P_star` | 2.07 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=all starts | `historical_P_star` |  |
| `backtest.GLD.insample.delta_k3.all_starts.worst_X` | -9.12 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=all starts | `worst_X` |  |
| `backtest.GLD.insample.delta_k3.all_starts.mean_C` | 0.564 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=all starts | `mean_C` |  |
| `backtest.GLD.insample.delta_k3.all_starts.worst_start` | 2008-02-01 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=all starts | `worst_start` |  |
| `backtest.GLD.insample.delta_k3.January_starts_(non-overlapping).n_contracts` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.GLD.insample.delta_k3.January_starts_(non-overlapping).n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.GLD.insample.delta_k3.January_starts_(non-overlapping).mean_X` | -1.74 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.GLD.insample.delta_k3.January_starts_(non-overlapping).sd_X` | 1.05 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.GLD.insample.delta_k3.January_starts_(non-overlapping).mean_pred_sd_X` | 1.54 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.GLD.insample.delta_k3.January_starts_(non-overlapping).realised_over_pred_sd` | 0.68 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.GLD.insample.delta_k3.January_starts_(non-overlapping).mean_z` | 0.20 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.GLD.insample.delta_k3.January_starts_(non-overlapping).sd_z` | 0.84 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.GLD.insample.delta_k3.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.056 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.GLD.insample.delta_k3.January_starts_(non-overlapping).frac_W_negative` | 0.111 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.GLD.insample.delta_k3.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.208 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.GLD.insample.delta_k3.January_starts_(non-overlapping).historical_P_star` | 1.85 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.GLD.insample.delta_k3.January_starts_(non-overlapping).worst_X` | -4.77 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.GLD.insample.delta_k3.January_starts_(non-overlapping).mean_C` | 0.498 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.GLD.insample.delta_k3.January_starts_(non-overlapping).worst_start` | 2013-01-02 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.GLD.insample.delta_k5.all_starts.n_contracts` | 216 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=all starts | `n_contracts` |  |
| `backtest.GLD.insample.delta_k5.all_starts.n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.GLD.insample.delta_k5.all_starts.mean_X` | -1.76 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=all starts | `mean_X` |  |
| `backtest.GLD.insample.delta_k5.all_starts.sd_X` | 1.41 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=all starts | `sd_X` |  |
| `backtest.GLD.insample.delta_k5.all_starts.mean_pred_sd_X` | 1.56 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.GLD.insample.delta_k5.all_starts.realised_over_pred_sd` | 0.90 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.GLD.insample.delta_k5.all_starts.mean_z` | 0.12 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=all starts | `mean_z` |  |
| `backtest.GLD.insample.delta_k5.all_starts.sd_z` | 0.82 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=all starts | `sd_z` |  |
| `backtest.GLD.insample.delta_k5.all_starts.frac_abs_z_gt_2` | 0.051 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.GLD.insample.delta_k5.all_starts.frac_W_negative` | 0.116 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=all starts | `frac_W_negative` |  |
| `backtest.GLD.insample.delta_k5.all_starts.mean_pred_P_W_negative` | 0.181 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.GLD.insample.delta_k5.all_starts.historical_P_star` | 1.96 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=all starts | `historical_P_star` |  |
| `backtest.GLD.insample.delta_k5.all_starts.worst_X` | -7.84 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=all starts | `worst_X` |  |
| `backtest.GLD.insample.delta_k5.all_starts.mean_C` | 0.480 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=all starts | `mean_C` |  |
| `backtest.GLD.insample.delta_k5.all_starts.worst_start` | 2008-03-03 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=all starts | `worst_start` |  |
| `backtest.GLD.insample.delta_k5.January_starts_(non-overlapping).n_contracts` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.GLD.insample.delta_k5.January_starts_(non-overlapping).n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.GLD.insample.delta_k5.January_starts_(non-overlapping).mean_X` | -1.67 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.GLD.insample.delta_k5.January_starts_(non-overlapping).sd_X` | 1.17 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.GLD.insample.delta_k5.January_starts_(non-overlapping).mean_pred_sd_X` | 1.56 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.GLD.insample.delta_k5.January_starts_(non-overlapping).realised_over_pred_sd` | 0.75 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.GLD.insample.delta_k5.January_starts_(non-overlapping).mean_z` | 0.14 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.GLD.insample.delta_k5.January_starts_(non-overlapping).sd_z` | 0.97 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.GLD.insample.delta_k5.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.056 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.GLD.insample.delta_k5.January_starts_(non-overlapping).frac_W_negative` | 0.111 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.GLD.insample.delta_k5.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.193 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.GLD.insample.delta_k5.January_starts_(non-overlapping).historical_P_star` | 1.80 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.GLD.insample.delta_k5.January_starts_(non-overlapping).worst_X` | -5.22 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.GLD.insample.delta_k5.January_starts_(non-overlapping).mean_C` | 0.420 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.GLD.insample.delta_k5.January_starts_(non-overlapping).worst_start` | 2013-01-02 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.GLD.insample.ww_m1.all_starts.n_contracts` | 216 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=all starts | `n_contracts` |  |
| `backtest.GLD.insample.ww_m1.all_starts.n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.GLD.insample.ww_m1.all_starts.mean_X` | -1.38 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=all starts | `mean_X` |  |
| `backtest.GLD.insample.ww_m1.all_starts.sd_X` | 1.46 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=all starts | `sd_X` |  |
| `backtest.GLD.insample.ww_m1.all_starts.mean_pred_sd_X` | 1.72 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.GLD.insample.ww_m1.all_starts.realised_over_pred_sd` | 0.85 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.GLD.insample.ww_m1.all_starts.mean_z` | 0.11 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=all starts | `mean_z` |  |
| `backtest.GLD.insample.ww_m1.all_starts.sd_z` | 0.78 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=all starts | `sd_z` |  |
| `backtest.GLD.insample.ww_m1.all_starts.frac_abs_z_gt_2` | 0.028 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.GLD.insample.ww_m1.all_starts.frac_W_negative` | 0.097 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=all starts | `frac_W_negative` |  |
| `backtest.GLD.insample.ww_m1.all_starts.mean_pred_P_W_negative` | 0.162 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.GLD.insample.ww_m1.all_starts.historical_P_star` | 1.59 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=all starts | `historical_P_star` |  |
| `backtest.GLD.insample.ww_m1.all_starts.worst_X` | -7.52 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=all starts | `worst_X` |  |
| `backtest.GLD.insample.ww_m1.all_starts.mean_C` | 0.195 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=all starts | `mean_C` |  |
| `backtest.GLD.insample.ww_m1.all_starts.worst_start` | 2008-03-03 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=all starts | `worst_start` |  |
| `backtest.GLD.insample.ww_m1.January_starts_(non-overlapping).n_contracts` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.GLD.insample.ww_m1.January_starts_(non-overlapping).n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.GLD.insample.ww_m1.January_starts_(non-overlapping).mean_X` | -1.24 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.GLD.insample.ww_m1.January_starts_(non-overlapping).sd_X` | 1.40 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.GLD.insample.ww_m1.January_starts_(non-overlapping).mean_pred_sd_X` | 1.73 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.GLD.insample.ww_m1.January_starts_(non-overlapping).realised_over_pred_sd` | 0.81 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.GLD.insample.ww_m1.January_starts_(non-overlapping).mean_z` | 0.18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.GLD.insample.ww_m1.January_starts_(non-overlapping).sd_z` | 0.92 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.GLD.insample.ww_m1.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.056 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.GLD.insample.ww_m1.January_starts_(non-overlapping).frac_W_negative` | 0.056 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.GLD.insample.ww_m1.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.171 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.GLD.insample.ww_m1.January_starts_(non-overlapping).historical_P_star` | 1.42 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.GLD.insample.ww_m1.January_starts_(non-overlapping).worst_X` | -5.40 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.GLD.insample.ww_m1.January_starts_(non-overlapping).mean_C` | 0.171 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.GLD.insample.ww_m1.January_starts_(non-overlapping).worst_start` | 2013-01-02 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ww_m1, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.GLD.insample.ntb_network.all_starts.n_contracts` | 216 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=all starts | `n_contracts` |  |
| `backtest.GLD.insample.ntb_network.all_starts.n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.GLD.insample.ntb_network.all_starts.mean_X` | -1.21 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=all starts | `mean_X` |  |
| `backtest.GLD.insample.ntb_network.all_starts.sd_X` | 1.43 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=all starts | `sd_X` |  |
| `backtest.GLD.insample.ntb_network.all_starts.mean_pred_sd_X` | 1.81 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.GLD.insample.ntb_network.all_starts.realised_over_pred_sd` | 0.79 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.GLD.insample.ntb_network.all_starts.mean_z` | 0.16 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=all starts | `mean_z` |  |
| `backtest.GLD.insample.ntb_network.all_starts.sd_z` | 0.72 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=all starts | `sd_z` |  |
| `backtest.GLD.insample.ntb_network.all_starts.frac_abs_z_gt_2` | 0.032 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.GLD.insample.ntb_network.all_starts.frac_W_negative` | 0.079 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=all starts | `frac_W_negative` |  |
| `backtest.GLD.insample.ntb_network.all_starts.mean_pred_P_W_negative` | 0.149 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.GLD.insample.ntb_network.all_starts.historical_P_star` | 1.42 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=all starts | `historical_P_star` |  |
| `backtest.GLD.insample.ntb_network.all_starts.worst_X` | -8.28 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=all starts | `worst_X` |  |
| `backtest.GLD.insample.ntb_network.all_starts.mean_C` | 0.158 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=all starts | `mean_C` |  |
| `backtest.GLD.insample.ntb_network.all_starts.worst_start` | 2012-07-02 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=all starts | `worst_start` |  |
| `backtest.GLD.insample.ntb_network.January_starts_(non-overlapping).n_contracts` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.GLD.insample.ntb_network.January_starts_(non-overlapping).n_nonoverlapping_years` | 18 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.GLD.insample.ntb_network.January_starts_(non-overlapping).mean_X` | -1.12 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.GLD.insample.ntb_network.January_starts_(non-overlapping).sd_X` | 1.43 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.GLD.insample.ntb_network.January_starts_(non-overlapping).mean_pred_sd_X` | 1.82 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.GLD.insample.ntb_network.January_starts_(non-overlapping).realised_over_pred_sd` | 0.79 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.GLD.insample.ntb_network.January_starts_(non-overlapping).mean_z` | 0.19 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.GLD.insample.ntb_network.January_starts_(non-overlapping).sd_z` | 0.91 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.GLD.insample.ntb_network.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.056 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.GLD.insample.ntb_network.January_starts_(non-overlapping).frac_W_negative` | 0.056 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.GLD.insample.ntb_network.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.159 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.GLD.insample.ntb_network.January_starts_(non-overlapping).historical_P_star` | 1.31 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.GLD.insample.ntb_network.January_starts_(non-overlapping).worst_X` | -5.92 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.GLD.insample.ntb_network.January_starts_(non-overlapping).mean_C` | 0.130 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.GLD.insample.ntb_network.January_starts_(non-overlapping).worst_start` | 2013-01-02 | `backtest_summary.csv` | fund=GLD, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.GLD.oos.ntb_network_oos2015.all_starts.n_contracts` | 119 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `n_contracts` |  |
| `backtest.GLD.oos.ntb_network_oos2015.all_starts.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.ntb_network_oos2015.all_starts.mean_X` | -0.71 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `mean_X` |  |
| `backtest.GLD.oos.ntb_network_oos2015.all_starts.sd_X` | 0.56 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `sd_X` |  |
| `backtest.GLD.oos.ntb_network_oos2015.all_starts.mean_pred_sd_X` | 1.52 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.ntb_network_oos2015.all_starts.realised_over_pred_sd` | 0.37 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.ntb_network_oos2015.all_starts.mean_z` | 0.31 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `mean_z` |  |
| `backtest.GLD.oos.ntb_network_oos2015.all_starts.sd_z` | 0.37 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `sd_z` |  |
| `backtest.GLD.oos.ntb_network_oos2015.all_starts.frac_abs_z_gt_2` | 0.000 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.ntb_network_oos2015.all_starts.frac_W_negative` | 0.000 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `frac_W_negative` |  |
| `backtest.GLD.oos.ntb_network_oos2015.all_starts.mean_pred_P_W_negative` | 0.102 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.ntb_network_oos2015.all_starts.historical_P_star` | 0.74 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `historical_P_star` |  |
| `backtest.GLD.oos.ntb_network_oos2015.all_starts.worst_X` | -2.76 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `worst_X` |  |
| `backtest.GLD.oos.ntb_network_oos2015.all_starts.mean_C` | 0.105 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `mean_C` |  |
| `backtest.GLD.oos.ntb_network_oos2015.all_starts.worst_start` | 2020-03-02 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `worst_start` |  |
| `backtest.GLD.oos.ntb_network_oos2015.January_starts_(non-overlapping).n_contracts` | 10 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.GLD.oos.ntb_network_oos2015.January_starts_(non-overlapping).n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.ntb_network_oos2015.January_starts_(non-overlapping).mean_X` | -0.60 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.GLD.oos.ntb_network_oos2015.January_starts_(non-overlapping).sd_X` | 0.64 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.GLD.oos.ntb_network_oos2015.January_starts_(non-overlapping).mean_pred_sd_X` | 1.48 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.ntb_network_oos2015.January_starts_(non-overlapping).realised_over_pred_sd` | 0.44 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.ntb_network_oos2015.January_starts_(non-overlapping).mean_z` | 0.31 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.GLD.oos.ntb_network_oos2015.January_starts_(non-overlapping).sd_z` | 0.52 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.GLD.oos.ntb_network_oos2015.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.000 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.ntb_network_oos2015.January_starts_(non-overlapping).frac_W_negative` | 0.000 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.GLD.oos.ntb_network_oos2015.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.090 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.ntb_network_oos2015.January_starts_(non-overlapping).historical_P_star` | 0.63 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.GLD.oos.ntb_network_oos2015.January_starts_(non-overlapping).worst_X` | -1.90 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.GLD.oos.ntb_network_oos2015.January_starts_(non-overlapping).mean_C` | 0.088 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.GLD.oos.ntb_network_oos2015.January_starts_(non-overlapping).worst_start` | 2020-01-02 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.GLD.oos.ntb_network_oos2015.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.GLD.oos.ntb_network_oos2015.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.GLD.oos.ntb_network_oos2015.starts_from_2016-01-01.mean_X` | -0.71 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.GLD.oos.ntb_network_oos2015.starts_from_2016-01-01.sd_X` | 0.56 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.GLD.oos.ntb_network_oos2015.starts_from_2016-01-01.mean_pred_sd_X` | 1.52 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.GLD.oos.ntb_network_oos2015.starts_from_2016-01-01.realised_over_pred_sd` | 0.37 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.GLD.oos.ntb_network_oos2015.starts_from_2016-01-01.mean_z` | 0.31 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.GLD.oos.ntb_network_oos2015.starts_from_2016-01-01.sd_z` | 0.37 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.GLD.oos.ntb_network_oos2015.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.000 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.GLD.oos.ntb_network_oos2015.starts_from_2016-01-01.frac_W_negative` | 0.000 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.GLD.oos.ntb_network_oos2015.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.102 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.GLD.oos.ntb_network_oos2015.starts_from_2016-01-01.historical_P_star` | 0.74 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.GLD.oos.ntb_network_oos2015.starts_from_2016-01-01.worst_X` | -2.76 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.GLD.oos.ntb_network_oos2015.starts_from_2016-01-01.mean_C` | 0.105 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.GLD.oos.ntb_network_oos2015.starts_from_2016-01-01.worst_start` | 2020-03-02 | `backtest_summary.csv` | fund=GLD, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest.XLK.oos.unhedged.all_starts.n_contracts` | 287 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=all starts | `n_contracts` |  |
| `backtest.XLK.oos.unhedged.all_starts.n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.unhedged.all_starts.mean_X` | -1.23 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=all starts | `mean_X` |  |
| `backtest.XLK.oos.unhedged.all_starts.sd_X` | 5.25 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=all starts | `sd_X` |  |
| `backtest.XLK.oos.unhedged.all_starts.mean_pred_sd_X` | 8.21 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.unhedged.all_starts.realised_over_pred_sd` | 0.64 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.unhedged.all_starts.mean_z` | 0.21 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=all starts | `mean_z` |  |
| `backtest.XLK.oos.unhedged.all_starts.sd_z` | 0.62 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=all starts | `sd_z` |  |
| `backtest.XLK.oos.unhedged.all_starts.frac_abs_z_gt_2` | 0.028 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.unhedged.all_starts.frac_W_negative` | 0.063 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=all starts | `frac_W_negative` |  |
| `backtest.XLK.oos.unhedged.all_starts.mean_pred_P_W_negative` | 0.137 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.unhedged.all_starts.historical_P_star` | 3.98 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=all starts | `historical_P_star` |  |
| `backtest.XLK.oos.unhedged.all_starts.worst_X` | -33.54 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=all starts | `worst_X` |  |
| `backtest.XLK.oos.unhedged.all_starts.mean_C` | 0.000 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=all starts | `mean_C` |  |
| `backtest.XLK.oos.unhedged.all_starts.worst_start` | 2002-02-01 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=all starts | `worst_start` |  |
| `backtest.XLK.oos.unhedged.January_starts_(non-overlapping).n_contracts` | 24 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.XLK.oos.unhedged.January_starts_(non-overlapping).n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.unhedged.January_starts_(non-overlapping).mean_X` | -3.05 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.XLK.oos.unhedged.January_starts_(non-overlapping).sd_X` | 8.72 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.XLK.oos.unhedged.January_starts_(non-overlapping).mean_pred_sd_X` | 7.97 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.unhedged.January_starts_(non-overlapping).realised_over_pred_sd` | 1.09 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.unhedged.January_starts_(non-overlapping).mean_z` | 0.02 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.XLK.oos.unhedged.January_starts_(non-overlapping).sd_z` | 0.90 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.XLK.oos.unhedged.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.083 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.unhedged.January_starts_(non-overlapping).frac_W_negative` | 0.125 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.XLK.oos.unhedged.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.130 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.unhedged.January_starts_(non-overlapping).historical_P_star` | 10.33 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.XLK.oos.unhedged.January_starts_(non-overlapping).worst_X` | -32.44 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.XLK.oos.unhedged.January_starts_(non-overlapping).mean_C` | 0.000 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.XLK.oos.unhedged.January_starts_(non-overlapping).worst_start` | 2002-01-02 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.XLK.oos.unhedged.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.XLK.oos.unhedged.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.unhedged.starts_from_2016-01-01.mean_X` | -0.30 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.XLK.oos.unhedged.starts_from_2016-01-01.sd_X` | 1.69 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.XLK.oos.unhedged.starts_from_2016-01-01.mean_pred_sd_X` | 7.68 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.unhedged.starts_from_2016-01-01.realised_over_pred_sd` | 0.22 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.unhedged.starts_from_2016-01-01.mean_z` | 0.29 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.XLK.oos.unhedged.starts_from_2016-01-01.sd_z` | 0.21 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.XLK.oos.unhedged.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.000 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.unhedged.starts_from_2016-01-01.frac_W_negative` | 0.034 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.XLK.oos.unhedged.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.120 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.unhedged.starts_from_2016-01-01.historical_P_star` | 0.58 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.XLK.oos.unhedged.starts_from_2016-01-01.worst_X` | -13.82 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.XLK.oos.unhedged.starts_from_2016-01-01.mean_C` | 0.000 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.XLK.oos.unhedged.starts_from_2016-01-01.worst_start` | 2022-01-03 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=unhedged, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest.XLK.oos.delta_k1.all_starts.n_contracts` | 287 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=all starts | `n_contracts` |  |
| `backtest.XLK.oos.delta_k1.all_starts.n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.delta_k1.all_starts.mean_X` | -4.14 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=all starts | `mean_X` |  |
| `backtest.XLK.oos.delta_k1.all_starts.sd_X` | 2.47 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=all starts | `sd_X` |  |
| `backtest.XLK.oos.delta_k1.all_starts.mean_pred_sd_X` | 2.54 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.delta_k1.all_starts.realised_over_pred_sd` | 0.97 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.delta_k1.all_starts.mean_z` | 0.20 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=all starts | `mean_z` |  |
| `backtest.XLK.oos.delta_k1.all_starts.sd_z` | 0.97 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=all starts | `sd_z` |  |
| `backtest.XLK.oos.delta_k1.all_starts.frac_abs_z_gt_2` | 0.059 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.delta_k1.all_starts.frac_W_negative` | 0.171 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=all starts | `frac_W_negative` |  |
| `backtest.XLK.oos.delta_k1.all_starts.mean_pred_P_W_negative` | 0.235 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.delta_k1.all_starts.historical_P_star` | 4.75 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=all starts | `historical_P_star` |  |
| `backtest.XLK.oos.delta_k1.all_starts.worst_X` | -13.88 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=all starts | `worst_X` |  |
| `backtest.XLK.oos.delta_k1.all_starts.mean_C` | 1.187 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=all starts | `mean_C` |  |
| `backtest.XLK.oos.delta_k1.all_starts.worst_start` | 2008-02-01 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=all starts | `worst_start` |  |
| `backtest.XLK.oos.delta_k1.January_starts_(non-overlapping).n_contracts` | 24 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.XLK.oos.delta_k1.January_starts_(non-overlapping).n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.delta_k1.January_starts_(non-overlapping).mean_X` | -4.32 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.XLK.oos.delta_k1.January_starts_(non-overlapping).sd_X` | 2.68 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.XLK.oos.delta_k1.January_starts_(non-overlapping).mean_pred_sd_X` | 2.46 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.delta_k1.January_starts_(non-overlapping).realised_over_pred_sd` | 1.09 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.delta_k1.January_starts_(non-overlapping).mean_z` | 0.04 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.XLK.oos.delta_k1.January_starts_(non-overlapping).sd_z` | 1.14 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.XLK.oos.delta_k1.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.083 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.delta_k1.January_starts_(non-overlapping).frac_W_negative` | 0.167 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.XLK.oos.delta_k1.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.223 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.delta_k1.January_starts_(non-overlapping).historical_P_star` | 5.01 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.XLK.oos.delta_k1.January_starts_(non-overlapping).worst_X` | -12.41 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.XLK.oos.delta_k1.January_starts_(non-overlapping).mean_C` | 1.207 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.XLK.oos.delta_k1.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.XLK.oos.delta_k1.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.XLK.oos.delta_k1.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.delta_k1.starts_from_2016-01-01.mean_X` | -4.09 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.XLK.oos.delta_k1.starts_from_2016-01-01.sd_X` | 1.99 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.XLK.oos.delta_k1.starts_from_2016-01-01.mean_pred_sd_X` | 2.75 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.delta_k1.starts_from_2016-01-01.realised_over_pred_sd` | 0.72 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.delta_k1.starts_from_2016-01-01.mean_z` | -0.01 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.XLK.oos.delta_k1.starts_from_2016-01-01.sd_z` | 0.70 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.XLK.oos.delta_k1.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.000 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.delta_k1.starts_from_2016-01-01.frac_W_negative` | 0.151 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.XLK.oos.delta_k1.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.149 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.delta_k1.starts_from_2016-01-01.historical_P_star` | 4.48 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.XLK.oos.delta_k1.starts_from_2016-01-01.worst_X` | -9.53 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.XLK.oos.delta_k1.starts_from_2016-01-01.mean_C` | 1.137 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.XLK.oos.delta_k1.starts_from_2016-01-01.worst_start` | 2020-04-01 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k1, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest.XLK.oos.delta_k3.all_starts.n_contracts` | 287 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=all starts | `n_contracts` |  |
| `backtest.XLK.oos.delta_k3.all_starts.n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.delta_k3.all_starts.mean_X` | -3.67 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=all starts | `mean_X` |  |
| `backtest.XLK.oos.delta_k3.all_starts.sd_X` | 2.14 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=all starts | `sd_X` |  |
| `backtest.XLK.oos.delta_k3.all_starts.mean_pred_sd_X` | 2.47 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.delta_k3.all_starts.realised_over_pred_sd` | 0.87 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.delta_k3.all_starts.mean_z` | 0.17 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=all starts | `mean_z` |  |
| `backtest.XLK.oos.delta_k3.all_starts.sd_z` | 0.87 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=all starts | `sd_z` |  |
| `backtest.XLK.oos.delta_k3.all_starts.frac_abs_z_gt_2` | 0.056 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.delta_k3.all_starts.frac_W_negative` | 0.136 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=all starts | `frac_W_negative` |  |
| `backtest.XLK.oos.delta_k3.all_starts.mean_pred_P_W_negative` | 0.188 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.delta_k3.all_starts.historical_P_star` | 4.12 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=all starts | `historical_P_star` |  |
| `backtest.XLK.oos.delta_k3.all_starts.worst_X` | -11.09 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=all starts | `worst_X` |  |
| `backtest.XLK.oos.delta_k3.all_starts.mean_C` | 0.795 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=all starts | `mean_C` |  |
| `backtest.XLK.oos.delta_k3.all_starts.worst_start` | 2008-02-01 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=all starts | `worst_start` |  |
| `backtest.XLK.oos.delta_k3.January_starts_(non-overlapping).n_contracts` | 24 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.XLK.oos.delta_k3.January_starts_(non-overlapping).n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.delta_k3.January_starts_(non-overlapping).mean_X` | -3.85 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.XLK.oos.delta_k3.January_starts_(non-overlapping).sd_X` | 2.33 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.XLK.oos.delta_k3.January_starts_(non-overlapping).mean_pred_sd_X` | 2.38 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.delta_k3.January_starts_(non-overlapping).realised_over_pred_sd` | 0.98 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.delta_k3.January_starts_(non-overlapping).mean_z` | -0.00 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.XLK.oos.delta_k3.January_starts_(non-overlapping).sd_z` | 1.08 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.XLK.oos.delta_k3.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.083 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.delta_k3.January_starts_(non-overlapping).frac_W_negative` | 0.208 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.XLK.oos.delta_k3.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.179 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.delta_k3.January_starts_(non-overlapping).historical_P_star` | 4.38 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.XLK.oos.delta_k3.January_starts_(non-overlapping).worst_X` | -9.92 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.XLK.oos.delta_k3.January_starts_(non-overlapping).mean_C` | 0.810 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.XLK.oos.delta_k3.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.XLK.oos.delta_k3.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.XLK.oos.delta_k3.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.delta_k3.starts_from_2016-01-01.mean_X` | -3.63 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.XLK.oos.delta_k3.starts_from_2016-01-01.sd_X` | 1.75 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.XLK.oos.delta_k3.starts_from_2016-01-01.mean_pred_sd_X` | 2.70 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.delta_k3.starts_from_2016-01-01.realised_over_pred_sd` | 0.65 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.delta_k3.starts_from_2016-01-01.mean_z` | -0.03 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.XLK.oos.delta_k3.starts_from_2016-01-01.sd_z` | 0.61 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.XLK.oos.delta_k3.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.008 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.delta_k3.starts_from_2016-01-01.frac_W_negative` | 0.101 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.XLK.oos.delta_k3.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.117 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.delta_k3.starts_from_2016-01-01.historical_P_star` | 3.93 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.XLK.oos.delta_k3.starts_from_2016-01-01.worst_X` | -9.14 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.XLK.oos.delta_k3.starts_from_2016-01-01.mean_C` | 0.765 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.XLK.oos.delta_k3.starts_from_2016-01-01.worst_start` | 2020-04-01 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k3, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest.XLK.oos.delta_k5.all_starts.n_contracts` | 287 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=all starts | `n_contracts` |  |
| `backtest.XLK.oos.delta_k5.all_starts.n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.delta_k5.all_starts.mean_X` | -3.45 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=all starts | `mean_X` |  |
| `backtest.XLK.oos.delta_k5.all_starts.sd_X` | 2.09 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=all starts | `sd_X` |  |
| `backtest.XLK.oos.delta_k5.all_starts.mean_pred_sd_X` | 2.51 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.delta_k5.all_starts.realised_over_pred_sd` | 0.83 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.delta_k5.all_starts.mean_z` | 0.18 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=all starts | `mean_z` |  |
| `backtest.XLK.oos.delta_k5.all_starts.sd_z` | 0.79 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=all starts | `sd_z` |  |
| `backtest.XLK.oos.delta_k5.all_starts.frac_abs_z_gt_2` | 0.059 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.delta_k5.all_starts.frac_W_negative` | 0.111 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=all starts | `frac_W_negative` |  |
| `backtest.XLK.oos.delta_k5.all_starts.mean_pred_P_W_negative` | 0.177 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.delta_k5.all_starts.historical_P_star` | 3.88 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=all starts | `historical_P_star` |  |
| `backtest.XLK.oos.delta_k5.all_starts.worst_X` | -10.78 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=all starts | `worst_X` |  |
| `backtest.XLK.oos.delta_k5.all_starts.mean_C` | 0.655 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=all starts | `mean_C` |  |
| `backtest.XLK.oos.delta_k5.all_starts.worst_start` | 2008-02-01 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=all starts | `worst_start` |  |
| `backtest.XLK.oos.delta_k5.January_starts_(non-overlapping).n_contracts` | 24 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.XLK.oos.delta_k5.January_starts_(non-overlapping).n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.delta_k5.January_starts_(non-overlapping).mean_X` | -3.70 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.XLK.oos.delta_k5.January_starts_(non-overlapping).sd_X` | 2.24 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.XLK.oos.delta_k5.January_starts_(non-overlapping).mean_pred_sd_X` | 2.43 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.delta_k5.January_starts_(non-overlapping).realised_over_pred_sd` | 0.92 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.delta_k5.January_starts_(non-overlapping).mean_z` | -0.02 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.XLK.oos.delta_k5.January_starts_(non-overlapping).sd_z` | 1.01 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.XLK.oos.delta_k5.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.083 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.delta_k5.January_starts_(non-overlapping).frac_W_negative` | 0.125 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.XLK.oos.delta_k5.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.169 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.delta_k5.January_starts_(non-overlapping).historical_P_star` | 4.18 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.XLK.oos.delta_k5.January_starts_(non-overlapping).worst_X` | -9.59 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.XLK.oos.delta_k5.January_starts_(non-overlapping).mean_C` | 0.679 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.XLK.oos.delta_k5.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.XLK.oos.delta_k5.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.XLK.oos.delta_k5.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.delta_k5.starts_from_2016-01-01.mean_X` | -3.36 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.XLK.oos.delta_k5.starts_from_2016-01-01.sd_X` | 1.60 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.XLK.oos.delta_k5.starts_from_2016-01-01.mean_pred_sd_X` | 2.75 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.delta_k5.starts_from_2016-01-01.realised_over_pred_sd` | 0.58 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.delta_k5.starts_from_2016-01-01.mean_z` | 0.00 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.XLK.oos.delta_k5.starts_from_2016-01-01.sd_z` | 0.53 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.XLK.oos.delta_k5.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.017 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.delta_k5.starts_from_2016-01-01.frac_W_negative` | 0.042 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.XLK.oos.delta_k5.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.111 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.delta_k5.starts_from_2016-01-01.historical_P_star` | 3.62 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.XLK.oos.delta_k5.starts_from_2016-01-01.worst_X` | -9.54 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.XLK.oos.delta_k5.starts_from_2016-01-01.mean_C` | 0.635 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.XLK.oos.delta_k5.starts_from_2016-01-01.worst_start` | 2020-04-01 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=delta_k5, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest.XLK.oos.ww_m0.75.all_starts.n_contracts` | 287 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=all starts | `n_contracts` |  |
| `backtest.XLK.oos.ww_m0.75.all_starts.n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.ww_m0.75.all_starts.mean_X` | -3.16 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=all starts | `mean_X` |  |
| `backtest.XLK.oos.ww_m0.75.all_starts.sd_X` | 2.04 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=all starts | `sd_X` |  |
| `backtest.XLK.oos.ww_m0.75.all_starts.mean_pred_sd_X` | 2.55 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.ww_m0.75.all_starts.realised_over_pred_sd` | 0.80 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.ww_m0.75.all_starts.mean_z` | 0.15 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=all starts | `mean_z` |  |
| `backtest.XLK.oos.ww_m0.75.all_starts.sd_z` | 0.77 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=all starts | `sd_z` |  |
| `backtest.XLK.oos.ww_m0.75.all_starts.frac_abs_z_gt_2` | 0.052 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.ww_m0.75.all_starts.frac_W_negative` | 0.091 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=all starts | `frac_W_negative` |  |
| `backtest.XLK.oos.ww_m0.75.all_starts.mean_pred_P_W_negative` | 0.163 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.ww_m0.75.all_starts.historical_P_star` | 3.57 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=all starts | `historical_P_star` |  |
| `backtest.XLK.oos.ww_m0.75.all_starts.worst_X` | -10.30 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=all starts | `worst_X` |  |
| `backtest.XLK.oos.ww_m0.75.all_starts.mean_C` | 0.375 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=all starts | `mean_C` |  |
| `backtest.XLK.oos.ww_m0.75.all_starts.worst_start` | 2008-06-02 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=all starts | `worst_start` |  |
| `backtest.XLK.oos.ww_m0.75.January_starts_(non-overlapping).n_contracts` | 24 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.XLK.oos.ww_m0.75.January_starts_(non-overlapping).n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.ww_m0.75.January_starts_(non-overlapping).mean_X` | -3.38 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.XLK.oos.ww_m0.75.January_starts_(non-overlapping).sd_X` | 2.26 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.XLK.oos.ww_m0.75.January_starts_(non-overlapping).mean_pred_sd_X` | 2.46 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.ww_m0.75.January_starts_(non-overlapping).realised_over_pred_sd` | 0.92 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.ww_m0.75.January_starts_(non-overlapping).mean_z` | -0.01 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.XLK.oos.ww_m0.75.January_starts_(non-overlapping).sd_z` | 0.95 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.XLK.oos.ww_m0.75.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.125 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.ww_m0.75.January_starts_(non-overlapping).frac_W_negative` | 0.125 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.XLK.oos.ww_m0.75.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.158 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.ww_m0.75.January_starts_(non-overlapping).historical_P_star` | 3.87 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.XLK.oos.ww_m0.75.January_starts_(non-overlapping).worst_X` | -9.60 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.XLK.oos.ww_m0.75.January_starts_(non-overlapping).mean_C` | 0.388 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.XLK.oos.ww_m0.75.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.XLK.oos.ww_m0.75.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.XLK.oos.ww_m0.75.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.ww_m0.75.starts_from_2016-01-01.mean_X` | -3.20 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.XLK.oos.ww_m0.75.starts_from_2016-01-01.sd_X` | 1.45 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.XLK.oos.ww_m0.75.starts_from_2016-01-01.mean_pred_sd_X` | 2.79 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.ww_m0.75.starts_from_2016-01-01.realised_over_pred_sd` | 0.52 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.ww_m0.75.starts_from_2016-01-01.mean_z` | -0.08 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.XLK.oos.ww_m0.75.starts_from_2016-01-01.sd_z` | 0.48 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.XLK.oos.ww_m0.75.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.008 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.ww_m0.75.starts_from_2016-01-01.frac_W_negative` | 0.042 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.XLK.oos.ww_m0.75.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.103 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.ww_m0.75.starts_from_2016-01-01.historical_P_star` | 3.41 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.XLK.oos.ww_m0.75.starts_from_2016-01-01.worst_X` | -9.28 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.XLK.oos.ww_m0.75.starts_from_2016-01-01.mean_C` | 0.388 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.XLK.oos.ww_m0.75.starts_from_2016-01-01.worst_start` | 2020-04-01 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ww_m0.75, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest.XLK.insample.unhedged.all_starts.n_contracts` | 287 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=all starts | `n_contracts` |  |
| `backtest.XLK.insample.unhedged.all_starts.n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.XLK.insample.unhedged.all_starts.mean_X` | -1.24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=all starts | `mean_X` |  |
| `backtest.XLK.insample.unhedged.all_starts.sd_X` | 5.27 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=all starts | `sd_X` |  |
| `backtest.XLK.insample.unhedged.all_starts.mean_pred_sd_X` | 8.24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.XLK.insample.unhedged.all_starts.realised_over_pred_sd` | 0.64 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.XLK.insample.unhedged.all_starts.mean_z` | 0.19 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=all starts | `mean_z` |  |
| `backtest.XLK.insample.unhedged.all_starts.sd_z` | 0.63 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=all starts | `sd_z` |  |
| `backtest.XLK.insample.unhedged.all_starts.frac_abs_z_gt_2` | 0.031 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.XLK.insample.unhedged.all_starts.frac_W_negative` | 0.063 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=all starts | `frac_W_negative` |  |
| `backtest.XLK.insample.unhedged.all_starts.mean_pred_P_W_negative` | 0.131 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.XLK.insample.unhedged.all_starts.historical_P_star` | 4.01 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=all starts | `historical_P_star` |  |
| `backtest.XLK.insample.unhedged.all_starts.worst_X` | -33.54 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=all starts | `worst_X` |  |
| `backtest.XLK.insample.unhedged.all_starts.mean_C` | 0.000 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=all starts | `mean_C` |  |
| `backtest.XLK.insample.unhedged.all_starts.worst_start` | 2002-02-01 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=all starts | `worst_start` |  |
| `backtest.XLK.insample.unhedged.January_starts_(non-overlapping).n_contracts` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.XLK.insample.unhedged.January_starts_(non-overlapping).n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.XLK.insample.unhedged.January_starts_(non-overlapping).mean_X` | -3.05 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.XLK.insample.unhedged.January_starts_(non-overlapping).sd_X` | 8.72 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.XLK.insample.unhedged.January_starts_(non-overlapping).mean_pred_sd_X` | 7.96 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.XLK.insample.unhedged.January_starts_(non-overlapping).realised_over_pred_sd` | 1.09 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.XLK.insample.unhedged.January_starts_(non-overlapping).mean_z` | -0.03 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.XLK.insample.unhedged.January_starts_(non-overlapping).sd_z` | 1.04 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.XLK.insample.unhedged.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.083 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.XLK.insample.unhedged.January_starts_(non-overlapping).frac_W_negative` | 0.125 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.XLK.insample.unhedged.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.124 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.XLK.insample.unhedged.January_starts_(non-overlapping).historical_P_star` | 10.33 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.XLK.insample.unhedged.January_starts_(non-overlapping).worst_X` | -32.44 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.XLK.insample.unhedged.January_starts_(non-overlapping).mean_C` | 0.000 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.XLK.insample.unhedged.January_starts_(non-overlapping).worst_start` | 2002-01-02 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=unhedged, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.XLK.insample.delta_k1.all_starts.n_contracts` | 287 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=all starts | `n_contracts` |  |
| `backtest.XLK.insample.delta_k1.all_starts.n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.XLK.insample.delta_k1.all_starts.mean_X` | -4.24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=all starts | `mean_X` |  |
| `backtest.XLK.insample.delta_k1.all_starts.sd_X` | 2.33 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=all starts | `sd_X` |  |
| `backtest.XLK.insample.delta_k1.all_starts.mean_pred_sd_X` | 2.88 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.XLK.insample.delta_k1.all_starts.realised_over_pred_sd` | 0.81 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.XLK.insample.delta_k1.all_starts.mean_z` | 0.06 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=all starts | `mean_z` |  |
| `backtest.XLK.insample.delta_k1.all_starts.sd_z` | 0.73 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=all starts | `sd_z` |  |
| `backtest.XLK.insample.delta_k1.all_starts.frac_abs_z_gt_2` | 0.024 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.XLK.insample.delta_k1.all_starts.frac_W_negative` | 0.146 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=all starts | `frac_W_negative` |  |
| `backtest.XLK.insample.delta_k1.all_starts.mean_pred_P_W_negative` | 0.171 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.XLK.insample.delta_k1.all_starts.historical_P_star` | 4.78 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=all starts | `historical_P_star` |  |
| `backtest.XLK.insample.delta_k1.all_starts.worst_X` | -13.60 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=all starts | `worst_X` |  |
| `backtest.XLK.insample.delta_k1.all_starts.mean_C` | 1.259 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=all starts | `mean_C` |  |
| `backtest.XLK.insample.delta_k1.all_starts.worst_start` | 2008-02-01 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=all starts | `worst_start` |  |
| `backtest.XLK.insample.delta_k1.January_starts_(non-overlapping).n_contracts` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.XLK.insample.delta_k1.January_starts_(non-overlapping).n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.XLK.insample.delta_k1.January_starts_(non-overlapping).mean_X` | -4.47 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.XLK.insample.delta_k1.January_starts_(non-overlapping).sd_X` | 2.61 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.XLK.insample.delta_k1.January_starts_(non-overlapping).mean_pred_sd_X` | 2.82 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.XLK.insample.delta_k1.January_starts_(non-overlapping).realised_over_pred_sd` | 0.92 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.XLK.insample.delta_k1.January_starts_(non-overlapping).mean_z` | -0.09 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.XLK.insample.delta_k1.January_starts_(non-overlapping).sd_z` | 0.91 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.XLK.insample.delta_k1.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.042 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.XLK.insample.delta_k1.January_starts_(non-overlapping).frac_W_negative` | 0.208 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.XLK.insample.delta_k1.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.152 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.XLK.insample.delta_k1.January_starts_(non-overlapping).historical_P_star` | 5.13 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.XLK.insample.delta_k1.January_starts_(non-overlapping).worst_X` | -12.43 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.XLK.insample.delta_k1.January_starts_(non-overlapping).mean_C` | 1.301 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.XLK.insample.delta_k1.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k1, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.XLK.insample.delta_k3.all_starts.n_contracts` | 287 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=all starts | `n_contracts` |  |
| `backtest.XLK.insample.delta_k3.all_starts.n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.XLK.insample.delta_k3.all_starts.mean_X` | -3.74 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=all starts | `mean_X` |  |
| `backtest.XLK.insample.delta_k3.all_starts.sd_X` | 2.00 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=all starts | `sd_X` |  |
| `backtest.XLK.insample.delta_k3.all_starts.mean_pred_sd_X` | 2.87 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.XLK.insample.delta_k3.all_starts.realised_over_pred_sd` | 0.70 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.XLK.insample.delta_k3.all_starts.mean_z` | 0.05 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=all starts | `mean_z` |  |
| `backtest.XLK.insample.delta_k3.all_starts.sd_z` | 0.62 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=all starts | `sd_z` |  |
| `backtest.XLK.insample.delta_k3.all_starts.frac_abs_z_gt_2` | 0.017 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.XLK.insample.delta_k3.all_starts.frac_W_negative` | 0.115 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=all starts | `frac_W_negative` |  |
| `backtest.XLK.insample.delta_k3.all_starts.mean_pred_P_W_negative` | 0.137 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.XLK.insample.delta_k3.all_starts.historical_P_star` | 4.14 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=all starts | `historical_P_star` |  |
| `backtest.XLK.insample.delta_k3.all_starts.worst_X` | -11.01 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=all starts | `worst_X` |  |
| `backtest.XLK.insample.delta_k3.all_starts.mean_C` | 0.839 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=all starts | `mean_C` |  |
| `backtest.XLK.insample.delta_k3.all_starts.worst_start` | 2008-02-01 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=all starts | `worst_start` |  |
| `backtest.XLK.insample.delta_k3.January_starts_(non-overlapping).n_contracts` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.XLK.insample.delta_k3.January_starts_(non-overlapping).n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.XLK.insample.delta_k3.January_starts_(non-overlapping).mean_X` | -3.97 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.XLK.insample.delta_k3.January_starts_(non-overlapping).sd_X` | 2.28 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.XLK.insample.delta_k3.January_starts_(non-overlapping).mean_pred_sd_X` | 2.80 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.XLK.insample.delta_k3.January_starts_(non-overlapping).realised_over_pred_sd` | 0.81 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.XLK.insample.delta_k3.January_starts_(non-overlapping).mean_z` | -0.10 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.XLK.insample.delta_k3.January_starts_(non-overlapping).sd_z` | 0.82 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.XLK.insample.delta_k3.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.042 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.XLK.insample.delta_k3.January_starts_(non-overlapping).frac_W_negative` | 0.208 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.XLK.insample.delta_k3.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.119 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.XLK.insample.delta_k3.January_starts_(non-overlapping).historical_P_star` | 4.47 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.XLK.insample.delta_k3.January_starts_(non-overlapping).worst_X` | -10.24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.XLK.insample.delta_k3.January_starts_(non-overlapping).mean_C` | 0.867 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.XLK.insample.delta_k3.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k3, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.XLK.insample.delta_k5.all_starts.n_contracts` | 287 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=all starts | `n_contracts` |  |
| `backtest.XLK.insample.delta_k5.all_starts.n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.XLK.insample.delta_k5.all_starts.mean_X` | -3.52 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=all starts | `mean_X` |  |
| `backtest.XLK.insample.delta_k5.all_starts.sd_X` | 1.94 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=all starts | `sd_X` |  |
| `backtest.XLK.insample.delta_k5.all_starts.mean_pred_sd_X` | 2.93 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.XLK.insample.delta_k5.all_starts.realised_over_pred_sd` | 0.66 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.XLK.insample.delta_k5.all_starts.mean_z` | 0.07 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=all starts | `mean_z` |  |
| `backtest.XLK.insample.delta_k5.all_starts.sd_z` | 0.57 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=all starts | `sd_z` |  |
| `backtest.XLK.insample.delta_k5.all_starts.frac_abs_z_gt_2` | 0.017 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.XLK.insample.delta_k5.all_starts.frac_W_negative` | 0.091 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=all starts | `frac_W_negative` |  |
| `backtest.XLK.insample.delta_k5.all_starts.mean_pred_P_W_negative` | 0.130 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.XLK.insample.delta_k5.all_starts.historical_P_star` | 3.89 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=all starts | `historical_P_star` |  |
| `backtest.XLK.insample.delta_k5.all_starts.worst_X` | -10.95 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=all starts | `worst_X` |  |
| `backtest.XLK.insample.delta_k5.all_starts.mean_C` | 0.688 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=all starts | `mean_C` |  |
| `backtest.XLK.insample.delta_k5.all_starts.worst_start` | 2008-02-01 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=all starts | `worst_start` |  |
| `backtest.XLK.insample.delta_k5.January_starts_(non-overlapping).n_contracts` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.XLK.insample.delta_k5.January_starts_(non-overlapping).n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.XLK.insample.delta_k5.January_starts_(non-overlapping).mean_X` | -3.82 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.XLK.insample.delta_k5.January_starts_(non-overlapping).sd_X` | 2.19 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.XLK.insample.delta_k5.January_starts_(non-overlapping).mean_pred_sd_X` | 2.85 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.XLK.insample.delta_k5.January_starts_(non-overlapping).realised_over_pred_sd` | 0.77 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.XLK.insample.delta_k5.January_starts_(non-overlapping).mean_z` | -0.10 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.XLK.insample.delta_k5.January_starts_(non-overlapping).sd_z` | 0.75 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.XLK.insample.delta_k5.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.042 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.XLK.insample.delta_k5.January_starts_(non-overlapping).frac_W_negative` | 0.125 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.XLK.insample.delta_k5.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.114 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.XLK.insample.delta_k5.January_starts_(non-overlapping).historical_P_star` | 4.28 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.XLK.insample.delta_k5.January_starts_(non-overlapping).worst_X` | -9.88 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.XLK.insample.delta_k5.January_starts_(non-overlapping).mean_C` | 0.721 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.XLK.insample.delta_k5.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=delta_k5, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.XLK.insample.ww_m0.75.all_starts.n_contracts` | 287 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=all starts | `n_contracts` |  |
| `backtest.XLK.insample.ww_m0.75.all_starts.n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.XLK.insample.ww_m0.75.all_starts.mean_X` | -3.21 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=all starts | `mean_X` |  |
| `backtest.XLK.insample.ww_m0.75.all_starts.sd_X` | 1.90 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=all starts | `sd_X` |  |
| `backtest.XLK.insample.ww_m0.75.all_starts.mean_pred_sd_X` | 2.96 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.XLK.insample.ww_m0.75.all_starts.realised_over_pred_sd` | 0.64 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.XLK.insample.ww_m0.75.all_starts.mean_z` | 0.04 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=all starts | `mean_z` |  |
| `backtest.XLK.insample.ww_m0.75.all_starts.sd_z` | 0.54 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=all starts | `sd_z` |  |
| `backtest.XLK.insample.ww_m0.75.all_starts.frac_abs_z_gt_2` | 0.014 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.XLK.insample.ww_m0.75.all_starts.frac_W_negative` | 0.077 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=all starts | `frac_W_negative` |  |
| `backtest.XLK.insample.ww_m0.75.all_starts.mean_pred_P_W_negative` | 0.121 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.XLK.insample.ww_m0.75.all_starts.historical_P_star` | 3.57 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=all starts | `historical_P_star` |  |
| `backtest.XLK.insample.ww_m0.75.all_starts.worst_X` | -10.25 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=all starts | `worst_X` |  |
| `backtest.XLK.insample.ww_m0.75.all_starts.mean_C` | 0.389 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=all starts | `mean_C` |  |
| `backtest.XLK.insample.ww_m0.75.all_starts.worst_start` | 2008-02-01 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=all starts | `worst_start` |  |
| `backtest.XLK.insample.ww_m0.75.January_starts_(non-overlapping).n_contracts` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.XLK.insample.ww_m0.75.January_starts_(non-overlapping).n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.XLK.insample.ww_m0.75.January_starts_(non-overlapping).mean_X` | -3.46 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.XLK.insample.ww_m0.75.January_starts_(non-overlapping).sd_X` | 2.30 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.XLK.insample.ww_m0.75.January_starts_(non-overlapping).mean_pred_sd_X` | 2.89 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.XLK.insample.ww_m0.75.January_starts_(non-overlapping).realised_over_pred_sd` | 0.80 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.XLK.insample.ww_m0.75.January_starts_(non-overlapping).mean_z` | -0.10 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.XLK.insample.ww_m0.75.January_starts_(non-overlapping).sd_z` | 0.76 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.XLK.insample.ww_m0.75.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.042 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.XLK.insample.ww_m0.75.January_starts_(non-overlapping).frac_W_negative` | 0.125 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.XLK.insample.ww_m0.75.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.104 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.XLK.insample.ww_m0.75.January_starts_(non-overlapping).historical_P_star` | 3.97 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.XLK.insample.ww_m0.75.January_starts_(non-overlapping).worst_X` | -10.03 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.XLK.insample.ww_m0.75.January_starts_(non-overlapping).mean_C` | 0.403 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.XLK.insample.ww_m0.75.January_starts_(non-overlapping).worst_start` | 2008-01-02 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ww_m0.75, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.XLK.insample.ntb_network.all_starts.n_contracts` | 287 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=all starts | `n_contracts` |  |
| `backtest.XLK.insample.ntb_network.all_starts.n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.XLK.insample.ntb_network.all_starts.mean_X` | -3.69 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=all starts | `mean_X` |  |
| `backtest.XLK.insample.ntb_network.all_starts.sd_X` | 1.72 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=all starts | `sd_X` |  |
| `backtest.XLK.insample.ntb_network.all_starts.mean_pred_sd_X` | 2.73 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.XLK.insample.ntb_network.all_starts.realised_over_pred_sd` | 0.63 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.XLK.insample.ntb_network.all_starts.mean_z` | -0.12 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=all starts | `mean_z` |  |
| `backtest.XLK.insample.ntb_network.all_starts.sd_z` | 0.50 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=all starts | `sd_z` |  |
| `backtest.XLK.insample.ntb_network.all_starts.frac_abs_z_gt_2` | 0.003 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.XLK.insample.ntb_network.all_starts.frac_W_negative` | 0.098 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=all starts | `frac_W_negative` |  |
| `backtest.XLK.insample.ntb_network.all_starts.mean_pred_P_W_negative` | 0.108 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.XLK.insample.ntb_network.all_starts.historical_P_star` | 3.98 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=all starts | `historical_P_star` |  |
| `backtest.XLK.insample.ntb_network.all_starts.worst_X` | -9.28 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=all starts | `worst_X` |  |
| `backtest.XLK.insample.ntb_network.all_starts.mean_C` | 0.393 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=all starts | `mean_C` |  |
| `backtest.XLK.insample.ntb_network.all_starts.worst_start` | 2002-08-01 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=all starts | `worst_start` |  |
| `backtest.XLK.insample.ntb_network.January_starts_(non-overlapping).n_contracts` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.XLK.insample.ntb_network.January_starts_(non-overlapping).n_nonoverlapping_years` | 24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.XLK.insample.ntb_network.January_starts_(non-overlapping).mean_X` | -3.87 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.XLK.insample.ntb_network.January_starts_(non-overlapping).sd_X` | 1.96 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.XLK.insample.ntb_network.January_starts_(non-overlapping).mean_pred_sd_X` | 2.67 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.XLK.insample.ntb_network.January_starts_(non-overlapping).realised_over_pred_sd` | 0.74 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.XLK.insample.ntb_network.January_starts_(non-overlapping).mean_z` | -0.26 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.XLK.insample.ntb_network.January_starts_(non-overlapping).sd_z` | 0.72 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.XLK.insample.ntb_network.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.042 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.XLK.insample.ntb_network.January_starts_(non-overlapping).frac_W_negative` | 0.125 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.XLK.insample.ntb_network.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.091 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.XLK.insample.ntb_network.January_starts_(non-overlapping).historical_P_star` | 4.24 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.XLK.insample.ntb_network.January_starts_(non-overlapping).worst_X` | -8.18 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.XLK.insample.ntb_network.January_starts_(non-overlapping).mean_C` | 0.418 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.XLK.insample.ntb_network.January_starts_(non-overlapping).worst_start` | 2020-01-02 | `backtest_summary.csv` | fund=XLK, variant=insample, strategy=ntb_network, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.XLK.oos.ntb_network_oos2015.all_starts.n_contracts` | 119 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `n_contracts` |  |
| `backtest.XLK.oos.ntb_network_oos2015.all_starts.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.ntb_network_oos2015.all_starts.mean_X` | -3.80 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `mean_X` |  |
| `backtest.XLK.oos.ntb_network_oos2015.all_starts.sd_X` | 1.37 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `sd_X` |  |
| `backtest.XLK.oos.ntb_network_oos2015.all_starts.mean_pred_sd_X` | 2.63 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.ntb_network_oos2015.all_starts.realised_over_pred_sd` | 0.52 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.ntb_network_oos2015.all_starts.mean_z` | -0.33 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `mean_z` |  |
| `backtest.XLK.oos.ntb_network_oos2015.all_starts.sd_z` | 0.51 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `sd_z` |  |
| `backtest.XLK.oos.ntb_network_oos2015.all_starts.frac_abs_z_gt_2` | 0.017 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.ntb_network_oos2015.all_starts.frac_W_negative` | 0.034 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `frac_W_negative` |  |
| `backtest.XLK.oos.ntb_network_oos2015.all_starts.mean_pred_P_W_negative` | 0.091 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.ntb_network_oos2015.all_starts.historical_P_star` | 3.99 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `historical_P_star` |  |
| `backtest.XLK.oos.ntb_network_oos2015.all_starts.worst_X` | -9.13 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `worst_X` |  |
| `backtest.XLK.oos.ntb_network_oos2015.all_starts.mean_C` | 0.348 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `mean_C` |  |
| `backtest.XLK.oos.ntb_network_oos2015.all_starts.worst_start` | 2020-04-01 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=all starts | `worst_start` |  |
| `backtest.XLK.oos.ntb_network_oos2015.January_starts_(non-overlapping).n_contracts` | 10 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `n_contracts` |  |
| `backtest.XLK.oos.ntb_network_oos2015.January_starts_(non-overlapping).n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.ntb_network_oos2015.January_starts_(non-overlapping).mean_X` | -4.08 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `mean_X` |  |
| `backtest.XLK.oos.ntb_network_oos2015.January_starts_(non-overlapping).sd_X` | 1.67 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `sd_X` |  |
| `backtest.XLK.oos.ntb_network_oos2015.January_starts_(non-overlapping).mean_pred_sd_X` | 2.55 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.ntb_network_oos2015.January_starts_(non-overlapping).realised_over_pred_sd` | 0.66 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.ntb_network_oos2015.January_starts_(non-overlapping).mean_z` | -0.52 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `mean_z` |  |
| `backtest.XLK.oos.ntb_network_oos2015.January_starts_(non-overlapping).sd_z` | 0.83 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `sd_z` |  |
| `backtest.XLK.oos.ntb_network_oos2015.January_starts_(non-overlapping).frac_abs_z_gt_2` | 0.100 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.ntb_network_oos2015.January_starts_(non-overlapping).frac_W_negative` | 0.100 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `frac_W_negative` |  |
| `backtest.XLK.oos.ntb_network_oos2015.January_starts_(non-overlapping).mean_pred_P_W_negative` | 0.079 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.ntb_network_oos2015.January_starts_(non-overlapping).historical_P_star` | 4.33 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `historical_P_star` |  |
| `backtest.XLK.oos.ntb_network_oos2015.January_starts_(non-overlapping).worst_X` | -7.70 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `worst_X` |  |
| `backtest.XLK.oos.ntb_network_oos2015.January_starts_(non-overlapping).mean_C` | 0.356 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `mean_C` |  |
| `backtest.XLK.oos.ntb_network_oos2015.January_starts_(non-overlapping).worst_start` | 2020-01-02 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=January starts (non-overlapping) | `worst_start` |  |
| `backtest.XLK.oos.ntb_network_oos2015.starts_from_2016-01-01.n_contracts` | 119 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `n_contracts` |  |
| `backtest.XLK.oos.ntb_network_oos2015.starts_from_2016-01-01.n_nonoverlapping_years` | 10 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `n_nonoverlapping_years` |  |
| `backtest.XLK.oos.ntb_network_oos2015.starts_from_2016-01-01.mean_X` | -3.80 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `mean_X` |  |
| `backtest.XLK.oos.ntb_network_oos2015.starts_from_2016-01-01.sd_X` | 1.37 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `sd_X` |  |
| `backtest.XLK.oos.ntb_network_oos2015.starts_from_2016-01-01.mean_pred_sd_X` | 2.63 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `mean_pred_sd_X` |  |
| `backtest.XLK.oos.ntb_network_oos2015.starts_from_2016-01-01.realised_over_pred_sd` | 0.52 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `realised_over_pred_sd` |  |
| `backtest.XLK.oos.ntb_network_oos2015.starts_from_2016-01-01.mean_z` | -0.33 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `mean_z` |  |
| `backtest.XLK.oos.ntb_network_oos2015.starts_from_2016-01-01.sd_z` | 0.51 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `sd_z` |  |
| `backtest.XLK.oos.ntb_network_oos2015.starts_from_2016-01-01.frac_abs_z_gt_2` | 0.017 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `frac_abs_z_gt_2` |  |
| `backtest.XLK.oos.ntb_network_oos2015.starts_from_2016-01-01.frac_W_negative` | 0.034 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `frac_W_negative` |  |
| `backtest.XLK.oos.ntb_network_oos2015.starts_from_2016-01-01.mean_pred_P_W_negative` | 0.091 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `mean_pred_P_W_negative` |  |
| `backtest.XLK.oos.ntb_network_oos2015.starts_from_2016-01-01.historical_P_star` | 3.99 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `historical_P_star` |  |
| `backtest.XLK.oos.ntb_network_oos2015.starts_from_2016-01-01.worst_X` | -9.13 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `worst_X` |  |
| `backtest.XLK.oos.ntb_network_oos2015.starts_from_2016-01-01.mean_C` | 0.348 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `mean_C` |  |
| `backtest.XLK.oos.ntb_network_oos2015.starts_from_2016-01-01.worst_start` | 2020-04-01 | `backtest_summary.csv` | fund=XLK, variant=oos, strategy=ntb_network_oos2015, sample=starts from 2016-01-01 | `worst_start` |  |
| `backtest_network_vs_ww.VTI.insample.mean_diff_X` | -0.34 | `backtest_network_vs_ww.csv` | fund=VTI, variant=insample | `mean_diff_X` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.insample.pred_mean_diff_X` | +0.02 | `backtest_network_vs_ww.csv` | fund=VTI, variant=insample | `pred_mean_diff_X` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.insample.mean_diff_X_january` | -0.21 | `backtest_network_vs_ww.csv` | fund=VTI, variant=insample | `mean_diff_X_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.insample.se_mean_diff_X_january` | 0.23 | `backtest_network_vs_ww.csv` | fund=VTI, variant=insample | `se_mean_diff_X_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.insample.mean_excess_return` | 0.063 | `backtest_network_vs_ww.csv` | fund=VTI, variant=insample | `mean_excess_return` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.insample.corr_diff_excess_return` | -0.84 | `backtest_network_vs_ww.csv` | fund=VTI, variant=insample | `corr_diff_excess_return` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.insample.slope_january` | -6.8 | `backtest_network_vs_ww.csv` | fund=VTI, variant=insample | `slope_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.insample.se_slope_january` | 0.8 | `backtest_network_vs_ww.csv` | fund=VTI, variant=insample | `se_slope_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.insample.intercept_january` | +0.13 | `backtest_network_vs_ww.csv` | fund=VTI, variant=insample | `intercept_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.insample.se_intercept_january` | 0.12 | `backtest_network_vs_ww.csv` | fund=VTI, variant=insample | `se_intercept_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.insample.sd_X_network` | 1.74 | `backtest_network_vs_ww.csv` | fund=VTI, variant=insample | `sd_X_network` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.insample.sd_X_ww` | 1.89 | `backtest_network_vs_ww.csv` | fund=VTI, variant=insample | `sd_X_ww` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.oos.mean_diff_X` | -0.44 | `backtest_network_vs_ww.csv` | fund=VTI, variant=oos | `mean_diff_X` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.oos.pred_mean_diff_X` | +0.01 | `backtest_network_vs_ww.csv` | fund=VTI, variant=oos | `pred_mean_diff_X` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.oos.mean_diff_X_january` | -0.38 | `backtest_network_vs_ww.csv` | fund=VTI, variant=oos | `mean_diff_X_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.oos.se_mean_diff_X_january` | 0.27 | `backtest_network_vs_ww.csv` | fund=VTI, variant=oos | `se_mean_diff_X_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.oos.mean_excess_return` | 0.082 | `backtest_network_vs_ww.csv` | fund=VTI, variant=oos | `mean_excess_return` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.oos.corr_diff_excess_return` | -0.73 | `backtest_network_vs_ww.csv` | fund=VTI, variant=oos | `corr_diff_excess_return` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.oos.slope_january` | -5.2 | `backtest_network_vs_ww.csv` | fund=VTI, variant=oos | `slope_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.oos.se_slope_january` | 1.6 | `backtest_network_vs_ww.csv` | fund=VTI, variant=oos | `se_slope_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.oos.intercept_january` | -0.04 | `backtest_network_vs_ww.csv` | fund=VTI, variant=oos | `intercept_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.oos.se_intercept_january` | 0.22 | `backtest_network_vs_ww.csv` | fund=VTI, variant=oos | `se_intercept_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.oos.sd_X_network` | 1.46 | `backtest_network_vs_ww.csv` | fund=VTI, variant=oos | `sd_X_network` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.VTI.oos.sd_X_ww` | 1.28 | `backtest_network_vs_ww.csv` | fund=VTI, variant=oos | `sd_X_ww` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.insample.mean_diff_X` | +0.16 | `backtest_network_vs_ww.csv` | fund=GLD, variant=insample | `mean_diff_X` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.insample.pred_mean_diff_X` | +0.07 | `backtest_network_vs_ww.csv` | fund=GLD, variant=insample | `pred_mean_diff_X` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.insample.mean_diff_X_january` | +0.12 | `backtest_network_vs_ww.csv` | fund=GLD, variant=insample | `mean_diff_X_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.insample.se_mean_diff_X_january` | 0.07 | `backtest_network_vs_ww.csv` | fund=GLD, variant=insample | `se_mean_diff_X_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.insample.mean_excess_return` | 0.050 | `backtest_network_vs_ww.csv` | fund=GLD, variant=insample | `mean_excess_return` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.insample.corr_diff_excess_return` | +0.31 | `backtest_network_vs_ww.csv` | fund=GLD, variant=insample | `corr_diff_excess_return` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.insample.slope_january` | +2.2 | `backtest_network_vs_ww.csv` | fund=GLD, variant=insample | `slope_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.insample.se_slope_january` | 0.3 | `backtest_network_vs_ww.csv` | fund=GLD, variant=insample | `se_slope_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.insample.intercept_january` | +0.01 | `backtest_network_vs_ww.csv` | fund=GLD, variant=insample | `intercept_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.insample.se_intercept_january` | 0.03 | `backtest_network_vs_ww.csv` | fund=GLD, variant=insample | `se_intercept_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.insample.sd_X_network` | 1.43 | `backtest_network_vs_ww.csv` | fund=GLD, variant=insample | `sd_X_network` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.insample.sd_X_ww` | 1.46 | `backtest_network_vs_ww.csv` | fund=GLD, variant=insample | `sd_X_ww` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.oos.mean_diff_X` | +0.07 | `backtest_network_vs_ww.csv` | fund=GLD, variant=oos | `mean_diff_X` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.oos.pred_mean_diff_X` | +0.03 | `backtest_network_vs_ww.csv` | fund=GLD, variant=oos | `pred_mean_diff_X` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.oos.mean_diff_X_january` | +0.06 | `backtest_network_vs_ww.csv` | fund=GLD, variant=oos | `mean_diff_X_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.oos.se_mean_diff_X_january` | 0.06 | `backtest_network_vs_ww.csv` | fund=GLD, variant=oos | `se_mean_diff_X_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.oos.mean_excess_return` | 0.071 | `backtest_network_vs_ww.csv` | fund=GLD, variant=oos | `mean_excess_return` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.oos.corr_diff_excess_return` | +0.53 | `backtest_network_vs_ww.csv` | fund=GLD, variant=oos | `corr_diff_excess_return` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.oos.slope_january` | +1.9 | `backtest_network_vs_ww.csv` | fund=GLD, variant=oos | `slope_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.oos.se_slope_january` | 0.3 | `backtest_network_vs_ww.csv` | fund=GLD, variant=oos | `se_slope_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.oos.intercept_january` | -0.09 | `backtest_network_vs_ww.csv` | fund=GLD, variant=oos | `intercept_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.oos.se_intercept_january` | 0.03 | `backtest_network_vs_ww.csv` | fund=GLD, variant=oos | `se_intercept_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.oos.sd_X_network` | 0.56 | `backtest_network_vs_ww.csv` | fund=GLD, variant=oos | `sd_X_network` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.GLD.oos.sd_X_ww` | 0.63 | `backtest_network_vs_ww.csv` | fund=GLD, variant=oos | `sd_X_ww` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.insample.mean_diff_X` | -0.47 | `backtest_network_vs_ww.csv` | fund=XLK, variant=insample | `mean_diff_X` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.insample.pred_mean_diff_X` | -0.02 | `backtest_network_vs_ww.csv` | fund=XLK, variant=insample | `pred_mean_diff_X` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.insample.mean_diff_X_january` | -0.41 | `backtest_network_vs_ww.csv` | fund=XLK, variant=insample | `mean_diff_X_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.insample.se_mean_diff_X_january` | 0.20 | `backtest_network_vs_ww.csv` | fund=XLK, variant=insample | `se_mean_diff_X_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.insample.mean_excess_return` | 0.095 | `backtest_network_vs_ww.csv` | fund=XLK, variant=insample | `mean_excess_return` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.insample.corr_diff_excess_return` | -0.82 | `backtest_network_vs_ww.csv` | fund=XLK, variant=insample | `corr_diff_excess_return` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.insample.slope_january` | -4.8 | `backtest_network_vs_ww.csv` | fund=XLK, variant=insample | `slope_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.insample.se_slope_january` | 0.3 | `backtest_network_vs_ww.csv` | fund=XLK, variant=insample | `se_slope_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.insample.intercept_january` | -0.11 | `backtest_network_vs_ww.csv` | fund=XLK, variant=insample | `intercept_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.insample.se_intercept_january` | 0.07 | `backtest_network_vs_ww.csv` | fund=XLK, variant=insample | `se_intercept_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.insample.sd_X_network` | 1.72 | `backtest_network_vs_ww.csv` | fund=XLK, variant=insample | `sd_X_network` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.insample.sd_X_ww` | 1.90 | `backtest_network_vs_ww.csv` | fund=XLK, variant=insample | `sd_X_ww` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.oos.mean_diff_X` | -0.60 | `backtest_network_vs_ww.csv` | fund=XLK, variant=oos | `mean_diff_X` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.oos.pred_mean_diff_X` | +0.03 | `backtest_network_vs_ww.csv` | fund=XLK, variant=oos | `pred_mean_diff_X` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.oos.mean_diff_X_january` | -0.48 | `backtest_network_vs_ww.csv` | fund=XLK, variant=oos | `mean_diff_X_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.oos.se_mean_diff_X_january` | 0.22 | `backtest_network_vs_ww.csv` | fund=XLK, variant=oos | `se_mean_diff_X_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.oos.mean_excess_return` | 0.137 | `backtest_network_vs_ww.csv` | fund=XLK, variant=oos | `mean_excess_return` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.oos.corr_diff_excess_return` | -0.62 | `backtest_network_vs_ww.csv` | fund=XLK, variant=oos | `corr_diff_excess_return` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.oos.slope_january` | -3.7 | `backtest_network_vs_ww.csv` | fund=XLK, variant=oos | `slope_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.oos.se_slope_january` | 0.8 | `backtest_network_vs_ww.csv` | fund=XLK, variant=oos | `se_slope_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.oos.intercept_january` | -0.09 | `backtest_network_vs_ww.csv` | fund=XLK, variant=oos | `intercept_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.oos.se_intercept_january` | 0.14 | `backtest_network_vs_ww.csv` | fund=XLK, variant=oos | `se_intercept_january` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.oos.sd_X_network` | 1.37 | `backtest_network_vs_ww.csv` | fund=XLK, variant=oos | `sd_X_network` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest_network_vs_ww.XLK.oos.sd_X_ww` | 1.45 | `backtest_network_vs_ww.csv` | fund=XLK, variant=oos | `sd_X_ww` | X(network) - X(WW band) per contract vs the fund's realised excess return |
| `backtest.provenance` | (table) | `backtest_provenance.csv` | all | `all` | data and dates behind every estimate in every backtest variant |

## Combined book (Phase 11)

| Key | Value | File | Row | Column | Note |
|---|---|---|---|---|---|
| `book.gaussian_copula.chosen.sum_P` | 12.67 | `book.csv` | world=gaussian copula, strategy_set=chosen | `sum_P` |  |
| `book.gaussian_copula.chosen.P_star_book` | 12.12 | `book.csv` | world=gaussian copula, strategy_set=chosen | `P_star_book` |  |
| `book.gaussian_copula.chosen.se_P_star_book` | 0.039 | `book.csv` | world=gaussian copula, strategy_set=chosen | `se_P_star_book` |  |
| `book.gaussian_copula.chosen.sum_P_star_i` | 11.31 | `book.csv` | world=gaussian copula, strategy_set=chosen | `sum_P_star_i` |  |
| `book.gaussian_copula.chosen.gamma_sum_cov` | +0.81 | `book.csv` | world=gaussian copula, strategy_set=chosen | `gamma_sum_cov` |  |
| `book.gaussian_copula.chosen.diversification_vs_sum_P_star_i` | -0.81 | `book.csv` | world=gaussian copula, strategy_set=chosen | `diversification_vs_sum_P_star_i` |  |
| `book.gaussian_copula.chosen.margin_sum_P_minus_P_star_book` | +0.55 | `book.csv` | world=gaussian copula, strategy_set=chosen | `margin_sum_P_minus_P_star_book` |  |
| `book.gaussian_copula.chosen.SD_X_book` | 5.48 | `book.csv` | world=gaussian copula, strategy_set=chosen | `SD_X_book` |  |
| `book.gaussian_copula.chosen.write_again` | yes | `book.csv` | world=gaussian copula, strategy_set=chosen | `write_again` |  |
| `book.gaussian_copula.ww.sum_P` | 12.67 | `book.csv` | world=gaussian copula, strategy_set=ww | `sum_P` |  |
| `book.gaussian_copula.ww.P_star_book` | 12.60 | `book.csv` | world=gaussian copula, strategy_set=ww | `P_star_book` |  |
| `book.gaussian_copula.ww.se_P_star_book` | 0.043 | `book.csv` | world=gaussian copula, strategy_set=ww | `se_P_star_book` |  |
| `book.gaussian_copula.ww.sum_P_star_i` | 11.65 | `book.csv` | world=gaussian copula, strategy_set=ww | `sum_P_star_i` |  |
| `book.gaussian_copula.ww.gamma_sum_cov` | +0.95 | `book.csv` | world=gaussian copula, strategy_set=ww | `gamma_sum_cov` |  |
| `book.gaussian_copula.ww.diversification_vs_sum_P_star_i` | -0.95 | `book.csv` | world=gaussian copula, strategy_set=ww | `diversification_vs_sum_P_star_i` |  |
| `book.gaussian_copula.ww.margin_sum_P_minus_P_star_book` | +0.07 | `book.csv` | world=gaussian copula, strategy_set=ww | `margin_sum_P_minus_P_star_book` |  |
| `book.gaussian_copula.ww.SD_X_book` | 5.80 | `book.csv` | world=gaussian copula, strategy_set=ww | `SD_X_book` |  |
| `book.gaussian_copula.ww.write_again` | yes | `book.csv` | world=gaussian copula, strategy_set=ww | `write_again` |  |
| `book.gaussian_copula.unhedged.sum_P` | 12.67 | `book.csv` | world=gaussian copula, strategy_set=unhedged | `sum_P` |  |
| `book.gaussian_copula.unhedged.P_star_book` | 35.42 | `book.csv` | world=gaussian copula, strategy_set=unhedged | `P_star_book` |  |
| `book.gaussian_copula.unhedged.se_P_star_book` | 0.356 | `book.csv` | world=gaussian copula, strategy_set=unhedged | `se_P_star_book` |  |
| `book.gaussian_copula.unhedged.sum_P_star_i` | 26.90 | `book.csv` | world=gaussian copula, strategy_set=unhedged | `sum_P_star_i` |  |
| `book.gaussian_copula.unhedged.gamma_sum_cov` | +8.52 | `book.csv` | world=gaussian copula, strategy_set=unhedged | `gamma_sum_cov` |  |
| `book.gaussian_copula.unhedged.diversification_vs_sum_P_star_i` | -8.52 | `book.csv` | world=gaussian copula, strategy_set=unhedged | `diversification_vs_sum_P_star_i` |  |
| `book.gaussian_copula.unhedged.margin_sum_P_minus_P_star_book` | -22.75 | `book.csv` | world=gaussian copula, strategy_set=unhedged | `margin_sum_P_minus_P_star_book` |  |
| `book.gaussian_copula.unhedged.SD_X_book` | 16.54 | `book.csv` | world=gaussian copula, strategy_set=unhedged | `SD_X_book` |  |
| `book.gaussian_copula.unhedged.write_again` | no at 12.67; yes at >= 35.42 | `book.csv` | world=gaussian copula, strategy_set=unhedged | `write_again` |  |
| `book.joint_FHS.chosen.sum_P` | 12.67 | `book.csv` | world=joint FHS, strategy_set=chosen | `sum_P` |  |
| `book.joint_FHS.chosen.P_star_book` | 16.03 | `book.csv` | world=joint FHS, strategy_set=chosen | `P_star_book` |  |
| `book.joint_FHS.chosen.se_P_star_book` | 0.060 | `book.csv` | world=joint FHS, strategy_set=chosen | `se_P_star_book` |  |
| `book.joint_FHS.chosen.sum_P_star_i` | 14.26 | `book.csv` | world=joint FHS, strategy_set=chosen | `sum_P_star_i` |  |
| `book.joint_FHS.chosen.gamma_sum_cov` | +1.77 | `book.csv` | world=joint FHS, strategy_set=chosen | `gamma_sum_cov` |  |
| `book.joint_FHS.chosen.diversification_vs_sum_P_star_i` | -1.77 | `book.csv` | world=joint FHS, strategy_set=chosen | `diversification_vs_sum_P_star_i` |  |
| `book.joint_FHS.chosen.margin_sum_P_minus_P_star_book` | -3.36 | `book.csv` | world=joint FHS, strategy_set=chosen | `margin_sum_P_minus_P_star_book` |  |
| `book.joint_FHS.chosen.SD_X_book` | 7.04 | `book.csv` | world=joint FHS, strategy_set=chosen | `SD_X_book` |  |
| `book.joint_FHS.chosen.write_again` | no at 12.67; yes at >= 16.03 | `book.csv` | world=joint FHS, strategy_set=chosen | `write_again` |  |
| `book.joint_FHS.ww.sum_P` | 12.67 | `book.csv` | world=joint FHS, strategy_set=ww | `sum_P` |  |
| `book.joint_FHS.ww.P_star_book` | 17.01 | `book.csv` | world=joint FHS, strategy_set=ww | `P_star_book` |  |
| `book.joint_FHS.ww.se_P_star_book` | 0.067 | `book.csv` | world=joint FHS, strategy_set=ww | `se_P_star_book` |  |
| `book.joint_FHS.ww.sum_P_star_i` | 14.88 | `book.csv` | world=joint FHS, strategy_set=ww | `sum_P_star_i` |  |
| `book.joint_FHS.ww.gamma_sum_cov` | +2.13 | `book.csv` | world=joint FHS, strategy_set=ww | `gamma_sum_cov` |  |
| `book.joint_FHS.ww.diversification_vs_sum_P_star_i` | -2.13 | `book.csv` | world=joint FHS, strategy_set=ww | `diversification_vs_sum_P_star_i` |  |
| `book.joint_FHS.ww.margin_sum_P_minus_P_star_book` | -4.34 | `book.csv` | world=joint FHS, strategy_set=ww | `margin_sum_P_minus_P_star_book` |  |
| `book.joint_FHS.ww.SD_X_book` | 7.62 | `book.csv` | world=joint FHS, strategy_set=ww | `SD_X_book` |  |
| `book.joint_FHS.ww.write_again` | no at 12.67; yes at >= 17.01 | `book.csv` | world=joint FHS, strategy_set=ww | `write_again` |  |
| `book.joint_FHS.unhedged.sum_P` | 12.67 | `book.csv` | world=joint FHS, strategy_set=unhedged | `sum_P` |  |
| `book.joint_FHS.unhedged.P_star_book` | 53.88 | `book.csv` | world=joint FHS, strategy_set=unhedged | `P_star_book` |  |
| `book.joint_FHS.unhedged.se_P_star_book` | 0.530 | `book.csv` | world=joint FHS, strategy_set=unhedged | `se_P_star_book` |  |
| `book.joint_FHS.unhedged.sum_P_star_i` | 38.58 | `book.csv` | world=joint FHS, strategy_set=unhedged | `sum_P_star_i` |  |
| `book.joint_FHS.unhedged.gamma_sum_cov` | +15.30 | `book.csv` | world=joint FHS, strategy_set=unhedged | `gamma_sum_cov` |  |
| `book.joint_FHS.unhedged.diversification_vs_sum_P_star_i` | -15.30 | `book.csv` | world=joint FHS, strategy_set=unhedged | `diversification_vs_sum_P_star_i` |  |
| `book.joint_FHS.unhedged.margin_sum_P_minus_P_star_book` | -41.21 | `book.csv` | world=joint FHS, strategy_set=unhedged | `margin_sum_P_minus_P_star_book` |  |
| `book.joint_FHS.unhedged.SD_X_book` | 20.97 | `book.csv` | world=joint FHS, strategy_set=unhedged | `SD_X_book` |  |
| `book.joint_FHS.unhedged.write_again` | no at 12.67; yes at >= 53.88 | `book.csv` | world=joint FHS, strategy_set=unhedged | `write_again` |  |
| `book_cov.gaussian_copula.chosen.VTI-GLD.corr_X` | 0.001 | `book_cov.csv` | world=gaussian copula, strategy_set=chosen, pair=VTI-GLD | `corr_X` |  |
| `book_cov.gaussian_copula.chosen.VTI-GLD.gamma_cov` | +0.001 | `book_cov.csv` | world=gaussian copula, strategy_set=chosen, pair=VTI-GLD | `gamma_cov` |  |
| `book_cov.gaussian_copula.chosen.VTI-XLK.corr_X` | 0.530 | `book_cov.csv` | world=gaussian copula, strategy_set=chosen, pair=VTI-XLK | `corr_X` |  |
| `book_cov.gaussian_copula.chosen.VTI-XLK.gamma_cov` | +0.814 | `book_cov.csv` | world=gaussian copula, strategy_set=chosen, pair=VTI-XLK | `gamma_cov` |  |
| `book_cov.gaussian_copula.chosen.GLD-XLK.corr_X` | -0.002 | `book_cov.csv` | world=gaussian copula, strategy_set=chosen, pair=GLD-XLK | `corr_X` |  |
| `book_cov.gaussian_copula.chosen.GLD-XLK.gamma_cov` | -0.003 | `book_cov.csv` | world=gaussian copula, strategy_set=chosen, pair=GLD-XLK | `gamma_cov` |  |
| `book_cov.gaussian_copula.ww.VTI-GLD.corr_X` | -0.000 | `book_cov.csv` | world=gaussian copula, strategy_set=ww, pair=VTI-GLD | `corr_X` |  |
| `book_cov.gaussian_copula.ww.VTI-GLD.gamma_cov` | -0.000 | `book_cov.csv` | world=gaussian copula, strategy_set=ww, pair=VTI-GLD | `gamma_cov` |  |
| `book_cov.gaussian_copula.ww.VTI-XLK.corr_X` | 0.540 | `book_cov.csv` | world=gaussian copula, strategy_set=ww, pair=VTI-XLK | `corr_X` |  |
| `book_cov.gaussian_copula.ww.VTI-XLK.gamma_cov` | +0.952 | `book_cov.csv` | world=gaussian copula, strategy_set=ww, pair=VTI-XLK | `gamma_cov` |  |
| `book_cov.gaussian_copula.ww.GLD-XLK.corr_X` | -0.001 | `book_cov.csv` | world=gaussian copula, strategy_set=ww, pair=GLD-XLK | `corr_X` |  |
| `book_cov.gaussian_copula.ww.GLD-XLK.gamma_cov` | -0.001 | `book_cov.csv` | world=gaussian copula, strategy_set=ww, pair=GLD-XLK | `gamma_cov` |  |
| `book_cov.gaussian_copula.unhedged.VTI-GLD.corr_X` | 0.025 | `book_cov.csv` | world=gaussian copula, strategy_set=unhedged, pair=VTI-GLD | `corr_X` |  |
| `book_cov.gaussian_copula.unhedged.VTI-GLD.gamma_cov` | +0.135 | `book_cov.csv` | world=gaussian copula, strategy_set=unhedged, pair=VTI-GLD | `gamma_cov` |  |
| `book_cov.gaussian_copula.unhedged.VTI-XLK.corr_X` | 0.596 | `book_cov.csv` | world=gaussian copula, strategy_set=unhedged, pair=VTI-XLK | `corr_X` |  |
| `book_cov.gaussian_copula.unhedged.VTI-XLK.gamma_cov` | +8.222 | `book_cov.csv` | world=gaussian copula, strategy_set=unhedged, pair=VTI-XLK | `gamma_cov` |  |
| `book_cov.gaussian_copula.unhedged.GLD-XLK.corr_X` | 0.016 | `book_cov.csv` | world=gaussian copula, strategy_set=unhedged, pair=GLD-XLK | `corr_X` |  |
| `book_cov.gaussian_copula.unhedged.GLD-XLK.gamma_cov` | +0.162 | `book_cov.csv` | world=gaussian copula, strategy_set=unhedged, pair=GLD-XLK | `gamma_cov` |  |
| `book_cov.joint_FHS.chosen.VTI-GLD.corr_X` | 0.075 | `book_cov.csv` | world=joint FHS, strategy_set=chosen, pair=VTI-GLD | `corr_X` |  |
| `book_cov.joint_FHS.chosen.VTI-GLD.gamma_cov` | +0.092 | `book_cov.csv` | world=joint FHS, strategy_set=chosen, pair=VTI-GLD | `gamma_cov` |  |
| `book_cov.joint_FHS.chosen.VTI-XLK.corr_X` | 0.601 | `book_cov.csv` | world=joint FHS, strategy_set=chosen, pair=VTI-XLK | `corr_X` |  |
| `book_cov.joint_FHS.chosen.VTI-XLK.gamma_cov` | +1.571 | `book_cov.csv` | world=joint FHS, strategy_set=chosen, pair=VTI-XLK | `gamma_cov` |  |
| `book_cov.joint_FHS.chosen.GLD-XLK.corr_X` | 0.059 | `book_cov.csv` | world=joint FHS, strategy_set=chosen, pair=GLD-XLK | `corr_X` |  |
| `book_cov.joint_FHS.chosen.GLD-XLK.gamma_cov` | +0.103 | `book_cov.csv` | world=joint FHS, strategy_set=chosen, pair=GLD-XLK | `gamma_cov` |  |
| `book_cov.joint_FHS.ww.VTI-GLD.corr_X` | 0.077 | `book_cov.csv` | world=joint FHS, strategy_set=ww, pair=VTI-GLD | `corr_X` |  |
| `book_cov.joint_FHS.ww.VTI-GLD.gamma_cov` | +0.104 | `book_cov.csv` | world=joint FHS, strategy_set=ww, pair=VTI-GLD | `gamma_cov` |  |
| `book_cov.joint_FHS.ww.VTI-XLK.corr_X` | 0.608 | `book_cov.csv` | world=joint FHS, strategy_set=ww, pair=VTI-XLK | `corr_X` |  |
| `book_cov.joint_FHS.ww.VTI-XLK.gamma_cov` | +1.911 | `book_cov.csv` | world=joint FHS, strategy_set=ww, pair=VTI-XLK | `gamma_cov` |  |
| `book_cov.joint_FHS.ww.GLD-XLK.corr_X` | 0.062 | `book_cov.csv` | world=joint FHS, strategy_set=ww, pair=GLD-XLK | `corr_X` |  |
| `book_cov.joint_FHS.ww.GLD-XLK.gamma_cov` | +0.113 | `book_cov.csv` | world=joint FHS, strategy_set=ww, pair=GLD-XLK | `gamma_cov` |  |
| `book_cov.joint_FHS.unhedged.VTI-GLD.corr_X` | 0.051 | `book_cov.csv` | world=joint FHS, strategy_set=unhedged, pair=VTI-GLD | `corr_X` |  |
| `book_cov.joint_FHS.unhedged.VTI-GLD.gamma_cov` | +0.400 | `book_cov.csv` | world=joint FHS, strategy_set=unhedged, pair=VTI-GLD | `gamma_cov` |  |
| `book_cov.joint_FHS.unhedged.VTI-XLK.corr_X` | 0.607 | `book_cov.csv` | world=joint FHS, strategy_set=unhedged, pair=VTI-XLK | `corr_X` |  |
| `book_cov.joint_FHS.unhedged.VTI-XLK.gamma_cov` | +14.422 | `book_cov.csv` | world=joint FHS, strategy_set=unhedged, pair=VTI-XLK | `gamma_cov` |  |
| `book_cov.joint_FHS.unhedged.GLD-XLK.corr_X` | 0.038 | `book_cov.csv` | world=joint FHS, strategy_set=unhedged, pair=GLD-XLK | `corr_X` |  |
| `book_cov.joint_FHS.unhedged.GLD-XLK.gamma_cov` | +0.477 | `book_cov.csv` | world=joint FHS, strategy_set=unhedged, pair=GLD-XLK | `gamma_cov` |  |
| `book_backtest.insample.proposed_hedge.n_common_starts` | 216 | `book_backtest.csv` | strategy_set=proposed hedge (2026 network, in-sample) | `n_common_starts` |  |
| `book_backtest.insample.proposed_hedge.realised_mean_X_book` | -7.96 | `book_backtest.csv` | strategy_set=proposed hedge (2026 network, in-sample) | `realised_mean_X_book` |  |
| `book_backtest.insample.proposed_hedge.realised_SD_X_book` | 3.80 | `book_backtest.csv` | strategy_set=proposed hedge (2026 network, in-sample) | `realised_SD_X_book` |  |
| `book_backtest.insample.proposed_hedge.historical_P_star_book` | 9.40 | `book_backtest.csv` | strategy_set=proposed hedge (2026 network, in-sample) | `historical_P_star_book` |  |
| `book_backtest.insample.proposed_hedge.realised_corr_VTI_XLK` | 0.76 | `book_backtest.csv` | strategy_set=proposed hedge (2026 network, in-sample) | `realised_corr_VTI_XLK` |  |
| `book_backtest.insample.proposed_hedge.realised_corr_VTI_GLD` | 0.47 | `book_backtest.csv` | strategy_set=proposed hedge (2026 network, in-sample) | `realised_corr_VTI_GLD` |  |
| `book_backtest.insample.proposed_hedge.realised_corr_GLD_XLK` | 0.31 | `book_backtest.csv` | strategy_set=proposed hedge (2026 network, in-sample) | `realised_corr_GLD_XLK` |  |
| `book_backtest.insample.proposed_hedge.historical_sum_P_star_i` | 8.67 | `book_backtest.csv` | strategy_set=proposed hedge (2026 network, in-sample) | `historical_sum_P_star_i` |  |
| `book_backtest.insample.proposed_hedge.historical_gamma_sum_cov` | +0.73 | `book_backtest.csv` | strategy_set=proposed hedge (2026 network, in-sample) | `historical_gamma_sum_cov` |  |
| `book_backtest.insample.proposed_hedge.frac_book_W_negative` | 0.088 | `book_backtest.csv` | strategy_set=proposed hedge (2026 network, in-sample) | `frac_book_W_negative` |  |
| `book_backtest.insample.proposed_hedge.worst_X_book` | -21.69 | `book_backtest.csv` | strategy_set=proposed hedge (2026 network, in-sample) | `worst_X_book` |  |
| `book_backtest.insample.proposed_hedge.worst_start` | 2008-02-01 | `book_backtest.csv` | strategy_set=proposed hedge (2026 network, in-sample) | `worst_start` |  |
| `book_backtest.oos.WW_band.n_common_starts` | 216 | `book_backtest.csv` | strategy_set=WW band (out-of-sample vol, in-sample m) | `n_common_starts` |  |
| `book_backtest.oos.WW_band.realised_mean_X_book` | -7.04 | `book_backtest.csv` | strategy_set=WW band (out-of-sample vol, in-sample m) | `realised_mean_X_book` |  |
| `book_backtest.oos.WW_band.realised_SD_X_book` | 4.56 | `book_backtest.csv` | strategy_set=WW band (out-of-sample vol, in-sample m) | `realised_SD_X_book` |  |
| `book_backtest.oos.WW_band.historical_P_star_book` | 9.10 | `book_backtest.csv` | strategy_set=WW band (out-of-sample vol, in-sample m) | `historical_P_star_book` |  |
| `book_backtest.oos.WW_band.realised_corr_VTI_XLK` | 0.83 | `book_backtest.csv` | strategy_set=WW band (out-of-sample vol, in-sample m) | `realised_corr_VTI_XLK` |  |
| `book_backtest.oos.WW_band.realised_corr_VTI_GLD` | 0.52 | `book_backtest.csv` | strategy_set=WW band (out-of-sample vol, in-sample m) | `realised_corr_VTI_GLD` |  |
| `book_backtest.oos.WW_band.realised_corr_GLD_XLK` | 0.37 | `book_backtest.csv` | strategy_set=WW band (out-of-sample vol, in-sample m) | `realised_corr_GLD_XLK` |  |
| `book_backtest.oos.WW_band.historical_sum_P_star_i` | 7.99 | `book_backtest.csv` | strategy_set=WW band (out-of-sample vol, in-sample m) | `historical_sum_P_star_i` |  |
| `book_backtest.oos.WW_band.historical_gamma_sum_cov` | +1.12 | `book_backtest.csv` | strategy_set=WW band (out-of-sample vol, in-sample m) | `historical_gamma_sum_cov` |  |
| `book_backtest.oos.WW_band.frac_book_W_negative` | 0.088 | `book_backtest.csv` | strategy_set=WW band (out-of-sample vol, in-sample m) | `frac_book_W_negative` |  |
| `book_backtest.oos.WW_band.worst_X_book` | -25.87 | `book_backtest.csv` | strategy_set=WW band (out-of-sample vol, in-sample m) | `worst_X_book` |  |
| `book_backtest.oos.WW_band.worst_start` | 2008-02-01 | `book_backtest.csv` | strategy_set=WW band (out-of-sample vol, in-sample m) | `worst_start` |  |
| `book_backtest.insample.unhedged.n_common_starts` | 216 | `book_backtest.csv` | strategy_set=unhedged (in-sample boundary) | `n_common_starts` |  |
| `book_backtest.insample.unhedged.realised_mean_X_book` | -2.43 | `book_backtest.csv` | strategy_set=unhedged (in-sample boundary) | `realised_mean_X_book` |  |
| `book_backtest.insample.unhedged.realised_SD_X_book` | 9.15 | `book_backtest.csv` | strategy_set=unhedged (in-sample boundary) | `realised_SD_X_book` |  |
| `book_backtest.insample.unhedged.historical_P_star_book` | 10.77 | `book_backtest.csv` | strategy_set=unhedged (in-sample boundary) | `historical_P_star_book` |  |
| `book_backtest.insample.unhedged.realised_corr_VTI_XLK` | 0.92 | `book_backtest.csv` | strategy_set=unhedged (in-sample boundary) | `realised_corr_VTI_XLK` |  |
| `book_backtest.insample.unhedged.realised_corr_VTI_GLD` | -0.05 | `book_backtest.csv` | strategy_set=unhedged (in-sample boundary) | `realised_corr_VTI_GLD` |  |
| `book_backtest.insample.unhedged.realised_corr_GLD_XLK` | -0.04 | `book_backtest.csv` | strategy_set=unhedged (in-sample boundary) | `realised_corr_GLD_XLK` |  |
| `book_backtest.insample.unhedged.historical_sum_P_star_i` | 7.03 | `book_backtest.csv` | strategy_set=unhedged (in-sample boundary) | `historical_sum_P_star_i` |  |
| `book_backtest.insample.unhedged.historical_gamma_sum_cov` | +3.74 | `book_backtest.csv` | strategy_set=unhedged (in-sample boundary) | `historical_gamma_sum_cov` |  |
| `book_backtest.insample.unhedged.frac_book_W_negative` | 0.056 | `book_backtest.csv` | strategy_set=unhedged (in-sample boundary) | `frac_book_W_negative` |  |
| `book_backtest.insample.unhedged.worst_X_book` | -54.99 | `book_backtest.csv` | strategy_set=unhedged (in-sample boundary) | `worst_X_book` |  |
| `book_backtest.insample.unhedged.worst_start` | 2008-06-02 | `book_backtest.csv` | strategy_set=unhedged (in-sample boundary) | `worst_start` |  |
