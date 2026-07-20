"""Read-only inspection of a workbook's real header structure.

No cell values are transformed and no calculation is performed. This
module only reports what is actually present in the source file:
sheet names, first-row headers (verbatim), column counts, empty
headers, duplicate headers, and trailing empty columns.
"""

from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional, Tuple, Union

from openpyxl.workbook.workbook import Workbook
from openpyxl.worksheet.worksheet import Worksheet

from som_mrp.readers.workbook_loader import WorkbookLoader


@dataclass(frozen=True)
class SheetSchema:
    """Raw header-level findings for a single sheet, as found in the source."""

    sheet_name: str
    headers: Tuple[Optional[str], ...]
    column_count: int
    empty_header_indices: Tuple[int, ...]
    duplicate_header_indices: Tuple[Tuple[int, str], ...]
    trailing_empty_column_count: int


class WorkbookSchemaInspector:
    """Reads sheet names and first-row headers, verbatim, from a workbook."""

    def __init__(self, file_path: Union[str, Path]):
        self._loader = WorkbookLoader(file_path)
        self._workbook: Workbook = self._loader.load()

    def get_sheet_names(self) -> List[str]:
        """Return the sheet names present in the workbook."""
        return self._loader.get_sheet_names()

    def inspect_sheet(self, sheet_name: str) -> SheetSchema:
        """Return the header-level schema findings for a single sheet."""
        worksheet: Worksheet = self._workbook[sheet_name]
        headers = self._read_header_row(worksheet)
        return SheetSchema(
            sheet_name=sheet_name,
            headers=headers,
            column_count=len(headers),
            empty_header_indices=self._find_empty_header_indices(headers),
            duplicate_header_indices=self._find_duplicate_header_indices(headers),
            trailing_empty_column_count=self._count_trailing_empty_columns(headers),
        )

    def inspect_all_sheets(self) -> List[SheetSchema]:
        """Return header-level schema findings for every sheet in the workbook."""
        return [self.inspect_sheet(name) for name in self.get_sheet_names()]

    @staticmethod
    def _read_header_row(worksheet: Worksheet) -> Tuple[Optional[str], ...]:
        row_iter = worksheet.iter_rows(min_row=1, max_row=1)
        try:
            header_row = next(row_iter)
        except StopIteration:
            return tuple()
        return tuple(cell.value for cell in header_row)

    @staticmethod
    def _is_blank(value: Optional[str]) -> bool:
        return value is None or (isinstance(value, str) and value.strip() == "")

    @classmethod
    def _find_empty_header_indices(
        cls, headers: Tuple[Optional[str], ...]
    ) -> Tuple[int, ...]:
        return tuple(i for i, header in enumerate(headers) if cls._is_blank(header))

    @classmethod
    def _find_duplicate_header_indices(
        cls, headers: Tuple[Optional[str], ...]
    ) -> Tuple[Tuple[int, str], ...]:
        seen = {}
        duplicates = []
        for i, header in enumerate(headers):
            if cls._is_blank(header):
                continue
            key = header.strip() if isinstance(header, str) else header
            if key in seen:
                duplicates.append((i, header))
            else:
                seen[key] = i
        return tuple(duplicates)

    @classmethod
    def _count_trailing_empty_columns(cls, headers: Tuple[Optional[str], ...]) -> int:
        count = 0
        for header in reversed(headers):
            if cls._is_blank(header):
                count += 1
            else:
                break
        return count
