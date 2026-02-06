from langdetect import detect
from deep_translator import GoogleTranslator

def normalize_to_english(text):
    try:
        lang = detect(text)
        if lang == "hi":
            text = GoogleTranslator(source='auto', target='en').translate(text)
        return text, lang
    except:
        return text, "unknown"