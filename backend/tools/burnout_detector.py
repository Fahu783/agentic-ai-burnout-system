# Lightweight burnout detector using Vader and simple heuristics.
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import math, re

vader = SentimentIntensityAnalyzer()
BURNOUT_KEYWORDS = ['exhausted','burnout','overwhelmed','panic','anxious','tired']

def keyword_score(text):
    t = text.lower()
    return sum(1 for kw in BURNOUT_KEYWORDS if kw in t)

def stress_score(text, recent_journal_count=1):
    v = vader.polarity_scores(text)
    neg = v['neg']; pos = v['pos']
    base = 50
    base += (neg - pos) * 40
    base += keyword_score(text) * 6
    l = len(re.findall(r'\w+', text))
    base += math.log1p(l) * 1.5
    base += max(0, recent_journal_count - 1) * 4
    return max(0, min(100, base))

def detect_burnout(text, recent_journal_count=1):
    score = stress_score(text, recent_journal_count)
    probable = score > 65 or keyword_score(text) >= 2
    return { 'stress_score': float(score), 'probable_burnout': probable }
