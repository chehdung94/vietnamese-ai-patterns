<div align="center">

# 🇻🇳 Vietnamese AI Patterns

**Phát hiện và sửa chữa dấu hiệu văn bản do AI tạo trong tiếng Việt**

[![Version](https://img.shields.io/badge/version-1.2.0-blue.svg)](CHANGELOG.md)
[![License](https://img.shields.io/badge/license-Apache%202.0-green.svg)](LICENSE)
[![Patterns](https://img.shields.io/badge/patterns-20-orange.svg)](references/ai-patterns-catalog.md)
[![Contexts](https://img.shields.io/badge/contexts-4-purple.svg)](references/context-guides/)

[📖 Tài liệu](#tài-liệu) • [🚀 Cài đặt](#cài-đặt) • [💡 Sử dụng](#sử-dụng) • [🤝 Đóng góp](#đóng-góp)

</div>

---

## 📋 Giới thiệu

**Vietnamese AI Patterns** là bộ skill giúp phát hiện các dấu hiệu đặc trưng của văn bản do AI tạo ra trong tiếng Việt và đưa ra đề xuất chỉnh sửa để văn bản tự nhiên hơn.

### ✨ Tính năng nổi bật

- 🔍 **20+ Patterns** - Phát hiện dấu hiệu AI qua 3 mức độ nghiêm trọng
- 🧠 **Phân tích ngữ nghĩa** - Kiểm tra sâu hơn pattern matching
- 📊 **Chấm điểm thông minh** - 0-100 điểm với đánh giá độ tin cậy
- 📝 **Workflow hoàn chỉnh** - Phân tích từng đoạn + toàn tài liệu
- 🎯 **Ngữ cảnh đa dạng** - Technical, Business, Academic, Creative
- 🇻🇳 **Đặc thù tiếng Việt** - Phát hiện thiếu từ đuôi, từ láy, lượng từ

---

## 🚀 Cài đặt

### Cài đặt cho Roo Code

```bash
# 1. Clone repository
git clone https://github.com/yourusername/vietnamese-ai-patterns.git

# 2. Copy vào thư mục skills
cp -r vietnamese-ai-patterns ~/path/to/roo/skills/

# 3. Khởi động lại VS Code
```

**Đường dẫn skills theo hệ điều hành:**
- **Windows**: `%APPDATA%\Code\User\globalStorage\rooveterinaryinc.roo-cline\settings\skills\`
- **Mac**: `~/Library/Application Support/Code/User/globalStorage/rooveterinaryinc.roo-cline/settings/skills/`
- **Linux**: `~/.config/Code/User/globalStorage/rooveterinaryinc.roo-cline/settings/skills/`

### Cài đặt cho Cursor

1. Clone repository
2. Mở **Cursor Settings** → **AI Rules** → **Add Rule**
3. Copy nội dung từ [`SKILL.md`](SKILL.md) vào rule

---

## 💡 Sử dụng

### Cách sử dụng cơ bản

Sau khi cài đặt, chat với AI assistant:

```
"Kiểm tra đoạn văn này có dấu hiệu AI không"
"Review email này cho tự nhiên hơn"
"Phân tích báo cáo này"
"Tài liệu này có phải AI viết không?"
```

### Workflow đầy đủ

Bộ skill sẽ tự động chạy theo [4 bước](WORKFLOW.md) với **tích hợp nghiên cứu**:

```
1. PHÂN TÍCH TÀI LIỆU
   └─ Xác định loại + scan ban đầu
   └─ Dựa trên: ViDetect, VN NLP

2. REVIEW TỪNG ĐOẠN
   └─ Pattern detection (20 patterns)
   └─ Semantic analysis (5 nguồn nghiên cứu)

3. ĐÁNH GIÁ TOÀN TÀI LIỆU
   └─ Tổng hợp điểm (ViDetect weights)
   └─ Mức độ tin cậy (High/Medium/Low)

4. ĐỀ XUẤT CHỈNH SỬA
   └─ Must fix / Should fix / Optional
   └─ Research-backed suggestions
```

**Cách tận dụng nghiên cứu**:
- **ViDetect**: 20 patterns + Scoring (perplexity +10, burstiness +8...)
- **Multilingual-E5**: Cross-lingual validation
- **Stylometry**: Deep semantic analysis
- **Vietnamese NLP**: Particles, reduplication, classifiers

[Xem chi tiết workflow →](WORKFLOW.md) | [Xem ví dụ →](EXAMPLE_USAGE.md)

### Ví dụ

**Input** (User gửi báo cáo công việc):
```
"Review đoạn này giúp tôi:

Trong bối cảnh thị trường lao động ngày càng cạnh tranh,
việc tìm kiếm môi trường làm việc phù hợp là một thách thức lớn
đối với người trẻ. Tuy nhiên, với những nỗ lực không ngừng,
chúng ta có thể đạt được thành công."
```

**Output** (AI trả về):
```markdown
## Đánh giá nhanh

**Điểm AI-likeness**: 68/100
**Mức độ**: 📝 Nhiều dấu hiệu AI

### Phát hiện chính
- 🔴 Cao: 4 dấu hiệu
  - "Trong bối cảnh" - Overly formal
  - "ngày càng" - AI pattern
  - "thách thức lớn" - Puffery (không có dữ liệu)
  - "Tuy nhiên, với những nỗ lực" - Rigid structure

### Đề xuất chỉnh sửa (Must Fix)

**Vấn đề**: Dùng từ chung chung, thiếu dữ liệu cụ thể

**Đề xuất**:
```diff
- Trong bối cảnh thị trường lao động ngày càng cạnh tranh,
+ Theo khảo sát của VnExpress (2024), có 65% người trẻ gặp khó khăn
  việc tìm kiếm môi trường làm việc phù hợp là một thách thức lớn
- đối với người trẻ. Tuy nhiên, với những nỗ lực không ngừng,
+ đối với người trẻ. Từ tháng 1-3/2024, team đã tuyển được 15 ứng viên
- chúng ta có thể đạt được thành công.
+ phù hợp, đạt tỷ lệ giữ chân 80%.
```

**Kết quả sau chỉnh sửa**:
> "Theo khảo sát của VnExpress (2024), có 65% người trẻ gặp khó khăn
> trong việc tìm kiếm môi trường làm việc phù hợp. Từ tháng 1-3/2024,
> team đã tuyển được 15 ứng viên phù hợp, đạt tỷ lệ giữ chân 80%."

**Lý do**:
- Thay "Trong bối cảnh" → Trích dẫn nguồn cụ thể
- Thay "ngày càng cạnh tranh" → Số liệu 65%
- Thay "thách thức lớn" → Nêu vấn đề cụ thể
- Thay "Tuy nhiên, với nỗ lực" → Kết quả đạt được (15 người, 80%)
```
## 📚 Tài liệu

### Tài liệu chính

| File | Mô tả |
|------|-------|
| [`SKILL.md`](SKILL.md) | Tài liệu skill chính (5 layers detection) |
| [`WORKFLOW.md`](WORKFLOW.md) | Workflow review tài liệu 4 bước |
| [`CHANGELOG.md`](CHANGELOG.md) | Lịch sử phiên bản |

### Tài liệu tham khảo

| File | Mô tả |
|------|-------|
| [`EXAMPLE_USAGE.md`](EXAMPLE_USAGE.md) | **Ví dụ sử dụng chi tiết** |
| [`references/research-foundation.md`](references/research-foundation.md) | **Tổng hợp tất cả nguồn nghiên cứu** |
| [`references/ai-patterns-catalog.md`](references/ai-patterns-catalog.md) | 20 patterns đầy đủ |
| [`references/severity-framework.md`](references/severity-framework.md) | Hệ thống chấm điểm |
| [`references/semantic-analysis.md`](references/semantic-analysis.md) | Phân tích ngữ nghĩa sâu |
| [`references/videtect-research.md`](references/videtect-research.md) | Chi tiết ViDetect Dataset |
| [`references/before-after-examples.md`](references/before-after-examples.md) | 8 ví dụ thực tế |

### Ngữ cảnh sử dụng

| Ngữ cảnh | File |
|----------|------|
| Technical | [`technical-writing.md`](references/context-guides/technical-writing.md) |
| Business | [`business-communication.md`](references/context-guides/business-communication.md) |
| Academic | [`academic-papers.md`](references/context-guides/academic-papers.md) |
| Creative | [`creative-writing.md`](references/context-guides/creative-writing.md) |

---

## 🎯 20 Patterns được hỗ trợ

### 🔴 Mức độ cao (Must fix)
- "Bước ngoặt quan trọng", "vai trò then chốt" - Puffery
- "Hệ sinh thái", "đột phá" - Marketing speak
- "Mặc dù...thách thức" - Cấu trúc cứng nhắc
- Câu đều đều, thiếu "hiccup" - Quá hoàn hảo

### 🟡 Mức độ trung bình (Should fix)
- "Hơn nữa", "đồng thời" - Từ nối AI
- "Tối ưu hóa", "thực thi" - Hán Việt dư thừa
- "Không chỉ...mà còn" - Song song ép buộc
- Thiếu từ đuôi "nhỉ", "đấy", "ạ"

### 🟢 Mức độ thấp (Optional)
- Thiếu từ láy ("tám chuyện", "đi dạo")
- Thiếu lượng từ ("một bàn" → "một cái bàn")
- Không có lỗi chính tả (suspicious)

[Xem đầy đủ →](references/ai-patterns-catalog.md)

---

## 🔬 Nền tảng nghiên cứu

Bộ skill tích hợp **5 nguồn nghiên cứu** chính:

| Nguồn | Đóng góp | Chi tiết |
|-------|----------|----------|
| **ViDetect Dataset** | 20 patterns, Top 10 features | [Xem chi tiết](references/videtect-research.md) |
| **Multilingual-E5 & BERT** | Cross-lingual embeddings | Semantic analysis |
| **Wikipedia** | Generic patterns | Adapted cho tiếng Việt |
| **Stylometry Research** | Writing style analysis | Deep semantic detection |
| **Vietnamese NLP** | Linguistic features | Particles, reduplication |

[Xem tổng hợp đầy đủ →](references/research-foundation.md)

### Dấu hiệu đặc thù tiếng Việt (từ ViDetect)

| Dấu hiệu | AI | Human | Feature # |
|----------|-----|-------|-----------|
| **Từ đuôi** | Thiếu "nhỉ", "đấy", "ạ" | Có đầy đủ | #3 |
| **Từ láy** | "Nói chuyện" | "Tám chuyện" | #6 |
| **Lượng từ** | "Một bàn" | "Một cái bàn" | #9 |
| **Perplexity** | Thấp (quá mượt) | Cao hơn | #1 |
| **Burstiness** | Đều đều | Đa dạng | #2 |

### Cách tận dụng nghiên cứu

Bộ skill **không chỉ copy** mà **tích hợp và adapt**:

1. **ViDetect** → Patterns + Scoring weights (perplexity +10, burstiness +8...)
2. **Multilingual-E5** → Cross-lingual validation + Embeddings
3. **Wikipedia** → Generic patterns adapted cho tiếng Việt
4. **Stylometry** → Deep semantic analysis (personal voice, cultural refs)
5. **Vietnamese NLP** → Linguistic features (particles, reduplication, classifiers)

[Xem ví dụ tích hợp →](EXAMPLE_USAGE.md)

---

## 🤝 Đóng góp

Chúng tôi hoan nghênh đóng góp! Xem [CONTRIBUTING.md](CONTRIBUTING.md) để biết chi tiết.

### Cách đóng góp

- 🐛 **Báo lỗi** - Pattern mới, false positive
- 💡 **Đề xuất** - Tính năng mới, cải tiến
- 📝 **Tài liệu** - Sửa lỗi, thêm ví dụ
- 🔬 **Nghiên cứu** - Chia sẻ dataset, papers

### Liên hệ

- Mở issue trên GitHub
- Gửi pull request
- Thảo luận trong Discussions

---

## 👥 Contributors

Xem [CONTRIBUTORS.md](CONTRIBUTORS.md) cho danh sách đóng góp.

---

## 📜 License

[Apache License 2.0](LICENSE) © 2026 Vietnamese AI Patterns Contributors

---

## 🌟 Star History

Nếu bạn thấy hữu ích, hãy ⭐ star repository này!

---

<div align="center">

**[⬆ Lên đầu](#-vietnamese-ai-patterns)**

Made with ❤️ for Vietnamese language

</div>
