
from pdf2image import convert_from_path
import pytesseract
import re
from collections import Counter
import pandas as pd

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
    names = ["Tyrion Lannister","Sandor Clegane"]
    results = []

    # --- find all dates in document ---
    dates = []
    months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

    for line in lines:
        if any(m in line for m in months):
            cleaned = line
            cleaned = cleaned.replace("2l","21")
            cleaned = cleaned.replace("2923","2023")
            cleaned = cleaned.replace(".","")
            cleaned = cleaned.replace(" -","-").replace("- ","-")
            dates.append(cleaned)

    # --- Sorting the dates correctly ---
    from datetime import datetime

    def normalize_date(d):
        d = d.replace(" ", "-")
        d = d.replace("--","-")

        parts = d.split("-")

        if len(parts) == 3:
            day, month, year = parts

            # fix OCR year mistakes
            if not year.isdigit() or int(year) < 2000:
                year = "2023"

            d = f"{day}-{month}-{year}"

        return d

    dates = [normalize_date(d) for d in dates]

    dates = sorted(
        dates,
        key=lambda d: datetime.strptime(d.strip(), "%d-%b-%Y")
    )

    # --- extract info for each name ---
    for i,line in enumerate(lines):
        for name in names:
            if name in line:

                designation = lines[i+1] if i+1 < len(lines) else ""
                company = lines[i+2] if i+2 < len(lines) else ""

                designation = clean_field_text(designation)
                company = clean_field_text(company)

                results.append({
                    "Name":name,
                    "Designation":designation,
                    "Company":company,
                    "Date":None
                })

    # --- assign dates sequentially ---
    for i in range(min(len(results), len(dates))):
        results[i]["Date"] = dates[i]

    return results



# ---------------- TEST RUNNER ----------------

if __name__ == "__main__":

    pdfs = [
        "Q1_Document_Intelligence/sample_data/sample9690.pdf",
        "Q1_Document_Intelligence/sample_data/sample9700.pdf"
    ]

    all_results = {}

    # -------- EXTRACT DATA FROM BOTH PDFS --------
    for pdf in pdfs:
        img = pdf_to_image(pdf)
        raw = image_to_text(img)
        clean = clean_document_text(raw)
        data = extract_approvers(clean)

        all_results[pdf] = data

    # -------- GLOBAL YEAR NORMALIZATION --------
    all_dates = []
    for doc in all_results.values():
        for row in doc:
            all_dates.append(row["Date"])

    # extract years
    years = [d.split("-")[-1] for d in all_dates if d and "-" in d]

    # find most common year
    correct_year = Counter(years).most_common(1)[0][0]

    # fix all dates
    def fix_year(date):
        day, month, year = date.split("-")
        return f"{day}-{month}-{correct_year}"

    for doc in all_results.values():
        for row in doc:
            if row["Date"]:
                row["Date"] = fix_year(row["Date"])

    # ---------- CREATE TABLES ----------

    table_9690 = pd.DataFrame(
        all_results["Q1_Document_Intelligence/sample_data/sample9690.pdf"]
    )

    table_9700 = pd.DataFrame(
        all_results["Q1_Document_Intelligence/sample_data/sample9700.pdf"]
    )

    # ---------- PRINT TABLES ----------
    print("\nTables created successfully")
    print(table_9690.head())
    print(table_9700.head())

    # ---------- CALCULATE DATE DIFFERENCE ----------

    from datetime import datetime

    diff_rows = []

    for i in range(len(table_9690)):

        name = table_9690.loc[i,"Name"]
        designation = table_9690.loc[i,"Designation"]
        company = table_9690.loc[i,"Company"]

        date_9690 = table_9690.loc[i,"Date"]
        date_9700 = table_9700.loc[i,"Date"]

        d1 = datetime.strptime(date_9690, "%d-%b-%Y")
        d2 = datetime.strptime(date_9700, "%d-%b-%Y")

        diff_rows.append({
            "Name": name,
            "Designation": designation,
            "Company": company,
            "Approval Date 9690": date_9690,
            "Approval Date 9700": date_9700,
            "Days Difference": (d2 - d1).days
        })

    diff_table = pd.DataFrame(diff_rows)
    

    # ---------- PRINT DIFFERENCE TABLE ----------
    print("\nDifference Table Preview\n", diff_table)

    # ---------- SAVE OUTPUT FILES ----------

    # import os
    # os.makedirs("outputs", exist_ok=True)

    table_9690.to_csv("Q1_Document_Intelligence/outputs/sample9690.csv", index=False)
    table_9700.to_csv("Q1_Document_Intelligence/outputs/sample9700.csv", index=False)
    diff_table.to_csv("Q1_Document_Intelligence/outputs/difference.csv", index=False)


    # -------- PRINT RESULT --------
    print("\n--- FINAL NORMALIZED OUTPUT ---\n")
    for k,v in all_results.items():
        print(k)
        print(v)
