"""Analysis steps on small synthetic data (no Telefónica data needed)."""

import numpy as np
import pandas as pd
import pytest

from prisa import forecast, pilot, pressure, pricing, saturation, signals, simulate


def test_tiers_follow_the_mockup_levels():
    t = pressure.tier(pd.Series([0.05, 0.25, 0.5, 0.7, 0.95]))
    assert t.tolist() == list(pressure.TIERS)


def test_rank_against_history_uses_each_zones_own_distribution():
    hist = pd.DataFrame({"component": "c", "zone_id": ["a"] * 4 + ["b"] * 4, "raw": [1, 2, 3, 4, 10, 20, 30, 40]})
    new = pd.DataFrame({"component": "c", "zone_id": ["a", "b"], "raw": [3, 3]})
    assert pressure.rank_against_history(hist, new).tolist() == [0.75, 0.0]


def test_pressure_ranked_within_month_gives_every_month_cheap_days():
    days = pd.date_range("2027-01-01", "2027-12-31")
    seasonal = pd.DataFrame({"day": days, "v": 100 + 50 * (days.month == 8)})  # August uniformly busier
    seasonal["v"] = seasonal["v"] + np.arange(len(days)) % 7  # plus a weekly ripple
    by_year = pricing.pressure_from_series(seasonal, ["v"], within="year")
    by_month = pricing.pressure_from_series(seasonal, ["v"], within="month")
    aug = by_year["day"].dt.month == 8
    assert by_year.loc[aug, "expected_pressure"].min() > 0.8  # whole of August dear
    assert by_month.loc[aug, "expected_pressure"].min() < 0.2  # August still has cheap days


def test_blended_rank_mixes_season_and_month():
    days = pd.date_range("2027-01-01", "2027-12-31")
    df = pd.DataFrame({"day": days, "v": 100 + 50 * (days.month == 8) + np.arange(len(days)) % 7})
    half = pricing.city_pressure(df, pricing.Scheme("t", {"v": 1.0}, 0.5))
    aug = half.loc[half["day"].dt.month == 8, "expected_pressure"]
    assert 0.45 < aug.min() < 0.6 and aug.max() > 0.95  # August is dear on the whole but still has cheaper days


def test_levels_hold_their_share_of_each_year():
    days = pd.date_range("2026-01-01", "2027-12-31")
    p = pd.Series(np.random.default_rng(0).random(len(days)))
    lv = pricing.levels_by_share(p, pd.Series(days), (0.10, 0.20, 0.40, 0.15, 0.15))
    for year in (2026, 2027):
        share = lv[days.year == year].value_counts(normalize=True).sort_index()
        assert np.allclose(share.to_numpy(), [0.10, 0.20, 0.40, 0.15, 0.15], atol=0.01)


def test_daily_ridership_meets_both_published_numbers():
    days = pd.date_range("2025-03-01", "2025-03-31")
    working = pd.Series(days.day_of_week < 5)
    act = pd.DataFrame({"day": days, "working": working, "activity": np.where(working, 100.0, 60.0) + np.arange(31)})
    monthly = pd.DataFrame({"month": [pd.Timestamp("2025-03-01")], "total": [50_000_000.0], "avg_weekday": [2_000_000.0]})
    riders = signals.daily_ridership(act, monthly)
    assert riders.sum() == pytest.approx(50_000_000)
    assert riders[working.to_numpy()].mean() == pytest.approx(2_000_000)
    assert riders[~working.to_numpy()].mean() < 2_000_000


def _fortnight(factors):
    days = pd.date_range("2027-03-01", periods=14)
    cal = pd.DataFrame({"day": days, "price_factor": factors, "level": [4 if f > 1 else 0 if f < 1 else 2 for f in factors]})
    inputs = pd.DataFrame({"day": days, "visitors_outside": 300_000.0, "transit_riders": 2_000_000.0, "transit_places": 5_000_000.0})
    return cal, inputs


AMP = {"single": 1.0, "t_casual": 0.5}


def test_moved_rides_cancel_out_and_go_to_cheaper_days():
    rides, pull = np.full(14, 1000.0), np.array([1.5, 1.5] + [1.0] * 10 + [0.5, 0.5])
    net = simulate.moved(rides, pull, rate=0.1)
    assert net.sum() == pytest.approx(0)
    assert (net[:2] < 0).all() and (net[-2:] > 0).all()


def test_simulation_takes_rides_off_dear_days_and_adds_them_on_cheap_days():
    cal, inputs = _fortnight([1.5, 1.5] + [1.0] * 10 + [0.5, 0.5])
    sim = simulate.simulate(cal, inputs, simulate.SCENARIOS[1], AMP)
    assert (sim.loc[sim["price_factor"] > 1, "rides_sim"] < sim.loc[sim["price_factor"] > 1, "rides_base"]).all()
    assert (sim.loc[sim["price_factor"] < 1, "rides_sim"] > sim.loc[sim["price_factor"] < 1, "rides_base"]).all()
    assert np.allclose(sim["riders_sim"] - sim["riders_base"], sim["rides_sim"] - sim["rides_base"])


def test_a_flat_calendar_changes_nothing():
    cal, inputs = _fortnight([1.0] * 14)
    for sc in simulate.SCENARIOS:
        s = simulate.effect_summary(simulate.simulate(cal, inputs, sc, AMP))
        assert s["rides_change"] == pytest.approx(0) and s["revenue_delta_eur"] == pytest.approx(0)


def test_scaling_a_calendar_to_zero_gives_the_published_price():
    cal, _ = _fortnight([1.5, 0.5] * 7)
    assert (simulate.scaled(cal, 0)["price_factor"] == 1).all()
    assert simulate.scaled(cal, 1, surcharge=False)["price_factor"].max() == 1


def test_pilot_needs_fewer_days_for_bigger_effects():
    assert pilot.detectable_effect(0.05, 27) == pytest.approx(2.8 * 0.05 * np.sqrt(2 / 27))
    assert pilot.days_needed(0.05, 0.08) < pilot.days_needed(0.05, 0.04)
    cal = pd.DataFrame({"day": pd.date_range("2027-01-01", periods=60), "level": [4, 2] * 30, "price_factor": [1.5, 1.0] * 30})
    plan = pilot.assign(cal, (4,))
    assert len(plan) == 30 and abs((plan["arm"] == "price of the day").sum() - 15) <= 2


def test_day_types_match_gtfs_service_days():
    cal = pd.DataFrame({"day": pd.to_datetime(["2027-05-01", "2027-05-03", "2027-05-08", "2027-05-09"]),
                        "public_holiday": [True, False, False, False]})  # fmt: skip
    got = saturation.day_types(cal, pd.Series(cal["day"]))
    assert got.tolist() == ["sunday_holiday", "weekday", "saturday", "sunday_holiday"]


def test_calendar_features_know_easter_and_holidays():
    f = forecast.calendar_features(pd.date_range("2027-03-26", "2027-03-29"))
    assert f["easter_offset"].tolist() == [-2, -1, 0, 1]
    assert f.loc["2027-03-29", "public_holiday"] == 1  # Easter Monday (Catalonia)


def test_pattern_model_recovers_a_weekly_shape():
    days = pd.date_range("2023-01-01", "2024-12-31")
    rng = np.random.default_rng(0)
    shape = np.array([1.0, 1.0, 1.0, 1.05, 1.2, 1.1, 0.8])
    rows = [pd.DataFrame({"day": days, "zone_id": z, "y": base * shape[days.day_of_week] * rng.lognormal(0, 0.02, len(days))})
            for z, base in (("a", 1000), ("b", 5000))]  # fmt: skip
    df = pd.concat(rows, ignore_index=True)
    fitted = forecast.fit_pattern(df, forecast._full_year_levels(df))
    week = pd.DataFrame({"day": pd.date_range("2025-03-03", periods=7), "zone_id": "a"})
    pat = np.exp(fitted.pattern(week))
    assert pd.Series(pat).idxmax() == 4 and pd.Series(pat).idxmin() == 6  # Friday busiest, Sunday quietest
    assert pat[4] / pat[6] == pytest.approx(1.2 / 0.8, rel=0.1)
