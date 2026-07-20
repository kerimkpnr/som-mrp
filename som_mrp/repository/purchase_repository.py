"""Abstract contract for purchase order data access."""

from abc import abstractmethod
from typing import Any, Iterable

from som_mrp.repository.base import BaseRepository


class PurchaseRepository(BaseRepository):
    """Contract for accessing purchase order records.

    Implementations must expose raw purchase order data only; no
    lead-time or supplier logic belongs here.
    """

    @abstractmethod
    def get_open_orders_for_item(self, item_id: Any) -> Iterable[Any]:
        """Return open purchase orders associated with ``item_id``."""
        raise NotImplementedError
