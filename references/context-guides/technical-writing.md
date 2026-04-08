# Technical Writing Context Guide

Guidelines for analyzing technical documents (SOP, IT docs, reports).

---

## Characteristics of Good Technical Writing

### Should Have
- Specific data and metrics
- Clear procedures (Step 1, Step 2...)
- Precise terminology
- Short, direct sentences
- Active voice

### Should Avoid
- Puffery words ("đột phá", "tiên phong")
- Marketing language ("hệ sinh thái")
- Vague claims without evidence
- Rigid "challenges" structure

---

## Acceptable Patterns in Technical Context

| Pattern | Usually AI | Acceptable in Technical |
|---------|-----------|------------------------|
| "tối ưu hóa" | 🟡 Medium | ✅ OK if used sparingly |
| "thực thi" | 🟡 Medium | ✅ OK in formal SOPs |
| "đồng thời" | 🟡 Medium | ✅ OK for parallel processes |
| Long sentences | 5 pts each | ✅ OK if complex technical explanation |

---

## Red Flags in Technical Docs

🔴 **Must Fix:**
- "bước ngoặt quan trọng" in system upgrade doc
- "vai trò then chốt" without specific function
- "hệ sinh thái" for simple service list
- "Mặc dù...thách thức" in incident report

🟡 **Consider Fixing:**
- Overuse of "tối ưu hóa" (use "tối ưu")
- "đi sâu vào" (use "chi tiết")
- Stacked adjectives ("toàn diện, hiệu quả, bền vững")

---

## Example Transformations

### SOP Document

**❌ AI:**
> "Việc triển khai hệ thống mới đánh dấu một bước ngoặt quan trọng trong chiến lược chuyển đổi số, đóng vai trò then chốt trong việc đảm bảo tính liên tục của hoạt động kinh doanh."

**✅ Human:**
> "Triển khai Azure Backup ngày 15/03/2024. Backup 25 VM với RPO 4 giờ. Chi phí: $500/tháng."

### Incident Report

**❌ AI:**
> "Mặc dù đã áp dụng nhiều biện pháp bảo mật, hệ thống vẫn đối mặt với một số thách thức về năng lực giám sát. Tuy nhiên, với những nỗ lực không ngừng..."

**✅ Human:**
> "Phát hiện lúc 14:30 ngày 08/04/2026. Hệ thống X chậm 30p. Nguyên nhân: disk full. Đã xóa log cũ. Cần thêm monitoring alert."

---

## Scoring Adjustment

For technical documents:
- **Threshold**: Score >30 = needs revision
- **Weight**: High severity patterns count double
- **Exception**: Long technical explanations (>40 words) acceptable if necessary
