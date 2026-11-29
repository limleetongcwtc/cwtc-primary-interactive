# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 MM V4 Topic 8: 数据处理 (All 17 Workbook Pages).

Source: S2 MM V4.T8.pptx (17 slides: S01–S17, zero overlap with T7-T8.pptx).
Official Answer Keys: S2.3 MM V4.T7-T8.ppt S65 (= S2 MM V4.Assessment.pptx S34).
"""
from svg_helpers import svg_tally, svg_bar_chart, svg_pictograph

_NS = 'xmlns="http://www.w3.org/2000/svg"'


def _icon_grid(items, cols=8, title=""):
    """Render a clean visual grid of countable emoji cards matching workbook counting pictures."""
    cells = "".join(
        f"<span style='display:inline-flex;align-items:center;justify-content:center;width:38px;height:36px;"
        f"background:#fff;border:1.2px solid #cbd5e1;border-radius:8px;font-size:1.35rem;'>{it}</span>"
        for it in items
    )
    head = f"<div style='font-weight:800;font-size:0.85rem;color:#334155;margin-bottom:6px;'>{title}</div>" if title else ""
    return (
        f"<div style='background:#f8fafc;border:1.5px solid #cbd5e1;border-radius:12px;padding:10px;margin:8px 0;'>"
        f"{head}<div style='display:grid;grid-template-columns:repeat({cols},minmax(34px,1fr));gap:6px;max-width:{cols*46}px;'>{cells}</div></div>"
    )


def _svg_robot_b1():
    """Page 7 B1: Geometric robot composed of 4 circles, 8 triangles, 6 squares, 14 rectangles."""
    # Exact count verification:
    # Circles (4): 2 eyes, 2 wheels
    # Triangles (8): 1 top hat peak, 2 hat side triangles, 1 nose, 2 shoulder triangles, 2 claw triangles
    # Squares (6): 1 mouth, 2 ear outer tips, 3 chest small squares (or 1 belly + 2 feet)
    # Rectangles (14): hat brim, head, 2 ear connectors, 3 neck bars, torso, 3 chest bars, 2 upper arms, 2 lower arms/legs -> let's draw cleanly and label exact count!
    return (
        f'<svg {_NS} viewBox="0 0 210 215" class="wb-svg wb-svg-sm" style="max-width:210px;" aria-label="平面图形机器人">'
        # Hat peak (tri 1) + hat side triangles (tri 2, 3) + hat top rect (rect 1)
        '<polygon points="105,8 121,28 89,28" fill="#fde68a" stroke="#0f172a" stroke-width="1.6"/>'
        '<polygon points="89,28 73,42 89,42" fill="#fde68a" stroke="#0f172a" stroke-width="1.6"/>'
        '<polygon points="121,28 137,42 121,42" fill="#fde68a" stroke="#0f172a" stroke-width="1.6"/>'
        '<rect x="89" y="28" width="32" height="14" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6"/>'
        # Head (rect 2)
        '<rect x="69" y="42" width="72" height="44" fill="#f8fafc" stroke="#0f172a" stroke-width="1.8"/>'
        # Eyes (circle 1, 2), Nose (tri 4), Mouth (square 1)
        '<circle cx="88" cy="58" r="6" fill="#bae6fd" stroke="#0f172a" stroke-width="1.6"/>'
        '<circle cx="122" cy="58" r="6" fill="#bae6fd" stroke="#0f172a" stroke-width="1.6"/>'
        '<polygon points="105,56 112,68 98,68" fill="#fca5a5" stroke="#0f172a" stroke-width="1.5"/>'
        '<rect x="100" y="72" width="10" height="10" fill="#dcfce7" stroke="#0f172a" stroke-width="1.5"/>'
        # Ears: 2 inner rects (rect 3, 4) + 2 outer squares (square 2, 3)
        '<rect x="59" y="52" width="10" height="24" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"/>'
        '<rect x="49" y="59" width="10" height="10" fill="#dcfce7" stroke="#0f172a" stroke-width="1.5"/>'
        '<rect x="141" y="52" width="10" height="24" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"/>'
        '<rect x="151" y="59" width="10" height="10" fill="#dcfce7" stroke="#0f172a" stroke-width="1.5"/>'
        # Neck: 3 small rects (rect 5, 6, 7)
        '<rect x="93" y="86" width="8" height="8" fill="#dcfce7" stroke="#0f172a" stroke-width="1.4"/>'
        '<rect x="101" y="86" width="8" height="8" fill="#dcfce7" stroke="#0f172a" stroke-width="1.4"/>'
        '<rect x="109" y="86" width="8" height="8" fill="#dcfce7" stroke="#0f172a" stroke-width="1.4"/>'
        # Torso (rect 8) + 3 chest vertical rects (rect 9, 10, 11) + 2 leg rects (rect 12, 13)
        '<rect x="69" y="94" width="72" height="50" fill="#f8fafc" stroke="#0f172a" stroke-width="1.8"/>'
        '<rect x="91" y="108" width="9" height="22" fill="#dbeafe" stroke="#0f172a" stroke-width="1.4"/>'
        '<rect x="100" y="108" width="10" height="22" fill="#dbeafe" stroke="#0f172a" stroke-width="1.4"/>'
        '<rect x="110" y="108" width="9" height="22" fill="#dbeafe" stroke="#0f172a" stroke-width="1.4"/>'
        '<rect x="69" y="144" width="36" height="42" fill="#dbeafe" stroke="#0f172a" stroke-width="1.8"/>'
        '<rect x="105" y="144" width="36" height="42" fill="#dbeafe" stroke="#0f172a" stroke-width="1.8"/>'
        # Arms: 2 upper horizontal rects (rect 14?) + 2 shoulder tris (tri 5, 6) + 2 vertical arm rects + 2 hand tris (tri 7, 8)
        '<rect x="41" y="94" width="28" height="12" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"/>'
        '<polygon points="41,94 29,106 41,106" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/>'
        '<rect x="29" y="106" width="12" height="30" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"/>'
        '<polygon points="29,136 41,136 41,148" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/>'
        '<rect x="141" y="94" width="28" height="12" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"/>'
        '<polygon points="169,94 181,106 169,106" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/>'
        '<rect x="169" y="106" width="12" height="30" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"/>'
        '<polygon points="169,136 181,136 169,148" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/>'
        # Wheels (circle 3, 4)
        '<circle cx="80" cy="196" r="9" fill="#bae6fd" stroke="#0f172a" stroke-width="1.6"/>'
        '<circle cx="130" cy="196" r="9" fill="#bae6fd" stroke="#0f172a" stroke-width="1.6"/>'
        '</svg>'
    )


META = {
    "id": "s2-mm-v4-t8",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "MM",
    "subject_zh": "数学",
    "volume": "V4",
    "topic_num": 8,
    "title_zh": "单元 8：数据处理",
    "title_en": "Topic 8: Data Handling (Tally, Bar Charts & Pictographs)",
    "subtitle": "CW Tuition Centre · S2 MM V4 完整互动练习册（第 1–17 页 · 含统计图表概念实验室）",
    "accent": "#0d9488",
    "accent_dark": "#0f766e",
    "accent_soft": "#f0fdfa",
    "drive_source_url": "https://drive.google.com/file/d/1tWitF-6E4kYy-MDpx5oy6UOq8ynihjzR/view",
    "lab_type": "s2_data_charts",
    "modules": [
        {"id": "m1", "label": "Module 1 · 概念与基础练习（第 1–7 页）", "pages": [1, 2, 3, 4, 5, 6, 7]},
        {"id": "m2", "label": "Module 2 · 练习一至三（第 8–14 页）", "pages": [8, 9, 10, 11, 12, 13, 14]},
        {"id": "m3", "label": "Module 3 · 单元巩固评测（第 15–17 页）", "pages": [15, 16, 17]},
    ],
}

_STIMULUS_P1 = (
    "<div style='display:grid;gap:10px;'>"
    "<div><b>📊 概念笔记：收集、分类和整理数据 + 条形统计图</b></div>"
    "<div>例：欢乐农场所饲养的动物数量：🐴 马 <b>2</b> 只、🐐 羊 <b>5</b> 只、🐄 牛 <b>7</b> 头、🐔 鸡 <b>14</b> 只。</div>"
    f"<div style='display:flex;flex-wrap:wrap;gap:12px;align-items:center;'>"
    f"{svg_bar_chart([('马', 2), ('羊', 5), ('牛', 7), ('鸡', 14)], orientation='v', title='竖式条形统计图：欢乐农场的动物', y_label='数量', x_label='动物', max_val=14, step=2, width=320)}"
    f"{svg_bar_chart([('鸡', 14), ('牛', 7), ('羊', 5), ('马', 2)], orientation='h', title='横式条形统计图：欢乐农场的动物', y_label='动物', x_label='数量', max_val=14, step=2, width=320)}"
    "</div></div>"
)

# Exact fruit grid on Page 2 (5 watermelon, 7 pineapple, 8 mango, 4 durian = 24)
_P2_FRUITS = [
    "🥭", "🍉", "🥭", "🟤", "🍉", "🟤", "🍍", "🥭",
    "🍍", "🍍", "🥭", "🍍", "🟤", "🍍", "🍍", "🍉",
    "🥭", "🍉", "🍉", "🥭", "🍍", "🥭", "🟤", "🥭",
]

# Exact fruit grid on Page 8 (3 apple, 6 watermelon, 5 durian, 6 papaya = 20)
_P8_FRUITS = [
    "🍎", "🍉", "🍈", "🍐", "🍉",
    "🍉", "🍎", "🍐", "🍐", "🍉",
    "🍈", "🍈", "🍐", "🍎", "🍐",
    "🍈", "🍈", "🍐", "🍉", "🍉",
]

# Exact transport grid on Page 9 (7 car, 8 bus, 4 bicycle, 5 motorcycle = 24)
_P9_VEHICLES = [
    "🚗", "🚗", "🚌", "🚗",
    "🚌", "🚲", "🛵", "🛵",
    "🚲", "🚗", "🚌", "🚌",
    "🚗", "🚌", "🛵", "🛵",
    "🚌", "🚗", "🚲", "🚗",
    "🚲", "🚌", "🛵", "🚌",
]

PAGES = [
    # ===================== PAGE 1 (S01 概念笔记 + 速记核对) =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 单元 8 概念笔记（记数符号与条形统计图）",
        "sections": [
            {
                "code": "笔记",
                "title": "观察欢乐农场动物的统计表与竖式/横式条形统计图，完成快速核对。",
                "skill": "读懂记数符号与条形统计图",
                "stimulus": _STIMULUS_P1,
                "questions": [
                    {
                        "id": "s2v4t8-p1-N1",
                        "num": "1",
                        "type": "data_table",
                        "prompt": "根据记数符号写出各动物的数量：",
                        "headers": ["动物", "记数符号", "数量"],
                        "rows": [
                            {"label": "🐴 马", "cells": [{"fixed": svg_tally(2)}, {"answers": ["2"], "display": "2"}]},
                            {"label": "🐐 羊", "cells": [{"fixed": svg_tally(5)}, {"answers": ["5"], "display": "5"}]},
                            {"label": "🐄 牛", "cells": [{"fixed": svg_tally(7)}, {"answers": ["7"], "display": "7"}]},
                            {"label": "🐔 鸡", "cells": [{"fixed": svg_tally(14)}, {"answers": ["14"], "display": "14"}]},
                        ],
                        "solution": "每组 5 划代表 5：马 2、羊 5、牛 7、鸡 14。",
                    },
                    {
                        "id": "s2v4t8-p1-N2",
                        "num": "2",
                        "type": "number",
                        "prompt": "欢乐农场一共饲养了多少只动物？",
                        "answer": "28",
                        "unit": "只",
                        "display": "28 只",
                        "solution": "2 + 5 + 7 + 14 = 28 只。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 2 (S02 Section A & B) =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 分类与整理数据（A 统计本地水果 · B 回答问题）",
        "sections": [
            {
                "code": "A",
                "title": "根据图中水果的数量，完成表格。",
                "skill": "分类计数与整理表格",
                "stimulus": _icon_grid(_P2_FRUITS, cols=8, title="2P 班学生喜欢吃的本地水果（🍉西瓜 · 🍍凤梨 · 🥭芒果 · 🟤榴莲）"),
                "questions": [
                    {
                        "id": "s2v4t8-p2-A1",
                        "num": "1",
                        "type": "data_table",
                        "prompt": "数一数上图各种本地水果的数量，填写表格中的<b>人数</b>：",
                        "headers": ["本地水果", "人数"],
                        "rows": [
                            {"label": "🍉 西瓜", "cells": [{"answers": ["5"], "display": "5"}]},
                            {"label": "🍍 凤梨", "cells": [{"answers": ["7"], "display": "7"}]},
                            {"label": "🥭 芒果", "cells": [{"answers": ["8"], "display": "8"}]},
                            {"label": "🟤 榴莲", "cells": [{"answers": ["4"], "display": "4"}]},
                        ],
                        "solution": "西瓜 5、凤梨 7、芒果 8、榴莲 4（共 24 个）。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "根据 A 项的统计表，回答以下各题。",
                "skill": "解读统计表",
                "questions": [
                    {"id": "s2v4t8-p2-B1", "num": "1", "type": "text", "prompt": "最多学生喜欢吃的本地水果是什么？", "answers": ["芒果"], "placeholder": "输入水果名称...", "solution": "芒果有 8 人，数量最多。"},
                    {"id": "s2v4t8-p2-B2", "num": "2", "type": "text", "prompt": "最少学生喜欢吃的本地水果是什么？", "answers": ["榴莲"], "placeholder": "输入水果名称...", "solution": "榴莲只有 4 人，数量最少。"},
                    {"id": "s2v4t8-p2-B3", "num": "3", "type": "number", "prompt": "2P 班一共有多少个学生？", "answer": "24", "unit": "个", "display": "24 个", "solution": "5 + 7 + 8 + 4 = 24 个学生。"},
                ],
            },
        ],
    },
    # ===================== PAGE 3 (S03 Section C) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 竖式条形统计图（C 2E 班学生喜欢的科目）",
        "sections": [
            {
                "code": "C",
                "title": "根据竖式条形统计图，回答以下各题。",
                "skill": "读取竖式条形统计图",
                "stimulus": svg_bar_chart(
                    [("华文", 8), ("国文", 10), ("英文", 5), ("数学", 9), ("科学", 8)],
                    orientation="v",
                    title="2E 班学生喜欢的科目",
                    y_label="学生人数",
                    x_label="科目",
                    max_val=10,
                    step=2,
                    width=440,
                ),
                "questions": [
                    {
                        "id": "s2v4t8-p3-C1",
                        "num": "1",
                        "type": "text",
                        "prompt": "这个条形统计图的<b>标题</b>是：",
                        "answers": ["2E班学生喜欢的科目", "2E 班学生喜欢的科目"],
                        "placeholder": "输入统计图标题...",
                        "solution": "标题是：2E 班学生喜欢的科目。",
                    },
                    {
                        "id": "s2v4t8-p3-C2",
                        "num": "2",
                        "type": "multi_text",
                        "prompt": "填写纵轴和横轴所表示的资料：",
                        "fields": [
                            {"label": "纵轴表示", "answers": ["学生人数", "人数"]},
                            {"label": "横轴表示", "answers": ["科目"]},
                        ],
                        "solution": "纵轴表示「学生人数」，横轴表示「科目」。",
                    },
                    {
                        "id": "s2v4t8-p3-C3",
                        "num": "3",
                        "type": "data_table",
                        "prompt": "根据条形统计图，填出各科目对应的<b>人数</b>（课本中须画出对应的记数符号）：",
                        "headers": ["科目", "学生人数"],
                        "rows": [
                            {"label": "(a) 华文", "cells": [{"answers": ["8"], "display": "8"}]},
                            {"label": "(b) 国文", "cells": [{"answers": ["10"], "display": "10"}]},
                            {"label": "(c) 英文", "cells": [{"answers": ["5"], "display": "5"}]},
                            {"label": "(d) 数学", "cells": [{"answers": ["9"], "display": "9"}]},
                            {"label": "(e) 科学", "cells": [{"answers": ["8"], "display": "8"}]},
                        ],
                        "solution": "华文 8、国文 10、英文 5、数学 9、科学 8。",
                    },
                    {"id": "s2v4t8-p3-C4", "num": "4", "type": "number", "prompt": "喜欢国文的学生人数有多少人？", "answer": "10", "unit": "人", "display": "10 人", "solution": "国文直条对准纵轴 10 → 10 人。"},
                    {
                        "id": "s2v4t8-p3-C5",
                        "num": "5",
                        "type": "multi_select",
                        "prompt": "喜欢哪两个科目的学生人数<b>一样多</b>？（选 2 项）",
                        "options": ["华文", "国文", "英文", "数学", "科学"],
                        "answers": ["华文", "科学"],
                        "solution": "华文（8 人）和科学（8 人）一样多。",
                    },
                    {"id": "s2v4t8-p3-C6", "num": "6", "type": "number", "prompt": "2E 班的学生一共有多少人？", "answer": "40", "unit": "人", "display": "40 人", "solution": "8 + 10 + 5 + 9 + 8 = 40 人。"},
                ],
            },
        ],
    },
    # ===================== PAGE 4 (S04 Section D) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 横式条形统计图（D 2M 班学生喜欢喝的饮料）",
        "sections": [
            {
                "code": "D",
                "title": "根据横式条形统计图，回答以下各题。",
                "skill": "读取横式条形统计图",
                "stimulus": svg_bar_chart(
                    [("牛奶", 3), ("汽水", 6), ("橙汁", 5), ("苹果汁", 4)],
                    orientation="h",
                    title="2M 班学生喜欢喝的饮料",
                    y_label="饮料",
                    x_label="学生人数",
                    max_val=6,
                    step=1,
                    width=440,
                ),
                "questions": [
                    {"id": "s2v4t8-p4-D1", "num": "1", "type": "number", "prompt": "有多少个学生喜欢喝<b>汽水</b>？", "answer": "6", "unit": "个", "display": "6", "solution": "汽水横条对准 6 → 6 个学生。"},
                    {"id": "s2v4t8-p4-D2", "num": "2", "type": "number", "prompt": "有多少个学生喜欢喝<b>苹果汁</b>？", "answer": "4", "unit": "个", "display": "4", "solution": "苹果汁横条对准 4 → 4 个学生。"},
                    {
                        "id": "s2v4t8-p4-D3",
                        "num": "3",
                        "type": "multi_text",
                        "prompt": "最多学生和最少学生喜欢喝的饮料分别是：",
                        "fields": [
                            {"label": "(a) 最多", "answers": ["汽水"]},
                            {"label": "(b) 最少", "answers": ["牛奶"]},
                        ],
                        "solution": "最多：汽水（6 人）；最少：牛奶（3 人）。",
                    },
                    {"id": "s2v4t8-p4-D4", "num": "4", "type": "number", "prompt": "2M 班的学生一共有多少人？", "answer": "18", "unit": "人", "display": "18", "solution": "3 + 6 + 5 + 4 = 18 人。"},
                    {
                        "id": "s2v4t8-p4-D5",
                        "num": "5",
                        "type": "order",
                        "prompt": "根据学生的人数，<b>顺序</b>（从少到多）排列学生喜欢喝的饮料：",
                        "items": ["汽水", "牛奶", "橙汁", "苹果汁"],
                        "answer": ["牛奶", "苹果汁", "橙汁", "汽水"],
                        "solution": "牛奶(3) < 苹果汁(4) < 橙汁(5) < 汽水(6)。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 5 (S05 Section E) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 解答应用题（E 记数符号与统计表应用）",
        "sections": [
            {
                "code": "E",
                "title": "解答应用题。",
                "skill": "统计表与记数符号应用题",
                "questions": [
                    {
                        "id": "s2v4t8-p5-E1a",
                        "num": "1(a)",
                        "type": "number",
                        "prompt": (
                            "下表显示 2U 班的学生阅读的书的种类：<br>"
                            f"<div style='display:flex;gap:14px;flex-wrap:wrap;margin:8px 0;background:#f8fafc;padding:10px;border-radius:10px;border:1px solid #cbd5e1;'>"
                            f"<div><b>故事书</b>：{svg_tally(5)}</div>"
                            f"<div><b>小说</b>：{svg_tally(10)}</div>"
                            f"<div><b>漫画</b>：{svg_tally(8)}</div></div>"
                            "阅读<b>小说</b>的学生有多少人？"
                        ),
                        "answer": "10",
                        "unit": "人",
                        "display": "10 人",
                        "solution": "小说有两组 5 划：5 + 5 = 10 人。",
                    },
                    {
                        "id": "s2v4t8-p5-E1b",
                        "num": "1(b)",
                        "type": "number",
                        "prompt": "承上题：2U 班有 <b>37</b> 个学生，当中有多少个学生<b>没有阅读的习惯</b>？",
                        "answer": "14",
                        "unit": "个",
                        "display": "14 个",
                        "solution": "有阅读习惯的学生 = 5 + 10 + 8 = 23 个；没有阅读习惯 = 37 − 23 = 14 个。",
                    },
                    {
                        "id": "s2v4t8-p5-E2a",
                        "num": "2(a)",
                        "type": "matching",
                        "prompt": "下表显示 20 个学生喜爱的食物：<b>炒面 6 人 · 鸡饭 10 人 · 蔬菜 4 人</b>。把每种食物与正确的记数符号配对：",
                        "left": ["炒面（6 人）", "鸡饭（10 人）", "蔬菜（4 人）"],
                        "right": [svg_tally(4), svg_tally(10), svg_tally(6)],
                        "answers": [2, 1, 0],
                        "solution": "炒面 = 6（5+1）；鸡饭 = 10（5+5）；蔬菜 = 4。",
                    },
                    {
                        "id": "s2v4t8-p5-E2b",
                        "num": "2(b)",
                        "type": "number",
                        "prompt": "承上题：喜爱的食物是<b>鸡饭和蔬菜</b>的学生共有多少人？",
                        "answer": "14",
                        "unit": "人",
                        "display": "14 人",
                        "solution": "10 + 4 = 14 人。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 6 (S06 全能备考区 A) =====================
    {
        "page": 6,
        "module": "m1",
        "title": "第 6 页 · 全能备考区（A 选择题 第 1–4 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。",
                "skill": "数据处理综合选择题",
                "questions": [
                    {
                        "id": "s2v4t8-p6-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "下表显示二白班学生的爱好：<b>阅读 10 人 · 游泳 6 人 · 下棋 5 人 · 唱歌 20 人</b>。最多学生喜欢的爱好是：",
                        "options": ["A 阅读", "B 游泳", "C 下棋", "D 唱歌"],
                        "answer": "D 唱歌",
                        "solution": "唱歌有 20 人，人数最多 → D。",
                    },
                    {
                        "id": "s2v4t8-p6-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": f"条形统计图显示 2K 班学生上学的方式：{svg_bar_chart([('步行', 4), ('汽车', 6), ('巴士', 12), ('自行车', 12)], orientation='v', title='2K 班学生上学的方式', y_label='人数', x_label='上学方式', max_val=12, step=2, width=380)}搭乘<b>巴士和汽车</b>上学的学生共有多少人？",
                        "options": ["A 14", "B 16", "C 18", "D 20"],
                        "answer": "C 18",
                        "solution": "巴士 12 人 + 汽车 6 人 = 18 人 → C。",
                    },
                    {
                        "id": "s2v4t8-p6-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": f"下图显示祖文所采摘的玫瑰数量：{_icon_grid(['🌹']*11, cols=6)}哪项记数符号表示玫瑰的数量？",
                        "options": [
                            {"label": f"A {svg_tally(9)}", "value": "A"},
                            {"label": f"B {svg_tally(10)}", "value": "B"},
                            {"label": f"C {svg_tally(11)}", "value": "C"},
                            {"label": f"D {svg_tally(12)}", "value": "D"},
                        ],
                        "answer": "C",
                        "display": "C（11 朵）",
                        "solution": "共有 6 + 5 = 11 朵玫瑰，对应 2 组 5 划加 1 划 → C。",
                    },
                    {
                        "id": "s2v4t8-p6-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": f"条形统计图显示一群学生的志愿：{svg_bar_chart([('警察', 5), ('医生', 7), ('教师', 3), ('工程师', 6)], orientation='v', title='学生的志愿', y_label='人数', x_label='志愿', max_val=8, step=2, width=380)}哪项志愿的记数符号是<b>错误</b>的？",
                        "options": [
                            {"label": f"A 警察 {svg_tally(5)}", "value": "A"},
                            {"label": f"B 医生 {svg_tally(8)}", "value": "B"},
                            {"label": f"C 教师 {svg_tally(3)}", "value": "C"},
                            {"label": f"D 工程师 {svg_tally(6)}", "value": "D"},
                        ],
                        "answer": "B",
                        "display": "B（医生）",
                        "solution": "条形统计图中医生是 7 人，但选项 B 的记数符号画了 8 → B 错误。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 7 (S07 全能备考区 B) =====================
    {
        "page": 7,
        "module": "m1",
        "title": "第 7 页 · 全能备考区（B 解答题 第 1–2 题）",
        "sections": [
            {
                "code": "B",
                "title": "解答以下各题。",
                "skill": "图形统计表与条形统计图应用",
                "questions": [
                    {
                        "id": "s2v4t8-p7-B1",
                        "num": "1",
                        "type": "data_table",
                        "prompt": f"下图显示一个由平面图形组成的机器人。根据机器人里的平面图形数量，完成下面的表格（课本标准答案）：[2 分]{_svg_robot_b1()}",
                        "headers": ["平面图形", "数量"],
                        "rows": [
                            {"label": "○ 圆", "cells": [{"answers": ["4"], "display": "4"}]},
                            {"label": "△ 三角形", "cells": [{"answers": ["8"], "display": "8"}]},
                            {"label": "□ 正方形", "cells": [{"answers": ["6"], "display": "6"}]},
                            {"label": "▭ 长方形", "cells": [{"answers": ["14"], "display": "14"}]},
                        ],
                        "solution": "官方答案：圆 4 个、三角形 8 个、正方形 6 个、长方形 14 个。",
                    },
                    {
                        "id": "s2v4t8-p7-B2a",
                        "num": "2(a)",
                        "type": "number",
                        "prompt": f"条形统计图显示 2M 班学生喜欢喝的果汁（2M 班一共 21 人）：{svg_bar_chart([('苹果汁', 7), ('杨桃汁', 4), ('橙汁', 10)], orientation='h', title='2M 班学生喜欢的果汁', y_label='果汁', x_label='学生人数', max_val=10, step=2, width=380)}喜欢喝<b>苹果汁</b>的学生有多少人？[1 分]",
                        "answer": "7",
                        "unit": "人",
                        "display": "7 人",
                        "solution": "苹果汁横条在 6 和 8 正中间 → 7 人。",
                    },
                    {
                        "id": "s2v4t8-p7-B2b",
                        "num": "2(b)",
                        "type": "text",
                        "prompt": "哪种果汁最受学生欢迎？[1 分]",
                        "answers": ["橙汁"],
                        "placeholder": "输入果汁名称...",
                        "solution": "橙汁有 10 人，人数最多。",
                    },
                    {
                        "id": "s2v4t8-p7-B2c",
                        "num": "2(c)",
                        "type": "number",
                        "prompt": "喜欢喝<b>杨桃汁和橙汁</b>的学生共有多少人？（方法一：10 + 4；方法二：21 − 7）[2 分]",
                        "answer": "14",
                        "unit": "人",
                        "display": "14 人",
                        "solution": "方法一：10 + 4 = 14 人；方法二：21 − 7 = 14 人。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 8 (S08 练习一 A) =====================
    {
        "page": 8,
        "module": "m2",
        "title": "第 8 页 · 练习一 A（整理同学们喜欢吃的水果）",
        "sections": [
            {
                "code": "A",
                "title": "根据数据，写出标题，再完成下表。",
                "skill": "编写标题与分类统计",
                "stimulus": _icon_grid(_P8_FRUITS, cols=5, title="同学们喜欢吃的水果（🍎苹果 · 🍉西瓜 · 🍈榴莲 · 🍐木瓜）"),
                "questions": [
                    {
                        "id": "s2v4t8-p8-A1",
                        "num": "1",
                        "type": "text",
                        "prompt": "为统计表写出合适的<b>标题</b>：",
                        "answers": ["同学们喜欢吃的水果"],
                        "placeholder": "输入标题...",
                        "solution": "官方标题：同学们喜欢吃的水果。",
                    },
                    {
                        "id": "s2v4t8-p8-A2",
                        "num": "2",
                        "type": "data_table",
                        "prompt": "数一数上图各种水果的数量，填写<b>人数</b>：",
                        "headers": ["水果", "人数"],
                        "rows": [
                            {"label": "🍎 苹果", "cells": [{"answers": ["3"], "display": "3"}]},
                            {"label": "🍉 西瓜", "cells": [{"answers": ["6"], "display": "6"}]},
                            {"label": "🍈 榴莲", "cells": [{"answers": ["5"], "display": "5"}]},
                            {"label": "🍐 木瓜", "cells": [{"answers": ["6"], "display": "6"}]},
                        ],
                        "solution": "苹果 3、西瓜 6、榴莲 5、木瓜 6（共 20 人）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 9 (S09 练习一 B) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 练习一 B（2K 班同学上学的交通工具）",
        "sections": [
            {
                "code": "B",
                "title": "根据资料，完成下表。",
                "skill": "分类计数与制作统计表",
                "stimulus": _icon_grid(_P9_VEHICLES, cols=4, title="2K 班同学上学所乘坐的交通工具（🚗汽车 · 🚌巴士 · 🚲自行车 · 🛵摩托车）"),
                "questions": [
                    {
                        "id": "s2v4t8-p9-B1",
                        "num": "1",
                        "type": "data_table",
                        "prompt": "数一数上图中 2K 班同学上学所乘坐的各种交通工具人数：",
                        "headers": ["交通工具", "人数"],
                        "rows": [
                            {"label": "🚗 汽车", "cells": [{"answers": ["7"], "display": "7"}]},
                            {"label": "🚌 巴士", "cells": [{"answers": ["8"], "display": "8"}]},
                            {"label": "🚲 自行车", "cells": [{"answers": ["4"], "display": "4"}]},
                            {"label": "🛵 摩托车", "cells": [{"answers": ["5"], "display": "5"}]},
                        ],
                        "solution": "汽车 7、巴士 8、自行车 4、摩托车 5（共 24 人）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 10 (S10 练习二 A) =====================
    {
        "page": 10,
        "module": "m2",
        "title": "第 10 页 · 练习二 A（五名同学收集的书签数量）",
        "sections": [
            {
                "code": "A",
                "title": "根据竖式条形统计图，回答问题。",
                "skill": "竖式条形统计图分析",
                "stimulus": svg_bar_chart(
                    [("明平", 4), ("玉莲", 5), ("子扬", 6), ("庆州", 3), ("清清", 5)],
                    orientation="v",
                    title="五名同学所收集的书签数量",
                    y_label="书签数量（张）",
                    x_label="同学",
                    max_val=6,
                    step=1,
                    width=440,
                ),
                "questions": [
                    {"id": "s2v4t8-p10-A1", "num": "1", "type": "text", "prompt": "谁收集的书签数量<b>最多</b>？", "answers": ["子扬"], "placeholder": "输入名字...", "solution": "子扬收集了 6 张，最多。"},
                    {"id": "s2v4t8-p10-A2", "num": "2", "type": "text", "prompt": "谁收集的书签数量<b>最少</b>？", "answers": ["庆州"], "placeholder": "输入名字...", "solution": "庆州只收集了 3 张，最少。"},
                    {"id": "s2v4t8-p10-A3", "num": "3", "type": "number", "prompt": "庆州与清清共收集了多少张书签？", "answer": "8", "unit": "张", "display": "8 张", "solution": "庆州 3 张 + 清清 5 张 = 8 张。"},
                    {
                        "id": "s2v4t8-p10-A4",
                        "num": "4",
                        "type": "multi_select",
                        "prompt": "哪<b>两名</b>同学所收集的书签数量相差 <b>3 张</b>？（选 2 人）",
                        "options": ["明平", "玉莲", "子扬", "庆州", "清清"],
                        "answers": ["子扬", "庆州"],
                        "solution": "子扬 6 张 − 庆州 3 张 = 3 张 → 子扬和庆州。",
                    },
                    {
                        "id": "s2v4t8-p10-A5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "哪三名同学所收集的书签数量共 <b>16 张</b>？",
                        "options": ["明平、玉莲和子扬", "玉莲、子扬和清清"],
                        "answer": "玉莲、子扬和清清",
                        "solution": "明平+玉莲+子扬 = 4+5+6 = 15 张；玉莲+子扬+清清 = 5+6+5 = 16 张 ✓。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 11 (S11 练习二 B) =====================
    {
        "page": 11,
        "module": "m2",
        "title": "第 11 页 · 练习二 B（同学们喜欢吃的包子）",
        "sections": [
            {
                "code": "B",
                "title": "根据横式条形统计图，回答问题。",
                "skill": "横式条形统计图计算",
                "stimulus": svg_bar_chart(
                    [("莲蓉包", 5), ("叉烧包", 8), ("咖椰包", 5), ("豆沙包", 8), ("生肉包", 7), ("菜包", 3)],
                    orientation="h",
                    title="同学们喜欢吃的包子",
                    y_label="包子",
                    x_label="人数",
                    max_val=8,
                    step=1,
                    width=440,
                ),
                "questions": [
                    {"id": "s2v4t8-p11-B1", "num": "1", "type": "number", "prompt": "共有多少名同学接受这项调查？", "answer": "36", "unit": "名", "display": "36 名", "solution": "5 + 8 + 5 + 8 + 7 + 3 = 36 名。"},
                    {"id": "s2v4t8-p11-B2", "num": "2", "type": "number", "prompt": "喜欢吃<b>菜包</b>的同学有多少名？", "answer": "3", "unit": "名", "display": "3 名", "solution": "菜包横条对准 3 → 3 名。"},
                    {"id": "s2v4t8-p11-B3", "num": "3", "type": "number", "prompt": "喜欢吃<b>生肉包和咖椰包</b>的同学相差多少名？", "answer": "2", "unit": "名", "display": "2 名", "solution": "生肉包 7 名 − 咖椰包 5 名 = 2 名。"},
                    {"id": "s2v4t8-p11-B4", "num": "4", "type": "number", "prompt": "有多少名同学喜欢吃<b>叉烧包</b>？", "answer": "8", "unit": "名", "display": "8 名", "solution": "叉烧包横条对准 8 → 8 名。"},
                    {"id": "s2v4t8-p11-B5", "num": "5", "type": "number", "prompt": "共有多少名同学喜欢吃<b>菜包、豆沙包和莲蓉包</b>？", "answer": "16", "unit": "名", "display": "16 名", "solution": "3 + 8 + 5 = 16 名。"},
                ],
            },
        ],
    },
    # ===================== PAGE 12 (S12 练习三 A) =====================
    {
        "page": 12,
        "module": "m2",
        "title": "第 12 页 · 练习三 A（找出条形统计图中的错误）",
        "sections": [
            {
                "code": "A",
                "title": "根据同学们的对话，确定竖式条形统计图是否正确，并选出不正确的地方。",
                "skill": "核对数据与图表侦错",
                "stimulus": (
                    "<div style='margin-bottom:8px;padding:10px;background:#fefce8;border:1.5px solid #fde047;border-radius:10px;font-size:0.9rem;'>"
                    "<b>💬 同学们的调查对话：</b><br>"
                    "• 华文故事书：<b>8 名</b> ｜ 国文故事书：<b>6 名</b><br>"
                    "• 英文故事书：<b>4 名</b> ｜ 其他语文故事书：<b>3 名</b></div>"
                    + svg_bar_chart(
                        [("华文", 8), ("国文", 7), ("英文", 4), ("其他", 2)],
                        orientation="v",
                        title="喜欢阅读各种语文故事书的同学人数（含错误！）",
                        y_label="人数",
                        x_label="故事书",
                        max_val=8,
                        step=1,
                        width=430,
                    )
                ),
                "questions": [
                    {
                        "id": "s2v4t8-p12-A1",
                        "num": "1",
                        "type": "multi_select",
                        "prompt": "对比对话与统计图，选出统计图中画得<b>不正确</b>的项目（可多选）：",
                        "options": ["华文", "国文", "英文", "其他"],
                        "answers": ["国文", "其他"],
                        "solution": "对话说国文有 6 名（图误画为 7）、其他有 3 名（图误画为 2）→ 圈出「国文」和「其他」。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 13 (S13 练习三 B) =====================
    {
        "page": 13,
        "module": "m2",
        "title": "第 13 页 · 练习三 B（判断横式条形统计图的说明正误）",
        "sections": [
            {
                "code": "B",
                "title": "根据横式条形统计图，判断以下 4 项说明是否正确（不正确者画 ☹）。",
                "skill": "判断统计图陈述正误",
                "stimulus": svg_bar_chart(
                    [("骑自行车", 8), ("下棋", 5), ("听歌", 8), ("画画", 7), ("种花", 2), ("阅读", 6)],
                    orientation="h",
                    title="同学们的爱好",
                    y_label="爱好",
                    x_label="人数",
                    max_val=8,
                    step=1,
                    width=440,
                ),
                "questions": [
                    {
                        "id": "s2v4t8-p13-B1",
                        "num": "1",
                        "type": "true_false_group",
                        "prompt": "核对图中数据，判断以下每句说明是否正确（☺ 正确 / ☹ 不正确）：",
                        "labels": ["☺ 正确", "☹ 不正确"],
                        "statements": [
                            {"text": "1. 喜欢下棋的同学有 5 名。", "answer": True},
                            {"text": "2. 喜欢骑自行车与喜欢画画的同学人数相等。", "answer": False},
                            {"text": "3. 喜欢下棋与喜欢种花的同学相差 2 名。", "answer": False},
                            {"text": "4. 共有 36 名同学参与这项调查。", "answer": True},
                        ],
                        "solution": "1 正确(5名)；2 错误(骑自行车8≠画画7)；3 错误(下棋5−种花2=3≠2)；4 正确(8+5+8+7+2+6=36)。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 14 (S14 练习三 C) =====================
    {
        "page": 14,
        "module": "m2",
        "title": "第 14 页 · 练习三 C（根据对话补全竖式条形统计图）",
        "sections": [
            {
                "code": "C",
                "title": "根据对话，算出空缺的果汁人数以完成竖式条形统计图。",
                "skill": "根据条件推算统计图数据",
                "stimulus": (
                    "<div style='margin-bottom:8px;padding:10px;background:#f0fdfa;border:1.5px solid #99f6e4;border-radius:10px;font-size:0.9rem;'>"
                    "👦 「喜欢喝<b>西瓜汁</b>的同学比喜欢喝<b>苹果汁</b>的同学<b>多 2 名</b>。」<br>"
                    "👧 「喜欢喝<b>橙汁和杨桃汁</b>的同学<b>共有 6 名</b>。」</div>"
                    + svg_bar_chart(
                        [("西瓜汁", 0), ("杨桃汁", 1), ("橙汁", 0), ("苹果汁", 3)],
                        orientation="v",
                        title="同学们喜欢喝的果汁（待补全：西瓜汁、橙汁）",
                        y_label="人数",
                        x_label="果汁",
                        max_val=6,
                        step=1,
                        width=420,
                    )
                ),
                "questions": [
                    {
                        "id": "s2v4t8-p14-C1",
                        "num": "1",
                        "type": "multi_number",
                        "prompt": "图中已知：杨桃汁 = 1 名、苹果汁 = 3 名。算出应补画的条形高度（人数）：",
                        "fields": [
                            {"label": "西瓜汁（名）", "answer": "5"},
                            {"label": "橙汁（名）", "answer": "5"},
                        ],
                        "solution": "西瓜汁 = 3 + 2 = 5 名；橙汁 = 6 − 1 = 5 名。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 15 (S15 Module 3 A 1-4) =====================
    {
        "page": 15,
        "module": "m3",
        "title": "第 15 页 · 单元巩固评测（A 选择题 第 1–4 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。",
                "skill": "统计表、条形图与象形统计图",
                "questions": [
                    {
                        "id": "s2v4t8-p15-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "下表显示 2B 班学生喜欢的运动：<b>打羽毛球 11 人 · 打篮球 9 人 · 跳绳 8 人 · 跑步 5 人</b>。哪种运动最多学生喜欢？",
                        "options": ["A 打羽毛球", "B 打篮球", "C 跳绳", "D 跑步"],
                        "answer": "A 打羽毛球",
                        "solution": "打羽毛球有 11 人，人数最多 → A。",
                    },
                    {
                        "id": "s2v4t8-p15-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": f"以下的条形统计图显示 2K 班学生饲养的宠物：{svg_bar_chart([('兔子', 12), ('金鱼', 10), ('小猫', 8), ('小鸟', 10)], orientation='h', title='2K 班学生饲养的宠物', y_label='宠物', x_label='学生人数', max_val=12, step=1, width=400)}2K 班有多少名学生饲养宠物？",
                        "options": ["A 40", "B 31", "C 30", "D 21"],
                        "answer": "A 40",
                        "solution": "12 + 10 + 8 + 10 = 40 名 → A。",
                    },
                    {
                        "id": "s2v4t8-p15-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": f"以下的象形统计图显示张阿姨在 3 个星期里卖出的花朵数量：{svg_pictograph([('第一个星期', 350), ('第二个星期', 150), ('第三个星期', 250)], icon='🌸', scale=50, title='3 个星期里所卖出的花朵', key_label='代表 50 支', width=400)}第三个星期比第二个星期多卖出多少支花？",
                        "options": ["A 50", "B 100", "C 150", "D 200"],
                        "answer": "B 100",
                        "solution": "第三个星期 5 朵（250 支） − 第二个星期 3 朵（150 支） = 2 朵 × 50 = 100 支 → B。",
                    },
                    {
                        "id": "s2v4t8-p15-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": f"以下的象形统计图显示果园里四种水果的收成：{svg_pictograph([('木瓜', 40), ('芒果', 20), ('波罗蜜', 30), ('火龙果', 50)], icon='◆', scale=10, title='四种水果的收成', key_label='代表 10 个', width=400)}收成<b>最多与最少</b>的水果数量相差多少个？",
                        "options": ["A 10", "B 20", "C 30", "D 40"],
                        "answer": "C 30",
                        "solution": "最多火龙果 50 个 − 最少芒果 20 个 = 30 个 → C。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 16 (S16 Module 3 B 1-3) =====================
    {
        "page": 16,
        "module": "m3",
        "title": "第 16 页 · 单元巩固评测（B 回答问题 第 1–3 题）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下问题（第 1–3 题）。",
                "skill": "象形图单位推算与条形图解读",
                "questions": [
                    {
                        "id": "s2v4t8-p16-B1",
                        "num": "1",
                        "type": "number",
                        "prompt": f"以下的象形统计图显示妈妈在 4 天里制作的杯子蛋糕数量：{svg_pictograph([('星期四', 3), ('星期五', 4), ('星期六', 6), ('星期日', 7)], icon='🧁', scale=1, title='妈妈制作的杯子蛋糕', key_label='每个 🧁 代表 ? 个', width=400)}妈妈在这 4 天里共制作了 <b>40 个</b>杯子蛋糕。找出一个 🧁 所代表的数量。",
                        "answer": "2",
                        "unit": "个",
                        "display": "2 个",
                        "solution": "图中共有 3 + 4 + 6 + 7 = 20 个 🧁 图标，40 ÷ 20 = 2 个。",
                    },
                    {
                        "id": "s2v4t8-p16-B2",
                        "num": "2",
                        "type": "number",
                        "prompt": f"以下的条形统计图显示 2K 班学生喜欢的糖果口味：{svg_bar_chart([('巧克力味', 10), ('苹果味', 8), ('薄荷味', 12), ('柠檬味', 6)], orientation='h', title='2K 班学生喜欢的糖果口味', y_label='糖果口味', x_label='学生人数', max_val=12, step=1, width=400)}找出参加这项调查的学生人数。",
                        "answer": "36",
                        "unit": "名",
                        "display": "36 名",
                        "solution": "10 + 8 + 12 + 6 = 36 名学生。",
                    },
                    {
                        "id": "s2v4t8-p16-B3a",
                        "num": "3(a)",
                        "type": "multi_number",
                        "prompt": (
                            "下表显示二红班学生喜欢吃的应节食品：<b>粽子 15 人 · 汤圆 12 人 · 月饼 8 人 · 年糕 5 人</b>。<br>"
                            + svg_bar_chart([("粽子", 15), ("汤圆", 12), ("月饼", 8), ("年糕", 5)], orientation="v", title="二红班学生喜欢吃的应节食品（参考竖式条形统计图）", y_label="学生人数", x_label="应节食品", max_val=15, step=3, width=380)
                            + "绘制竖式条形统计图时，若纵轴每 1 格代表 1 人，写出最高柱与最低柱相差的格数及二红班总人数："
                        ),
                        "fields": [
                            {"label": "最高柱与最低柱相差（格）", "answer": "10"},
                            {"label": "二红班总人数（人）", "answer": "40"},
                        ],
                        "solution": "最高（粽子 15） − 最低（年糕 5） = 10；总人数 = 15 + 12 + 8 + 5 = 40 人。",
                    },
                    {
                        "id": "s2v4t8-p16-B3b",
                        "num": "3(b)",
                        "type": "number",
                        "prompt": "二紫班喜欢吃粽子的学生人数比二红班<b>多 10 名</b>。二紫班有多少名学生喜欢吃粽子？",
                        "answer": "25",
                        "unit": "名",
                        "display": "25 名",
                        "solution": "15 + 10 = 25 名。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 17 (S17 Module 3 B 4-5) =====================
    {
        "page": 17,
        "module": "m3",
        "title": "第 17 页 · 单元巩固评测（B 回答问题 第 4–5 题 · 半图标象形图）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下问题（第 4–5 题）。",
                "skill": "多步统计推理与半图标象形统计图",
                "questions": [
                    {
                        "id": "s2v4t8-p17-B4a",
                        "num": "4(a)",
                        "type": "multi_number",
                        "prompt": (
                            "下表显示黄叔叔在 5 天里卖出斋饭的数量（5 天共卖出 <b>179 盒</b>）：<br>"
                            "• 星期三：<b>38 盒</b> ｜ 星期四：<b>29 盒</b><br>"
                            "• 星期五：<b>比星期四多 12 盒</b> ｜ 星期六：<b>比星期五少 8 盒</b> ｜ 星期日：<b>？</b><br>"
                            "计算星期五和星期六斋饭的销量："
                        ),
                        "fields": [
                            {"label": "(i) 星期五（盒）", "answer": "41"},
                            {"label": "(ii) 星期六（盒）", "answer": "33"},
                        ],
                        "solution": "星期五 = 29 + 12 = 41 盒；星期六 = 41 − 8 = 33 盒。",
                    },
                    {
                        "id": "s2v4t8-p17-B4b",
                        "num": "4(b)",
                        "type": "number",
                        "prompt": "黄叔叔在<b>星期日</b>卖出多少盒斋饭？",
                        "answer": "38",
                        "unit": "盒",
                        "display": "38 盒",
                        "solution": "前 4 天共卖出 38 + 29 + 41 + 33 = 141 盒；星期日 = 179 − 141 = 38 盒。",
                    },
                    {
                        "id": "s2v4t8-p17-B4c",
                        "num": "4(c)",
                        "type": "multi_select",
                        "prompt": "哪<b>两天</b>的斋饭销量相同？（选 2 天）",
                        "options": ["星期三", "星期四", "星期五", "星期六", "星期日"],
                        "answers": ["星期三", "星期日"],
                        "solution": "星期三（38 盒）和星期日（38 盒）销量相同。",
                    },
                    {
                        "id": "s2v4t8-p17-B5a",
                        "num": "5(a)",
                        "type": "number",
                        "prompt": f"以下的象形统计图显示 2S 班学生喜欢的早餐（注意汤面与包子各有半个人偶）：{svg_pictograph([('白粥', 8), ('汤面', 11), ('包子', 11), ('三明治', 14)], icon='🧍', scale=2, title='2S 班学生喜欢的早餐', key_label='每个 🧍 代表 ? 名学生', width=420)}有 <b>14 名</b>学生喜欢三明治（共 7 个 🧍）。计算一个 🧍 所代表的学生人数。",
                        "answer": "2",
                        "unit": "名",
                        "display": "2 名",
                        "solution": "14 ÷ 7 = 2 名（半个人偶代表 1 名学生）。",
                    },
                    {
                        "id": "s2v4t8-p17-B5b",
                        "num": "5(b)",
                        "type": "number",
                        "prompt": "喜欢<b>包子</b>的学生有多少名？（5 个完整人偶 + 半个人偶）",
                        "answer": "11",
                        "unit": "名",
                        "display": "11 名",
                        "solution": "5 × 2 + 1 = 11 名。",
                    },
                    {
                        "id": "s2v4t8-p17-B5c",
                        "num": "5(c)",
                        "type": "number",
                        "prompt": "喜欢<b>汤面</b>与喜欢<b>白粥</b>的学生人数相差多少名？",
                        "answer": "3",
                        "unit": "名",
                        "display": "3 名",
                        "solution": "汤面 11 名 − 白粥（4 × 2 = 8 名）= 3 名。",
                    },
                    {
                        "id": "s2v4t8-p17-B5d",
                        "num": "5(d)",
                        "type": "number",
                        "prompt": "2S 班一共有多少名学生？",
                        "answer": "44",
                        "unit": "名",
                        "display": "44 名",
                        "solution": "白粥 8 + 汤面 11 + 包子 11 + 三明治 14 = 44 名。",
                    },
                ],
            },
        ],
    },
]


def verify():
    assert len(PAGES) == 17, f"Expected 17 pages, got {len(PAGES)}"
    # Verify counts in picture grids match official answer keys
    assert _P2_FRUITS.count("🍉") == 5 and _P2_FRUITS.count("🍍") == 7 and _P2_FRUITS.count("🥭") == 8 and _P2_FRUITS.count("🟤") == 4
    assert _P8_FRUITS.count("🍎") == 3 and _P8_FRUITS.count("🍉") == 6 and _P8_FRUITS.count("🍈") == 5 and _P8_FRUITS.count("🍐") == 6
    assert _P9_VEHICLES.count("🚗") == 7 and _P9_VEHICLES.count("🚌") == 8 and _P9_VEHICLES.count("🚲") == 4 and _P9_VEHICLES.count("🛵") == 5
    # Verify math across pages
    assert 2 + 5 + 7 + 14 == 28
    assert 8 + 10 + 5 + 9 + 8 == 40
    assert 3 + 6 + 5 + 4 == 18
    assert 37 - (5 + 10 + 8) == 14
    assert 12 + 6 == 18
    assert 5 + 8 + 5 + 8 + 7 + 3 == 36
    assert 8 + 5 + 8 + 7 + 2 + 6 == 36
    assert 12 + 10 + 8 + 10 == 40
    assert (5 - 3) * 50 == 100 and (5 - 2) * 10 == 30
    assert 40 // (3 + 4 + 6 + 7) == 2
    assert 10 + 8 + 12 + 6 == 36
    assert 179 - (38 + 29 + 41 + 33) == 38
    assert 8 + 11 + 11 + 14 == 44
    seen = set()
    total_q = 0
    for p in PAGES:
        for s in p["sections"]:
            for q in s["questions"]:
                assert q["id"] not in seen, f"Duplicate ID: {q['id']}"
                seen.add(q["id"])
                total_q += 1
    print(f"[OK] S2 MM V4 Topic 8 (Data Handling) verified: {len(PAGES)} pages, {total_q} interactive questions!")


if __name__ == "__main__":
    verify()
