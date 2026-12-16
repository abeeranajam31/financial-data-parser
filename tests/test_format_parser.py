import pytest

from src.core.format_parser import FormatParser


def test_parse_amount_usd():
    parser = FormatParser()
    assert parser.parse_amount("$1,234.56") == 1234.56


@pytest.mark.xfail(reason="Known issue: European format not fully supported yet")
def test_parse_amount_euro():
    parser = FormatParser()
    assert parser.parse_amount("\u20ac1.234,56") == 1234.56


def test_parse_amount_inr():
    parser = FormatParser()
    assert parser.parse_amount("\u20b91,23,456.78") == 123456.78


def test_parse_amount_parentheses_negative():
    parser = FormatParser()
    assert parser.parse_amount("(1,234.56)") == -1234.56


def test_parse_amount_abbreviation():
    parser = FormatParser()
    assert parser.parse_amount("2.5M") == 2500000.0


def test_parse_amount_trailing_negative():
    parser = FormatParser()
    assert parser.parse_amount("1234.56-") == -1234.56


def test_parse_date_us():
    parser = FormatParser()
    result = parser.parse_date("03/15/2024")
    assert result is not None
    assert result.year == 2024


def test_parse_date_quarter():
    parser = FormatParser()
    result = parser.parse_date("Q1-24")
    assert result is not None
    assert result.month == 1
    assert result.year == 2024


def test_parse_date_excel_serial():
    parser = FormatParser()
    result = parser.parse_date("44927")
    assert result is not None


def test_parse_date_month_year():
    parser = FormatParser()
    result = parser.parse_date("March 2024")
    assert result is not None
    assert result.month == 3
