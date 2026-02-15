
import os
from pdf2image import convert_from_path
import pytesseract

# Path to poppler binaries
POPPLER_PATH = r"C:\poppler\Library\bin"

# Path to Tesseract executable
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def load_pdf_files(folder_path):
    
    pdfs = []

    for file in os.listdir(folder_path):
        if file.lower().endswith(".pdf"):
            pdfs.append(os.path.join(folder_path, file))

    return pdfs


def pdf_to_image(pdf_path):
    
    pages = convert_from_path(
        pdf_path,
        dpi=300,
        poppler_path=POPPLER_PATH
    )

    return pages[0]

def image_to_text(image):
    
    return pytesseract.image_to_string(image)

# Cleaning function to fix predictable OCR errors
def clean_document_text(text):

    text = text.replace("2l", "21")     
    text = text.replace("2923", "2023") 
    text = text.replace(" -", "-").replace("- ", "-")
    text = text.replace(".", "")

    return text

# Function to extract approver info from cleaned text
def extract_approvers(text):

    lines = [l.strip() for l in text.split("\n") if l.strip()]

    names = ["Tyrion Lannister", "Sandor Clegane"]
    results = []

    # --- detect dates ---
    dates = []
    months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

    for line in lines:
        if any(m in line for m in months):
            dates.append(line)

    # --- extract info for each name ---
    for i, line in enumerate(lines):
        for name in names:
            if name in line:

                designation = lines[i+1] if i+1 < len(lines) else ""
                company = lines[i+2] if i+2 < len(lines) else ""

                results.append({
                    "Name": name,
                    "Designation": designation,
                    "Company": company,
                    "Date": None
                })

    # --- assign dates sequentially ---
    for i in range(min(len(results), len(dates))):
        results[i]["Date"] = dates[i]

    return results


def main():

    data_folder = "Q3_Equipment_Validation/sample_data"
    pdf_files = load_pdf_files(data_folder)

    print("Processing PDFs...\n")

    for pdf in pdf_files:

        img = pdf_to_image(pdf)
        raw = image_to_text(img)
        text = clean_document_text(raw)


        print("=" * 50)
        print(f"FILE: {pdf}\n")
        data = extract_approvers(text)

        print(data)
  
        print("=" * 50)


if __name__ == "__main__":
    main()
