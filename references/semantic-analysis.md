# Semantic Analysis Guide

Deep semantic analysis to detect AI-generated content beyond surface patterns.

---

## Overview

While pattern matching catches obvious AI tells, sophisticated AI-generated text can bypass these checks by:
- Varying vocabulary
- Adjusting sentence structures
- Adding "human-like" imperfections

Semantic analysis examines **meaning, coherence, and authenticity** that are harder to fake.

---

## Semantic Coherence Check

### 1. Argument Depth Analysis

| Aspect | AI Characteristic | Human Characteristic | Detection Method |
|--------|-------------------|---------------------|------------------|
| **Surface vs Deep** | Generic statements, no nuance | Specific insights, acknowledges complexity | Check for hedging words ("có lẽ", "tùy trường hợp") |
| **Evidence quality** | Vague references ("nhiều người", "các nghiên cứu") | Specific citations, personal data | Count specific vs abstract references |
| **Counter-arguments** | Rarely acknowledges opposing views | Often mentions limitations or alternatives | Look for "tuy nhiên", "mặc dù", "có thể" |

**Example:**
- ❌ AI: "AI rất hữu ích cho giáo dục"
- ✅ Human: "AI giúp tôi tiết kiệm 2 giờ chuẩn bị bài, nhưng học sinh thì..."

---

### 2. Logical Flow Analysis

| Pattern | AI | Human |
|---------|-----|-------|
| **Transitions** | Always smooth, predictable | Sometimes abrupt, tangential |
| **Structure** | Perfect outline format | Organic, may "nhảy cóc" |
| **Self-correction** | Never | Occasional "À không", "Ý tôi là" |
| **Digressions** | Rare | Common in longer texts |

**AI Red Flags:**
- Every paragraph exactly same length
- Transitions always use "hơn nữa", "ngoài ra"
- Never goes off-topic
- Perfect topic sentences

**Human Indicators:**
- Varied paragraph lengths
- Occasional "mà" (change of thought)
- "Nói đi nói lại" (repetition for emphasis)
- "À, quên mất..." (self-correction)

---

### 3. Consistency Check

| Element | AI Pattern | Human Pattern |
|---------|-----------|---------------|
| **Tone** | Consistent throughout | Shifts with emotional state |
| **Formality** | Stable | Varies by topic importance |
| **Perspective** | Third-person or consistent first-person | Mixes personal and general |
| **Verb tense** | Strictly consistent | Occasional shifts |

**Example of AI consistency (suspicious):**
> "Dự án đã hoàn thành. Kết quả rất tốt. Team đã làm việc chăm chỉ."

**Example of human inconsistency (natural):**
> "Dự án xong rồi. Kết quả... ừm, cũng được. Team thì vất vả lắm."

---

## Human Elements Detection

### Personal Voice Markers

Check for these elements that AI struggles to replicate:

#### 1. Personal Anecdotes
**Indicators:**
- "Lần đó tôi..."
- "Hồi trước..."
- "Nhớ hồi..."
- "Có lần..."

**Why AI struggles:**
- Requires real experiences
- Needs specific temporal markers
- Must be coherent with overall narrative

#### 2. Opinion/Stance
**Indicators:**
- "Tôi nghĩ..."
- "Theo tôi..."
- "Tôi thấy..."
- "Tôi tin..."

**AI patterns:**
- "Có thể nói..." (hedging)
- "Một số người cho rằng..." (distancing)
- "Nghiên cứu cho thấy..." (appeal to authority)

#### 3. Cultural References
**Vietnamese-specific:**
- Địa danh: "hẻm Sài Gòn", "phố cổ Hà Nội"
- Món ăn: "cơm tấm", "bún chả", "trà đá"
- Phong tục: "đi đám cưới", "lì xì", "cúng giỗ"
- Thời gian: "giờ tan tầm", "trưa nắng"

**Why important:**
- AI may use generic references
- Human uses specific, lived experiences
- Cultural nuance hard to fake

#### 4. Emotional Nuance
**Beyond basic emotions:**
- Not just "vui/buồn"
- But "hào hứng", "băn khoăn", "phân vân", "hối hận"
- Physical manifestations: "lòng nhẹ nhõm", "bụng cồn cào"

**AI limitations:**
- Tends toward basic emotional labels
- Lacks physical/somatic descriptions
- Emotional arc too perfect

#### 5. Imperfections
**Natural human errors:**
- Typos ("thế" → "thễ")
- Grammar slips ("làm việc này" → "làm cái này")
- False starts: "Cái này... à không, cái kia..."
- Repetition: "Nói thật, nói thật là..."

**Note:** Don't penalize minor errors in informal contexts

#### 6. Idiosyncrasies
**Personal writing habits:**
- Favorite phrases: "Thật ra là...", "Kiểu như..."
- Capitalization quirks
- Punctuation habits
- Emoji usage patterns

---

## Argument Structure Analysis

### AI Argument Patterns

```
Introduction (perfect hook)
    ↓
Point 1 (topic sentence + evidence)
    ↓
Point 2 (topic sentence + evidence)
    ↓
Point 3 (topic sentence + evidence)
    ↓
Conclusion (summary + call to action)
```

**Red flags:**
- Always 3 points
- Each paragraph exactly 4-5 sentences
- Transitions: "Thứ nhất", "Thứ hai", "Thứ ba"
- Never deviates from outline

### Human Argument Patterns

```
Introduction (may start with anecdote)
    ↓
Main point (may mix multiple ideas)
    ↓
Tangent (related but not planned)
    ↓
Back to main point
    ↓
Another point (different length)
    ↓
Conclusion (may be abrupt or personal)
```

**Indicators:**
- Varied paragraph lengths
- Occasional "mà" (change of direction)
- "Nhân tiện..." (digression)
- "Tóm lại..." or just ends

---

## Confidence Assessment Framework

### Certainty Levels

| Level | Criteria | Action |
|-------|----------|--------|
| 🔴 **High** | >10 patterns + semantic red flags | Likely AI-generated |
| 🟡 **Medium** | 5-10 patterns OR semantic concerns | Needs review |
| 🟢 **Low** | <5 patterns + no semantic issues | Likely human-written |

### Semantic Red Flags (High Confidence)

1. **Zero personal elements**: No anecdotes, opinions, or cultural references
2. **Perfect structure**: Every paragraph same length, perfect transitions
3. **Surface-level only**: No depth, no nuance, no complexity
4. **Generic throughout**: Could apply to any similar topic
5. **No imperfections**: Zero errors, zero self-corrections

### Semantic Green Flags (Human Indicators)

1. **Personal voice**: Clear opinions, anecdotes, experiences
2. **Cultural specificity**: References to specific places, foods, customs
3. **Emotional depth**: Nuanced feelings, physical sensations
4. **Organic structure**: Varied paragraph lengths, occasional tangents
5. **Minor imperfections**: Natural errors, self-corrections

---

## Context-Specific Semantic Analysis

### Technical Documents
**Acceptable:**
- Consistent structure (required for clarity)
- Formal tone (appropriate for domain)
- Precise terminology

**Suspicious:**
- No specific data/metrics
- Generic problem statements
- Perfect grammar in informal notes

### Business Communication
**Acceptable:**
- Professional but warm tone
- Some structure (for clarity)
- Occasional formality

**Suspicious:**
- No personal pronouns ("anh/chị")
- Overly perfect politeness
- Generic business jargon without specifics

### Creative Writing
**Acceptable:**
- Varied structures
- Emotional expression
- Cultural references
- Imperfections

**Suspicious:**
- Perfect prose
- Generic descriptions
- No cultural grounding
- Emotional arc too perfect

### Academic Papers
**Acceptable:**
- Formal structure
- Citations and evidence
- Complex arguments

**Suspicious:**
- No specific citations
- Generic literature review
- Perfect grammar in informal sections

---

## Practical Application

### Step-by-Step Semantic Analysis

1. **Read for personal voice**
   - Any "I" statements?
   - Any personal experiences?
   - Any opinions/stance?

2. **Check for cultural specificity**
   - Specific places mentioned?
   - Cultural references?
   - Local context?

3. **Analyze argument depth**
   - Surface-level or deep?
   - Acknowledges complexity?
   - Specific evidence?

4. **Evaluate structure**
   - Too perfect?
   - Varied and organic?
   - Any self-corrections?

5. **Assess emotional authenticity**
   - Basic or nuanced?
   - Physical/somatic details?
   - Natural emotional arc?

### Reporting Template

```markdown
## Semantic Analysis

**Personal Voice**: [Strong / Weak / Absent]
- Evidence: [specific examples]

**Cultural Specificity**: [High / Medium / Low]
- Evidence: [specific references]

**Argument Depth**: [Deep / Surface]
- Evidence: [specific insights]

**Structure**: [Organic / Too perfect]
- Evidence: [paragraph analysis]

**Emotional Authenticity**: [Authentic / Generic]
- Evidence: [emotional descriptions]

**Overall Semantic Assessment**: [Human / Likely AI / Uncertain]
```

---

## Limitations

### What Semantic Analysis Can Detect
- Lack of personal voice
- Surface-level arguments
- Overly perfect structures
- Generic cultural references

### What It Cannot Reliably Detect
- AI trained on specific human samples
- Text with heavy human editing
- Professional ghostwriting
- Non-native speaker writing

### Always Combine With
- Pattern matching (surface level)
- Context consideration
- Human judgment
- Multiple samples for comparison

---

## Research Foundation

Semantic analysis techniques adapted from:
- **Stylometry research**: Writing style analysis
- **Authorship attribution**: Identifying writers by style
- **Discourse analysis**: How meaning is constructed
- **Psycholinguistics**: How language reflects thought

Key insight: AI can mimic surface patterns but struggles with the **organic, idiosyncratic nature of human thought and expression**.
