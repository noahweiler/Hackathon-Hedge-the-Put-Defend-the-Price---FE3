| fund | level | abs_diff | rel_diff | check | value | reference | detail | pass |
|---|---|---|---|---|---|---|---|---|
| VTI | all |  |  | mono/V_decreasing_in_I | 0.000108539 | 0.001 | max over levels and t of V_t(I_{i+1}) - V_t(I_i) | True |
| VTI | all |  |  | mono/Delta_in_[-1,0] | 7.301e-05 | 0.005 | Delta range -1.000031..+0.000073 (tolerance 0.005) | True |
| VTI | all |  |  | mono/b_below_K | 84.6178 | 85 | max b_t over t<N | True |
| VTI | all |  |  | mono/b_drops_explained | 0 | 0 | decreases of b_t not next to a calendar gap or within 25 days before an ex-date; levels with V0>=0.05; examples: [] | True |
| VTI | all |  |  | mono/b_nondecreasing_uniform_calendar | 0 | 0 | uniform du, q = 0 (time-homogeneous): number of decreases of b_t over ~6 levels | True |
| VTI | 0.0059163 | 8.975e-06 | 0.000121427 | C6 | 0.0739243 | 0.0739153 | n_logI 500->1000 | True |
| VTI | 0.0059163 | -2.052e-07 | -2.777e-06 | C6 | 0.0739151 | 0.0739153 | gh_nodes 41->81 | True |
| VTI | 0.00651903 | 6.482e-06 | 4.924e-05 | C6 | 0.13166 | 0.131653 | n_logI 500->1000 | True |
| VTI | 0.00651903 | -3.126e-07 | -2.374e-06 | C6 | 0.131653 | 0.131653 | gh_nodes 41->81 | True |
| VTI | 0.00718316 | 4.031e-06 | 1.843e-05 | C6 | 0.21875 | 0.218746 | n_logI 500->1000 | True |
| VTI | 0.00718316 | -2.384e-08 | -1.09e-07 | C6 | 0.218746 | 0.218746 | gh_nodes 41->81 | True |
| VTI | 0.00791495 | -1.051e-05 | -3.069e-05 | C6 | 0.34253 | 0.34254 | n_logI 500->1000 | True |
| VTI | 0.00791495 | 3.872e-08 | 1.13e-07 | C6 | 0.34254 | 0.34254 | gh_nodes 41->81 | True |
| VTI | 0.0087213 | -4.993e-06 | -9.798e-06 | C6 | 0.509573 | 0.509578 | n_logI 500->1000 | True |
| VTI | 0.0087213 | 1.32e-07 | 2.589e-07 | C6 | 0.509578 | 0.509578 | gh_nodes 41->81 | True |
| VTI | 0.00960979 | -2.644e-05 | -3.647e-05 | C6 | 0.724836 | 0.724863 | n_logI 500->1000 | True |
| VTI | 0.00960979 | 1.166e-07 | 1.608e-07 | C6 | 0.724863 | 0.724863 | gh_nodes 41->81 | True |
| VTI | 0.0105888 | -2.54e-05 | -2.564e-05 | C6 | 0.99092 | 0.990945 | n_logI 500->1000 | True |
| VTI | 0.0105888 | 2.268e-07 | 2.289e-07 | C6 | 0.990945 | 0.990945 | gh_nodes 41->81 | True |
| VTI | 0.0116675 | -4.141e-05 | -3.167e-05 | C6 | 1.30764 | 1.30768 | n_logI 500->1000 | True |
| VTI | 0.0116675 | 7.773e-07 | 5.944e-07 | C6 | 1.30768 | 1.30768 | gh_nodes 41->81 | True |
| VTI | 0.0128562 | -7.573e-05 | -4.529e-05 | C6 | 1.67204 | 1.67212 | n_logI 500->1000 | True |
| VTI | 0.0128562 | 1.234e-06 | 7.378e-07 | C6 | 1.67212 | 1.67212 | gh_nodes 41->81 | True |
| VTI | 0.0141659 | -7.997e-05 | -3.847e-05 | C6 | 2.07886 | 2.07894 | n_logI 500->1000 | True |
| VTI | 0.0141659 | 6.5e-07 | 3.126e-07 | C6 | 2.07894 | 2.07894 | gh_nodes 41->81 | True |
| VTI | 0.0156091 | -0.000105861 | -4.199e-05 | C6 | 2.52119 | 2.5213 | n_logI 500->1000 | True |
| VTI | 0.0156091 | 1.702e-06 | 6.749e-07 | C6 | 2.5213 | 2.5213 | gh_nodes 41->81 | True |
| VTI | 0.0171993 | -0.000110757 | -3.702e-05 | C6 | 2.99136 | 2.99148 | n_logI 500->1000 | True |
| VTI | 0.0171993 | 3.141e-06 | 1.05e-06 | C6 | 2.99148 | 2.99148 | gh_nodes 41->81 | True |
| VTI | 0.0189515 | -0.000143883 | -4.132e-05 | C6 | 3.48167 | 3.48182 | n_logI 500->1000 | True |
| VTI | 0.0189515 | 4.777e-06 | 1.372e-06 | C6 | 3.48182 | 3.48182 | gh_nodes 41->81 | True |
| VTI | 0.0208822 | -0.000132588 | -3.327e-05 | C6 | 3.9851 | 3.98523 | n_logI 500->1000 | True |
| VTI | 0.0208822 | 5.834e-06 | 1.464e-06 | C6 | 3.98524 | 3.98523 | gh_nodes 41->81 | True |
| VTI | 0.0230096 | -0.000134547 | -2.993e-05 | C6 | 4.49548 | 4.49561 | n_logI 500->1000 | True |
| VTI | 0.0230096 | 8.723e-06 | 1.94e-06 | C6 | 4.49562 | 4.49561 | gh_nodes 41->81 | True |
| VTI | 0.0253537 | -0.000314938 | -6.288e-05 | C6 | 5.00792 | 5.00823 | n_logI 500->1000 | True |
| VTI | 0.0253537 | -0.000122307 | -2.442e-05 | C6 | 5.00811 | 5.00823 | gh_nodes 41->81 | True |
| VTI | 0.0279366 | -0.000184721 | -3.347e-05 | C6 | 5.51887 | 5.51906 | n_logI 500->1000 | True |
| VTI | 0.0279366 | 1.986e-05 | 3.599e-06 | C6 | 5.51908 | 5.51906 | gh_nodes 41->81 | True |
| VTI | 0.0307827 | 6.676e-05 | 1.108e-05 | C6 | 6.02614 | 6.02607 | n_logI 500->1000 | True |
| VTI | 0.0307827 | 6.38e-05 | 1.059e-05 | C6 | 6.02614 | 6.02607 | gh_nodes 41->81 | True |
| VTI | 0.0339187 | -0.000152741 | -2.34e-05 | C6 | 6.52794 | 6.52809 | n_logI 500->1000 | True |
| VTI | 0.0339187 | -8.211e-05 | -1.258e-05 | C6 | 6.52801 | 6.52809 | gh_nodes 41->81 | True |
| VTI | 0.0373742 | 1.222e-05 | 1.739e-06 | C6 | 7.02408 | 7.02407 | n_logI 500->1000 | True |
| VTI | 0.0373742 | 0.000290743 | 4.139e-05 | C6 | 7.02436 | 7.02407 | gh_nodes 41->81 | True |
| VTI | 0.0411817 | -7.444e-05 | -9.904e-06 | C6 | 7.5157 | 7.51577 | n_logI 500->1000 | True |
| VTI | 0.0411817 | -0.000161704 | -2.152e-05 | C6 | 7.51561 | 7.51577 | gh_nodes 41->81 | True |
| VTI | 0.0453772 | -3.997e-05 | -4.995e-06 | C6 | 8.00234 | 8.00238 | n_logI 500->1000 | True |
| VTI | 0.0453772 | 0.000262922 | 3.286e-05 | C6 | 8.00264 | 8.00238 | gh_nodes 41->81 | True |
| VTI | 0.05 | -0.000129456 | -1.525e-05 | C6 | 8.48737 | 8.4875 | n_logI 500->1000 | True |
| VTI | 0.05 | -0.000247043 | -2.911e-05 | C6 | 8.48725 | 8.4875 | gh_nodes 41->81 | True |
| VTI | 0.0128562 | 0.00668848 | 0.004 | C5 | 1.67881 | 1.67212 | MC 500000 paths, SE=0.00574, z=+1.17 | True |
| GLD | all |  |  | mono/V_decreasing_in_I | 0.000248111 | 0.001 | max over levels and t of V_t(I_{i+1}) - V_t(I_i) | True |
| GLD | all |  |  | mono/Delta_in_[-1,0] | 8.044e-05 | 0.005 | Delta range -1.000339..+0.000080 (tolerance 0.005) | True |
| GLD | all |  |  | mono/b_below_K | 84.449 | 85 | max b_t over t<N | True |
| GLD | all |  |  | mono/b_drops_explained | 0 | 0 | decreases of b_t not next to a calendar gap or within 25 days before an ex-date; levels with V0>=0.05; examples: [] | True |
| GLD | all |  |  | mono/b_nondecreasing_uniform_calendar | 0 | 0 | uniform du, q = 0 (time-homogeneous): number of decreases of b_t over ~6 levels | True |
| GLD | 0.0059163 | 6.715e-06 | 0.000124508 | C6 | 0.0539356 | 0.0539289 | n_logI 500->1000 | True |
| GLD | 0.0059163 | -1.898e-07 | -3.52e-06 | C6 | 0.0539287 | 0.0539289 | gh_nodes 41->81 | True |
| GLD | 0.00651903 | 4.769e-06 | 4.731e-05 | C6 | 0.100797 | 0.100792 | n_logI 500->1000 | True |
| GLD | 0.00651903 | -3.559e-07 | -3.531e-06 | C6 | 0.100792 | 0.100792 | gh_nodes 41->81 | True |
| GLD | 0.00718316 | 4.968e-06 | 2.848e-05 | C6 | 0.174429 | 0.174424 | n_logI 500->1000 | True |
| GLD | 0.00718316 | -5.116e-08 | -2.933e-07 | C6 | 0.174424 | 0.174424 | gh_nodes 41->81 | True |
| GLD | 0.00791495 | 7.613e-06 | 2.692e-05 | C6 | 0.282863 | 0.282855 | n_logI 500->1000 | True |
| GLD | 0.00791495 | 5.847e-08 | 2.067e-07 | C6 | 0.282855 | 0.282855 | gh_nodes 41->81 | True |
| GLD | 0.0087213 | -8.888e-06 | -2.048e-05 | C6 | 0.433954 | 0.433963 | n_logI 500->1000 | True |
| GLD | 0.0087213 | 1.457e-07 | 3.358e-07 | C6 | 0.433963 | 0.433963 | gh_nodes 41->81 | True |
| GLD | 0.00960979 | -8.005e-06 | -1.261e-05 | C6 | 0.634566 | 0.634574 | n_logI 500->1000 | True |
| GLD | 0.00960979 | 9.497e-08 | 1.497e-07 | C6 | 0.634574 | 0.634574 | gh_nodes 41->81 | True |
| GLD | 0.0105888 | -2.259e-05 | -2.539e-05 | C6 | 0.889674 | 0.889697 | n_logI 500->1000 | True |
| GLD | 0.0105888 | 1.468e-07 | 1.651e-07 | C6 | 0.889697 | 0.889697 | gh_nodes 41->81 | True |
| GLD | 0.0116675 | -3.338e-05 | -2.778e-05 | C6 | 1.20163 | 1.20166 | n_logI 500->1000 | True |
| GLD | 0.0116675 | 5.761e-07 | 4.795e-07 | C6 | 1.20167 | 1.20166 | gh_nodes 41->81 | True |
| GLD | 0.0128562 | -3.348e-05 | -2.133e-05 | C6 | 1.5698 | 1.56984 | n_logI 500->1000 | True |
| GLD | 0.0128562 | 1.226e-06 | 7.812e-07 | C6 | 1.56984 | 1.56984 | gh_nodes 41->81 | True |
| GLD | 0.0141659 | -6.402e-05 | -3.216e-05 | C6 | 1.99056 | 1.99062 | n_logI 500->1000 | True |
| GLD | 0.0141659 | 6.301e-07 | 3.165e-07 | C6 | 1.99063 | 1.99062 | gh_nodes 41->81 | True |
| GLD | 0.0156091 | -6.392e-05 | -2.601e-05 | C6 | 2.45787 | 2.45793 | n_logI 500->1000 | True |
| GLD | 0.0156091 | 1.228e-06 | 4.995e-07 | C6 | 2.45793 | 2.45793 | gh_nodes 41->81 | True |
| GLD | 0.0171993 | -8.814e-05 | -2.973e-05 | C6 | 2.96398 | 2.96407 | n_logI 500->1000 | True |
| GLD | 0.0171993 | 2.307e-06 | 7.783e-07 | C6 | 2.96407 | 2.96407 | gh_nodes 41->81 | True |
| GLD | 0.0189515 | -0.000125082 | -3.573e-05 | C6 | 3.50037 | 3.50049 | n_logI 500->1000 | True |
| GLD | 0.0189515 | 3.826e-06 | 1.093e-06 | C6 | 3.5005 | 3.50049 | gh_nodes 41->81 | True |
| GLD | 0.0208822 | -6.358e-05 | -1.567e-05 | C6 | 4.05865 | 4.05871 | n_logI 500->1000 | True |
| GLD | 0.0208822 | 4.908e-06 | 1.209e-06 | C6 | 4.05872 | 4.05871 | gh_nodes 41->81 | True |
| GLD | 0.0230096 | -3.871e-05 | -8.358e-06 | C6 | 4.63086 | 4.6309 | n_logI 500->1000 | True |
| GLD | 0.0230096 | 7.051e-06 | 1.523e-06 | C6 | 4.63091 | 4.6309 | gh_nodes 41->81 | True |
| GLD | 0.0253537 | 0.00017997 | 3.454e-05 | C6 | 5.21029 | 5.21011 | n_logI 500->1000 | True |
| GLD | 0.0253537 | 0.000189063 | 3.629e-05 | C6 | 5.2103 | 5.21011 | gh_nodes 41->81 | True |
| GLD | 0.0279366 | 2.153e-06 | 3.717e-07 | C6 | 5.79144 | 5.79143 | n_logI 500->1000 | True |
| GLD | 0.0279366 | 2.071e-05 | 3.577e-06 | C6 | 5.79146 | 5.79143 | gh_nodes 41->81 | True |
| GLD | 0.0307827 | -4.687e-05 | -7.358e-06 | C6 | 6.37023 | 6.37028 | n_logI 500->1000 | True |
| GLD | 0.0307827 | 1.853e-06 | 2.908e-07 | C6 | 6.37028 | 6.37028 | gh_nodes 41->81 | True |
| GLD | 0.0339187 | -0.000196862 | -2.835e-05 | C6 | 6.94384 | 6.94404 | n_logI 500->1000 | True |
| GLD | 0.0339187 | -1.896e-05 | -2.73e-06 | C6 | 6.94402 | 6.94404 | gh_nodes 41->81 | True |
| GLD | 0.0373742 | 5.879e-06 | 7.827e-07 | C6 | 7.51093 | 7.51092 | n_logI 500->1000 | True |
| GLD | 0.0373742 | 0.000172462 | 2.296e-05 | C6 | 7.51109 | 7.51092 | gh_nodes 41->81 | True |
| GLD | 0.0411817 | -2.262e-05 | -2.803e-06 | C6 | 8.07112 | 8.07114 | n_logI 500->1000 | True |
| GLD | 0.0411817 | -0.000102008 | -1.264e-05 | C6 | 8.07104 | 8.07114 | gh_nodes 41->81 | True |
| GLD | 0.0453772 | -0.000127088 | -1.474e-05 | C6 | 8.62397 | 8.62409 | n_logI 500->1000 | True |
| GLD | 0.0453772 | 6.192e-05 | 7.18e-06 | C6 | 8.62416 | 8.62409 | gh_nodes 41->81 | True |
| GLD | 0.05 | 3.712e-05 | 4.047e-06 | C6 | 9.17153 | 9.17149 | n_logI 500->1000 | True |
| GLD | 0.05 | 6.873e-05 | 7.494e-06 | C6 | 9.17156 | 9.17149 | gh_nodes 41->81 | True |
| GLD | 0.0156091 | 0.0111636 | 0.00454188 | C5 | 2.46909 | 2.45793 | MC 500000 paths, SE=0.00756, z=+1.48 | True |
| XLK | all |  |  | mono/V_decreasing_in_I | 0.000421412 | 0.001 | max over levels and t of V_t(I_{i+1}) - V_t(I_i) | True |
| XLK | all |  |  | mono/Delta_in_[-1,0] | 0.000171895 | 0.005 | Delta range -1.000554..+0.000172 (tolerance 0.005) | True |
| XLK | all |  |  | mono/b_below_K | 84.4243 | 85 | max b_t over t<N | True |
| XLK | all |  |  | mono/b_drops_explained | 0 | 0 | decreases of b_t not next to a calendar gap or within 25 days before an ex-date; levels with V0>=0.05; examples: [] | True |
| XLK | all |  |  | mono/b_nondecreasing_uniform_calendar | 0 | 0 | uniform du, q = 0 (time-homogeneous): number of decreases of b_t over ~6 levels | True |
| XLK | 0.0059163 | 6.256e-06 | 0.000100527 | C6 | 0.0622418 | 0.0622355 | n_logI 500->1000 | True |
| XLK | 0.0059163 | -1.632e-07 | -2.623e-06 | C6 | 0.0622354 | 0.0622355 | gh_nodes 41->81 | True |
| XLK | 0.00651903 | 5.626e-06 | 4.943e-05 | C6 | 0.113822 | 0.113816 | n_logI 500->1000 | True |
| XLK | 0.00651903 | -3.592e-07 | -3.156e-06 | C6 | 0.113816 | 0.113816 | gh_nodes 41->81 | True |
| XLK | 0.00718316 | 5.089e-06 | 2.63e-05 | C6 | 0.193489 | 0.193484 | n_logI 500->1000 | True |
| XLK | 0.00718316 | -6.938e-08 | -3.586e-07 | C6 | 0.193484 | 0.193484 | gh_nodes 41->81 | True |
| XLK | 0.00791495 | 7.554e-06 | 2.442e-05 | C6 | 0.309342 | 0.309335 | n_logI 500->1000 | True |
| XLK | 0.00791495 | 5.558e-08 | 1.797e-07 | C6 | 0.309335 | 0.309335 | gh_nodes 41->81 | True |
| XLK | 0.0087213 | -7.836e-06 | -1.669e-05 | C6 | 0.469555 | 0.469563 | n_logI 500->1000 | True |
| XLK | 0.0087213 | 8.741e-08 | 1.862e-07 | C6 | 0.469563 | 0.469563 | gh_nodes 41->81 | True |
| XLK | 0.00960979 | -2.638e-07 | -3.869e-07 | C6 | 0.681878 | 0.681879 | n_logI 500->1000 | True |
| XLK | 0.00960979 | 8.696e-08 | 1.275e-07 | C6 | 0.681879 | 0.681879 | gh_nodes 41->81 | True |
| XLK | 0.0105888 | -3.332e-06 | -3.497e-06 | C6 | 0.952991 | 0.952995 | n_logI 500->1000 | True |
| XLK | 0.0105888 | 1.039e-07 | 1.09e-07 | C6 | 0.952995 | 0.952995 | gh_nodes 41->81 | True |
| XLK | 0.0116675 | -1.28e-05 | -9.942e-06 | C6 | 1.28776 | 1.28777 | n_logI 500->1000 | True |
| XLK | 0.0116675 | 5.195e-07 | 4.034e-07 | C6 | 1.28777 | 1.28777 | gh_nodes 41->81 | True |
| XLK | 0.0128562 | -1.81e-05 | -1.072e-05 | C6 | 1.68842 | 1.68844 | n_logI 500->1000 | True |
| XLK | 0.0128562 | 1.358e-06 | 8.041e-07 | C6 | 1.68844 | 1.68844 | gh_nodes 41->81 | True |
| XLK | 0.0141659 | -3.228e-05 | -1.498e-05 | C6 | 2.15412 | 2.15415 | n_logI 500->1000 | True |
| XLK | 0.0141659 | 7.334e-07 | 3.405e-07 | C6 | 2.15415 | 2.15415 | gh_nodes 41->81 | True |
| XLK | 0.0156091 | -3.91e-05 | -1.458e-05 | C6 | 2.68074 | 2.68078 | n_logI 500->1000 | True |
| XLK | 0.0156091 | 6.859e-07 | 2.558e-07 | C6 | 2.68078 | 2.68078 | gh_nodes 41->81 | True |
| XLK | 0.0171993 | -5.027e-05 | -1.542e-05 | C6 | 3.26132 | 3.26137 | n_logI 500->1000 | True |
| XLK | 0.0171993 | 1.148e-06 | 3.521e-07 | C6 | 3.26137 | 3.26137 | gh_nodes 41->81 | True |
| XLK | 0.0189515 | -5.247e-05 | -1.35e-05 | C6 | 3.88683 | 3.88688 | n_logI 500->1000 | True |
| XLK | 0.0189515 | 2.227e-06 | 5.73e-07 | C6 | 3.88688 | 3.88688 | gh_nodes 41->81 | True |
| XLK | 0.0208822 | -7.99e-05 | -1.757e-05 | C6 | 4.54704 | 4.54712 | n_logI 500->1000 | True |
| XLK | 0.0208822 | 3.3e-06 | 7.258e-07 | C6 | 4.54713 | 4.54712 | gh_nodes 41->81 | True |
| XLK | 0.0230096 | -6.113e-05 | -1.168e-05 | C6 | 5.23173 | 5.23179 | n_logI 500->1000 | True |
| XLK | 0.0230096 | 4.831e-06 | 9.233e-07 | C6 | 5.2318 | 5.23179 | gh_nodes 41->81 | True |
| XLK | 0.0253537 | -0.000107771 | -1.817e-05 | C6 | 5.93115 | 5.93126 | n_logI 500->1000 | True |
| XLK | 0.0253537 | -3.385e-05 | -5.708e-06 | C6 | 5.93122 | 5.93126 | gh_nodes 41->81 | True |
| XLK | 0.0279366 | -0.000106058 | -1.598e-05 | C6 | 6.63681 | 6.63692 | n_logI 500->1000 | True |
| XLK | 0.0279366 | 1.111e-05 | 1.674e-06 | C6 | 6.63693 | 6.63692 | gh_nodes 41->81 | True |
| XLK | 0.0307827 | -0.000128348 | -1.748e-05 | C6 | 7.34183 | 7.34196 | n_logI 500->1000 | True |
| XLK | 0.0307827 | 5.734e-06 | 7.809e-07 | C6 | 7.34197 | 7.34196 | gh_nodes 41->81 | True |
| XLK | 0.0339187 | -0.000142447 | -1.771e-05 | C6 | 8.04089 | 8.04103 | n_logI 500->1000 | True |
| XLK | 0.0339187 | 1.381e-05 | 1.718e-06 | C6 | 8.04104 | 8.04103 | gh_nodes 41->81 | True |
| XLK | 0.0373742 | -9.463e-05 | -1.084e-05 | C6 | 8.73027 | 8.73037 | n_logI 500->1000 | True |
| XLK | 0.0373742 | 0.000113395 | 1.299e-05 | C6 | 8.73048 | 8.73037 | gh_nodes 41->81 | True |
| XLK | 0.0411817 | 2.837e-05 | 3.016e-06 | C6 | 9.4079 | 9.40787 | n_logI 500->1000 | True |
| XLK | 0.0411817 | 0.000108209 | 1.15e-05 | C6 | 9.40798 | 9.40787 | gh_nodes 41->81 | True |
| XLK | 0.0453772 | -1.557e-05 | -1.546e-06 | C6 | 10.0728 | 10.0728 | n_logI 500->1000 | True |
| XLK | 0.0453772 | -8.011e-05 | -7.954e-06 | C6 | 10.0727 | 10.0728 | gh_nodes 41->81 | True |
| XLK | 0.05 | -9.125e-05 | -8.508e-06 | C6 | 10.7247 | 10.7247 | n_logI 500->1000 | True |
| XLK | 0.05 | 5.544e-05 | 5.17e-06 | C6 | 10.7248 | 10.7247 | gh_nodes 41->81 | True |
| XLK | 0.0253537 | 0.0247012 | 0.00416458 | C5 | 5.95596 | 5.93126 | MC 500000 paths, SE=0.01497, z=+1.65 | True |
| - | 0.003 | -3.989e-07 | -0.0320764 | C4 | 1.204e-05 | 1.243e-05 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.00330563 | -1.17e-06 | -0.0152461 | C4 | 7.56e-05 | 7.677e-05 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.00364239 | -2.575e-06 | -0.00717532 | C4 | 0.000356228 | 0.000358802 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.00401346 | -4.438e-06 | -0.00333196 | C4 | 0.00132754 | 0.00133198 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.00442234 | -6.309e-06 | -0.00154411 | C4 | 0.00407928 | 0.00408558 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.00487287 | -7.669e-06 | -0.000717013 | C4 | 0.0106886 | 0.0106962 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0053693 | -8.022e-06 | -0.00032677 | C4 | 0.0245406 | 0.0245486 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0059163 | -7.242e-06 | -0.000143437 | C4 | 0.050481 | 0.0504883 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.00651903 | -5.913e-06 | -6.241e-05 | C4 | 0.0947456 | 0.0947515 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.00718316 | -4.622e-06 | -2.806e-05 | C4 | 0.164696 | 0.1647 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.00791495 | -3.135e-06 | -1.168e-05 | C4 | 0.268447 | 0.26845 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0087213 | -1.807e-06 | -4.36e-06 | C4 | 0.414486 | 0.414488 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.00960979 | -8.086e-07 | -1.323e-06 | C4 | 0.61136 | 0.611361 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0105888 | -1.1e-07 | -1.268e-07 | C4 | 0.867468 | 0.867468 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0116675 | 1.537e-07 | 1.291e-07 | C4 | 1.19097 | 1.19097 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0128562 | 6.65e-09 | 4.183e-09 | C4 | 1.58978 | 1.58978 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0141659 | 3.872e-07 | 1.869e-07 | C4 | 2.07165 | 2.07165 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0156091 | 5.723e-07 | 2.164e-07 | C4 | 2.64428 | 2.64428 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0171993 | 5.25e-07 | 1.584e-07 | C4 | 3.31544 | 3.31544 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0189515 | 4.289e-07 | 1.048e-07 | C4 | 4.09312 | 4.09312 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0208822 | 3.723e-07 | 7.467e-08 | C4 | 4.98564 | 4.98564 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0230096 | 2.911e-07 | 4.85e-08 | C4 | 6.00177 | 6.00177 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0253537 | 9.929e-09 | 1.388e-09 | C4 | 7.15078 | 7.15078 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0279366 | 1.67e-07 | 1.979e-08 | C4 | 8.44249 | 8.44249 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0307827 | 1.322e-07 | 1.337e-08 | C4 | 9.88729 | 9.88729 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0339187 | 9.656e-08 | 8.4e-09 | C4 | 11.496 | 11.496 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0373742 | 3.26e-08 | 2.455e-09 | C4 | 13.28 | 13.28 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0411817 | 4.76e-08 | 3.121e-09 | C4 | 15.2507 | 15.2507 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.0453772 | 3.296e-08 | 1.892e-09 | C4 | 17.4193 | 17.4193 | European, no barrier, no dividends; 917 nodes, same spacing | True |
| - | 0.05 | 1.721e-08 | 8.692e-10 | C4 | 19.7967 | 19.7967 | European, no barrier, no dividends; 917 nodes, same spacing | True |
