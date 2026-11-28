# -*- coding: utf-8 -*-
"""Generate assets/curriculum-data.js from the real S1-S6 Google Drive inventory."""
import json
import os
import re

INV_PATH = "/tmp/sjkc_inventory.json"
OUT_PATH = "/home/antigravity/cwtc-primary-interactive/assets/curriculum-data.js"

LIVE_INTERACTIVE = [
    {
        "id": "s4-mm-v1-t1",
        "grade": "S4",
        "volume": "V1",
        "subject": "MM",
        "title": "单元 1：整数与运算",
        "subtitle": "完整互动练习册 · 概念实验室 + 第 1–19 页 + 试卷二（UPSR / KBAT）",
        "pages": 19,
        "questions": 129,
        "format": "Hybrid（概念实验室 + 逐页全题）",
        "href": "lessons/s4/s4-mm-v1-t1-whole-numbers.html",
        "teacherHref": "lessons/teacher/s4/s4-mm-v1-t1-whole-numbers-teacher.html",
        "driveUrl": "https://drive.google.com/file/d/13Kr6AVQ_xUM1PEjiEuu5fXarfggjg-g3/view",
        "quickJumps": [
            {"label": "🧪 概念实验室", "hash": "#lab"},
            {"label": "M1 (p.1–6)", "hash": "#page=1"},
            {"label": "M2 (p.7–13)", "hash": "#page=7"},
            {"label": "M3 应用题 (p.14–15)", "hash": "#page=14"},
            {"label": "M4 试卷二 (p.16–19)", "hash": "#page=16"},
        ],
        "featured": True,
    },
    {
        "id": "s4-mm-v1-t2",
        "grade": "S4",
        "volume": "V1",
        "subject": "MM",
        "title": "单元 2：分数、小数与百分比",
        "subtitle": "完整互动练习册 · 概念实验室 + 第 16–27 页 + 试卷二（UPSR / KBAT）",
        "pages": 14,
        "questions": 113,
        "format": "Hybrid（概念实验室 + 逐页全题）",
        "href": "lessons/s4/s4-mm-v1-t2-fractions-decimals.html",
        "teacherHref": "lessons/teacher/s4/s4-mm-v1-t2-fractions-decimals-teacher.html",
        "driveUrl": "https://drive.google.com/file/d/1yO7ITsxLypJeg8U8Idovi5t-6sX2_y6t/view",
        "quickJumps": [
            {"label": "🧪 概念实验室", "hash": "#lab"},
            {"label": "M1 分数与小数加 (p.16–21)", "hash": "#page=16"},
            {"label": "M2 乘除与百分比 (p.23–27)", "hash": "#page=23"},
            {"label": "M3 试卷二 (Q1–Q6)", "hash": "#page=28"},
        ],
        "featured": True,
    },
    {
        "id": "s4-bc-v1-t1-p5",
        "grade": "S4",
        "volume": "V1",
        "subject": "BC",
        "title": "单元 1（第 5 页）：形似字与别字互动教材",
        "subtitle": "H 题形似字填空 · I 题火眼金睛找别字 · J 题蜘蛛阅读理解（已分离学生版与教师版）",
        "pages": 1,
        "questions": 24,
        "format": "逐页互动练习",
        "href": "lessons/s4/s4-bc-v1-t1-p5-xing-si-zi.html",
        "teacherHref": "lessons/teacher/s4/s4-bc-v1-t1-p5-xing-si-zi-teacher.html",
        "driveUrl": "https://drive.google.com/file/d/18jbnS5HJWvdFagf4k0Xkho0_DkNV-zLV/view",
        "quickJumps": [],
        "featured": False,
    },
    {
        "id": "s2-mm-c7-space",
        "grade": "S2",
        "volume": "V3",
        "subject": "MM",
        "title": "单元 7：空间互动探索乐园（3D 立体 + 2D 平面）",
        "subtitle": "3D 立体旋转实验室 · X-Ray 透视模式 · 2D 平面实验室 · 互动闯关",
        "pages": 1,
        "questions": 12,
        "format": "3D 概念探索 + 闯关",
        "href": "lessons/s2/s2-mm-c7-space-geometry.html",
        "teacherHref": "lessons/s2/s2-mm-c7-space-geometry.html",
        "driveUrl": "https://drive.google.com/file/d/1decaRwDAL5gdxlvst3nWCpvyfj1Rjsr0/view",
        "quickJumps": [],
        "featured": False,
    },
]


def detect_subject(fname, vname):
    u = (fname + " " + vname).upper()
    if "SEJARAH" in u or "SEJ" in u or "历史" in fname:
        return "SEJ"
    if re.search(r"\bBC\b|华文|华语|听写|语法|课课精通", u):
        return "BC"
    if re.search(r"\bBM\b|TATABAHASA|PENULISAN|PEMAHAMAN|KARANGAN|BAHASA MELAYU|UASA.*BM|LATIHAN TOPIKAL", u):
        return "BM"
    if re.search(r"\bENG\b|ENGLISH|\bBI\b|GRAMMAR|PHONICS|WRITING|READING|CAMBRIDGE", u):
        return "ENG"
    if re.search(r"\bMM\b|MATH|数学|标准巩固", u):
        return "MM"
    if re.search(r"\bSC\b|\bSCI\b|SCIENCE|科学|跟着课文走", u):
        return "SC"
    return "OTHER"


def normalize_volume(vname):
    u = vname.upper()
    if "SEJARAH" in u:
        return "Sejarah"
    m = re.search(r"V([1-4])", u)
    if m:
        return f"V{m.group(1)}"
    return vname.strip()


def main():
    inv = json.load(open(INV_PATH, encoding="utf-8"))
    sources = []
    for grade in ["S1", "S2", "S3", "S4", "S5", "S6"]:
        vols = inv.get(grade, {})
        for vname, vdata in sorted(vols.items()):
            vol_norm = normalize_volume(vname)
            for f in vdata.get("files", []):
                name = f["name"].strip()
                nl = name.lower()
                # Filter out covers, obsolete folders, html duplicates
                if any(skip in nl for skip in ["cover", "obsolete", "obselete", ".html", "book to be insert"]):
                    continue
                if f["mimeType"] == "application/vnd.google-apps.folder":
                    continue
                subj = detect_subject(name, vname)
                if subj == "OTHER":
                    continue
                ext = "PPTX" if "presentation" in f["mimeType"] or nl.endswith(".pptx") else (
                    "PPT" if "powerpoint" in f["mimeType"] or nl.endswith(".ppt") else (
                        "PDF" if "pdf" in f["mimeType"] or nl.endswith(".pdf") else "DOC"
                    )
                )
                sources.append({
                    "id": f["id"],
                    "grade": grade,
                    "volume": vol_norm,
                    "folder": vname,
                    "subject": subj,
                    "name": name,
                    "ext": ext,
                    "sizeMB": round(f["size"] / (1024 * 1024), 1),
                    "driveUrl": f["webViewLink"] or f"https://drive.google.com/file/d/{f['id']}/view",
                })

    data = {
        "generatedAt": "2026-11-27",
        "driveRootUrl": "https://drive.google.com/drive/folders/15XRMGYeLo9RDvr0zmh1SlMUEHXx-BvuG",
        "grades": [
            {"id": "S1", "zh": "一年级", "en": "Standard 1"},
            {"id": "S2", "zh": "二年级", "en": "Standard 2"},
            {"id": "S3", "zh": "三年级", "en": "Standard 3"},
            {"id": "S4", "zh": "四年级", "en": "Standard 4"},
            {"id": "S5", "zh": "五年级", "en": "Standard 5"},
            {"id": "S6", "zh": "六年级", "en": "Standard 6"},
        ],
        "subjects": [
            {"id": "MM", "zh": "数学", "en": "Mathematics", "color": "#0d9488"},
            {"id": "BC", "zh": "华文", "en": "Bahasa Cina", "color": "#dc2626"},
            {"id": "SC", "zh": "科学", "en": "Science", "color": "#2563eb"},
            {"id": "BM", "zh": "国文", "en": "Bahasa Melayu", "color": "#d97706"},
            {"id": "ENG", "zh": "英文", "en": "English", "color": "#7c3aed"},
            {"id": "SEJ", "zh": "历史", "en": "Sejarah", "color": "#b45309"},
        ],
        "interactive": LIVE_INTERACTIVE,
        "sources": sources,
    }

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fp:
        fp.write("window.CWTC_CATALOG = ")
        json.dump(data, fp, ensure_ascii=False, indent=2)
        fp.write(";\n")

    # Separate clean student-only catalog (zero teacherHref, zero driveUrl, zero teacher sources)
    student_data = {
        "grades": data["grades"],
        "subjects": data["subjects"],
        "interactive": [
            {
                "id": it["id"],
                "grade": it["grade"],
                "volume": it["volume"],
                "subject": it["subject"],
                "title": it["title"],
                "subtitle": it["subtitle"],
                "pages": it["pages"],
                "questions": it["questions"],
                "format": it["format"],
                "href": it["href"],
                "quickJumps": it["quickJumps"],
                "featured": it["featured"],
            }
            for it in LIVE_INTERACTIVE
        ],
    }
    student_out = os.path.join(os.path.dirname(OUT_PATH), "student-catalog.js")
    with open(student_out, "w", encoding="utf-8") as fp:
        fp.write("window.CWTC_STUDENT_CATALOG = ")
        json.dump(student_data, fp, ensure_ascii=False, indent=2)
        fp.write(";\n")
    print(f"[CATALOG] Wrote {OUT_PATH} & {student_out}: {len(LIVE_INTERACTIVE)} live lessons, {len(sources)} S1-S6 core Drive sources.")


if __name__ == "__main__":
    main()
