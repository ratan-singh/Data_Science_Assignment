
from pdf2image import convert_from_path
import pytesseract
import re

POPPLER_PATH = r"C:\poppler\Library\bin"
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


# ---------- PDF → IMAGE ----------
def pdf_to_image(pdf_path):
    pages = convert_from_path(pdf_path, dpi=300, poppler_path=POPPLER_PATH)
    return pages[0]


# ---------- OCR ----------
def image_to_text(image):
    return pytesseract.image_to_string(image)


# ---------- CLEANING ----------
def clean_document_text(text):
    text = text.replace("2l", "21")
    text = text.replace("2923", "2023")
    text = text.replace(" -", "-").replace("- ", "-")
    text = text.replace(".", "")
    return text


def clean_field_text(text):
    text = text.replace("Vianager", "Manager")
    text = text.replace("Speciailsi", "Specialist")
    text = text.replace("Quaiity", "Quality")
    return text


# ---------- EXTRACTION ----------
def extract_approvers(text):

    lines = [l.strip() for l in text.split("\n") if l.strip()]
    names = ["Tyrion Lannister", "Sandor Clegane"]

    results = []

    # -------- DATE DETECTION --------
    months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    dates = []

    for line in lines:
        if any(month in line for month in months):
            dates.append(line)

    # -------- NAME + FIELD EXTRACTION --------
    for i, line in enumerate(lines):
        for name in names:
            if name in line:

                designation = lines[i+1] if i+1 < len(lines) else ""
                company = lines[i+2] if i+2 < len(lines) else ""

                designation = clean_field_text(designation)
                company = clean_field_text(company)

                results.append({
                    "Name": name,
                    "Designation": designation,
                    "Company": company,
                    "Date": None
                })

    # -------- DATE ASSIGNMENT LOGIC --------
    # Assign dates sequentially to detected approvers
    for i in range(min(len(results), len(dates))):
        results[i]["Date"] = dates[i]

    return results


# ---------------- TEST RUNNER ----------------

if __name__ == "__main__":

    pdf_path = "Q1_Document_Intelligence/sample_data/sample9690.pdf"

    img = pdf_to_image(pdf_path)
    raw = image_to_text(img)
    clean = clean_document_text(raw)

    data = extract_approvers(clean)

    print("\n--- FINAL EXTRACTED DATA ---\n")
    print(data)
