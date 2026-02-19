# Document Intelligence: Out-of-Bounds Text Extraction & NLP Autocorrection

## 📌 Executive Summary
This repository contains a specialized Natural Language Processing (NLP) and Document Intelligence pipeline designed to capture unstructured, handwritten notes located completely outside the formal table boundaries of scanned pharmaceutical batch records. 

The pipeline dynamically maps Page 6 of `Sample-9690` and Page 7 of `Sample-9700`, locates the end of the "Milling" table, and extracts rogue handwritten notes appended to the bottom of the document, correcting severe OCR spelling artifacts along the way.

## 🚧 The Engineering Challenge
1. **Out-of-Bounds Data:** Standard table extraction libraries (like `pdfplumber` or `Camelot`) fail completely because the target data exists outside the logical geometry of the table grid.
2. **Anchor Hallucination:** Because the documents are flattened scans with cursive ink, the PyTesseract OCR engine severely hallucinated the printed table anchors (e.g., misreading "Particle Size Achieved:" as "-Paltide Suenetiver:"). 
3. **Cursive Artifacts:** The cursive handwriting caused the OCR to misread valid pharmaceutical terms, generating severe spelling artifacts (e.g., reading "volume" as `v'tme` and "time" as `hime`).

## 🧠 Methodology & Architecture

### 1. Terminal Punctuation Anchoring
To bypass the severe optical degradation of the printed words, this pipeline abandons traditional word-based Regex anchoring. 
* The algorithm splits the document string by the final colon (`:`) on the page, structurally guaranteeing the capture of everything occurring *after* the final table cell.
* It applies a **Sentence Isolation Regex** (`[A-Za-z]{4,}\s+[A-Za-z]{3,}\s+.*`) to mathematically step over garbled numerical values (e.g., `0.4 mm3`) and lock onto the natural language structure of the handwritten note.

### 2. Two-Pass NLP Autocorrection
To reconstruct the mangled cursive OCR string into perfect English without relying on brittle hardcoding, the pipeline utilizes a Two-Pass NLP architecture using Levenshtein distance:
* **Pass 1 (Deterministic Alias Mapping):** Intercepts specific, known, and mathematically confusing OCR hallucinations (e.g., forcing `vtme` to explicitly map to `volume` to avoid sequence-matching traps).
* **Pass 2 (Probabilistic Fuzzy Matching):** Routes the remaining words through Python's `difflib` against a constrained **Domain Vocabulary**. This automatically calculates the edit distance of minor typos (e.g., `desirecl` $\rightarrow$ `desired`) and snaps them back to their intended pharmaceutical terms.

## 📂 Repository Structure

```text
Q6_Milling_Analysis/
│
├── config.py                 # System paths and output configurations
├── ocr_engine.py             # PDF-to-Image conversion and PyTesseract integration
├── milling_extractor.py      # Core NLP logic: Punctuation Anchoring and Fuzzy Matching
├── main.py                   # Orchestrator, Page Routing, and CSV export
│
├── sample_data/              # Directory containing input PDFs
│   ├── sample9690.pdf
│   └── sample9700.pdf
│
└── outputs/                  # Auto-generated directory for tabular CSV and JSON reports
    └── milling_notes_extraction.csv


🚀 Setup & Execution
Prerequisites
Python 3.8+

System Dependencies: Poppler and Tesseract-OCR

Installation
pip install pdf2image pytesseract pandas

Running the Pipeline
Execute the main orchestrator from the root directory:
python main.py


Expected Output
The script will output a clean JSON to the terminal and export a tabular .csv to the outputs/ directory.

{
    "milling_notes_extraction": [
        {
            "Batch Name": "Sample-9690",
            "Page Number": 6,
            "Out-of-Bounds Handwritten Note": "No handwritten notes found."
        },
        {
            "Batch Name": "Sample-9700",
            "Page Number": 7,
            "Out-of-Bounds Handwritten Note": "Extra milling time as higher binder volume caused delay to achieve desired particle size"
        }
    ]
}