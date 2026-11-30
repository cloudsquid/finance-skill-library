---
name: management-reporting-pack
description: "Builds the monthly management/board reporting pack: KPI summary, P&L, balance sheet and cash flow highlights, cash runway, and narrative. Use whenever the user mentions management accounts, monthly reporting, board pack, investor update, CFO report, KPI dashboard or 'summarize the month'."
---

# Management Reporting Pack

**Purpose:** Turn closed numbers into an accurate, consistent CFO or board pack with clear commentary.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Closed P&L, balance sheet and cash flow: current, prior month, prior year | ERP / consolidation tool | xlsx |
| Budget and latest forecast | FP&A tool or budget file | xlsx |
| KPI definitions | Finance KPI dictionary | doc, xlsx |
| Audience and template | CFO / board pack template | pptx, docx, xlsx |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Flux commentary already prepared | Flux skill output | xlsx |
| Operational KPIs (orders, volumes, headcount, OTIF) | BI, ops reports | xlsx |
| Cash forecast | Treasury | xlsx |
| Prior month's pack | Shared drive | pptx/pdf |

### System access
- Read-only access to reporting/BI tools or exported files

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Statements are from the final closed version (record version/date)
- Balance sheet balances; cash flow closing cash equals BS cash
- P&L net income equals BS retained earnings movement (after dividends/adjustments)
- Budget version is the approved one

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. Compute KPIs strictly per the company's definitions; show the formula next to each KPI.
2. Draft the one-page summary: headline result vs. budget and prior year, 3 positives, 3 concerns, outlook and decisions needed.
3. Add commentary per statement using the flux pattern; quantify every claim.
4. Cash: opening -> operating -> investing -> financing -> closing; runway or headroom vs. facilities.
5. **Consistency checks:** every number quoted in narrative matches the tables; tables foot and cross-foot; same rounding throughout.
6. Label actuals, forecasts and estimates explicitly.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Executive Summary:** One page
- **Statements:** P&L, BS, CF with variance columns and commentary
- **KPIs:** Value, prior, budget, trend, formula
- **Tie-out:** Every narrative number with its table reference

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Never present forecast or estimate figures as actuals
- No narrative claim without a number and source
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Results deviate materially from the latest forecast communicated to the board
- A KPI definition was changed vs. prior pack
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
