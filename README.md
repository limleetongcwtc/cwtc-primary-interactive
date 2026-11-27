# CWTC 小学互动练习中心 · Primary Interactive Teacher Hub

A static, zero-backend, offline-ready interactive teaching & practice platform for **CW Tuition Centre (SJKC Standard 1–6)**.

## What's Live in Phase 1 (Pilot Workbook + Teacher Hub)

1. **Teacher Sharing Hub (`index.html`)**
   - Unified portal indexing **581 core S1–S6 V1–V4 & Sejarah materials** from `Teaching materials (Primary)` with Grade / Subject / Volume filters and direct Drive links.
   - Instant **Student Practice** & **Teacher Mode** launch buttons, **Module/Page Quick-Jumps**, and **One-Click Share Links** (for WhatsApp / Google Classroom / Zoom).
   - Works identically both hosted online (**GitHub Pages**) and offline from a synced **Google Drive Desktop** folder (`H:\My Drive\...`).

2. **Complete Pilot Workbook: S4 Mathematics Volume 1 (`S4 MM V1`)**
   - **[Topic 1: 整数与运算](lessons/s4/s4-mm-v1-t1-whole-numbers.html)** — 3 interactive Concept Labs (Place-Value Builder, Rounding Mountain, Equation Balance) + **all 19 workbook pages (Sections A–O + 试卷二 Q1–Q7, 129 interactive questions)** verified 100% against the official marking scheme.
   - **[Topic 2: 分数、小数与百分比](lessons/s4/s4-mm-v1-t2-fractions-decimals.html)** — 3 interactive Concept Labs (Fraction Pie Visualizer, 10×10 F-D-P Grid, Common Denominator Lab) + **all 14 workbook pages (Sections A–M + 试卷二 Q1–Q6, 113 interactive questions)** verified 100% against the official marking scheme.
   - **Integrated Existing Benchmarks**: `S4 BC Topic 1 p.5` and `S2 MM C7 Space Geometry`.

## Teacher Superpowers Built Into Every Workbook
- **👨‍🏫 Teacher Mode (`#teacher=1`)**: Shows full worked solutions for every question, one-click **Fill Page Answers**, and links directly to the source PPTX.
- **🖍️ Live Classroom Whiteboard**: Annotate directly on top of any question during live lessons or Zoom screen-sharing.
- **🔗 Deep-Link Sharing (`#page=N`)**: Share a link to a specific workbook page (e.g. `#page=7` for students, `#page=7&teacher=1` for teachers).
- **📊 Mastery Report**: Skill-by-skill progress bars + one-click summary copy for parents/teachers.

## Scaling Pipeline (`scripts/`)
- `scripts/data_s4_mm_v1_t1.py` & `scripts/data_s4_mm_v1_t2.py`: Structured, programmatically verified question datasets.
- `scripts/workbook_engine.py`: Compiles any dataset into a 100% self-contained standalone HTML workbook.
- `scripts/generate_catalog.py`: Rebuilds `assets/curriculum-data.js` from the Google Drive inventory.
