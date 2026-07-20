"""Integration test against the real SOM MRP workbook.

Skipped automatically when the real ERP file is not present locally
(it is gitignored and not part of the repository). Opens the workbook
read-only and verifies structure only — no calculation is performed.
"""

from pathlib import Path

import pytest

from som_mrp.contracts.sheet_contracts import SHEET_CONTRACTS
from som_mrp.readers.workbook_schema_inspector import WorkbookSchemaInspector

PROJECT_ROOT = Path(__file__).resolve().parents[2]
INPUT_DIR = PROJECT_ROOT / "data" / "input"


def _find_real_workbook():
    if not INPUT_DIR.is_dir():
        return None
    candidates = sorted(
        path for path in INPUT_DIR.glob("*.xlsx") if not path.name.startswith("~$")
    )
    return candidates[0] if candidates else None


REAL_WORKBOOK_PATH = _find_real_workbook()

pytestmark = pytest.mark.skipif(
    REAL_WORKBOOK_PATH is None,
    reason="Real ERP workbook not found under data/input — skipping integration test.",
)


def test_all_real_sheets_have_a_contract():
    inspector = WorkbookSchemaInspector(REAL_WORKBOOK_PATH)
    schemas = inspector.inspect_all_sheets()

    assert len(schemas) > 0

    missing_contracts = [
        schema.sheet_name
        for schema in schemas
        if schema.sheet_name not in SHEET_CONTRACTS
    ]

    assert missing_contracts == [], f"Sheets without a contract: {missing_contracts}"
