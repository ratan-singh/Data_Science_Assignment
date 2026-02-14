"""
Document Extraction Assignment
Step 3: Basic Information Extraction

This version supports:
- PDF → Image conversion
- OCR text extraction
- Basic approver data parsing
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


def extract_approvers(text):
    """
    Basic extraction of approver names and nearby fields
    """
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    names = ["Tyrion Lannister", "Sandor Clegane"]

    results = []

    for i, line in enumerate(lines):
        for name in names:
            if name in line:
                designation = lines[i+1] if i+1 < len(lines) else ""
                company = lines[i+2] if i+2 < len(lines) else ""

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
    text = image_to_text(img)

    print("\n--- OCR TEXT ---\n")
    print(text)

    data = extract_approvers(text)

    print("\n--- EXTRACTED DATA ---\n")
    print(data)
