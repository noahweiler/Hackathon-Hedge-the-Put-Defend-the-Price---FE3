| check_id | ticker | check | status | value | expected | detail |
|---|---|---|---|---|---|---|
| C1.calendar_n | - | contract calendar has N+1 trading dates | PASS | 252 | 252 |  |
| C1.calendar_ends | - | calendar starts on trade_date and ends on final_date | PASS | 2026-11-19..2027-11-19 | 2026-11-19..2027-11-19 |  |
| C1.uN | - | u_N = 1 | PASS | 1 | 1 |  |
| I.early_closes | - | early-close sessions in contract calendar (count as trading days) | INFO | 2 |  | 2026-11-27;2026-12-24 |
| C1.S0 | VTI | close on trade_date equals config S0 to the cent | PASS | 352.41 | 352.41 | diff=+0.000004 |
| C1.cutoff | VTI | last observation is the cutoff date; nothing later kept | PASS | 2026-11-19 | 2026-11-19 | rows after cutoff in raw: 0 |
| D.duplicates | VTI | no duplicate dates | PASS | 0 | 0 |  |
| D.close_valid | VTI | no missing or non-positive closes | PASS | 0 | 0 |  |
| D.calendar_missing | VTI | no exchange trading day missing (2001-06-15..cutoff) | PASS | 0 | 0 | undocumented: 0;  |
| D.calendar_extra | VTI | no data on non-trading days | PASS | 0 | 0 | undocumented: 0;  |
| D.split_adjusted | VTI | no price jump on split date 2008-06-18 (split 2:1) | PASS | -0.007353 | \|R\| << 0.50 | close 68.0000 -> 67.5000 |
| D.capital_gains | VTI | Yahoo 'Capital Gains' column is all zero (d_t = Dividends only) | PASS | 0 | 0 |  |
| I.distributions | VTI | number of distribution events | INFO | 102 |  |  |
| D.dividend_nonneg | VTI | no negative distributions | PASS | 0 | 0 |  |
| F.dividend_yield_outliers | VTI | events with yield > 3x or < 1/3x median (0.4272%) | PASS | 0 | 0 |  |
| F.large_returns | VTI | days with \|R_t\| > 15% (inspect) | PASS | 0 | 0 |  |
| F.stale_closes | VTI | runs of >= 3 identical closes (inspect) | PASS | 0 | 0 |  |
| I.zero_volume | VTI | days with zero reported volume | INFO | 0 |  |  |
| C1.S0 | GLD | close on trade_date equals config S0 to the cent | PASS | 335.18 | 335.18 | diff=-0.000007 |
| C1.cutoff | GLD | last observation is the cutoff date; nothing later kept | PASS | 2026-11-19 | 2026-11-19 | rows after cutoff in raw: 0 |
| D.duplicates | GLD | no duplicate dates | PASS | 0 | 0 |  |
| D.close_valid | GLD | no missing or non-positive closes | PASS | 0 | 0 |  |
| D.calendar_missing | GLD | no exchange trading day missing (2004-11-18..cutoff) | PASS | 0 | 0 | undocumented: 0;  |
| D.calendar_extra | GLD | no data on non-trading days | PASS | 0 | 0 | undocumented: 0;  |
| D.split_adjusted | GLD | no price jump on split dates | PASS | no splits |  |  |
| D.capital_gains | GLD | Yahoo 'Capital Gains' column is all zero (d_t = Dividends only) | PASS | 0 | 0 |  |
| D.no_distributions | GLD | fund pays no distributions (all Dividends zero) | PASS | 0 | 0 | sum=0.000000 |
| F.large_returns | GLD | days with \|R_t\| > 15% (inspect) | PASS | 0 | 0 |  |
| F.stale_closes | GLD | runs of >= 3 identical closes (inspect) | PASS | 0 | 0 |  |
| I.zero_volume | GLD | days with zero reported volume | INFO | 0 |  |  |
| C1.S0 | XLK | close on trade_date equals config S0 to the cent | PASS | 160.69 | 160.69 | diff=+0.000002 |
| C1.cutoff | XLK | last observation is the cutoff date; nothing later kept | PASS | 2026-11-19 | 2026-11-19 | rows after cutoff in raw: 0 |
| D.duplicates | XLK | no duplicate dates | PASS | 0 | 0 |  |
| D.close_valid | XLK | no missing or non-positive closes | PASS | 0 | 0 |  |
| D.calendar_missing | XLK | no exchange trading day missing (1998-12-22..cutoff) | PASS | 0 | 0 | undocumented: 0;  |
| D.calendar_extra | XLK | no data on non-trading days | PASS | 0 | 0 | undocumented: 0;  |
| D.split_adjusted | XLK | no price jump on split date 2025-12-05 (split 2:1) | PASS | 0.007318 | \|R\| << 0.50 | close 145.5350 -> 146.6000 |
| D.capital_gains | XLK | Yahoo 'Capital Gains' column is all zero (d_t = Dividends only) | PASS | 0 | 0 |  |
| I.distributions | XLK | number of distribution events | INFO | 85 |  |  |
| D.dividend_nonneg | XLK | no negative distributions | PASS | 0 | 0 |  |
| F.dividend_yield_outliers | XLK | events with yield > 3x or < 1/3x median (0.3521%) | FLAG | 5 | 0 |  |
| F.large_returns | XLK | days with \|R_t\| > 15% (inspect) | FLAG | 1 | 0 | 2001-01-03:+16.10% |
| F.stale_closes | XLK | runs of >= 3 identical closes (inspect) | PASS | 0 | 0 |  |
| I.zero_volume | XLK | days with zero reported volume | INFO | 0 |  |  |
| C1.cutoff | DTB3 | last observation on or before the cutoff; nothing later kept | PASS | 2026-11-19 | <= 2026-11-19 | rows after cutoff in raw: 0 |
| D.fred_parse | DTB3 | every value numeric or FRED's missing marker | PASS | 0 | 0 |  |
| D.fred_ffill | DTB3 | no missing value left after forward fill | PASS | 0 | 0 | missing days filled: 802 |
| D.fred_range | DTB3 | DTB3 within [-1%, 20%] | PASS | -0.05..17.14 | -1..20 |  |
