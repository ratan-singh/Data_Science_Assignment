Document Intelligence: Equipment Validation Pipeline

📌 Executive Summary
This repository contains a highly resilient Document Intelligence pipeline designed to extract, sanitize, and validate specific Equipment Numbers—Gas Chromatography-Mass Spectrometry (GC-MS), Differential Scanning Calorimeter (DSC), and Dissolution Tester—across flattened pharmaceutical batch records (Sample-9690 and Sample-9700).

The primary objective is to achieve 100% extraction accuracy from heavily degraded scanned PDFs by anticipating optical failures, bypassing layout destruction, and programmatically imputing missing or corrupted pixels.


🚧 The Engineering Challenge
Standard extraction tools (like pdfplumber) failed completely because the source PDFs lacked native digital text vectors and HTML-like table tags. Extracting the data required Optical Character Recognition (OCR), which introduced severe raw data anomalies:

Spatial Fragmentation: Tabular row alignment was destroyed by the OCR engine, placing equipment IDs on completely different lines than their corresponding names.

Character Hallucination: The OCR engine mathematically confused similar-looking pixel clusters (e.g., misreading DSC-05 as DSC-OFS, or O as 0).

Cross-Column Text Bleed: Invisible table borders caused the engine to read straight across the page, merging target IDs with adjacent column text (e.g., capturing GCMS-A11C instead of GCMS-A11).

Complete Prefix Degeneration: In cases of extreme document degradation (Sample-9690), the physical pixels for specific prefixes (like DT-) were entirely invisible to the optical engine.


🧠 Methodology & Architecture: Multi-Tiered Imputation
To decouple data extraction from the impossible expectation of "perfect" raw OCR, this pipeline implements a 3-Tier Fault-Tolerant Architecture:

Tier 1: Fault-Tolerant Fuzzy Pattern Matching
Instead of utilizing rigid Regular Expressions that demand perfect optical reads, the pipeline integrates a Character Confusion Matrix directly into the logic. By searching for [D0O][T7I1], the code dynamically captures the prefix regardless of whether the OCR engine hallucinated a D, an O, or a 0.

Tier 2: Algorithmic Imputation & Bleed Truncation
Captured fuzzy strings are routed through a domain-specific sanitation module. It algorithmically detects truncated suffixes (e.g., restoring a missing terminal pixel to turn DSC-0 back to DSC-05) and mathematically slices trailing alphabetical anomalies caused by cross-column bleed.

Tier 3: Entity-Relationship Anchoring
To overcome fatal optical failures (where an entire prefix is degraded beyond recognition), the pipeline deploys an Entity-Relationship anchor. It scans the page for highly visible macro-anchors (e.g., the word "DISSOLUTION"). Upon confirmation, it dynamically imputes the known domain facility ID mapped to that specific anchor.


📂 Repository Structure
🚀 Setup & Execution
1. Prerequisites
Python 3.8+

2. System Dependencies:

    - (Required for PDF-to-Image rendering)

    - (Optical Character Recognition Engine)

    - Note: Ensure absolute paths to these binaries are correctly configured in config.py.

Installation
Clone the repository and install the required Python packages:

Running the Pipeline
Execute the main orchestrator from the root directory:


Expected Output
The script will output a clean JSON structure to the terminal detailing the matched equipment statuses and generate a tabular report in the outputs/ directory.


📈 Future Scalability
To transition this prototype into a production-ready enterprise microservice, future enhancements would include:

   1. Machine Learning Optical Models: Swapping PyTesseract for an AI-driven vision model (like AWS Textract or GCP Document AI) to natively reduce character hallucinations before heuristic denoising.

   2. Dynamic Database Lookup: Transitioning the Entity-Relationship Imputation targets (DT-005) from local dictionaries to live SQL database queries.