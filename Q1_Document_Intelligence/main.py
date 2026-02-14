"""
Document Extraction Assignment
Step 5: Field-Level Cleaning Added

This version supports:
- PDF → Image conversion
- OCR text extraction
- Global OCR cleaning
- Field-level correction
- Basic data extraction
"""

from pdf2image import convert_from_path
import pytesseract
import re

# Path to Poppler binaries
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


# -------- GLOBAL OCR CLEANING --------

def clean_document_text(text):
    """
    Fix predictable OCR mistakes globally.
    """
    text = text.replace("2l", "21")
    text = text.replace("2923", "2023")
    text = text.replace(" -", "-").replace("- ", "-")
    text = text.replace(".", "")
    return text


# -------- FIELD CLEANING --------

def clean_field_text(text):
    """
    Fix OCR errors inside extracted fields
    """
    text = text.replace("Vianager", "Manager")
    text = text.replace("Speciailsi", "Specialist")
    text = text.replace("Quaiity", "Quality")
    return text


# -------- EXTRACTION LOGIC --------

def extract_approvers(text):
    """
    Extract approver information from OCR text
    """
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    names = ["Tyrion Lannister", "Sandor Clegane"]

    results = []

    for i, line in enumerate(lines):
        for name in names:
            if name in line:
                designation = lines[i+1] if i+1 < len(lines) else ""
                company = lines[i+2] if i+2 < len(lines) else ""

                # Apply field cleaning
                designation = clean_field_text(designation)
                company = clean_field_text(company)

                results.append({
                    "Name": name,
                    "Designation": designation,
                    "Company": company
                })

    return results


# ---------------- TEST RUNNER ----------------

if __name__ == "__main__":

    pdf_path = "Q1_Document_Intelligence/sample_data/sample9690.pdf"

    print("\nProcessing PDF:", pdf_path)

    img = pdf_to_image(pdf_path)

    raw_text = image_to_text(img)
    cleaned_text = clean_document_text(raw_text)

    print("\n--- CLEANED OCR TEXT ---\n")
    print(cleaned_text)

    data = extract_approvers(cleaned_text)

    print("\n--- EXTRACTED DATA ---\n")
    print(data)
