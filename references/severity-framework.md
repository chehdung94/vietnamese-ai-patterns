# Severity Framework

Guidelines for scoring AI-likeness and determining action levels.

---

## Scoring System

### Point Values

| Severity | Points per Instance | Rationale |
|----------|---------------------|-----------|
| 🔴 High | 15 | Strong AI indicators, must fix |
| 🟡 Medium | 8 | Common AI patterns, should fix |
| 🟢 Low | 3 | Minor quirks, optional fix |
| Long sentences (>40 words) | 5 | Structural AI pattern |

### Research-Based Factors (ViDetect)

| Factor | Points | Detection Method |
|--------|--------|------------------|
| Perplexity uniformity | +10 | Văn bản quá "mượt", ít surprising |
| Burstiness (low) | +8 | Độ dài câu đồng đều |
| Missing particles | +5 | Thiếu "thì", "mà", "đấy", "nhỉ" |
| Missing reduplication | +3 | Ít từ láy (tám chuyện, đi dạo) |
| Perfect grammar | +3 | Không có lỗi nào (suspicious) |
| Abstract noun ratio | +5 | >30% danh từ trừu tượng |

### Maximum Score

- **Cap at 100 points**
- Score represents density of AI patterns, not binary detection

---

## Level Classifications

| Score | Level | Action Required |
|-------|-------|-----------------|
| 0-19 | ✅ Tự nhiên | No changes needed |
| 20-39 | ⚠️ Nghi ngờ nhẹ | Minor adjustments |
| 40-59 | 🔧 Có dấu hiệu AI | Moderate editing |
| 60-79 | 📝 Nhiều dấu hiệu AI | Significant revision |
| 80-100 | 🚨 Rõ ràng AI-generated | Major rewrite needed |

---

## Context Adjustments

### Technical Documents (SOP, IT docs)

- **Stricter threshold**: Score >30 = needs revision
- **Focus on**: Puffery words, rigid structures
- **Acceptable**: Formal vocabulary, technical terms

### Business Communication (Email, proposals)

- **Moderate threshold**: Score >50 = needs revision
- **Focus on**: Natural flow, personal pronouns
- **Acceptable**: Some formality in proposals

### Academic Papers

- **Strict threshold**: Score >25 = needs revision
- **Focus on**: Evidence-based statements, citations
- **Acceptable**: Complex sentences with proper structure

### Marketing Content

- **Lenient threshold**: Score >70 = needs revision
- **Focus on**: Excessive puffery, generic claims
- **Acceptable**: Persuasive language with specific data

### Creative Writing

- **Lenient threshold**: Score >50 = needs revision
- **Focus on**: Personal voice, cultural references, emotional authenticity
- **Acceptable**: Some imperfections, varied structures

---

## Decision Matrix

| Score | Technical | Business | Academic | Marketing | Creative |
|-------|-----------|----------|----------|-----------|----------|
| 0-20 | ✅ OK | ✅ OK | ✅ OK | ✅ OK | ✅ OK |
| 21-40 | 🔧 Fix | ✅ OK | 🔧 Fix | ✅ OK | ✅ OK |
| 41-60 | 📝 Rewrite | ⚠️ Review | 📝 Rewrite | ✅ OK | ⚠️ Review |
| 61-80 | 🚨 Major | 🔧 Fix | 🚨 Major | ⚠️ Review | 🔧 Fix |
| 81-100 | 🚨 Major | 📝 Rewrite | 🚨 Major | 🔧 Fix | 📝 Rewrite |

---

## False Positive Considerations

### May Trigger High Scores But Acceptable

- **Legal documents**: Formal structure required
- **Traditional writing**: Classical Vietnamese patterns
- **Translated content**: May inherit source language patterns
- **Highly technical**: Complex sentences necessary for precision

### Human Judgment Required

Always apply context and user intent:
- Is this the appropriate register for the audience?
- Does the content achieve its communication goal?
- Are patterns excessive or just formal?

---

## Research-Based Validation

### From ViDetect Dataset (6.800 samples)

**High-confidence indicators:**
1. **Perplexity < threshold**: AI text has lower perplexity
2. **Burstiness < 0.3**: Độ dài câu quá đồng đều
3. **Missing final particles**: "nhỉ", "đấy", "ạ", "dạ"
4. **Abstract/Concrete ratio > 1.5**: Quá nhiều danh từ trừu tượng

**Medium-confidence indicators:**
1. **No reduplication**: Thiếu từ láy
2. **Missing classifiers**: "một bàn" vs "một cái bàn"
3. **Perfect grammar**: Không có lỗi chính tả
4. **No personal anecdotes**: Thiếu "tôi nhớ", "lần đó"

### Validation Process

When score is borderline (40-60):
1. Check perplexity indicators
2. Verify particle usage
3. Assess abstract noun ratio
4. Apply human judgment
