"""Gross margin price-volume-mix bridge by SKU (or customer/channel).

Input rows: {"id", "p_units", "p_price", "p_cost", "c_units", "c_price", "c_cost"} (prior P, current C;
price and cost are per unit, net of trade where applicable). Restate current at prior FX rates first.
Run `python3 margin_bridge.py` to self-test. The effects reconcile exactly to the margin change.
"""
from __future__ import annotations


def bridge(rows: list[dict]) -> dict:
    cont = [r for r in rows if r["p_units"] > 0 and r["c_units"] > 0]
    new = [r for r in rows if r["p_units"] == 0 and r["c_units"] > 0]
    disc = [r for r in rows if r["p_units"] > 0 and r["c_units"] == 0]

    pt = sum(r["p_units"] for r in cont)
    ct = sum(r["c_units"] for r in cont)
    pm = {r["id"]: r["p_price"] - r["p_cost"] for r in cont}
    p_avg = sum(r["p_units"] * pm[r["id"]] for r in cont) / pt if pt else 0.0

    volume = (ct - pt) * p_avg
    mix = sum((r["c_units"] - ct * r["p_units"] / pt) * pm[r["id"]] for r in cont)
    price = sum((r["c_price"] - r["p_price"]) * r["c_units"] for r in cont)
    cost = -sum((r["c_cost"] - r["p_cost"]) * r["c_units"] for r in cont)
    new_eff = sum(r["c_units"] * (r["c_price"] - r["c_cost"]) for r in new)
    disc_eff = -sum(r["p_units"] * (r["p_price"] - r["p_cost"]) for r in disc)

    prior = sum(r["p_units"] * (r["p_price"] - r["p_cost"]) for r in rows)
    current = sum(r["c_units"] * (r["c_price"] - r["c_cost"]) for r in rows)
    effects = {"volume": volume, "mix": mix, "price": price, "cost": cost,
               "new_items": new_eff, "discontinued_items": disc_eff}
    residual = current - prior - sum(effects.values())
    return {"prior_margin": prior, "current_margin": current, **effects, "residual": round(residual, 6)}


if __name__ == "__main__":
    rows = [
        {"id": "A", "p_units": 100, "p_price": 10, "p_cost": 6, "c_units": 120, "c_price": 10.5, "c_cost": 6.2},
        {"id": "B", "p_units": 100, "p_price": 8, "p_cost": 6, "c_units": 80, "c_price": 8, "c_cost": 6.5},
        {"id": "N", "p_units": 0, "p_price": 0, "p_cost": 0, "c_units": 10, "c_price": 12, "c_cost": 7},
        {"id": "D", "p_units": 5, "p_price": 9, "p_cost": 8, "c_units": 0, "c_price": 0, "c_cost": 0},
    ]
    b = bridge(rows)
    assert b["residual"] == 0, b
    assert round(b["volume"], 6) == 0 and round(b["mix"], 6) == 40.0
    assert b["price"] == 60.0 and round(b["cost"], 6) == -64.0
    print("margin_bridge: all self-tests passed", {k: round(v, 2) for k, v in b.items()})
