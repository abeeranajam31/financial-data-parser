import pandas as pd
from collections import defaultdict
import os 
class FinancialDataStore:
    def __init__(self):
        self.data = {}         # Stores DataFrames
        self.indexes = {}      # Stores lookup indexes
        self.metadata = {}     # Column type info

    def add_dataset(self, name, df: pd.DataFrame, column_types: dict):
        """Store a DataFrame and build indexes."""
        self.data[name] = df
        self.metadata[name] = column_types
        self.indexes[name] = self.create_indexes(df, column_types)
        print(f"Dataset '{name}' added with columns: {list(df.columns)}")

    def create_indexes(self, df: pd.DataFrame, column_types: dict):
        """Build fast-access indexes for specific column types."""
        indexes = defaultdict(dict)
        for col, dtype in column_types.items():
            if dtype['type'] in ['date', 'number', 'string']:
                index = defaultdict(list)
                for i, val in df[col].items():
                    index[val].append(i)
                indexes[f"{col}_index"] = dict(index)
        return indexes

    def query_by_criteria(self, dataset_name, filters: dict):
        """
        Filter DataFrame rows by simple equality conditions.
        Example: {"Category": "Utilities", "Year": 2024}
        """
        df = self.data.get(dataset_name)
        if df is None:
            print(f"Dataset '{dataset_name}' not found.")
            return pd.DataFrame()

        query_df = df.copy()
        for col, val in filters.items():
            if col in df.columns:
                query_df = query_df[query_df[col] == val]
        return query_df

    def aggregate_data(self, dataset_name, group_by: list, measures: dict):
        """
        Perform aggregation.
        Example:
            group_by = ['Category']
            measures = {'Amount': 'sum', 'Quantity': 'mean'}
        """
        df = self.data.get(dataset_name)
        if df is None:
            print(f"Dataset '{dataset_name}' not found.")
            return pd.DataFrame()

        try:
            agg_result = df.groupby(group_by).agg(measures).reset_index()
            return agg_result
        except Exception as e:
            print(f"Aggregation error: {e}")
            return pd.DataFrame()
        


    import os

    def save_dataset(self, dataset_name, output_dir):
        """
        Save the processed dataset as a CSV in the output directory.
        """
        df = self.data.get(dataset_name)
        if df is None:
            print(f"Dataset '{dataset_name}' not found.")
            return

        # Ensure output directory exists
        os.makedirs(output_dir, exist_ok=True)

        # Save as CSV
        file_path = os.path.join(output_dir, f"{dataset_name}.csv")
        df.to_csv(file_path, index=False)
        print(f"Saved '{dataset_name}' to: {file_path}")