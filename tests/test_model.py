"""Tests for the ROAM model. Each case is small enough to check the optimum by hand."""

import pytest

from roam import RoamInputs, build_model, solve


def test_surplus_wind_is_exported_when_price_beats_tariff():
    # 150 MW wind, 100 MW PPA: 100 MW to PPA, 50 MW exported at 45 - 1.5 EUR/MWh.
    out = solve(RoamInputs(spot_price=[45.0], wind_generation=[150.0]))
    hour = out["hourly"][0]
    assert hour["wind_to_ppa"] == pytest.approx(100.0)
    assert hour["spot_export"] == pytest.approx(50.0)
    assert hour["curtail"] == pytest.approx(0.0)
    assert out["net_revenue"] == pytest.approx(100 * 70 + 50 * (45 - 1.5))


def test_surplus_wind_is_curtailed_at_negative_prices():
    out = solve(RoamInputs(spot_price=[-5.0], wind_generation=[200.0]))
    hour = out["hourly"][0]
    assert hour["spot_export"] == pytest.approx(0.0)
    assert hour["curtail"] == pytest.approx(100.0)
    assert out["net_revenue"] == pytest.approx(100 * 70)


def test_shortfall_is_bought_on_spot_with_import_tariff():
    # 60 MW wind: 40 MW bought at 80 + 10 EUR/MWh.
    out = solve(RoamInputs(spot_price=[80.0], wind_generation=[60.0]))
    hour = out["hourly"][0]
    assert hour["spot_buy"] == pytest.approx(40.0)
    assert out["net_revenue"] == pytest.approx(100 * 70 - 40 * (80 + 10))


def test_multi_hour_objective_is_sum_of_hours():
    out = solve(
        RoamInputs(spot_price=[45.0, 80.0, -5.0, 120.0], wind_generation=[150.0, 60.0, 200.0, 0.0])
    )
    expected = (100 * 70 + 50 * 43.5) + (100 * 70 - 40 * 90) + (100 * 70) + (100 * 70 - 100 * 130)
    assert out["net_revenue"] == pytest.approx(expected)
    assert len(out["hourly"]) == 4


def test_model_size_matches_horizon():
    m = build_model(RoamInputs(spot_price=[1.0] * 24, wind_generation=[0.0] * 24))
    assert len(m.T) == 24
    assert len(m.wind_balance) == 24
    assert len(m.ppa_balance) == 24


def test_mismatched_series_are_rejected():
    with pytest.raises(ValueError):
        RoamInputs(spot_price=[1.0, 2.0], wind_generation=[1.0])
