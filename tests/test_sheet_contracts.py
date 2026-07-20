"""Tests for the central sheet column contracts."""

import dataclasses

import pytest

from som_mrp.contracts.sheet_contracts import (
    SHEET_CONTRACTS,
    SheetContract,
    all_contracts,
    get_contract,
)
from som_mrp.readers.sheet_registry import SheetRegistry


def test_contract_is_immutable():
    contract = get_contract(SheetRegistry.GECMIS_SOMSAN_SOM)

    with pytest.raises(dataclasses.FrozenInstanceError):
        contract.sheet_name = "changed"


def test_every_registry_sheet_has_a_contract():
    registry_sheets = set(SheetRegistry.all_sheets())
    contract_sheets = set(SHEET_CONTRACTS.keys())

    assert registry_sheets == contract_sheets


def test_all_contracts_returns_a_contract_per_registry_sheet():
    contracts = all_contracts()

    assert len(contracts) == len(SheetRegistry.all_sheets())
    assert all(isinstance(c, SheetContract) for c in contracts)


def test_required_columns_excludes_blank_headers():
    contract = get_contract(SheetRegistry.SATIN_ALMA_GECMISI)

    assert None not in contract.required_columns
    assert len(contract.required_columns) == len(contract.source_columns) - 1


def test_source_columns_preserve_original_order():
    contract = get_contract(SheetRegistry.GECMIS_SOMSAN_SOM)

    assert contract.source_columns[0] == "Dönüşüm Lot"
    assert contract.source_columns[-1] == "Senaryo"
