"""Unit tests for the Excel-backed repository implementations.

Verifies each repository only reads its own sheets from the
DataFrameReader-shaped dict, returns DataFrames pass-through (the same
object, never a copy), and does not fake row-level identity lookups —
get_by_id() and the per-item domain methods must raise
NotImplementedError rather than silently delegate to get_all().
"""

import pandas as pd
import pytest

from som_mrp.readers.sheet_registry import SheetRegistry
from som_mrp.repository.excel.excel_bom_repository import ExcelBOMRepository
from som_mrp.repository.excel.excel_demand_repository import ExcelDemandRepository
from som_mrp.repository.excel.excel_history_repository import ExcelHistoryRepository
from som_mrp.repository.excel.excel_inventory_repository import ExcelInventoryRepository
from som_mrp.repository.excel.excel_production_repository import ExcelProductionRepository
from som_mrp.repository.excel.excel_purchase_repository import ExcelPurchaseRepository
from som_mrp.repository.excel.raw_dataframe_repository import (
    ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED,
)

REPOSITORIES = [
    (
        ExcelBOMRepository,
        "get_components_for_item",
        (SheetRegistry.URUN_AGACI_YAPISI,),
    ),
    (
        ExcelDemandRepository,
        "get_demand_for_item",
        (SheetRegistry.YI_SIPARIS, SheetRegistry.YD_SIPARIS, SheetRegistry.YI_ONGORU),
    ),
    (
        ExcelInventoryRepository,
        "get_stock_for_item",
        (
            SheetRegistry.SOMSAN_HMD_YRM,
            SheetRegistry.SOM_HMD_YRM,
            SheetRegistry.MAMUL_STOK,
            SheetRegistry.FASON_STOK,
        ),
    ),
    (
        ExcelPurchaseRepository,
        "get_open_orders_for_item",
        (SheetRegistry.ACIK_SATIN_ALMA_SIPARISLERI,),
    ),
    (
        ExcelProductionRepository,
        "get_open_orders_for_item",
        (
            SheetRegistry.URETIM_ICI_KAZAN,
            SheetRegistry.URETIM_MAKINE_ICLERI,
            SheetRegistry.FASON_ONAY,
        ),
    ),
    (
        ExcelHistoryRepository,
        "get_history_for_item",
        (
            SheetRegistry.SATIN_ALMA_GECMISI,
            SheetRegistry.GECMIS_SOMSAN_SOM,
            SheetRegistry.TUKETIM_OZETI,
        ),
    ),
]


def _all_dataframes():
    return {
        sheet_name: pd.DataFrame({"col": [sheet_name]})
        for sheet_name in SheetRegistry.all_sheets()
    }


@pytest.mark.parametrize("repository_class, domain_method, own_sheets", REPOSITORIES)
def test_get_all_returns_only_its_own_sheets(
    repository_class, domain_method, own_sheets
):
    dataframes = _all_dataframes()
    repository = repository_class(dataframes)

    result = repository.get_all()

    assert set(result.keys()) == set(own_sheets)


@pytest.mark.parametrize("repository_class, domain_method, own_sheets", REPOSITORIES)
def test_get_sheet_returns_the_exact_same_dataframe_object(
    repository_class, domain_method, own_sheets
):
    dataframes = _all_dataframes()
    repository = repository_class(dataframes)

    for sheet_name in own_sheets:
        assert repository.get_sheet(sheet_name) is dataframes[sheet_name]


@pytest.mark.parametrize("repository_class, domain_method, own_sheets", REPOSITORIES)
def test_get_all_values_are_pass_through_not_copies(
    repository_class, domain_method, own_sheets
):
    dataframes = _all_dataframes()
    repository = repository_class(dataframes)

    result = repository.get_all()

    for sheet_name in own_sheets:
        assert result[sheet_name] is dataframes[sheet_name]


@pytest.mark.parametrize("repository_class, domain_method, own_sheets", REPOSITORIES)
def test_get_sheet_raises_for_out_of_scope_sheet(
    repository_class, domain_method, own_sheets
):
    dataframes = _all_dataframes()
    repository = repository_class(dataframes)

    out_of_scope = next(
        name for name in SheetRegistry.all_sheets() if name not in own_sheets
    )

    with pytest.raises(KeyError):
        repository.get_sheet(out_of_scope)


@pytest.mark.parametrize("repository_class, domain_method, own_sheets", REPOSITORIES)
def test_get_by_id_raises_not_implemented(
    repository_class, domain_method, own_sheets
):
    dataframes = _all_dataframes()
    repository = repository_class(dataframes)

    with pytest.raises(NotImplementedError, match=ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED):
        repository.get_by_id("any-item")


@pytest.mark.parametrize("repository_class, domain_method, own_sheets", REPOSITORIES)
def test_domain_item_method_raises_not_implemented(
    repository_class, domain_method, own_sheets
):
    dataframes = _all_dataframes()
    repository = repository_class(dataframes)

    with pytest.raises(NotImplementedError, match=ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED):
        getattr(repository, domain_method)("any-item")


@pytest.mark.parametrize("repository_class, domain_method, own_sheets", REPOSITORIES)
def test_get_by_id_does_not_delegate_to_get_all(
    repository_class, domain_method, own_sheets
):
    dataframes = _all_dataframes()
    repository = repository_class(dataframes)

    calls = {"get_all": 0}
    original_get_all = repository.get_all

    def _tracking_get_all():
        calls["get_all"] += 1
        return original_get_all()

    repository.get_all = _tracking_get_all

    with pytest.raises(NotImplementedError):
        repository.get_by_id("any-item")

    assert calls["get_all"] == 0
