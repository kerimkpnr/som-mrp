"""ExcelBOMRepository — BOM data backed by DataFrameReader output.

Reads only its own sheet ('ürün ağacı yapısı'). This is a raw DataFrame
repository (see raw_dataframe_repository.py): no filtering, column
renaming, business logic, or row-level identity lookup.
"""

from typing import Any, NoReturn

from som_mrp.readers.sheet_registry import SheetRegistry
from som_mrp.repository.bom_repository import BOMRepository
from som_mrp.repository.excel._common import ExcelSheetRepositoryMixin
from som_mrp.repository.excel.raw_dataframe_repository import (
    ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED,
    RawDataFrameRepository,
)


class ExcelBOMRepository(ExcelSheetRepositoryMixin, RawDataFrameRepository, BOMRepository):
    """BOM repository reading from the 'ürün ağacı yapısı' sheet only."""

    sheet_names = (SheetRegistry.URUN_AGACI_YAPISI,)

    def get_by_id(self, entity_id: Any) -> NoReturn:
        raise NotImplementedError(ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED)

    def get_components_for_item(self, item_id: Any) -> NoReturn:
        raise NotImplementedError(ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED)
