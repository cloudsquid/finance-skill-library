---
name: landed-cost-tariff-review
description: Calculates landed cost by allocating freight, insurance, duties, brokerage and handling to imported inventory, and reviews customs declarations and broker invoices for tariff classification, origin, valuation and duty errors. Use whenever the user mentions landed cost, import duties, tariffs, customs, HS codes, customs broker invoice, duty drawback, anti-dumping duties, Zoll, or inventory cost not including freight and duty.
---

# Landed Cost & Tariff Review

**Purpose:** Capitalize the full landed cost of imports and catch duty and broker errors.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Supplier invoices | AP | pdf |
| Freight, insurance and broker invoices | AP, forwarder portal | pdf |
| Customs declarations (e.g. EU ATLAS / US entry summary 7501) | Customs broker | pdf |
| Shipment details (items, qty, weight, origin, incoterms) | ERP, forwarder | xlsx |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| HS code master and tariff schedule | Trade compliance, customs tariff database | xlsx |
| Preferential origin documents | Suppliers | pdf |
| Broker fee schedule | Broker contract | pdf |
| Standard costs | ERP | xlsx |

### System access
- Read-only ERP purchasing and AP exports; customs documents from broker

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Every shipment has a customs declaration and a supplier invoice
- Declared customs values agree to supplier invoices (adjusted for incoterms)
- Currency and exchange rate on the declaration recorded

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
Landed cost: collect all costs to bring goods to location (price, freight, insurance, duties, non-recoverable taxes, brokerage, handling); allocate on stated basis; capitalize into inventory (IAS 2 / ASC 330), excluding recoverable import VAT; compare to standard and pass differences to variance analysis.
Customs check: HS code plausibility and consistency; customs value per regime (EU generally CIF at border; US generally transaction value excluding international freight); preferential origin used where documented; additional duties (anti-dumping, countervailing, recent tariff measures) by origin and date; broker fees vs schedule; duplicate charges.

**Calculations:** if `scripts/landed_cost.py` is available and code can run, use it to allocate each cost pool on its stated basis (allocations always sum exactly to the pool); otherwise allocate manually and show every step.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Landed Cost:** Per item with allocation and comparison to standard
- **Customs Exceptions:** Potential overpayment or exposure with evidence
- **Broker Check:** Fees vs schedule
- **Questions:** For broker / trade compliance

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Tariff classification is a legal determination; recommend specialist confirmation for material findings
- Potential underpayments are reported, never ignored
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Possible duty underpayment (compliance exposure)
- Systematic HS code inconsistency
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
