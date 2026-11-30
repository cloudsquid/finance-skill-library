---
name: fixed-assets-capex
description: "Maintains the fixed asset roll-forward and reconciles it to the GL: additions, disposals, transfers, depreciation, construction in progress (CIP/Anlagen im Bau), capitalize-vs-expense decisions, useful lives and impairment indicators. Use whenever the user mentions fixed assets, asset register, Anlagenbuchhaltung, capex, capitalization, CIP, AuC, depreciation, disposals, asset roll-forward or impairment."
---

# Fixed Assets & Capex

**Purpose:** Keep the asset register, the GL and the capex projects in agreement, with every capitalization decision supported.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Fixed asset register (opening, additions, disposals, depreciation, closing) | ERP asset accounting (SAP FI-AA, NetSuite, Dynamics) | xlsx, csv |
| GL balances for asset, accumulated depreciation, CIP and depreciation accounts | ERP trial balance | xlsx |
| Capitalization policy (threshold, useful lives, methods) | Accounting policy manual | doc |
| Additions support (invoices, capex approvals) for the period | AP, capex approval workflow | pdf, xlsx |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Capex budget and project list | Controlling, project system | xlsx |
| Disposal and scrapping records | Plant, asset management | xlsx, pdf |
| Lease contracts (for right-of-use assets) | Contract repository | pdf |
| Prior year physical asset verification | Audit folder | xlsx |

### System access
- Read-only access to the asset subledger or exports
- No posting rights; asset changes and JEs are drafted only

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Register opening balance equals prior period closing balance by asset class
- Register closing balances (cost, accumulated depreciation, net book value) tie to the GL by account
- Every asset has class, location, in-service date, useful life and method
- Depreciation for the period recalculates from cost, life and method within rounding

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. **Roll-forward by asset class:** opening cost + additions - disposals +/- transfers = closing cost; opening accumulated depreciation + charge - disposals = closing; tie each to the GL.
2. **Additions:** test each addition above threshold against the capitalization policy (asset vs. expense, threshold, directly attributable costs only; no training, general admin or abnormal waste). Flag repairs that only maintain an asset (expense) and items below threshold that were capitalized.
3. **CIP / assets under construction:** list open projects with spend to date, budget and expected completion. Projects in service but still in CIP are reclassified and start depreciating from the in-service date; CIP balances without spend for 6+ months are reviewed for write-off.
4. **Depreciation:** recalculate the charge per asset (start date, method, life, residual value); flag fully depreciated assets still in use (useful life too short) and assets depreciating past their life.
5. **Disposals:** proceeds vs. net book value, gain/loss calculated, asset removed from register and GL at both cost and accumulated depreciation.
6. **Impairment indicators:** idle assets, closed lines or plants, damaged assets, assets tied to discontinued products; list them for an impairment assessment (IAS 36 / ASC 360).
7. **Framework notes:** state the framework; under HGB, low-value assets (GWG) and the statutory pool rules may apply for tax; under IFRS, component depreciation for significant parts.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Roll-forward:** Opening to closing by class, tied to GL
- **Additions Test:** Each addition, policy check, conclusion
- **CIP:** Open projects, age, budget vs actual, reclass proposals
- **Depreciation Recalc:** Per asset, differences
- **Disposals:** Proceeds, NBV, gain/loss
- **Proposed JEs:** Reclasses, depreciation corrections, disposals

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Capitalization follows the stated policy; where judgment is needed, both treatments and their effect are shown
- Never change useful lives or methods without the user confirming the policy change
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Register and GL differ by more than materiality
- Assets in service still in CIP above materiality
- Impairment indicators on material assets
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
