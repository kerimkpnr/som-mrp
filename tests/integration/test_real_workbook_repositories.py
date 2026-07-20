"""Integration test: Excel-backed repositories wired to the real SOM MRP workbook.

Skipped automatically when the real ERP file is not present locally
(it is gitignored and not part of the repository). Only checks
structural pass-through from DataFrameReader through each repository —
no filtering, renaming, or business logic — and that row-level lookups
correctly raise NotImplementedError rather than faking a result.
"""

from pathlib import Path

import pandas as pd
import pytest

from som_mrp.readers.dataframe_reader import DataFrameReader
from som_mrp.readers.excel_reader import ExcelReader
from som_mrp.repository.excel.excel_bom_repository import ExcelBOMRepository
from som_mrp.repository.excel.excel_demand_repository import ExcelDemandRepository
from som_mrp.repository.excel.excel_history_repository import ExcelHistoryRepository
from som_mrp.repository.excel.excel_inventory_repository import ExcelInventoryRepository
from som_mrp.repository.excel.excel_production_repository import ExcelProductionRepository
from som_mrp.repository.excel.excel_purchase_repository import ExcelPurchaseRepository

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

REPOSITORY_CLASSES = (
    ExcelBOMRepository,
    ExcelDemandRepository,
    ExcelHistoryRepository,
    ExcelInventoryRepository,
    ExcelProductionRepository,
    ExcelPurchaseRepository,
)


def test_all_repositories_expose_only_their_own_real_sheets():
    excel_reader = ExcelReader(REAL_WORKBOOK_PATH)
    dataframes = DataFrameReader(excel_reader).read_all_sheets()

    for repository_class in REPOSITORY_CLASSES:
        repository = repository_class(dataframes)
        result = repository.get_all()

        assert set(result.keys()) == set(repository_class.sheet_names)
        for sheet_name, frame in result.items():
            assert frame is dataframes[sheet_name]
            pd.testing.assert_frame_equal(frame, dataframes[sheet_name])


def test_all_repositories_raise_on_get_by_id_with_real_data():
    excel_reader = ExcelReader(REAL_WORKBOOK_PATH)
    dataframes = DataFrameReader(excel_reader).read_all_sheets()

    for repository_class in REPOSITORY_CLASSES:
        repository = repository_class(dataframes)

        with pytest.raises(NotImplementedError):
            repository.get_by_id("any-item")
