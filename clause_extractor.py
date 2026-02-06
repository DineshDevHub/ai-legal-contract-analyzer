import re

def extract_clauses(text):
    pattern = r'(\n\d+\.|\n[A-Z][A-Z ]{3,}\n)'
    parts = re.split(pattern, text)

    clauses = []
    cid = 1
    for p in parts:
        p = p.strip()
        if len(p) > 40:
            clauses.append({
                "clause_id": cid,
                "text": p
            })
            cid += 1
    return clauses