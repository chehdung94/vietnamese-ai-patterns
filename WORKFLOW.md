# Vietnamese AI Patterns - Review Workflow

Complete workflow for reviewing documents and providing human-style editing suggestions. Supports Vietnamese and English, with language-specific pattern packs and shared scoring principles.

**Dựa trên**: [ViDetect Dataset](references/videtect-research.md), [Multilingual-E5 & BERT](references/research-foundation.md), [Stylometry Research](references/core/semantic-analysis.md), [Vietnamese NLP](references/research-foundation.md)

---

## Overview

```
User Upload Document
        ↓
[0] Language Routing
        ↓
[1] Document Analysis
        ↓
[2] Paragraph-by-Paragraph Review
        ↓
[3] Document-Level Assessment
        ↓
[4] Human-Style Editing Suggestions
        ↓
Final Report
```

### Cách tận dụng nghiên cứu trong workflow

| Bước | Nguồn nghiên cứu | Ứng dụng |
|------|------------------|----------|
| **1. Document Analysis** | ViDetect, VN NLP | Xác định burstiness, perplexity ban đầu |
| **2. Paragraph Review** | All sources | Pattern detection + Semantic analysis |
| **3. Assessment** | ViDetect | Scoring weights (perplexity +10, burstiness +8...) |
| **4. Suggestions** | All sources | Research-backed fixes |

[Xem tổng hợp nguồn →](references/research-foundation.md)

---

## Step 0: Language Routing

Before document review, select language pack:

| Input | Action |
|-------|--------|
| User specifies Vietnamese | Use `references/languages/vi/` |
| User specifies English | Use `references/languages/en/` |
| User does not specify | Use `--language auto` or heuristic routing |
| Mixed or very short text | State low confidence and ask user if needed |

Shared references:

- `references/core/detection-workflow.md`
- `references/core/language-routing.md`
- `references/core/severity-framework.md`
- `references/core/false-positive-guidelines.md`

---

## Step 1: Document Analysis

### 1.1 Initial Assessment

**Determine document type:**
- Technical (SOP, IT docs, reports)
- Business (emails, proposals)
- Academic (papers, thesis)
- Creative (blogs, fiction, social media)

**Load appropriate context guide after language routing:**

Vietnamese:
- `references/languages/vi/context-guides/technical-writing.md`
- `references/languages/vi/context-guides/business-communication.md`
- `references/languages/vi/context-guides/academic-papers.md`
- `references/languages/vi/context-guides/creative-writing.md`

English:
- `references/languages/en/context-guides/technical-writing.md`
- `references/languages/en/context-guides/business-communication.md`
- `references/languages/en/context-guides/academic-writing.md`
- `references/languages/en/context-guides/creative-writing.md`
- `references/languages/en/context-guides/wikipedia-editing.md`

### 1.2 Quick Scan

**Check document characteristics:**
- Total word count
- Number of paragraphs
- Average sentence length
- Presence of headings/sections

**Initial red flags:**
- All paragraphs same length → suspicious
- No personal pronouns → check context
- Excessive formatting → possible AI

---

## Step 2: Paragraph-by-Paragraph Review

### 2.1 Analysis Per Paragraph

For each paragraph, analyze:

#### A. Pattern Detection
Check against selected language catalog: `references/languages/vi/ai-patterns-catalog.md` or `references/languages/en/ai-patterns-catalog.md`.

| Severity | Check | Points |
|----------|-------|--------|
| 🔴 High | Puffery, rigid structures | 15 each |
| 🟡 Medium | AI vocabulary, awkward phrasing | 8 each |
| 🟢 Low | Minor quirks | 3 each |

**Document findings:**
```markdown
### Paragraph [N]
**Text**: [Quote problematic text]

**Patterns Found**:
- 🔴 "bước ngoặt quan trọng" → Replace with specific date/event
- 🟡 "hơn nữa" → Change to "thêm vào đó"
- 🟢 Missing "thì" connector

**Paragraph Score**: [X]/100
```

#### B. Semantic Analysis
Check against [`references/core/semantic-analysis.md`](references/core/semantic-analysis.md):

| Element | Present? | Notes |
|---------|----------|-------|
| Personal voice | Y/N | Any "tôi nghĩ", "theo tôi"? |
| Cultural references | Y/N | Specific places, foods, customs? |
| Emotional nuance | Y/N | Beyond basic happy/sad? |
| Argument depth | Y/N | Surface-level or deep insight? |
| Imperfections | Y/N | Natural errors, self-corrections? |

**Document findings:**
```markdown
**Semantic Assessment**:
- Personal voice: [Strong/Weak/Absent] - Evidence: [...]
- Cultural specificity: [High/Medium/Low] - Evidence: [...]
- Emotional depth: [Present/Absent] - Evidence: [...]
- Structure: [Organic/Too perfect] - Evidence: [...]
```

### 2.2 Paragraph Scoring

Calculate paragraph score:
```
Base Score = (High patterns × 15) + (Medium patterns × 8) + (Low patterns × 3)

Adjustments:
- No personal voice: +10
- No cultural references: +5
- Perfect structure (suspicious): +5
- Missing particles: +3

Final Score = min(Base Score + Adjustments, 100)
```

**Score Interpretation:**
- 0-20: ✅ Natural
- 21-40: ⚠️ Minor issues
- 41-60: 🔧 Moderate AI signs
- 61-80: 📝 Significant AI signs
- 81-100: 🚨 Likely AI-generated

---

## Step 3: Document-Level Assessment

### 3.1 Aggregate Statistics

```markdown
## Document Analysis Summary

**Document Info**:
- Type: [Technical/Business/Academic/Creative]
- Word count: [X]
- Paragraphs: [Y]
- Average sentence length: [Z]

**Pattern Distribution**:
- 🔴 High severity: [X] instances
- 🟡 Medium severity: [Y] instances
- 🟢 Low severity: [Z] instances

**Paragraph Scores**:
- Natural (0-20): [X] paragraphs
- Minor issues (21-40): [Y] paragraphs
- Moderate AI (41-60): [Z] paragraphs
- Significant AI (61-80): [W] paragraphs
- Likely AI (81-100): [V] paragraphs
```

### 3.2 Overall Document Score

Calculate weighted document score:
```
Document Score = (Sum of paragraph scores) / (Number of paragraphs)

Adjustments:
- All paragraphs similar length: +10
- No variation in structure: +10
- Missing document-level human elements: +5

Final Document Score = min(Document Score + Adjustments, 100)
```

### 3.3 Confidence Assessment

```markdown
## Confidence Assessment

**Certainty Level**: 🔴 High / 🟡 Medium / 🟢 Low

**Reasoning**:
- Pattern-based evidence: [X]/20 patterns detected
- Semantic evidence: [List key findings]
- Context appropriateness: [Appropriate/Suspicious]

**Overall Assessment**: [Likely AI / Needs review / Likely Human]
```

---

## Step 4: Human-Style Editing Suggestions

### 4.1 Priority-Based Suggestions

#### Priority 1: Must Fix (High Severity)

For each 🔴 pattern found:

```markdown
### 🔴 Priority 1: [Pattern Name]

**Location**: Paragraph [N]

**Original**: 
> "Việc triển khai hệ thống đánh dấu một bước ngoặt quan trọng..."

**Issue**: Generic puffery, no specific information

**Human-style suggestion**:
> "Triển khai Azure Backup ngày 15/03/2024. Backup 25 VM với RPO 4 giờ."

**Why this works**:
- Specific date and numbers
- Clear metrics
- No exaggeration
```

#### Priority 2: Should Fix (Medium Severity)

For each 🟡 pattern found:

```markdown
### 🟡 Priority 2: [Pattern Name]

**Location**: Paragraph [N]

**Original**:
> "Hơn nữa, hệ thống còn hỗ trợ nhiều tính năng..."

**Issue**: Overly formal connector

**Human-style suggestion**:
> "Thêm vào đó, hệ thống còn..." (formal)
> "Ngoài ra còn..." (casual)

**Context note**: Choose based on document formality
```

#### Priority 3: Optional (Low Severity)

For each 🟢 pattern found:

```markdown
### 🟢 Priority 3: [Pattern Name]

**Location**: Paragraph [N]

**Original**:
> "Hệ thống hoạt động tốt. Điều này giúp..."

**Suggestion**:
> "Hệ thống hoạt động tốt thì điều này giúp..."

**Note**: Optional - adds natural flow but not critical
```

### 4.2 Semantic Enhancement Suggestions

Beyond pattern fixes, suggest human elements:

```markdown
## Semantic Enhancement Suggestions

### Add Personal Voice
**Current**: "Nghiên cứu cho thấy AI rất hữu ích..."

**Suggestion**: "Tôi đã dùng AI để phân tích 100 báo cáo, tiết kiệm được 2 giờ mỗi ngày. Tuy nhiên..."

**Why**: Adds personal experience and balanced view

---

### Add Cultural Context
**Current**: "Chúng tôi đi ăn trưa tại nhà hàng địa phương..."

**Suggestion**: "Trưa nay team đi ăn cơm tấm chỗ góc ngã tư, quán nhỏ nhưng đông khách lắm..."

**Why**: Specific cultural reference makes it authentic

---

### Add Emotional Nuance
**Current**: "Tôi rất vui về kết quả này..."

**Suggestion**: "Lòng nhẹ nhõm hẳn khi thấy kết quả. Mấy tuần lo lắng cuối cùng cũng đáng..."

**Why**: Physical/somatic description more authentic than basic emotion label
```

### 4.3 Structure Suggestions

```markdown
## Structure Improvements

### Current Issues
- All paragraphs exactly 4-5 sentences
- Perfect topic sentences
- No variation in length

### Suggestions
1. **Vary paragraph lengths**: Some short (2-3 sentences), some longer
2. **Add informal transitions**: "À, mà quên...", "Nhân tiện..."
3. **Include self-corrections**: "Ý tôi là...", "À không..."
4. **Break perfect flow**: Occasional tangent or side note
```

---

## Final Report Template

```markdown
# AI Pattern Review Report

## Document Information
- **File**: [filename]
- **Type**: [Technical/Business/Academic/Creative]
- **Word Count**: [X]
- **Date**: [date]

## Executive Summary

**Overall Score**: [X]/100
**Certainty Level**: 🔴 High / 🟡 Medium / 🟢 Low
**Assessment**: [Likely AI / Needs review / Likely Human]

### Key Findings
- 🔴 High severity issues: [X]
- 🟡 Medium severity issues: [Y]
- 🟢 Low severity issues: [Z]
- Paragraphs with significant AI signs: [X]/[Total]

## Detailed Analysis

### Paragraph-by-Paragraph Review
[Insert analysis from Step 2]

## Editing Suggestions

### Priority 1: Must Fix
[Insert suggestions]

### Priority 2: Should Fix
[Insert suggestions]

### Priority 3: Optional
[Insert suggestions]

### Semantic Enhancements
[Insert suggestions]

## Before & After Example

### Original (AI-style)
[Paragraph with issues]

### Edited (Human-style)
[Same paragraph after fixes]

## Next Steps

1. **Review Priority 1 suggestions** - These will have the most impact
2. **Consider semantic enhancements** - Add personal voice and cultural context
3. **Vary structure** - Break up overly perfect patterns
4. **Re-review** - Run analysis again after edits

---

**Note**: This analysis identifies patterns associated with AI-generated text but cannot provide definitive proof. Human judgment is always required for final assessment.
```

---

## Usage Instructions

### For AI Assistants

When user uploads a document:

1. **Acknowledge receipt**: "Tôi đã nhận được tài liệu. Bắt đầu phân tích..."

2. **Follow workflow**:
   - Step 1: Determine document type
   - Step 2: Analyze each paragraph
   - Step 3: Calculate overall score
   - Step 4: Generate suggestions

3. **Present results** using Final Report Template

4. **Offer follow-up**: "Bạn có muốn tôi chi tiết hóa phần nào không?"

### Example User Interactions

**User**: "Review this report for AI patterns"

**AI**: 
```
Tôi đã phân tích báo cáo của bạn (1,250 từ, 15 đoạn).

**Tổng quan**:
- Điểm: 45/100 (Có dấu hiệu AI)
- Mức độ chắc chắn: 🟡 Medium

**Vấn đề chính**:
- 3 dấu hiệu nghiêm trọng: "bước ngoặt", "vai trò then chốt", "hệ sinh thái"
- 5 dấu hiệu trung bình: "hơn nữa", "đồng thời", ...
- Thiếu personal voice và cultural references

**Đề xuất chỉnh sửa**:
[Present prioritized suggestions]
```

---

## Research Integration Details

Chi tiết cách từng nguồn nghiên cứu được tận dụng trong workflow:

### 1. ViDetect Dataset (arXiv:2405.03206)

**Áp dụng trong Step 2 (Paragraph Review)**:
- **Pattern Detection**: 20 patterns từ Top 10 features của ViDetect
- **Vietnamese-Specific**: Phát hiện thiếu particles, reduplication, classifiers

**Áp dụng trong Step 3 (Assessment)**:
- **Scoring Weights**:
  - Perplexity uniformity: +10 (ViDetect #1 feature)
  - Burstiness (low): +8 (ViDetect #2 feature)
  - Missing particles: +5 (ViDetect #3 feature)
  - Missing reduplication: +3 (ViDetect #6 feature)

**Ví dụ**:
```markdown
**Phát hiện ViDetect**:
- Pattern #15: "Trong bối cảnh" → Overly formal connector
- Feature #3: Thiếu "nhỉ", "đấy" → Missing particles
- Feature #1: Câu quá mượt → Low perplexity
```

### 2. Multilingual-E5 & BERT (Springer 2026)

**Áp dụng trong Step 2 (Semantic Analysis)**:
- **Cross-lingual validation**: Xác nhận patterns từ tiếng Anh áp dụng được cho tiếng Việt
- **Embeddings**: Phân tích semantic coherence

**Ví dụ**:
```markdown
**Phân tích Multilingual-E5**:
- Semantic coherence: Văn bản quá mượt, ít surprising
- Cross-reference: Patterns giống với English AI detection
```

### 3. Wikipedia: Signs of AI Writing

**Áp dụng trong Step 2 (Pattern Detection)**:
- **Generic patterns**: "In today's world" → "Trong thế giới ngày nay"
- **Adaptation**: Thêm patterns đặc thù tiếng Việt

**Ví dụ**:
```markdown
**Pattern Wikipedia (adapted)**:
- "It is important to note" → "Cần lưu ý rằng"
- "On one hand... on the other" → "Mặt khác..." lặp lại
```

### 4. Stylometry Research

**Áp dụng trong Step 2 (Semantic Analysis)**:
- **Writing style analysis**: TTR, vocabulary richness
- **Authorship detection**: Personal voice, idiosyncrasies

**Ví dụ**:
```markdown
**Phân tích Stylometry**:
- TTR (Type-Token Ratio): Thấp → AI pattern
- Idiosyncrasies: Không có → AI pattern
- Consistency: Quá cao → AI pattern
```

### 5. Vietnamese NLP Community

**Áp dụng trong Step 2 (Vietnamese-Specific)**:
- **Linguistic features**: Particles, reduplication, classifiers
- **Cultural context**: Địa danh, món ăn, phong tục

**Ví dụ**:
```markdown
**Phân tích VN NLP**:
- Final particles: "nhỉ", "đấy", "ạ", "dạ"
- Reduplication: "tám chuyện", "đi dạo"
- Classifiers: "cái", "chiếc", "con"
- Cultural refs: "cơm tấm", "trà đá", "hẻm Sài Gòn"
```

### Tổng hợp trong Final Report

```markdown
## Research Foundation

Phân tích dựa trên:
- **ViDetect Dataset**: 20 patterns, Top 10 features
- **Multilingual-E5 & BERT**: Cross-lingual validation
- **Wikipedia**: Generic patterns adapted
- **Stylometry**: Writing style analysis
- **Vietnamese NLP**: Linguistic features

**Confidence**: 🟡 Medium (based on pattern matching + semantic analysis)
```

---

## Tips for Effective Review

1. **Always consider context**: Some patterns acceptable in certain domains
2. **Look for clusters**: Multiple patterns together = stronger signal
3. **Check semantic layer**: Don't rely solely on pattern matching
4. **Provide specific fixes**: Not just "fix this" but "change to this"
5. **Explain why**: Help user understand the reasoning
6. **Be constructive**: Focus on improvement, not just criticism
