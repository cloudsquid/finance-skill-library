"""Excess, obsolete, expiry and NRV reserve by item (IAS 2 / ASC 330).

Item dict keys: id, category ("RM"|"WIP"|"FG"), qty, unit_cost, monthly_demand, status ("active"|"discontinued"),
months_no_movement, expired (bool), est_selling_price (FG), cost_to_complete_and_sell (per unit),
recovery_value (per unit, salvage/liquidation), fg_below_cost (bool, RM/WIP only: does the finished
product this feeds sell below cost?).
NRV is tested ITEM BY ITEM (or groups of similar items), never on the total.
Raw materials are written down only if the finished product they feed sells below cost (IAS 2.32).
Run `python3 eo_reserve.py` to self-test.
"""
from __future__ import annotations

DEFAULT_POLICY = {"excess_months": 12, "excess_rate": 0.5, "no_movement_months": 12}


def reserve_item(it: dict, policy: dict = DEFAULT_POLICY) -> dict:
    value = it["qty"] * it["unit_cost"]
    rec = it.get("recovery_value", 0.0)
    if it.get("expired") or it.get("status") == "discontinued" or \
            it.get("months_no_movement", 0) >= policy["no_movement_months"]:
        res = max(value - it["qty"] * rec, 0.0)
        return {"id": it["id"], "value": value, "reserve": res, "reason": "obsolete/expired"}
    excess_qty = max(it["qty"] - policy["excess_months"] * it.get("monthly_demand", 0.0), 0.0)
    excess_res = excess_qty * it["unit_cost"] * policy["excess_rate"]
    nrv_res = 0.0
    if it["category"] == "FG":
        nrv = it["est_selling_price"] - it.get("cost_to_complete_and_sell", 0.0)
        nrv_res = max(it["unit_cost"] - nrv, 0.0) * (it["qty"] - excess_qty)
    elif it.get("fg_below_cost") and it.get("replacement_cost") is not None:
        nrv_res = max(it["unit_cost"] - it["replacement_cost"], 0.0) * (it["qty"] - excess_qty)
    res = excess_res + nrv_res
    reason = " + ".join(r for r, v in (("excess", excess_res), ("NRV", nrv_res)) if v) or "none"
    return {"id": it["id"], "value": value, "reserve": res, "reason": reason}


if __name__ == "__main__":
    fg = {"id": "FG1", "category": "FG", "qty": 100, "unit_cost": 10, "monthly_demand": 5,
          "est_selling_price": 9, "cost_to_complete_and_sell": 1}
    r = reserve_item(fg)
    assert r["reserve"] == 40 * 10 * 0.5 + 2 * 60, r
    rm_ok = {"id": "RM1", "category": "RM", "qty": 100, "unit_cost": 5, "monthly_demand": 20,
             "fg_below_cost": False, "replacement_cost": 3}
    assert reserve_item(rm_ok)["reserve"] == 0  # replacement cost below cost, but FG still profitable
    obs = {"id": "X", "category": "FG", "qty": 10, "unit_cost": 10, "status": "discontinued", "recovery_value": 2}
    assert reserve_item(obs)["reserve"] == 80
    print("eo_reserve: all self-tests passed")
