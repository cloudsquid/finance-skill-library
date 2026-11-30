"""Allocate landed cost pools (freight, insurance, duty, brokerage, handling) to shipment lines.

lines: [{"id", "qty", "value", "weight", "volume"}]; pools: {"freight": (amount, "weight"), "duty": (amount, "value"), ...}
Bases: value | weight | volume | qty. Recoverable import VAT is NOT a landed cost (exclude it).
Run `python3 landed_cost.py` to self-test. Allocations always sum exactly to each pool.
"""
from __future__ import annotations


def allocate(lines: list[dict], pools: dict) -> list[dict]:
    out = [{**l, "landed_extra": 0.0} for l in lines]
    for name, (amount, basis) in pools.items():
        base = sum(l[basis] for l in lines)
        if base == 0:
            raise ValueError(f"basis '{basis}' sums to zero for pool '{name}'")
        running = 0.0
        for i, l in enumerate(out):
            share = round(amount * lines[i][basis] / base, 2) if i < len(out) - 1 else round(amount - running, 2)
            l[name] = share
            l["landed_extra"] += share
            running += share
    for l in out:
        l["landed_total"] = round(l["value"] + l["landed_extra"], 2)
        l["landed_unit_cost"] = round(l["landed_total"] / l["qty"], 4) if l["qty"] else None
    return out


if __name__ == "__main__":
    lines = [{"id": "A", "qty": 100, "value": 1000, "weight": 50, "volume": 1},
             {"id": "B", "qty": 50, "value": 3000, "weight": 150, "volume": 1}]
    res = allocate(lines, {"freight": (400, "weight"), "duty": (200, "value")})
    assert res[0]["freight"] == 100 and res[1]["freight"] == 300
    assert res[0]["duty"] == 50 and res[1]["duty"] == 150
    assert sum(r["landed_total"] for r in res) == 4600
    print("landed_cost: all self-tests passed")
