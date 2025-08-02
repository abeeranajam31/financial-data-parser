import os
import pandas as pd

from src.core.excel_processor import ExcelProcessor
from src.core.type_detector import DataTypeDetector
from src.core.data_storage import FinancialDataStore

# Paths
input_files = [
    "/Users/apple/Downloads/financial-data-parser/data/sample/KH_Bank.XLSX",
    "/Users/apple/Downloads/financial-data-parser/data/sample/Customer_Ledger_Entries_FULL.xlsx"
]

output_dir = "/Users/apple/Downloads/financial-data-parser/data/processed"

# Initialize components
excel_processor = ExcelProcessor()
detector = DataTypeDetector()
store = FinancialDataStore()

# Load Excel files
excel_processor.load_files(input_files)

# Process each sheet from each file
for file_path, file_content in excel_processor.workbooks.items():
    for sheet_name, df in file_content['sheets'].items():
        if df.empty:
            continue  # Skip empty sheets

        # Detect column types
        column_types = {
            col: detector.analyze_column(df[col])
            for col in df.columns
        }

        # Build dataset name like "KH_Bank_Sheet1"
        base_name = os.path.splitext(os.path.basename(file_path))[0]
        dataset_name = f"{base_name}_{sheet_name.replace(' ', '_')}"

        # Add to store
        store.add_dataset(dataset_name, df, column_types)

# Save all datasets to disk
for dataset_name in store.data:
    store.save_dataset(dataset_name, output_dir)