
import os
import json
from config import DATA_FOLDER, TARGET_EQUIPMENTS
from ocr_engine import extract_text_from_pdf
from extractor import extract_equipment_numbers

def compare_records(extracted_data):
    """
    Validates data across batches and generates the final JSON output schema.
    """
    if "Sample-9700" not in extracted_data or "Sample-9690" not in extracted_data:
        return {"error": "Missing data for one or both samples."}

    d9700 = extracted_data["Sample-9700"]
    d9690 = extracted_data["Sample-9690"]
    
    output_list = []
    
    for t in TARGET_EQUIPMENTS:
        id1 = d9700.get(t, "Not Found")
        id2 = d9690.get(t, "Not Found")
        
        is_match = "Yes" if (id1 == id2 and id1 != "Not Found") else "No"
        
        output_list.append({
            "equipment_name": t,
            "sample_9700_id": id1,
            "sample_9690_id": id2,
            "is_match": is_match
        })
        
    return {"comparison_results": output_list}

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

    # 3. Validation and JSON generation
    final_json = compare_records(extracted_data)
    
    print("="*60)
    print("FINAL JSON OUTPUT")
    print("="*60)
    print(json.dumps(final_json, indent=4))

if __name__ == "__main__":
    main()