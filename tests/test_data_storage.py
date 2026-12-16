import pandas as pd

from src.core.data_storage import FinancialDataStore


def _sample_store():
    df = pd.DataFrame({
        "Date": ["2024-01-01", "2024-01-02", "2024-01-02", "2024-01-03"],
        "Category": ["Utilities", "Rent", "Utilities", "Rent"],
        "Amount": [100, 500, 150, 550],
        "Quantity": [1, 1, 2, 1]
    })
    column_types = {
        "Date": {"type": "date"},
        "Category": {"type": "string", "string_subtype": "category"},
        "Amount": {"type": "number"},
        "Quantity": {"type": "number"}
    }
    store = FinancialDataStore()
    store.add_dataset("January_Expenses", df, column_types)
    return store


def test_add_dataset():
    store = _sample_store()
    assert "January_Expenses" in store.data


def test_query_by_criteria():
    store = _sample_store()
    filtered = store.query_by_criteria("January_Expenses", {"Category": "Utilities"})
    assert len(filtered) == 2
    assert (filtered["Category"] == "Utilities").all()


def test_aggregate_data():
    store = _sample_store()
    agg = store.aggregate_data(
        "January_Expenses",
        group_by=["Category"],
        measures={"Amount": "sum", "Quantity": "mean"}
    )
    assert len(agg) == 2
    assert "Amount" in agg.columns


def test_save_dataset(tmp_path):
    store = _sample_store()
    store.save_dataset("January_Expenses", str(tmp_path))
    assert (tmp_path / "January_Expenses.csv").exists()
