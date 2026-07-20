"""Contract tests: abstract repositories must not be instantiable directly,
and concrete Excel-backed repositories must satisfy those contracts.
"""

import pandas as pd
import pytest

from som_mrp.readers.sheet_registry import SheetRegistry
from som_mrp.repository.base import BaseRepository
from som_mrp.repository.bom_repository import BOMRepository
from som_mrp.repository.demand_repository import DemandRepository
from som_mrp.repository.excel.excel_bom_repository import ExcelBOMRepository
from som_mrp.repository.excel.excel_demand_repository import ExcelDemandRepository
from som_mrp.repository.excel.excel_history_repository import ExcelHistoryRepository
from som_mrp.repository.excel.excel_inventory_repository import ExcelInventoryRepository
from som_mrp.repository.excel.excel_production_repository import ExcelProductionRepository
from som_mrp.repository.excel.excel_purchase_repository import ExcelPurchaseRepository
from som_mrp.repository.excel.raw_dataframe_repository import RawDataFrameRepository
from som_mrp.repository.history_repository import HistoryRepository
from som_mrp.repository.inventory_repository import InventoryRepository
from som_mrp.repository.production_repository import ProductionRepository
from som_mrp.repository.purchase_repository import PurchaseRepository

ABSTRACT_REPOSITORIES = [
    BaseRepository,
    BOMRepository,
    DemandRepository,
    HistoryRepository,
    InventoryRepository,
    ProductionRepository,
    PurchaseRepository,
    RawDataFrameRepository,
]


@pytest.mark.parametrize("repository_class", ABSTRACT_REPOSITORIES)
def test_abstract_repository_cannot_be_instantiated(repository_class):
    with pytest.raises(TypeError):
        repository_class()


CONCRETE_REPOSITORIES = [
    (ExcelBOMRepository, BOMRepository),
    (ExcelDemandRepository, DemandRepository),
    (ExcelHistoryRepository, HistoryRepository),
    (ExcelInventoryRepository, InventoryRepository),
    (ExcelProductionRepository, ProductionRepository),
    (ExcelPurchaseRepository, PurchaseRepository),
]


def _empty_dataframes_for_all_sheets():
    return {sheet_name: pd.DataFrame() for sheet_name in SheetRegistry.all_sheets()}


@pytest.mark.parametrize("concrete_class, abstract_class", CONCRETE_REPOSITORIES)
def test_concrete_excel_repository_satisfies_abstract_contract(
    concrete_class, abstract_class
):
    repository = concrete_class(_empty_dataframes_for_all_sheets())

    assert isinstance(repository, abstract_class)
    assert isinstance(repository, BaseRepository)
    assert isinstance(repository, RawDataFrameRepository)


@pytest.mark.parametrize("concrete_class, abstract_class", CONCRETE_REPOSITORIES)
def test_concrete_excel_repository_only_keeps_its_own_sheets(
    concrete_class, abstract_class
):
    repository = concrete_class(_empty_dataframes_for_all_sheets())

    assert set(repository.get_all().keys()) == set(concrete_class.sheet_names)
