---
name: three-way-match
description: Performs 2-way and 3-way matching between supplier invoices, purchase orders and goods receipts / delivery notes, and flags price, quantity, tax and terms exceptions. Use whenever the user uploads invoices with POs or receipts, mentions 3-way match, PO matching, invoice approval, AP exceptions, price variance, or 'can we pay this'.
---

# Invoice 3-Way Match

**Purpose:** Stop incorrect supplier invoices before payment by matching them to POs and goods receipts.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Supplier invoices | AP inbox, invoice capture tool, ERP | pdf, image, xml (XRechnung/ZUGFeRD), csv |
| Purchase orders | ERP purchasing module | xlsx, csv, pdf |
| Goods receipts / delivery notes | ERP inventory/WMS, signed delivery notes | xlsx, csv, pdf |
| Tolerances (price, quantity, tax) | AP policy | Numbers |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Vendor master (bank details, terms, tax ID) | ERP | xlsx |
| Contracts / price agreements | Contract repository | pdf |
| Open invoice list (to catch duplicates) | ERP AP | xlsx |

### System access
- Read-only ERP access to POs, receipts and vendor master, or exports
- No access to payment runs or approval workflows

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Every invoice has supplier, invoice number, date, total and currency extracted; low-confidence extractions are flagged for manual check
- Invoice line amounts sum to the invoice total; tax recalculates
- PO and receipt belong to the same supplier as the invoice

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. Extract header and line data from each invoice; record extraction confidence per field.
2. Match invoice lines to PO lines and receipt lines (SKU, then description similarity); record match basis.
3. Checks per line: unit price vs. PO, quantity invoiced vs. received, received vs. ordered, tax rate and amount, freight/surcharges not on PO, payment terms vs. PO/contract.
4. Header checks: duplicate (same supplier + normalized invoice no. or same amount/date), invoice date vs. receipt date, legal invoice requirements (tax ID, VAT details).
5. Bank details vs. vendor master; any difference is a fraud red flag.
6. **Special cases** (apply the rule and note it on the line):
   - Progress billing against one PO: track cumulative invoiced vs. PO total; cumulative can't exceed the PO.
   - One invoice covering several POs: split the invoice by PO and match each part.
   - Services without a goods receipt: use a signed service-completion confirmation as the receipt.
   - Blanket or framework POs: match against the call-off/release, then roll up to the blanket for commitment tracking.
   - Partial deliveries: match what was delivered and carry the open quantity forward.
   - Substitutions (different SKU delivered): accept only with an authorization reference, otherwise hold.
   - Price change during a long-running PO: accept only if the contract has a price-adjustment clause; quote the clause.
   - Foreign currency: convert at the rate the policy prescribes (PO rate or invoice-date rate) and show it.
   - Estimated tax on the PO vs. actual tax on the invoice: reconcile the total; the tax line itself needn't match if prices do.
   - Goods received before the PO existed: process exception requiring retroactive PO approval, even if amounts match.
   - Backlog of unmatched historical invoices: match in bulk and update open PO commitments.
7. Status per invoice: Approve / Approve with note / Hold, with reason.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Invoice Status:** One row per invoice: status, reason, amount at risk
- **Line Match:** Invoice vs PO vs receipt per line with differences
- **Exceptions:** Hold reasons and supplier queries
- **Supplier Queries:** Draft email per held invoice

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Never approve an invoice with changed bank details; require callback verification on a known number
- Approval status is a recommendation; the approver in the workflow decides
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Bank detail mismatch
- Invoice without a PO above the no-PO threshold
- Suspected duplicate already paid
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
