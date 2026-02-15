
import os


def load_pdf_files(folder_path):
    
    pdfs = []

    for file in os.listdir(folder_path):
        if file.lower().endswith(".pdf"):
            pdfs.append(os.path.join(folder_path, file))

    return pdfs


def main():

    data_folder = "Q3_Equipment_Validation/sample_data"

    pdf_files = load_pdf_files(data_folder)

    print("Detected PDF Files:\n")

    for pdf in pdf_files:
        print(pdf)


if __name__ == "__main__":
    main()
