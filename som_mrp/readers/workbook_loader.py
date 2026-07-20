"""Opens an Excel workbook and exposes its raw sheet names.

No cell values are read and no data structures are built beyond the
underlying openpyxl Workbook object.
"""

from pathlib import Path
from typing import List, Optional, Union

from openpyxl import load_workbook
from openpyxl.workbook.workbook import Workbook


class WorkbookLoader:
    """Loads an Excel file and returns the underlying Workbook object."""

    def __init__(self, file_path: Union[str, Path]):
        self._file_path = Path(file_path)
        self._workbook: Optional[Workbook] = None

    def load(self) -> Workbook:
        """Open the Excel file and return the Workbook object."""
        self._workbook = load_workbook(
            filename=self._file_path, data_only=True, read_only=True
        )
        return self._workbook

    def get_sheet_names(self) -> List[str]:
        """Return the sheet names present in the loaded workbook."""
        if self._workbook is None:
            self.load()
        return list(self._workbook.sheetnames)
