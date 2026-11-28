# India GST Invoice Reconciliation — Showcase

> **Showcase only.** This repository shows what the skill does. The full skill — workflow, scripts, references and templates — is a paid package on Agensi: **$12 one-time** → https://agensi.io/skills/india-gst-invoice-reconciliation
>
> **Disclaimer:** This skill is **not tax advice**. It reconciles invoice data you supply and flags differences for review. **A chartered accountant (CA) should review the reconciliation before any filing or ITC claim.**

## Overview

Every month, Indian SMEs compare two lists that should agree and usually don't: the invoices in the books (purchase register) and the invoices suppliers reported in GSTR-2B. The differences are where money leaks — ITC claimed on invoices the supplier never reported, amounts that don't match, tax splits booked the wrong way, purchases never recorded, and the same invoice entered twice.

This skill reconciles the two lists with a gated, script-first workflow and produces a validated JSON + Markdown report with prioritised action items.

## Architecture

```text
Input CSV (books + GSTR-2B-style rows)
        │
        ▼
Stage 1 — Intake: columns + row arithmetic checked
        │  (gate: parse + arithmetic must pass)
        ▼
Stage 2 — Reconcile: scripts/main_pipeline.py
        │  match key (supplier_gstin, invoice_no), tolerance INR 0.01
        │  classify: matched / amount_mismatch / tax_split_mismatch /
        │            missing_in_2b / in_2b_only / duplicate_in_books
        │  total ITC at risk on missing invoices
        │  (gate: pipeline exit 0, counts consistent)
        ▼
Stage 3 — Validate: scripts/validate_output.py
        │  schema, counts, totals, ITC arithmetic, disclaimer present
        │  (gate: "validation passed: 0 errors")
        ▼
Stage 4 — Report: JSON evidence pack + Markdown report
```

Design choices:

- **Script-first, never hand-reconciled** — deterministic output, same input → same report.
- **Stdlib-only Python 3.11+** — no third-party dependencies, no network access, no GST portal calls. Data never leaves the user's machine.
- **`[ASSUMPTION]` discipline** — anything unverified is tagged, never treated as matched.
- **Gated stages** — a stage's gate must pass before the next starts; failures stop the run instead of producing a confident-looking wrong report.

## Sample output

Real dry-run output against the fictional sample data (all supplier names, GSTINs, invoice numbers and amounts are fictional and labelled as an example). Validator: **19 checks, 0 errors.**

```text
books rows: 12 (11 unique invoices)
gstr2b rows: 11 (11 unique invoices)
books total: INR 1,062,000.00
gstr2b total: INR 935,740.00
matched: 7
amount_mismatch: 1
tax_split_mismatch: 1
missing_in_2b: 2
in_2b_only: 2
duplicate_in_books: 1
itc_at_risk_total: INR 49,500.00
```

The two missing-in-GSTR-2B invoices carry the ITC risk: INV-1004 (INR 36,000, high risk) and INV-1005 (INR 13,500, medium risk). The full sample report is in `sample_data/expected_output.md` in the Agensi package.

## What's in the paid skill

- `SKILL.md` — gated four-stage workflow, `[ASSUMPTION]` discipline, security rules
- `scripts/main_pipeline.py` + `scripts/validate_output.py` — stdlib-only CLI tools
- `references/decision_matrix.md` — senior triage heuristics
- `references/failure_modes.md` — common traps and recovery
- `templates/output_template.md` — fill-in-the-blank report scaffold
- `sample_data/` — fictional sample input + verified expected output
- `README.md`, `CHANGELOG.md`, `requirements.txt`

## Get it

**Agensi ($12 one-time):** https://agensi.io/skills/india-gst-invoice-reconciliation

## Author

Vikram R — [GitHub](https://github.com/VIKRAM-1318) · [Agensi](https://www.agensi.io/creators/agensi-io-creators-vikram-r) · [LinkedIn](https://www.linkedin.com/in/vikram1318)
