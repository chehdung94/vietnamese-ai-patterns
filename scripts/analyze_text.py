#!/usr/bin/env python3
"""
Analyze Vietnamese text for AI writing patterns.
Output: JSON with detected signs, severity counts, AI-likeness score.
"""

import re
import json
import sys
from typing import Dict, List, Tuple

# Pattern definitions
PATTERNS = {
    "high": {
        "bước ngoặt": r"bước ngoặt\s+(quan trọng|then chốt)",
        "vai trò then chốt": r"vai trò\s+then chốt",
        "minh chứng cho": r"minh chứng\s+(cho|về)",
        "mặc dù...thách thức": r"mặc dù.*thách thức",
        "hệ sinh thái": r"hệ sinh thái",
        "đột phá": r"đột phá",
        "tiên phong": r"tiên phong",
    },
    "medium": {
        "hơn nữa": r"^hơn nữa",
        "không chỉ...mà còn": r"không chỉ.*mà còn",
        "đi sâu vào": r"đi sâu vào",
        "tối ưu hóa": r"tối ưu hóa",
        "thực thi": r"thực thi\s+",
        "thúc đẩy": r"thúc đẩy",
        "nhấn mạnh": r"nhấn mạnh",
        "thể hiện": r"thể hiện\s+qua",
    },
    "low": {
        "tọa lạc": r"tọa lạc",
        "đồng thời": r"đồng thời",
        "về mặt": r"về mặt",
    }
}

def analyze_text(text: str) -> Dict:
    """Analyze text and return findings."""
    findings = {
        "high": [],
        "medium": [],
        "low": [],
        "sentence_count": 0,
        "long_sentences": 0
    }
    
    sentences = re.split(r'[.!?。]+', text)
    findings["sentence_count"] = len([s for s in sentences if s.strip()])
    
    for sent in sentences:
        word_count = len(sent.split())
        if word_count > 40:
            findings["long_sentences"] += 1
    
    for severity, patterns in PATTERNS.items():
        for pattern_name, pattern_regex in patterns.items():
            matches = re.findall(pattern_regex, text, re.IGNORECASE | re.MULTILINE)
            if matches:
                findings[severity].append({
                    "pattern": pattern_name,
                    "count": len(matches)
                })
    
    return findings

def calculate_score(findings: Dict) -> Tuple[int, str]:
    """Calculate AI-likeness score (0-100)."""
    score = 0
    score += len(findings["high"]) * 15
    score += len(findings["medium"]) * 8
    score += len(findings["low"]) * 3
    score += findings["long_sentences"] * 5
    score = min(score, 100)
    
    if score < 20:
        level = "Tự nhiên"
    elif score < 40:
        level = "Nghi ngờ nhẹ"
    elif score < 60:
        level = "Có dấu hiệu AI"
    elif score < 80:
        level = "Nhiều dấu hiệu AI"
    else:
        level = "Rõ ràng AI-generated"
    
    return score, level

def main():
    if len(sys.argv) < 2:
        print("Usage: analyze_text.py <input_file>")
        sys.exit(1)
    
    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        text = f.read()
    
    findings = analyze_text(text)
    score, level = calculate_score(findings)
    
    result = {
        "ai_likeness_score": score,
        "level": level,
        "findings": findings,
        "summary": {
            "high_severity_count": len(findings["high"]),
            "medium_severity_count": len(findings["medium"]),
            "low_severity_count": len(findings["low"]),
            "total_signs": len(findings["high"]) + len(findings["medium"]) + len(findings["low"])
        }
    }
    
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
