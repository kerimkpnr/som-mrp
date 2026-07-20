"""Tests for SheetContractValidator — header-level contract validation."""

import pytest
from openpyxl import Workbook

from som_mrp.contracts.sheet_contracts import SheetContract
from som_mrp.errors.schema_errors import DuplicateColumnError, MissingRequiredColumnError
from som_mrp.validation.sheet_contract_validator import SheetContractValidator


def _contract():
    return SheetContract(
        sheet_name="Sheet A",
        required_columns=("Kod", "Ad", "Miktar"),
        optional_columns=("Not",),
        source_columns=("Kod", "Ad", "Miktar", "Not"),
    )


def test_validate_reports_missing_required_columns():
    validator = SheetContractValidator(_contract())

    result = validator.validate(["Kod", "Miktar"])

    assert result.missing_required_columns == ("Ad",)
    assert not result.is_valid


def test_validate_or_raise_raises_on_missing_required_column():
    validator = SheetContractValidator(_contract())

    with pytest.raises(MissingRequiredColumnError):
        validator.validate_or_raise(["Kod", "Miktar"])


def test_validate_or_raise_raises_on_duplicate_column():
    validator = SheetContractValidator(_contract())

    with pytest.raises(DuplicateColumnError):
        validator.validate_or_raise(["Kod", "Ad", "Miktar", "Kod"])


def test_validate_reports_unexpected_columns_as_info_only():
    validator = SheetContractValidator(_contract())

    result = validator.validate(["Kod", "Ad", "Miktar", "Ekstra Kolon"])

    assert result.unexpected_columns == ("Ekstra Kolon",)
    assert result.is_valid


def test_validate_ignores_blank_headers():
    validator = SheetContractValidator(_contract())

    result = validator.validate(["Kod", "Ad", "Miktar", None, "  "])

    assert result.is_valid
    assert result.unexpected_columns == ()


def test_validate_worksheet_reads_only_header_row(tmp_path):
    file_path = tmp_path / "sample.xlsx"
    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = "Sheet A"
    worksheet.append(["Kod", "Ad", "Miktar", "Not"])
    worksheet.append(["X1", "Ürün X", 10, "not"])
    workbook.save(file_path)

    from openpyxl import load_workbook

    loaded = load_workbook(filename=file_path, read_only=True, data_only=True)
    validator = SheetContractValidator(_contract())

    result = validator.validate_worksheet(loaded["Sheet A"])

    assert result.is_valid
    assert result.missing_required_columns == ()
    loaded.close()
