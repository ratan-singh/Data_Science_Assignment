import re

def extract_milling_notes(text):
    """
    Methodology: Anchor-less Post-Table Buffer Sweep.
    Bypasses word hallucinations by anchoring to Terminal Punctuation (the last colon).
    Isolates the out-of-bounds sentence by filtering out garbled short values.
    """
    clean_text = text.replace('\n', ' ')
    parts = clean_text.split(':')
    
    if len(parts) > 1:
        post_colon_buffer = parts[-1].strip()
        sentence_match = re.search(r'([A-Za-z]{4,}\s+[A-Za-z]{3,}\s+.*)', post_colon_buffer, re.IGNORECASE)
        
        if sentence_match:
            note = sentence_match.group(1).strip()
            if len(note) > 15:
                note = re.sub(r'^[\W_]+', '', note).strip()
                return note.capitalize()
                
    return "No handwritten notes found."