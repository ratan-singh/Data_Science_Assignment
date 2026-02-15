# 📄 Document Intelligence Pipeline — Assignment Solution

This project implements an end-to-end **Document Intelligence System** that extracts structured data from PDF documents, cleans OCR noise, validates data, and produces analytical outputs.

Developed as part of a Data Scientist assignment.

---

## Overview

The system automatically:

1. Converts PDF → Image
2. Extracts text using OCR
3. Cleans OCR noise
4. Extracts approver information
5. Detects and normalizes dates
6. Generates structured tables
7. Calculates approval time differences
8. Exports results to CSV

---

## Problem Statement

Given PDF batch record reports, extract:

- Name  
- Designation  
- Company  
- Date of Approval  

For two documents:

- Sample-9690
- Sample-9700

Then compute:

> Approval time difference between documents for each approver.

---

## 🏗 System Architecture

PDF
↓
Image Conversion
↓
OCR Extraction
↓
Noise Cleaning
↓
Information Extraction
↓
Date Validation
↓
Dataset Normalization
↓
Structured Tables
↓
Analytics Layer
↓
CSV Output

---

## 📂 Project Structure

repo/
│
├── Q1_Document_Intelligence/
│ ├── main.py
│ ├── sample_data/
│ └── outputs/
│
└── README.md


---

## ⚙️ Installation

### 1️⃣ Install Dependencies
```bash
pip install pandas pytesseract pdf2image pillow

2️⃣ Install System Tools
Install Poppler

Download → https://github.com/oschwartz10612/poppler-windows/releases

Set path in code:
POPPLER_PATH = r"C:\poppler\Library\bin"

Install Tesseract OCR

Download → https://github.com/tesseract-ocr/tesseract

Set path in code:
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

▶️ How to Run

From project root:
python Q1_Document_Intelligence/main.py

📊 Output Files

Generated automatically inside:
outputs/

Files:

File	            Description
sample9690.csv	    Extracted table for document 1
sample9700.csv	    Extracted table for document 2
difference.csv	    Approval time difference analysis

📈 Example Output

Name	Designation	    Company	    Date

And difference table:
| Name | Approval Date 9690 | Approval Date 9700 | Days Difference |


🧩 Key Engineering Features

✔ Robust OCR cleaning
✔ Date normalization logic
✔ Fault-tolerant parsing
✔ Dataset-level validation
✔ Automatic directory creation
✔ Structured DataFrames
✔ Modular architecture


🧪 Edge Cases Handled

✔ The system gracefully handles:

✔ OCR misread characters

✔ Incorrect year detection

✔ Missing separators

✔ Extra punctuation

✔ Misaligned fields

✔ Noisy text blocks


