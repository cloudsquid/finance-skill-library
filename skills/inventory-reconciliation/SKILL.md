---
name: inventory-reconciliation
description: Reconciles the perpetual inventory subledger to the general ledger and to physical or cycle counts, including goods in transit, consignment and 3PL/warehouse stock, and proposes adjustments. Use whenever the user mentions inventory reconciliation, stock count, cycle count, physical inventory, count variance, inventory doesn't tie to GL, shrinkage, 3PL stock statement or inventory valuation report vs. balance sheet.
---

# Inventory Reconciliation & Count Variances

**Purpose:** Tie perpetual inventory to the GL and to physical counts, and explain every material gap.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Inventory valuation report by item, location, lot (qty, unit cost, value) | ERP (SAP MB5L/MB52, NetSuite, D365), WMS | xlsx, csv |
| GL balances for inventory accounts (RM, WIP, FG, in transit, reserves) | ERP TB | xlsx |
| Count results (physical or cycle count) | WMS, count sheets | xlsx, pdf |
| Materiality / item-level investigation threshold | Controller | Number |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| 3PL / warehouse stock statements | 3PL portal | xlsx, pdf |
| Receipts and shipments around count date | ERP/WMS movement report | xlsx |
| Inventory movement report for the period | ERP | xlsx |
| Prior count results | Close folder | xlsx |

### System access
- Read-only ERP inventory and GL reports
- Read-only WMS / 3PL portal exports
- No access to post inventory adjustments

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Valuation report total equals sum of item lines
- Valuation report date equals count date / period end
- Units of measure consistent between book and count
- All locations in the valuation report were counted (or listed as not counted)

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. **Count status first.** Ask when the last full physical count or cycle count was and how often counts happen. If there hasn't been a recent count, say so in the conclusion: subledger-to-GL agreement alone proves little when the subledger itself hasn't been tested against the warehouse.
2. **Inventory components:** raw materials, WIP, finished goods, in transit, consignment-out (yours, held at a customer or 3PL; include it) and consignment-in (a supplier's or customer's stock on your premises; exclude it from your inventory), and the reserve as a contra account.
3. **Subledger to GL** by account; explain differences (manual JEs to inventory accounts, reserves only in GL, in-transit timing, unposted revaluations, account determination errors).
4. **Book to physical** per item/location: book qty, count qty, difference, value at standard. Rank by absolute value.
5. **Investigate before adjusting:** cutoff (receipts/shipments around count), UoM errors, wrong location, unbackflushed consumption, unrecorded scrap, double counts. Request recounts for large items.
6. **Third-party stock:** reconcile 3PL and consignment statements; claimable shrink beyond contract allowance.
7. Classify adjustments: cutoff correction, true variance (shrink/write-off JE), master data fix.
8. Trend variance % by location and category vs prior counts, and calculate shrinkage (confirmed shortages x unit cost) as a % of average inventory against prior periods.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Subledger to GL:** By account with explained differences
- **Count Variances:** Item, location, book, count, diff, value, root cause, action, source refs
- **3PL Rec:** Statement vs book per item
- **Proposed JEs:** Shrink/write-off and correction entries

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Don't adjust book to count until variances above threshold are investigated
- Recounts by someone other than the original counter
- Gains and losses shown gross, not netted
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Net variance above materiality
- Same location showing losses three counts in a row
- Count not witnessed for a material location
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
