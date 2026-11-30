---
name: sop-process-documenter
description: Writes and updates finance standard operating procedures (SOPs) and process narratives, including controls, edge cases and approval thresholds, from interviews, screen notes or existing documents. Use whenever the user mentions SOP, process documentation, desk procedure, process narrative, control description, onboarding a new team member, or 'write down how we do X'.
---

# Finance SOP Documenter

**Purpose:** Capture how a finance process really runs, including controls and edge cases, in an auditable SOP.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Process name, trigger and end state | Process owner | Text |
| Interview notes, recordings or walkthrough | Process owner | Text, transcript |
| Systems, reports and files used | Process owner | List |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Existing SOPs or narratives | Shared drive | doc |
| Risk and control matrix | Internal control / audit | xlsx |
| Approval matrix / delegation of authority | Finance policy | doc |

### System access
- Read-only access to existing documentation; meeting transcript tool (optional)

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Each step has an actor, system and output
- Every control named in the RCM appears in the SOP
- Approval thresholds agree to the delegation of authority

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. Ask edge-case questions: missing PO, foreign currency, partial delivery, approver absent, system down, month-end cutoff.
2. Write steps: no., actor, action, system, input, output, timing.
3. Mark key controls: what is checked, by whom, frequency, evidence retained, where stored.
4. Add thresholds and escalation paths.
5. List exceptions and their handling.
6. Highlight gaps: steps without a control, controls without evidence, single points of failure.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **SOP:** Purpose, scope, roles, systems, steps, controls, exceptions, revision history
- **Control Table:** Control, risk, owner, frequency, evidence
- **Gaps:** Missing controls and recommendations

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Document the process as it actually runs; mark differences from policy as gaps instead of writing the policy version
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- A key control has no evidence
- Steps where one person can initiate and approve
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
