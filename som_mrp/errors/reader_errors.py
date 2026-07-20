"""Errors raised by the readers layer."""


class SheetNotFoundError(Exception):
    """Raised when an expected sheet is missing from the workbook."""

    def __init__(self, sheet_name: str):
        self.sheet_name = sheet_name
        super().__init__(f"Expected sheet not found in workbook: '{sheet_name}'")
