"""Internal plumbing shared by the Excel-backed repository implementations.

Not a public contract on its own — see raw_dataframe_repository.py for
the raw DataFrame contract these implementations satisfy, and
som_mrp/repository/*.py (TASK-001) for the domain-level abstract
interfaces. This mixin only keeps each repository's own sheets and
exposes them unfiltered: no row-level identity resolution, filtering,
or business logic belongs here.
"""

from typing import Dict, Tuple

import pandas as pd


class ExcelSheetRepositoryMixin:
    """Scopes a DataFrameReader dict down to this repository's own sheets."""

    sheet_names: Tuple[str, ...] = ()

    def __init__(self, dataframes: Dict[str, pd.DataFrame]):
        self._dataframes: Dict[str, pd.DataFrame] = {
            sheet_name: dataframes[sheet_name] for sheet_name in self.sheet_names
        }

    def get_sheet(self, sheet_name: str) -> pd.DataFrame:
        """Return the raw DataFrame for one of this repository's own sheets."""
        if sheet_name not in self._dataframes:
            raise KeyError(
                f"Sheet '{sheet_name}' is out of scope for "
                f"{type(self).__name__} (allowed: {self.sheet_names})"
            )
        return self._dataframes[sheet_name]

    def get_all(self) -> Dict[str, pd.DataFrame]:
        """Return the raw DataFrame(s) for all of this repository's sheets."""
        return dict(self._dataframes)
