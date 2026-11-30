---
name: trade-promotion-accrual
description: Calculates trade promotion accruals (off-invoice, bill-back, scan-downs, lump sums, slotting, co-op, MCBs) by customer and promotion, and reconciles accruals against deductions and claims to true them up. Use whenever the user mentions trade spend, trade promotion, promo accrual, TPM, bill-backs, scan-backs, slotting fees, co-op, accrual for deductions, trade liability, or open promo balances.
---

# Trade Promotion Accrual & True-Up

**Purpose:** Accrue trade spend accurately by customer and promotion, and true it up against claims.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Promotion calendar / agreements (customer, promo ID, type, period, rate, lump sums) | TPM system (e.g. Exceedra, SAP TPM), KAM files | xlsx, pdf |
| Shipments by customer, SKU, date (or scan data for scan-downs) | ERP sales, retailer POS/EDI 852, Nielsen/Circana extracts | xlsx, csv |
| Deductions and claims received, mapped to promotions | AR deduction module, Deduction Investigator output | xlsx |
| Prior trade accrual balance | GL / close folder | xlsx |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Claim lag history by customer | AR history | xlsx |
| Trade budget by customer | FP&A trade budget file | xlsx |
| Off-invoice discounts applied | ERP pricing | xlsx |

### System access
- Read-only TPM, ERP sales and AR exports

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Trade accrual GL balance agrees to prior roll-forward closing
- Shipment totals agree to gross sales in GL
- Every promotion has an agreement reference; list those without
- Off-invoice promotions are not also in the accrual population

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. Accrue by type: per-unit/% (eligible volume x rate; expected volume for running promos), lump sums/slotting/co-op (spread over benefit period), off-invoice (verify already netted).
2. Accounting: consideration payable to a customer reduces revenue (IFRS 15 / ASC 606) unless it pays for a distinct good/service at fair value; flag trade booked as marketing expense.
3. True-up per promotion: accrued vs claimed vs expected remaining claims using claim lag.
4. Aged accruals past claim window: propose release only with KAM confirmation.
5. Compare spend vs trade budget per customer.
6. Pass unmatched or excess deductions to the Deduction Investigator.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Accrual Calc:** Per customer/promo with calculation and source refs
- **True-up:** Accrued, claimed, expected remaining, over/under, action
- **Roll-forward:** Opening, accrued, settled, released, closing
- **Budget vs Actual:** Trade spend vs budget by customer
- **Proposed JE:** Accrual movement

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Don't release accruals just because claims are late; retailers deduct long after promos end
- Releases above materiality need KAM and controller sign-off
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Accrual release above materiality
- Trade spend recorded outside revenue
- Claims exceeding the agreed promotion amount
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
