def detect_obligation(text):
    t = text.lower()
    if "shall" in t or "must" in t:
        return "Obligation"
    if "may" in t:
        return "Right"
    if "shall not" in t or "prohibited" in t:
        return "Prohibition"
    return "Neutral"


def risk_score(text):
    t = text.lower()
    score = 0

    red_flags = [
        "penalty", "indemnify", "terminate without notice",
        "unilateral", "non-compete", "liability",
        "auto-renewal", "lock-in", "confidentiality breach"
    ]

    for word in red_flags:
        if word in t:
            score += 2

    if len(text) > 500:
        score += 2  # long complex clause = risky

    if score >= 8:
        return score, "High"
    elif score >= 4:
        return score, "Medium"
    else:
        return score, "Low"