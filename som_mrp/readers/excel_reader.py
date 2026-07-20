"""Validates and exposes the raw Excel workbook structure.

Uses WorkbookLoader to open the file and SheetRegistry to confirm every
expected sheet is present. Produces no dataframes and performs no
calculation — only returns Workbook/Worksheet objects.
"""

from pathlib import Path
from typing import Union

from openpyxl.workbook.workbook import Workbook
from openpyxl.worksheet.worksheet import Worksheet

from som_mrp.errors.reader_errors import SheetNotFoundError
from som_mrp.readers.sheet_registry import SheetRegistry
from som_mrp.readers.workbook_loader import WorkbookLoader


class ExcelReader:
    """Opens a workbook and validates its sheets against SheetRegistry."""

    def __init__(self, file_path: Union[str, Path]):
        self._loader = WorkbookLoader(file_path)
        self._workbook: Workbook = self._loader.load()
        self._validate_sheets()

    def _validate_sheets(self) -> None:
        available_sheets = set(self._workbook.sheetnames)
        for expected_sheet in SheetRegistry.all_sheets():
            if expected_sheet not in available_sheets:
                raise SheetNotFoundError(expected_sheet)

    def get_workbook(self) -> Workbook:
        """Return the underlying Workbook object."""
        return self._workbook

    def get_sheet(self, sheet_name: str) -> Worksheet:
        """Return the Worksheet object for ``sheet_name``."""
        return self._workbook[sheet_name]
