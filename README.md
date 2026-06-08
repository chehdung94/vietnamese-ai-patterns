<p align="right">
  <a href="./README.md"><strong>Tiếng Việt</strong></a>
  |
  <a href="./README.en.md">English</a>
</p>

<div align="center">

# Vietnamese AI Patterns

**Skill phát hiện AI writing pattern cho tiếng Việt, có English beta và kiến trúc language pack để mở rộng đa ngôn ngữ**

[![Version](https://img.shields.io/badge/version-1.3.0-blue.svg)](CHANGELOG.md)
[![License](https://img.shields.io/badge/license-Apache%202.0-green.svg)](LICENSE)
[![Languages](https://img.shields.io/badge/languages-vi%20stable%20%7C%20en%20beta-orange.svg)](references/languages/)
[![Architecture](https://img.shields.io/badge/architecture-core%20%2B%20language%20packs-purple.svg)](docs/architecture/multilingual-ai-patterns-design.md)

[📖 Tài liệu](#tài-liệu) • [🚀 Cài đặt](#cài-đặt) • [💡 Sử dụng](#sử-dụng) • [🤝 Đóng góp](#đóng-góp)

</div>

---

## 📋 Giới thiệu

**Vietnamese AI Patterns** là bộ skill giúp phát hiện mật độ dấu hiệu văn bản giống AI. Tiếng Việt là language pack ổn định; tiếng Anh đang ở beta; cấu trúc mới dùng Core + Language Packs để mở rộng thêm ngôn ngữ sau này.

### ✨ Tính năng nổi bật

- 🔍 **20+ Vietnamese Patterns** - Phát hiện dấu hiệu AI qua 3 mức độ nghiêm trọng
- 🇬🇧 **English beta language pack** - Detect dấu hiệu AI-like writing trong tiếng Anh dựa trên public pattern guidance
- 🌐 **Multilingual-ready architecture** - Core workflow + language packs để mở rộng ngôn ngữ trong tương lai
- 🧠 **Phân tích ngữ nghĩa** - Kiểm tra sâu hơn pattern matching
- 📊 **Chấm điểm thông minh** - 0-100 điểm với đánh giá độ tin cậy
- 📝 **Workflow hoàn chỉnh** - Phân tích từng đoạn + toàn tài liệu
- 🎯 **Ngữ cảnh đa dạng** - Technical, Business, Academic, Creative, Wikipedia-style review
- 🇻🇳 **Đặc thù tiếng Việt** - Phát hiện thiếu từ đuôi, từ láy, lượng từ

### Ngôn ngữ hỗ trợ

| Ngôn ngữ | Trạng thái | Tài liệu chính |
|----------|------------|----------------|
| Vietnamese (`vi`) | Stable | `references/languages/vi/` |
| English (`en`) | Beta | `references/languages/en/` |
| Auto routing (`auto`) | Basic heuristic | `references/core/language-routing.md` |

### Cấu trúc repo

```text
references/core/              Workflow chung, scoring, false-positive guidance
references/languages/vi/      Pattern catalog và context guide cho tiếng Việt
references/languages/en/      Pattern catalog và context guide cho English beta
scripts/data/                 Pattern pack dạng JSON/regex cho scripts
scripts/detectors/            Detector module theo từng ngôn ngữ
tests/                        Test và sample đã sanitize để public
```

### Script quick use

Tạo hoặc cung cấp file text UTF-8, sau đó chạy:

```bash
python scripts/analyze_text.py input.txt --language auto
python scripts/analyze_text.py input.txt --language vi
python scripts/analyze_text.py input.txt --language en
python scripts/analyze_text.py input.txt --language en | python scripts/generate_report.py - quick
python scripts/analyze_text.py input.txt --language en | python scripts/generate_report.py - detailed
```

Các giá trị `--language` hỗ trợ:

- `auto` - language routing bằng heuristic cơ bản
- `vi` - Vietnamese language pack
- `en` - English beta language pack

**Safety note:** repo này chỉ dành cho skill code, tài liệu và sample đã sanitize để public. Không commit private report, export, log, prompt, client data hoặc nội dung riêng của tổ chức. Score mô tả pattern density, không phải bằng chứng tác giả là AI.

---

## Quick start cho người dùng và AI agent

Dùng phần này khi đọc repo từ một bản clone mới.

### 1. Clone repo

```bash
git clone https://github.com/yourusername/vietnamese-ai-patterns.git
cd vietnamese-ai-patterns
```

### 2. Kiểm tra runtime

Core scripts chỉ dùng Python standard library. Khuyến nghị Python 3.10+.

```bash
python --version
```

Để chạy tests, cài `pytest` nếu môi trường chưa có:

```bash
python -m pip install pytest
```

### 3. Chạy analysis

```bash
python scripts/analyze_text.py tests/samples/en/ai_like.txt --language en
python scripts/analyze_text.py tests/samples/vi/ai_like.txt --language vi
python scripts/analyze_text.py tests/samples/en/ai_like.txt --language auto
```

### 4. Generate report

```bash
python scripts/analyze_text.py tests/samples/en/ai_like.txt --language en | python scripts/generate_report.py - quick
python scripts/analyze_text.py tests/samples/vi/ai_like.txt --language vi | python scripts/generate_report.py - detailed
```

### 5. Chạy tests

```bash
python -m pytest
```

### 6. Dùng như AI-agent skill

AI agent nên đọc các file theo thứ tự:

1. `SKILL.md` - activation rules, output style và detection layers
2. `WORKFLOW.md` - document review workflow
3. `references/core/language-routing.md` - chọn `vi`, `en` hoặc `auto`
4. `references/core/severity-framework.md` - ý nghĩa scoring
5. `references/languages/vi/ai-patterns-catalog.md` hoặc `references/languages/en/ai-patterns-catalog.md` - pattern theo ngôn ngữ đã chọn
6. Context guide trong `references/languages/<language>/context-guides/` nếu user có writing context cụ thể

Agent rule of thumb: mặc định đưa quick assessment; chỉ generate detailed markdown report khi user yêu cầu.

---

## 🚀 Cài đặt

### Option A: Dùng command-line tools

```bash
git clone https://github.com/yourusername/vietnamese-ai-patterns.git
cd vietnamese-ai-patterns
python scripts/analyze_text.py tests/samples/en/ai_like.txt --language en
```

Basic analysis không cần cài package vì scripts dùng Python standard library.

### Option B: Dùng như AI-agent skill

1. Clone hoặc download repo này.
2. Thêm folder repo vào skill/rules/knowledge location theo tài liệu của agent đang dùng.
3. Đảm bảo agent đọc được ít nhất:
   - `SKILL.md`
   - `WORKFLOW.md`
   - `references/core/`
   - `references/languages/`
4. Restart hoặc reload agent session nếu tool yêu cầu.
5. Yêu cầu agent dùng `vietnamese-ai-patterns` để review AI-writing-pattern cho tiếng Việt hoặc English.

### Option C: Dùng trong Cursor-style rules

1. Clone hoặc download repo này.
2. Mở assistant/editor rule settings.
3. Thêm [`SKILL.md`](SKILL.md) làm main rule hoặc skill instruction.
4. Giữ folder `references/` và `scripts/` để agent inspect catalogs, workflow và examples.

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

Bộ skill sẽ tự động chạy theo [workflow](WORKFLOW.md) với **language routing + pattern review**:

```text
0. LANGUAGE ROUTING
   └─ Chọn vi / en / auto
   └─ Nếu mixed hoặc quá ngắn: báo confidence thấp

1. PHÂN TÍCH TÀI LIỆU
   └─ Xác định loại + scan ban đầu
   └─ Chọn context guide phù hợp

2. REVIEW TỪNG ĐOẠN
   └─ Pattern detection theo language pack
   └─ Semantic analysis + false-positive check

3. ĐÁNH GIÁ TOÀN TÀI LIỆU
   └─ Tổng hợp điểm pattern-density
   └─ Nêu rõ score không phải bằng chứng tác giả AI

4. ĐỀ XUẤT CHỈNH SỬA
   └─ Must fix / Should fix / Optional
   └─ Human-style rewrite suggestions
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
- Tuy nhiên, với những nỗ lực không ngừng,
+ Từ tháng 1-3/2024, team đã tuyển được 15 ứng viên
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
| [`references/core/detection-workflow.md`](references/core/detection-workflow.md) | Workflow detect chung |
| [`references/core/severity-framework.md`](references/core/severity-framework.md) | Hệ thống chấm điểm chung |
| [`references/core/semantic-analysis.md`](references/core/semantic-analysis.md) | Phân tích ngữ nghĩa chung |
| [`references/languages/vi/ai-patterns-catalog.md`](references/languages/vi/ai-patterns-catalog.md) | Vietnamese pattern catalog |
| [`references/languages/en/ai-patterns-catalog.md`](references/languages/en/ai-patterns-catalog.md) | English beta pattern catalog |
| [`references/videtect-research.md`](references/videtect-research.md) | Chi tiết ViDetect Dataset |

### Ngữ cảnh sử dụng

| Ngữ cảnh | File |
|----------|------|
| VI Technical | [`technical-writing.md`](references/languages/vi/context-guides/technical-writing.md) |
| VI Business | [`business-communication.md`](references/languages/vi/context-guides/business-communication.md) |
| VI Academic | [`academic-papers.md`](references/languages/vi/context-guides/academic-papers.md) |
| VI Creative | [`creative-writing.md`](references/languages/vi/context-guides/creative-writing.md) |
| EN Technical | [`technical-writing.md`](references/languages/en/context-guides/technical-writing.md) |
| EN Business | [`business-communication.md`](references/languages/en/context-guides/business-communication.md) |
| EN Academic | [`academic-writing.md`](references/languages/en/context-guides/academic-writing.md) |
| EN Creative | [`creative-writing.md`](references/languages/en/context-guides/creative-writing.md) |
| EN Wikipedia | [`wikipedia-editing.md`](references/languages/en/context-guides/wikipedia-editing.md) |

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

[Xem Vietnamese catalog →](references/languages/vi/ai-patterns-catalog.md) | [English beta catalog →](references/languages/en/ai-patterns-catalog.md)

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

**[⬆ Lên đầu](#vietnamese-ai-patterns)**

Made for Vietnamese language review

</div>
