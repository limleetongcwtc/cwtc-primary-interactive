# -*- coding: utf-8 -*-
"""Workbook registry for Standard 2 Mathematics Volume 3 (S2 MM V3: T5 Time & T6 Measurement)."""

WORKBOOKS = [
    {
        "module": "data_s2_mm_v3_t5",
        "meta_attr": "META",
        "pages_attr": "PAGES",
        "verify_attr": "verify",
        "grade_dir": "s2",
        "subject": "MM",
        "slug": "s2-mm-v3-t5-time",
        "featured": True,
        "quick_jumps": [
            {"label": "🧪 互动时钟实验室", "hash": "#lab"},
            {"label": "M1 测验 9 (p.1–5)", "hash": "#page=1"},
            {"label": "M2 第 9 课强化 (p.6–8)", "hash": "#page=6"},
        ],
    },
    {
        "module": "data_s2_mm_v3_t6",
        "meta_attr": "META",
        "pages_attr": "PAGES",
        "verify_attr": "verify",
        "grade_dir": "s2",
        "subject": "MM",
        "slug": "s2-mm-v3-t6-measurement",
        "featured": True,
        "quick_jumps": [
            {"label": "🧪 度量衡实验室", "hash": "#lab"},
            {"label": "6.1 长度 (p.1–7)", "hash": "#page=1"},
            {"label": "6.2 质量 (p.8–14)", "hash": "#page=8"},
            {"label": "6.3 液体的体积 (p.15–21)", "hash": "#page=15"},
        ],
    },
]
