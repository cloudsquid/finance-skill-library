"""Standard cost variance calculations (IAS 2 / ASC 330 aware).

Use: import the functions, or run `python3 manufacturing_variances.py` to self-test.
Sign convention: positive = unfavorable (actual cost above standard), negative = favorable.
"""
from __future__ import annotations


def ppv(actual_price: float, standard_price: float, qty_purchased: float) -> float:
    """Purchase price variance at receipt (or pass consumed qty if the company books PPV at consumption)."""
    return (actual_price - standard_price) * qty_purchased


def material_usage(actual_qty_used: float, standard_qty_for_output: float, standard_price: float) -> float:
    return (actual_qty_used - standard_qty_for_output) * standard_price


def labor_rate(actual_rate: float, standard_rate: float, actual_hours: float) -> float:
    return (actual_rate - standard_rate) * actual_hours


def labor_efficiency(actual_hours: float, standard_hours_for_output: float, standard_rate: float) -> float:
    return (actual_hours - standard_hours_for_output) * standard_rate


def fixed_overhead(budgeted_fixed_oh: float, actual_fixed_oh: float, normal_capacity_units: float,
                   actual_output_units: float) -> dict:
    """Fixed overhead absorption at NORMAL capacity (IAS 2.13).

    Rate = budgeted fixed OH / normal capacity. If actual output is abnormally high, the rate is
    reduced so units are not carried above cost: rate = budgeted / max(normal, actual output).
    Unabsorbed overhead (low output) is expensed in the period, never added to unit cost.
    """
    rate = budgeted_fixed_oh / max(normal_capacity_units, actual_output_units)
    absorbed = rate * actual_output_units
    return {
        "absorption_rate": rate,
        "absorbed": absorbed,
        "spending_variance": actual_fixed_oh - budgeted_fixed_oh,
        "volume_variance_unabsorbed": budgeted_fixed_oh - absorbed,  # expense immediately if positive
    }


def prorate_variance(variance: float, std_cost_in_ending_inventory: float, std_cost_in_cogs: float) -> dict:
    """Split a material (non-abnormal) variance between inventory and COGS by standard cost weight,
    so inventory approximates actual cost when standards drift."""
    total = std_cost_in_ending_inventory + std_cost_in_cogs
    if total == 0:
        raise ValueError("no standard cost base to prorate over")
    to_inv = variance * std_cost_in_ending_inventory / total
    return {"to_inventory": to_inv, "to_cogs": variance - to_inv}


def reconcile(total_actual_cost: float, standard_cost_of_output: float, variances: dict) -> float:
    """Returns the unexplained residual; it should be ~0."""
    return round(total_actual_cost - standard_cost_of_output - sum(variances.values()), 2)


if __name__ == "__main__":
    assert ppv(10.5, 10.0, 1000) == 500.0
    assert material_usage(1050, 1000, 10.0) == 500.0
    assert labor_rate(31, 30, 100) == 100.0
    assert labor_efficiency(100, 90, 30) == 300.0
    low = fixed_overhead(100_000, 104_000, normal_capacity_units=10_000, actual_output_units=8_000)
    assert low["absorption_rate"] == 10.0 and low["volume_variance_unabsorbed"] == 20_000
    high = fixed_overhead(100_000, 100_000, 10_000, 12_500)
    assert high["absorption_rate"] == 8.0 and high["volume_variance_unabsorbed"] == 0
    p = prorate_variance(10_000, 25_000, 75_000)
    assert p == {"to_inventory": 2500.0, "to_cogs": 7500.0}
    print("manufacturing_variances: all self-tests passed")
