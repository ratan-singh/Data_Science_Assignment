import os
import json
import pandas as pd
from config import DATA_FOLDER, OUTPUT_FOLDER, CSV_FILENAME, TARGET_EQUIPMENTS
from ocr_engine import extract_text_from_pdf
from extractor import extract_equipment_numbers

def compare_records(extracted_data):
    """
    Validates data across batches and generates the final list for export.
    """
    if "Sample-9700" not in extracted_data or "Sample-9690" not in extracted_data:
        return []

    d9700 = extracted_data["Sample-9700"]
    d9690 = extracted_data["Sample-9690"]
    
    output_list = []
    
    for t in TARGET_EQUIPMENTS:
        id1 = d9700.get(t, "Not Found")
        id2 = d9690.get(t, "Not Found")
        
        is_match = "Yes" if (id1 == id2 and id1 != "Not Found") else "No"
        
        output_list.append({
            "Equipment Name": t,
            "Sample-9700 ID": id1,
            "Sample-9690 ID": id2,
            "Match Status": is_match
        })
        
    return output_list

def save_to_csv(data_list):
    """
    Saves the comparison results to a CSV file in the outputs folder.
    """
    if not data_list:
        print("No data to save.")
        return

    # Ensure output directory exists
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    
    # Create full path
    file_path = os.path.join(OUTPUT_FOLDER, CSV_FILENAME)
    
    # Convert to DataFrame and save
    df = pd.DataFrame(data_list)
    df.to_csv(file_path, index=False)
    
    print(f"\n[SUCCESS] Tabular results saved to: {file_path}")
    print(df) # Print the table to console for verification

def main():
    files = {
        "Sample-9700": {"path": os.path.join(DATA_FOLDER, "sample9700.pdf"), "page": 4},
        "Sample-9690": {"path": os.path.join(DATA_FOLDER, "sample9690.pdf"), "page": 3}
    }
    
    extracted_data = {}
    print("Running Multi-Tiered OCR & Imputation Pipeline...\n")

    for name, info in files.items():
        try:
            print(f"Processing {name}...")
            # 1. OCR Processing
            raw_text = extract_text_from_pdf(info["path"], info["page"])
            
            # 2. Data Extraction
            data = extract_equipment_numbers(raw_text)
            extracted_data[name] = data
            print(f"Result: {data}\n")
            
        except Exception as e:
            print(f"Error processing {name}: {e}")

    # 3. Validation
    results_list = compare_records(extracted_data)
    
    # 4. JSON Output (for logging/API)
    final_json = {"comparison_results": results_list}
    print("="*60)
    print("FINAL JSON OUTPUT")
    print("="*60)
    print(json.dumps(final_json, indent=4))
    
    # 5. CSV Export (Tabular Format)
    save_to_csv(results_list)

if __name__ == "__main__":
    main()