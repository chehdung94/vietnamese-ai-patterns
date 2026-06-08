# Ví dụ sử dụng - Tận dụng ViDetect Research

Ví dụ thực tế về cách bộ skill tận dụng nghiên cứu từ ViDetect Dataset.

---

## 📝 Tình huống

**User**: "Review bài blog này giúp tôi"

**Input**: Một bài blog tiếng Việt về trải nghiệm làm việc tại công ty startup.

> **Lưu ý**: Đây là ví dụ cho **Creative Writing (Blog cá nhân)** - ngữ cảnh informal,
> personal. Với báo cáo công việc formal, sẽ không dùng từ đuôi như "nhỉ", "thôi".
>
> Xem ví dụ cho báo cáo formal trong [`README.md`](../README.md#ví-dụ).

---

## 🔄 Luồng hoạt động chi tiết

### Bước 1: Document Analysis (Phân tích tài liệu)

**AI đọc**: [`WORKFLOW.md`](WORKFLOW.md) - Step 1

**Xác định**:
- **Loại tài liệu**: Creative Writing (Blog cá nhân)
- **Độ dài**: 850 từ, 12 đoạn
- **Ngữ cảnh**: Informal, personal

**Load context guide**: [`creative-writing.md`](references/languages/vi/context-guides/creative-writing.md)

> "Creative writing nên có personal voice, cultural references, emotional authenticity"

---

### Bước 2: Paragraph-by-Paragraph Review

#### Đoạn 1 - Phân tích Pattern

**Text**:
> "Trong bối cảnh thị trường lao động ngày càng cạnh tranh, việc tìm kiếm môi trường làm việc phù hợp là một thách thức lớn đối với người trẻ. Tuy nhiên, với những nỗ lực không ngừng, chúng ta có thể đạt được thành công."

**Pattern Detection** (dựa trên [`ai-patterns-catalog.md`](references/languages/vi/ai-patterns-catalog.md)):

| Pattern | Severity | Từ ViDetect |
|---------|----------|-------------|
| "Trong bối cảnh" | 🔴 High | Pattern #15 - Overly formal connectors |
| "ngày càng" | 🔴 High | Pattern #13 - AI overuse pattern |
| "thách thức lớn" | 🔴 High | Pattern #1 - Puffery |
| "Tuy nhiên, với những nỗ lực" | 🔴 High | Pattern #3 - Rigid structure |

**Điểm đoạn 1**: 60/100 (Nhiều dấu hiệu AI)

---

#### Đoạn 1 - Phân tích Semantic

**Đọc**: [`semantic-analysis.md`](references/core/semantic-analysis.md)

**Kiểm tra Human Elements**:

| Element | Present? | Evidence | ViDetect Insight |
|---------|----------|----------|------------------|
| Personal voice | ❌ No | "chúng ta" (impersonal) | ViDetect: AI dùng ít "tôi" |
| Cultural references | ❌ No | Generic, no specifics | ViDetect: AI thiếu cultural context |
| Emotional nuance | ❌ No | "thách thức lớn" (basic) | ViDetect: AI dùng emotion labels đơn giản |
| Personal anecdotes | ❌ No | No specific story | ViDetect: AI không có real experiences |
| Imperfections | ❌ No | Perfect grammar | ViDetect: AI không có errors |

**Kết luận semantic**: "Có dấu hiệu AI rõ ràng - thiếu personal voice và cultural context"

---

#### Đoạn 2 - Phân tích Pattern

**Text**:
> "Tôi bắt đầu làm việc tại công ty từ tháng 3 năm nay. Công việc rất thú vị và đồng nghiệp rất thân thiện. Tôi học được nhiều điều mới."

**Pattern Detection**:

| Pattern | Severity | Từ ViDetect |
|---------|----------|-------------|
| "rất thú vị" | 🟡 Medium | Generic description |
| "rất thân thiện" | 🟡 Medium | Stacked adjectives |
| Thiếu particles | 🟢 Low | "rồi ạ", "nhỉ" |

**Nhưng phát hiện tích cực**:
- ✅ Có "Tôi" (personal voice)
- ✅ Có specific date ("tháng 3")
- ✅ Ngắn gọn, direct

**Điểm đoạn 2**: 25/100 (Nghi ngờ nhẹ)

---

#### Đoạn 3 - Phân tích Vietnamese-Specific

**Text**:
> "Mỗi ngày tôi làm việc với nhiều dự án khác nhau. Công ty có văn hóa rất tốt."

**Kiểm tra đặc thù tiếng Việt** (dựa trên [`videtect-research.md`](references/videtect-research.md)):

| Feature | AI Pattern | Human Pattern | ViDetect Data |
|---------|------------|---------------|---------------|
| **Final particles** | Thiếu "nhỉ", "đấy" | Nên có | ViDetect: #3 feature (0.134) |
| **Reduplication** | "làm việc" | "làm việc" hoặc "tăng tốc" | ViDetect: #6 feature (0.087) |
| **Classifiers** | "nhiều dự án" | "nhiều dự án" (OK) | ViDetect: #9 feature (0.058) |
| **Từ địa phương** | Không có | "công ty" → "chỗ", "ty" | ViDetect: Dialect markers |

**Kết luận**: "Có thể tự nhiên hơn bằng cách thêm particles và từ địa phương"

---

### Bước 3: Document-Level Assessment

**Tổng hợp từ 12 đoạn**:

```markdown
## Thống kê tài liệu

**Tổng quan**:
- Điểm trung bình: 42/100
- Mức độ: 🔧 Có dấu hiệu AI
- Độ tin cậy: 🟡 Medium

**Phân bố điểm**:
- 0-20 (Tự nhiên): 3 đoạn
- 21-40 (Nghi ngờ nhẹ): 4 đoạn  
- 41-60 (Có dấu hiệu): 3 đoạn
- 61-80 (Nhiều dấu hiệu): 2 đoạn

**Pattern tổng hợp**:
- 🔴 Cao: 8 dấu hiệu
- 🟡 Trung bình: 12 dấu hiệu
- 🟢 Thấp: 6 dấu hiệu

**Semantic Assessment**:
- Personal voice: Weak (chỉ 40% đoạn có "tôi")
- Cultural references: Low (không có địa danh, món ăn)
- Emotional nuance: Basic ("vui", "thú vị", "tốt")
- Imperfections: None (không có lỗi nào - suspicious)
```

**Áp dụng ViDetect Scoring**:

| Factor | Weight | Detected? | Points |
|--------|--------|-----------|--------|
| Perplexity uniformity | +10 | Câu quá mượt | +10 |
| Burstiness (low) | +8 | Độ dài đều | +8 |
| Missing particles | +5 | Thiếu "nhỉ", "đấy" | +5 |
| Missing reduplication | +3 | Ít từ láy | +3 |
| Perfect grammar | +3 | Không lỗi | +3 |

**Điểm cuối cùng**: 42 + 29 = 71/100 (Nhiều dấu hiệu AI)

---

### Bước 4: Human-Style Editing Suggestions

#### Priority 1: Must Fix (Dựa trên ViDetect #1, #2 features)

**Vấn đề**: Perplexity thấp, Burstiness thấp

**Đề xuất**:
```markdown
### 🔴 Ưu tiên 1: Thêm "hiccup" tự nhiên

**Vấn đề**: Văn bản quá mượt, đều đặn

**Đoạn 1 - Gốc**:
> "Trong bối cảnh thị trường lao động ngày càng cạnh tranh..."

**Đề xuất**:
> "Thị trường lao động bây giờ... khá là căng thẳng thật. Tìm chỗ làm phù hợp 
> với người trẻ như mình đúng là một hành trình. Nhưng mà... cố gắng thôi!"

**Tại sao** (dựa trên ViDetect):
- Thay "Trong bối cảnh" → "bây giờ" (bỏ formal connector)
- Thêm "..." (pause tự nhiên)
- Thêm "thật", "như mình" (personal)
- Thêm "Nhưng mà" (informal transition)
- Thêm "cố gắng thôi" (emotional nuance)
```

#### Priority 2: Should Fix (Dựa trên ViDetect #3 feature)

**Vấn đề**: Thiếu final particles

**Đề xuất**:
```markdown
### 🟡 Ưu tiên 2: Thêm từ đuôi câu

**Vấn đề**: Thiếu "nhỉ", "đấy", "ạ" - dấu hiệu mạnh từ ViDetect

**Đoạn 2 - Gốc**:
> "Công việc rất thú vị và đồng nghiệp rất thân thiện."

**Đề xuất**:
> "Công việc cũng thú vị đấy, đồng nghiệp thân thiện nữa."

**Thay đổi**:
- "rất thú vị" → "cũng thú vị đấy" (thêm "đấy")
- "rất thân thiện" → "thân thiện nữa" (thêm "nữa")
- Bỏ "và" → dùng dấu phẩy (tự nhiên hơn)
```

#### Priority 3: Semantic Enhancement (Dựa trên ViDetect insights)

**Vấn đề**: Thiếu cultural references và emotional depth

**Đề xuất**:
```markdown
### 📝 Nâng cao ngữ nghĩa

**Thêm Cultural References**:
- Gốc: "Công ty có văn hóa rất tốt"
- Đề xuất: "Công ty kiểu startup Sài Gòn, hay có trà đá chiều thứ 6, 
  đôi khi làm đến 8-9h tối nhưng không ai than vãn"

**Thêm Emotional Nuance**:
- Gốc: "Tôi học được nhiều điều mới"
- Đề xuất: "Mỗi ngày đều có cái mới để học, lúc đầu cũng choáng ngợp 
  lắm nhưng giờ thì thấy vui vì mình grow up được chút chút"

**Tại sao** (ViDetect research):
- Cultural refs: AI thiếu "trà đá", "Sài Gòn", "8-9h tối"
- Emotional: AI dùng "học được nhiều", human dùng "choáng ngợp", "grow up"
```

---

## 📊 Kết quả sau chỉnh sửa

### Before (AI-style)
```
Trong bối cảnh thị trường lao động ngày càng cạnh tranh, việc tìm kiếm 
môi trường làm việc phù hợp là một thách thức lớn đối với người trẻ. 
Tuy nhiên, với những nỗ lực không ngừng, chúng ta có thể đạt được thành công.

Tôi bắt đầu làm việc tại công ty từ tháng 3 năm nay. Công việc rất thú vị 
và đồng nghiệp rất thân thiện. Tôi học được nhiều điều mới.

Điểm: 71/100 📝 Nhiều dấu hiệu AI
```

### After (Human-style)
```
Thị trường lao động bây giờ... khá là căng thẳng thật. Tìm chỗ làm phù hợp 
với người trẻ như mình đúng là một hành trình. Nhưng mà... cố gắng thôi!

Tôi bắt đầu làm ở công ty từ tháng 3 năm nay. Công việc cũng thú vị đấy, 
đồng nghiệp thân thiện nữa. Công ty kiểu startup Sài Gòn, hay có trà đá 
chiều thứ 6, đôi khi làm đến 8-9h tối nhưng không ai than vãn.

Mỗi ngày đều có cái mới để học, lúc đầu cũng choáng ngợp lắm nhưng giờ 
thì thấy vui vì mình grow up được chút chút.

Điểm: 18/100 ✅ Tự nhiên
```

---

## 🎯 Tóm tắt cách tận dụng ViDetect

### 1. Pattern Detection
- Dùng 20 patterns từ [`ai-patterns-catalog.md`](references/languages/vi/ai-patterns-catalog.md)
- Patterns dựa trên ViDetect research (perplexity, burstiness, particles)

### 2. Semantic Analysis
- Kiểm tra 6 human elements từ [`semantic-analysis.md`](references/core/semantic-analysis.md)
- Dựa trên ViDetect: personal voice, cultural refs, emotional nuance

### 3. Vietnamese-Specific
- Phát hiện thiếu particles, reduplication, classifiers
- Dựa trên [`videtect-research.md`](references/videtect-research.md) Top 10 features

### 4. Scoring
- Áp dụng weights từ ViDetect (perplexity +10, burstiness +8, etc.)
- Tính toán điểm AI-likeness 0-100

### 5. Editing Suggestions
- Đề xuất dựa trên "Why it works" từ ViDetect
- Chuyển AI patterns → Human patterns

---

## 📝 Ví dụ 2: Báo cáo công việc (Formal)

**Context**: Business/Technical - Báo cáo tiến độ dự án gửi sếp

### Input (User gửi)

```
"Anh review giúp em báo cáo này:

Trong bối cảnh dự án đang đối mặt với nhiều thách thức,
team đã nỗ lực không ngừng để đảm bảo tiến độ.
Việc triển khai hệ thống mới đánh dấu một bước ngoặt quan trọng
trong chiến lược chuyển đổi số của công ty.
Hệ thống không chỉ là công cụ hỗ trợ mà còn là giải pháp toàn diện,
hiệu quả và bền vững cho doanh nghiệp."
```

### Output (AI trả về)

```markdown
## Đánh giá nhanh

**Điểm AI-likeness**: 75/100
**Mức độ**: 📝 Nhiều dấu hiệu AI
**Context**: Business Report (Formal)

### Phát hiện chính

- 🔴 **Cao**: 5 dấu hiệu
  - "Trong bối cảnh" - Overly formal connector
  - "đối mặt với nhiều thách thức" - Puffery + Rigid structure
  - "nỗ lực không ngừng" - Generic
  - "bước ngoặt quan trọng" - Puffery (ViDetect #1)
  - "không chỉ...mà còn là" - Forced parallelism

- 🟡 **Trung bình**: 2 dấu hiệu
  - "toàn diện, hiệu quả và bền vững" - Stacked adjectives
  - "hệ sinh thái" (ngụ ý) - Buzzword

### Đề xuất chỉnh sửa (Must Fix)

**Vấn đề**: Dùng từ bơm phồng, thiếu dữ liệu cụ thể

**Đề xuất**:
```diff
- Trong bối cảnh dự án đang đối mặt với nhiều thách thức,
+ Dự án gặp 2 vấn đề chính: (1) Delay 2 tuần do thiếu API từ đối tác,
+ (2) Chi phí vượt dự toán 15%.

- team đã nỗ lực không ngừng để đảm bảo tiến độ.
+ Team đã làm việc overtime 3 tuần liên tiếp,
+ đóng góp thêm 120 giờ để kịp deadline.

- Việc triển khai hệ thống mới đánh dấu một bước ngoặt quan trọng
+ Triển khai hệ thống mới ngày 15/03/2024.
+ Hiện tại đã migrate 80% dữ liệu, dự kiến hoàn thành 30/03.

- trong chiến lược chuyển đổi số của công ty.
+ (Không cần nhắc lại chiến lược đã biết)

- Hệ thống không chỉ là công cụ hỗ trợ mà còn là giải pháp toàn diện,
- hiệu quả và bền vững cho doanh nghiệp.
+ Hệ thống giúp giảm thời gian xử lý từ 4h xuống 30 phút,
+ tiết kiệm 2 FTE (Full-time equivalent) mỗi tháng.
```

### Kết quả sau chỉnh sửa

> "Dự án gặp 2 vấn đề chính: (1) Delay 2 tuần do thiếu API từ đối tác,
> (2) Chi phí vượt dự toán 15%. Team đã làm việc overtime 3 tuần liên tiếp,
> đóng góp thêm 120 giờ để kịp deadline.
>
> Triển khai hệ thống mới ngày 15/03/2024. Hiện tại đã migrate 80% dữ liệu,
> dự kiến hoàn thành 30/03. Hệ thống giúp giảm thời gian xử lý từ 4h xuống 30 phút,
> tiết kiệm 2 FTE mỗi tháng."

**Điểm sau chỉnh sửa**: 22/100 ✅ Tự nhiên

### Lý do chỉnh sửa

| Pattern AI | Thay thế | Lý do |
|------------|----------|-------|
| "Trong bối cảnh" | Nêu vấn đề cụ thể | Bỏ formal connector |
| "thách thức" | "Delay 2 tuần", "vượt 15%" | Dữ liệu thay tính từ |
| "nỗ lực không ngừng" | "overtime 3 tuần", "120 giờ" | Cụ thể hóa |
| "bước ngoặt quan trọng" | Ngày triển khai cụ thể | Bỏ puffery |
| "toàn diện, hiệu quả, bền vững" | "4h → 30p", "tiết kiệm 2 FTE" | Metrics thay adjectives |
| "không chỉ...mà còn" | Liệt kê thẳng | Bỏ forced parallelism |

### Khác biệt với ví dụ Blog

| Aspect | Blog (Creative) | Báo cáo (Business) |
|--------|-----------------|-------------------|
| **Từ đuôi** | ✅ Có ("thật", "thôi") | ❌ Không |
| **Emotional** | ✅ Có ("choáng ngợp") | ❌ Không |
| **Cultural refs** | ✅ Có ("trà đá") | ❌ Không |
| **Data/Metrics** | Ít | Nhiều (số liệu cụ thể) |
| **Tone** | Personal, warm | Professional, factual |
| **Focus** | Experience | Results, numbers |

---

## 📚 Tài liệu liên quan

- [`WORKFLOW.md`](WORKFLOW.md) - Luồng 4 bước đầy đủ
- [`videtect-research.md`](references/videtect-research.md) - Chi tiết nghiên cứu
- [`semantic-analysis.md`](references/core/semantic-analysis.md) - Phân tích ngữ nghĩa
- [`ai-patterns-catalog.md`](references/languages/vi/ai-patterns-catalog.md) - 20 patterns

---

*Ví dụ dựa trên nghiên cứu từ ViDetect Dataset (arXiv:2405.03206)*
