---
name: duplicate-payment-detector
description: Audits AP invoice and payment history for duplicate and likely-duplicate payments, missed credits and overpayments. Use whenever the user uploads an AP ledger, vendor payment history or invoice register, or mentions duplicate payments, AP audit, recovery audit, overpayment, paid twice, or cleaning up the vendor master.
---

# Duplicate Payment Detector

**Purpose:** Find exact and hidden duplicate invoices and payments, and quantify what can be recovered.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| AP invoice register with payment details | ERP AP reports | xlsx, csv |
| Payment history (bank/payment run files) | ERP / bank | xlsx, csv |
| Look-back period | User (default 24 months) | Dates |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Vendor master | ERP | xlsx |
| Credit notes and debit memos | ERP AP | xlsx |
| Vendor statements | Suppliers | pdf |
| Card and expense payments to vendors | Card provider, expense tool | csv |

### System access
- Read-only ERP AP and vendor master access or exports

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Invoice register total agrees to AP control account movements for the period
- Payment history total agrees to bank outflows to vendors
- Vendor IDs are consistent between invoice and payment data
- Record how many rows lack an invoice number (these can't be tested by number)

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
Run every test and record which test flagged each item:
1. Exact: same vendor + invoice no. + amount.
2. Normalized invoice no. (strip spaces, dashes, leading zeros, prefixes; O/0 and I/1 swaps).
3. Same vendor + same amount + invoice dates within 7 days, different invoice no.
4. Same invoice no. + amount across different vendor IDs.
5. Same invoice paid through two channels (ERP payment and card, or two currencies).
6. Credit notes issued but never offset or refunded.
7. Duplicate vendors: similar names, same tax ID, bank account or address.
8. Invoice number out of sequence for a vendor (much lower than numbers already paid, or reused), which can signal an altered or recycled invoice number.
Scope and sensitivity:
- Default look-back is 24 months of invoices and payments; use the user's period if given and log it as an assumption.
- Scan inactive and blocked vendor records too, and read voided and reversed payments (report them separately), because duplicates often hide behind a vendor record that has since been deactivated.
- Ask for the sensitivity before running and print it on the output: **Strict** (report High, Medium and Low), **Standard** (High and Medium, default) or **Narrow** (High only). A 'nothing found' result only means something together with the sensitivity used.
- Show the similarity score next to every fuzzy name or number match so the reviewer can judge it.
Then for each candidate pull both documents, rate confidence High / Medium / Low, and exclude legitimate patterns (recurring rent, instalments) with the reason recorded.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Findings:** Sorted with unpaid duplicates first (they can still be stopped at no cost), then paid ones by amount. Test, sensitivity, similarity score, confidence, vendor, documents, amounts, payment dates and refs, recoverable amount
- **Excluded:** Candidates ruled out and why
- **Duplicate Vendors:** Groups of likely duplicate vendor records
- **Recovery Letters:** Draft per High-confidence finding
- **Controls:** Preventive fix per pattern

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Findings are 'potential duplicates' until confirmed against both source documents
- Recovery letters are drafts; the user sends them
- Totals reported separately by confidence level; never summed into one headline without the split
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Duplicate vendors sharing bank accounts with employees or other vendors
- Repeated duplicates with the same approver (control failure)
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
