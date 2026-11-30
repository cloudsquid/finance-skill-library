---
name: financial-statements
description: Prepares the income statement, balance sheet, cash flow statement (indirect method) and equity roll-forward from the trial balance, and runs articulation checks so the statements tie to each other and to the TB. Use whenever the user mentions financial statements, P&L, balance sheet, cash flow statement, Bilanz, GuV, Kapitalflussrechnung, equity roll-forward, tie-out, or 'prepare the accounts'.
---

# Financial Statements & Articulation Checks

**Purpose:** Turn a closed trial balance into a set of statements that articulate: every number ties to the TB and the statements tie to each other.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Closed trial balance, current and comparative period | ERP | xlsx, csv |
| Account mapping to statement lines | Chart of accounts / reporting mapping | xlsx |
| Accounting framework and presentation format | Policy (IFRS, HGB § 266/275, US GAAP) | Text |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Fixed asset, debt and equity roll-forwards | Subledgers, treasury, legal | xlsx |
| Non-cash items (depreciation, impairments, provisions, FX) | Close workpapers | xlsx |
| Prior year audited statements | Audit folder | pdf |
| Dividends, capital increases, other equity movements | Board minutes, legal | pdf |

### System access
- Read-only access to the trial balance or exports
- No posting rights

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Trial balance debits equal credits for both periods
- Every TB account is mapped to exactly one statement line; unmapped accounts are listed
- Comparative period agrees to last year's published or audited figures

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. **Map** TB accounts to statement lines; show the mapping table with account, amount and line.
2. **Income statement** (nature or function of expense, as the framework and policy require; HGB § 275 cost-of-sales or total-cost format).
3. **Balance sheet** with current/non-current split (IFRS) or HGB § 266 layout.
4. **Equity roll-forward:** opening equity + profit - dividends +/- other comprehensive income +/- capital movements = closing equity.
5. **Cash flow (indirect):** profit, non-cash adjustments, working capital changes from balance sheet movements, investing and financing flows from the roll-forwards; separate non-cash investing/financing items (for example assets acquired by lease).
6. **Articulation checks** (show each result, all must pass):
   - Assets = liabilities + equity
   - Net profit in the income statement = profit in the equity roll-forward
   - Closing equity in the roll-forward = equity on the balance sheet
   - Opening cash + net cash flow + FX effect on cash = closing cash on the balance sheet
   - Every statement total ties back to the TB through the mapping
   - Fixed asset roll-forward ties to PP&E and to depreciation in the P&L and cash flow
   - Comparative figures agree to prior period statements
7. **Analytical review:** key ratios and line movements vs. prior period; feed material swings to the Flux skill.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Mapping:** TB account to statement line
- **Statements:** IS, BS, CF, equity roll-forward with comparatives
- **Articulation Checks:** Each check with result and difference
- **Cash Flow Workings:** Working capital and non-cash bridges
- **Analytical Review:** Movements and ratios

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Never force a check to pass with a balancing figure; a failed articulation check is reported with the difference
- Presentation choices (format, classification) are logged as assumptions
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Any articulation check fails
- Unmapped accounts with material balances
- Comparatives do not agree to prior published figures
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
