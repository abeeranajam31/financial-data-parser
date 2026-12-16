import os

import pandas as pd

from config.settings import INPUT_DIR
from src.core.type_detector import DataTypeDetector


def test_analyze_column_types():
    file_path = os.path.join(INPUT_DIR, "KH_Bank.XLSX")
    df = pd.read_excel(file_path, sheet_name="Sheet1")
    detector = DataTypeDetector()

    for col in df.columns:
        result = detector.analyze_column(df[col])
        assert "type" in result
        assert "confidence" in result
        assert result["type"] in ("date", "number", "string")
