import os
from pdf2image import convert_from_path
import pytesseract
from config import POPPLER_PATH, TESSERACT_CMD

# Initialize Tesseract executable
pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD

def extract_text_from_pdf(file_path, page_num):
    """
    Converts a specific page of a PDF to an image and extracts text using Tesseract OCR.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
        
    pages = convert_from_path(
        file_path, 
        dpi=300, 
        first_page=page_num, 
        last_page=page_num, 
        poppler_path=POPPLER_PATH
    )
    
    # PSM 6 assumes a single uniform block of text
    raw_text = pytesseract.image_to_string(pages[0], config='--psm 6')
    
    return raw_text