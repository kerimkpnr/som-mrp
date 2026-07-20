"""ExcelPurchaseRepository — open purchase orders backed by DataFrameReader output.

Reads only its own sheet ('açık satın alma siparişleri'). This is a raw
DataFrame repository (see raw_dataframe_repository.py): no filtering,
column renaming, business logic, or row-level identity lookup.
"""

from typing import Any, NoReturn

from som_mrp.readers.sheet_registry import SheetRegistry
from som_mrp.repository.excel._common import ExcelSheetRepositoryMixin
from som_mrp.repository.excel.raw_dataframe_repository import (
    ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED,
    RawDataFrameRepository,
)
from som_mrp.repository.purchase_repository import PurchaseRepository


class ExcelPurchaseRepository(
    ExcelSheetRepositoryMixin, RawDataFrameRepository, PurchaseRepository
):
    """Purchase repository reading from the open purchase orders sheet only."""

    sheet_names = (SheetRegistry.ACIK_SATIN_ALMA_SIPARISLERI,)

    def get_by_id(self, entity_id: Any) -> NoReturn:
        raise NotImplementedError(ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED)

    def get_open_orders_for_item(self, item_id: Any) -> NoReturn:
        raise NotImplementedError(ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED)
