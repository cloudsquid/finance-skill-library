---
name: bom-master-data-audit
description: "Audits bills of materials, routings and item master data in the ERP for errors that distort costs, pricing and inventory: unit of measure conversions, outdated standard costs, scrap factors, missing components, inactive items, duplicate items and pricing conditions. Use whenever the user mentions BOM, bill of materials, item master, material master, master data quality, routing, unit of measure, standard cost wrong, or uploads an ERP master data export."
---

# BOM & Item Master Data Audit

**Purpose:** Find master data errors that silently distort cost, inventory value and pricing.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Item/material master export (status, UoMs, conversions, standard cost, last PO price, family) | ERP | xlsx, csv |
| BOM export (parent, component, qty per, UoM, scrap %, effectivity) | ERP PLM/manufacturing | xlsx, csv |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| Routings | ERP | xlsx |
| Actual consumption and yields | Production orders, MES | xlsx |
| Customer price lists / pricing conditions | ERP SD | xlsx |
| GTIN/EAN master | GS1 data, PIM | xlsx |

### System access
- Read-only ERP master data exports
- No master data change rights; fixes go through the MDM approval process

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Export includes all active plants/org units in scope
- Row counts agree to ERP totals
- Cost data is from the current costing version

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
Checks: (1) UoM conversions missing/inconsistent/implausible; (2) zero or missing standard cost, cost deviating >X% from last PO price, costs not updated 12+ months; (3) BOMs with inactive/blocked components, missing components vs family peers, qty-per outliers, scrap factors vs actual yield, expired effectivity; (4) duplicate items (description, supplier part no., GTIN); (5) routings missing operations or times far from actuals; (6) sellable items without price or priced below standard cost.
For each issue estimate financial impact where possible (e.g. cost error x annual volume).

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Findings:** Check, item/BOM, issue, impact estimate, fix, owner
- **By Severity:** Summary counts and impact
- **Top Issues:** Top 20 by impact with evidence

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Recommend, never change, master data
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Items sold below standard cost
- UoM errors on high-volume items
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
