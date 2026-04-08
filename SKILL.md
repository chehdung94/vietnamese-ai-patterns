---
name: vietnamese-ai-patterns
description: >
  Identify AI-generated text patterns in Vietnamese writing and provide correction guidance.
  Use when users need to: (1) Check Vietnamese text for AI writing signs,
  (2) Get quick AI-likeness assessment with severity indicators,
  (3) Receive specific correction suggestions, (4) Compare before/after versions,
  (5) Generate detailed analysis reports on request.
  Supports technical documents, business emails, SOPs, proposals, and academic papers.
---

# Vietnamese AI Patterns

Identify AI-generated text patterns in Vietnamese writing and provide correction guidance.

## Quick Start

### Complete Review Workflow

For document review requests, follow the full workflow in [`WORKFLOW.md`](WORKFLOW.md):

```
1. DOCUMENT ANALYSIS     → Determine type and initial scan
2. PARAGRAPH REVIEW      → Analyze each paragraph for patterns
3. DOCUMENT ASSESSMENT   → Calculate overall score
4. EDITING SUGGESTIONS   → Provide human-style improvements
```

### Quick 3-Step Analysis (for simple checks)

```
1. SCAN (30 seconds)     → Detect high-severity patterns
2. ANALYZE (2-3 min)     → Deep pattern analysis
3. REPORT (1 min)        → Output based on user preference
```

### Default Output: Quick Summary

Unless user requests detailed report, always provide **quick summary + bullet points** format.

### When to Generate Detailed Report

Only generate full markdown report when user explicitly requests:
- "Give me a detailed report"
- "Export full analysis"
- "Generate markdown report"

## Detection Layers

### Layer 1: Quick Scan

Check for 🔴 HIGH severity patterns first:
- "bước ngoặt quan trọng"
- "vai trò then chốt"
- "mặc dù...thách thức"
- "hệ sinh thái"

If 3+ high severity found → Score likely >60

### Layer 2: Deep Analysis

Analyze 🟡 MEDIUM and 🟢 LOW severity patterns:
- Word choice ("hơn nữa", "đồng thời", "tối ưu hóa")
- Sentence structure (long sentences, complex clauses)
- Formatting patterns (title case, excessive bold)

### Layer 3: Context Adjustment

Read appropriate context guide:
- Technical docs → `references/context-guides/technical-writing.md`
- Business emails → `references/context-guides/business-communication.md`
- Academic papers → `references/context-guides/academic-papers.md`
- Creative writing → `references/context-guides/creative-writing.md`

### Layer 4: Research-Based Detection (Advanced)

Based on ViDetect Dataset (6.800 samples) and Vietnamese NLP research:

**Vietnamese-Specific Indicators:**
1. **Perplexity Check**: Văn bản quá "mượt", ít surprising words
2. **Burstiness Analysis**: Độ dài câu đồng đều (AI) vs đa dạng (human)
3. **Particle Analysis**: Thiếu từ đuôi câu tự nhiên ("nhỉ", "đấy", "ạ")
4. **Reduplication Check**: Ít dùng từ láy ("tám chuyện", "đi dạo")
5. **Classifier Usage**: Dùng lượng từ không tự nhiên ("một bàn" vs "một cái bàn")
6. **Abstract Noun Ratio**: >30% danh từ trừu tượng = suspicious

**Scoring Adjustment:**
| Factor | Weight | Detection |
|--------|--------|-----------|
| Perplexity uniformity | +10 | Câu quá hoàn hảo |
| Burstiness score | +8 | Độ dài câu đều |
| Missing particles | +5 | Thiếu "thì", "mà", "đấy" |
| Perfect grammar | +3 | Không có lỗi nào |

## Severity Levels

| Level | Indicators | Action |
|-------|-----------|--------|
| 🔴 **High** | Puffery words, rigid structures, promotional language | **Must fix** |
| 🟡 **Medium** | AI vocabulary, awkward phrasing, over-formality | **Should fix** |
| 🟢 **Low** | Minor word choices, formatting quirks | **Optional** |

## Using Scripts

### Quick Analysis

```bash
python3 scripts/analyze_text.py <input_file.txt>
```

Output: JSON with score and findings

### Generate Report (when requested)

```bash
# Quick summary (default)
python3 scripts/generate_report.py results.json quick

# Detailed markdown report
python3 scripts/generate_report.py results.json detailed
```

## Output Formats

### Format 1: Quick Summary (DEFAULT)

```markdown
## Quick Assessment

**AI-likeness Score:** 45/100  
**Level:** Có dấu hiệu AI

### Key Findings
- 🔴 High severity: 2 signs
- 🟡 Medium severity: 3 signs
- 🟢 Low severity: 1 signs

### Quick Recommendations
- Replace "bước ngoặt quan trọng" with specific date/event
- Change "vai trò then chốt" to actual function description
- Consider simplifying long sentences (>40 words)
```

### Format 2: Detailed Report (ON REQUEST)

See `assets/detailed-report-template.md` for full structure.

## When to Read References

### Always Read
- `references/ai-patterns-catalog.md` - Complete pattern list with examples
- `references/severity-framework.md` - Scoring rules and thresholds

### Read by Context
- Technical writing → `references/context-guides/technical-writing.md`
- Business communication → `references/context-guides/business-communication.md`
- Academic papers → `references/context-guides/academic-papers.md`
- Creative writing → `references/context-guides/creative-writing.md`

### Read for Examples
- `references/before-after-examples.md` - Real-world transformations

### Read for Workflow
- `WORKFLOW.md` - Complete document review workflow
- `references/semantic-analysis.md` - Deep semantic analysis guide

## Core Principles

### 1. Specific > Generic
Replace adjectives with data:
- ❌ "bước ngoặt quan trọng"
- ✅ "diễn ra ngày 15/03/2024"

### 2. Short > Long
- Target: 15-25 words per sentence
- Split sentences >40 words

### 3. Simple > Complex
- Use common words over Hán Việt
- "tối ưu" > "tối ưu hóa"

### 4. Direct > Indirect
- Write straight to the point
- Avoid "mặc dù...thách thức" structure

## Limitations

- This skill identifies **patterns**, not definitive proof
- Context matters - some patterns acceptable in certain contexts
- Human judgment required for final assessment
- False positives possible with formal/traditional writing

## Example Usage

### Example 1: Quick Check

**User:** "Check this email for AI signs"

**Response:**
```
## Quick Assessment

**AI-likeness Score:** 25/100  
**Level:** Nghi ngờ nhẹ

### Key Findings
- 🔴 High severity: 0 signs
- 🟡 Medium severity: 2 signs  
- 🟢 Low severity: 1 signs

### Recommendations
- Change "hơn nữa" → "thêm vào đó"
- Replace "đồng thời" → "cùng lúc"
```

### Example 2: Detailed Analysis Request

**User:** "Give me detailed report on this SOP document"

**Action:** Run full analysis → Generate detailed markdown report

## Research Foundation

This skill incorporates findings from:
- **ViDetect Dataset** (arXiv:2405.03206): 6.800 Vietnamese samples for AI detection
- **Multilingual-E5 & BERT research** (Springer 2026): Vietnamese-specific features
- **Wikipedia: Signs of AI Writing**: Adapted for Vietnamese context

Key research insights:
- AI Vietnamese text has lower perplexity and burstiness
- Missing final particles ("nhỉ", "đấy", "ạ") is strong indicator
- Overuse of abstract nouns vs concrete data
- Lack of reduplication and colloquialisms

## Layer 5: Semantic Analysis (Advanced)

Beyond surface patterns, analyze deeper semantic characteristics that are harder to fake:

### Semantic Coherence Check

| Indicator | AI Characteristic | Human Characteristic |
|-----------|-------------------|---------------------|
| **Argument depth** | Surface-level, generic points | Specific insights, nuanced views |
| **Logical jumps** | Smooth but sometimes unnatural transitions | Occasional tangents, "stream of consciousness" |
| **Consistency** | Perfectly consistent tone throughout | Tone shifts based on emotional state |
| **Specificity** | Vague claims without evidence | Concrete examples, personal data |

### Human Elements Detection

Check for these hard-to-fake elements:

- [ ] **Personal anecdotes**: "Lần đó tôi...", "Hồi trước..."
- [ ] **Opinion/stance**: "Tôi nghĩ...", "Theo tôi..."
- [ ] **Cultural references**: Địa danh, món ăn, phong tục cụ thể
- [ ] **Emotional nuance**: Không chỉ "vui/buồn" mà còn "hào hứng", "băn khoăn"
- [ ] **Imperfections**: Lỗi nhỏ, sửa lỗi trong câu, false starts
- [ ] **Idiosyncrasies**: Cách dùng từ riêng, thói quen viết

### Argument Structure Analysis

**AI patterns:**
- Introduction → 3 points → Conclusion (too perfect)
- Each paragraph same length
- Transitions always smooth
- No "but wait" or "actually"

**Human patterns:**
- Structure varies based on content
- Paragraph lengths differ
- Occasional "nhảy cóc" ideas
- Self-corrections: "À không, ý tôi là..."

### Confidence Assessment

When reporting, add confidence level:

```markdown
**Certainty Level**: 🔴 High / 🟡 Medium / 🟢 Low

**Reasoning**:
- Pattern-based: X/20 patterns detected
- Semantic: [Lack of personal voice / Surface-level arguments / etc.]
- Context: [Appropriate for domain / Suspiciously perfect]
```

---

## Limitations & Caveats

### What This Skill CAN Detect
- Surface linguistic patterns (vocabulary, structure)
- Vietnamese-specific markers (particles, reduplication)
- Generic AI "tells" (puffery, rigid structures)

### What This Skill CANNOT Reliably Detect
- Sophisticated AI with human-in-the-loop editing
- Text that has been heavily paraphrased
- AI trained on specific human writing samples
- Content where patterns are intentionally varied

### False Positives May Occur With
- Non-native Vietnamese speakers
- Highly formal/traditional writing styles
- Technical writing requiring precise structure
- Translated content

### Recommendation
- Use as **screening tool**, not definitive proof
- Combine with human judgment
- Consider context and intent
- When in doubt, request more personal details

---

## Version

1.2 - Added semantic analysis layer, confidence assessment, and limitations section
