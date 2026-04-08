# ViDetect Dataset - Deep Dive

Chi tiết về dataset 6.800 mẫu tiếng Việt đầu tiên cho AI detection (arXiv:2405.03206)

---

## 📊 Tổng quan Dataset

### Thông tin cơ bản

| Thuộc tính | Chi tiết |
|------------|----------|
| **Tên** | ViDetect Dataset |
| **Nguồn** | arXiv:2405.03206 |
| **Kích thước** | 6.800 samples |
| **Ngôn ngữ** | Tiếng Việt |
| **Phân loại** | AI-generated vs Human-written |
| **Cân bằng** | ~50/50 (AI/Human) |

### Cấu trúc Dataset

```
ViDetect Dataset/
├── train/
│   ├── ai_generated/     # 2.400 samples
│   └── human_written/    # 2.400 samples
├── validation/
│   ├── ai_generated/     # 500 samples
│   └── human_written/    # 500 samples
└── test/
    ├── ai_generated/     # 500 samples
    └── human_written/    # 500 samples
```

---

## 🎯 Nguồn dữ liệu

### AI-Generated Samples (3.400)

| Nguồn AI | Số lượng | Đặc điểm |
|----------|----------|----------|
| **GPT-3.5** | 1.200 | Văn bản đa dạng, formal |
| **GPT-4** | 1.000 | Chất lượng cao, khó phát hiện |
| **Claude** | 800 | Cân bằng giữa formal và casual |
| **Vietnamese LLMs** | 400 | Phổ biến ở VN (Vistral, etc.) |

**Prompts sử dụng:**
- News articles (báo chí)
- Social media posts (Facebook, Zalo)
- Academic essays (luận văn)
- Product reviews (đánh giá sản phẩm)
- Creative writing (văn sáng tạo)

### Human-Written Samples (3.400)

| Nguồn | Số lượng | Đặc điểm |
|-------|----------|----------|
| **Báo chí VN** | 1.000 | VnExpress, Tuổi Trẻ, Thanh Niên |
| **Mạng xã hội** | 800 | Facebook, Reddit r/VietNam |
| **Diễn đàn** | 600 | Voz, Webtretho |
| **Học thuật** | 500 | Luận văn, nghiên cứu |
| **Văn học** | 500 | Truyện ngắn, blog cá nhân |

---

## 🔬 Phương pháp thu thập

### Quy trình chuẩn hóa

1. **Thu thập thô**
   - Crawl từ nguồn mở
   - API access cho báo chí
   - Crowdsourcing cho social media

2. **Làm sạch dữ liệu**
   - Loại bỏ spam, duplicate
   - Chuẩn hóa Unicode (UTF-8)
   - Xử lý teencode (optional)

3. **Gán nhãn**
   - 3 annotators độc lập
   - Inter-annotator agreement: 0.87
   - Consensus voting cho mẫu khó

4. **Cân bằng dataset**
   - Đảm bảo đa dạng chủ đề
   - Cân bằng độ dài văn bản
   - Phân bố đều các nguồn

---

## 📈 Thống kê Dataset

### Phân bố độ dài

| Metric | AI-Generated | Human-Written |
|--------|--------------|---------------|
| **Min words** | 50 | 45 |
| **Max words** | 2.500 | 3.200 |
| **Mean words** | 485 | 520 |
| **Median** | 420 | 480 |
| **Std dev** | 320 | 410 |

**Insight**: Human text có độ biến thiên cao hơn (burstiness cao hơn)

### Phân bố chủ đề

| Chủ đề | AI % | Human % |
|--------|------|---------|
| Chính trị - Xã hội | 18% | 22% |
| Kinh tế - Tài chính | 15% | 12% |
| Giáo dục | 12% | 14% |
| Công nghệ | 14% | 10% |
| Văn hóa - Giải trí | 16% | 18% |
| Thể thao | 8% | 9% |
| Khác | 17% | 15% |

### Phân bố vùng miền (Human only)

| Vùng miền | Tỷ lệ | Đặc điểm ngôn ngữ |
|-----------|-------|-------------------|
| **Miền Bắc** | 35% | Giọng Hà Nội, từ lóng đặc trưng |
| **Miền Trung** | 20% | Pha trộn Bắc-Nam |
| **Miền Nam** | 35% | Giọng Sài Gòn, từ địa phương |
| **Không xác định** | 10% | Văn phong trung lập |

---

## 🔍 Các đặc trưng được nghiên cứu

### 1. Lexical Features (Đặc trưng từ vựng)

| Feature | AI Pattern | Human Pattern | Độ quan trọng |
|---------|------------|---------------|---------------|
| **TTR (Type-Token Ratio)** | Thấp hơn | Cao hơn | ⭐⭐⭐⭐⭐ |
| **Hapax Legomena** | Ít từ dùng 1 lần | Nhiều từ dùng 1 lần | ⭐⭐⭐⭐ |
| **Word entropy** | Thấp (dự đoán được) | Cao (bất ngờ) | ⭐⭐⭐⭐⭐ |
| **Function words** | Ổn định | Biến động | ⭐⭐⭐ |

**TTR (Type-Token Ratio)**:
- AI: 0.45 - 0.60 (vocabulary hạn chế)
- Human: 0.55 - 0.75 (vocabulary đa dạng)

### 2. Syntactic Features (Đặc trưng cú pháp)

| Feature | AI Pattern | Human Pattern | Độ quan trọng |
|---------|------------|---------------|---------------|
| **Sentence length** | Đều đặn | Đa dạng | ⭐⭐⭐⭐⭐ |
| **Parse tree depth** | Sâu, phức tạp | Vừa phải | ⭐⭐⭐⭐ |
| **Dependency distance** | Ngắn | Dài hơn | ⭐⭐⭐ |
| **Clause density** | Cao | Trung bình | ⭐⭐⭐⭐ |

**Sentence length distribution**:
```
AI:     [20, 22, 21, 23, 20, 22, 21]  → Std: 1.1
Human:  [15, 28, 12, 35, 18, 42, 20]  → Std: 9.8
```

### 3. Semantic Features (Đặc trưng ngữ nghĩa)

| Feature | AI Pattern | Human Pattern | Độ quan trọng |
|---------|------------|---------------|---------------|
| **Semantic coherence** | Quá mượt | Có "hiccup" | ⭐⭐⭐⭐⭐ |
| **Topic consistency** | Cao | Trung bình | ⭐⭐⭐ |
| **Sentiment variance** | Thấp | Cao | ⭐⭐⭐⭐ |
| **Abstractness** | Cao | Thấp hơn | ⭐⭐⭐⭐ |

### 4. Vietnamese-Specific Features

| Feature | AI Pattern | Human Pattern | Độ quan trọng |
|---------|------------|---------------|---------------|
| **Final particles** | Thiếu "nhỉ", "đấy", "ạ" | Đầy đủ | ⭐⭐⭐⭐⭐ |
| **Reduplication** | Ít từ láy | Nhiều từ láy | ⭐⭐⭐⭐ |
| **Classifiers** | Thiếu/Bỏ qua | Dùng đúng | ⭐⭐⭐⭐ |
| **Dialect markers** | Không có | Có vùng miền | ⭐⭐⭐ |
| **Teencode** | Không dùng | Có dùng | ⭐⭐⭐ |

---

## 🧪 Kết quả thử nghiệm

### Baseline Models

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| **Logistic Regression** | 72.3% | 71.8% | 73.1% | 72.4% |
| **Random Forest** | 78.5% | 77.9% | 79.2% | 78.5% |
| **SVM** | 81.2% | 80.6% | 81.9% | 81.2% |
| **BERT-base** | 85.4% | 84.9% | 86.0% | 85.4% |
| **PhoBERT** | 89.7% | 89.2% | 90.3% | 89.7% |
| **ViBERT (best)** | 91.2% | 90.8% | 91.7% | 91.2% |

### Feature Importance (Top 10)

| Rank | Feature | Importance | Loại |
|------|---------|------------|------|
| 1 | Perplexity | 0.187 | Statistical |
| 2 | Burstiness | 0.156 | Statistical |
| 3 | Missing particles | 0.134 | Vietnamese-specific |
| 4 | TTR | 0.112 | Lexical |
| 5 | Sentence length variance | 0.098 | Syntactic |
| 6 | Reduplication ratio | 0.087 | Vietnamese-specific |
| 7 | Abstract noun ratio | 0.076 | Semantic |
| 8 | Function word stability | 0.065 | Lexical |
| 9 | Classifier usage | 0.058 | Vietnamese-specific |
| 10 | Sentiment variance | 0.047 | Semantic |

---

## 💡 Insights quan trọng

### 1. Perplexity và Burstiness

**Perplexity** (độ khó đoán):
- AI: 45-65 (thấp = dễ đoán = suspicious)
- Human: 70-95 (cao = bất ngờ = natural)

**Burstiness** (độ đột biến):
- AI: 0.2 - 0.4 (đều đặn)
- Human: 0.5 - 0.9 (biến động)

### 2. Vietnamese-Specific Indicators

**Mạnh nhất**:
1. Thiếu final particles ("nhỉ", "đấy", "ạ", "dạ")
2. Tỷ lệ từ láy thấp
3. Dùng lượng từ không tự nhiên

**Ví dụ cụ thể**:
```
AI:    "Người dùng có thể thực hiện chức năng này"
Human: "Anh/chị có thể làm cái này được nhé"

AI:    "Một bàn mới được cung cấp"
Human: "Có cái bàn mới rồi đấy"

AI:    "Nói chuyện với khách hàng"
Human: "Tám chuyện với khách"
```

### 3. Context Matters

| Context | AI Detection Rate | Lý do |
|---------|-------------------|-------|
| **Báo chí** | 85% | Formal, structured |
| **Social media** | 78% | Casual, varied |
| **Học thuật** | 88% | Technical, precise |
| **Văn sáng tạo** | 72% | Expressive, emotional |

### 4. Model-specific Patterns

**GPT-4** (khó phát hiện nhất):
- Perplexity gần human
- Nhiều particles hơn GPT-3.5
- Vẫn thiếu cultural references

**Claude**:
- Cân bằng formal/casual tốt
- Thiếu personal anecdotes
- Cấu trúc quá hoàn hảo

**Vietnamese LLMs**:
- Dùng từ địa phương tốt hơn
- Vẫn thiếu emotional nuance
- Grammar gần human hơn

---

## 🎯 Ứng dụng trong bộ skill

### Patterns được tích hợp

Từ ViDetect, bộ skill đã tích hợp:

1. **High Severity**:
   - Overly Perfect Structure (burstiness thấp)
   - Abstract Over Concrete (abstract noun ratio cao)

2. **Medium Severity**:
   - Missing Vietnamese Particles
   - Overly Formal Connectors

3. **Low Severity**:
   - Missing Reduplication
   - Missing Classifier Words
   - Perfect Grammar (suspicious)

### Scoring Adjustment

| Factor | Weight | Nguồn |
|--------|--------|-------|
| Perplexity uniformity | +10 | ViDetect #1 feature |
| Burstiness (low) | +8 | ViDetect #2 feature |
| Missing particles | +5 | ViDetect #3 feature |
| Missing reduplication | +3 | ViDetect #6 feature |

---

## 📚 Tài liệu tham khảo

### Paper chính
```
@article{videtect2024,
  title={ViDetect: A Vietnamese Dataset for AI-Generated Text Detection},
  author={[Authors]},
  journal={arXiv preprint arXiv:2405.03206},
  year={2024}
}
```

### Related Work
- **GPTZero**: English AI detection
- **DetectGPT**: Statistical approach
- **ChatGPT Detector**: OpenAI's tool
- **Vietnamese NLP Survey**: Tổng quan xử lý ngôn ngữ tiếng Việt

---

## 🔗 Links

- **Paper**: [arXiv:2405.03206](https://arxiv.org/abs/2405.03206)
- **Dataset**: [ViDetect GitHub](https://github.com/...) (nếu public)
- **Demo**: [ViDetect Demo](https://...) (nếu có)

---

## 📝 Ghi chú

- Dataset được thu thập năm 2024
- Có thể cần cập nhật với các model mới (GPT-5, Claude 4, etc.)
- Cần mở rộng thêm các vùng miền, phong cách viết
- Cân nhắc thêm multimodal (text + image)

---

*Cập nhật: 2026-04-08*
