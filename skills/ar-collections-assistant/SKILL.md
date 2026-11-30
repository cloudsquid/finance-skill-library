---
name: ar-collections-assistant
description: Analyzes AR aging, prioritizes collections, drafts dunning emails by stage, and estimates bad-debt reserve. Use whenever the user mentions AR aging, overdue invoices, collections, dunning, DSO, past due customers, credit hold, or bad debt / expected credit loss.
---

# AR Aging & Collections

**Purpose:** Prioritize collections by risk, draft the right message per stage and calculate the bad-debt reserve.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| AR aging report | ERP AR | xlsx, csv |
| Customer contact details and notes | CRM (Salesforce, HubSpot), ERP | xlsx |
| Reserve / ECL policy | Accounting policy | doc |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Payment history per customer | ERP | xlsx |
| Disputes and promises to pay | AR log, CRM | xlsx |
| Credit limits and insurance | Credit insurer, ERP | xlsx |

### System access
- Read-only ERP and CRM access or exports
- Email access (optional) only to draft, never to send

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Aging total agrees to AR control account
- Aging buckets recomputed from due dates (don't trust the report's buckets blindly)
- Disputed items are flagged separately

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. Recompute aging, DSO and % overdue; compare to prior month.
2. Risk-rank customers: overdue amount x days past due x payment behaviour trend.
3. **Clean up before chasing.** Build a cleanup queue first: unapplied cash and open credit notes that would reduce or clear a balance, duplicate or incorrect invoices, invoices already under dispute, and missing or bounced contacts. Nothing in the cleanup queue gets a dunning message.
4. Separate disputes (route to resolution) from unpaid undisputed balances (collections). Track promises to pay with date and amount; a broken promise moves the customer up one stage.
5. Assign a stage per customer and draft messages: reminder -> firm reminder -> escalation call -> credit hold recommendation -> final notice.
6. Reserve: apply the policy matrix (default buckets logged as assumptions if none given), add specific reserves for known risks, compare to prior reserve and propose the JE.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Priority List:** Top customers, exposure, stage, talking points
- **Drafts:** Message per customer and stage
- **Reserve:** Bucket matrix, specific reserves, movement, JE
- **Cleanup Queue:** Unapplied cash, credits, duplicates, disputes, bad contacts, with owner
- **Approvals Needed:** Sensitive actions (credit hold, service stop, payment plan, write-off, legal referral) listed for a named approver

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Messages are drafts; only the user sends them
- No threats of actions the company hasn't approved (legal, credit hold)
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Customer insolvency signals
- Large customer jumping two aging buckets in one month
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
