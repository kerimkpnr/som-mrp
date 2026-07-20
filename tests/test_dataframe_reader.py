"""Tests for DataFrameReader — reading validated workbook sheets as DataFrames."""

from openpyxl import Workbook

from som_mrp.readers.dataframe_reader import DataFrameReader
from som_mrp.readers.excel_reader import ExcelReader
from som_mrp.readers.sheet_registry import SheetRegistry


def _write_workbook(path):
    workbook = Workbook()
    workbook.remove(workbook.active)
    for sheet_name in SheetRegistry.all_sheets():
        worksheet = workbook.create_sheet(sheet_name)
        worksheet.append(["Kod ", " Ad", "Miktar"])
        worksheet.append(["X1 ", " Ürün X ", 10])
        worksheet.append(["X2", "Ürün Y", 20.5])
    workbook.save(path)


def test_read_all_sheets_returns_dict_of_dataframes(tmp_path):
    file_path = tmp_path / "sample.xlsx"
    _write_workbook(file_path)

    reader = DataFrameReader(ExcelReader(file_path))
    frames = reader.read_all_sheets()

    assert set(frames.keys()) == set(SheetRegistry.all_sheets())


def test_columns_are_not_renamed(tmp_path):
    file_path = tmp_path / "sample.xlsx"
    _write_workbook(file_path)

    reader = DataFrameReader(ExcelReader(file_path))
    frame = reader.read_sheet(SheetRegistry.SOMSAN_HMD_YRM)

    assert list(frame.columns) == ["Kod ", " Ad", "Miktar"]


def test_values_are_not_trimmed(tmp_path):
    file_path = tmp_path / "sample.xlsx"
    _write_workbook(file_path)

    reader = DataFrameReader(ExcelReader(file_path))
    frame = reader.read_sheet(SheetRegistry.SOMSAN_HMD_YRM)

    assert frame.iloc[0]["Kod "] == "X1 "
    assert frame.iloc[0][" Ad"] == " Ürün X "


def test_row_count_matches_data_rows(tmp_path):
    file_path = tmp_path / "sample.xlsx"
    _write_workbook(file_path)

    reader = DataFrameReader(ExcelReader(file_path))
    frame = reader.read_sheet(SheetRegistry.SOMSAN_HMD_YRM)

    assert len(frame) == 2


def test_header_only_sheet_returns_empty_dataframe_with_no_rows(tmp_path):
    file_path = tmp_path / "sample.xlsx"
    workbook = Workbook()
    workbook.remove(workbook.active)
    for sheet_name in SheetRegistry.all_sheets():
        worksheet = workbook.create_sheet(sheet_name)
        worksheet.append(["Kod", "Ad"])
    workbook.save(file_path)

    reader = DataFrameReader(ExcelReader(file_path))
    frame = reader.read_sheet(SheetRegistry.SOMSAN_HMD_YRM)

    assert list(frame.columns) == ["Kod", "Ad"]
    assert len(frame) == 0
