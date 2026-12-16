from config.settings import INPUT_FILES
from src.core.excel_processor import ExcelProcessor


def test_load_files():
    processor = ExcelProcessor()
    processor.load_files(INPUT_FILES)
    assert len(processor.workbooks) > 0, "No workbooks were loaded"


def test_get_sheet_info(capsys):
    processor = ExcelProcessor()
    processor.load_files(INPUT_FILES)
    processor.get_sheet_info()
    captured = capsys.readouterr()
    assert "Sheet:" in captured.out


def test_preview_data(capsys):
    processor = ExcelProcessor()
    processor.load_files(INPUT_FILES)
    processor.preview_data()
    captured = capsys.readouterr()
    assert len(captured.out) > 0
