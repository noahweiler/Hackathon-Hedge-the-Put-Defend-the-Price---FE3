| fund | variant | estimate | data_source | data_first | data_last | label_vs_contract_start | note |
|---|---|---|---|---|---|---|---|
| VTI | oos | GJR-t parameters | Yahoo Finance daily close + distributions (data/raw/VTI_2026-12-06.csv) | 2001-06-18 | 2003-12-31 .. 2024-12-31 | out-of-sample | refit each year on data up to 31 Dec of the year before the start (expanding window) |
| VTI | oos | sigma_{t+1} (vol filter) | Yahoo Finance daily close + distributions (data/raw/VTI_2026-12-06.csv) | 2001-06-18 | each close t of the contract | out-of-sample | filter with that year's parameters; uses returns up to close t only |
| VTI | insample | GJR-t parameters | Yahoo Finance daily close + distributions (data/raw/VTI_2026-12-06.csv) | 2001-06-18 | 2026-11-19 | in-sample | full sample to the 2026 cutoff, i.e. includes each contract's own life |
| VTI | insample | sigma_{t+1} (vol filter) | Yahoo Finance daily close + distributions (data/raw/VTI_2026-12-06.csv) | 2001-06-18 | each close t of the contract | in-sample (parameters) | filter uses returns up to close t, but full-sample parameters |
| VTI | oos | distribution schedule for the pricer | Yahoo Finance daily close + distributions (data/raw/VTI_2026-12-06.csv) | start - 1y (2004-07-01 .. 2025-11-03 starts) | start date | out-of-sample | last 12 months' distributions moved +1 year onto the contract calendar |
| VTI | oos | pricer rate r_s | FRED DTB3 (data/raw/DTB3_2026-12-06.csv) | start date | start date | out-of-sample | DTB3 at the start close |
| VTI | oos | pricer tables (Delta, Gamma, boundary) | built per contract from r_s, the calendar and the schedule | start date | start date | out-of-sample | 300 nodes, 15 vol levels |
| VTI | oos | cash accrual | FRED DTB3 (data/raw/DTB3_2026-12-06.csv) | 2004-07-01 | 2026-11-03 | realised (not an estimate) | DTB3 at the previous close, over calendar days |
| VTI | oos | band multiplier m | simulation of the 2026 GJR-t model | 2001-06-18 | 2026-11-19 | in-sample in m | tuned on the 2026 train seed (D12) |
| VTI | oos | realised path (I, distributions) | Yahoo Finance daily close + distributions (data/raw/VTI_2026-12-06.csv) | 2004-07-01 | 2026-11-03 | realised (not an estimate) |  |
| VTI | insample | distribution schedule for the pricer | Yahoo Finance daily close + distributions (data/raw/VTI_2026-12-06.csv) | start - 1y (2004-07-01 .. 2025-11-03 starts) | start date | out-of-sample | last 12 months' distributions moved +1 year onto the contract calendar |
| VTI | insample | pricer rate r_s | FRED DTB3 (data/raw/DTB3_2026-12-06.csv) | start date | start date | out-of-sample | DTB3 at the start close |
| VTI | insample | pricer tables (Delta, Gamma, boundary) | built per contract from r_s, the calendar and the schedule | start date | start date | out-of-sample | 300 nodes, 15 vol levels |
| VTI | insample | cash accrual | FRED DTB3 (data/raw/DTB3_2026-12-06.csv) | 2004-07-01 | 2026-11-03 | realised (not an estimate) | DTB3 at the previous close, over calendar days |
| VTI | insample | band multiplier m | simulation of the 2026 GJR-t model | 2001-06-18 | 2026-11-19 | in-sample in m | tuned on the 2026 train seed (D12) |
| VTI | insample | realised path (I, distributions) | Yahoo Finance daily close + distributions (data/raw/VTI_2026-12-06.csv) | 2004-07-01 | 2026-11-03 | realised (not an estimate) |  |
| VTI | insample | network weights (ntb_network) | simulation of the 2026 GJR-t model | 2001-06-18 | 2026-11-19 | in-sample | trained on the 2026 model (D13) |
| VTI | oos | network weights (ntb_network_oos2015) | simulation of a GJR-t model fitted to data up to the cutoff | 2001-06-18 | 2015-12-31 | out-of-sample for starts from 2016-01-01 | used only on contracts starting from that date |
| GLD | oos | GJR-t parameters | Yahoo Finance daily close + distributions (data/raw/GLD_2026-12-06.csv) | 2004-11-19 | 2006-12-29 .. 2024-12-31 | out-of-sample | refit each year on data up to 31 Dec of the year before the start (expanding window) |
| GLD | oos | sigma_{t+1} (vol filter) | Yahoo Finance daily close + distributions (data/raw/GLD_2026-12-06.csv) | 2004-11-19 | each close t of the contract | out-of-sample | filter with that year's parameters; uses returns up to close t only |
| GLD | insample | GJR-t parameters | Yahoo Finance daily close + distributions (data/raw/GLD_2026-12-06.csv) | 2004-11-19 | 2026-11-19 | in-sample | full sample to the 2026 cutoff, i.e. includes each contract's own life |
| GLD | insample | sigma_{t+1} (vol filter) | Yahoo Finance daily close + distributions (data/raw/GLD_2026-12-06.csv) | 2004-11-19 | each close t of the contract | in-sample (parameters) | filter uses returns up to close t, but full-sample parameters |
| GLD | oos | distribution schedule for the pricer | Yahoo Finance daily close + distributions (data/raw/GLD_2026-12-06.csv) | start - 1y (2007-12-03 .. 2025-11-03 starts) | start date | out-of-sample | last 12 months' distributions moved +1 year onto the contract calendar |
| GLD | oos | pricer rate r_s | FRED DTB3 (data/raw/DTB3_2026-12-06.csv) | start date | start date | out-of-sample | DTB3 at the start close |
| GLD | oos | pricer tables (Delta, Gamma, boundary) | built per contract from r_s, the calendar and the schedule | start date | start date | out-of-sample | 300 nodes, 15 vol levels |
| GLD | oos | cash accrual | FRED DTB3 (data/raw/DTB3_2026-12-06.csv) | 2007-12-03 | 2026-11-03 | realised (not an estimate) | DTB3 at the previous close, over calendar days |
| GLD | oos | band multiplier m | simulation of the 2026 GJR-t model | 2004-11-19 | 2026-11-19 | in-sample in m | tuned on the 2026 train seed (D12) |
| GLD | oos | realised path (I, distributions) | Yahoo Finance daily close + distributions (data/raw/GLD_2026-12-06.csv) | 2007-12-03 | 2026-11-03 | realised (not an estimate) |  |
| GLD | insample | distribution schedule for the pricer | Yahoo Finance daily close + distributions (data/raw/GLD_2026-12-06.csv) | start - 1y (2007-12-03 .. 2025-11-03 starts) | start date | out-of-sample | last 12 months' distributions moved +1 year onto the contract calendar |
| GLD | insample | pricer rate r_s | FRED DTB3 (data/raw/DTB3_2026-12-06.csv) | start date | start date | out-of-sample | DTB3 at the start close |
| GLD | insample | pricer tables (Delta, Gamma, boundary) | built per contract from r_s, the calendar and the schedule | start date | start date | out-of-sample | 300 nodes, 15 vol levels |
| GLD | insample | cash accrual | FRED DTB3 (data/raw/DTB3_2026-12-06.csv) | 2007-12-03 | 2026-11-03 | realised (not an estimate) | DTB3 at the previous close, over calendar days |
| GLD | insample | band multiplier m | simulation of the 2026 GJR-t model | 2004-11-19 | 2026-11-19 | in-sample in m | tuned on the 2026 train seed (D12) |
| GLD | insample | realised path (I, distributions) | Yahoo Finance daily close + distributions (data/raw/GLD_2026-12-06.csv) | 2007-12-03 | 2026-11-03 | realised (not an estimate) |  |
| GLD | insample | network weights (ntb_network) | simulation of the 2026 GJR-t model | 2004-11-19 | 2026-11-19 | in-sample | trained on the 2026 model (D13) |
| GLD | oos | network weights (ntb_network_oos2015) | simulation of a GJR-t model fitted to data up to the cutoff | 2004-11-19 | 2015-12-31 | out-of-sample for starts from 2016-01-01 | used only on contracts starting from that date |
| XLK | oos | GJR-t parameters | Yahoo Finance daily close + distributions (data/raw/XLK_2026-12-06.csv) | 1998-12-23 | 2001-12-31 .. 2024-12-31 | out-of-sample | refit each year on data up to 31 Dec of the year before the start (expanding window) |
| XLK | oos | sigma_{t+1} (vol filter) | Yahoo Finance daily close + distributions (data/raw/XLK_2026-12-06.csv) | 1998-12-23 | each close t of the contract | out-of-sample | filter with that year's parameters; uses returns up to close t only |
| XLK | insample | GJR-t parameters | Yahoo Finance daily close + distributions (data/raw/XLK_2026-12-06.csv) | 1998-12-23 | 2026-11-19 | in-sample | full sample to the 2026 cutoff, i.e. includes each contract's own life |
| XLK | insample | sigma_{t+1} (vol filter) | Yahoo Finance daily close + distributions (data/raw/XLK_2026-12-06.csv) | 1998-12-23 | each close t of the contract | in-sample (parameters) | filter uses returns up to close t, but full-sample parameters |
| XLK | oos | distribution schedule for the pricer | Yahoo Finance daily close + distributions (data/raw/XLK_2026-12-06.csv) | start - 1y (2002-01-02 .. 2025-11-03 starts) | start date | out-of-sample | last 12 months' distributions moved +1 year onto the contract calendar |
| XLK | oos | pricer rate r_s | FRED DTB3 (data/raw/DTB3_2026-12-06.csv) | start date | start date | out-of-sample | DTB3 at the start close |
| XLK | oos | pricer tables (Delta, Gamma, boundary) | built per contract from r_s, the calendar and the schedule | start date | start date | out-of-sample | 300 nodes, 15 vol levels |
| XLK | oos | cash accrual | FRED DTB3 (data/raw/DTB3_2026-12-06.csv) | 2002-01-02 | 2026-11-03 | realised (not an estimate) | DTB3 at the previous close, over calendar days |
| XLK | oos | band multiplier m | simulation of the 2026 GJR-t model | 1998-12-23 | 2026-11-19 | in-sample in m | tuned on the 2026 train seed (D12) |
| XLK | oos | realised path (I, distributions) | Yahoo Finance daily close + distributions (data/raw/XLK_2026-12-06.csv) | 2002-01-02 | 2026-11-03 | realised (not an estimate) |  |
| XLK | insample | distribution schedule for the pricer | Yahoo Finance daily close + distributions (data/raw/XLK_2026-12-06.csv) | start - 1y (2002-01-02 .. 2025-11-03 starts) | start date | out-of-sample | last 12 months' distributions moved +1 year onto the contract calendar |
| XLK | insample | pricer rate r_s | FRED DTB3 (data/raw/DTB3_2026-12-06.csv) | start date | start date | out-of-sample | DTB3 at the start close |
| XLK | insample | pricer tables (Delta, Gamma, boundary) | built per contract from r_s, the calendar and the schedule | start date | start date | out-of-sample | 300 nodes, 15 vol levels |
| XLK | insample | cash accrual | FRED DTB3 (data/raw/DTB3_2026-12-06.csv) | 2002-01-02 | 2026-11-03 | realised (not an estimate) | DTB3 at the previous close, over calendar days |
| XLK | insample | band multiplier m | simulation of the 2026 GJR-t model | 1998-12-23 | 2026-11-19 | in-sample in m | tuned on the 2026 train seed (D12) |
| XLK | insample | realised path (I, distributions) | Yahoo Finance daily close + distributions (data/raw/XLK_2026-12-06.csv) | 2002-01-02 | 2026-11-03 | realised (not an estimate) |  |
| XLK | insample | network weights (ntb_network) | simulation of the 2026 GJR-t model | 1998-12-23 | 2026-11-19 | in-sample | trained on the 2026 model (D13) |
| XLK | oos | network weights (ntb_network_oos2015) | simulation of a GJR-t model fitted to data up to the cutoff | 1998-12-23 | 2015-12-31 | out-of-sample for starts from 2016-01-01 | used only on contracts starting from that date |
