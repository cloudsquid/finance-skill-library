---
name: audit-pbc-prep
description: Organizes audit prepared-by-client (PBC) requests, maps them to owners and evidence, drafts lead schedules and responses to auditor questions, and pre-tests for likely findings. Use whenever the user mentions audit, auditors, PBC list, request list, lead schedule, sample selection, walkthrough, SOX, internal controls testing or audit findings.
---

# Audit & PBC Prep

**Purpose:** Turn the auditor's request list into a complete, tied-out evidence pack and anticipate findings.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| PBC / request list | Auditor portal or email | xlsx, pdf |
| Trial balance current and prior year (audited) | ERP, prior year audited financials | xlsx, pdf |
| Owners per area | Finance team | List |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Prior year management letter and findings | Auditor | pdf |
| Prior year PBC list and what was provided | Audit folder, auditor portal | xlsx, pdf |
| Legal counsel list and open litigation summary | Legal | Any |
| Reconciliations and supporting schedules | Close folder | xlsx |
| Contracts, board minutes, policies | Legal / company secretary | pdf |

### System access
- Read-only access to the close folder and ERP reports
- No direct access to the auditor portal needed; files are prepared for upload

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Every lead schedule ties to the TB
- Populations provided to auditors are complete (row counts and totals tie to GL)
- Documents are for the right period and legible

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. Parse requests into a tracker: ID, area, description, owner, auditor due date, **internal due date (3-5 business days before the auditor's)**, status, file name, auditor comment.
2. **Compare to last year's PBC list:** flag new requests, removed requests and requests whose scope changed; for recurring items, start from last year's version and update it.
3. Map each request to evidence location and the person who can produce it.
4. Build lead schedules: account, PY audited, CY, change, % change, TB tie, explanation for large changes.
5. **Self-review** every item before release: ties to TB, full population, correct period, labelled, no unrelated confidential data.
6. Draft responses to auditor queries: factual, concise, with evidence references.
7. **Letters near fieldwork close:** prepare the list of legal counsel for confirmation letters and draft the management representation letter from the auditor's template, checking each representation against the evidence already provided; anything that can't be supported is raised with the controller before signing.
8. Risk scan: unreconciled accounts, manual JEs near period end, missing approvals, prior year findings not remediated.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **PBC Tracker:** Request, owner, due, status, file, self-review result
- **Lead Schedules:** Per area with TB tie
- **Responses:** Draft answers with evidence refs
- **Risk List:** Likely findings and remediation before fieldwork
- **PY Comparison:** New, removed and changed requests vs last year
- **Letters:** Legal letter list and draft representation letter with evidence refs

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Never alter, recreate or backdate evidence; missing evidence is reported as missing
- Draft responses don't speculate; unknowns are stated as unknown
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Prior year finding not remediated
- Population that can't be tied to the GL
- Anything that may require disclosure
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
