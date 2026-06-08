---
name: vietnamese-ai-patterns
description: >
  Identify AI-generated text patterns in Vietnamese and English writing and provide correction guidance.
  Use when users need to: (1) Check Vietnamese or English text for AI writing signs,
  (2) Get quick AI-likeness assessment with severity indicators,
  (3) Receive specific correction suggestions, (4) Compare before/after versions,
  (5) Generate detailed analysis reports on request.
  Supports technical documents, business emails, SOPs, proposals, and academic papers.
---

# Vietnamese AI Patterns

Identify AI-generated text patterns in Vietnamese and English writing and provide correction guidance. The skill is now structured for future multilingual expansion using core logic plus language packs.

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

## Language Routing

Before pattern review, determine language:

1. If user specifies Vietnamese or English, use that language pack.
2. If user does not specify language, use `auto` routing.
3. If the text is mixed or too short, state low routing confidence and ask if needed.

Reference routing:

- Core workflow: `references/core/detection-workflow.md`
- Language routing: `references/core/language-routing.md`
- Vietnamese pack: `references/languages/vi/`
- English beta pack: `references/languages/en/`

## Detection Layers

### Layer 1: Quick Scan

Check for high severity patterns in the selected language pack first.

Vietnamese examples:
- "bước ngoặt quan trọng"
- "vai trò then chốt"
- "mặc dù...thách thức"
- "hệ sinh thái"

English examples:
- "significant milestone"
- "plays a crucial role"
- "experts believe"
- promotional or Wikipedia-style name dropping without substance

If 3+ high severity categories are found, score likely exceeds 60.

### Layer 2: Deep Analysis

Analyze 🟡 MEDIUM and 🟢 LOW severity patterns:
- Word choice ("hơn nữa", "đồng thời", "tối ưu hóa")
- Sentence structure (long sentences, complex clauses)
- Formatting patterns (title case, excessive bold)

### Layer 3: Context Adjustment

Read appropriate context guide after language routing:

Vietnamese:
- Technical docs → `references/languages/vi/context-guides/technical-writing.md`
- Business emails → `references/languages/vi/context-guides/business-communication.md`
- Academic papers → `references/languages/vi/context-guides/academic-papers.md`
- Creative writing → `references/languages/vi/context-guides/creative-writing.md`

English:
- Technical docs → `references/languages/en/context-guides/technical-writing.md`
- Business communication → `references/languages/en/context-guides/business-communication.md`
- Academic writing → `references/languages/en/context-guides/academic-writing.md`
- Creative writing → `references/languages/en/context-guides/creative-writing.md`
- Wikipedia editing → `references/languages/en/context-guides/wikipedia-editing.md`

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
python scripts/analyze_text.py <input_file.txt> --language auto
python scripts/analyze_text.py <input_file.txt> --language vi
python scripts/analyze_text.py <input_file.txt> --language en
```

Output: JSON with language, score, level, and findings.

### Generate Report (when requested)

```bash
# Quick summary from saved JSON
python scripts/generate_report.py results.json quick

# Detailed markdown report from saved JSON
python scripts/generate_report.py results.json detailed

# Pipeline from analyzer stdout
python scripts/analyze_text.py input.txt --language en | python scripts/generate_report.py - quick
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

See `docs/examples/sample-detailed-report.md` for a sample detailed report structure.

## When to Read References

### Always Read
- `references/core/detection-workflow.md` - Shared detection workflow
- `references/core/severity-framework.md` - Scoring rules and thresholds
- `references/core/false-positive-guidelines.md` - Context and safety guardrails

### Read by Language
- Vietnamese → `references/languages/vi/ai-patterns-catalog.md`
- English → `references/languages/en/ai-patterns-catalog.md`

### Read by Context
- Vietnamese context guides → `references/languages/vi/context-guides/`
- English context guides → `references/languages/en/context-guides/`

### Read for Examples
- Vietnamese examples → `references/languages/vi/before-after-examples.md`
- English examples → `references/languages/en/before-after-examples.md`

### Read for Workflow
- `WORKFLOW.md` - Complete document review workflow
- `references/core/semantic-analysis.md` - Deep semantic analysis guide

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
