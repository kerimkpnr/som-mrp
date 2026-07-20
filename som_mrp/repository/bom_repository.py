"""Abstract contract for Bill of Materials (BOM) data access."""

from abc import abstractmethod
from typing import Any, Iterable

from som_mrp.repository.base import BaseRepository


class BOMRepository(BaseRepository):
    """Contract for accessing Bill of Materials records.

    Implementations must resolve BOM data for a given item without
    performing any calculation or explosion logic themselves.
    """

    @abstractmethod
    def get_components_for_item(self, item_id: Any) -> Iterable[Any]:
        """Return the direct components/lines of the BOM for ``item_id``."""
        raise NotImplementedError
