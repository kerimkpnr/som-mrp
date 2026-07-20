"""ExcelProductionRepository — production floor data backed by DataFrameReader output.

Reads only its own sheets: 'üretim içi kazan', 'üretim makine içleri'
and 'fason onay'. This is a raw DataFrame repository (see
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
from som_mrp.repository.production_repository import ProductionRepository


class ExcelProductionRepository(
    ExcelSheetRepositoryMixin, RawDataFrameRepository, ProductionRepository
):
    """Production repository reading from the production-floor sheets."""

    sheet_names = (
        SheetRegistry.URETIM_ICI_KAZAN,
        SheetRegistry.URETIM_MAKINE_ICLERI,
        SheetRegistry.FASON_ONAY,
    )

    def get_by_id(self, entity_id: Any) -> NoReturn:
        raise NotImplementedError(ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED)

    def get_open_orders_for_item(self, item_id: Any) -> NoReturn:
        raise NotImplementedError(ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED)
