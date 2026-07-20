"""ExcelDemandRepository — demand signals backed by DataFrameReader output.

Reads only its own sheets: domestic sales orders ('Yi Sipariş'), export
sales orders ('YD Sipariş') and forecast ('Yİ Öngörü'). This is a raw
DataFrame repository (see raw_dataframe_repository.py): no filtering,
column renaming, business logic, or row-level identity lookup.
"""

from typing import Any, NoReturn

from som_mrp.readers.sheet_registry import SheetRegistry
from som_mrp.repository.demand_repository import DemandRepository
from som_mrp.repository.excel._common import ExcelSheetRepositoryMixin
from som_mrp.repository.excel.raw_dataframe_repository import (
    ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED,
    RawDataFrameRepository,
)


class ExcelDemandRepository(
    ExcelSheetRepositoryMixin, RawDataFrameRepository, DemandRepository
):
    """Demand repository reading from sales-order and forecast sheets."""

    sheet_names = (
        SheetRegistry.YI_SIPARIS,
        SheetRegistry.YD_SIPARIS,
        SheetRegistry.YI_ONGORU,
    )

    def get_by_id(self, entity_id: Any) -> NoReturn:
        raise NotImplementedError(ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED)

    def get_demand_for_item(self, item_id: Any) -> NoReturn:
        raise NotImplementedError(ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED)
