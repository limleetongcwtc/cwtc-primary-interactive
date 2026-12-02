# -*- coding: utf-8 -*-
"""Workbook registry for Standard 2 Chinese (S2 BC) interactive workbooks."""


def _bc(module, slug, jumps):
    return {
        "module": module,
        "meta_attr": "META",
        "pages_attr": "PAGES",
        "verify_attr": "verify",
        "grade_dir": "s2",
        "subject": "BC",
        "slug": slug,
        "featured": False,
        "quick_jumps": [{"label": "概念实验室", "hash": "#lab"}]
        + [{"label": label, "hash": f"#page={n}"} for n, label in jumps],
    }


WORKBOOKS = [
    # --- Volume 1 (V1) ---
    _bc("data_s2_bc_v1_t1", "s2-bc-v1-t1-campus-life",
        [(1, "第 1 页 · 看图理解"), (9, "第 9 页 · 语法 1 笔画"), (12, "第 12 页 · 语法 2 偏旁部首"), (16, "第 16 页 · 阅读理解")]),
    _bc("data_s2_bc_v1_t2", "s2-bc-v1-t2-little-crow-warm-home",
        [(1, "第 1 页 · 小乌鸦，爱妈妈"), (4, "第 4 页 · 单元 3 温暖的家"), (7, "第 7 页 · 迷宫寻词")]),
    # --- Volume 2 (V2) ---
    _bc("data_s2_bc_v2_u5", "s2-bc-v2-u5-precious-friendship",
        [(1, "第 1 页 · 语法 5 多音多义字"), (3, "第 3 页 · 语法 6 名词"), (6, "第 6 页 · 语法 7 动词"), (13, "第 13 页 · 单元 5 同步练习")]),
]
