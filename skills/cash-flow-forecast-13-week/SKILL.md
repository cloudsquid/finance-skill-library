---
name: cash-flow-forecast-13-week
description: Builds and rolls forward a direct-method 13-week cash flow forecast from opening bank balances, AR, AP, payroll, tax, debt service and capex, with variance-to-actual tracking and liquidity headroom against credit lines and covenants. Use whenever the user mentions 13-week cash flow, cash forecast, liquidity planning, Liquiditätsplanung, cash runway, treasury forecast, headroom or covenant liquidity.
---

# 13-Week Cash Flow Forecast

**Purpose:** Show the weekly cash position for the next 13 weeks, where the low point is, and how accurate last week's forecast was.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Opening bank balances by account and currency | Bank portals, treasury | xlsx, csv |
| Open AR with due dates and customer payment behaviour | ERP AR aging | xlsx |
| Open AP with due dates and payment run calendar | ERP AP aging, payment runs | xlsx |
| Payroll, tax and social security payment calendar | Payroll provider, tax calendar | xlsx |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Debt service and credit facility terms (limits, covenants) | Treasury, loan agreements | pdf, xlsx |
| Capex and other committed payments | Capex plan, contracts | xlsx |
| Last forecast and actual bank movements | Prior forecast workbook, bank statements | xlsx |
| Sales forecast for not-yet-invoiced receipts | Sales / FP&A | xlsx |

### System access
- Read-only bank and ERP access or exports
- No payment execution

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Opening balances agree to bank statements on the same date
- AR and AP totals agree to the GL control accounts
- Every receipt and payment line has a week and a source

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. **Receipts:** open AR by expected payment week using each customer's actual days-to-pay (not just terms), less expected deductions and disputes; add forecast receipts from not-yet-invoiced sales separately and label them as forecast.
2. **Payments:** AP by payment-run week, payroll and social security, taxes (VAT, wage tax, income tax prepayments), rent and leases, debt service, capex and other committed items.
3. **Weekly table:** opening cash + receipts - payments = closing cash, by entity and currency, then group total.
4. **Headroom:** closing cash + undrawn facilities - minimum cash buffer; flag weeks where headroom falls below the threshold or a covenant (minimum liquidity) is at risk.
5. **Variance to actual:** compare last week's forecast to actual bank movements by line; explain large variances and record forecast accuracy (actual / forecast) per category over time.
6. **Roll forward:** drop the past week, add week 13, update assumptions.
7. **Scenarios:** downside case (for example top customers pay 2 weeks late, a deduction spike) and the levers available (payment timing, facility draw).

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **13-Week Forecast:** Weekly receipts, payments, closing cash, headroom
- **Receipts Detail:** Customer, invoice, expected week, basis
- **Payments Detail:** Vendor or category, week, basis
- **Variance to Actual:** Last forecast vs actual, explanations, accuracy %
- **Scenarios:** Downside case and levers

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Forecast receipts from sales not yet invoiced are always shown separately from invoiced receivables
- Recommendations on payment timing never breach agreed terms without the user deciding
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Projected cash or headroom below the minimum buffer in any week
- A covenant is at risk within the 13 weeks
- Forecast accuracy below 80% two weeks running
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
