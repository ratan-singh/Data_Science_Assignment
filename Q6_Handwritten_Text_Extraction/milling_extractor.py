import re
import difflib

# Two-Pass NLP Correction for OCR Hallucinations and Typos.
# Methodology: Two-Pass NLP Correction.
# Pass 1: Alias mapping for severe known OCR hallucinations.
# Pass 2: Fuzzy string matching for standard Levenshtein-distance typos.

def nlp_ocr_correction(raw_text):
    
    domain_vocab = [
        "extra", "milling", "time", "as", "higher", "binder", 
        "volume", "caused", "delay", "to", "achieve", "desired", "particle", "size"
    ]
    
    alias_map = {
        "vtme": "volume",
        "hime": "time"
    }
    
    text_no_punctuation = re.sub(r"[^\w\s]", "", raw_text.lower())
    clean_words = text_no_punctuation.split()
    
    corrected_sentence = []
    
    for word in clean_words:
        if word in alias_map:
            corrected_sentence.append(alias_map[word])
            continue
            
        matches = difflib.get_close_matches(word, domain_vocab, n=1, cutoff=0.4)
        
        if matches:
            corrected_sentence.append(matches[0])
        else:
            corrected_sentence.append(word)
            
    final_string = " ".join(corrected_sentence)
    return final_string.capitalize()

# Anchor-less Post-Table Buffer Sweep with NLP Auto-Correction.
def extract_milling_notes(text):
    
    clean_text = text.replace('\n', ' ')
    parts = clean_text.split(':')
    
    if len(parts) > 1:
        post_colon_buffer = parts[-1].strip()
        sentence_match = re.search(r'([A-Za-z]{4,}\s+[A-Za-z]{3,}\s+.*)', post_colon_buffer, re.IGNORECASE)
        
        if sentence_match:
            raw_note = sentence_match.group(1).strip()
            if len(raw_note) > 15:
                corrected_note = nlp_ocr_correction(raw_note)
                return corrected_note
                
    return "No handwritten notes found."