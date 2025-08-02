import pandas as pd
from datetime import datetime
import re

class DataTypeDetector:
    def __init__(self):
        pass

    def analyze_column(self, data: pd.Series):
        """Main method to detect type of column data with confidence scores."""
        sample_values = data.dropna().astype(str).head(50).tolist()  # Sample up to 50 non-null entries
        
        is_date, date_score = self.detect_date_format(sample_values)
        is_number, num_score = self.detect_number_format(sample_values)
        is_string, str_score, subtype = self.classify_string_type(sample_values)

        # Choose best match by highest score
        types = {
            "date": date_score,
            "number": num_score,
            "string": str_score
        }
        best_type = max(types, key=types.get)

        return {
            "type": best_type,
            "confidence": types[best_type],
            "string_subtype": subtype if best_type == "string" else None
        }

    def detect_date_format(self, values):
        date_patterns = [
            r'\d{4}-\d{2}-\d{2}',      # YYYY-MM-DD
            r'\d{2}/\d{2}/\d{4}',      # MM/DD/YYYY or DD/MM/YYYY
            r'\d{2}-\d{2}-\d{4}',      # DD-MM-YYYY
            r'\d{4}/\d{2}/\d{2}',      # YYYY/MM/DD
        ]
        match_count = 0
        for val in values:
            for pattern in date_patterns:
                if re.match(pattern, val.strip()):
                    match_count += 1
                    break
        score = match_count / len(values) if values else 0
        return score > 0.6, score

    def detect_number_format(self, values):
        match_count = 0
        for val in values:
            val = val.replace(",", "").replace("$", "").replace("€", "").strip()
            try:
                float(val)
                match_count += 1
            except ValueError:
                continue
        score = match_count / len(values) if values else 0
        return score > 0.6, score

    def classify_string_type(self, values):
        keywords = {
            "account": ["account", "ledger", "balance", "ref"],
            "company": ["company", "ltd", "inc", "corp", "llc"],
            "description": ["desc", "note", "remarks", "memo"],
            "address": ["street", "road", "avenue", "city", "zipcode"]
        }
        combined_text = " ".join(values).lower()
        counts = {k: sum(kw in combined_text for kw in v) for k, v in keywords.items()}
        subtype = max(counts, key=counts.get) if counts else "generic"
        score = 1.0  # Default full confidence if not a date or number
        return True, score, subtype