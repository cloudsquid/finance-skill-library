---
name: sales-order-validation
description: Validates incoming customer purchase orders and sales orders against contracts, price lists, active promotions, units of measure and case packs, minimum order quantities, payment terms, incoterms, ship-to data and credit limits before order entry or confirmation. Use whenever the user mentions order entry, customer PO, sales order check, order validation, pricing mismatch on order, EDI 850 exceptions, order intake or order confirmation.
---

# Sales Order Validation

**Purpose:** Catch price, quantity and terms mismatches on incoming orders before they turn into deductions.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Customer POs | Email, EDI 850, customer portals | pdf, edi, csv |
| Price lists / contracts and active promotions | ERP pricing, TPM | xlsx |
| Item master (case pack, UoM, MOQ, status) | ERP | xlsx |
| Customer master (terms, ship-to, credit limit) | ERP | xlsx |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Open AR per customer | ERP | xlsx |
| Lead times / ATP | ERP / planning | xlsx |
| Customer item cross-reference | ERP / EDI mapping | xlsx |

### System access
- Read-only ERP access or exports
- No order entry or confirmation rights

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- PO parsed with header and all lines; low-confidence fields flagged
- Price list version valid on order/ship date
- Customer exists and ship-to is valid

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
Per line: item mapping and status; PO price vs contract/list/promo price; quantity in case/pallet multiples and MOQ; requested date vs lead time.
Header: payment terms, incoterms, ship-to vs master; duplicate PO number; credit check (order value + open AR vs limit, credit hold).
Status per order: Clean / Needs correction / Hold.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Order Status:** Order, status, reason, value at risk
- **Line Exceptions:** Line, check, PO value, expected, impact
- **Messages:** Draft to customer or sales rep

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Never change the customer's price silently; mismatches are confirmed with the customer or sales
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Price mismatch above threshold on a key account
- Order from customer on credit hold
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
