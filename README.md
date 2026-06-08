<div align="center">

# Vietnamese AI Patterns

**Vietnamese-first AI writing pattern skill with English beta and multilingual-ready language packs**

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
- 🇬🇧 **English beta language pack** - Detect English AI-like writing signs based on public pattern guidance
- 🌐 **Multilingual-ready architecture** - Core workflow + language packs for future expansion
- 🧠 **Phân tích ngữ nghĩa** - Kiểm tra sâu hơn pattern matching
- 📊 **Chấm điểm thông minh** - 0-100 điểm với đánh giá độ tin cậy
- 📝 **Workflow hoàn chỉnh** - Phân tích từng đoạn + toàn tài liệu
- 🎯 **Ngữ cảnh đa dạng** - Technical, Business, Academic, Creative, Wikipedia-style review
- 🇻🇳 **Đặc thù tiếng Việt** - Phát hiện thiếu từ đuôi, từ láy, lượng từ

### Supported languages

| Language | Status | Main docs |
|----------|--------|-----------|
| Vietnamese (`vi`) | Stable | `references/languages/vi/` |
| English (`en`) | Beta | `references/languages/en/` |
| Auto routing (`auto`) | Basic heuristic | `references/core/language-routing.md` |

### Repository layout

```text
references/core/              Shared workflow, scoring, false-positive guidance
references/languages/vi/      Vietnamese pattern catalog and context guides
references/languages/en/      English beta pattern catalog and context guides
scripts/data/                 Machine-readable regex pattern packs
scripts/detectors/            Language-specific detector modules
tests/                        Public sanitized tests and samples
```

### Script quick use

Create or provide a UTF-8 text file, then run:

```bash
python scripts/analyze_text.py input.txt --language auto
python scripts/analyze_text.py input.txt --language vi
python scripts/analyze_text.py input.txt --language en
python scripts/analyze_text.py input.txt --language en | python scripts/generate_report.py - quick
python scripts/analyze_text.py input.txt --language en | python scripts/generate_report.py - detailed
```

Supported `--language` values:

- `auto` - basic heuristic routing
- `vi` - Vietnamese language pack
- `en` - English beta language pack

**Safety note:** this repository is intended for public skill code, documentation, and sanitized samples only. Do not commit private reports, exports, logs, prompts, client data, or any organization-specific materials. The score describes pattern density, not proof of AI authorship.

---

## Quick start for users and AI agents

Use this section when reading the repository from a fresh clone.

### 1. Clone

```bash
git clone https://github.com/yourusername/vietnamese-ai-patterns.git
cd vietnamese-ai-patterns
```

### 2. Check runtime

The core scripts use Python standard library modules only. Python 3.10+ is recommended.

```bash
python --version
```

For running tests, install `pytest` if it is not already available:

```bash
python -m pip install pytest
```

### 3. Run an analysis

```bash
python scripts/analyze_text.py tests/samples/en/ai_like.txt --language en
python scripts/analyze_text.py tests/samples/vi/ai_like.txt --language vi
python scripts/analyze_text.py tests/samples/en/ai_like.txt --language auto
```

### 4. Generate a report

```bash
python scripts/analyze_text.py tests/samples/en/ai_like.txt --language en | python scripts/generate_report.py - quick
python scripts/analyze_text.py tests/samples/vi/ai_like.txt --language vi | python scripts/generate_report.py - detailed
```

### 5. Run tests

```bash
python -m pytest
```

### 6. Use as an AI-agent skill

AI agents should read these files in order:

1. `SKILL.md` - activation rules, output style, and detection layers
2. `WORKFLOW.md` - document review workflow
3. `references/core/language-routing.md` - choose `vi`, `en`, or `auto`
4. `references/core/severity-framework.md` - scoring semantics
5. `references/languages/vi/ai-patterns-catalog.md` or `references/languages/en/ai-patterns-catalog.md` - selected language patterns
6. Context guide under `references/languages/<language>/context-guides/` if the user provides a specific writing context

Agent rule of thumb: provide a quick assessment by default, and generate a detailed markdown report only when the user requests it.

---

## 🚀 Cài đặt

### Option A: Use the command-line tools

```bash
git clone https://github.com/yourusername/vietnamese-ai-patterns.git
cd vietnamese-ai-patterns
python scripts/analyze_text.py tests/samples/en/ai_like.txt --language en
```

No package installation is required for basic analysis because the scripts use Python standard library modules.

### Option B: Use as an AI-agent skill

1. Clone or download this repository.
2. Add the repository folder to your agent's skill/rules/knowledge location according to that agent's documentation.
3. Ensure the agent can read at least:
   - `SKILL.md`
   - `WORKFLOW.md`
   - `references/core/`
   - `references/languages/`
4. Restart or reload the agent session if required by your tool.
5. Ask the agent to use `vietnamese-ai-patterns` for Vietnamese or English AI-writing-pattern review.

### Option C: Use in Cursor-style rules

1. Clone or download this repository.
2. Open your assistant or editor rule settings.
3. Add [`SKILL.md`](SKILL.md) as the main rule or skill instruction.
4. Keep the `references/` and `scripts/` folders available so the agent can inspect catalogs, workflow, and examples.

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

Made with ❤️ for Vietnamese language

</div>
