# Research Foundation - Tổng hợp nguồn nghiên cứu

Tổng hợp tất cả các nguồn nghiên cứu được tận dụng trong bộ skill.

---

## 📚 Tổng quan các nguồn nghiên cứu

| Nguồn | Năm | Đóng góp chính | File liên quan |
|-------|-----|----------------|----------------|
| **ViDetect Dataset** | 2024 | 6.800 mẫu tiếng Việt, Top 10 features | `videtect-research.md` |
| **Multilingual-E5 & BERT** | 2026 | Vietnamese-specific AI detection | `SKILL.md` (Layer 4) |
| **Wikipedia: Signs of AI Writing** | 2024 | Generic AI patterns adapted cho VN | `ai-patterns-catalog.md` |
| **Stylometry Research** | Ongoing | Writing style analysis | `semantic-analysis.md` |
| **Vietnamese NLP Community** | Ongoing | Linguistic features, particles | Toàn bộ skill |

---

## 1️⃣ ViDetect Dataset (arXiv:2405.03206)

### Thông tin cơ bản
- **Tác giả**: Vietnamese NLP Research Group
- **Năm**: 2024
- **Kích thước**: 6.800 samples (3.400 AI + 3.400 Human)
- **Ngôn ngữ**: Tiếng Việt

### Đóng góp cho bộ skill

#### A. 20 Patterns (từ Top 10 Features)

| Rank | Feature | Pattern trong skill | Severity |
|------|---------|---------------------|----------|
| 1 | Perplexity | Overly Perfect Structure | 🔴 High |
| 2 | Burstiness | Sentence length uniformity | 🔴 High |
| 3 | Missing particles | Missing Vietnamese Particles | 🟡 Medium |
| 4 | TTR | Abstract Over Concrete | 🔴 High |
| 5 | Sentence variance | - | (Scoring) |
| 6 | Reduplication | Missing Reduplication | 🟢 Low |
| 7 | Abstract nouns | Abstract Over Concrete | 🔴 High |
| 8 | Function words | - | (Scoring) |
| 9 | Classifiers | Missing Classifier Words | 🟢 Low |
| 10 | Sentiment variance | Lack of Personal Voice | 🟡 Medium |

#### B. Scoring Weights

```markdown
| Factor | Weight | Nguồn |
|--------|--------|-------|
| Perplexity uniformity | +10 | ViDetect #1 |
| Burstiness (low) | +8 | ViDetect #2 |
| Missing particles | +5 | ViDetect #3 |
| Missing reduplication | +3 | ViDetect #6 |
| Perfect grammar | +3 | ViDetect insight |
```

#### C. Vietnamese-Specific Indicators

- **Final particles**: "nhỉ", "đấy", "ạ", "dạ"
- **Reduplication**: "tám chuyện", "đi dạo"
- **Classifiers**: "cái", "chiếc", "con"
- **Dialect markers**: Vùng miền đặc trưng

#### D. Model Performance Benchmarks

| Model | Accuracy | Dùng để so sánh |
|-------|----------|-----------------|
| Logistic Regression | 72.3% | Baseline |
| Random Forest | 78.5% | Baseline |
| SVM | 81.2% | Baseline |
| BERT-base | 85.4% | Multilingual |
| PhoBERT | 89.7% | Vietnamese-specific |
| **ViBERT** | **91.2%** | **Best** |

---

## 2️⃣ Multilingual-E5 & BERT Research (Springer 2026)

### Thông tin cơ bản
- **Tựa đề**: "Detecting AI-Generated Vietnamese News Articles with Multilingual-E5 and BERT"
- **Nhà xuất bản**: Springer
- **Năm**: 2026

### Đóng góp cho bộ skill

#### A. Cross-lingual Transfer Learning

**Insight**: Các features từ tiếng Anh có thể transfer sang tiếng Việt:
- Perplexity (universal)
- Burstiness (universal)
- Semantic coherence (universal)

**Adaptation cho tiếng Việt**:
- Thêm particles, reduplication
- Điều chỉnh cho cấu trúc câu tiếng Việt
- Thêm cultural context

#### B. Multilingual-E5 Embeddings

**Ứng dụng trong skill**:
- Semantic similarity analysis
- Cross-reference với corpus
- Context understanding

#### C. BERT-based Features

| Feature | Tiếng Anh | Tiếng Việt (Adapted) |
|---------|-----------|---------------------|
| Attention patterns | Có | Có (PhoBERT) |
| Token probabilities | Có | Có |
| Layer-wise analysis | Có | Có |

---

## 3️⃣ Wikipedia: Signs of AI Writing

### Thông tin cơ bản
- **Nguồn**: Wikipedia + Community contributions
- **Năm cập nhật**: 2024
- **Phạm vi**: Generic AI writing signs

### Đóng góp cho bộ skill

#### A. Generic AI Patterns (Adapted cho tiếng Việt)

| Pattern gốc (EN) | Pattern VN | Severity |
|------------------|------------|----------|
| "In today's world..." | "Trong thế giới ngày nay..." | 🔴 High |
| "It is important to note..." | "Cần lưu ý rằng..." | 🟡 Medium |
| "On one hand... on the other..." | "Mặt khác..." lặp lại | 🟡 Medium |
| Perfect grammar | Không có lỗi chính tả | 🟢 Low |
| Repetitive structure | Câu đều đều | 🟡 Medium |

#### B. Adaptation cho tiếng Việt

**Thêm vào**:
- Từ Hán Việt quá nhiều
- Thiếu từ đuôi câu
- Không có từ láy

**Bỏ qua** (không phù hợp):
- English-specific idioms
- Western cultural references

---

## 4️⃣ Stylometry Research

### Thông tin cơ bản
- **Lĩnh vực**: Authorship attribution, writing style analysis
- **Áp dụng**: AI vs Human detection

### Đóng góp cho bộ skill

#### A. Writing Style Features

| Feature | AI Pattern | Human Pattern | Trong skill |
|---------|------------|---------------|-------------|
| **Vocabulary richness** | Hạn chế | Đa dạng | TTR analysis |
| **Syntactic complexity** | Quy tắc | Linh hoạt | Sentence structure |
| **Consistency** | Cao | Trung bình | Tone analysis |
| **Idiosyncrasies** | Không | Có | Personal voice |

#### B. Authorship Attribution Techniques

**Ứng dụng**:
- Detect "AI voice" vs "Human voice"
- Identify writing fingerprints
- Cross-reference với known samples

---

## 5️⃣ Vietnamese NLP Community

### Nguồn đóng góp
- **Underthesea**: Vietnamese NLP toolkit
- **VnCoreNLP**: Core NLP for Vietnamese
- **PhoBERT**: Pre-trained language model
- **Community**: Linguists, researchers

### Đóng góp cho bộ skill

#### A. Linguistic Features

| Feature | Mô tả | Trong skill |
|---------|-------|-------------|
| **Word segmentation** | Tách từ tiếng Việt | Pattern matching |
| **POS tagging** | Gán nhãn từ loại | Grammar analysis |
| **Dependency parsing** | Phân tích cú pháp | Sentence structure |
| **Named entities** | Nhận diện thực thể | Cultural refs |

#### B. Vietnamese-Specific Insights

**Từ đuôi câu (Final particles)**:
- "nhỉ" - confirmation
- "đấy" - emphasis
- "ạ/dạ" - respect
- "thôi" - limitation

**Từ láy (Reduplication)**:
- "tám chuyện" (chat)
- "đi dạo" (stroll)
- "lê la" (hang out)

**Lượng từ (Classifiers)**:
- "cái" - general objects
- "chiếc" - vehicles, furniture
- "con" - animals

---

## 🔄 Cách tất cả nguồn kết hợp trong skill

### Luồng tích hợp

```
User Input (Vietnamese text)
        ↓
┌─────────────────────────────────────────┐
│ 1. PATTERN MATCHING                     │
│    - ViDetect patterns (20)             │
│    - Wikipedia patterns (adapted)       │
│    - Vietnamese NLP features            │
└─────────────────────────────────────────┘
        ↓
┌─────────────────────────────────────────┐
│ 2. SEMANTIC ANALYSIS                    │
│    - Multilingual-E5 embeddings         │
│    - Stylometry features                │
│    - Vietnamese linguistic analysis     │
└─────────────────────────────────────────┘
        ↓
┌─────────────────────────────────────────┐
│ 3. SCORING                              │
│    - ViDetect weights                   │
│    - Context adjustments                │
│    - Confidence calculation             │
└─────────────────────────────────────────┘
        ↓
┌─────────────────────────────────────────┐
│ 4. SUGGESTIONS                          │
│    - Research-backed fixes              │
│    - Vietnamese-specific improvements   │
│    - Human-style alternatives           │
└─────────────────────────────────────────┘
        ↓
Final Report
```

### Ví dụ tích hợp

**Input**: "Trong bối cảnh hiện nay..."

**Phân tích đa nguồn**:
1. **ViDetect**: "Trong bối cảnh" = Pattern #15 (Overly formal connector)
2. **Wikipedia**: "In today's context" adaptation
3. **Vietnamese NLP**: Thiếu particles, Hán Việt nhiều
4. **Stylometry**: Formal register, impersonal
5. **Multilingual-E5**: Low semantic surprise

**Kết luận**: 🔴 High severity - Must fix

**Đề xuất**: "Hiện nay..." hoặc "Bây giờ..."

---

## 📊 Tổng hợp đóng góp theo component

| Component | Nguồn chính | Nguồn phụ |
|-----------|-------------|-----------|
| **20 Patterns** | ViDetect | Wikipedia, VN NLP |
| **Scoring** | ViDetect | Multilingual-E5 |
| **Semantic Analysis** | Stylometry | Multilingual-E5 |
| **Vietnamese-specific** | VN NLP | ViDetect |
| **Context Guides** | All sources | Community |
| **Examples** | ViDetect | Wikipedia, VN NLP |

---

## 🎯 Unique Value của bộ skill

### Không chỉ là tổng hợp

Bộ skill **không chỉ copy** từ các nguồn mà **tích hợp và adapt**:

1. **ViDetect** → Patterns + Scoring weights
2. **Multilingual-E5** → Cross-lingual validation
3. **Wikipedia** → Generic patterns adapted cho VN
4. **Stylometry** → Deep semantic analysis
5. **VN NLP** → Linguistic features, cultural context

### Giá trị độc đáo

- **Vietnamese-first**: Không phải adaptation từ English
- **Research-backed**: Mỗi pattern có cơ sở khoa học
- **Context-aware**: 4 contexts với adjustments riêng
- **Actionable**: Không chỉ detect mà còn suggest fixes

---

## 📚 Tài liệu tham khảo đầy đủ

### Papers
1. ViDetect: arXiv:2405.03206 (2024)
2. Multilingual-E5 & BERT: Springer 2026
3. Stylometry in Authorship Attribution: [Various]

### Tools
1. Underthesea: https://github.com/undertheseanlp
2. VnCoreNLP: https://github.com/vncorenlp
3. PhoBERT: https://github.com/VinAIResearch/PhoBERT

### Community
1. Vietnamese NLP Group
2. r/VietNam Reddit
3. Voz Forums

---

## 🔄 Cập nhật

Bộ skill sẽ được cập nhật khi:
- Có nghiên cứu mới về Vietnamese AI detection
- Có model AI mới (GPT-5, Claude 4, etc.)
- Có feedback từ community
- Có dataset mới lớn hơn

---

*Cập nhật: 2026-04-08*
