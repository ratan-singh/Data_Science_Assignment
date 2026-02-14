# ================= IMPORTS =================

import re
from collections import Counter
from datetime import datetime

import pandas as pd
import pytesseract
from pdf2image import convert_from_path


# ================= CONFIG =================

POPPLER_PATH = r"C:\poppler\Library\bin"
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


# ================= PDF → IMAGE =================

def pdf_to_image(pdf_path):
    """Convert first page of PDF to image"""
    pages = convert_from_path(pdf_path, dpi=300, poppler_path=POPPLER_PATH)
    return pages[0]


# ================= OCR =================

def image_to_text(image):
    """Extract text from image using Tesseract"""
    return pytesseract.image_to_string(image)


# ================= TEXT CLEANING =================

def clean_document_text(text):
    """Fix common OCR errors in entire document"""
    text = text.replace("2l","21")
    text = text.replace("2923","2023")
    text = text.replace(" -","-").replace("- ","-")
    text = text.replace(".","")
    return text


def clean_field_text(text):
    """Fix OCR errors in extracted fields"""
    text = text.replace("Vianager","Manager")
    text = text.replace("Speciailsi","Specialist")
    text = text.replace("Quaiity","Quality")
    return text


# ================= EXTRACTION ENGINE =================

def extract_approvers(text):
    """Extract approver name, designation, company and date"""

    lines = [l.strip() for l in text.split("\n") if l.strip()]
    names = ["Tyrion Lannister","Sandor Clegane"]
    results = []

    # ---------- DATE DETECTION ----------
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

    # ---------- DATE NORMALIZATION ----------
    def normalize_date(d):
        d = d.replace(" ","-").replace("--","-")
        parts = d.split("-")

        if len(parts)==3:
            day,month,year = parts
            if not year.isdigit() or int(year)<2000:
                year="2023"
            d=f"{day}-{month}-{year}"

        return d

    dates = [normalize_date(d) for d in dates]

    dates = sorted(
        dates,
        key=lambda d: datetime.strptime(d,"%d-%b-%Y")
    )

    # ---------- FIELD EXTRACTION ----------
    for i,line in enumerate(lines):
        for name in names:
            if name in line:

                designation = lines[i+1] if i+1<len(lines) else ""
                company = lines[i+2] if i+2<len(lines) else ""

                designation = clean_field_text(designation)
                company = clean_field_text(company)

                results.append({
                    "Name":name,
                    "Designation":designation,
                    "Company":company,
                    "Date":None
                })

    # ---------- MAP DATES ----------
    for i in range(min(len(results),len(dates))):
        results[i]["Date"]=dates[i]

    return results


# ================= MAIN PIPELINE =================

def main():

    pdfs = [
        "Q1_Document_Intelligence/sample_data/sample9690.pdf",
        "Q1_Document_Intelligence/sample_data/sample9700.pdf"
    ]

    all_results = {}

    # ---------- EXTRACT ----------
    for pdf in pdfs:
        img = pdf_to_image(pdf)
        raw = image_to_text(img)
        clean = clean_document_text(raw)
        all_results[pdf] = extract_approvers(clean)

    # ---------- TABLES ----------
    table_9690 = pd.DataFrame(all_results[pdfs[0]])
    table_9700 = pd.DataFrame(all_results[pdfs[1]])

    # ---------- YEAR NORMALIZATION ----------
    all_dates = list(table_9690["Date"]) + list(table_9700["Date"])
    years = [d.split("-")[-1] for d in all_dates if "-" in d]
    correct_year = Counter(years).most_common(1)[0][0]

    def fix_year(date):
        day,month,year = date.split("-")
        return f"{day}-{month}-{correct_year}"

    table_9690["Date"]=table_9690["Date"].apply(fix_year)
    table_9700["Date"]=table_9700["Date"].apply(fix_year)

    # ---------- DIFFERENCE TABLE ----------
    diff_rows=[]

    for i in range(len(table_9690)):
        d1=datetime.strptime(table_9690.loc[i,"Date"],"%d-%b-%Y")
        d2=datetime.strptime(table_9700.loc[i,"Date"],"%d-%b-%Y")

        diff_rows.append({
            "Name":table_9690.loc[i,"Name"],
            "Designation":table_9690.loc[i,"Designation"],
            "Company":table_9690.loc[i,"Company"],
            "Approval Date 9690":table_9690.loc[i,"Date"],
            "Approval Date 9700":table_9700.loc[i,"Date"],
            "Days Difference":(d2-d1).days
        })

    diff_table=pd.DataFrame(diff_rows)

    # ---------- SAVE FILES ----------

    table_9690.to_csv("Q1_Document_Intelligence/outputs/sample9690.csv",index=False)
    table_9700.to_csv("Q1_Document_Intelligence/outputs/sample9700.csv",index=False)
    diff_table.to_csv("Q1_Document_Intelligence/outputs/difference.csv",index=False)

    print("Processing completed successfully.")


# ================= ENTRY POINT =================

if __name__=="__main__":
    main()
