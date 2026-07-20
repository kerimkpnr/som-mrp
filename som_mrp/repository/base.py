"""Abstract base contract shared by all SOM MRP repositories."""

from abc import ABC, abstractmethod
from typing import Any, Iterable


class BaseRepository(ABC):
    """Base repository contract.

    Defines the minimal read contract every repository must expose.
    No implementation, storage, or business logic belongs here.
    """

    @abstractmethod
    def get_all(self) -> Iterable[Any]:
        """Return all records exposed by this repository."""
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, entity_id: Any) -> Any:
        """Return a single record identified by ``entity_id``."""
        raise NotImplementedError
