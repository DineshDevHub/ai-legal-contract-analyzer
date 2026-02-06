import re

def split_into_clauses(text):
    # Split on common legal numbering patterns
    clauses = re.split(r'\n\s*(\d+\.|\([a-z]\)|[A-Z]\.)', text)
    
    cleaned = []
    for c in clauses:
        c = c.strip()
        if len(c) > 40:   # ignore tiny fragments
            cleaned.append(c)

    return cleaned