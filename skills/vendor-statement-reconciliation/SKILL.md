---
name: vendor-statement-reconciliation
description: Reconciles supplier statements of account to the AP subledger for a vendor, identifying missing invoices, unrecorded credits, payments not received by the vendor, and disputed items. Use whenever the user has a vendor statement, supplier SOA, or mentions 'vendor says we owe', supplier balance confirmation, or AP vendor rec.
---

# Vendor Statement Reconciliation

**Purpose:** Tie supplier statements to the AP ledger and recover missing credits and unapplied cash.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Vendor statement of account | Supplier email/portal | pdf, xlsx |
| AP ledger detail for the vendor | ERP AP | xlsx, csv |
| Payments around cutoff | ERP / bank | xlsx |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| POs and goods receipts for missing invoices | ERP | xlsx |
| Dispute log | AP team | xlsx |

### System access
- Read-only ERP AP access or exports

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Statement and ledger as-of dates match (or the gap is bridged)
- Same currency on both sides
- Opening balances reconcile to prior statement rec

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. Align both sides to the same date; bridge payments in transit.
2. Match by normalized invoice number, then by amount + date.
3. Classify differences: on statement only (missing invoice / disputed), in ledger only (payment in transit / misapplied / cancelled invoice), credits on statement not booked (owed to us), amount differences on same invoice (price/tax dispute).
4. Highlight vendor-side credits and unapplied cash as recoverable.
5. For missing invoices, check whether goods were received (GR/IR) to determine if a liability exists.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Reconciliation:** Our balance -> adjustments -> vendor balance
- **Differences:** Item, category, amount, action, owner
- **Vendor Email:** Draft request for corrections and copies

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Missing vendor invoices are recorded as accruals only if goods/services were received; never book them blind
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Vendor claims a balance we can't support above materiality
- Credits older than 12 months (risk of expiry)
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
