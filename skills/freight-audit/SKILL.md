---
name: freight-audit
description: Audits freight and logistics invoices against carrier rate cards, contracts and shipment data, catching overcharges, invalid accessorials, duplicate billing and wrong fuel surcharges. Use whenever the user mentions freight invoices, carrier bills, logistics costs, accessorials, fuel surcharge, detention, freight audit or 3PL invoices.
---

# Freight Invoice Audit

**Purpose:** Audit carrier invoices against contracted rates and shipment data before payment.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Carrier invoices | Carrier portals, EDI 210, AP | pdf, csv, edi |
| Rate cards / contracts and fuel surcharge tables | Logistics / procurement | xlsx, pdf |
| Shipment data | TMS (Blue Yonder, Descartes, Transporeon), WMS, ERP | xlsx, csv |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Proof of delivery and delivery times | Carrier portal, TMS | pdf, csv |
| Accessorial approvals | Logistics team | email |

### System access
- Read-only TMS and ERP exports

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Every invoice line links to a shipment ID; list unlinked lines
- Rate cards are the versions valid on ship dates
- Fuel index values available for each ship date

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. Rate check: lane + weight/class + service level vs rate card.
2. Fuel surcharge vs. index table for ship date.
3. Accessorials allowed by contract and supported by evidence.
4. Duplicate billing: same PRO/tracking no. twice or across carriers.
5. Weight/dimension adjustments vs shipped data.
6. Service failures on guaranteed services -> refund claims.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Exceptions:** Invoice, shipment, check, billed, expected, overcharge
- **Summary:** Overcharge by carrier and charge type
- **Claims:** Draft claim per carrier

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Short-pay recommendations respect contract claim procedures and deadlines
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Carrier with overcharge rate above 5% of billed spend
- Accessorials without any approval trail
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
