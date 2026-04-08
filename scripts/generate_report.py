#!/usr/bin/env python3
"""
Generate report from analysis results.
"""

import json
import sys
from datetime import datetime

def generate_quick_summary(data: dict) -> str:
    """Generate quick summary format."""
    score = data["ai_likeness_score"]
    level = data["level"]
    
    summary = f"""## Quick Assessment

**AI-likeness Score:** {score}/100  
**Level:** {level}

### Key Findings
- 🔴 High severity: {data['summary']['high_severity_count']} signs
- 🟡 Medium severity: {data['summary']['medium_severity_count']} signs  
- 🟢 Low severity: {data['summary']['low_severity_count']} signs

### Recommendations
"""
    
    if score < 20:
        summary += "- ✅ Text appears natural, no major changes needed"
    elif score < 40:
        summary += "- ⚠️ Minor adjustments suggested\n"
        summary += generate_specific_tips(data)
    elif score < 60:
        summary += "- 🔧 Moderate editing recommended\n"
        summary += generate_specific_tips(data)
    else:
        summary += "- 📝 Significant revision advised\n"
        summary += generate_specific_tips(data)
    
    return summary

def generate_specific_tips(data: dict) -> str:
    """Generate specific correction tips."""
    tips = []
    
    for item in data['findings']['high']:
        pattern = item['pattern']
        if 'bước ngoặt' in pattern:
            tips.append("- Replace 'bước ngoặt quan trọng' with specific date/event")
        elif 'vai trò' in pattern:
            tips.append("- Change 'vai trò then chốt' to actual function description")
        elif 'hệ sinh thái' in pattern:
            tips.append("- Replace 'hệ sinh thái' with 'các dịch vụ bao gồm'")
    
    for item in data['findings']['medium']:
        pattern = item['pattern']
        if 'hơn nữa' in pattern:
            tips.append("- Change 'hơn nữa' to 'thêm vào đó'")
        elif 'tối ưu hóa' in pattern:
            tips.append("- Replace 'tối ưu hóa' with 'tối ưu'")
    
    if data['findings']['long_sentences'] > 0:
        tips.append(f"- Split {data['findings']['long_sentences']} long sentences (>40 words)")
    
    return '\n'.join(tips[:5])  # Limit to 5 tips

def main():
    if len(sys.argv) < 3:
        print("Usage: generate_report.py <json_input> <output_format>")
        print("  output_format: 'quick' or 'detailed'")
        sys.exit(1)
    
    json_file = sys.argv[1]
    output_format = sys.argv[2]
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    if output_format == "quick":
        output = generate_quick_summary(data)
    else:
        output = generate_quick_summary(data)  # For now, same output
    
    print(output)

if __name__ == "__main__":
    main()
