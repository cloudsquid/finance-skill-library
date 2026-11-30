---
name: manufacturing-variance-analysis
description: "Calculates and explains standard cost variances in a manufacturing environment: purchase price variance (PPV), material usage, labor rate and efficiency, overhead spending and absorption/volume, yield and scrap, and production order variances. Use whenever the user mentions PPV, standard cost, manufacturing variances, absorption, under/over-absorbed overhead, yield loss, scrap, production order variance, plant P&L or cost of goods sold not matching standard."
---

# Standard Cost & Manufacturing Variances

**Purpose:** Calculate and explain standard cost variances so plant and group finance know why COGS moved.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Standard cost per item by component (material, labor, overhead) | ERP costing (cost estimates, item cost records) | xlsx |
| BOMs and routings | ERP PP/manufacturing | xlsx |
| Actual receipts (qty, price), production output, consumption, labor hours | ERP purchasing, production orders, MES | xlsx, csv |
| Actual and budgeted overhead and budgeted volume | ERP cost centers, budget file | xlsx |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Production order variance report | ERP (e.g. SAP KKS2/KKBC) | xlsx |
| Supplier price changes and FX rates | Procurement, treasury | xlsx |
| Downtime / OEE data | MES | xlsx |
| Variance capitalization policy | Accounting policy | doc |

### System access
- Read-only ERP costing, production and cost center reports
- Read-only MES / BI exports (optional)

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Total variances in GL equal actual production cost minus standard cost of output
- Standard cost version used is the one active in the period
- Output and consumption quantities from the same production orders
- Sign convention stated (e.g. positive = unfavorable)

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
Calculate and state the formula for each:
- PPV = (actual price - standard price) x actual qty purchased (or at consumption, per company policy)
- Material usage = (actual qty - standard qty for actual output) x standard price
- Labor rate = (actual rate - standard rate) x actual hours; efficiency = (actual hours - standard hours for output) x standard rate
- Overhead spending = actual - budgeted; volume/absorption = budgeted fixed overhead - fixed overhead absorbed. The absorption rate is budgeted fixed overhead divided by **normal capacity**, not actual output (IAS 2.13): low production leaves overhead unabsorbed, which is expensed in the period and never added to unit cost; abnormally high production lowers the rate so inventory isn't carried above cost
- Yield/scrap: normal (in standard) vs abnormal
Then: (1) reconcile variances to total; (2) analyze by plant, product family, month; (3) drivers (supplier prices, FX, expedites, substitutions, run lengths, downtime, low volume); (4) flag standards that are wrong (same direction 3+ months); (5) accounting check: abnormal waste and unabsorbed fixed overhead are expensed (IAS 2 / ASC 330), significant variances may need partial capitalization into inventory: when standards have drifted from actual cost, prorate the material (non-abnormal) variances between ending inventory and COGS by their standard cost weight so inventory approximates actual cost. State the normal capacity used and its source.

**Calculations:** if `scripts/manufacturing_variances.py` is available and code can run, use it for the variances, the normal-capacity absorption and the proration; otherwise apply the same formulas manually and show every step.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Waterfall:** Standard COGS -> each variance -> actual COGS
- **By Plant/Family:** Variance table with commentary
- **Standards Review:** Items whose standard should change, proposed new value
- **Capitalization:** Variance split between inventory and P&L if applicable

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Variances must reconcile to total; any residual is shown and explained
- Standard changes are recommendations for cost accounting, never applied directly
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Unabsorbed overhead above materiality (impacts inventory valuation)
- Variances that indicate a systematic BOM or routing error
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
