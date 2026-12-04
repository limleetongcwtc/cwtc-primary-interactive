# Project: CWTC Primary Interactive Workbooks — Standard 2 (V1–V4 Complete)

**Last Updated:** 2026-11-28T08:48:00Z  
**Project Root:** `/home/antigravity/cwtc-primary-interactive`  
**Original Request:** `/home/antigravity/cwtc-primary-interactive/.agents/teamwork/ORIGINAL_REQUEST.md`  
**Target Live Portal (GitHub Pages):** `https://limleetongcwtc.github.io/cwtc-primary-interactive/` (`limleetongcwtc/cwtc-primary-interactive`, branch `main`)  
**Target Offline Hub (Google Drive):** `Teaching materials (Primary)/Interactive Practices (CWTC Hub)/` (ID `1dcfLFF3vd32W-gUQEz6mVJ8HAhOzOxj2`)  
**Source Material Root (Google Drive):** `Teaching materials (Primary)/S2 ` (ID `1GO9XvOVeGqiuqAGux7tLlNVdvtgN3IKE`)

---

## Architecture

### System Overview
CWTC Primary Interactive Workbooks is a zero-backend, 100% offline-ready static HTML/CSS/JS learning platform compiled from structured Python data modules (`scripts/data_*.py`) through a dual-edition compiler (`scripts/workbook_engine.py`):

```
Google Drive Sources (.pptx / .ppt Teacher Masters w/ official Answer Keys)
        │  [scripts/extract_source.py -> temp scratch dir, visually verified]
        ▼
Python Content Modules (scripts/data_s2_<subj>_v<N>_<unit>.py)
  + Subject Registries (scripts/registry_s2_<subj>.py, scripts/registry_s4.py)
  + Shared Engine & Helpers (workbook_engine.py, svg_helpers.py, s2_*_labs.py)
        │
        ├── python3 scripts/build_all.py [--subject <SUBJ>] [--module <MOD>]
        │       ├── lessons/s2/<slug>.html                   (Student Edition — ZERO teacher controls/answers/links)
        │       └── lessons/teacher/s2/<slug>-teacher.html   (Teacher Edition — Teacher Mode, Fill Answers, Drive PPTX, Share Student Link)
        │
        ├── python3 scripts/generate_catalog.py
        │       ├── assets/student-catalog.js                (Student Portal data — strictly stripped)
        │       └── assets/curriculum-data.js                (Teacher Hub data — full catalog + sources)
        │
        ├── node scripts/audit_all.js                        (Static JS syntax, QID uniqueness, link integrity, Student isolation)
        ├── E2E Test Suite (tests/e2e/ — Playwright + Node/Python opaque-box Tiers 1–4 + Tier 5)
        └── Deploy: git push origin main (GitHub Pages) + python3 scripts/sync_drive.py (Google Drive Hub)
```

### Core Architectural Invariants
1. **Strict Dual-Edition Isolation (Non-Negotiable):**
   - Student Editions (`student.html`, `assets/student-catalog.js`, `lessons/<grade>/*.html`) MUST have ZERO Teacher Mode controls, ZERO answer-fill buttons (`fillCurrentPageAnswers`, `一键填入本页答案`), ZERO `#teacher=1` unlocks, ZERO `toggleTeacher` / `教师模式` / `btn-teacher`, and ZERO links/references to Teacher Hub (`lessons/teacher/`, `teacherHref`) or Google Drive PPTX URLs (`driveUrl`, `drive_source_url`).
   - Teacher Editions (`index.html`, `assets/curriculum-data.js`, `lessons/teacher/<grade>/*-teacher.html`) include Teacher Mode toggle, worked solutions, one-click Fill Current Page Answers, Reset Page, Classroom Whiteboard, Drive PPTX source link, and dual-URL Share Modal (clean Student deep-link + Teacher link).
2. **100% Genuine Workbook Fidelity & Verified Marking Schemes:**
   - Every workbook page and every question from the official S2 source materials must be faithfully transcribed and verified against official marking schemes (`答案` / `Answers` / `Jawapan`).
   - Because 98%+ of workbook pages and 100% of official marking schemes are rasterized scans, builders MUST extract slide images to a temp scratch dir and visually verify every page & answer key.
   - **Critical `.ppt` vs `.pdf` rule (BM & ENG):** Companion `.pdf` files are student printouts with ZERO answers and strip-sliced images. Always extract from the legacy `.ppt` Teacher Master (`uv run --with olefile` BLIP extraction) or `.pptx` Teacher Master.
   - **Critical V4 cross-file answer bundling:**
     - `S2 SCI V4.T9` & `T10` answers live in `S2 SCI V4.Assessment.pptx` (S31–S34).
     - `S2 BC V4.U17`–`U20` answers live in `S2 BC V4.U20.pptx` (S32–S36).
     - `S2 MM V4.T7-T8.pptx` & `S2 MM V4.T8.pptx` answers live in `S2 V4 obsolete/S2.3 MM V4.T7-T8.ppt` (`1IzGUhwn0Bql3CMjL4_-8zBWRqboP2ohf`).
   - **Critical BM V2 hybrid overlays:** `S2.1 BM V2.U10-16.Penulisan 5 (Revised).pptx` includes red/blue teacher-typed answer overlays on question slides (e.g. S09, S14) in addition to `Jawapan` S28–S30 — never treat colored teacher overlays as student prompts.
3. **Offline Single-File Portability:**
   - Every compiled Student and Teacher lesson HTML MUST remain a self-contained single file with inline CSS/JS/SVGs (and compact WebP/JPEG base64 data URIs if photographic/illustrated visuals are embedded) — zero external CDN runtime dependencies.
4. **Canonical Subject IDs:**
   - `"MM"` (数学, `#0d9488`), `"SC"` (科学, `#2563eb` — **NEVER `"SCI"`!**), `"BC"` (华文, `#dc2626`), `"BM"` (国文, `#d97706`), `"ENG"` (英文, `#7c3aed`), `"SEJ"` (历史, `#b45309`).
5. **Repo & Disk Hygiene:**
   - `.agents/` MUST be in `.gitignore` and NEVER committed to git.
   - `tests/` MUST be excluded from `scripts/sync_drive.py` and from `scripts/audit_all.js`'s lesson-HTML walker so test artifacts never pollute the Google Drive Teacher/Student Hub.
   - All temporary Drive downloads/extracted slide PNGs MUST be staged in `/home/antigravity/.gemini/jetski/scratch/teamwork_tmp/<agent-id>` and deleted before handoff.

---

## Code Layout & Exclusive Write Ownership

```
/home/antigravity/cwtc-primary-interactive/
├── .gitignore                        [Owner: M1] (MUST include .agents/, __pycache__/, *.pyc, .DS_Store)
├── README.md                         [Owner: M7]
├── PROJECT.md                        [Owner: Project Orchestrator]
├── TEST_INFRA.md                     [Owner: E2E Testing Orchestrator]
├── TEST_READY.md                     [Owner: E2E Testing Orchestrator]
├── index.html                        [Owner: M1; M7 for final polish/fixes]
├── student.html                      [Owner: M1; M7 for final polish/fixes]
├── assets/
│   ├── hub.css                       [Owner: M1]
│   ├── curriculum-data.js            [Generated by scripts/generate_catalog.py]
│   └── student-catalog.js            [Generated by scripts/generate_catalog.py]
├── lessons/
│   ├── s2/
│   │   ├── s2-mm-*.html              [Owner: M2 (existing V1 preserved; V2–V4 added)]
│   │   ├── s2-sc-*.html              [Owner: M3]
│   │   ├── s2-bc-*.html              [Owner: M4]
│   │   ├── s2-bm-*.html              [Owner: M5]
│   │   └── s2-eng-*.html             [Owner: M6]
│   ├── s4/                           [Existing S4 — DO NOT BREAK]
│   └── teacher/
│       ├── s2/
│       │   ├── s2-mm-*-teacher.html  [Owner: M2]
│       │   ├── s2-sc-*-teacher.html  [Owner: M3]
│       │   ├── s2-bc-*-teacher.html  [Owner: M4]
│       │   ├── s2-bm-*-teacher.html  [Owner: M5]
│       │   └── s2-eng-*-teacher.html [Owner: M6]
│       └── s4/                       [Existing S4 — DO NOT BREAK]
├── scripts/
│   ├── workbook_engine.py            [Owner: M1]
│   ├── svg_helpers.py                [Owner: M1]
│   ├── s2_labs.py                    [Owner: M1] (MM V1 + V2–V4 Concept Labs)
│   ├── s2_sc_labs.py                 [Owner: M1] (Data-driven S2 Science Concept Lab)
│   ├── s2_bc_labs.py                 [Owner: M1] (Data-driven S2 Chinese Concept Lab)
│   ├── s2_bm_labs.py                 [Owner: M1] (Data-driven S2 BM Concept Lab)
│   ├── s2_eng_labs.py                [Owner: M1] (Data-driven S2 English Concept Lab)
│   ├── extract_source.py             [Owner: M1] (PPTX + OLE2 PPT extraction helper)
│   ├── sjkc_inventory_backup.json    [Owner: M1] (Repo copy of S1–S6 inventory fallback)
│   ├── build_all.py                  [Owner: M1] (Auto-discovers registry_*.py; supports --subject/--module)
│   ├── generate_catalog.py           [Owner: M1] (Auto-discovers registry_*.py; dynamic date; SC/ENG fixes)
│   ├── audit_all.js                  [Owner: M1] (Skips tests/; validates all question types & Student isolation)
│   ├── sync_drive.py                 [Owner: M1] (Skips dotfiles, scripts/, tests/, PROJECT.md, TEST_*.md)
│   ├── registry_s4.py                [Owner: M1] (Existing S4 registrations)
│   ├── registry_s2_mm.py             [Owner: M1 initial V1; M2 adds V2–V4]
│   ├── registry_s2_sc.py             [Owner: M1 empty stub; M3 owns]
│   ├── registry_s2_bc.py             [Owner: M1 empty stub; M4 owns]
│   ├── registry_s2_bm.py             [Owner: M1 empty stub; M5 owns]
│   ├── registry_s2_eng.py            [Owner: M1 empty stub; M6 owns]
│   ├── data_s2_mm_*.py               [Owner: M2 (V1 preserved; V2–V4 added)]
│   ├── data_s2_sc_*.py               [Owner: M3]
│   ├── data_s2_bc_*.py               [Owner: M4]
│   ├── data_s2_bm_*.py               [Owner: M5]
│   ├── data_s2_eng_*.py              [Owner: M6]
│   └── data_s4_*.py                  [Existing S4 — DO NOT BREAK]
└── tests/
    └── e2e/                          [Owner: E2E Testing Track; Tier 5 additions in M7]
```

> **Concurrency Rule:** During parallel execution of M2–M6, each milestone MUST write ONLY its own `data_s2_<subj>_*.py`, `registry_s2_<subj>.py`, and `lessons/[teacher/]s2/s2-<subj>-*.html` files (using `python3 scripts/build_all.py --subject <SUBJ>`). Do NOT run `generate_catalog.py` concurrently across parallel milestones unless coordinated, or re-run `generate_catalog.py` cleanly at M7 integration. (Each milestone CAN run `node scripts/audit_all.js` for HTML/JS/isolation checks on its generated files!)

---

## Feature Inventory

Every Survey feature from `explorer_survey_1`, `explorer_survey_2`, and `spec_miner_survey_3` is assigned a milestone below (0 unassigned):

| # | Feature | Description | Milestone | Source |
|---:|---|---|---|---|
| 1 | Git & Workspace Hygiene | Add `.agents/` to `.gitignore`; exclude `tests/`, `PROJECT.md`, `TEST_INFRA.md`, `TEST_READY.md` from `sync_drive.py` and `audit_all.js` lesson walker | M1 | survey_1 |
| 2 | Modular Build & Catalog Architecture | Refactor `build_all.py` & `generate_catalog.py` to auto-discover `scripts/registry_*.py` (enabling parallel write-disjoint subject tracks), add `--subject`/`--module` flags to `build_all.py`, persist `scripts/sjkc_inventory_backup.json`, make `generatedAt` dynamic, fix `Coordinating Conjunctions Worksheet.pdf` → `ENG`, fix `s2-mm-c7-space` Drive URL (`1vF3Nkikdb-mF-G9Ldr_oBSjqMtFB-kJt`) | M1 | survey_1, survey_2 |
| 3 | Engine v2 Bug Fixes & Localization | Fix unescaped quote `onclick` bugs via index-based handlers in `choice`, `order`, `classify`, `equation_unknown`, `choice_and_proof`; strip `RM` in `decimal`; fix `range_number` zero-input bug; de-Math hardcoded labels/feedback (`META["ui_lang"]`, `META["sol_label"]`, per-question `hint`/`ok_msg`/`err_msg`); add `case_sensitive`, `keep_punct`, `pinyin_mode` (`hao3`→`hǎo`), and `accept_keywords` options to `text`; expand `classify` for 2–4 columns | M1 | survey_1, survey_3 |
| 4 | Engine v2 Non-Math & S2 Question Types | Add section-level `stimulus`/`passage` card + 7 new interactive types (`matching`, `word_bank`, `inline_choice`, `multi_text`/`data_table`, `shade_grid`, `guided_writing`, `multi_select`/`true_false_group`) + optional Web Speech API `speakWord()`, all with full `checkQ`, Teacher `fillCurrentPageAnswers`, `localStorage`, and strict Student isolation | M1 | survey_1, survey_3 |
| 5 | SVG Visual Helpers Library v2 | Add 9 reusable SVG generators in `scripts/svg_helpers.py`: `svg_fraction_shape`, `svg_myr_money`, `svg_abacus(..., decimal_dot=True)`, `svg_clock`, `svg_ruler`, `svg_cylinder`, `svg_scale`, `svg_3d_shape`/`svg_3d_net`, `svg_tally`/`svg_bar_chart`/`svg_pictograph` (with half-icon clipping) | M1 | survey_3 |
| 6 | S2 Concept Lab Suite (All 5 Subjects) | Add 6 S2 MM V2–V4 labs in `s2_labs.py` (`s2_fractions_decimals`, `s2_money_myr`, `s2_time_clock`, `s2_measurement`, `s2_space_3d`, `s2_data_charts`) + 4 data-driven reusable subject lab modules (`s2_sc_labs.py`, `s2_bc_labs.py`, `s2_bm_labs.py`, `s2_eng_labs.py`) registered in `LAB_REGISTRY` (driven by `META["lab_config"]`) | M1 | survey_1, survey_3 |
| 7 | Portal Subject & Volume Filtering | Add Subject (`ALL`, `MM`, `SC`, `BC`, `BM`, `ENG`) and Volume (`ALL`, `V1`, `V2`, `V3`, `V4`) filter pills to both Teacher Hub (`index.html`) and Student Portal (`student.html`) live grids while keeping Student Portal 100% isolated | M1 | survey_1 |
| 8 | Source Extraction Toolkit | Build `scripts/extract_source.py` to extract slide PNG/JPG images, `<a:srcRect>` cropped answer sheets, slide text & colored overlays from `.pptx` (stdlib `zipfile`+`xml`+`Pillow`) AND intact PNG/JPEG BLIPs + text from legacy `.ppt` (`uv run --with olefile`) into a temp directory | M1 | survey_1, survey_3 |
| 9 | Enhanced Audit Gate (`audit_all.js`) | Update `scripts/audit_all.js` to verify all new Engine v2 question types, schema validity, non-empty answer keys, strict Student isolation, and skip `tests/` | M1 | survey_1 |
| 10 | S2 MM V2 (T2 Assessment, T3 Fractions & Decimals, T4 Money) | 3 core units (~49 pages): `S2 MM V2.T2 Assessment.pptx` (`1-naXG2V1jYXp7foQIACsaH5WIcNfGEpQ`), `S2 MM V2.T3.pptx` (`1kFzB-qCknZiwu4ourppQBRAY8yBjA77c`), `S2 MM V2.T4.pptx` (`184LlfysxfJWWly7_UA-zxrcllPvE8C1D`) | M2 | survey_2, survey_3 |
| 11 | S2 MM V3 (T5 Time, T6 Measurement) | 2 core units (~29 pages): `S2 MM V3.T5.pptx` (`1PiIVBl4ao88zF6CH9h1HuAf-vaNByIW8`), `S2 MM V3.T6.pptx` (`1Wf0Zte4kBQZkR6WTuoOD0QfLPbgdQpek`) | M2 | survey_2, survey_3 |
| 12 | S2 MM V4 (T7 Space, T8 Data, V4 Assessment) | 3 core units (~63 pages): `S2 MM V4.T7-T8.pptx` (`1xAePIq_k9RMGx4SdV2r8vWdjXC7BaRsx`), `S2 MM V4.T8.pptx` (`1tWitF-6E4kYy-MDpx5oy6UOq8ynihjzR`), `S2 MM V4.Assessment.pptx` (`1YAm5cgXzxd3YWXUU-emIOcvbAVOK9uQC`); T7–T8 answers verified from `S2 V4 obsolete/S2.3 MM V4.T7-T8.ppt` (`1IzGUhwn0Bql3CMjL4_-8zBWRqboP2ohf`) | M2 | survey_2, survey_3 |
| 13 | S2 SC V1 (T1, T2, T3, Midterm Revision) | 4 core units (~58 pages, subject ID `"SC"`): `S2 SCI V1.T1.pptx` (`1r4gDiV_6QyDTYA3uzoGMeDU-iWnJpDbv`), `T2.pptx` (`16vO7OQAE9PUlJKz228inAFLfWZYrufmI`), `T3.pptx` (`1LR8kvqO9bdttX5zIaJ2vBtoEHnQ_2lgV`), `midterm revision.pptx` (`1CG34-DxaMeLqWnc7AZHCw1Dp5MW9rOjm`) | M3 | survey_2, survey_3 |
| 14 | S2 SC V2 (T4, T5, V2 Assessment) | 3 core units (subject ID `"SC"`): `S2 SCI V2.T4.pptx` (`1YEt2t7ImXPyAn6gOdRlhuGdtN53TioFN`), `T5.pptx` (`1QX9_x5ltai2pNiLIaj485CSumWC05DII`), `Assessment.pptx` (`1ELfCrzuR0nIsDcYl3SbYP2exBrXvxier`) | M3 | survey_2, survey_3 |
| 15 | S2 SC V3 (T6, T7, T8) | 3 core units (subject ID `"SC"`): `S2 SCI V3.T6.pptx` (`1Fc__7tM6-AkzQqj6nBVlC0xWbtezvEF4`), `T7.pptx` (`13O8Ft7cq5onQSPq3I8baD2gKlYzTnUAX`), `T8.pptx` (`1pDp9Q8uN4UXrdmr_4zF2tWtymec3fn_J`) | M3 | survey_2, survey_3 |
| 16 | S2 SC V4 (T9, T10, V4 Assessment) | 3 core units (subject ID `"SC"`): `S2 SCI V4.T9.pptx` (`1UetJq0FURiZzClCaj8e5XlsnGz41DgGg`), `T10.pptx` (`1r1TWCUUOFXzuQz_REeW8ZYju8DCQ15-M`), `Assessment.pptx` (`1qXYyp06K6nsbdxBErTU74I7OZ8fBsoMK`; S31–S34 holds T9–T10 answers) | M3 | survey_2, survey_3 |
| 17 | S2 BC V1 (T1–T4 / U1–U4 + Grammar 1–4) | 4 core units (~59 pages): `S2 BC V1.T1.pptx` (`1O1o_kvR0N5QZFMQ3N6YeQuQk68mcAM1O`), `T2.pptx` (`1emx4zWf3lNqaFxfMLON3-tHsEagw9kfF`), `T3.pptx` (`1Szm-lNcR6OrSJ4YLUmlLlpbQuNpr7D5M`), `T4.pptx` (`1otcRp3b79bO5X5qRUbph518Uvhia-XyV`) | M4 | survey_2, survey_3 |
| 18 | S2 BC V2 (U5–U9) | 5 core units: `U5.pptx` (`17g_T5NrwQ3_hdAs9LOPfbpOo9vz1XoFO`), `U6.pptx` (`1Q1FbQ0dTypxxY-tUO2yIxESFQUZhW6BK`), `U7.pptx` (`14--VW7W35gvoVDmK-iOzk7nZgv9gwPk9`), `U8.pptx` (`1ShA-TOQsYoS4iyEKHWjS3Sc4wSQueH3F`), `U9.pptx` (`1KSOQtnvOXqw4_kRLIXzPWTVzDMWIjY1d`) | M4 | survey_2, survey_3 |
| 19 | S2 BC V3 (U10–U16) | 7 core units: `U10.pptx` (`1EIAxyUHCLoX5Amap_Yg1VvTjjiTl3a5B`), `U11.pptx` (`1Apr5ZGJ0EyiQVrtDQHKEd0Z8hRzOzDgA`), `U12.pptx` (`1VDR00VxxxvtC73CyF_N5sQRqY9VDaSZh`), `U13.pptx` (`1hHSpBZD93FhJQCj2xIb5TGkxNe20i4eX`), `U14.pptx` (`1t0IvGMh2x8OcYX7r3RVD8ZkBMIQr799Y`), `U15.pptx` (`1KdUp44uSHEwTDGoRNJizvHtaxDiZPFz6`), `U16.pptx` (`1rJD5NSapwVkrEiOXX9AHYpPm1IWO0J5H`) | M4 | survey_2, survey_3 |
| 20 | S2 BC V4 (U17–U20) | 4 core units: `U17.pptx` (`1zIukVCIpHioQgOEXt9USuhSyF0V4vBMo`), `U18.pptx` (`19dvM4e3-H5fpu-UrspsjxY9neYtQe2pF`), `U19.pptx` (`19OJSSY0rZtt94a8TxDaZ6wScQlq56IUx`), `U20.pptx` (`1YkE2fp3nD7JYrA-uOT1kx0AAZahkEH2s`; S32–S36 holds U17–U20 answers) | M4 | survey_2, survey_3 |
| 21 | S2 BM V1 (U1–U12 + Penulisan 1–4) | Core bundle (57 pages, split into clean ~15–20p unit workbooks) from `S2.1 BM V1.U1-12.Penulisan 1-4.ppt` (`1_2erxsthaePCgBOoCByUpwaihoFs1EWF`) w/ `Jawapan` | M5 | survey_2, survey_3 |
| 22 | S2 BM V2 (U10–U16 + Penulisan 5 Revised) | Core bundle (27 pages) from `S2.1 BM V2.U10-16.Penulisan 5 (Revised).pptx` (`1ROqnMU_aInKLOREAcwUPcoP9yukXihat`) w/ `Jawapan` + red/blue overlays | M5 | survey_2, survey_3 |
| 23 | S2 BM V3 (U17–U24 + Penulisan 6–7 + Penilaian 1) | Core bundle (~55–60 pages, split cleanly) from `S2.1 BM V3.U17-24.Penulisan 6-7.Penilaian 1.ppt` (`1zgSkkCAASv995dN9vfD64KlYz1kJIuS1`) w/ `Jawapan` | M5 | survey_2, survey_3 |
| 24 | S2 BM V4 (Penulisan 8–9 + Penilaian 2–4) | Core bundle (~45–50 pages, split cleanly) from `S2.1 BM V4.Penulisan 8-9.Penilaian 2-4.ppt` (`1hWutdHIn6NL3cE9SD-wseXCTT0k-GCSY`) w/ `Jawapan` | M5 | survey_2, survey_3 |
| 25 | S2 ENG V1 (Phonics & Grammar + Grammar & Writing) | 2 core bundles (~70 pages, split cleanly): `S2.V1 Phonics  & Grammar ANJ (Teacher's Copy).pptx` (`1AfXCzYN1lbGq1L_-G8M6KG7neEpTdS1O`) + `S2.Grammar&Writing.ANJ.ppt` (`1I2WY4LfRI0SyoexZDIvB5Br6Z2-MNrJS`) + inspect `Phonics & Grammar C.page` (`104zH72hUWfYCOT3co_wQ5FLjWXAZgQJM`) | M6 | survey_2, survey_3 |
| 26 | S2 ENG V2 (U7–U9 + Grammar 7–10) | Core bundle (71 pages, split cleanly) from `S2.2 ENG V2.U7-U9.Grammar 7-10.ppt` (`1gR-RAy9PcwGc5h6r-G73bUx297gUD23Z`) w/ `Answers` | M6 | survey_2, survey_3 |
| 27 | S2 ENG V3 (Grammar 11–14 + Writing 1–2) | Core bundle (~55–60 pages, split cleanly) from `S2.2 ENG V3.Grammar 11-14.Writing 1-2.ppt` (`11q_sHDYg3MjJGgK0IjhXEm-AdGg70Uld`) w/ `Answers` | M6 | survey_2, survey_3 |
| 28 | S2 ENG V4 (Comprehension 1–5 + Writing 3–6) | Core bundle (58 pages, split cleanly) from `S2.2 ENG V4.Comprehension 1-5.Writing 3-6.ppt` (`16gwkUFfF4YrUfRrUK09dl6hkrhAJ4kkY`) w/ `Answers` | M6 | survey_2, survey_3 |
| 29 | Opaque-Box E2E Test Suite (Tiers 1–4) | Requirement-driven Playwright + Node/Python E2E suite in `tests/e2e/` covering all features (T1), boundaries/corner cases (T2), pairwise cross-feature flows (T3), and end-user workloads (T4); publishes `TEST_INFRA.md` & `TEST_READY.md` | E2E Track (verified in M7) | pattern |
| 30 | Final Integration, E2E Pass (T1–T4), Tier 5 Hardening & Deploy | Full rebuild & catalog generation, 100% E2E pass (Tiers 1→2→3→4), Tier 5 white-box adversarial coverage hardening, Whole-Project Forensic Audit, GitHub Pages push, & Google Drive Hub sync | M7 | original_request, pattern |

*(Feature Inventory cross-check: 30/30 features assigned to milestones; 0 unassigned.)*

---

## Milestones

| # | Name | Scope | Dependencies | Status | Sub-Orchestrator Conv ID |
|---|---|---|---|---|---|
| **M1** | `M1_platform_v2` | Engine v2 bug fixes + 7 new question types + `stimulus`, SVG v2 helpers, S2 Concept Labs (MM V2–V4 + SC/BC/BM/ENG), modular `registry_*.py` build/catalog, portal Subject/Volume filters, `extract_source.py`, `.gitignore` + `audit_all.js` + `sync_drive.py` updates | none | `DONE` (commit `bee3249`, Drive synced, audited `CLEAN`) | `worker_m1_final` + `auditor_m1` |
| **E2E** | `E2E_testing_track` | Opaque-box requirement-driven E2E test infrastructure & Tiers 1–4 test cases in `tests/e2e/`; publishes `TEST_INFRA.md` & `TEST_READY.md` | none (parallel with M1; tests run against live outputs in M7) | `DONE` (`TEST_READY.md` published; 83/97 green at M1; audited `CLEAN`) | `auditor_m1` |
| **M2** | `M2_s2_mm_v2_v4` | Complete S2 Mathematics V2–V4 (8 core units: V2 T2 Assmt/T3/T4, V3 T5/T6, V4 T7/T8/Assmt; ~142 pages, verified answers) | M1 | `DONE` (commit `76caf78`, 140p, 967q, Drive synced) | `worker_m2_v2/v3/v4` + `worker_deploy_m2` |
| **M3** | `M3_s2_sc_v1_v4` | Complete S2 Science V1–V4 (13 core units: V1 T1–T3+Midterm, V2 T4–T5+Assmt, V3 T6–T8, V4 T9–T10+Assmt; subject ID `"SC"`) | M1 | `DONE` (commit `16449d8`, 13 units, 246p, 916q, Playwright verified, Drive synced) | `worker_m3_a/b/c` + `worker_deploy_m3` |
| **M4** | `M4_s2_bc_v1_v4` | Complete S2 Chinese V1–V4 (20 core units: V1 T1–T4, V2 U5–U9, V3 U10–U16, V4 U17–U20) | M1 | `IN_PROGRESS` (Wave 1: V1–V2) | `worker_m4_v1a`, `worker_m4_v1b`, `worker_m4_v2` |
| **M5** | `M5_s2_bm_v1_v4` | Complete S2 Bahasa Melayu V1–V4 (4 core bundles split into clean unit workbooks, extracted from `.ppt`/`.pptx` w/ `Jawapan`) | M1 | `PLANNED` | — |
| **M6** | `M6_s2_eng_v1_v4` | Complete S2 English V1–V4 (5 core bundles split into clean unit workbooks, extracted from `.pptx`/`.ppt` w/ `Answers`) | M1 | `PLANNED` | — |
| **M7** | `M7_final_e2e_deploy` | Final Milestone: Full rebuild + catalog regen → Phase 1 E2E Pass (Tiers 1→2→3→4) → Phase 2 Tier 5 Adversarial Hardening → Whole-Project Forensic Audit → GitHub Pages Push + Google Drive Sync | M1, M2, M3, M4, M5, M6, E2E (`TEST_READY.md`) | `PLANNED` | — |
| **M8** | `M8_s3_all` | Standard 3 all subjects (94 Drive decks: BC 45, SCI/SC 24, MM 17, BM 4, ENG 4) — user request 2026-12-03 "把3456年级的也要做" | M7 | `PLANNED` | — |
| **M9** | `M9_s4_all` | Standard 4 all subjects (72 decks; S4 MM V1 T1–T2 already live) | M7 | `PLANNED` | — |
| **M10** | `M10_s5_all` | Standard 5 all subjects incl. SEJ (50 decks) | M7 | `PLANNED` | — |
| **M11** | `M11_s6_all` | Standard 6 all subjects (100 decks) + final whole-site E2E/audit/deploy | M7 | `PLANNED` | — |

---

## Interface Contracts

### 1. Registry Contract (`scripts/registry_*.py` ↔ `scripts/build_all.py` & `scripts/generate_catalog.py`)
Every `scripts/registry_*.py` module exports a single list `WORKBOOKS` of dict entries:
```python
WORKBOOKS = [
    {
        "module": "data_s2_sc_v1_t1",            # Python module under scripts/
        "meta_attr": "META",                     # Default "META"
        "pages_attr": "PAGES",                   # Default "PAGES"
        "verify_attr": "verify",                 # Default "verify" (callable or None)
        "grade_dir": "s2",                       # "s2" | "s4"
        "subject": "SC",                         # "MM" | "SC" | "BC" | "BM" | "ENG" | "SEJ"
        "slug": "s2-sc-v1-t1-scientific-skills", # Student: lessons/s2/<slug>.html; Teacher: lessons/teacher/s2/<slug>-teacher.html
        "featured": False,
        "quick_jumps": [                         # Optional portal quick-jump anchors
            {"label": "概念实验室", "hash": "#lab"},
            {"label": "第 1 页", "hash": "#page=1"},
        ],
    },
]
```
- `scripts/build_all.py`:
  - Discovers all `scripts/registry_*.py` in sorted deterministic order.
  - CLI: `python3 scripts/build_all.py` (all), `python3 scripts/build_all.py --subject SC` (only SC), `python3 scripts/build_all.py --module data_s2_sc_v1_t1` (single workbook).
  - Runs each module's `verify()` (if present) before compiling both `lessons/<grade_dir>/<slug>.html` (`edition="student"`) and `lessons/teacher/<grade_dir>/<slug>-teacher.html` (`edition="teacher"`, `student_rel_from_teacher="../../<grade_dir>/<slug>.html"`).
- `scripts/generate_catalog.py`:
  - Reads all `scripts/registry_*.py` (plus standalone legacy entries `s2-mm-c7-space` and `s4-bc-v1-t1-p5`), preserves deterministic ordering by Grade → Volume → Subject → Unit, uses `/tmp/sjkc_inventory.json` with automatic fallback to `scripts/sjkc_inventory_backup.json`, sets `generatedAt` dynamically to ISO UTC date, and writes `assets/curriculum-data.js` and `assets/student-catalog.js`.

### 2. Engine v2 Data Contract (`scripts/data_*.py` ↔ `scripts/workbook_engine.py`)
- **Backward Compatibility:** All 7 existing `data_s2_mm_v1_*.py` and `data_s4_mm_v1_*.py` modules MUST continue compiling and passing with zero schema changes required.
- **Optional `META` extensions:**
  - `ui_lang`: `"zh"` (default) | `"ms"` | `"en"` — localizes UI labels, button text, default feedback, and `<html lang="...">`.
  - `sol_label`: optional custom solution box header (defaults by `ui_lang`/`subject`).
  - `lab_config`: optional JSON-serializable dict consumed by data-driven subject Concept Labs (`s2_sc_lab`, `s2_bc_lab`, `s2_bm_lab`, `s2_eng_lab`).
- **Optional `SECTION` extension:**
  - `stimulus`: optional HTML string (reading passage, poem, dialogue, experiment card, or picture prompt) rendered inside a styled `.stimulus-box` above `.q-grid`.
- **New & Upgraded Question Types (`q["type"]`):**
  1. `text` (upgraded): supports optional `case_sensitive: bool`, `keep_punct: bool`, `pinyin_mode: bool` (normalizes `hao3` → `hǎo` and accepts both), `accept_keywords: [[kw1, ...], ...]` (rubric keyword groups for open-ended SCI/BC/BM/ENG), `hint: str`, `err_msg: str`, `ok_msg: str`.
  2. `decimal` (upgraded): strips leading `RM`/`rm` and trailing `%`.
  3. `classify` (upgraded): supports 2–4 groups, index-based click handlers (safe for apostrophes/HTML), optional `hint`, `err_msg`, `ok_msg` (no Math odd/even hardcoding unless specified).
  4. `choice`, `order`, `equation_unknown`, `choice_and_proof` (upgraded): index-based click handlers (zero raw-string `onclick` interpolation — safe for `'`, `"`, HTML fractions).
  5. `matching` (new): `left: [html, ...]`, `right: [html, ...]`, `answers: {left_idx_str: right_idx_int}` (or list of right indices), optional `display`. Click-left then click-right pairing with colored badges + Check/Reset + Teacher fill.
  6. `word_bank` (new): `bank: [str, ...]`, `items: [{"before": html, "after": html, "answer": str}, ...]` (or `text_template` with `___` blanks + `answers: [str, ...]`), optional `allow_reuse: bool`, `keep_punct: bool`. Click blank (or sequential fill) + click chip from bank + Check/Reset + Teacher fill.
  7. `inline_choice` (new): `segments: [html_str | {"options": [str, ...], "answer": str}, ...]`. Renders cohesive paragraph/sentence with inline clickable toggle pills + Check/Reset + Teacher fill.
  8. `multi_text` (new): `fields: [{"label": html, "answers": [str, ...], "display": str?, "unit": str?, "pinyin_mode": bool?, "keep_punct": bool?, "case_sensitive": bool?}, ...]`. Supports labeled multi-blank text/number/pinyin inputs + Teacher fill.
  9. `data_table` (new): `headers: [str, ...]`, `rows: [{"label": html, "cells": [{"fixed": html} | {"answers": [str, ...], "display": str?}]}]`. Generalized table supporting text, numbers, units, and fixed cells + per-cell green/red highlight + Teacher fill.
  10. `shade_grid` (new): `rows: int`, `cols: int` (or `total: int`, `layout: "grid"|"strip"|"pie"`), `target: int`, optional `exact_cells: [int, ...]` (if specific cells e.g. opposite net faces must be shaded; otherwise any `target` cells pass), `display: str`. Click cells to toggle shading + Check/Reset + Teacher fill.
  11. `multi_select` (new): `options: [str, ...]`, `answers: [str, ...]` (exact set of correct options). Toggle multiple buttons + Check button + Teacher fill.
  12. `true_false_group` (new): `statements: [{"text": html, "answer": True|False}, ...]`, optional `labels: ["✓", "✗"]` (or `["True", "False"]` / `["Betul", "Salah"]`). Compact statement table + Check + Teacher fill.
  13. `guided_writing` (new): `cues: [str, ...]`, optional `scaffold_prompt: html`, `model_answer: html`, `min_chars: int` (default 6), optional `required_keywords: [str, ...]`. Student writes/assembles response; Check validates non-empty attempt (and required keywords if set) and unlocks the official model answer for self-check; Teacher fill populates `model_answer`.
  - Optional `audio_text: str` + `audio_lang: str` (e.g. `"en-GB"`, `"zh-CN"`, `"ms-MY"`) on `q` or `options` renders a small `🔊` button powered by browser-native `window.speechSynthesis` (gracefully hidden if unsupported).

### 3. Concept Lab Contract (`scripts/s2_*_labs.py` ↔ `scripts/workbook_engine.py`)
- Every entry in `LAB_REGISTRY[lab_type]` is `(lab_html, lab_js)`.
- `lab_js` MUST define `function initConceptLab() { ... }` and may read `DATA.meta.lab_config` for unit-specific data (e.g., unit mind-map cards, vocabulary/radicals, grammar transformer rules, phonics sound cards).
- Every lab MUST work 100% offline with zero external dependencies and MUST NOT leak any Teacher-only controls or answer-fill APIs.

### 4. Source Extraction Contract (`scripts/extract_source.py`)
- CLI:
  - `python3 scripts/extract_source.py pptx <input.pptx> --out <temp_dir>` → extracts per-slide rendered/embedded images (applying `<a:srcRect>` crops to produce cropped answer images alongside raw images) + writes `manifest.json` containing slide numbers, headers, text boxes, and colored overlay annotations (`color_hex`).
  - `python3 scripts/extract_source.py ppt <input.ppt> --out <temp_dir>` → extracts intact PNG/JPEG BLIPs from OLE2 `Pictures` stream + slide text records via `olefile` (`uv run --with olefile`) + writes `manifest.json`.

### 5. E2E Testing Contract (`tests/e2e/` ↔ Implementation Track)
- E2E tests live strictly under `tests/e2e/` and test the compiled artifacts (`index.html`, `student.html`, `assets/*.js`, `lessons/**/*.html`) as an **opaque box** using Node/Python + Playwright (`google-chrome`) + static isolation checks.
- Test runner command documented in `TEST_READY.md` MUST exit `0` when all Tiers 1–4 pass and non-zero on any failure, and support running by tier (`--tier 1`, `--tier 2`, `--tier 3`, `--tier 4`, or `--all`).
- E2E tests MUST NOT depend on internal Python module implementation details — only on user-facing portal/lesson HTML behavior, DOM interactions, grading accuracy, Student vs Teacher isolation, offline file loading, and S2 curriculum completeness.

## Execution Order Override (user, 2026-12-04)
- **Skip SEJ (Sejarah) entirely.** Skip S1.
- **Chapter-by-chapter across grades**: Round N = chapter/unit N for S2 → S3 → S4 → S5 → S6 (subjects MM, SC, BC, BM, ENG within each grade), then Round N+1.
- Round 1 (chapter 1) first fills chapter 1 for S2 BM/ENG and S3–S6 (S2 MM/SC/BC ch1 already live, S4 MM T1 live).
- Bundled decks (BM/ENG `U1-U9` etc.) are split per unit: unit N of a bundle belongs to Round N; answers come from the bundle's `Jawapan`/`Answers` slides.
- Data module naming: `scripts/data_<grade>_<subj>_v<vol>_<t|u><n>.py`; registries `scripts/registry_<grade>_<subj>.py` (create S3–S6 registries as needed and add to build list).
- Subagents repeatedly fail with third-party quota → main agent transcribes directly, one unit at a time, deploying after each round segment.

### Round progress
- Round 1: S2 BM U1 ✅ (3p, 7q) · S2 ENG U1 ⏳ · S3 ⏳ · S4 ⏳ · S5 ⏳ · S6 ⏳
