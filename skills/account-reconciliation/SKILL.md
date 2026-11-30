---
name: account-reconciliation
description: Reconciles general ledger balances to supporting sources (bank statements, AP/AR subledgers, fixed asset registers, payroll, credit card, loan or vendor statements) and documents the reconciliation. Use whenever the user uploads a bank statement plus GL export, says 'rec', 'reconcile', 'tie out', 'doesn't tie', 'unreconciled difference', or needs a reconciliation workpaper.
---

# Balance Sheet Reconciliation

**Purpose:** Reconcile a GL account to its supporting source and produce a workpaper a reviewer can sign in minutes.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| GL detail and closing balance for the account | ERP GL report / trial balance export | xlsx, csv |
| Source detail and closing balance | Bank statement (MT940, CAMT.053, PDF), subledger report, vendor/lender statement, fixed asset register, payroll report | pdf, csv, xlsx |
| Prior period reconciliation | Close folder / rec tool | xlsx, pdf |
| Materiality / investigation threshold | Reconciliation policy | Number |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Chart of accounts | ERP | xlsx |
| Supporting documents for reconciling items | Document management, email, AP/AR system | pdf |
| Reconciliation policy (frequency, aging limits) | Finance policy | doc |

### System access
- Read-only ERP access or exported reports
- Read-only bank portal access or downloaded statements
- No posting rights; correcting JEs are drafted only

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- GL closing balance agrees to the trial balance
- Source closing balance agrees to the source document footer (e.g. bank closing balance)
- Opening balance equals the prior period's reconciled closing balance
- Both sides cover the same as-of date and currency

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. **Roll-forward:** prior reconciled balance + period activity = current GL balance. Any break here is investigated before matching.
2. **Match** in passes, locking matched items after each pass and recording the rule and score for every pair:
   (a) exact amount + date + reference;
   (b) amount within tolerance (default ±0.5% or a fixed small amount for bank fees, logged as an assumption) + date within ±3 business days + exact reference;
   (c) fuzzy reference: normalize first (uppercase, strip punctuation and noise words such as PAYMENT, TRF, REF, SEPA, INV), then require token-based similarity of at least 85%, plus amount within tolerance;
   (d) one-to-many and many-to-one (batched settlements, split payments), capping combinations at 5 items to avoid false matches.
   Never match across currencies without converting at the transaction-date rate. Fuzzy matches above materiality are proposed for review, not auto-cleared. Keep confirmed counterparty name variants in an alias list so they match exactly next time.
3. **Classify unmatched items** with a code, because the code tells the reviewer who must act:
   - `TIMING`: recorded on one side, will clear (outstanding checks, deposits in transit, items in interface)
   - `ERR-BOOKS`: error in our GL (wrong amount, account, duplicate, wrong sign); we correct it
   - `ERR-SOURCE`: error by the bank, vendor or counterparty; they correct it, we track it
   - `MISSING`: on one side only and not timing (unbooked bank fees, interest, NSF items, unbooked charges)
   - `CUTOFF`: recorded in the wrong period
   - `FX`: rate or rate-date difference (test: local currency amounts agree, functional amounts don't)
   - `WOFF`: below the approved write-off threshold; still booked by JE with approval, never just dropped
   - `UNKNOWN`: cause not yet identified; owner and due date assigned
4. **Age** reconciling items (0-30, 31-60, 61-90, 90+). Items carried over from the prior rec are marked as recurring.
5. **Verify subsequent clearance:** where next-period data is available, confirm timing items actually cleared.
6. **Draft correcting JEs** for errors with support refs.
7. **Account-type checks** (run the ones that apply):
   - **Bank:** deposits in transit older than about 3 business days are investigated (possible check kiting or fictitious receipts); outstanding checks older than about 6 months are reviewed for stale-dating and unclaimed-property (escheatment) rules in the relevant jurisdiction; bank fees and interest are booked every month; returned (NSF) items are re-billed to the customer; issued check numbers are listed in sequence and any gaps (voided, lost or unrecorded checks) are explained with evidence, as missing numbers can indicate theft.
   - **Subledger to GL (AR, AP, inventory, fixed assets):** the subledger must tie exactly. A difference usually means someone posted directly to the GL control account, bypassing the subledger; list those manual entries, as this is a control weakness.
   - **Intercompany:** both sides confirm the same balance; net IC across all entities is zero before elimination.
   - **Schedule-based (prepaids, accruals, deferred revenue, fixed assets):** opening + additions - reductions = closing = GL. Look for fully amortized items still on the schedule, accruals with no basis or older than 2 periods, and assets in the register that can't be located (ghost assets).
   - **Frequency check:** cash and bank daily or monthly; AR, AP, intercompany, prepaids, accruals, deferred revenue and fixed assets monthly; low-activity equity accounts at least quarterly. Flag accounts reconciled less often than this.
8. **Catching up on a backlog:** when several months are unreconciled, reconcile them in chronological order, oldest first, carrying each closing reconciled balance into the next month. Never reconcile only the latest month and plug the gap; differences compound and get harder to trace.
9. **Conclusion:** unexplained difference must be zero or reported as unexplained with amount and next step.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Summary:** Balance per GL -> reconciling items by type -> adjusted balance -> balance per source -> unexplained difference; conclusion
- **Matched:** Pairs with match rule and both source refs
- **Reconciling Items:** Type, age, amount, explanation, owner, expected clearance date, cleared Y/N
- **Proposed JEs:** Correcting entries

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Never plug a difference to zero or to a suspense account
- Timing items older than 60 days are reclassified as Unknown and escalated, not carried forward silently
- Every reconciling item needs a document ref or a named owner
- Flag reconciliations that look complete but aren't: a single 'Other' or 'Miscellaneous' line forcing the rec to zero; source documents dated differently from the GL balance; prior-period items not rolled forward; write-offs with no stated threshold
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Unexplained difference above materiality
- Reconciling items older than 90 days
- Unmatched cash outflows with no supporting document (possible fraud indicator)
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
