# Step 1: Prepare sample data

import sys
import os

import pandas as pd
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.core.data_storage import FinancialDataStore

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

# Step 2: Add dataset
store = FinancialDataStore()
store.add_dataset("January_Expenses", df, column_types)

# Step 3: Query
filtered = store.query_by_criteria("January_Expenses", {"Category": "Utilities"})
print("\nFiltered Utilities:\n", filtered)

# Step 4: Aggregate
agg = store.aggregate_data(
    "January_Expenses",
    group_by=["Category"],
    measures={"Amount": "sum", "Quantity": "mean"}
)
print("\nAggregated Summary:\n", agg)