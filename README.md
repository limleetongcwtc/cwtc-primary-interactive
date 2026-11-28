# CWTC 小学互动练习中心 · Primary Interactive Learning Platform (S2–S6)

A static, zero-backend, offline-ready interactive teaching & practice platform for **CW Tuition Centre (SJKC Standard 2–6)** — with **strictly separated Student Edition & Teacher Edition** HTML builds.

## Dual-Edition Architecture (Zero Answer Leaks for Students)

1. **🎓 Student Practice Hall (`student.html`) & Student Editions (`lessons/s2/`, `lessons/s4/`, ...)**
   - Uses a stripped student-only catalog (`assets/student-catalog.js`).
   - **Zero** Teacher Mode button, **zero** "Fill Answers" button, **zero** `#teacher=1` unlock, **zero** links to the Teacher Hub or Google Drive PPTX files.
   - Worked explanations unlock per question only after the student answers correctly. Includes a built-in scratchpad (`📝 草稿纸`), sound FX, and shareable mastery report.

2. **👨‍🏫 Teacher Hub (`index.html`) & Teacher Editions (`lessons/teacher/s2/`, `lessons/teacher/s4/`, ...)**
   - Indexes **S2–S6 core V1–V4 & Sejarah materials** from Google Drive with Grade / Subject / Volume filters and search.
   - Full Teacher Edition controls: toggle answers on/off for classroom projection, one-click **Fill Page Answers**, **Classroom Whiteboard**, direct Drive PPTX link, and a **Share This Page** modal that automatically generates the **clean Student Edition deep-link** (`#page=N`) for WhatsApp / Google Classroom.

## Live Interactive Workbooks

- **S2 Mathematics Volume 1 (`S2 MM V1` — Complete 5-Unit Workbook)**:
  - Topic 1: `1000 以内的整数` (14 pages)
  - Topic 2.1: `1000 以内的加法` (13 pages)
  - Topic 2.2: `1000 以内的减法` (13 pages)
  - Topic 2.3: `乘法` (10 pages)
  - Topic 2.4: `除法` (10 pages)
  - Plus integrated `S2 MM C7 空间互动探索乐园` (3D/2D Geometry Lab)
- **S4 Mathematics Volume 1 (`S4 MM V1` — Complete 2-Unit Workbook)**:
  - Topic 1: `整数与运算` (19 pages, 129 questions)
  - Topic 2: `分数、小数与百分比` (14 pages, 113 questions)
  - Plus integrated `S4 BC Topic 1 p.5` (split into Student & Teacher Editions)

## Build, Audit & Deploy Pipeline (`scripts/`)
- `python3 scripts/build_all.py` — Verify math assertions and compile all Student + Teacher HTML editions.
- `python3 scripts/generate_catalog.py` — Rebuild `assets/curriculum-data.js` and `assets/student-catalog.js`.
- `node scripts/audit_all.js` — Strict JS syntax, unique ID, link integrity, and Student Edition security audit.
- `python3 scripts/sync_drive.py` — Mirror all offline-ready HTML files to Google Drive.
