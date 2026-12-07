| check | fund | world | value | reference | pass | detail |
|---|---|---|---|---|---|---|
| C3 | VTI | GJR-t test seed | 3.00704 | 4.1084 | True | max\|z\| over 251 steps; beyond 3SE: 1 (exp 0.68); chi2 p=0.660 |
| ex-date identity | VTI | GJR-t test seed | 8.674e-19 | 1e-12 | True | max \|delta_t/(I_t+delta_t) - q_t\| on projected ex-dates |
| info: floor hits | VTI | GJR-t test seed | 16 |  | True | same draws as Phase 3 (vol_diagnostics.csv) |
| info: sigma_bar clamped to table max | VTI | GJR-t test seed | 0.00109187 |  | True | fraction of path-steps t<N (all paths) with sigma_bar > 0.050/day; below min: 0.00e+00 |
| C7 | VTI | GJR-t test seed | 9.379e-13 | 1e-10 | True | unhedged: max \|W_recursion - W_discounted\|; E[W]=1.4706, SD(W)=6.0476, E[C]=0.0000 |
| unhedged identity | VTI | GJR-t test seed | 9.379e-13 | 1e-10 | True | max \|W - (P - D_tau payoff)\| and max \|C\| (must be 0) |
| info: P(knock-out) | VTI | GJR-t test seed | 0.47882 |  | True | mean tau = 170.1 |
| info: P(early exercise) | VTI | GJR-t test seed | 0.11947 |  | True | mean tau = 170.1 |
| info: P(exercised at N) | VTI | GJR-t test seed | 0.01346 |  | True | mean tau = 170.1 |
| info: P(expired OTM) | VTI | GJR-t test seed | 0.38825 |  | True | mean tau = 170.1 |
| C7 | VTI | GJR-t test seed | 1.164e-12 | 1e-10 | True | delta_k1: max \|W_recursion - W_discounted\|; E[W]=0.3273, SD(W)=2.3070, E[C]=1.2009 |
| C7 | VTI | GJR-t test seed | 1.07e-12 | 1e-10 | True | delta_k3: max \|W_recursion - W_discounted\|; E[W]=0.7440, SD(W)=2.2610, E[C]=0.7757 |
| C7 | VTI | GJR-t test seed | 1.081e-12 | 1e-10 | True | delta_k5: max \|W_recursion - W_discounted\|; E[W]=0.8815, SD(W)=2.3176, E[C]=0.6355 |
| C7 | VTI | GJR-t test seed | 1.037e-12 | 1e-10 | True | ww_m1: max \|W_recursion - W_discounted\|; E[W]=1.2253, SD(W)=2.4587, E[C]=0.2874 |
| C8 | VTI | GBM s=0.01286/day | 1.68107 | 1.67212 | True | unhedged mean discounted payoff vs grid V0; SE=0.01287, z=+0.70 |
| C9 | VTI | GBM s=0.01286/day, c=0 | 0.277895 | 4.06944 | True | daily delta SD(W) / unhedged SD(W) = 0.068 (pass if < 0.25, set before run); E[W] delta=1.5284 vs unhedged 1.5189 |
| C7 | VTI | GBM s=0.01286/day | 1.063e-12 | 1e-10 | True | unhedged and daily delta (c=0) |
| C3 | GLD | GJR-t test seed | 3.55582 | 4.1084 | True | max\|z\| over 251 steps; beyond 3SE: 1 (exp 0.68); chi2 p=0.194 |
| info: floor hits | GLD | GJR-t test seed | 0 |  | True | same draws as Phase 3 (vol_diagnostics.csv) |
| info: sigma_bar clamped to table max | GLD | GJR-t test seed | 0.0025012 |  | True | fraction of path-steps t<N (all paths) with sigma_bar > 0.050/day; below min: 0.00e+00 |
| C7 | GLD | GJR-t test seed | 8.669e-13 | 1e-10 | True | unhedged: max \|W_recursion - W_discounted\|; E[W]=1.3111, SD(W)=4.5230, E[C]=0.0000 |
| unhedged identity | GLD | GJR-t test seed | 8.669e-13 | 1e-10 | True | max \|W - (P - D_tau payoff)\| and max \|C\| (must be 0) |
| info: P(knock-out) | GLD | GJR-t test seed | 0.51374 |  | True | mean tau = 158.4 |
| info: P(early exercise) | GLD | GJR-t test seed | 0.16791 |  | True | mean tau = 158.4 |
| info: P(exercised at N) | GLD | GJR-t test seed | 0.0182 |  | True | mean tau = 158.4 |
| info: P(expired OTM) | GLD | GJR-t test seed | 0.30015 |  | True | mean tau = 158.4 |
| C7 | GLD | GJR-t test seed | 1.014e-12 | 1e-10 | True | delta_k1: max \|W_recursion - W_discounted\|; E[W]=0.0944, SD(W)=1.8523, E[C]=1.2593 |
| C7 | GLD | GJR-t test seed | 1.061e-12 | 1e-10 | True | delta_k3: max \|W_recursion - W_discounted\|; E[W]=0.5129, SD(W)=1.8311, E[C]=0.8344 |
| C7 | GLD | GJR-t test seed | 9.939e-13 | 1e-10 | True | delta_k5: max \|W_recursion - W_discounted\|; E[W]=0.6451, SD(W)=1.8748, E[C]=0.6971 |
| C7 | GLD | GJR-t test seed | 1.002e-12 | 1e-10 | True | ww_m1: max \|W_recursion - W_discounted\|; E[W]=1.0122, SD(W)=2.0439, E[C]=0.3222 |
| C8 | GLD | GBM s=0.01561/day | 2.46868 | 2.45793 | True | unhedged mean discounted payoff vs grid V0; SE=0.01692, z=+0.64 |
| C9 | GLD | GBM s=0.01561/day, c=0 | 0.348756 | 5.35121 | True | daily delta SD(W) / unhedged SD(W) = 0.065 (pass if < 0.25, set before run); E[W] delta=0.5827 vs unhedged 0.5713 |
| C7 | GLD | GBM s=0.01561/day | 1.097e-12 | 1e-10 | True | unhedged and daily delta (c=0) |
| C3 | XLK | GJR-t test seed | 3.15894 | 4.1084 | True | max\|z\| over 251 steps; beyond 3SE: 1 (exp 0.68); chi2 p=0.509 |
| ex-date identity | XLK | GJR-t test seed | 4.337e-19 | 1e-12 | True | max \|delta_t/(I_t+delta_t) - q_t\| on projected ex-dates |
| info: floor hits | XLK | GJR-t test seed | 106 |  | True | same draws as Phase 3 (vol_diagnostics.csv) |
| info: sigma_bar clamped to table max | XLK | GJR-t test seed | 0.0194262 |  | True | fraction of path-steps t<N (all paths) with sigma_bar > 0.050/day; below min: 0.00e+00 |
| C7 | XLK | GJR-t test seed | 9.948e-13 | 1e-10 | True | unhedged: max \|W_recursion - W_discounted\|; E[W]=1.7891, SD(W)=11.4849, E[C]=0.0000 |
| unhedged identity | XLK | GJR-t test seed | 9.948e-13 | 1e-10 | True | max \|W - (P - D_tau payoff)\| and max \|C\| (must be 0) |
| info: P(knock-out) | XLK | GJR-t test seed | 0.51336 |  | True | mean tau = 144.4 |
| info: P(early exercise) | XLK | GJR-t test seed | 0.20349 |  | True | mean tau = 144.4 |
| info: P(exercised at N) | XLK | GJR-t test seed | 0.01705 |  | True | mean tau = 144.4 |
| info: P(expired OTM) | XLK | GJR-t test seed | 0.2661 |  | True | mean tau = 144.4 |
| C7 | XLK | GJR-t test seed | 1.232e-12 | 1e-10 | True | delta_k1: max \|W_recursion - W_discounted\|; E[W]=0.3609, SD(W)=3.5746, E[C]=1.4523 |
| C7 | XLK | GJR-t test seed | 1.182e-12 | 1e-10 | True | delta_k3: max \|W_recursion - W_discounted\|; E[W]=0.8218, SD(W)=3.6607, E[C]=0.9855 |
| C7 | XLK | GJR-t test seed | 1.133e-12 | 1e-10 | True | delta_k5: max \|W_recursion - W_discounted\|; E[W]=0.9690, SD(W)=3.7704, E[C]=0.8311 |
| C7 | XLK | GJR-t test seed | 1.173e-12 | 1e-10 | True | ww_m1: max \|W_recursion - W_discounted\|; E[W]=1.2833, SD(W)=3.9072, E[C]=0.5141 |
| C8 | XLK | GBM s=0.02535/day | 5.9651 | 5.93126 | True | unhedged mean discounted payoff vs grid V0; SE=0.03353, z=+1.01 |
| C9 | XLK | GBM s=0.02535/day, c=0 | 0.574357 | 10.6018 | True | daily delta SD(W) / unhedged SD(W) = 0.054 (pass if < 0.25, set before run); E[W] delta=0.4983 vs unhedged 0.4649 |
| C7 | XLK | GBM s=0.02535/day | 1.223e-12 | 1e-10 | True | unhedged and daily delta (c=0) |
