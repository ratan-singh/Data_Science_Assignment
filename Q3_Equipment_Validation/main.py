
import os
from pdf2image import convert_from_path

# Path to poppler binaries
POPPLER_PATH = r"C:\poppler\Library\bin"


def load_pdf_files(folder_path):
    """
    Automatically load all PDF files from folder
    """
    pdfs = []

    for file in os.listdir(folder_path):
        if file.lower().endswith(".pdf"):
            pdfs.append(os.path.join(folder_path, file))

    return pdfs


def pdf_to_image(pdf_path):
    """
    Convert first page of PDF into image
    """
    pages = convert_from_path(
        pdf_path,
        dpi=300,
        poppler_path=POPPLER_PATH
    )

    return pages[0]


def main():

    data_folder = "Q3_Equipment_Validation/sample_data"
    pdf_files = load_pdf_files(data_folder)

    print("Processing PDFs...\n")

    for pdf in pdf_files:

        img = pdf_to_image(pdf)

        print(f"Converted → {pdf}")


if __name__ == "__main__":
    main()
