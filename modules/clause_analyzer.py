import re

# Expand keywords for research/contract PDFs
KEYWORDS = ["proposal", "paper", "introduction", "title", "research", "write", 
            "termination", "payment", "confidential", "liability", "penalty"]

def detect_clauses(text):
    """
    Detect sentences with important keywords
    """
    sentences = re.split(r'(?<=[.!?]) +', text)
    detected = [s for s in sentences if any(k.lower() in s.lower() for k in KEYWORDS)]
    return detected

def keyword_summary(text, top_n=5):
    """
    Top sentences by keyword frequency
    """
    sentences = re.split(r'(?<=[.!?]) +', text)
    sentence_scores = [(sum(s.lower().count(k) for k in KEYWORDS), s) for s in sentences]
    summary = [s for score, s in sorted(sentence_scores, reverse=True)[:top_n]]
    return summary