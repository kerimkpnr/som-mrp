"""Tests for WorkbookLoader — opening a workbook and reading sheet names."""

from openpyxl import Workbook

from som_mrp.readers.workbook_loader import WorkbookLoader


def _write_workbook(path, sheet_names):
    workbook = Workbook()
    workbook.remove(workbook.active)
    for name in sheet_names:
        workbook.create_sheet(name)
    workbook.save(path)


def test_load_returns_workbook(tmp_path):
    file_path = tmp_path / "sample.xlsx"
    _write_workbook(file_path, ["Sheet A", "Sheet B"])

    loader = WorkbookLoader(file_path)
    workbook = loader.load()

    assert workbook is not None


def test_get_sheet_names_returns_expected_names(tmp_path):
    file_path = tmp_path / "sample.xlsx"
    _write_workbook(file_path, ["Sheet A", "Sheet B"])

    loader = WorkbookLoader(file_path)

    assert loader.get_sheet_names() == ["Sheet A", "Sheet B"]


def test_get_sheet_names_loads_automatically_without_explicit_load(tmp_path):
    file_path = tmp_path / "sample.xlsx"
    _write_workbook(file_path, ["Only Sheet"])

    loader = WorkbookLoader(file_path)

    assert loader.get_sheet_names() == ["Only Sheet"]
