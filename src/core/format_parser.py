import re
from datetime import datetime, timedelta

import pandas as pd


class FormatParser:
    def __init__(self):
        self.abbreviations = {"K": 1e3, "M": 1e6, "B": 1e9}

    def parse_amount(self, value, detected_format=None):
        """Parses financial amount strings into float."""
        if pd.isna(value):
            return None
        value = str(value).strip()

        # Handle negative in parentheses
        if re.match(r'^\(.*\)$', value):
            value = '-' + value.strip("()")

        # Handle trailing negative (e.g., 1234.56-)
        if re.match(r'^[\d,\.]+-$', value):
            value = '-' + value[:-1]

        # Handle abbreviations (e.g., 1.2K, 3.5M)
        match = re.match(r'([\d,.]+)([KMB])$', value, re.IGNORECASE)
        if match:
            number, suffix = match.groups()
            try:
                return float(number.replace(",", "")) * self.abbreviations[suffix.upper()]
            except Exception:
                return None

        # Normalize and remove currency/locale symbols
        value = self.normalize_currency(value)

        # Try parsing with dot as decimal
        try:
            return float(value.replace(",", ""))
        except ValueError:
            pass

        # Try parsing European format (e.g. 1.234,56 -> 1234.56)
        value = value.replace(".", "").replace(",", ".")
        try:
            return float(value)
        except ValueError:
            return None

    def normalize_currency(self, value):
        """Remove currency symbols and whitespace."""
        value = re.sub(r'[₹$€£¥]', '', value)
        return value.strip()

    def parse_date(self, value, detected_format=None):
        """Parses diverse date formats."""
        if pd.isna(value):
            return None
        value = str(value).strip()

        # Excel serial number
        if re.match(r'^\d{5}$', value):
            try:
                base_date = datetime(1899, 12, 30)  # Excel's base date
                return base_date + timedelta(days=int(value))
            except Exception:
                return None

        # Known date formats
        known_formats = [
            "%m/%d/%Y", "%d/%m/%Y", "%Y-%m-%d", "%d-%b-%Y", "%b %Y", "%B %Y"
        ]
        for fmt in known_formats:
            try:
                return datetime.strptime(value, fmt)
            except ValueError:
                continue

        # Handle quarters: "Q1-24", "Quarter 1 2024"
        q_match = re.search(r'[Qq]([1-4])[-\s]?(20)?(\d{2}|\d{4})', value)
        if q_match:
            q = int(q_match.group(1))
            year = q_match.group(3)
            year = int("20" + year) if len(year) == 2 else int(year)
            month = 3 * (q - 1) + 1
            return datetime(year, month, 1)

        return None

    def handle_special_formats(self, value):
        """Placeholder for additional formats, e.g., JSON-encoded fields, encoded strings."""
        # Can be extended later
        return value
