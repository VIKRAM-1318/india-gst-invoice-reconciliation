# India GST Invoice Reconciliation — Showcase

**Commercial Skill ($12 one-time)** · by Vikram R · [Agensi Listing](https://agensi.io/skills/india-gst-invoice-reconciliation) · [Creator Profile](https://www.agensi.io/creators/agensi-io-creators-vikram-r) · [LinkedIn](https://www.linkedin.com/in/vikram1318) · [GitHub](https://github.com/VIKRAM-1318)

> **Showcase repository:** This public repository documents the gated reconciliation architecture, classification taxonomy, and verified sample output for **India GST Invoice Reconciliation**. The full commercial package (`SKILL.md`, `main_pipeline.py`, `validate_output.py`, references, and templates) is distributed via [Agensi](https://agensi.io/skills/india-gst-invoice-reconciliation).
>
> **Disclaimer:** This tool is **not tax advice**. It reconciles invoice data you supply and flags discrepancies for review. **A Chartered Accountant (CA) should review every reconciliation before any GST filing or ITC claim.**

---

## Project Overview

Monthly GST reconciliation compares two ledgers that frequently diverge:
- **Books (Purchase Register)** — invoices recorded in accounting software.
- **GSTR-2B** — supplier-reported invoices reflected on the GST portal.

Unreconciled gaps create direct financial risk: Input Tax Credit (ITC) claimed on invoices missing from GSTR-2B, taxable value or tax-amount mismatches, IGST vs. CGST/SGST tax-split errors, unrecorded purchases, and duplicate book entries.

---

## Key Features

- **Gated 4-stage pipeline** — intake arithmetic check, deterministic reconciliation, output validation, and report generation; a failed gate halts execution rather than emitting a flawed report.
- **Composite key matching** — matches on `(supplier_gstin, invoice_no)` with `INR 0.01` rounding tolerance.
- **Six-way invoice classification** — `matched`, `amount_mismatch`, `tax_split_mismatch`, `missing_in_2b`, `in_2b_only`, and `duplicate_in_books`.
- **ITC-at-risk quantification** — isolates missing-in-2B invoices and totals exposed Input Tax Credit.
- **Offline, stdlib-only Python** — zero third-party packages, zero GST portal API calls, and no data leaves the local machine.

---

## Architecture

```mermaid
flowchart TD
    A["Input CSVs (Books + GSTR-2B)"] --> B["Stage 1: Intake & Row Arithmetic"]
    B -->|"Gate Pass"| C["Stage 2: Reconcile (main_pipeline.py)"]
    B -->|"Gate Fail"| X["Halt with Intake Errors"]
    C --> D["Match (supplier_gstin, invoice_no) ± INR 0.01"]
    D --> E["Stage 3: Validate (validate_output.py)"]
    E -->|"19 checks, 0 errors"| F["Stage 4: JSON Evidence Pack + Markdown Report"]
```

---

## Reconciliation & ITC Risk Dashboard Preview

Sample dry-run output on fictional invoice data (`examples/sample_summary.json`):

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│ INDIA GST INVOICE RECONCILIATION                      Validator: 19/19 PASS  │
│ Books: 12 rows (11 unique)  INR 1,062,000.00   |  GSTR-2B: 11  INR 935,740.00│
│ Total ITC at Risk: INR 49,500.00                                             │
├──────────────────────────┬───────┬───────────────────────────────────────────┤
│ Classification           │ Count │ Action / Risk Summary                     │
├──────────────────────────┼───────┼───────────────────────────────────────────┤
│ matched                  │   7   │ Cleared for ITC                           │
│ amount_mismatch          │   1   │ Review taxable / tax delta                │
│ tax_split_mismatch       │   1   │ Verify IGST vs CGST+SGST split            │
│ missing_in_2b            │   2   │ INV-1004 (INR 36,000 High)                │
│                          │       │ INV-1005 (INR 13,500 Medium)              │
│ in_2b_only               │   2   │ Confirm unrecorded purchase in books      │
│ duplicate_in_books       │   1   │ Reverse duplicate booking                 │
└──────────────────────────┴───────┴───────────────────────────────────────────┘
```

---

## Repository Structure

```text
india-gst-invoice-reconciliation/
├── README.md                       # Showcase documentation & pipeline overview
├── LICENSE.md                      # Commercial-Restricted Notice
├── .gitignore
├── examples/
│   └── sample_summary.json         # Fictional reconciliation summary & ITC totals
└── tests/
    └── test_showcase_summary.py    # Showcase count & ITC arithmetic verification tests
```

---

## Testing (Showcase Verification)

```bash
python -m py_compile tests/test_showcase_summary.py
pytest -v
```

`tests/test_showcase_summary.py` verifies that unique invoice counts, duplicate deductions, and ITC-at-risk totals (`INR 36,000 + INR 13,500 = INR 49,500.00`) are internally consistent.

---

## Security & Scope

- **Local execution only:** no network access, no GSTN credentials, and no external telemetry.
- **Not tax advice:** outputs require review by a qualified Chartered Accountant before filing.

---

## License

Commercial-Restricted Notice — see [LICENSE.md](LICENSE.md).
