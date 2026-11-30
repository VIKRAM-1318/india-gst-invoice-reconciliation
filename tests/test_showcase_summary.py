"""Verification tests for the India GST reconciliation showcase summary."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_required_showcase_files_present() -> None:
    assert (ROOT / "README.md").is_file()
    assert (ROOT / "LICENSE.md").is_file()
    assert (ROOT / ".gitignore").is_file()


def test_sample_summary_arithmetic() -> None:
    summary = json.loads((ROOT / "examples" / "sample_summary.json").read_text(encoding="utf-8"))
    c = summary["classifications"]
    books_accounted = c["matched"] + c["amount_mismatch"] + c["tax_split_mismatch"] + c["missing_in_2b"]
    gstr2b_accounted = c["matched"] + c["amount_mismatch"] + c["tax_split_mismatch"] + c["in_2b_only"]

    assert books_accounted == summary["books_unique_invoices"]
    assert gstr2b_accounted == summary["gstr2b_unique_invoices"]
    assert summary["books_rows"] - c["duplicate_in_books"] == summary["books_unique_invoices"]

    itc_sum = sum(item["itc_at_risk"] for item in summary["missing_in_2b_invoices"])
    assert itc_sum == summary["itc_at_risk_total"]
    assert summary["validator"]["errors"] == 0
