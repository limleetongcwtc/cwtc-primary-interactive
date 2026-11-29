# -*- coding: utf-8 -*-
"""Compile registered CWTC interactive workbooks into Student & Teacher Editions.

Auto-discovers all ``scripts/registry_*.py`` modules in sorted deterministic order.
Supports optional CLI filters:
  python3 scripts/build_all.py
  python3 scripts/build_all.py --subject MM
  python3 scripts/build_all.py --module data_s2_mm_v1_t1
"""
import argparse
import importlib
import os
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPTS_DIR.parent
LESSONS_ROOT = PROJECT_ROOT / "lessons"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from workbook_engine import build_workbook_html


def discover_workbooks():
    """Auto-discover WORKBOOKS entries from all scripts/registry_*.py in sorted order."""
    entries = []
    seen_modules = set()
    for reg_path in sorted(SCRIPTS_DIR.glob("registry_*.py")):
        mod_name = reg_path.stem
        reg_mod = importlib.import_module(mod_name)
        for entry in getattr(reg_mod, "WORKBOOKS", []):
            mod_id = entry["module"]
            if mod_id in seen_modules:
                continue
            seen_modules.add(mod_id)
            entries.append(dict(entry))
    return entries


def build_workbooks(subject_filter=None, module_filter=None):
    all_entries = discover_workbooks()
    subj_norm = subject_filter.strip().upper() if subject_filter else None
    mod_norm = module_filter.strip() if module_filter else None

    selected = []
    for entry in all_entries:
        if subj_norm and str(entry.get("subject", "")).upper() != subj_norm:
            continue
        if mod_norm and entry.get("module") != mod_norm:
            continue
        selected.append(entry)

    built = []
    for entry in selected:
        mod_name = entry["module"]
        meta_attr = entry.get("meta_attr", "META")
        pages_attr = entry.get("pages_attr", "PAGES")
        verify_attr = entry.get("verify_attr", "verify")
        grade_dir = entry["grade_dir"]
        slug = entry["slug"]

        try:
            mod = importlib.import_module(mod_name)
        except ImportError:
            print(f"[SKIP] {mod_name} not yet present")
            continue

        if verify_attr:
            verify_fn = getattr(mod, verify_attr, None)
            if callable(verify_fn):
                verify_fn()

        meta = getattr(mod, meta_attr)
        pages = getattr(mod, pages_attr)

        student_path = LESSONS_ROOT / grade_dir / f"{slug}.html"
        teacher_path = LESSONS_ROOT / "teacher" / grade_dir / f"{slug}-teacher.html"
        student_path.parent.mkdir(parents=True, exist_ok=True)
        teacher_path.parent.mkdir(parents=True, exist_ok=True)

        build_workbook_html(meta, pages, str(student_path), edition="student")
        build_workbook_html(
            meta,
            pages,
            str(teacher_path),
            edition="teacher",
            student_rel_from_teacher=f"../../{grade_dir}/{slug}.html",
        )
        q_cnt = sum(len(s["questions"]) for p in pages for s in p["sections"])
        built.append((meta["id"], len(pages), q_cnt))

    print(f"\n=== BUILD SUMMARY: {len(built)} workbooks ({len(built) * 2} HTML files) ===")
    for wid, pcnt, qcnt in built:
        print(f"  - {wid}: {pcnt} pages, {qcnt} questions")
    return built


def main():
    parser = argparse.ArgumentParser(
        description="Compile registered CWTC interactive workbooks (Student + Teacher Editions)."
    )
    parser.add_argument(
        "--subject",
        help="Build only workbooks matching canonical subject ID (case-insensitive, e.g. MM, SC, BC, BM, ENG).",
    )
    parser.add_argument(
        "--module",
        help="Build only a single workbook module (e.g. data_s2_mm_v1_t1).",
    )
    args = parser.parse_args()
    build_workbooks(subject_filter=args.subject, module_filter=args.module)


if __name__ == "__main__":
    main()
