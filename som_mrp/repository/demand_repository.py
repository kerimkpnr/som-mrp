"""Abstract contract for demand data access."""

from abc import abstractmethod
from typing import Any, Iterable

from som_mrp.repository.base import BaseRepository


class DemandRepository(BaseRepository):
    """Contract for accessing demand records.

    Implementations must expose raw demand data only; no forecasting
    or netting logic belongs here.
    """

    @abstractmethod
    def get_demand_for_item(self, item_id: Any) -> Iterable[Any]:
        """Return demand records associated with ``item_id``."""
        raise NotImplementedError
