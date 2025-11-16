# Journal analyzer: simple keyword and emotion heuristics.
from transformers import pipeline
import re
import os

# NOTE: Using a small HF model may require download on first run.
try:
    emotion_clf = pipeline('text-classification', model='j-hartmann/emotion-english-distilroberta-base', return_all_scores=False)
except Exception:
    emotion_clf = None

def analyze_journal(text):
    text_short = text[:1000]
    emo = None
    if emotion_clf:
        try:
            emo = emotion_clf(text_short)[0]  # {'label','score'}
        except Exception:
            emo = None
    fatigue_keywords = ['tired','exhausted','no energy','insomnia','sleep']
    anxiety_keywords = ['panic','anxious','worry','overwhelm']

    fatigue = any(k in text.lower() for k in fatigue_keywords)
    anxiety = any(k in text.lower() for k in anxiety_keywords)
    needs_followup = (emo and emo.get('label') in ['sadness','fear']) and (fatigue or anxiety)
    return { 'emotion': emo, 'fatigue_keyword': fatigue, 'anxiety_keyword': anxiety, 'needs_followup': bool(needs_followup) }
