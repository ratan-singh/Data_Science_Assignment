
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

def main():

    data_folder = "Q3_Equipment_Validation/sample_data"
    pdf_files = load_pdf_files(data_folder)

    print("Processing PDFs...\n")

    for pdf in pdf_files:

        img = pdf_to_image(pdf)
        text = image_to_text(img)

        print("=" * 50)
        print(f"FILE: {pdf}\n")
        print(text[:500])   # print first 500 chars only
        print("=" * 50)


if __name__ == "__main__":
    main()
