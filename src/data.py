"""Phase 2 — data: download (Yahoo, FRED), freeze, clean, check; contract trading calendar.

Information set: every query ends at cfg['data_cutoff'] (the close of Thu 19 Nov 2026), so no
later observation is downloaded, stored or used. Cleaning truncates again as a second guard.

Conventions
- S_t = Yahoo 'Close' with auto_adjust=False: split-adjusted, NOT distribution-adjusted (brief §2).
  'Adj Close' is stored in the raw file but never used (DECISIONS D01).
- d_t = Yahoo 'Dividends' (cash per share on the ex-date, split-adjusted basis).
- Total return R_t = (S_t + d_t) / S_{t-1} - 1.
- DTB3 (FRED): 3-month T-bill, discount basis, percent -> continuously compounded rate
  P_bill = 1 - d*91/360, r_cc = -ln(P_bill)*365/91; forward-filled over missing days.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import io
import re
from pathlib import Path

import numpy as np
import pandas as pd

from .config import project_path, tickers
from .utils import save_table


class DataCheckError(RuntimeError):
    """Raised when a blocking data check fails: stop and report, never work around."""


# ----------------------------------------------------------------------------------------------
# Download + freeze
# ----------------------------------------------------------------------------------------------
def _end_exclusive(cfg) -> str:
    return str(cfg["data_cutoff"] + dt.timedelta(days=1))


def download_yahoo(ticker: str, cfg: dict) -> tuple[pd.DataFrame, dict]:
    """Daily history from the first trading day to the cutoff (inclusive)."""
    import yfinance as yf

    start = str(cfg["data"]["yahoo_start"])
    end = _end_exclusive(cfg)
    h = yf.Ticker(ticker).history(start=start, end=end, auto_adjust=False, actions=True)
    if h is None or h.empty:
        raise DataCheckError(f"Yahoo returned no data for {ticker}")
    h = h.copy()
    # Yahoo stamps each bar at local midnight (America/New_York); keep the calendar date only.
    h.index = pd.DatetimeIndex(h.index.tz_localize(None).normalize(), name="Date")
    meta = {
        "source": "Yahoo Finance via yfinance",
        "series": ticker,
        "query": f"Ticker('{ticker}').history(start={start}, end={end} [exclusive], auto_adjust=False, actions=True)",
        "library_version": f"yfinance {yf.__version__}",
    }
    return h, meta


def download_fred(cfg: dict) -> tuple[bytes, dict]:
    import requests

    series = cfg["data"]["fred_series"]
    fstart = str(cfg["data"]["fred_start"])
    params = {"id": series, "cosd": fstart, "coed": str(cfg["data_cutoff"])}
    resp = requests.get(cfg["data"]["fred_url"], params=params, timeout=60)
    resp.raise_for_status()
    if not resp.content.startswith(b"observation_date") and not resp.content.startswith(b"DATE"):
        raise DataCheckError(f"FRED response for {series} is not the expected CSV: {resp.content[:200]!r}")
    meta = {
        "source": "FRED, Federal Reserve Bank of St. Louis (fredgraph.csv)",
        "series": series,
        "query": f"{cfg['data']['fred_url']}?id={series}&cosd={fstart}&coed={cfg['data_cutoff']}",
        "library_version": f"requests {requests.__version__}",
    }
    return resp.content, meta


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_manifest(cfg: dict, rows: list[dict]) -> Path:
    """data/raw/MANIFEST.csv: one row per raw file (source, query, time, size, SHA-256)."""
    path = project_path(cfg, "raw") / "MANIFEST.csv"
    new = pd.DataFrame(rows)
    if path.exists():
        old = pd.read_csv(path)
        old = old[~old["file"].isin(new["file"])]
        new = pd.concat([old, new], ignore_index=True)
    new.sort_values("file").to_csv(path, index=False)
    return path


def _raw_files(cfg: dict, name: str) -> dict[str, Path]:
    pat = re.compile(rf"^{re.escape(name)}_(\d{{4}}-\d{{2}}-\d{{2}})\.csv$")
    out = {}
    for p in project_path(cfg, "raw").iterdir():
        m = pat.match(p.name)
        if m:
            out[m.group(1)] = p
    return out


def _pick_raw(cfg: dict, name: str) -> Path | None:
    files = _raw_files(cfg, name)
    vintage = cfg["data"].get("raw_vintage")
    if vintage:
        v = str(vintage)
        if v not in files:
            raise DataCheckError(f"config data.raw_vintage={v} but data/raw/{name}_{v}.csv does not exist")
        return files[v]
    return files[max(files)] if files else None


def get_raw(cfg: dict, refresh: bool = False) -> tuple[dict[str, pd.DataFrame], bytes, dict[str, str]]:
    """Return frozen raw data, downloading only if none is on disk (or refresh=True)."""
    raw_dir = project_path(cfg, "raw")
    today = dt.date.today().isoformat()
    names = tickers(cfg) + [cfg["data"]["fred_series"]]
    used: dict[str, str] = {}
    manifest_rows = []
    prices: dict[str, pd.DataFrame] = {}
    fred_bytes = b""
    for name in names:
        path = None if refresh else _pick_raw(cfg, name)
        if path is None:
            path = raw_dir / f"{name}_{today}.csv"
            if name == cfg["data"]["fred_series"]:
                content, meta = download_fred(cfg)
                path.write_bytes(content)
            else:
                df, meta = download_yahoo(name, cfg)
                df.to_csv(path, date_format="%Y-%m-%d")
            first, last, nrows = _raw_span(path, name, cfg)
            manifest_rows.append({
                "file": path.name, **meta,
                "downloaded_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
                "rows": nrows, "first_date": first, "last_date": last, "sha256": _sha256(path),
            })
            print(f"  downloaded {name} -> data/raw/{path.name}")
        else:
            print(f"  using frozen data/raw/{path.name}")
        used[name] = path.name
        if name == cfg["data"]["fred_series"]:
            fred_bytes = path.read_bytes()
        else:
            prices[name] = pd.read_csv(path, index_col="Date", parse_dates=["Date"])
    if manifest_rows:
        write_manifest(cfg, manifest_rows)
    return prices, fred_bytes, used


def _raw_span(path: Path, name: str, cfg: dict) -> tuple[str, str, int]:
    if name == cfg["data"]["fred_series"]:
        df = pd.read_csv(path)
        d = pd.to_datetime(df.iloc[:, 0])
    else:
        d = pd.to_datetime(pd.read_csv(path, usecols=["Date"])["Date"])
    return d.min().date().isoformat(), d.max().date().isoformat(), len(d)


# ----------------------------------------------------------------------------------------------
# Clean
# ----------------------------------------------------------------------------------------------
def clean_prices(raw: pd.DataFrame, cfg: dict) -> tuple[pd.DataFrame, int]:
    """Clean daily series up to the cutoff. Returns (frame, number of rows dropped after cutoff).

    Duplicates, NaNs and calendar mismatches are NOT repaired here: they are reported by run_checks.
    """
    cutoff = pd.Timestamp(cfg["data_cutoff"])
    raw = raw.sort_index()
    n_after = int((raw.index > cutoff).sum())
    raw = raw[raw.index <= cutoff]
    out = pd.DataFrame(index=raw.index)
    out.index.name = "date"
    out["close"] = raw["Close"].astype(float)
    out["dividend"] = raw["Dividends"].fillna(0.0).astype(float)
    out["capital_gain"] = (raw["Capital Gains"].fillna(0.0).astype(float)
                           if "Capital Gains" in raw.columns else 0.0)
    out["split"] = raw["Stock Splits"].fillna(0.0).astype(float)
    out["volume"] = raw["Volume"].astype(float)
    out["total_return"] = (out["close"] + out["dividend"]) / out["close"].shift(1) - 1.0
    return out, n_after


def tbill_to_cc(discount_pct, days: int = 91, basis: int = 360):
    """3-month bill discount yield (percent) -> continuously compounded annual rate (decimal)."""
    d = np.asarray(discount_pct, dtype=float) / 100.0
    price = 1.0 - d * days / basis
    return -np.log(price) * 365.0 / days


def clean_fred(raw_bytes: bytes, cfg: dict) -> tuple[pd.DataFrame, dict]:
    df = pd.read_csv(io.BytesIO(raw_bytes), dtype=str, keep_default_na=False)
    date_col = df.columns[0]
    series = cfg["data"]["fred_series"]
    vals = df[series].str.strip()
    is_missing = vals.isin(["", "."])
    numeric = pd.to_numeric(vals.where(~is_missing), errors="coerce")
    n_garbage = int((numeric.isna() & ~is_missing).sum())
    out = pd.DataFrame({"date": pd.to_datetime(df[date_col]), "dtb3_pct": numeric}).set_index("date").sort_index()
    cutoff = pd.Timestamp(cfg["data_cutoff"])
    n_after = int((out.index > cutoff).sum())
    out = out[out.index <= cutoff]
    out["dtb3_pct_ffill"] = out["dtb3_pct"].ffill()
    out["r_cc"] = tbill_to_cc(out["dtb3_pct_ffill"], cfg["data"]["tbill_days"], cfg["data"]["tbill_basis"])
    info = {"n_missing": int(is_missing.sum()), "n_garbage": n_garbage, "n_after_cutoff": n_after,
            "n_leading_nan": int(out["dtb3_pct_ffill"].isna().sum())}
    return out, info


# ----------------------------------------------------------------------------------------------
# Calendars
# ----------------------------------------------------------------------------------------------
def _calendar(cfg):
    import pandas_market_calendars as mcal

    return mcal.get_calendar(cfg["data"]["exchange_calendar"])


def exchange_days(cfg: dict, start, end) -> pd.DatetimeIndex:
    sched = _calendar(cfg).schedule(start_date=pd.Timestamp(start), end_date=pd.Timestamp(end))
    return pd.DatetimeIndex(sched.index).normalize()


def contract_calendar(cfg: dict) -> pd.DataFrame:
    """Trading days t = 0..N from trade_date to final_date (early closes included) and u_t."""
    cal = _calendar(cfg)
    sched = cal.schedule(start_date=pd.Timestamp(cfg["trade_date"]), end_date=pd.Timestamp(cfg["final_date"]))
    dates = pd.DatetimeIndex(sched.index).normalize()
    early = set(pd.DatetimeIndex(cal.early_closes(sched).index).normalize())
    t0 = pd.Timestamp(cfg["trade_date"])
    return pd.DataFrame({
        "t": np.arange(len(dates)),
        "date": dates,
        "calendar_days": (dates - t0).days,
        "u": (dates - t0).days / 365.0,
        "early_close": [d in early for d in dates],
    })


# ----------------------------------------------------------------------------------------------
# Checks
# ----------------------------------------------------------------------------------------------
def _row(check_id, ticker, check, status, value="", expected="", detail=""):
    return {"check_id": check_id, "ticker": ticker, "check": check, "status": status,
            "value": value, "expected": expected, "detail": detail}


def _stale_runs(close: pd.Series, min_run: int) -> list[tuple]:
    """Runs of >= min_run consecutive identical closes: (first date, last date, length)."""
    vals, idx = close.to_numpy(), close.index
    runs, i, n = [], 0, len(vals)
    while i < n:
        j = i
        while j + 1 < n and vals[j + 1] == vals[i]:
            j += 1
        if j - i + 1 >= min_run:
            runs.append((idx[i], idx[j], j - i + 1))
        i = j + 1
    return runs


def event_yields(df: pd.DataFrame) -> pd.DataFrame:
    """Per-event distribution yield q_e = d_e / S_{close before ex}."""
    prev_close = df["close"].shift(1)
    ev = df.loc[df["dividend"] > 0, ["dividend"]].copy()
    ev["close_before_ex"] = prev_close.loc[ev.index]
    ev["yield"] = ev["dividend"] / ev["close_before_ex"]
    return ev


def run_checks(clean: dict[str, pd.DataFrame], n_after: dict[str, int], fred: pd.DataFrame, fred_info: dict,
               cal: pd.DataFrame, cfg: dict) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Return (checks, calendar_exceptions, flags). status in {PASS, FAIL, FLAG, INFO}; FAIL blocks."""
    dcfg = cfg["data"]
    cutoff = pd.Timestamp(cfg["data_cutoff"])
    trade = pd.Timestamp(cfg["trade_date"])
    allowed_exc = {pd.Timestamp(x) for x in (dcfg.get("calendar_exceptions") or [])}
    no_dist = set(dcfg.get("no_distribution_funds") or [])
    rows, exc_rows, flag_rows = [], [], []

    # --- contract calendar
    n_exp = cfg["N"] + 1
    rows.append(_row("C1.calendar_n", "-", "contract calendar has N+1 trading dates",
                     "PASS" if len(cal) == n_exp else "FAIL", len(cal), n_exp))
    ends_ok = (len(cal) > 0 and cal["date"].iloc[0] == trade
               and cal["date"].iloc[-1] == pd.Timestamp(cfg["final_date"]))
    rows.append(_row("C1.calendar_ends", "-", "calendar starts on trade_date and ends on final_date",
                     "PASS" if ends_ok else "FAIL",
                     f"{cal['date'].iloc[0].date()}..{cal['date'].iloc[-1].date()}" if len(cal) else "",
                     f"{cfg['trade_date']}..{cfg['final_date']}"))
    uN = float(cal["u"].iloc[-1]) if len(cal) else np.nan
    rows.append(_row("C1.uN", "-", "u_N = 1", "PASS" if abs(uN - 1.0) < 1e-12 else "FAIL", uN, 1.0))
    rows.append(_row("I.early_closes", "-", "early-close sessions in contract calendar (count as trading days)",
                     "INFO", int(cal["early_close"].sum()),
                     detail=";".join(str(d.date()) for d in cal.loc[cal["early_close"], "date"])))

    for tk, df in clean.items():
        S0 = cfg["funds"][tk]["S0"]
        # --- S0 at the trade date
        if trade in df.index:
            s = float(df.at[trade, "close"])
            ok = abs(s - S0) < dcfg["s0_tolerance"]
            rows.append(_row("C1.S0", tk, "close on trade_date equals config S0 to the cent",
                             "PASS" if ok else "FAIL", round(s, 6), S0, f"diff={s - S0:+.6f}"))
        else:
            rows.append(_row("C1.S0", tk, "close on trade_date equals config S0 to the cent", "FAIL",
                             "missing", S0, "no row on trade_date"))
        # --- truncation
        last = df.index.max()
        rows.append(_row("C1.cutoff", tk, "last observation is the cutoff date; nothing later kept",
                         "PASS" if (last == cutoff and n_after[tk] == 0) else "FAIL",
                         str(last.date()), str(cutoff.date()), f"rows after cutoff in raw: {n_after[tk]}"))
        # --- duplicates / NaN / non-positive
        n_dup = int(df.index.duplicated().sum())
        rows.append(_row("D.duplicates", tk, "no duplicate dates", "PASS" if n_dup == 0 else "FAIL", n_dup, 0))
        n_bad = int((df["close"].isna() | (df["close"] <= 0)).sum())
        rows.append(_row("D.close_valid", tk, "no missing or non-positive closes",
                         "PASS" if n_bad == 0 else "FAIL", n_bad, 0))
        # --- exchange calendar
        xd = exchange_days(cfg, df.index.min(), cutoff)
        have = pd.DatetimeIndex(df.index.unique())
        missing = sorted(set(xd) - set(have))
        extra = sorted(set(have) - set(xd))
        for d in missing:
            exc_rows.append({"ticker": tk, "date": d.date(), "type": "in exchange calendar, missing in data",
                             "documented_exception": d in allowed_exc})
        for d in extra:
            exc_rows.append({"ticker": tk, "date": d.date(), "type": "in data, not an exchange trading day",
                             "documented_exception": d in allowed_exc})
        n_undoc_m = sum(d not in allowed_exc for d in missing)
        n_undoc_e = sum(d not in allowed_exc for d in extra)
        rows.append(_row("D.calendar_missing", tk, f"no exchange trading day missing ({df.index.min().date()}..cutoff)",
                         "PASS" if n_undoc_m == 0 else "FAIL", len(missing), 0,
                         f"undocumented: {n_undoc_m}; " + ";".join(str(d.date()) for d in missing[:20])))
        rows.append(_row("D.calendar_extra", tk, "no data on non-trading days",
                         "PASS" if n_undoc_e == 0 else "FAIL", len(extra), 0,
                         f"undocumented: {n_undoc_e}; " + ";".join(str(d.date()) for d in extra[:20])))
        # --- splits
        splits = df.loc[df["split"] > 0, "split"]
        if len(splits) == 0:
            rows.append(_row("D.split_adjusted", tk, "no price jump on split dates", "PASS", "no splits", ""))
        for d, k in splits.items():
            pos = df.index.get_loc(d)
            ratio = float(df["close"].iloc[pos] / df["close"].iloc[pos - 1]) if pos > 0 else np.nan
            R = float(df["total_return"].iloc[pos]) if pos > 0 else np.nan
            adjusted = abs(np.log(ratio)) < abs(np.log(k)) / 2 and abs(R) < dcfg["return_flag_abs"]
            rows.append(_row("D.split_adjusted", tk, f"no price jump on split date {d.date()} (split {k:g}:1)",
                             "PASS" if adjusted else "FAIL", round(R, 6), f"|R| << {1 - 1 / k:.2f}",
                             f"close {df['close'].iloc[pos - 1]:.4f} -> {df['close'].iloc[pos]:.4f}"))
        # --- capital gains column (Yahoo reports separately for some funds)
        n_cg = int((df["capital_gain"] != 0).sum())
        rows.append(_row("D.capital_gains", tk, "Yahoo 'Capital Gains' column is all zero (d_t = Dividends only)",
                         "PASS" if n_cg == 0 else "FAIL", n_cg, 0))
        # --- distributions
        ev = event_yields(df)
        if tk in no_dist:
            n_div = int((df["dividend"] != 0).sum())
            rows.append(_row("D.no_distributions", tk, "fund pays no distributions (all Dividends zero)",
                             "PASS" if n_div == 0 else "FAIL", n_div, 0, f"sum={df['dividend'].sum():.6f}"))
        else:
            rows.append(_row("I.distributions", tk, "number of distribution events", "INFO", len(ev)))
            n_neg = int((df["dividend"] < 0).sum())
            rows.append(_row("D.dividend_nonneg", tk, "no negative distributions",
                             "PASS" if n_neg == 0 else "FAIL", n_neg, 0))
            if len(ev):
                med = float(ev["yield"].median())
                x = dcfg["dividend_yield_outlier_x"]
                out = ev[(ev["yield"] > x * med) | (ev["yield"] < med / x)]
                for d, r in out.iterrows():
                    flag_rows.append({"ticker": tk, "date": d.date(), "flag": "dividend_yield_outlier",
                                      "value": r["yield"], "detail": f"d={r['dividend']:.6f}, "
                                      f"close_before={r['close_before_ex']:.4f}, median_yield={med:.6f}"})
                rows.append(_row("F.dividend_yield_outliers", tk,
                                 f"events with yield > {x:g}x or < 1/{x:g}x median ({med:.4%})",
                                 "FLAG" if len(out) else "PASS", len(out), 0))
        # --- large returns
        R = df["total_return"]
        big = R[R.abs() > dcfg["return_flag_abs"]]
        for d, v in big.items():
            pos = df.index.get_loc(d)
            flag_rows.append({"ticker": tk, "date": d.date(), "flag": f"|R|>{dcfg['return_flag_abs']:.0%}",
                              "value": v, "detail": f"close {df['close'].iloc[pos - 1]:.4f} -> "
                              f"{df['close'].iloc[pos]:.4f}, dividend {df['dividend'].iloc[pos]:.4f}"})
        rows.append(_row("F.large_returns", tk, f"days with |R_t| > {dcfg['return_flag_abs']:.0%} (inspect)",
                         "FLAG" if len(big) else "PASS", len(big), 0,
                         ";".join(f"{d.date()}:{v:+.2%}" for d, v in big.items())))
        # --- stale prices / zero volume
        runs = _stale_runs(df["close"], dcfg["stale_run_min"])
        for a, b, n in runs:
            flag_rows.append({"ticker": tk, "date": a.date(), "flag": f"stale_close_run>={dcfg['stale_run_min']}",
                              "value": n, "detail": f"identical close {df.at[a, 'close']:.4f} {a.date()}..{b.date()}"})
        rows.append(_row("F.stale_closes", tk, f"runs of >= {dcfg['stale_run_min']} identical closes (inspect)",
                         "FLAG" if runs else "PASS", len(runs), 0))
        n_zero_vol = int((df["volume"] == 0).sum())
        rows.append(_row("I.zero_volume", tk, "days with zero reported volume", "INFO", n_zero_vol, "",
                         ";".join(str(d.date()) for d in df.index[df["volume"] == 0][:20])))

    # --- FRED DTB3
    fs = cfg["data"]["fred_series"]
    rows.append(_row("C1.cutoff", fs, "last observation on or before the cutoff; nothing later kept",
                     "PASS" if (fred.index.max() <= cutoff and fred_info["n_after_cutoff"] == 0) else "FAIL",
                     str(fred.index.max().date()), f"<= {cutoff.date()}",
                     f"rows after cutoff in raw: {fred_info['n_after_cutoff']}"))
    rows.append(_row("D.fred_parse", fs, "every value numeric or FRED's missing marker",
                     "PASS" if fred_info["n_garbage"] == 0 else "FAIL", fred_info["n_garbage"], 0))
    rows.append(_row("D.fred_ffill", fs, "no missing value left after forward fill",
                     "PASS" if fred_info["n_leading_nan"] == 0 else "FAIL", fred_info["n_leading_nan"], 0,
                     f"missing days filled: {fred_info['n_missing']}"))
    v = fred["dtb3_pct"].dropna()
    in_range = bool(((v >= -1) & (v <= 20)).all())
    rows.append(_row("D.fred_range", fs, "DTB3 within [-1%, 20%]", "PASS" if in_range else "FAIL",
                     f"{v.min():.2f}..{v.max():.2f}", "-1..20"))
    return pd.DataFrame(rows), pd.DataFrame(exc_rows, columns=["ticker", "date", "type", "documented_exception"]), \
        pd.DataFrame(flag_rows, columns=["ticker", "date", "flag", "value", "detail"])


# ----------------------------------------------------------------------------------------------
# Summaries
# ----------------------------------------------------------------------------------------------
def last_distributions(clean: dict[str, pd.DataFrame], cfg: dict) -> pd.DataFrame:
    n = cfg["data"]["n_last_distributions"]
    no_dist = set(cfg["data"].get("no_distribution_funds") or [])
    out = []
    for tk, df in clean.items():
        if tk in no_dist:
            continue
        ev = event_yields(df).tail(n)
        for d, r in ev.iterrows():
            out.append({"ticker": tk, "ex_date": d.date(), "dividend_per_share": r["dividend"],
                        "close_before_ex": r["close_before_ex"], "yield": r["yield"]})
    return pd.DataFrame(out)


def data_summary(clean: dict[str, pd.DataFrame], fred: pd.DataFrame, fred_info: dict, raw_used: dict,
                 cfg: dict) -> pd.DataFrame:
    cutoff = pd.Timestamp(cfg["data_cutoff"])
    one_year_ago = cutoff - pd.DateOffset(years=1)
    rows = []
    for tk, df in clean.items():
        R = df["total_return"].dropna()
        last12 = df.loc[df.index > one_year_ago, "dividend"]
        splits = df.loc[df["split"] > 0, "split"]
        rows.append({
            "series": tk, "raw_file": raw_used[tk],
            "first_date": df.index.min().date(), "last_date": df.index.max().date(), "n_obs": len(df),
            "close_first": df["close"].iloc[0], "close_last": df["close"].iloc[-1],
            "S0_config": cfg["funds"][tk]["S0"],
            "n_distributions": int((df["dividend"] > 0).sum()),
            "n_distributions_last_12m": int((last12 > 0).sum()),
            "sum_distributions_last_12m": float(last12.sum()),
            "trailing_12m_yield_on_S0": float(last12.sum() / cfg["funds"][tk]["S0"]),
            "n_splits": len(splits),
            "split_dates": ";".join(f"{d.date()}({k:g}:1)" for d, k in splits.items()),
            "mean_daily_R": R.mean(), "sd_daily_R": R.std(), "sd_annualised_sqrt252": R.std() * np.sqrt(252),
            "min_R": R.min(), "min_R_date": R.idxmin().date(), "max_R": R.max(), "max_R_date": R.idxmax().date(),
            "value_last": np.nan, "r_cc_last": np.nan,
        })
    rows.append({
        "series": cfg["data"]["fred_series"], "raw_file": raw_used[cfg["data"]["fred_series"]],
        "first_date": fred.index.min().date(), "last_date": fred.index.max().date(), "n_obs": len(fred),
        "n_missing_filled": fred_info["n_missing"],
        "value_last": float(fred["dtb3_pct_ffill"].iloc[-1]), "r_cc_last": float(fred["r_cc"].iloc[-1]),
    })
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------------------------
# Stage
# ----------------------------------------------------------------------------------------------
def load_clean(cfg: dict, ticker: str) -> pd.DataFrame:
    return pd.read_csv(project_path(cfg, "clean") / f"{ticker}.csv", index_col="date", parse_dates=["date"])


def run(cfg: dict, refresh: bool = False) -> None:
    prices_raw, fred_raw, raw_used = get_raw(cfg, refresh=refresh)

    clean, n_after = {}, {}
    for tk in tickers(cfg):
        clean[tk], n_after[tk] = clean_prices(prices_raw[tk], cfg)
    fred, fred_info = clean_fred(fred_raw, cfg)
    cal = contract_calendar(cfg)

    checks, exceptions, flags = run_checks(clean, n_after, fred, fred_info, cal, cfg)
    summary = data_summary(clean, fred, fred_info, raw_used, cfg)
    lastdist = last_distributions(clean, cfg)

    save_table(cfg, checks, "data_checks")
    save_table(cfg, exceptions, "data_calendar_exceptions")
    save_table(cfg, flags, "data_flags")
    save_table(cfg, summary, "data_summary")
    save_table(cfg, lastdist, "last_distributions")

    pd.set_option("display.width", 200)
    print("\nData checks:")
    print(checks[["check_id", "ticker", "status", "value", "expected"]].to_string(index=False))
    if len(flags):
        print("\nFlags for inspection (outputs/tables/data_flags.csv):")
        print(flags.to_string(index=False))
    print(f"\nLast {cfg['data']['n_last_distributions']} distributions (compare with issuer websites):")
    print(lastdist.to_string(index=False))

    failed = checks[checks["status"] == "FAIL"]
    if len(failed):
        print("\nBLOCKING DATA CHECK FAILURES — clean data NOT written:")
        print(failed.to_string(index=False))
        raise DataCheckError(f"{len(failed)} data check(s) failed; see outputs/tables/data_checks.csv")

    clean_dir = project_path(cfg, "clean")
    for tk, df in clean.items():
        df.to_csv(clean_dir / f"{tk}.csv", date_format="%Y-%m-%d")
    fred.to_csv(clean_dir / f"{cfg['data']['fred_series']}.csv", date_format="%Y-%m-%d")
    cal.to_csv(clean_dir / "contract_calendar.csv", index=False, date_format="%Y-%m-%d")
    print(f"\nAll blocking data checks passed; clean data written to {cfg['paths']['clean']}/")
