#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path


def render_quick(result):
    summary = result["summary"]
    lines = [
        "## Quick Assessment",
        "",
        f"**Language:** {result['language']}",
        f"**AI-like pattern density:** {result['ai_likeness_score']}/100",
        f"**Level:** {result['level']}",
        "",
        "### Key findings",
        f"- High severity: {summary['high_severity_count']}",
        f"- Medium severity: {summary['medium_severity_count']}",
        f"- Low severity: {summary['low_severity_count']}",
        f"- Long sentences: {result['long_sentences']}",
        "",
        "### Reminder",
        "This score describes pattern density, not proof of AI authorship.",
    ]
    return "\n".join(lines)


def render_detailed(result):
    lines = [render_quick(result), "", "### Pattern details"]
    for severity in ["high", "medium", "low"]:
        lines.append("")
        lines.append(f"#### {severity.title()}")
        items = result["findings"].get(severity, [])
        if not items:
            lines.append("- None")
        for item in items:
            lines.append(f"- {item['pattern']}: {item['count']}")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Generate markdown report from analyzer JSON.")
    parser.add_argument("result_json")
    parser.add_argument("mode", choices=["quick", "detailed"], default="quick", nargs="?")
    args = parser.parse_args()
    if args.result_json == "-":
        raw_json = sys.stdin.read()
    else:
        raw_json = Path(args.result_json).read_text(encoding="utf-8")
    result = json.loads(raw_json)
    if args.mode == "detailed":
        print(render_detailed(result))
    else:
        print(render_quick(result))


if __name__ == "__main__":
    main()
