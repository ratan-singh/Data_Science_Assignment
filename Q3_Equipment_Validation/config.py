import os

# --- SYSTEM CONFIGURATION ---
POPPLER_PATH = r"C:\poppler\Library\bin"
TESSERACT_CMD = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# --- PROJECT CONFIGURATION ---
# Base directory relative to this config file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FOLDER = os.path.join(BASE_DIR, "sample_data")
OUTPUT_FOLDER = os.path.join(BASE_DIR, "outputs")
CSV_FILENAME = "equipment_validation_results.csv"

TARGET_EQUIPMENTS = [
    "Gas Chromatography-Mass Spectrometry (GC-MS)",
    "Differential Scanning Calorimeter (DSC)",
    "Dissolution Tester"
]