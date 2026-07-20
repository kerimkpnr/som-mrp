"""Abstract contract for inventory/stock data access."""

from abc import abstractmethod
from typing import Any, Iterable

from som_mrp.repository.base import BaseRepository


class InventoryRepository(BaseRepository):
    """Contract for accessing inventory/stock records.

    Implementations must expose raw stock data only; no availability
    or netting calculations belong here.
    """

    @abstractmethod
    def get_stock_for_item(self, item_id: Any) -> Iterable[Any]:
        """Return stock records associated with ``item_id``."""
        raise NotImplementedError
