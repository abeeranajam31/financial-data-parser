import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.core.excel_processor import ExcelProcessor# Define file paths
file_paths = ["/Users/apple/Downloads/financial-data-parser/data/sample/KH_Bank.XLSX", "/Users/apple/Downloads/financial-data-parser/data/sample/Customer_Ledger_Entries_FULL.xlsx"]

# Create processor and load files
processor = ExcelProcessor()
processor.load_files(file_paths)

# Display basic info
processor.get_sheet_info()

# Preview top 5 rows of all sheets
processor.preview_data()

# Extract specific sheet data (optional)
# extracted_data = processor.extract_data("Sheet1")