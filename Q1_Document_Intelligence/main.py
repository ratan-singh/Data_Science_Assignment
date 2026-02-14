"""
Document Extraction Assignment
Step 2: OCR integration

This module now supports:
- PDF to Image conversion
- Image to Text extraction
"""

from pdf2image import convert_from_path
import pytesseract

# Path to Poppler binaries (required by pdf2image)
POPPLER_PATH = r"C:\poppler\Library\bin"

# Path to Tesseract executable
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def pdf_to_image(pdf_path):
    """
    Converts first page of PDF into image
    """
    pages = convert_from_path(
        pdf_path,
        dpi=300,
        poppler_path=POPPLER_PATH
    )
    return pages[0]


def image_to_text(image):
    """
    Extract text from image using OCR
    """
    return pytesseract.image_to_string(image)


print("OCR module ready")
