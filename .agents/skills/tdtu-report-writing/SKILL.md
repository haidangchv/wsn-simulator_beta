---
name: tdtu-report-writing
description: >-
  Write, review, structure, and format academic reports, IT projects (Dự án CNTT),
  and undergraduate theses (Khóa luận/Đồ án tốt nghiệp) according to Ton Duc Thang
  University (TDTU) official standards (APA citations, A4 Word formatting, chapter
  layout, figure/table/equation numbering, and submission checklist). Use whenever
  the user asks to draft, edit, audit, or convert a report/thesis to TDTU format.
---

# TDTU Academic Report & Thesis Writing Skill

Follow Ton Duc Thang University (TDTU) official formatting and academic writing standards (*Hướng dẫn trình bày Khóa luận, Đồ án tốt nghiệp – TDTU* & *Mẫu Dự án CNTT – Khoa CNTT*).

## When to Load Reference Files

Load only what the current task needs:
- **Layout, margins, fonts, cover/front-matter templates, submission folder structure:** read [references/formatting-and-structure.md](./references/formatting-and-structure.md).
- **In-text citations & APA 6+ reference list formatting (Vietnamese & English):** read [references/citations-apa-tdtu.md](./references/citations-apa-tdtu.md).

---

## Core Writing & Structuring Procedure

### 1. Enforce Chapter Structure
- **IT Project / IT Thesis (Khoa CNTT):**
  1. **Chương 1. Mở đầu và tổng quan đề tài**: Lý do chọn đề tài (nêu rõ *đối tượng – lý do lựa chọn – hiệu quả*), mục tiêu, đối tượng & phạm vi, phương pháp nghiên cứu, ý nghĩa khoa học/thực tiễn.
  2. **Chương 2. Cơ sở lý thuyết**: Khái niệm nền tảng, công trình liên quan, mô hình toán học (tránh đặt bảng tham số thực nghiệm riêng của đồ án ở đây).
  3. **Chương 3. Mô hình đề xuất / Phương pháp nghiên cứu**: Kiến trúc hệ thống, thuật toán đề xuất, quy trình xử lý (tập trung giá trị khoa học, tránh mô tả giao diện UI đơn thuần).
  4. **Chương 4. Thực nghiệm**: Đặt **bảng tham số hệ thống & dữ liệu thực nghiệm ở đầu chương** kèm thuyết minh; sau đó trình bày cài đặt, kết quả thực nghiệm và bàn luận định lượng.
  5. **Chương 5. Kết luận**: `5.1. Kết luận` (trình bày ngắn gọn kết quả đạt được, **không thêm lời bàn luận mới**), `5.2. Hướng phát triển`.
- **General TDTU Thesis (KLTN/ĐATN):** Mở đầu → Tổng quan → Cơ sở lý thuyết / Nghiên cứu thực nghiệm → Trình bày, đánh giá, bàn luận kết quả → Kết luận → Kiến nghị.

### 2. Enforce Numbering & Hierarchy Rules
- **Subsections:** Maximum **3 heading levels** numbered by chapter (e.g., `4.1`, `4.1.1`, `4.1.1.1`).
- **Minimum-Two Rule (Mandatory):** Every heading group MUST have at least **2 sibling subsections**. Never create `2.1.1` without `2.1.2`.
- **Figures & Tables:**
  - Numbered by chapter in order of appearance: `Hình 2.1`, `Bảng 4.1`.
  - **Table caption ABOVE the table**; **Figure caption BELOW the figure**.
  - Every figure and table MUST be explicitly referenced in prose (e.g., *"được nêu trong Bảng 4.1"*, *"xem Hình 3.4"*) AND accompanied by at least one analytical/discussion paragraph (trend, numbers, cause, implication). Never leave orphan figures or tables.
  - External figures/tables MUST cite their source below the caption (e.g., `(Nguồn: (Vaswani et al., 2023))`) and appear in the Reference List.
- **Equations:** Numbered by chapter in parentheses aligned to the right margin, e.g. `(2.1)`, `(2.2)`. Define every new symbol and its unit immediately after the equation.
- **Abbreviations:** Only abbreviate recurring terms; spell out in full at first occurrence followed by the abbreviation in parentheses; list all in alphabetical order in *Danh mục các chữ viết tắt*.

### 3. Enforce Citations & Academic Style
- Use **APA (6th ed.+)** author–year in-text citations: `(Tran, 2016)`, `(Zhang và Hanks, 2018)`, `(Tran và cộng sự, 2019)`.
- Split *Danh mục tài liệu tham khảo* into **Tiếng Việt** and **Tiếng Anh (Tiếng nước ngoài)** (plus *Văn bản quy phạm pháp luật* first if applicable), sorted alphabetically by author surname. Keep foreign titles untranslated.
- See [references/citations-apa-tdtu.md](./references/citations-apa-tdtu.md) for exact templates per source type.

### 4. Enforce Word / Page Formatting Standards
When generating `.docx` files or writing Word formatting checklists:
- **Paper:** A4 portrait (`210 × 297 mm`), single-sided, main body `30–80 pages` (`≥ 40 pages` for KLTN/ĐATN unless faculty specifies otherwise).
- **Font & Spacing:** **Times New Roman (Unicode) 13pt**, normal character spacing, **1.5 line spacing**, **1-tab first-line indent**.
- **Margins:** Top `3.5 cm`, Bottom `3.0 cm`, Left `3.5 cm`, Right `2.0 cm`.
- **Page Numbers:** Centered in the **top header**.
- See [references/formatting-and-structure.md](./references/formatting-and-structure.md) for cover pages (`Mẫu 1–2`), front matter (`Mẫu 3–9`), and submission folder conventions (`MSSV_Họ tên SV`).

---

## Validation Checklist (Run Before Completing Any Report Task)

Verify all items before finalizing a TDTU report:
1. **Front matter order:** Bìa chính → Bìa phụ → Lời cảm ơn → Lời cam đoan → Tóm tắt / Abstract → Mục lục → Danh mục hình vẽ → Danh mục bảng biểu → Danh mục chữ viết tắt.
2. **No orphan subsections:** Zero `X.Y.1` without `X.Y.2`; depth ≤ 3 levels.
3. **Captions & cross-refs:** Table captions above, figure captions below, sequential per chapter, zero duplicate captions, every figure/table cited and discussed in text.
4. **Equations & units:** Every equation numbered `(C.N)` and every symbol/unit explained.
5. **Citations match references:** Every in-text citation exists in *Tài liệu tham khảo*, grouped by language (`Tiếng Việt` / `Tiếng Anh`), sorted A–Z, APA compliant.
6. **Clean layout:** Zero blank pages (no stray page breaks), zero typos, consistent terminology and decimal formatting.
