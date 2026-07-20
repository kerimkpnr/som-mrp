"""Abstract contract for raw, unfiltered DataFrame-backed repositories.

Distinct from the domain repository contracts in som_mrp/repository/*.py
(TASK-001): those describe domain-level, per-item lookups. This
contract describes the raw DataFrame pass-through stage only — there is
no row-level identity or filtering semantics here, and implementations
must not pretend otherwise (see ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED).
"""

from abc import ABC, abstractmethod
from typing import Dict, Tuple

import pandas as pd

ROW_LEVEL_LOOKUP_NOT_IMPLEMENTED = (
    "Row-level identity lookup is not implemented at the raw DataFrame "
    "repository stage."
)


class RawDataFrameRepository(ABC):
    """Contract for a repository exposing raw, unfiltered sheet DataFrames."""

    sheet_names: Tuple[str, ...] = ()

    @abstractmethod
    def get_all(self) -> Dict[str, pd.DataFrame]:
        """Return the raw DataFrame(s) for all of this repository's sheets."""
        raise NotImplementedError

    @abstractmethod
    def get_sheet(self, sheet_name: str) -> pd.DataFrame:
        """Return the raw DataFrame for one of this repository's own sheets."""
        raise NotImplementedError
