---
name: rebate-accruals
description: Calculates tiered and volume-based customer rebate accruals and tracks supplier rebates receivable, including tier forecasting, true-ups and unclaimed rebates. Use whenever the user mentions rebates, volume rebates, tiered rebates, growth incentives, rebate accrual, supplier rebates, vendor rebates receivable, retro discounts, Jahresboni or year-end bonus agreements with customers or suppliers.
---

# Customer & Supplier Rebate Accruals

**Purpose:** Accrue customer rebates at the expected tier and make sure supplier rebates are claimed and collected.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Rebate agreements (party, period, tiers, rates, eligibility, retro vs incremental) | Contract repository, sales/procurement | pdf, xlsx |
| YTD sales or purchase volumes per agreement | ERP sales / purchasing | xlsx |
| Forecast to period end | FP&A forecast / S&OP | xlsx |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Prior accrual calculation | Close folder | xlsx |
| Claims submitted and payments received (supplier rebates) | AP/AR, email | xlsx |
| Forecast assumptions file | FP&A | xlsx |

### System access
- Read-only ERP sales/purchasing and FP&A exports

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- YTD volumes agree to ERP sales/purchases for the eligible products
- Agreement periods and eligible SKUs mapped correctly
- Forecast version recorded

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
Customer rebates: (1) forecast full-period volume and expected tier; (2) retro tiers accrue on all YTD volume at expected rate; (3) rebates are variable consideration reducing revenue, apply the constraint; (4) monthly true-up with catch-up impact.
Supplier rebates: (1) track YTD purchases vs thresholds; (2) recognize receivable when probable and estimable; (3) rebates on inventory purchases reduce inventory cost and flow to COGS as sold (IAS 2 / ASC 705-20); (4) flag earned-but-unclaimed and claimed-but-unpaid.
Sensitivity: accrual if volume lands one tier lower/higher.

**Calculations:** if `scripts/rebate_accrual.py` is available and code can run, use it for tier logic (retroactive or incremental), the expected-tier accrual, the true-up and the ±10% forecast sensitivity; otherwise apply the same logic manually and show every step.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Customer Rebates:** Agreement, YTD, forecast, expected tier, rate, accrual, prior, true-up
- **Supplier Rebates:** Earned, claimed, received, outstanding, next claim date
- **Sensitivity:** Accrual at adjacent tiers
- **Proposed JEs:** Accrual and receivable entries

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Forecast assumptions always stated and logged
- Supplier rebate income is not booked as other income when it relates to inventory
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Tier change swings the accrual above materiality
- Supplier rebates unclaimed close to claim deadline
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
