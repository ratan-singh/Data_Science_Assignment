import os

# --- SYSTEM CONFIGURATION ---
POPPLER_PATH = r"C:\poppler\Library\bin"
TESSERACT_CMD = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# --- PROJECT CONFIGURATION ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FOLDER = os.path.join(BASE_DIR, "sample_data")
OUTPUT_FOLDER = os.path.join(BASE_DIR, "outputs")
CSV_FILENAME = "milling_notes_extraction.csv"