"""Reads validated workbook sheets into pandas DataFrames.

Takes an already-validated ExcelReader and converts each of its sheets
into a pandas DataFrame. No column is renamed, no value is trimmed,
and no data type is converted beyond pandas' own default DataFrame
construction — this module performs no business logic.
"""

from typing import Dict

import pandas as pd

from som_mrp.readers.excel_reader import ExcelReader


class DataFrameReader:
    """Converts a validated workbook's sheets into pandas DataFrames."""

    def __init__(self, excel_reader: ExcelReader):
        self._excel_reader = excel_reader

    def read_all_sheets(self) -> Dict[str, pd.DataFrame]:
        """Return a dict mapping each sheet name to its raw DataFrame."""
        workbook = self._excel_reader.get_workbook()
        return {
            sheet_name: self.read_sheet(sheet_name)
            for sheet_name in workbook.sheetnames
        }

    def read_sheet(self, sheet_name: str) -> pd.DataFrame:
        """Return the raw DataFrame for a single sheet."""
        worksheet = self._excel_reader.get_sheet(sheet_name)
        rows = list(worksheet.iter_rows(values_only=True))
        if not rows:
            return pd.DataFrame()
        header, *data_rows = rows
        return pd.DataFrame(data=data_rows, columns=header)
