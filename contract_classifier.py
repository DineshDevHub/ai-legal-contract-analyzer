def classify_contract(text):
    text = text.lower()
    if "employee" in text:
        return "Employment Agreement"
    if "vendor" in text or "supply" in text:
        return "Vendor Contract"
    if "lease" in text or "rent" in text:
        return "Lease Agreement"
    if "partner" in text:
        return "Partnership Deed"
    return "Service Contract"