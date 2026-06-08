#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from detectors.base import score_result
from detectors.language_detection import detect_language
from detectors import english, vietnamese


def analyze_text(text, language="auto"):
    selected = detect_language(text) if language == "auto" else language
    if selected == "vi":
        analysis = vietnamese.analyze(text)
    elif selected == "en":
        analysis = english.analyze(text)
    else:
        raise ValueError(f"Unsupported language: {selected}")
    score, level = score_result(analysis)
    findings = analysis["findings"]
    summary = {
        "high_severity_count": len(findings["high"]),
        "medium_severity_count": len(findings["medium"]),
        "low_severity_count": len(findings["low"]),
        "total_signs": len(findings["high"]) + len(findings["medium"]) + len(findings["low"]),
    }
    return {
        "language": selected,
        "ai_likeness_score": score,
        "level": level,
        "findings": findings,
        "sentence_count": analysis["sentence_count"],
        "long_sentences": analysis["long_sentences"],
        "summary": summary,
    }


def main():
    parser = argparse.ArgumentParser(description="Analyze text for AI-like writing patterns.")
    parser.add_argument("input_file")
    parser.add_argument("--language", choices=["auto", "vi", "en"], default="auto")
    args = parser.parse_args()
    text = Path(args.input_file).read_text(encoding="utf-8")
    print(json.dumps(analyze_text(text, args.language), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
