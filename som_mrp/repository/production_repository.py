"""Abstract contract for production order data access."""

from abc import abstractmethod
from typing import Any, Iterable

from som_mrp.repository.base import BaseRepository


class ProductionRepository(BaseRepository):
    """Contract for accessing production order records.

    Implementations must expose raw production order data only; no
    scheduling or capacity logic belongs here.
    """

    @abstractmethod
    def get_open_orders_for_item(self, item_id: Any) -> Iterable[Any]:
        """Return open production orders associated with ``item_id``."""
        raise NotImplementedError
