---
name: journal-entry-review
description: Tests the population of journal entries for a period, especially manual and top-side entries, using risk criteria such as timing, user, amount pattern, account combination and description, and samples high-risk entries for support. Use whenever the user mentions journal entry testing, JE testing, manual journal review, management override, ISA 240 / AS 2401 journal testing, Buchungsjournal-Prüfung or reviewing entries before close.
---

# Journal Entry Testing

**Purpose:** Find the journal entries that could hide errors or management override, and check that each has support and approval.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Full journal entry population for the period (header and lines) | ERP GL journal report | xlsx, csv |
| Trial balance for completeness check | ERP | xlsx |
| User list with roles and posting rights | ERP security, IT | xlsx |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Approval matrix | Finance Context Profile or policy | doc |
| Period close calendar (to define late postings) | Close tool | xlsx |
| Lists of expected recurring and automated entries | ERP job schedule | xlsx |

### System access
- Read-only access to the journal and user tables or exports
- No posting rights

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Completeness: opening TB + journal activity = closing TB for every account
- Each entry balances (debits = credits) and has a user, posting date, effective date and source
- Manual vs. system-generated entries can be told apart; if not, flag it as a limitation

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. **Profile the population:** count and value by source (manual, system, interface), user, account and day.
2. **Risk tests** (record each test and the entries it flags):
   - Posted after period end, at weekends or holidays, or outside working hours
   - Round amounts and amounts just below approval thresholds
   - Unusual account combinations (for example revenue debited against cash, expenses credited to equity) and entries to seldom-used accounts
   - Entries by users who don't normally post, by senior management, or by users who also approved them
   - Blank, vague or unusual descriptions ('adjustment', 'per CFO', 'correction')
   - Top-side and consolidation entries; reversals of entries from the prior period; entries reversed shortly after period end
   - Large entries to revenue, reserves, provisions and accruals near period end
3. **Score and select:** rank entries by number and weight of risk flags; select all high-scoring entries plus a sample of the rest, stating the method.
4. **Test selected entries:** support exists and agrees, business rationale is clear, approval is by an authorized person other than the preparer, correct period.
5. **Conclude** per entry (Supported / Supported with note / Not supported) and on the population.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Population Profile:** Counts and values by source, user, account, day
- **Risk Tests:** Each test, criteria, entries flagged
- **Selection:** Scored list, selection method
- **Testing:** Selected entries, evidence, conclusion

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Flags are risk indicators, not conclusions; an entry is only an exception after the support has been checked
- Respect data protection when listing users; show user IDs and roles, not personal details beyond what review needs
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Entries without support or approval above materiality
- Evidence of override of controls or entries posted by the approver
- Completeness check fails (journal does not tie to the TB)
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
