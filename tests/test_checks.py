"""Every validation check in IMPLEMENTATION_PLAN.md, as pytest tests.

Run one phase:   pytest -m phase2
Run everything:  pytest

Checks for phases that are not implemented yet are present as skipped placeholders, so the
list of outstanding checks is always visible in the pytest summary.
"""
from __future__ import annotations

import datetime as dt

import numpy as np
import pandas as pd
import pytest

from src.config import ROOT, load_config, make_rng


@pytest.fixture(scope="module")
def cfg():
    return load_config()


# ----------------------------------------------------------------------------------------------
# Phase 1 — setup
# ----------------------------------------------------------------------------------------------
# Contract terms typed independently from hedging_brief.pdf §2-§4 so a typo in config.yaml is caught.
BRIEF = {
    "funds": {"VTI": (352.41, 112, 3.20), "GLD": (335.18, 114, 3.04), "XLK": (160.69, 118, 6.43)},
    "K": 85, "r": 0.0371, "c": 0.005, "gamma": 0.2, "N": 251,
    "trade_date": dt.date(2026, 11, 19), "final_date": dt.date(2027, 11, 19),
}


@pytest.mark.phase1
def test_config_matches_brief(cfg):
    for k in ("K", "r", "c", "gamma", "N", "trade_date", "final_date"):
        assert cfg[k] == BRIEF[k], k
    assert set(cfg["funds"]) == set(BRIEF["funds"])
    for f, (S0, B, P) in BRIEF["funds"].items():
        spec = cfg["funds"][f]
        assert (spec["S0"], spec["B"], spec["P"]) == (S0, B, P), f
    assert abs(sum(s["P"] for s in cfg["funds"].values()) - 12.67) < 1e-9  # brief §7: book premium $12.67


@pytest.mark.phase1
def test_cutoff_is_trade_date_and_guarded(cfg):
    assert cfg["data_cutoff"] == cfg["trade_date"] == dt.date(2026, 11, 19)
    with pytest.raises(ValueError):
        load_config(overrides={"data_cutoff": dt.date(2026, 11, 20)})


@pytest.mark.phase1
def test_overrides_do_not_mutate_base(cfg):
    mod = load_config(overrides={"c": 0.0, "sim": {"n_paths": 10}})
    assert mod["c"] == 0.0 and mod["sim"]["n_paths"] == 10 and mod["sim"]["seed_test"] == cfg["sim"]["seed_test"]
    assert load_config()["c"] == 0.005


@pytest.mark.phase1
def test_seeds_distinct_and_reproducible(cfg):
    names = ["seed_train", "seed_test", "seed_robust", "seed_book", "seed_torch"]
    assert len({cfg["sim"][n] for n in names}) == len(names)
    a = make_rng(cfg, "seed_test").standard_normal(5)
    b = make_rng(cfg, "seed_test").standard_normal(5)
    c = make_rng(cfg, "seed_train").standard_normal(5)
    assert np.array_equal(a, b) and not np.array_equal(a, c)


@pytest.mark.phase1
def test_layout_and_stages():
    for p in ["src", "tests", "data/raw", "data/clean", "outputs/tables", "outputs/figures", "outputs/models",
              "config.yaml", "requirements.txt", "run_all.py", "DECISIONS.md", "AI_LOG.md"]:
        assert (ROOT / p).exists(), p
    import run_all

    assert list(run_all.STAGES) == ["data", "model", "pricer", "sim", "strategies", "eval", "robust",
                                    "backtest", "book"]


# ----------------------------------------------------------------------------------------------
# Phase 2 — data (C1 + data hygiene). Requires `python run_all.py --stage data` first.
# ----------------------------------------------------------------------------------------------
FUNDS = list(BRIEF["funds"])


@pytest.fixture(scope="module")
def clean(cfg):
    from src import data as D

    out = {}
    for tk in cfg["funds"]:
        p = ROOT / cfg["paths"]["clean"] / f"{tk}.csv"
        assert p.exists(), "clean data missing: run `python run_all.py --stage data` first"
        out[tk] = D.load_clean(cfg, tk)
    return out


@pytest.fixture(scope="module")
def fred(cfg):
    p = ROOT / cfg["paths"]["clean"] / f"{cfg['data']['fred_series']}.csv"
    assert p.exists(), "clean DTB3 missing: run `python run_all.py --stage data` first"
    return pd.read_csv(p, index_col="date", parse_dates=["date"])


@pytest.mark.phase2
@pytest.mark.parametrize("fund", FUNDS)
def test_c1_s0_matches_config(cfg, clean, fund):
    s = float(clean[fund].at[pd.Timestamp(cfg["trade_date"]), "close"])
    assert abs(s - BRIEF["funds"][fund][0]) < 0.005, f"{fund}: close {s} vs S0 {BRIEF['funds'][fund][0]}"


@pytest.mark.phase2
def test_c1_contract_calendar(cfg):
    from src import data as D

    cal = D.contract_calendar(cfg)
    assert len(cal) == cfg["N"] + 1 == 252
    assert cal["date"].iloc[0] == pd.Timestamp("2026-11-19") and cal["date"].iloc[-1] == pd.Timestamp("2027-11-19")
    assert list(cal["t"]) == list(range(252))
    assert cal["u"].iloc[0] == 0.0 and abs(cal["u"].iloc[-1] - 1.0) < 1e-12
    assert cal["u"].is_monotonic_increasing and cal["date"].is_unique
    saved = pd.read_csv(ROOT / cfg["paths"]["clean"] / "contract_calendar.csv", parse_dates=["date"])
    assert (saved["date"].values == cal["date"].values).all() and np.allclose(saved["u"], cal["u"], atol=0)


@pytest.mark.phase2
def test_c1_truncated_at_cutoff(cfg, clean, fred):
    cutoff = pd.Timestamp(cfg["data_cutoff"])
    for tk, df in clean.items():
        assert df.index.max() == cutoff, tk
    assert fred.index.max() <= cutoff
    raw_dir = ROOT / cfg["paths"]["raw"]
    for f in raw_dir.glob("*_*.csv"):
        first_col = pd.read_csv(f, usecols=[0]).iloc[:, 0]
        assert pd.to_datetime(first_col).max() <= cutoff, f"{f.name} holds data after the cutoff"


@pytest.mark.phase2
@pytest.mark.parametrize("fund", FUNDS)
def test_no_duplicate_or_missing_dates_vs_exchange(cfg, clean, fund):
    from src import data as D

    df = clean[fund]
    assert not df.index.duplicated().any()
    xd = set(D.exchange_days(cfg, df.index.min(), cfg["data_cutoff"]))
    allowed = {pd.Timestamp(x) for x in (cfg["data"]["calendar_exceptions"] or [])}
    have = set(df.index)
    assert xd - have <= allowed, f"missing: {sorted(xd - have - allowed)[:10]}"
    assert have - xd <= allowed, f"extra: {sorted(have - xd - allowed)[:10]}"


@pytest.mark.phase2
@pytest.mark.parametrize("fund", FUNDS)
def test_split_adjusted_no_jump(cfg, clean, fund):
    df = clean[fund]
    for d in df.index[df["split"] > 0]:
        pos = df.index.get_loc(d)
        ratio = df["close"].iloc[pos] / df["close"].iloc[pos - 1]
        assert abs(ratio - 1) < cfg["data"]["return_flag_abs"], f"{fund} jump {ratio:.3f} on split {d.date()}"


@pytest.mark.phase2
def test_gld_no_distributions(cfg, clean):
    assert cfg["data"]["no_distribution_funds"] == ["GLD"]
    assert (clean["GLD"]["dividend"] == 0).all()


@pytest.mark.phase2
@pytest.mark.parametrize("fund", FUNDS)
def test_total_return_definition(clean, fund):
    df = clean[fund]
    R = (df["close"] + df["dividend"]) / df["close"].shift(1) - 1
    assert np.isnan(df["total_return"].iloc[0])
    assert np.allclose(R.iloc[1:], df["total_return"].iloc[1:], rtol=0, atol=1e-12)


@pytest.mark.phase2
def test_dtb3_conversion(cfg, fred):
    from src import data as D

    expected = -np.log(1 - 0.05 * 91 / 360) * 365 / 91  # 5% discount yield, 91-day bill
    assert abs(D.tbill_to_cc([5.0])[0] - expected) < 1e-15 and abs(expected - 0.05102) < 1e-4
    assert not fred["r_cc"].isna().any()
    assert np.allclose(fred["r_cc"], D.tbill_to_cc(fred["dtb3_pct_ffill"]), rtol=0, atol=1e-15)


@pytest.mark.phase2
def test_data_checks_table_has_no_fail(cfg):
    checks = pd.read_csv(ROOT / cfg["paths"]["tables"] / "data_checks.csv")
    assert len(checks) > 0
    failed = checks[checks["status"] == "FAIL"]
    assert failed.empty, failed.to_string()


@pytest.mark.phase2
def test_raw_files_frozen_and_hashed(cfg):
    import hashlib

    raw_dir = ROOT / cfg["paths"]["raw"]
    m = pd.read_csv(raw_dir / "MANIFEST.csv")
    v = str(cfg["data"]["raw_vintage"])
    for name in [*cfg["funds"], cfg["data"]["fred_series"]]:
        fname = f"{name}_{v}.csv"
        row = m[m["file"] == fname]
        assert len(row) == 1, f"{fname} not in MANIFEST"
        assert hashlib.sha256((raw_dir / fname).read_bytes()).hexdigest() == row["sha256"].iloc[0], fname


@pytest.mark.phase2
@pytest.mark.parametrize("fund", FUNDS)
def test_clean_reproduces_from_frozen_raw(cfg, clean, fund):
    from src import data as D

    raw = pd.read_csv(ROOT / cfg["paths"]["raw"] / f"{fund}_{cfg['data']['raw_vintage']}.csv",
                      index_col="Date", parse_dates=["Date"])
    again, n_after = D.clean_prices(raw, cfg)
    assert n_after == 0
    pd.testing.assert_frame_equal(again, clean[fund], check_names=False, check_freq=False, atol=1e-12, rtol=0)


# ----------------------------------------------------------------------------------------------
# Later phases — placeholders (implemented phase by phase)
# ----------------------------------------------------------------------------------------------
def _tables(cfg):
    return ROOT / cfg["paths"]["tables"]


@pytest.fixture(scope="module")
def gjr(cfg):
    from src import model as M

    return {f: M.load_params(cfg, f) for f in cfg["funds"]}


@pytest.mark.phase3
@pytest.mark.parametrize("fund", FUNDS)
def test_c2_garch_converged_persistence_floor(cfg, gjr, fund):
    p = gjr[fund]
    assert p["converged"], f"{fund}: optimizer did not converge"
    assert p["phi"] == pytest.approx(p["alpha"] + p["theta"] / 2 + p["beta"])
    assert p["phi"] < 1, f"{fund}: phi={p['phi']}"
    assert p["omega"] > 0 and p["alpha"] >= 0 and p["beta"] >= 0 and p["alpha"] + p["theta"] >= 0
    assert p["nu"] > 4, "need nu > 4 for finite shock kurtosis"
    # 'floor hits ~ 0' operationalised as < 1e-5 of simulated path-steps (D05)
    assert p["floor_hit_fraction"] < 1e-5, f"{fund}: floor hit fraction {p['floor_hit_fraction']}"


@pytest.mark.phase3
@pytest.mark.parametrize("fund", FUNDS)
def test_gjr_refit_reproduces_stored_params(cfg, gjr, fund):
    from src import model as M

    _, p = M.fit_fund(cfg, fund)
    for k in ("omega", "alpha", "theta", "beta", "nu", "sigma1"):
        assert p[k] == pytest.approx(gjr[fund][k], rel=1e-8, abs=1e-14), k
    assert p["sample_last"] == str(cfg["data_cutoff"])


@pytest.mark.phase3
def test_sigma_bar_formula_vs_brute_force(gjr):
    from src import model as M

    p = gjr["XLK"]
    s2 = p["sigma1"] ** 2
    for n in (1, 2, 10, 251):
        brute = np.mean([p["sigma2_L"] + p["phi"] ** (j - 1) * (s2 - p["sigma2_L"]) for j in range(1, n + 1)])
        assert M.sigma_bar2(s2, n, p["phi"], p["sigma2_L"]) == pytest.approx(brute, rel=1e-12)


@pytest.mark.phase3
@pytest.mark.parametrize("fund", FUNDS)
def test_simulated_variance_matches_gjr_expectation(cfg, gjr, fund):
    """E[sigma_{t+1}^2] = sigma_L^2 + phi^t (sigma_1^2 - sigma_L^2): checks phi = alpha+theta/2+beta with std-t shocks."""
    from src import simulate as S

    p = gjr[fund]
    rng = np.random.default_rng(cfg["sim"]["seed_robust"])
    z = S.draw_shocks(rng, 100_000, 21, "t", nu=p["nu"])
    sig2 = S.gjr_variance_paths(z, p["sigma1"], p["omega"], p["alpha"], p["theta"], p["beta"]) ** 2
    for t in (1, 2, 5, 21):
        expected = p["sigma2_L"] + p["phi"] ** t * (p["sigma1"] ** 2 - p["sigma2_L"])
        x = sig2[:, t]
        assert abs(x.mean() - expected) < 4 * x.std() / np.sqrt(len(x)), (t, x.mean(), expected)


@pytest.mark.phase3
def test_c3_martingale_shocks(cfg):
    m = pd.read_csv(_tables(cfg) / "martingale_check.csv")
    m = m[m["source"].str.startswith("Phase 3")]
    assert len(m) == 3
    assert m["pass"].all(), m.to_string()
    assert (m["max_abs_z"] < m["bonferroni_threshold"]).all()


# ----------------------------------------------------------------------------------------------
# Phase 4 — distribution forecast
# ----------------------------------------------------------------------------------------------
@pytest.mark.phase4
def test_dividend_schedule(cfg, clean):
    from src import model as M

    cal = M.load_contract_calendar(cfg)
    cutoff = pd.Timestamp(cfg["data_cutoff"])
    assert len(M.dividend_schedule(cfg, "GLD")) == 0
    for fund in ("VTI", "XLK"):
        s = M.dividend_schedule(cfg, fund)
        assert len(s) == 4, fund
        hist = pd.to_datetime(s["hist_ex_date"])
        assert ((hist > cutoff - pd.DateOffset(years=1)) & (hist <= cutoff)).all()  # only info known at cutoff
        assert s["t"].between(1, cfg["N"]).all() and s["t"].is_unique
        dates = pd.to_datetime(s["date"])
        assert dates.isin(cal["date"]).all()
        assert ((dates - pd.to_datetime(s["projected_raw"])).dt.days.between(0, 3)).all()
        assert (cal.set_index("t").loc[s["t"], "date"].values == dates.values).all()
        assert (dates.dt.month == 12).any() and (dates.dt.year == 2026).any()  # Dec 2026 event included
        df = clean[fund]
        for _, r in s.iterrows():
            d = pd.Timestamp(r["hist_ex_date"])
            pos = df.index.get_loc(d)
            assert r["q"] == pytest.approx(df["dividend"].iloc[pos] / df["close"].iloc[pos - 1], rel=1e-12)
        assert s["q"].between(0, 0.02).all()


# ----------------------------------------------------------------------------------------------
# Phase 6 — simulator and account. Requires `run_all.py --stage sim`.
# ----------------------------------------------------------------------------------------------
@pytest.fixture(scope="module")
def simchk(cfg):
    return pd.read_csv(_tables(cfg) / "sim_checks.csv")


@pytest.fixture(scope="module")
def small_paths(cfg):
    from src import simulate as S

    return S.generate_paths(cfg, "VTI", np.random.default_rng(777), n_paths=20_000)


@pytest.mark.phase6
def test_c3_martingale_per_step(cfg, simchk, small_paths):
    from src import model as M

    c3 = simchk[simchk["check"] == "C3"]
    assert len(c3) == 3 and c3["pass"].all(), c3.to_string()
    p = small_paths  # independent seed, includes VTI's ex-dates
    ratio = (p["I"][:, 1:] + p["delta"][:, 1:]) / (np.exp(p["r"] * p["du"])[None, :] * p["I"][:, :-1])
    assert M.martingale_test(ratio, cfg["model"]["c3_family_alpha"])["pass"]
    assert (simchk[simchk["check"] == "ex-date identity"]["pass"]).all()


@pytest.mark.phase6
def test_c7_accounting_identity(cfg, simchk, small_paths):
    from src.account import simulate_account
    from src.strategies import DeltaK, WWBand

    c7 = simchk[simchk["check"] == "C7"]
    assert len(c7) == 18 and c7["pass"].all(), c7.to_string()
    rng = np.random.default_rng(99)

    def random_policy(t, I, Hp, D, G, sig, sbar):  # the identity must hold for ANY positions
        return rng.uniform(-2, 1, size=I.shape)

    for pol in (random_policy, DeltaK(2), WWBand(0.3, cfg["c"], cfg["gamma"])):
        res = simulate_account(small_paths, pol, 3.2, cfg["c"])
        assert np.abs(res["W"] - res["W_disc"]).max() < 1e-10
        assert (res["exit"] >= 0).all() and (res["tau"] >= 1).all()


@pytest.mark.phase6
def test_account_hand_example():
    """Two-step example worked by hand from the brief's recursion (hedging_brief.pdf §3)."""
    from src.account import simulate_account

    r, c, P, K = 0.0371, 0.005, 3.0, 85.0
    u = np.array([0.0, 1 / 365, 4 / 365])
    paths = {"I": np.array([[100.0, 90.0, 80.0]]), "delta": np.array([[0.0, 0.4, 0.0]]), "u": u, "du": np.diff(u),
             "r": r, "B": 112.0, "K": K, "bound": np.array([[0.0, 0.0, K]]),
             "Delta": np.array([[-0.3, -0.5, 0.0]]), "Gamma": np.zeros((1, 3)), "sig": np.zeros((1, 3)),
             "sbar": np.zeros((1, 3))}
    res = simulate_account(paths, lambda t, I, Hp, D, G, s, sb: D, P, c)
    M0 = P - (-0.3) * 100 - c * 100 * 0.3                                    # sell 0.3 units at 100
    M1 = np.exp(r / 365) * M0 + (-0.3) * 0.4 - (-0.2) * 90 - c * 90 * 0.2   # pay distribution, sell 0.2 more
    M2 = np.exp(3 * r / 365) * M1 - (0.5) * 80 - c * 80 * 0.5               # t = N: buy back 0.5 units
    M2 -= K - 80                                                             # auto-exercise, pays 5
    W = np.exp(-r * u[2]) * M2
    assert res["W"][0] == pytest.approx(W, abs=1e-12) and res["W_disc"][0] == pytest.approx(W, abs=1e-12)
    assert res["C"][0] == pytest.approx(c * (100 * 0.3 + 90 * 0.2 + 80 * 0.5), abs=1e-14)
    assert res["exit"][0] == 2 and res["tau"][0] == 2


@pytest.mark.phase6
def test_c8_unhedged_gbm_payoff_equals_v0(simchk):
    c8 = simchk[simchk["check"] == "C8"]
    assert len(c8) == 3 and c8["pass"].all(), c8.to_string()


@pytest.mark.phase6
def test_c9_zero_cost_daily_delta_sd(simchk):
    c9 = simchk[simchk["check"] == "C9"]
    assert len(c9) == 3 and c9["pass"].all(), c9.to_string()
    assert (c9["value"] < 0.25 * c9["reference"]).all()


@pytest.mark.phase6
def test_unhedged_identity(simchk):
    u = simchk[simchk["check"] == "unhedged identity"]
    assert len(u) == 3 and u["pass"].all()


# ----------------------------------------------------------------------------------------------
# Phase 5 — pricer (C4-C6 + monotonicity + lookup). Requires `run_all.py --stage pricer`.
# ----------------------------------------------------------------------------------------------
@pytest.fixture(scope="module")
def pval(cfg):
    return pd.read_csv(_tables(cfg) / "pricer_validation.csv")


@pytest.mark.phase5
def test_c4_european_limit_closed_form(cfg, pval):
    from scipy.stats import norm

    from src import pricer as Pr

    c4 = pval[pval["check"] == "C4"]
    assert len(c4) == cfg["pricer"]["n_vol_levels"] and c4["pass"].all(), c4[~c4["pass"]].to_string()
    assert c4["abs_diff"].abs().max() < 1e-3
    # independent recomputation at two levels with the textbook formula typed here
    u, du, _ = Pr.contract_inputs(cfg, "VTI")
    pc = cfg["pricer"]
    h = (np.log(112) - pc["logI_min"]) / (pc["n_logI"] - 1)
    x_max = pc["logI_min"] + h * np.ceil((np.log(pc["euro_I_max"]) - pc["logI_min"]) / h)
    n = int(round((x_max - pc["logI_min"]) / h)) + 1
    for s in (0.0125, 0.03):
        v = Pr.solve_grid(s, K=85.0, r=0.0371, du=du, q=np.zeros(len(u)), n=n, gh=41, logI_min=pc["logI_min"],
                          B=None, american=False, x_max=x_max)["V0"]
        var = 251 * s * s
        d1 = (np.log(100 / 85) + 0.0371 + var / 2) / np.sqrt(var)
        cf = 85 * np.exp(-0.0371) * norm.cdf(-(d1 - np.sqrt(var))) - 100 * norm.cdf(-d1)
        assert abs(v - cf) < 1e-3, (s, v, cf)


@pytest.mark.phase5
def test_c5_grid_vs_mc_barrier_exercise(cfg, pval):
    from src import pricer as Pr

    c5 = pval[pval["check"] == "C5"]
    assert len(c5) == 3 and c5["pass"].all(), c5.to_string()
    # independent seed, smaller run: GLD at the stored C5 level
    lvl = float(c5[c5["fund"] == "GLD"]["level"].iloc[0])
    tab = Pr.load_tables(cfg, "GLD")
    j = int(np.argmin(np.abs(tab["levels"] - lvl)))
    u, du, q = Pr.contract_inputs(cfg, "GLD")
    mc, se = Pr.mc_gbm_value(np.random.default_rng(424242), tab["levels"][j], K=85.0, r=0.0371, u=u, q=q,
                             B=tab["B"], bound=tab["bound"][j], n_paths=200_000)
    assert abs(mc - tab["V0"][j]) < 3 * se, (mc, se, tab["V0"][j])


@pytest.mark.phase5
def test_c6_grid_convergence(cfg, pval):
    c6 = pval[pval["check"] == "C6"]
    assert len(c6) > 0 and c6["pass"].all(), c6[~c6["pass"]].to_string()
    assert c6["rel_diff"].abs().max() < 0.005
    assert set(c6["detail"]) == {"n_logI 500->1000", "gh_nodes 41->81"}


@pytest.mark.phase5
def test_pricer_monotonicity(cfg, pval):
    mono = pval[pval["check"].str.startswith("mono/")]
    assert set(mono["check"]) == {"mono/V_decreasing_in_I", "mono/Delta_in_[-1,0]", "mono/b_below_K",
                                  "mono/b_drops_explained", "mono/b_nondecreasing_uniform_calendar"}
    assert len(mono) == 15 and mono["pass"].all(), mono[~mono["pass"]].to_string()


@pytest.mark.phase5
@pytest.mark.parametrize("fund", FUNDS)
def test_lookup_consistent_with_tables(cfg, fund):
    from src import pricer as Pr

    tab = Pr.load_tables(cfg, fund)
    x, lv = tab["x"], tab["levels"]
    t, j, i = 100, 12, np.array([50, 300, 450])
    D, G, b = Pr.lookup(tab, t, np.exp(x[i]), np.full(3, lv[j]))
    assert np.allclose(D, tab["Delta"][j, t, i], atol=1e-6) and np.allclose(G, tab["Gamma"][j, t, i], atol=1e-6)
    assert np.allclose(b, tab["bound"][j, t])
    D, G, _ = Pr.lookup(tab, t, np.array([tab["B"], tab["B"] * 1.1, 4.0]), np.full(3, 0.01))
    assert D[0] == 0 and D[1] == 0 and G[0] == 0 and D[2] == -1 and G[2] == 0  # knocked out / below grid
    # sigma_bar outside the table range is clamped to the end levels
    lo = Pr.lookup(tab, t, np.array([90.0]), np.array([1e-5]))[0]
    hi = Pr.lookup(tab, t, np.array([90.0]), np.array([1.0]))[0]
    assert lo == pytest.approx(Pr.lookup(tab, t, np.array([90.0]), np.array([lv[0]]))[0])
    assert hi == pytest.approx(Pr.lookup(tab, t, np.array([90.0]), np.array([lv[-1]]))[0])


@pytest.mark.phase5
def test_pricer_tables_reproduce(cfg):
    from src import pricer as Pr

    tab = Pr.load_tables(cfg, "XLK")
    u, du, q = Pr.contract_inputs(cfg, "XLK")
    pc = cfg["pricer"]
    j = 17
    sol = Pr.solve_grid(tab["levels"][j], K=85.0, r=cfg["r"], du=du, q=q, n=pc["n_logI"], gh=pc["gh_nodes"],
                        logI_min=pc["logI_min"], B=118.0, american=True)
    assert sol["V0"] == tab["V0"][j]
    assert np.array_equal(sol["Delta"], tab["Delta"][j]) and np.array_equal(sol["bound"], tab["bound"][j],
                                                                             equal_nan=True)


# ----------------------------------------------------------------------------------------------
# Phase 7 — strategies. Requires `run_all.py --stage strategies`.
# Tolerances fixed before the trained networks were inspected (DECISIONS D13).
# ----------------------------------------------------------------------------------------------
@pytest.mark.phase7
@pytest.mark.parametrize("fund", FUNDS)
def test_band_m_tuned_on_train_seed(cfg, fund):
    bt = pd.read_csv(_tables(cfg) / f"band_tuning_{fund}.csv")
    assert sorted(bt["m"]) == sorted(cfg["band"]["m_grid"])
    assert (bt["seed"] == "train (seed_train)").all()
    assert bt["chosen"].sum() == 1
    chosen = bt.loc[bt["chosen"]].iloc[0]
    assert chosen["L"] == bt["L"].min()                         # rule: min L on the train seed
    assert min(cfg["band"]["m_grid"]) < chosen["m"] < max(cfg["band"]["m_grid"])  # interior: grid wide enough
    assert np.allclose(bt["P_star"], cfg["funds"][fund]["P"] + bt["L"])


@pytest.mark.phase7
@pytest.mark.parametrize("fund", FUNDS)
def test_ntb_torch_loss_equals_numpy_simulator(cfg, fund):
    """The training loss is the exact objective: torch W (discounted form, float32) equals the numpy
    simulator's W path by path for the trained network on fresh paths; C7 also holds for the network."""
    import torch

    from src import network as Nw
    from src.account import simulate_account
    from src.simulate import generate_paths

    model = torch.load(_tables(cfg).parent / "models" / f"ntb_{fund}.pt", weights_only=False)
    pol = Nw.NTBPolicy(cfg, fund, model)
    n, P = 5_000, cfg["funds"][fund]["P"]
    pool = Nw.build_pool(cfg, fund, n, np.random.default_rng(4242))
    paths = generate_paths(cfg, fund, np.random.default_rng(4242), n_paths=n)
    res = simulate_account(paths, pol, P, cfg["c"])
    assert np.isfinite(res["W"]).all()
    assert np.abs(res["W"] - res["W_disc"]).max() < 1e-10                        # C7 for the network policy
    with torch.no_grad():
        Wt = Nw.pnl_torch(pol.net, pool, torch.arange(n), P, cfg["N"],
                          torch.from_numpy(model["mu"]), torch.from_numpy(model["sd"])).double().numpy()
    assert np.abs(Wt - res["W"]).max() < 1e-3


@pytest.mark.phase7
@pytest.mark.parametrize("fund", FUNDS)
def test_ntb_widths_finite_positive_and_init_matches_ww(cfg, fund):
    import torch

    from src import network as Nw
    from src.model import load_params
    from src.pricer import load_tables, lookup

    model = torch.load(_tables(cfg).parent / "models" / f"ntb_{fund}.pt", weights_only=False)
    assert model["best_val_L"] <= model["history"]["val_loss"][0]                # best weights kept
    assert np.isfinite(model["history"]["val_loss"]).all()
    pol = Nw.NTBPolicy(cfg, fund, model)
    tab, p = load_tables(cfg, fund), load_params(cfg, fund)
    sL = float(np.sqrt(p["sigma2_L"]))
    I = np.linspace(50.0, model["B"] - 0.01, 200)
    for t in (0, 60, 125, 200, cfg["N"] - 1):
        D, G, _ = lookup(tab, t, I, np.full_like(I, sL))
        for s in (0.5 * sL, sL, 3 * sL):
            wl, wh = pol.widths(t, I, D, G, np.full_like(I, s), D)
            assert np.isfinite(wl).all() and np.isfinite(wh).all() and (wl > 0).all() and (wh > 0).all()
    # Output-bias initialisation: softplus(b0) = median WW half-width at m = 1 over live training steps
    # (recomputed on the first 20k paths of the training pool; 5% tolerance for the subsample median).
    w0 = float(torch.nn.functional.softplus(torch.tensor(model["init_bias"], dtype=torch.float64)))
    sub = Nw.build_pool(cfg, fund, 20_000, np.random.default_rng(cfg["sim"]["seed_train"]))
    w_ref = float(torch.nn.functional.softplus(torch.tensor(
        Nw.ww_init_bias(sub, 1.0, cfg["c"], cfg["gamma"], cfg["N"]), dtype=torch.float64)))
    assert w0 == pytest.approx(w_ref, rel=0.05)


# ----------------------------------------------------------------------------------------------
# Phase 8 — evaluation on the test seed. Requires `run_all.py --stage eval`.
# ----------------------------------------------------------------------------------------------
@pytest.mark.phase8
@pytest.mark.parametrize("fund", FUNDS)
def test_c10_identical_test_paths(cfg, fund):
    """C10: every strategy saw the same test paths (same exit events, asserted inside evaluate_fund), and the
    paths are reproducible from seed_test: regenerating them gives the stored fingerprint and the same unhedged W."""
    from src import evaluate as E
    from src.account import simulate_account
    from src.config import make_rng
    from src.simulate import generate_paths
    from src.strategies import Unhedged

    c10 = pd.read_csv(_tables(cfg) / "eval_c10.csv").set_index("fund")
    n_strat = 1 + len(cfg["delta_k"]) + len(cfg["band"]["m_grid"]) + 1
    assert c10.loc[fund, "identical_exit_events"] and c10.loc[fund, "n_strategies"] == n_strat
    allres = pd.read_csv(_tables(cfg) / f"results_all_{fund}.csv")
    assert allres["test_paths_fingerprint"].nunique() == 1
    assert allres["test_paths_fingerprint"].iloc[0] == c10.loc[fund, "paths_fingerprint"]
    paths = generate_paths(cfg, fund, make_rng(cfg, "seed_test"))
    assert E.paths_fingerprint(paths) == c10.loc[fund, "paths_fingerprint"]
    res = simulate_account(paths, Unhedged(), cfg["funds"][fund]["P"], cfg["c"])
    un = allres[allres["strategy"] == "unhedged"].iloc[0]
    assert res["W"].mean() == pytest.approx(un["E_W"], abs=1e-12)


@pytest.mark.phase8
@pytest.mark.parametrize("fund", FUNDS)
def test_results_tables_consistent(cfg, fund):
    allres = pd.read_csv(_tables(cfg) / f"results_all_{fund}.csv")
    P = cfg["funds"][fund]["P"]
    assert np.allclose(allres["P_star"], P + allres["L"]) and np.allclose(allres["margin_P_minus_Pstar"], -allres["L"])
    assert np.allclose(allres["L"], -allres["E_W"] + 0.5 * cfg["gamma"] * allres["SD_W"] ** 2)
    exits = [c for c in allres.columns if c.startswith("P_") and c not in ("P_star",)]
    assert len(exits) == 4 and np.allclose(allres[exits].sum(1), 1.0)
    assert (allres[["se_E_C", "se_SD_W", "se_E_W", "se_L", "se_P_star"]] > 0).all().all()
    un = allres[allres["strategy"] == "unhedged"].iloc[0]
    assert un["E_C"] == 0.0
    core = pd.read_csv(_tables(cfg) / f"results_{fund}.csv")
    assert core["chosen"].sum() == 1
    summ = pd.read_csv(_tables(cfg) / "results_summary.csv").set_index("fund")
    ch = core.loc[core["chosen"]].iloc[0]
    assert summ.loc[fund, "chosen_strategy"] == ch["strategy"]
    assert summ.loc[fund, "premium_enough"] == ("yes" if ch["P_star"] <= P else "no")
    # go/no-go rule (plan Phase 7; D14): network iff L_net - L_ww <= 2 SE of the paired difference
    d = pd.read_csv(_tables(cfg) / f"paired_diffs_{fund}.csv")
    ww = core[core["strategy"].str.startswith("ww_m")]["strategy"].iloc[0]
    row = d[(d.strategy_a == "ntb_network") & (d.strategy_b == ww)].iloc[0]
    assert ch["strategy"] == ("ntb_network" if row["L_a_minus_L_b"] <= 2 * row["se_paired"] else ww)
    pass


@pytest.mark.phase12
@pytest.mark.skip(reason="Phase 12 not implemented yet")
def test_c11_seeds_reproduce_outputs():
    pass
