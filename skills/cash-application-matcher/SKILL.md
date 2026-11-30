---
name: cash-application-matcher
description: Matches bank receipts and remittance advices to open AR invoices, handles partial payments, short pays, overpayments and multi-invoice payments, and reduces unapplied cash. Use whenever the user mentions cash application, cash apps, remittance, unapplied cash, payment matching, lockbox, or uploads a bank file plus an open AR list.
---

# Cash Application Matcher

**Purpose:** Apply customer receipts to the right invoices and turn every residual into a tracked deduction or credit.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Bank receipts | Bank statement (CAMT.053/MT940/BAI2), bank portal export | csv, xml, pdf |
| Open AR invoice list | ERP AR | xlsx, csv |
| Remittance advices | AR inbox, customer portals, EDI 820 | pdf, email, csv |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Customer master (payer relationships, parent companies) | ERP | xlsx |
| Payment terms and discount terms | ERP / contracts | xlsx |
| Lockbox files | Bank | csv |

### System access
- Read-only bank portal and ERP AR access or exports
- No posting rights; output is an application proposal for import or manual posting

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Receipts total equals bank credits for the day/period
- Open AR total equals AR control account
- No receipt is already applied in the ERP (check against applied cash report)

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
Match in passes and record the rule used:
1. Invoice number in bank reference or remittance.
2. Exact amount to one open invoice of the identified customer.
3. Amount equals a combination of that customer's open invoices (oldest first; limit combinations and state the limit).
4. Amount equals invoice less allowed early-payment discount.
5. Payer fuzzy-matched to customer (parent, factor, related entity).
Matching rules of thumb: normalize payer names and references before comparing (uppercase, strip punctuation and noise words such as PAYMENT, TRF, SEPA, REF); treat a payer-name similarity of at least 85% as a candidate, not a match, unless the amount also fits; cap invoice combinations at 5 per receipt; keep confirmed payer-to-customer pairs in an alias list so they match exactly next time; and sample about 25 auto-applied matches per month (raise thresholds if more than 2 are wrong).
Then handle residuals: short pay -> deduction record with reason code if given; overpayment -> unapplied credit and possible duplicate payment flag; no match -> top 3 candidates with confidence.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Applications:** Receipt ref, customer, invoices, amounts applied, residual, rule, confidence
- **Deductions Created:** For the Deduction Investigator
- **Unapplied:** Receipt, best candidates, next action
- **Import File:** ERP-ready application file

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Low-confidence matches are proposed, never auto-applied
- Unearned discounts taken by customers are treated as short pays, not accepted
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Unidentified receipts above materiality older than 5 days
- Payments from parties that are not known customers
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
