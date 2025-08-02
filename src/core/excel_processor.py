# Required libraries
import pandas as pd
import openpyxl
import numpy as np
import sqlite3
import re
from datetime import datetime
from decimal import Decimal
import locale


class ExcelProcessor:
    def __init__(self):
        self.workbooks = {}  # Dictionary to store file name and sheet dataframes
        self.file_paths = []

    def load_files(self, file_paths):
        """Load all Excel files and store sheets as dataframes."""
        self.file_paths = file_paths
        for path in file_paths:
            try:
                xls = pd.ExcelFile(path, engine='openpyxl')
                self.workbooks[path] = {
                    'sheets': {sheet: xls.parse(sheet) for sheet in xls.sheet_names},
                    'sheet_names': xls.sheet_names
                }
                print(f"Loaded '{path}' with sheets: {xls.sheet_names}")
            except Exception as e:
                print(f"Error loading {path}: {e}")

    def get_sheet_info(self):
        """Display sheet names, dimensions, and column names for all files."""
        for file, data in self.workbooks.items():
            print(f"\n--- File: {file} ---")
            for sheet_name, df in data['sheets'].items():
                print(f"Sheet: {sheet_name}")
                print(f" - Rows: {df.shape[0]}, Columns: {df.shape[1]}")
                print(f" - Column Names: {list(df.columns)}")

    def extract_data(self, sheet_name):
        """Extract data from a specific sheet across all files."""
        extracted = {}
        for file, data in self.workbooks.items():
            if sheet_name in data['sheets']:
                extracted[file] = data['sheets'][sheet_name]
            else:
                print(f"Sheet '{sheet_name}' not found in file: {file}")
        return extracted

    def preview_data(self, rows=5):
        """Preview top rows from each sheet in each file."""
        for file, data in self.workbooks.items():
            print(f"\n== File: {file} ==")
            for sheet_name, df in data['sheets'].items():
                print(f"\n-- Sheet: {sheet_name} --")
                print(df.head(rows))