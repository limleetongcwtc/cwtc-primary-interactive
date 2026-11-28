# -*- coding: utf-8 -*-
"""Compile all registered CWTC interactive workbooks into Student & Teacher Editions."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from workbook_engine import build_workbook_html

ROOT = "/home/antigravity/cwtc-primary-interactive/lessons"

WORKBOOKS = [
    # S2 MM V1 (Complete 5-unit Volume 1)
    ("data_s2_mm_v1_t1", "META", "PAGES", "verify", "s2", "s2-mm-v1-t1-whole-numbers-1000"),
    ("data_s2_mm_v1_t2_1", "META", "PAGES", "verify", "s2", "s2-mm-v1-t2-1-addition"),
    ("data_s2_mm_v1_t2_2", "META", "PAGES", "verify", "s2", "s2-mm-v1-t2-2-subtraction"),
    ("data_s2_mm_v1_t2_3", "META", "PAGES", "verify", "s2", "s2-mm-v1-t2-3-multiplication"),
    ("data_s2_mm_v1_t2_4", "META", "PAGES", "verify", "s2", "s2-mm-v1-t2-4-division"),
    # S4 MM V1 (Complete 2-unit Volume 1)
    ("data_s4_mm_v1_t1", "TOPIC_1_META", "PAGES_T1", "verify_t1", "s4", "s4-mm-v1-t1-whole-numbers"),
    ("data_s4_mm_v1_t2", "TOPIC_2_META", "PAGES_T2", "verify_t2", "s4", "s4-mm-v1-t2-fractions-decimals"),
]


def main():
    built = []
    for mod_name, meta_attr, pages_attr, verify_attr, grade_dir, slug in WORKBOOKS:
        try:
            mod = __import__(mod_name)
        except ImportError:
            print(f"[SKIP] {mod_name} not yet present")
            continue
        getattr(mod, verify_attr)()
        meta = getattr(mod, meta_attr)
        pages = getattr(mod, pages_attr)
        student_path = f"{ROOT}/{grade_dir}/{slug}.html"
        teacher_path = f"{ROOT}/teacher/{grade_dir}/{slug}-teacher.html"
        build_workbook_html(meta, pages, student_path, edition="student")
        build_workbook_html(
            meta, pages, teacher_path,
            edition="teacher",
            student_rel_from_teacher=f"../../{grade_dir}/{slug}.html",
        )
        q_cnt = sum(len(s["questions"]) for p in pages for s in p["sections"])
        built.append((meta["id"], len(pages), q_cnt))
    print(f"\n=== BUILD SUMMARY: {len(built)} workbooks ({len(built)*2} HTML files) ===")
    for wid, pcnt, qcnt in built:
        print(f"  - {wid}: {pcnt} pages, {qcnt} questions")


if __name__ == "__main__":
    main()
