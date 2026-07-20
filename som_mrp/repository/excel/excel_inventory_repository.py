"""ExcelInventoryRepository — stock data backed by DataFrameReader output.

Reads only its own sheets: 'Somsan HMD-YRM', 'Som HMD-YRM', 'mamul stok'
and 'fason stok'. This is a raw DataFrame repository (see
raw_dataframe_repository.py): no filtering, column renaming, business
logic, or row-level identity lookup.
"""

from typing import Any, NoReturn

from som_mrp.readers.sheet_registry import SheetRegistry
from som_mrp.repository.excel._common import ExcelSheetRepositoryMixin
from som_mrp.repository.excel.raw_dataframe_repository import (
    ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED,
    RawDataFrameRepository,
)
from som_mrp.repository.inventory_repository import InventoryRepository


class ExcelInventoryRepository(
    ExcelSheetRepositoryMixin, RawDataFrameRepository, InventoryRepository
):
    """Inventory repository reading from the stock sheets only."""

    sheet_names = (
        SheetRegistry.SOMSAN_HMD_YRM,
        SheetRegistry.SOM_HMD_YRM,
        SheetRegistry.MAMUL_STOK,
        SheetRegistry.FASON_STOK,
    )

    def get_by_id(self, entity_id: Any) -> NoReturn:
        raise NotImplementedError(ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED)

    def get_stock_for_item(self, item_id: Any) -> NoReturn:
        raise NotImplementedError(ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED)
