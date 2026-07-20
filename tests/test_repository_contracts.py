"""Contract tests: abstract repositories must not be instantiable directly."""

import pytest

from som_mrp.repository.base import BaseRepository
from som_mrp.repository.bom_repository import BOMRepository
from som_mrp.repository.demand_repository import DemandRepository
from som_mrp.repository.history_repository import HistoryRepository
from som_mrp.repository.inventory_repository import InventoryRepository
from som_mrp.repository.production_repository import ProductionRepository
from som_mrp.repository.purchase_repository import PurchaseRepository

ABSTRACT_REPOSITORIES = [
    BaseRepository,
    BOMRepository,
    DemandRepository,
    HistoryRepository,
    InventoryRepository,
    ProductionRepository,
    PurchaseRepository,
]


@pytest.mark.parametrize("repository_class", ABSTRACT_REPOSITORIES)
def test_abstract_repository_cannot_be_instantiated(repository_class):
    with pytest.raises(TypeError):
        repository_class()
