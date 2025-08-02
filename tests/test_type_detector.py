import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# file_paths = [, "/Users/apple/Downloads/financial-data-parser/data/sample/Customer_Ledger_Entries_FULL.xlsx"]


from src.core.type_detector import DataTypeDetector
import pandas as pd




df = pd.read_excel("/Users/apple/Downloads/financial-data-parser/data/sample/KH_Bank.XLSX", sheet_name="Sheet1")
detector = DataTypeDetector()

for col in df.columns:
    result = detector.analyze_column(df[col])
    print(f"{col}: {result['type']} (confidence={result['confidence']:.2f}) | Subtype: {result['string_subtype']}")