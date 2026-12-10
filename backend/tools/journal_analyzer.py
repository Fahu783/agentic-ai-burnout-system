"""Lightweight keyword-based journal signals; not a clinical assessment."""

def analyze_journal(text: str):
    normalized = text.lower()
    fatigue_keywords = ["tired", "exhausted", "no energy", "insomnia", "sleep"]
    anxiety_keywords = ["panic", "anxious", "worry", "overwhelm", "stressed"]
    fatigue = any(word in normalized for word in fatigue_keywords)
    anxiety = any(word in normalized for word in anxiety_keywords)
    return {
        "emotion": None,
        "fatigue_keyword": fatigue,
        "anxiety_keyword": anxiety,
        "needs_followup": bool(fatigue and anxiety),
    }
