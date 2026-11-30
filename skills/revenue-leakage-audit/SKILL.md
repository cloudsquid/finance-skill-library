---
name: revenue-leakage-audit
description: "Audits billing against contracts, price lists and orders to find revenue leakage: wrong prices, missed price increases, unbilled shipments or services, unapplied surcharges, excess discounts and rebates paid in error. Use whenever the user mentions revenue leakage, billing errors, pricing audit, contract compliance, unbilled revenue, margin leakage or rebate audits."
---

# Revenue & Pricing Leakage Audit

**Purpose:** Find revenue you earned but didn't bill: wrong prices, missed increases, unbilled deliveries, excess discounts.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Invoice line export | ERP billing/SD module | xlsx, csv |
| Contracts and price lists with effective dates | Contract repository, ERP pricing conditions | pdf, xlsx |
| Shipment / delivery / service records | ERP, WMS, TMS, service system | xlsx, csv |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Rebate and discount agreements | Sales / KAM | pdf, xlsx |
| Credit notes issued | ERP | xlsx |
| Price increase communications | Sales | pdf, email |

### System access
- Read-only ERP sales and pricing access or exports

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Invoice line total agrees to revenue in the GL for the period
- Shipment population is complete for the period
- Price lists cover all SKUs invoiced; list SKUs without a price

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
Run each test and quantify:
1. Invoiced price vs. contract/list price valid on the order date.
2. Contractual price increases not applied from their effective date.
3. Discounts above approved levels or after expiry.
4. Delivered but not invoiced (shipments without an invoice).
5. Allowed surcharges (freight, fuel, minimum order, expedite) not billed.
6. Rebates or credits issued above contract terms or on ineligible volume.
For each finding: recoverable (contract allows rebilling) or prevent-only, annualized impact.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Findings:** Test, customer, document refs, expected, actual, leakage, recoverable
- **Summary:** Leakage by test and customer, annualized
- **Controls:** Fix per test
- **Rebill Drafts:** Customer communication where recoverable

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Leakage figures are estimates until confirmed with sales/contract owners
- Never recommend rebilling where the contract doesn't allow it
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Systematic pricing errors affecting many customers
- Discounts approved outside authority limits
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
