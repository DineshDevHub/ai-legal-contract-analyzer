def detect_unfavorable(text):
    red_flags = [
        "sole discretion",
        "without notice",
        "no liability",
        "penalty",
        "indemnify"
    ]
    return any(flag in text.lower() for flag in red_flags)