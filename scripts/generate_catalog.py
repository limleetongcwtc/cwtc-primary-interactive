# -*- coding: utf-8 -*-
"""Generate assets/curriculum-data.js & assets/student-catalog.js from S2-S6 Drive inventory + live lessons."""
from datetime import datetime, timezone
import importlib
import json
import os
from pathlib import Path
import re
import sys

SCRIPTS_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPTS_DIR.parent

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

INV_PATH = Path("/tmp/sjkc_inventory.json")
INV_BACKUP_PATH = SCRIPTS_DIR / "sjkc_inventory_backup.json"
OUT_PATH = PROJECT_ROOT / "assets" / "curriculum-data.js"

GRADE_ORDER = {"S2": 2, "S3": 3, "S4": 4, "S5": 5, "S6": 6}
VOL_ORDER = {"V1": 1, "V2": 2, "V3": 3, "V4": 4, "Sejarah": 5}
SUBJ_ORDER = {"MM": 1, "SC": 2, "BC": 3, "BM": 4, "ENG": 5, "SEJ": 6}


def discover_registry_entries():
    """Auto-discover WORKBOOKS entries from all scripts/registry_*.py in sorted order."""
    entries = []
    seen_modules = set()
    for reg_path in sorted(SCRIPTS_DIR.glob("registry_*.py")):
        reg_mod = importlib.import_module(reg_path.stem)
        for entry in getattr(reg_mod, "WORKBOOKS", []):
            mod_id = entry["module"]
            if mod_id in seen_modules:
                continue
            seen_modules.add(mod_id)
            entries.append(dict(entry))
    return entries


def build_live_list():
    raw_items = []
    registry_entries = discover_registry_entries()

    for seq_idx, entry in enumerate(registry_entries):
        mod_name = entry["module"]
        meta_attr = entry.get("meta_attr", "META")
        pages_attr = entry.get("pages_attr", "PAGES")
        grade_dir = entry["grade_dir"]
        slug = entry["slug"]
        featured = bool(entry.get("featured", False))
        qj = entry.get("quick_jumps") or []

        try:
            mod = importlib.import_module(mod_name)
        except ImportError:
            continue

        meta = getattr(mod, meta_attr)
        pages = getattr(mod, pages_attr)
        q_cnt = sum(len(s["questions"]) for p in pages for s in p["sections"])

        # Ensure quickJump page hashes exist in pages
        valid_pages = {p["page"] for p in pages}
        clean_qj = []
        for q in qj:
            if q["hash"].startswith("#page="):
                pnum = int(q["hash"].split("=")[1])
                if pnum not in valid_pages:
                    pnum = pages[0]["page"]
                clean_qj.append({"label": q["label"], "hash": f"#page={pnum}"})
            else:
                clean_qj.append(q)

        href = f"lessons/{grade_dir}/{slug}.html"
        thref = f"lessons/teacher/{grade_dir}/{slug}-teacher.html"
        raw_items.append((
            seq_idx,
            {
                "id": meta["id"],
                "grade": meta["grade"],
                "volume": meta["volume"],
                "subject": meta["subject"],
                "title": meta["title_zh"],
                "subtitle": meta["subtitle"],
                "pages": len(pages),
                "questions": q_cnt,
                "format": "Hybrid（概念实验室 + 逐页全题）",
                "href": href,
                "teacherHref": thref,
                "driveUrl": meta["drive_source_url"],
                "quickJumps": clean_qj,
                "featured": featured,
            },
        ))

    # Preserve standalone legacy benchmark HTMLs
    standalone_items = [
        {
            "id": "s2-mm-c7-space",
            "grade": "S2",
            "volume": "V4",
            "subject": "MM",
            "title": "单元 7：空间互动探索乐园（3D 立体 + 2D 平面）",
            "subtitle": "3D 立体旋转实验室 · X-Ray 透视模式 · 2D 平面实验室 · 互动闯关",
            "pages": 1,
            "questions": 12,
            "format": "3D 概念探索 + 闯关",
            "href": "lessons/s2/s2-mm-c7-space-geometry.html",
            "teacherHref": "lessons/s2/s2-mm-c7-space-geometry.html",
            "driveUrl": "https://drive.google.com/file/d/1vF3Nkikdb-mF-G9Ldr_oBSjqMtFB-kJt/view",
            "quickJumps": [],
            "featured": False,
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
    ]
    base_offset = len(raw_items)
    for idx, st_item in enumerate(standalone_items):
        raw_items.append((base_offset + idx, st_item))

    # Deterministic ordering: Grade -> Volume -> Subject -> Unit (preserving registry order within group)
    raw_items.sort(
        key=lambda pair: (
            GRADE_ORDER.get(pair[1]["grade"], 99),
            VOL_ORDER.get(pair[1]["volume"], 99),
            SUBJ_ORDER.get(pair[1]["subject"], 99),
            pair[0],
        )
    )
    return [item for _, item in raw_items]


def detect_subject(fname, vname):
    u = (fname + " " + vname).upper()
    if "SEJARAH" in u or "SEJ" in u or "历史" in fname:
        return "SEJ"
    if re.search(r"\bBC\b|华文|华语|听写|语法|课课精通", u):
        return "BC"
    if re.search(r"\bBM\b|TATABAHASA|PENULISAN|PEMAHAMAN|KARANGAN|BAHASA MELAYU|UASA.*BM|LATIHAN TOPIKAL", u):
        return "BM"
    if re.search(r"\bENG\b|ENGLISH|\bBI\b|GRAMMAR|PHONICS|WRITING|READING|CAMBRIDGE|CONJUNCTION", u):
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


def load_inventory():
    path = INV_PATH if INV_PATH.is_file() else INV_BACKUP_PATH
    with open(path, encoding="utf-8") as fp:
        return json.load(fp), path


def main():
    live_items = build_live_list()
    inv, inv_used = load_inventory()
    sources = []
    # Skip S1 per user request — focus on S2 through S6
    for grade in ["S2", "S3", "S4", "S5", "S6"]:
        vols = inv.get(grade, {})
        for vname, vdata in sorted(vols.items()):
            vol_norm = normalize_volume(vname)
            for f in vdata.get("files", []):
                name = f["name"].strip()
                nl = name.lower()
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
        "generatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "driveRootUrl": "https://drive.google.com/drive/folders/15XRMGYeLo9RDvr0zmh1SlMUEHXx-BvuG",
        "grades": [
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
        "interactive": live_items,
        "sources": sources,
    }

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fp:
        fp.write("window.CWTC_CATALOG = ")
        json.dump(data, fp, ensure_ascii=False, indent=2)
        fp.write(";\n")

    student_data = {
        "grades": data["grades"],
        "subjects": data["subjects"],
        "interactive": [
            {k: it[k] for k in ["id", "grade", "volume", "subject", "title", "subtitle", "pages", "questions", "format", "href", "quickJumps", "featured"]}
            for it in live_items
        ],
    }
    student_out = OUT_PATH.parent / "student-catalog.js"
    with open(student_out, "w", encoding="utf-8") as fp:
        fp.write("window.CWTC_STUDENT_CATALOG = ")
        json.dump(student_data, fp, ensure_ascii=False, indent=2)
        fp.write(";\n")
    print(f"[CATALOG] Wrote {OUT_PATH} & {student_out} (inv={inv_used}): {len(live_items)} live lessons, {len(sources)} S2-S6 core Drive sources.")


if __name__ == "__main__":
    main()
