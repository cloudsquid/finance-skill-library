---
name: intercompany-reconciliation
description: Reconciles intercompany receivables/payables, revenues/costs and loans between entities, identifies mismatches, and prepares elimination entries. Use whenever the user mentions intercompany, IC, related-party balances, eliminations, consolidation differences, or entity-to-entity mismatches.
---

# Intercompany Reconciliation

**Purpose:** Match intercompany balances and transactions across entities and produce clean eliminations.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| IC balances or detail by entity and counterparty | ERP per entity, consolidation tool (OneStream, Tagetik, LucaNet, HFM) | xlsx, csv |
| FX rates (closing and average) with source | Group treasury / consolidation tool | xlsx |
| IC agreements (markups, management fees, loans) | Legal / tax / transfer pricing docs | pdf |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| IC invoice detail | ERP AR/AP by entity | xlsx |
| Prior period IC rec | Close folder | xlsx |
| Group IC policy (who books, cutoff dates) | Group accounting manual | doc |

### System access
- Read-only access to each entity's ERP or exports
- Read-only consolidation tool access (optional)

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Each entity's IC balance agrees to its TB
- Counterparty codes map to real entities in the group structure
- Same FX rate table used for both sides
- Same cutoff date across entities

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. Build the entity-pair matrix: A's receivable from B vs. B's payable to A, and A's IC revenue vs. B's IC cost.
2. Translate to group currency at the same rate on both sides before comparing; isolate FX differences separately.
3. Match at transaction level where detail exists (invoice number, amount, date).
4. Classify each difference: timing (booked by one side only), FX, amount error, wrong counterparty code, missing markup/fee, disputed.
5. Assign the correcting entry to the entity responsible per the group policy.
6. Prepare elimination entries; check eliminations net to zero except agreed FX differences.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **IC Matrix:** Entity-pair balances, differences, status
- **Differences:** Cause, entity responsible, correcting entry
- **Eliminations:** Elimination journal with check total

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Never force an elimination to net zero by booking the difference to one entity without a documented cause
- Transfer pricing and tax questions are flagged, not decided
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Unexplained IC difference above materiality
- IC balances aged over 90 days (may need settlement or tax review)
- Counterparty that disputes a balance
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
