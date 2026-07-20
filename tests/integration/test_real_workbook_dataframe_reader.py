"""Integration test: reading the real SOM MRP workbook into DataFrames.

Skipped automatically when the real ERP file is not present locally
(it is gitignored and not part of the repository). Opens the workbook
read-only and only checks structural shape — no business logic.
"""

from pathlib import Path

import pytest

from som_mrp.readers.dataframe_reader import DataFrameReader
from som_mrp.readers.excel_reader import ExcelReader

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


def test_all_real_sheets_are_read_as_dataframes():
    excel_reader = ExcelReader(REAL_WORKBOOK_PATH)
    dataframe_reader = DataFrameReader(excel_reader)

    frames = dataframe_reader.read_all_sheets()

    assert set(frames.keys()) == set(excel_reader.get_workbook().sheetnames)
    for sheet_name, frame in frames.items():
        worksheet = excel_reader.get_sheet(sheet_name)
        header_row = next(worksheet.iter_rows(min_row=1, max_row=1, values_only=True))
        assert list(frame.columns) == list(header_row)
