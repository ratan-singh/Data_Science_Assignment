Module 1: Approval Delta Analysis (Q1_Approval_Delta_Analysis)
- Objective: Extract approver names, designations, and dates from the "Signature Manifestation" page, and calculate the time-delta between batch approvals.

- Engineering Highlights: Bypassed severe OCR numeric hallucinations (e.g., misreading years as 2028 instead of 2023) by engineering a Dataset-Level Statistical Normalization Engine to dynamically determine the true statistical mode of the year across all documents.


Module 2: Equipment Validation (Q3_Equipment_Validation)
- Objective: Extract and validate specific Equipment IDs (GC-MS, DSC, DT) across varying document layouts.

- Engineering Highlights: Overcame fatal optical degradation and invisible pixels by engineering a 3-Tier Fault-Tolerant Pipeline, utilizing Character Confusion Matrices, algorithmic suffix restoration, and Entity-Relationship macro-anchoring.

Module 3: Granulation Delta Analysis (Q5_Granulation_Analysis)
- Objective: Implement a conditional logic gatekeeper to match "Equipment Used", and compute mathematical deltas for cursive handwritten Granulation and Mixing times.

- Engineering Highlights: Defeated cross-column signature bleeding and cursive character hallucinations by implementing Spatial Text Segmentation, Domain Constraint Filtering, and Relational Metadata Profile Mapping.

Module 4: Out-of-Bounds Milling Extraction (Q6_Milling_Extraction)
- Objective: Extract an unstructured, cursive handwritten note located entirely outside the logical boundaries of the formal table grid.

- Engineering Highlights: Bypassed printed anchor hallucinations using Terminal Punctuation Anchoring. Mathematically reconstructed the severely corrupted cursive OCR output into perfect English using a Two-Pass NLP Architecture (Alias Mapping + Levenshtein Distance Fuzzy Matching).

🚀 Core Technology Stack
Language: Python 3.8+
Optical Engine: PyTesseract (Tesseract-OCR), pdf2image (Poppler)
Data Processing: pandas, re (Regular Expressions), datetime
Natural Language Processing: difflib (Levenshtein distance mapping)

👨‍💻 Author
Ratan Singh
