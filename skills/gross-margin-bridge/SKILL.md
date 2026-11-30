---
name: gross-margin-bridge
description: Builds price-volume-mix (PVM) bridges for revenue and gross margin across SKUs, customers, channels or regions, separating price, volume, mix, cost, trade spend and FX effects. Use whenever the user mentions margin bridge, PVM, price volume mix, why did gross margin change, margin walk, SKU profitability, channel mix, or margin vs. budget or prior year.
---

# Gross Margin Bridge (Price, Volume, Mix)

**Purpose:** Explain gross margin movement by price, volume, mix, cost, trade and FX with a bridge that adds up exactly.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Units, net revenue and COGS by SKU for both periods (or actual vs budget) | ERP sales/COGS, BI, consolidation | xlsx, csv |
| Trade spend by customer/SKU (if not netted) | Trade accrual output, TPM | xlsx |
| Budget file (for actual vs budget) | FP&A | xlsx |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| FX rates for both periods | Treasury | xlsx |
| Customer and channel mapping | CRM, ERP customer master | xlsx |
| New and discontinued SKU list | Product management | xlsx |

### System access
- Read-only ERP/BI sales and margin exports and FP&A budget file

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Revenue and COGS totals agree to the P&L for both periods
- SKU keys match across periods; list SKUs only in one period
- Same COGS basis (standard vs actual) in both periods

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
Method (state it): volume = (C units - P units) x P average margin/unit; mix = sum of (C units_i - C total x P share_i) x P margin/unit_i; price = sum of (C price_i - P price_i) x C units_i; cost = sum of (C cost_i - P cost_i) x C units_i (negative when cost rises); FX separated by restating current at prior rates.
Workflow: (1) isolate new/discontinued SKUs, returns, one-offs; (2) total bridge with exact reconciliation and residual shown; (3) drill into top 10 contributors per effect; (4) repeat by channel/customer; (5) commentary with actions (pricing, mix steering, cost recovery).

**Calculations:** if `scripts/margin_bridge.py` is available and code can run, use it; it treats new and discontinued items as separate effects and reconciles exactly to the margin change. Otherwise apply the same formulas manually and show every step.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Bridge:** Waterfall from prior to current margin
- **Contributors:** Top 10 SKUs/customers per effect
- **By Channel:** Bridge per channel/customer
- **Commentary:** 5-line summary for the management pack

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Effects must add to total change; residuals shown, never hidden
- Method stated so results can be reproduced
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Price effect negative on core SKUs (possible pricing leakage)
- Mix effect driven by data errors such as SKU remapping
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
