---
name: flux-variance-analysis
description: Performs flux analysis (month-over-month, year-over-year, actual vs. budget/forecast) on trial balances, P&L or balance sheet and writes variance commentary. Use whenever the user mentions flux, variance analysis, budget vs actual, BvA, 'explain the swing', analytical review, or needs commentary for a management or board pack.
---

# Flux & Variance Commentary

**Purpose:** Explain material period-over-period and budget variances with quantified, evidence-based drivers.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Trial balance or P&L/BS for current and comparison periods | ERP TB export, consolidation tool | xlsx, csv |
| Budget / forecast by account and period (for BvA) | FP&A tool (Anaplan, Adaptive, Pigment, Excel budget file) | xlsx |
| Thresholds (% and absolute) | Flux policy / controller | Numbers |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| GL transaction detail for flagged accounts | ERP GL report | xlsx, csv |
| Operational drivers: headcount, volumes, prices, production | HRIS, sales/ops reports, BI | xlsx |
| Budget assumptions file | FP&A | xlsx, doc |
| Prior flux commentary | Last month's pack | doc, xlsx |

### System access
- Read-only ERP / BI access or exported reports
- Read-only FP&A model access or exported budget file

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Current and comparison TBs each balance to zero
- TB totals agree to reported P&L/BS
- Account mapping is identical across periods (no new or remapped accounts unexplained)
- Budget is the approved version; record version name and date

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. Compute absolute and % change per account; flag those breaching **both** the amount and the % threshold (avoids noise on small accounts). Use thresholds that fit the comparison, unless the user's policy says otherwise (log as assumptions): actual vs forecast 5%, actual vs budget 10%, actual vs prior year 15%, month over month 20%. A common amount threshold for P&L lines is 0.5-1% of revenue. Prioritize by: largest amount, largest %, unexpected direction, newly off track, and variances growing each period.
2. For each flagged account, pull GL detail and identify the top transactions driving the change (cover at least 80% of the variance).
3. **Decompose drivers:** volume, price/rate, mix, timing (accrual/prepaid shifts), one-off, FX, reclass/error. Quantify each; the parts must add to the total variance. Use the decomposition that fits the line:
   - Revenue and COGS: volume = (actual vol - budget vol) x budget price; price = (actual price - budget price) x actual vol; mix separated when several products or rates are blended (see the Gross Margin Bridge skill for SKU-level detail)
   - People costs: headcount effect = (actual HC - budget HC) x budget average cost; rate effect = (actual average cost - budget average cost) x budget HC; plus hiring timing and attrition
   - Operating expenses: split into headcount-driven, volume-driven (hosting, freight, commissions), discretionary (travel, events, consultants), contractual/fixed (rent, licenses, insurance) and one-time items
4. Cross-check against operational data (e.g. payroll vs. headcount x average cost) and against related accounts (revenue vs. AR, COGS vs. inventory).
5. **Red-flag tests:** accruals not reversed, recurring expenses missing this month, balances with unusual sign, large entries in the last 3 days of the period, entries posted after period end.
6. Give every flagged line an **outlook** (one-off / will continue / improving / deteriorating) and an **action** (none / monitor / investigate / update forecast).
7. Separate explanations into Confirmed (evidence attached) and Proposed (needs owner confirmation); send questions to account owners.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Flux Table:** Account, prior, current, change, %, flag, driver split, explanation status
- **Driver Detail:** Top transactions per flagged account with GL refs
- **Commentary:** One explanation per flagged line in the standard pattern, plus a 5-bullet executive summary
- **Questions:** Open questions per account owner

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Commentary follows the pattern: '[Account] up/down [amount] ([%]) vs [comparison], driven by [driver, amount] and [driver, amount]. [Recurring / one-off]. [Action].' Vague drivers like 'higher activity' are not allowed. Also not allowed: circular explanations ('revenue up due to higher sales'), 'timing' without saying what moved and when it reverses, 'one-off' without naming the item, 'various small items' for a material variance, and naming only the largest driver while ignoring offsetting ones
- Proposed explanations are clearly marked until an owner confirms them
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- A variance can't be explained by transactions (possible misposting)
- Red-flag test hits above materiality
- A variance contradicts what management said in a prior period
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
