---
name: eo-inventory-reserve
description: Calculates excess and obsolete (E&O) inventory reserves and net realizable value write-downs using inventory aging, months of supply versus demand, shelf life and expiry, and discontinued items. Use whenever the user mentions E&O, obsolescence, slow-moving inventory, inventory reserve, write-down, NRV, lower of cost or net realizable value, expired or short-dated stock, or discontinued SKUs.
---

# Excess, Obsolete & Expiry Reserve

**Purpose:** Size the excess, obsolete and expiry reserve from evidence, with a sensitivity and a clear roll-forward.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Inventory by item/lot: qty, cost, receipt/production date, expiry date | ERP, WMS (batch management) | xlsx |
| Demand: last 12 months usage/sales and forward forecast | ERP, demand planning / S&OP tool | xlsx |
| Item status (active, discontinued, phase-out) | Item master, product management | xlsx |
| Reserve policy | Accounting policy (or proposed by the skill) | doc |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Customer minimum remaining shelf life requirements | Retailer agreements | pdf |
| Expected selling prices and costs to sell (NRV) | Sales, price lists, liquidation offers | xlsx |
| Prior reserve calculation | Close folder | xlsx |
| Scrap and disposal records | WMS / quality | xlsx |

### System access
- Read-only ERP inventory, sales history and planning exports

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Inventory total agrees to GL inventory before reserve
- Forecast is the latest approved S&OP version (record version)
- Every lot has an expiry date where batch-managed; list those missing

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. Obsolete: discontinued, no demand 12+ months, expired -> reserve up to 100% less realistic recovery value.
2. Excess: qty above the policy months of forward demand -> reserve excess at policy rate.
3. Shelf life: lots below customer minimum remaining shelf life -> value at secondary channel/liquidation price.
4. NRV test **item by item** (or by groups of similar items), never on the inventory total: selling price less costs to complete and sell below cost -> write down to NRV. Raw materials and components are written down only if the finished products they go into will sell below cost (IAS 2.32); replacement cost can then be used as the measure of NRV.
5. Sensitivity: reserve under the forecast vs. under trailing 12-month actual demand, and with ±10% demand.
6. Reversals: under IFRS, a write-down is reversed when NRV recovers (limited to the original write-down); under US GAAP (ASC 330) a write-down creates a new cost basis and is not reversed. State the framework used.
7. Roll-forward: opening, additions, utilization (scrap/sale), releases (with reason), closing; compare to prior.

**Calculations:** if `scripts/eo_reserve.py` is available and code can run, use it for the item-level excess, obsolete and NRV reserve; otherwise apply the same rules manually and show every step.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Reserve Calc:** Item/lot, reason, qty, cost, reserve %, reserve, source refs
- **Roll-forward:** Opening to closing with reasons
- **Sensitivity:** Reserve under alternative demand assumptions
- **Decisions:** Items for management: scrap, donate, liquidate
- **Proposed JE:** Reserve movement entry

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- State the framework: US GAAP write-downs are not reversed; IFRS write-downs can reverse if NRV recovers
- Reserve releases without physical disposal, sale or documented demand recovery are flagged
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Reserve movement above materiality
- Forecast that is materially above recent actuals (reserve may be understated)
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
