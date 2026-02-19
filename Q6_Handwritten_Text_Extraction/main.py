import os
import json
import pandas as pd
from config import DATA_FOLDER, OUTPUT_FOLDER, CSV_FILENAME
from ocr_engine import extract_text_from_pdf
from milling_extractor import extract_milling_notes

def save_milling_to_csv(milling_list):
    """
    Saves the Milling Analysis to a tabular CSV format.
    """
    if not milling_list:
        print("No milling data to save.")
        return

    # Ensure the outputs directory exists
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    
    # Construct the final file path
    csv_path = os.path.join(OUTPUT_FOLDER, CSV_FILENAME)
    
    # Convert the list of dictionaries into a Pandas DataFrame
    df = pd.DataFrame(milling_list)
    
    # Export to CSV without the index column
    df.to_csv(csv_path, index=False)
    
    # Print a success message and display the tabular format in the terminal
    print(f"\n[SUCCESS] Tabular Milling results saved to: {csv_path}")
    print("-" * 70)
    print(df.to_string(index=False)) 
    print("-" * 70)

def main():
    # Specific page mapping according to the problem statement
    files = {
        "Sample-9690": {"path": os.path.join(DATA_FOLDER, "sample9690.pdf"), "page": 6},
        "Sample-9700": {"path": os.path.join(DATA_FOLDER, "sample9700.pdf"), "page": 7}
    }
    
    milling_results = []

    print("Running Milling OCR & Post-Table Buffer Extraction...\n")

    for name, info in files.items():
        try:
            if not os.path.exists(info["path"]):
                print(f"File not found: {info['path']}")
                continue
                
            print(f"Processing {name} (Page {info['page']})...")
            
            # 1. OCR Processing
            raw_text = extract_text_from_pdf(info["path"], info["page"])
            
            # 2. Extract Out-of-Bounds Notes
            extracted_note = extract_milling_notes(raw_text)
            
            milling_results.append({
                "Batch Name": name,
                "Page Number": info["page"],
                "Out-of-Bounds Handwritten Note": extracted_note
            })
            
        except Exception as e:
            print(f"Error processing {name}: {e}")

    # 3. Print Clean JSON
    final_json = {"milling_notes_extraction": milling_results}
    
    print("\n" + "="*70)
    print("FINAL MILLING JSON OUTPUT")
    print("="*70)
    print(json.dumps(final_json, indent=4))
    
    # 4. Export to CSV
    save_milling_to_csv(milling_results)

if __name__ == "__main__":
    main()