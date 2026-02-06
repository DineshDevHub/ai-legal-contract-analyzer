def suggest_fix(text):
    if "sole discretion" in text.lower():
        return "Suggest mutual consent instead of sole discretion."
    if "without notice" in text.lower():
        return "Add prior written notice period."
    if "penalty" in text.lower():
        return "Cap the penalty amount."
    return "Clause seems acceptable."