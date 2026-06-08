import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "analyze_text.py"


def run_analyzer(sample_name, language="auto"):
    sample = ROOT / "tests" / "samples" / sample_name
    completed = subprocess.run(
        [sys.executable, str(SCRIPT), str(sample), "--language", language],
        cwd=str(ROOT),
        text=True,
        capture_output=True,
        check=True,
    )
    return json.loads(completed.stdout)


def pattern_names(result, severity):
    return {item["pattern"] for item in result["findings"][severity]}


def test_detects_english_patterns():
    result = run_analyzer("en/ai_like.txt", "en")
    assert result["language"] == "en"
    assert result["ai_likeness_score"] >= 40
    assert result["summary"]["high_severity_count"] >= 1
    assert "significance_inflation" in pattern_names(result, "high")


def test_detects_vietnamese_patterns():
    result = run_analyzer("vi/ai_like.txt", "vi")
    assert result["language"] == "vi"
    assert result["ai_likeness_score"] >= 30
    assert result["summary"]["high_severity_count"] >= 1


def test_auto_language_routes_to_english():
    result = run_analyzer("en/ai_like.txt", "auto")
    assert result["language"] == "en"


def test_auto_language_routes_to_vietnamese():
    result = run_analyzer("vi/ai_like.txt", "auto")
    assert result["language"] == "vi"


def test_natural_english_scores_low():
    result = run_analyzer("en/natural.txt", "en")
    assert result["ai_likeness_score"] < 20
    assert result["summary"]["total_signs"] == 0


def test_natural_vietnamese_scores_low():
    result = run_analyzer("vi/natural.txt", "vi")
    assert result["ai_likeness_score"] < 20
    assert result["summary"]["total_signs"] == 0


def test_english_business_ai_like_patterns():
    result = run_analyzer("en/business_ai_like.txt", "en")
    high = pattern_names(result, "high")
    medium = pattern_names(result, "medium")
    assert "vague_attribution" in high
    assert "rule_of_three" in medium
    assert result["ai_likeness_score"] >= 30


def test_english_wikipedia_ai_like_patterns():
    result = run_analyzer("en/wikipedia_ai_like.txt", "en")
    high = pattern_names(result, "high")
    medium = pattern_names(result, "medium")
    assert "notability_name_dropping" in high
    assert "superficial_analysis" in high
    assert "citation_artifact" in medium


def test_english_wikipedia_deep_patterns():
    result = run_analyzer("en/wikipedia_deep_ai_like.txt", "en")
    high = pattern_names(result, "high")
    medium = pattern_names(result, "medium")
    low = pattern_names(result, "low")
    assert "notability_name_dropping" in high
    assert "unsupported_notability_claim" in high
    assert "authority_stacking" in high
    assert "citation_artifact" in medium
    assert "generic_disclaimer" in medium
    assert "heading_artifact" in low
    assert result["ai_likeness_score"] >= 60


def test_vietnamese_technical_ai_like_patterns():
    result = run_analyzer("vi/technical_ai_like.txt", "vi")
    high = pattern_names(result, "high")
    medium = pattern_names(result, "medium")
    assert "dot_pha" in high
    assert "han_viet_formality" in medium
    assert result["ai_likeness_score"] >= 30
