"""ExcelHistoryRepository — historical records backed by DataFrameReader output.

Reads only its own sheets: 'satın alma geçmiş', 'geçmiş somsan-som' and
'tüketim özet'. This is a raw DataFrame repository (see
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
from som_mrp.repository.history_repository import HistoryRepository


class ExcelHistoryRepository(
    ExcelSheetRepositoryMixin, RawDataFrameRepository, HistoryRepository
):
    """History repository reading from historical/consumption sheets."""

    sheet_names = (
        SheetRegistry.SATIN_ALMA_GECMISI,
        SheetRegistry.GECMIS_SOMSAN_SOM,
        SheetRegistry.TUKETIM_OZETI,
    )

    def get_by_id(self, entity_id: Any) -> NoReturn:
        raise NotImplementedError(ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED)

    def get_history_for_item(self, item_id: Any) -> NoReturn:
        raise NotImplementedError(ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED)
