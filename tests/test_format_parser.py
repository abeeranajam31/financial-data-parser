
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.core.format_parser import FormatParser

parser = FormatParser()

# Amount parsing examples
print(parser.parse_amount("$1,234.56"))        # → 1234.56
print(parser.parse_amount("€1.234,56"))        # → 1234.56
print(parser.parse_amount("₹1,23,456.78"))     # → 123456.78
print(parser.parse_amount("(1,234.56)"))       # → -1234.56
print(parser.parse_amount("2.5M"))             # → 2500000.0
print(parser.parse_amount("1234.56-"))         # → -1234.56

# Date parsing examples
print(parser.parse_date("03/15/2024"))         # → datetime object
print(parser.parse_date("15/03/2024"))         # → datetime object
print(parser.parse_date("Q1-24"))              # → 2024-01-01
print(parser.parse_date("44927"))              # → 2023-01-01
print(parser.parse_date("March 2024"))         # → 2024-03-01