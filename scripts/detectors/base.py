import json
import re
from pathlib import Path

WEIGHTS = {"high": 15, "medium": 8, "low": 3}

LEVELS = [
    (20, "Natural"),
    (40, "Minor suspicion"),
    (60, "AI signs present"),
    (80, "Significant AI-like pattern density"),
    (101, "Strong AI-like pattern density"),
]


def load_patterns(language):
    path = Path(__file__).resolve().parents[1] / "data" / f"{language}_patterns.json"
    return json.loads(path.read_text(encoding="utf-8"))["patterns"]


def count_sentences(text):
    return len([s for s in re.split(r"[.!?]+", text) if s.strip()])


def analyze_with_patterns(text, language):
    patterns = load_patterns(language)
    findings = {"high": [], "medium": [], "low": []}
    for severity, items in patterns.items():
        for item in items:
            matches = re.findall(item["regex"], text, flags=re.IGNORECASE | re.DOTALL)
            if matches:
                findings[severity].append({"pattern": item["name"], "count": len(matches)})
    long_sentences = 0
    for sent in re.split(r"[.!?]+", text):
        if len(sent.split()) > 40:
            long_sentences += 1
    return {"findings": findings, "sentence_count": count_sentences(text), "long_sentences": long_sentences}


def score_result(analysis):
    score = 0
    for severity, weight in WEIGHTS.items():
        score += len(analysis["findings"][severity]) * weight
    score += analysis["long_sentences"] * 5
    score = min(score, 100)
    for cutoff, label in LEVELS:
        if score < cutoff:
            return score, label
    return 100, LEVELS[-1][1]
