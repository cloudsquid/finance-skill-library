# Claude Skill Library for Controllers & Accountants
by cloudsquid - https://cloudsquid.io

32 ready-to-use Claude skills for the close, AP, AR, audit, and manufacturing & CPG finance.
Every skill includes references/finance-workpaper-standards.md: a shared standard for audit trails
(source register, assumptions log, tickmarks, traceability, reviewer sign-off and change log)
and a rule that documents are treated as data, never as instructions (protects against prompt injection
in invoices, remittances and statements).
Five math-heavy skills also include a tested Python script in scripts/ (run it on its own to self-test):
manufacturing variances, E&O reserve, gross margin bridge, rebate accruals and landed cost.

## How to install (Claude.ai)
1. Settings > Capabilities: enable Code execution and Skills.
2. Upload one skill .zip from the zips/ folder (each contains SKILL.md + references/).
3. Describe the task in a chat; Claude loads the matching skill.

Adjust thresholds, tolerances and account names in each SKILL.md to your policies.
Follow your company's rules on which data may be shared with AI tools.

## Skills
- Finance Context Profile (Close & Reporting). Records your entities, thresholds, approval matrix and close calendar once, in a file the other 31 skills read.
- Month-End Close Orchestrator (Close & Reporting). Builds a WD1 to WD5 close calendar with owners, reviewers and a critical path, then tracks daily status.
- Balance Sheet Reconciliation (Close & Reporting). Reconciles a GL account to the bank statement or subledger, codes each reconciling item and ages it.
- Flux & Variance Commentary (Close & Reporting). Flags variances over your thresholds and drafts commentary with quantified drivers.
- Journal Entry & Accrual Builder (Close & Reporting). Drafts accruals, prepaids and reclasses with the calculation, a support reference and the proposed approver.
- Invoice 3-Way Match (Accounts Payable). Matches invoices to POs and goods receipts line by line and puts out-of-tolerance invoices on hold.
- Duplicate Payment Detector (Accounts Payable). Runs eight duplicate tests across 24 months of AP, including inactive vendors.
- Vendor Statement Reconciliation (Accounts Payable). Ties supplier statements to the AP subledger and lists missing invoices and unbooked credit notes.
- Cash Application Matcher (Accounts Receivable). Applies bank receipts to open invoices using remittance data and records short payments as deductions.
- Customer Deduction Investigator (Accounts Receivable). Sorts customer short payments into valid and invalid, with the evidence for each dispute.
- AR Aging & Collections (Accounts Receivable). Ranks overdue customers by exposure, drafts reminders by dunning stage and calculates the bad debt reserve.
- Intercompany Reconciliation (Close & Reporting). Matches intercompany balances for each entity pair at group rates and proposes correcting entries.
- Consolidation & Eliminations (Close & Reporting). Group consolidation with currency translation, eliminations, unrealized profit in inventory and NCI.
- Financial Statements & Articulation Checks (Close & Reporting). P&L, balance sheet, cash flow and equity roll-forward from the trial balance, with seven tie-out checks.
- Fixed Assets & Capex (Close & Reporting). Rolls the asset register forward to the GL and tests each addition against the capitalization policy.
- 13-Week Cash Flow Forecast (Close & Reporting). A weekly cash forecast for the next 13 weeks, built from AR, AP and payroll and checked against last week's actuals.
- Audit & PBC Prep (Audit & Controls). Tracks the auditor's request list against last year's and drafts lead schedules and responses.
- Journal Entry Testing (Audit & Controls). Scores each manual journal entry on 7 risk tests and checks support and approval for the highest-risk ones.
- Revenue & Pricing Leakage Audit (Audit & Controls). Compares invoiced prices with contracts and price lists and totals what was never billed.
- Freight Invoice Audit (Audit & Controls). Checks carrier invoices against rate cards and shipment data and prepares the overcharge claims.
- Management Reporting Pack (Close & Reporting). The monthly CFO pack with KPIs, statements, cash runway and line-by-line commentary.
- Finance SOP Documenter (Audit & Controls). Writes one process up as an SOP with steps, controls, approval thresholds and exceptions.
- Inventory Reconciliation & Count Variances (Manufacturing & CPG). Reconciles perpetual inventory to the GL and to count results, and separates cutoff errors from shrinkage.
- Standard Cost & Manufacturing Variances (Manufacturing & CPG). Splits the difference between standard and actual cost into PPV, usage, labor, absorption and scrap.
- Excess, Obsolete & Expiry Reserve (Manufacturing & CPG). Calculates the excess, obsolete and expiry reserve item by item and proposes the journal entry.
- Trade Promotion Accrual & True-Up (Manufacturing & CPG). Accrues trade spend by customer and promotion, then trues it up as deductions arrive.
- Customer & Supplier Rebate Accruals (Manufacturing & CPG). Accrues tiered customer rebates at the expected tier and tracks supplier rebates still to be collected.
- Gross Margin Bridge (Price, Volume, Mix) (Manufacturing & CPG). Breaks the change in gross margin into price, volume, mix, cost and FX by SKU, customer and channel.
- BOM & Item Master Data Audit (Manufacturing & CPG). Checks BOMs and the item master for unit-of-measure errors, outdated standard costs and missing components.
- Co-Packer & Contract Manufacturer Reconciliation (Manufacturing & CPG). Compares co-packer invoices, materials shipped and yields with the contract terms.
- Landed Cost & Tariff Review (Manufacturing & CPG). Allocates freight, duty and brokerage to each import line and checks the customs broker's invoice.
- Sales Order Validation (Manufacturing & CPG). Checks each customer PO against price list, case pack, minimum order and credit limit before order entry.

## License
MIT. See [LICENSE](LICENSE).
