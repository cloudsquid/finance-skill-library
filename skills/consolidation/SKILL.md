---
name: consolidation
description: "Prepares group consolidation from entity trial balances: currency translation with CTA proof, intercompany eliminations (balances, revenue/cost, dividends, investment/equity), elimination of unrealized profit in inventory, non-controlling interests (NCI) and a consolidated trial balance that ties. Use whenever the user mentions consolidation, Konsolidierung, group accounts, Konzernabschluss, eliminations, unrealized profit, Zwischengewinneliminierung, CTA, translation reserve, NCI or minority interest."
---

# Consolidation & Eliminations

**Purpose:** Produce a consolidated trial balance where every elimination is supported and the translation and minority calculations prove.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Entity trial balances in local currency | ERP per entity, consolidation tool | xlsx |
| Group structure: ownership %, acquisition dates, functional currencies | Legal / group reporting | List |
| FX rates: closing, average, historical equity rates | Treasury, ECB, group policy | xlsx |
| Intercompany balances and transactions (reconciled) | Intercompany Reconciliation skill output | xlsx |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Intercompany inventory at period end with seller margin | Supply chain, cost accounting | xlsx |
| Investment and equity at acquisition, goodwill | Group reporting, purchase price allocation | xlsx |
| Prior period consolidation workpaper | Consolidation folder | xlsx |
| Dividends paid within the group | Treasury, board minutes | xlsx |

### System access
- Read-only access to entity TBs or the consolidation tool
- No posting rights

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Each entity TB balances and agrees to its local close
- Intercompany differences above threshold are resolved or explained before eliminating (run the Intercompany Reconciliation skill first)
- Ownership percentages and FX rates are confirmed and dated

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. **Translate** each foreign entity (IAS 21 / ASC 830): assets and liabilities at closing rate, P&L at average rate (or transaction rate), equity at historical rates. The difference goes to the currency translation reserve (CTA).
2. **CTA proof:** recompute CTA independently as (opening net assets x (closing rate - opening rate)) + (profit x (closing rate - average rate)) +/- other equity movements at their rates; it must agree to the CTA from the translated TB.
3. **Eliminate intercompany:** receivables/payables, loans and interest, revenue/cost of sales, management fees, dividends (against income in the parent), and investment against subsidiary equity at acquisition (goodwill and NCI on acquisition per the policy).
4. **Unrealized profit in inventory:** for intercompany inventory still held at period end, eliminate seller's margin x quantity on hand (Zwischengewinneliminierung); reverse last period's elimination as goods are sold; consider deferred tax on the elimination.
5. **NCI:** NCI share of subsidiary profit and of net assets (including its share of CTA and of unrealized profit where the subsidiary is the seller).
6. **Consolidated TB:** entity columns, translation, each elimination as its own numbered column, consolidated total. Totals must balance after every step.
7. **Checks:** consolidated equity roll-forward ties (profit attributable to owners + NCI, CTA movement, dividends to NCI); eliminations net to zero; no intercompany account left with a balance.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Translation:** Per entity at closing/average/historical rates
- **CTA Proof:** Independent recalculation vs translated balance
- **Eliminations:** Numbered entries with support and amounts
- **Unrealized Profit:** IC inventory, margin, elimination and reversal
- **NCI:** Share of profit and net assets
- **Consolidated TB:** Entity to group columns, balanced

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Eliminate only reconciled intercompany amounts; unresolved differences are shown separately, not buried in an elimination
- State the framework (IFRS 10, HGB §§ 300-307, US GAAP) and the consolidation method for each entity
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- CTA proof does not agree
- Intercompany differences above materiality remain
- Eliminations do not net to zero
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
