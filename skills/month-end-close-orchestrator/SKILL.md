---
name: month-end-close-orchestrator
description: Plans, sequences and tracks the month-end or quarter-end close. Use whenever the user mentions month-end, quarter-end, year-end, close calendar, close checklist, close status, 'where are we on close', workday 1-5 (WD1/WD2), or needs to prioritize close tasks, even if they don't say 'close'.
---

# Month-End Close Orchestrator

**Purpose:** Plan, sequence and track the close so the team hits its target day with evidence for every task.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Target close day (e.g. WD5) | Finance calendar, close policy | Any |
| Team and roles (preparer / reviewer) | Org chart, close tool | List |
| Entities and ERP in scope | ERP (SAP, NetSuite, Dynamics, Oracle) | List |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Close checklist / task list (if none, the standard close below is used as the starting point) | Close tool (FloQast, BlackLine), Excel, Asana/Jira/Trello | xlsx, csv, or board export |
| Prior close status and retrospective notes | Close tool, prior month workbook | xlsx/md |
| Holiday calendar and team absences | HR / Outlook / Google Calendar | Any |
| Auditor or board reporting deadlines | Audit plan, board calendar | Any |

### System access
- Read-only access to the close tool or task board (optional) to pull status
- Calendar access (optional) to schedule close meetings, only with user confirmation
- No ERP access needed; the skill tracks work, it doesn't do it

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Every task has an owner, a due workday and an evidence requirement; list tasks missing any of these
- Preparer and reviewer are different people for every task
- Dependencies don't form a loop (A waits for B waits for A)
- Due dates fall on working days and before the target close day

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
**No checklist? Start from the standard close.** Build a draft from this calendar, adapt it to the user's entities and target day, and mark every task 'Proposed' until the user confirms it.

| Day | Typical tasks |
|---|---|
| Pre-close (last 2-3 days of month) | Cutoff reminders to AP, sales, warehouse; recurring JEs staged; open POs and receipts reviewed; payroll and FX rates confirmed; intercompany charges agreed |
| WD1 | Cash and bank entries, payroll, AP accruals, depreciation, prepaid amortization, intercompany postings, inventory movements closed |
| WD2 | Revenue recognition and rebates/trade accruals, remaining accruals, AR/AP/fixed asset/inventory subledger recs, FX revaluation |
| WD3 | Balance sheet reconciliations, intercompany reconciliation and eliminations, preliminary trial balance, preliminary flux |
| WD4 | Tax provision, equity roll-forward, draft financials, detailed flux and commentary, management review |
| WD5 | Final adjustments, hard close and period lock, reporting pack, forecast update, retrospective |

Accelerated 3-day close: WD1 all JEs plus subledger, bank and intercompany recs; WD2 remaining recs, tax, consolidation, draft financials, flux; WD3 final adjustments, lock, pack.

1. Normalize every task into: ID, task, process area, entity, owner, reviewer, due workday, dependency, evidence required, status, completed timestamp, evidence link.
2. Sequence by dependency: cutoff (AP, AR, inventory) -> subledger close -> accruals and adjustments -> reconciliations -> intercompany -> consolidation -> flux review -> reporting pack -> CFO sign-off.
3. Mark the **critical path**: tasks whose delay moves the close date. Show slack for non-critical tasks.
4. Load-balance: flag any person with more than their capacity on a single workday.
5. **Daily status:** compare planned vs. actual completion, list late tasks, at-risk tasks (dependency late), tasks marked done without evidence, and decisions needed.
6. **Track close metrics** month over month: actual close day vs target, number of post-close adjustments, late tasks by area, reconciliations completed on time, open reconciling items older than 60 days, and review notes per workpaper. Trends matter more than one month.
7. **Common bottlenecks to check for:** late vendor invoices driving manual accruals (fix with PO-based accruals), late intercompany agreement (fix with a pre-close IC cutoff), reconciliations started only after close (fix with continuous or weekly recs), review backlog on the controller (fix with tiered review by risk), and manual data pulls (fix with saved ERP reports).
8. **Retrospective** after close: planned vs. actual day per task, top slippages, root cause category (data late, system issue, capacity, review backlog, dependency), one fix per root cause, owner.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Close Calendar:** Task x workday grid with owner, reviewer, status, evidence link
- **Critical Path:** Ordered chain with slack
- **Daily Status:** Done / late / at risk / blocked / decisions, one row per task changed
- **Retrospective:** Planned vs actual, root cause, fix, owner

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- A task is complete only when the evidence link is present and a reviewer has signed off; 'done' without evidence is shown as 'Unverified'
- Never change task owners or deadlines without the user's confirmation
- Do not message team members directly; draft messages for the user to send
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Target close day is at risk
- A reconciliation or review task is skipped to save time
- The same person prepares and reviews a task
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
