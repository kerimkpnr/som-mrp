"""Tests for SheetRegistry — the central definition of expected sheet names."""

from som_mrp.readers.sheet_registry import SheetRegistry


def test_all_sheets_returns_non_empty_list():
    sheets = SheetRegistry.all_sheets()

    assert isinstance(sheets, list)
    assert len(sheets) > 0


def test_all_sheets_contains_expected_names():
    sheets = SheetRegistry.all_sheets()

    assert "Somsan HMD-YRM" in sheets
    assert "Ürün Ağacı Yapısı" in sheets
    assert "Geçmiş Somsan-SOM" in sheets


def test_all_sheets_has_no_duplicates():
    sheets = SheetRegistry.all_sheets()

    assert len(sheets) == len(set(sheets))
