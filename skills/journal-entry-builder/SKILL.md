---
name: journal-entry-builder
description: "Drafts journal entries with full support: accruals, prepaid amortization, deferred revenue releases, reclassifications, allocations, reversals and corrections. Use whenever the user says JE, journal entry, book an entry, accrue, accrual, prepaid, amortize, reclass, allocate, true-up, reverse, or describes a transaction and asks how to record it."
---

# Journal Entry & Accrual Builder

**Purpose:** Draft fully supported journal entries that a reviewer can approve without follow-up questions.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Description of the business event, entity, period | User | Text |
| Supporting evidence | Invoice, contract, PO, receipt, payroll report, schedule, email approval | pdf, xlsx |
| Chart of accounts and cost centers | ERP | xlsx |
| ERP journal import template (if importing) | ERP | csv/xlsx |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Accounting policy for the area (accruals, capitalization, prepaids) | Policy manual | doc |
| FX rates and source | Treasury, ECB, ERP rate table | xlsx |
| Prior period entries of the same type | ERP JE report | xlsx |
| Last period's accruals and the invoices that later arrived for them | ERP accrual report, AP invoice register | xlsx |
| Payroll calendar, pay periods and vacation balances | Payroll provider, HR system | xlsx |
| Contract terminations or changes affecting prepaids | Contract repository, legal, procurement | pdf |

### System access
- No ERP write access needed; output is an import-ready file the user uploads
- Read-only ERP access (optional) to check account validity and prior entries

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Accounts and cost centers exist and are open for posting in the chart of accounts
- The posting period is open
- Evidence amount, date and counterparty agree to the description
- FX rate date matches the transaction date or period-end policy

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. State the accounting treatment and its basis in one sentence, citing the policy or standard where relevant.
2. Calculate the amount with full working: quantities, rates, days, proration, FX rate and source.
3. Build the entry lines; check debits = credits and that each line has account, cost center and memo.
4. Set the reversal flag (auto-reverse next period Y/N) and reversal date.
5. For recurring items (prepaids, deferred revenue, depreciation of a single asset), build the full schedule to end of term and tie the period amount to it.
6. Run risk checks and list any that apply: round amount, posted after period end, to cash or revenue accounts, no third-party evidence, preparer is also approver, unusual account combination.
7. **Area-specific rules:**
   - **Accrual back-test:** before booking this period's accruals, compare last period's accruals to the invoices that actually arrived (by vendor and accrual type). Report accuracy (actual / accrued), list over- and under-accruals above threshold, release or top up the difference, and adjust the estimation method where the same accrual is wrong in the same direction two periods running.
   - **Payroll accruals:** when a pay period crosses period end, accrue wages for the business days worked inside the period divided by business days in the pay period (state the calendar used), plus employer social security and benefits on top. Bonus accruals follow the plan (target x expected achievement x time elapsed).
   - **Unused vacation:** accrue earned but untaken vacation where law or policy requires it (in Germany, for example, a provision for untaken vacation days at year end is common practice). Value days at salary plus employer costs; log the basis as an assumption.
   - **Prepaids:** small prepayments below the policy threshold are expensed immediately instead of scheduled (threshold from the profile or logged as an assumption). If a contract is cancelled or ends early, expense the remaining prepaid balance in the period of termination unless a refund is due, in which case reclassify it to a receivable.
8. **Reviewer checklist** (show the result of each): debits = credits; correct and still-open period; accounts exist and fit the transaction; math recalculated; FX rate and rate date match policy; cost center/project coding correct; consistent with prior periods and policy; reversal set correctly (accruals reverse); support complete and referenced; not a duplicate of an existing entry; recurring accrual still valid for current circumstances (not stale); capitalize-vs-expense judgment correct; intercompany entries have a matching counterparty entry and elimination.
9. **Approval route:** propose the approver using the company's matrix. If none is given, use this default and log it as an assumption: standard recurring entries by the accounting manager; manual entries below 50k by the accounting manager, 50k-250k by the controller, above 250k by the CFO; top-side, consolidation and out-of-period entries always by the controller or above.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **JE:** Entry lines with support refs and reversal flag
- **Calculation:** Working with every input referenced
- **Schedule:** Amortization/recognition schedule where recurring
- **Import File:** ERP-ready csv in the company's template

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Every line has a support reference; entries without third-party evidence are marked 'Management estimate' and need explicit approval
- Never suggest posting to a suspense account to make an entry balance
- Risk-check results are always shown, even if none apply
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Entry to revenue, cash or equity
- Entry above materiality without third-party evidence
- Entry would change a period already reported or audited
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
