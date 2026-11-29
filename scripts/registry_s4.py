# -*- coding: utf-8 -*-
"""Workbook registry for Standard 4 (S4) interactive workbooks."""

WORKBOOKS = [
    {
        "module": "data_s4_mm_v1_t1",
        "meta_attr": "TOPIC_1_META",
        "pages_attr": "PAGES_T1",
        "verify_attr": "verify_t1",
        "grade_dir": "s4",
        "subject": "MM",
        "slug": "s4-mm-v1-t1-whole-numbers",
        "featured": True,
        "quick_jumps": [
            {"label": "🧪 概念实验室", "hash": "#lab"},
            {"label": "M1 (p.1–6)", "hash": "#page=1"},
            {"label": "M2 (p.7–13)", "hash": "#page=7"},
            {"label": "M3 应用题 (p.14–15)", "hash": "#page=14"},
            {"label": "M4 试卷二 (p.16–19)", "hash": "#page=16"},
        ],
    },
    {
        "module": "data_s4_mm_v1_t2",
        "meta_attr": "TOPIC_2_META",
        "pages_attr": "PAGES_T2",
        "verify_attr": "verify_t2",
        "grade_dir": "s4",
        "subject": "MM",
        "slug": "s4-mm-v1-t2-fractions-decimals",
        "featured": True,
        "quick_jumps": [
            {"label": "🧪 概念实验室", "hash": "#lab"},
            {"label": "M1 分数与小数加 (p.16–21)", "hash": "#page=16"},
            {"label": "M2 乘除与百分比 (p.23–27)", "hash": "#page=23"},
            {"label": "M3 试卷二 (Q1–Q6)", "hash": "#page=28"},
        ],
    },
]
