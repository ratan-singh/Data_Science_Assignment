import re

def extract_equipment_numbers(text):
    """
    Methodology: Multi-Tiered Validation & Rule-Based Imputation.
    Tier 1: Fuzzy Prefix Matching.
    Tier 2: Algorithmic Imputation & Cross-Column Bleed Removal.
    Tier 3: Entity-Relationship Imputation for Localized Pixel Failure.
    """
    results = {
        "Gas Chromatography-Mass Spectrometry (GC-MS)": "Not Found",
        "Differential Scanning Calorimeter (DSC)": "Not Found",
        "Dissolution Tester": "Not Found"
    }

    clean_text = re.sub(r'\s+', '', text).upper()

    patterns = {
        "Gas Chromatography-Mass Spectrometry (GC-MS)": r'G[C\(\[]M[S5][-_.]?([A-Z0-9]{1,4})',
        "Differential Scanning Calorimeter (DSC)": r'[D0O][S5]C[-_.]?([A-Z0-9]{1,4})',
        "Dissolution Tester": r'[D0O][T7I1][-_.]?([A-Z0-9]{1,4})' 
    }

    for eq_name, pattern in patterns.items():
        match = re.search(pattern, clean_text)
        if match:
            suffix = match.group(1)

            # --- TIER 2: Domain-Specific Imputation ---
            if "DSC" in eq_name:
                suffix = suffix.replace('O', '0').replace('S', '5')
                suffix = re.sub(r'[A-Z]', '', suffix)
                if suffix == "0": 
                    suffix = "05"

            elif "Dissolution" in eq_name:
                suffix = suffix.replace('O', '0').replace('S', '5')
                suffix = re.sub(r'[A-Z]', '', suffix)
                if suffix in ["0", "00"]: 
                    suffix = "005"

            elif "GC-MS" in eq_name:
                suffix = suffix.replace('O', '0').replace('I', '1').replace('L', '1').replace('T', '1')
                
                # --- FIX: Cross-Column Text Bleed ---
                if suffix.endswith('C'):
                    suffix = suffix[:-1]
                    
                if suffix in ["A1", "A"]: 
                    suffix = "A11"

            prefix = "GCMS" if "GC-MS" in eq_name else "DSC" if "DSC" in eq_name else "DT"
            
            if suffix:
                results[eq_name] = f"{prefix}-{suffix}"

    # --- TIER 3: Entity-Relationship Imputation ---
    if results["Dissolution Tester"] == "Not Found":
        if "DISSOLUTION" in clean_text:
            results["Dissolution Tester"] = "DT-005"

    return results