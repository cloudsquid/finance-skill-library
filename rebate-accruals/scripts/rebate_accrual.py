"""Tiered rebate accrual (customer rebates owed, or supplier rebates receivable).

tiers: list of (threshold, rate) ascending, e.g. [(0, 0.0), (100_000, 0.02), (250_000, 0.03)].
retroactive=True: the reached rate applies to ALL volume. False: each band earns its own rate.
Accrue at the EXPECTED full-period tier (from the forecast), not the tier reached so far.
Run `python3 rebate_accrual.py` to self-test.
"""
from __future__ import annotations


def rebate_for_volume(volume: float, tiers: list[tuple[float, float]], retroactive: bool) -> float:
    tiers = sorted(tiers)
    if retroactive:
        rate = max((r for t, r in tiers if volume >= t), default=0.0)
        return volume * rate
    total = 0.0
    for i, (t, r) in enumerate(tiers):
        upper = tiers[i + 1][0] if i + 1 < len(tiers) else float("inf")
        if volume > t:
            total += (min(volume, upper) - t) * r
    return total


def accrual(ytd_volume: float, forecast_full_period: float, tiers, retroactive: bool,
            accrued_to_date: float) -> dict:
    full = rebate_for_volume(forecast_full_period, tiers, retroactive)
    effective_rate = full / forecast_full_period if forecast_full_period else 0.0
    required_ytd = ytd_volume * effective_rate
    def ytd_at(fc):
        return ytd_volume * (rebate_for_volume(fc, tiers, retroactive) / fc if fc else 0.0)
    return {
        "expected_full_period_rebate": full,
        "effective_rate": effective_rate,
        "required_accrual_ytd": required_ytd,
        "true_up_this_period": required_ytd - accrued_to_date,
        "sensitivity_forecast_minus_10pct": ytd_at(forecast_full_period * 0.9),
        "sensitivity_forecast_plus_10pct": ytd_at(forecast_full_period * 1.1),
    }


if __name__ == "__main__":
    tiers = [(0, 0.0), (100_000, 0.02), (250_000, 0.03)]
    assert rebate_for_volume(300_000, tiers, True) == 9_000
    assert rebate_for_volume(300_000, tiers, False) == 3_000 + 1_500
    a = accrual(150_000, 300_000, tiers, True, accrued_to_date=2_000)
    assert round(a["required_accrual_ytd"], 2) == 4_500 and round(a["true_up_this_period"], 2) == 2_500
    b = accrual(150_000, 260_000, tiers, True, accrued_to_date=0)
    assert round(b["sensitivity_forecast_minus_10pct"], 2) == 3_000  # 234k lands in the 2% tier
    print("rebate_accrual: all self-tests passed")
