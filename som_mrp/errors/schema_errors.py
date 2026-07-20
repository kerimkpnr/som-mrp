"""Errors related to workbook schema and column contract validation."""

from typing import Iterable


class WorkbookSchemaError(Exception):
    """Base class for workbook schema related errors."""


class MissingRequiredColumnError(WorkbookSchemaError):
    """Raised when a sheet is missing one or more required columns."""

    def __init__(self, sheet_name: str, missing_columns: Iterable[str]):
        self.sheet_name = sheet_name
        self.missing_columns = tuple(missing_columns)
        super().__init__(
            f"Sheet '{sheet_name}' is missing required columns: "
            f"{list(self.missing_columns)}"
        )


class DuplicateColumnError(WorkbookSchemaError):
    """Raised when a sheet contains duplicate column headers."""

    def __init__(self, sheet_name: str, duplicate_columns: Iterable[str]):
        self.sheet_name = sheet_name
        self.duplicate_columns = tuple(duplicate_columns)
        super().__init__(
            f"Sheet '{sheet_name}' contains duplicate columns: "
            f"{list(self.duplicate_columns)}"
        )
