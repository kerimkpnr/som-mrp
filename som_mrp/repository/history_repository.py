"""Abstract contract for historical data access."""

from abc import abstractmethod
from typing import Any, Iterable

from som_mrp.repository.base import BaseRepository


class HistoryRepository(BaseRepository):
    """Contract for accessing historical transaction records.

    Implementations must expose raw historical data only; no trend
    analysis or aggregation logic belongs here.
    """

    @abstractmethod
    def get_history_for_item(self, item_id: Any) -> Iterable[Any]:
        """Return historical records associated with ``item_id``."""
        raise NotImplementedError
