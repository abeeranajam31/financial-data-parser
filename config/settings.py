import os

# ── Base Paths ───────────────────────────────────────────────────────────────
BASE_DIR = os.environ.get(
    "LEDGER_LAB_BASE_DIR",
    os.path.abspath(os.path.join(os.path.dirname(__file__), "..")),
)

INPUT_DIR = os.environ.get(
    "LEDGER_LAB_INPUT_DIR",
    os.path.join(BASE_DIR, "data", "sample"),
)

OUTPUT_DIR = os.environ.get(
    "LEDGER_LAB_OUTPUT_DIR",
    os.path.join(BASE_DIR, "data", "processed"),
)

# ── Input Files ──────────────────────────────────────────────────────────────
# Comma-separated list of Excel files to process.  When the env-var is unset
# the default sample files shipped with the repo are used.
_default_files = os.path.join(INPUT_DIR, "KH_Bank.XLSX") + "," + os.path.join(
    INPUT_DIR, "Customer_Ledger_Entries_FULL.xlsx"
)
INPUT_FILES = os.environ.get("LEDGER_LAB_INPUT_FILES", _default_files).split(",")

# ── Processing Options ───────────────────────────────────────────────────────
# Maximum number of sample values the type detector inspects per column.
TYPE_DETECT_SAMPLE_SIZE = int(
    os.environ.get("LEDGER_LAB_TYPE_DETECT_SAMPLE_SIZE", "50")
)

# Minimum confidence threshold to accept a detected type (0.0 – 1.0).
TYPE_DETECT_THRESHOLD = float(
    os.environ.get("LEDGER_LAB_TYPE_DETECT_THRESHOLD", "0.6")
)

# Number of preview rows shown by ExcelProcessor.preview_data().
PREVIEW_ROWS = int(os.environ.get("LEDGER_LAB_PREVIEW_ROWS", "5"))

# ── Logging ──────────────────────────────────────────────────────────────────
LOG_LEVEL = os.environ.get("LEDGER_LAB_LOG_LEVEL", "INFO")
