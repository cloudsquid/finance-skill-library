---
name: co-packer-reconciliation
description: "Reconciles co-packer, co-manufacturer and toll manufacturer activity: conversion fee invoices vs. contract rates, materials supplied vs. consumed vs. on hand, yield and scrap vs. allowances, and extra charges. Use whenever the user mentions co-packer, co-man, contract manufacturer, toll manufacturing, conversion fees, consigned materials at a supplier, Lohnfertigung, or reconciling third-party production."
---

# Co-Packer & Contract Manufacturer Reconciliation

**Purpose:** Reconcile co-packer invoices, materials and yields to the contract and quantify chargebacks.

**Before starting, read `references/finance-workpaper-standards.md` in this skill folder.** It defines the audit trail, workpaper layout, depth of analysis and guardrails that apply to every output of this skill. This file adds what is specific to this task.

## 1. Inputs

### Required
| Input | Typical source / system | Format |
|---|---|---|
| Co-packer contract (model, fees, yield/scrap allowances, minimum runs, storage fees) | Procurement / legal | pdf |
| Co-packer invoices and production reports | AP, co-packer portal/email | pdf, xlsx |
| Materials shipped to co-packer | ERP stock transfers / subcontracting orders | xlsx |
| Co-packer inventory report | Co-packer | xlsx, pdf |

### Helpful (improves depth and confidence)
| Input | Typical source / system | Format |
|---|---|---|
| BOMs for co-packed SKUs | ERP | xlsx |
| Goods receipts of finished goods | ERP/WMS | xlsx |
| Quality holds/rejections | Quality system | xlsx |

### System access
- Read-only ERP purchasing, subcontracting and inventory exports

If a required input is missing, ask for it before starting. Do not estimate or invent it. If the user wants to proceed anyway, record the gap in the Assumptions tab and lower the confidence of affected findings.

If a Finance Context Profile (`finance-context-profile.md`) is available, take the entity, currency, chart of accounts, materiality and thresholds, approval matrix and reviewer from it, and ask only for what is missing or specific to this period. Otherwise confirm with the user: entity, period / as-of date, currency, materiality and thresholds, and who will review the workpaper.

## 2. Validate the data first
Record every input in the Source Register, then run these checks in addition to the standard validation:
- Production report output agrees to finished goods receipts
- Opening co-packer stock agrees to prior reconciliation
- Contract version valid for the period

If a check fails, stop and report the problem with the evidence before continuing.

## 3. Analysis
1. Invoice check: units x contract rate vs invoiced; output invoiced vs received; surcharges/minimum runs per contract.
2. Materials per material: opening + shipped - (good output x BOM qty) - allowed scrap = expected closing; compare to reported closing.
3. Yield: actual vs theoretical output; shortfall beyond allowance -> chargeback.
4. Confirm consigned materials are on our books and included in counts.

## 4. Output
Deliver the standard workpaper (Summary, Exceptions, Assumptions, Source Register, Review & Sign-off, Change Log) with these task-specific tabs:
- **Invoice Exceptions:** Line, billed, expected, difference
- **Materials Rec:** Expected vs reported by material, variance, value
- **Yield:** Shortfall and chargeback calculation
- **Claim Letter:** Draft to co-packer

Start the chat reply with a 3 to 5 line summary for the controller: result, number and value of exceptions, the decisions needed, and the overall confidence level. Then deliver the workbook.

## 5. Guardrails specific to this skill
- Check contract offset rights before recommending deductions from co-packer invoices
- The AI assistant prepares; a human reviews, approves and posts. Nothing is sent, posted or changed in a system without explicit user confirmation.

## 6. Stop and escalate when
- Material losses above allowance two periods in a row
- Our inventory at co-packer not on our books
- Any fraud indicator, or evidence that conflicts with what the user stated.

---
Shared by cloudsquid (https://cloudsquid.io), AI agents for finance operations.
