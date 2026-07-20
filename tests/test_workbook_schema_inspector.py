"""Tests for WorkbookSchemaInspector — header-level, read-only inspection."""

from openpyxl import Workbook

from som_mrp.readers.workbook_schema_inspector import WorkbookSchemaInspector


def _write_workbook(path, sheets_headers):
    workbook = Workbook()
    workbook.remove(workbook.active)
    for sheet_name, headers in sheets_headers.items():
        worksheet = workbook.create_sheet(sheet_name)
        for col_idx, value in enumerate(headers, start=1):
            cell = worksheet.cell(row=1, column=col_idx)
            if value is not None:
                cell.value = value
    workbook.save(path)


def test_sheet_headers_are_read_correctly(tmp_path):
    file_path = tmp_path / "sample.xlsx"
    _write_workbook(file_path, {"Sheet A": ["Kod", "Ad", "Miktar"]})

    inspector = WorkbookSchemaInspector(file_path)
    schema = inspector.inspect_sheet("Sheet A")

    assert schema.headers == ("Kod", "Ad", "Miktar")
    assert schema.column_count == 3


def test_column_order_is_preserved(tmp_path):
    file_path = tmp_path / "sample.xlsx"
    headers = ["Ürün Kodu", "Ürün Adı", "Stok Miktarı", "Birim"]
    _write_workbook(file_path, {"Sheet A": headers})

    inspector = WorkbookSchemaInspector(file_path)
    schema = inspector.inspect_sheet("Sheet A")

    assert list(schema.headers) == headers


def test_empty_header_is_detected(tmp_path):
    file_path = tmp_path / "sample.xlsx"
    _write_workbook(file_path, {"Sheet A": ["Kod", None, "Miktar", "  "]})

    inspector = WorkbookSchemaInspector(file_path)
    schema = inspector.inspect_sheet("Sheet A")

    assert schema.empty_header_indices == (1, 3)
    assert schema.trailing_empty_column_count == 1


def test_duplicate_header_is_detected(tmp_path):
    file_path = tmp_path / "sample.xlsx"
    _write_workbook(file_path, {"Sheet A": ["Kod", "Ad", "Kod"]})

    inspector = WorkbookSchemaInspector(file_path)
    schema = inspector.inspect_sheet("Sheet A")

    assert schema.duplicate_header_indices == ((2, "Kod"),)


def test_inspect_all_sheets_returns_schema_per_sheet(tmp_path):
    file_path = tmp_path / "sample.xlsx"
    _write_workbook(
        file_path,
        {"Sheet A": ["Kod", "Ad"], "Sheet B": ["Kod", "Miktar", "Birim"]},
    )

    inspector = WorkbookSchemaInspector(file_path)
    schemas = inspector.inspect_all_sheets()

    assert [s.sheet_name for s in schemas] == ["Sheet A", "Sheet B"]
    assert [s.column_count for s in schemas] == [2, 3]


def test_get_sheet_names_returns_expected_names(tmp_path):
    file_path = tmp_path / "sample.xlsx"
    _write_workbook(file_path, {"Sheet A": ["Kod"], "Sheet B": ["Kod"]})

    inspector = WorkbookSchemaInspector(file_path)

    assert inspector.get_sheet_names() == ["Sheet A", "Sheet B"]
