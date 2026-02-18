import os
import json
import pandas as pd
from config import DATA_FOLDER, OUTPUT_FOLDER
from ocr_engine import extract_text_from_pdf
from granulation_extractor import extract_granulation_data, calculate_deltas

# Saves the specific Granulation Deltas to a tabular CSV format.
def save_granulation_to_csv(granulation_json):
    
    data = granulation_json.get("granulation_comparison", {})
    if not data:
        print("No granulation data to save.")
        return

    # Flatten the JSON into a single row dictionary, now including the raw extracted data!
    row = {
        "Equipment Match": data.get("equipment_match"),
        "Equipment ID": data.get("equipment_id"),
        "9690 Mixing Time (sec)": data.get("extracted_data_9690", {}).get("mixing_time_sec", "N/A"),
        "9700 Mixing Time (sec)": data.get("extracted_data_9700", {}).get("mixing_time_sec", "N/A"),
        "Mixing Time Shift": data.get("parameters_change", {}).get("mixing_time_shift", "N/A"),
        "9690 Granulation Time (sec)": data.get("extracted_data_9690", {}).get("granulation_time_sec", "N/A"),
        "9700 Granulation Time (sec)": data.get("extracted_data_9700", {}).get("granulation_time_sec", "N/A"),
        "Granulation Time Shift": data.get("parameters_change", {}).get("granulation_time_shift", "N/A")
    }
    
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    csv_path = os.path.join(OUTPUT_FOLDER, "granulation_deltas.csv")
    
    df = pd.DataFrame([row])
    df.to_csv(csv_path, index=False)
    
    print(f"\n[SUCCESS] Tabular Granulation results saved to: {csv_path}")
    print(df.to_string(index=False)) # Print a clean table to the terminal

def main():
    # Only querying Page 5 (Granulation) for this specific task
    files = {
        "Sample-9700": {"path": os.path.join(DATA_FOLDER, "sample9700.pdf"), "gran_page": 5},
        "Sample-9690": {"path": os.path.join(DATA_FOLDER, "sample9690.pdf"), "gran_page": 5}
    }
    
    extracted_gran_data = {}

    print("Running Granulation OCR & Delta Pipeline...\n")

    for name, info in files.items():
        try:
            if not os.path.exists(info["path"]):
                print(f"File not found: {info['path']}")
                continue
                
            print(f"Processing {name} (Page {info['gran_page']})...")
            
            # 1. OCR Processing for Page 5
            gran_text = extract_text_from_pdf(info["path"], info["gran_page"])
            
            # 2. Extract Data
            extracted_gran_data[name] = extract_granulation_data(gran_text)
            
        except Exception as e:
            print(f"Error processing {name}: {e}")

    # 3. Process Deltas
    final_json = {}
    if "Sample-9700" in extracted_gran_data and "Sample-9690" in extracted_gran_data:
        final_json = calculate_deltas(extracted_gran_data["Sample-9690"], extracted_gran_data["Sample-9700"])

    # 4. Print Clean JSON
    print("\n" + "="*60)
    print("FINAL GRANULATION JSON OUTPUT")
    print("="*60)
    print(json.dumps(final_json, indent=4))
    
    # 5. Export to CSV
    save_granulation_to_csv(final_json)

if __name__ == "__main__":
    main()