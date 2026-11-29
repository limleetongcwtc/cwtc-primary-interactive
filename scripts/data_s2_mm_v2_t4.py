# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 MM V2 Topic 4: 钱币 (All 16 Workbook Pages)."""
from svg_helpers import svg_abacus, svg_myr_money


def _rm_ans(val):
    """Return accepted variants for a Malaysian Ringgit amount (e.g. 1.8 -> ['RM1.80', '1.80', 'RM1.8', '1.8'])."""
    s2 = f"{val:.2f}"
    out = [f"RM{s2}", s2]
    if s2.endswith(".00"):
        whole = str(int(round(val)))
        out.extend([f"RM{whole}", whole])
    elif s2.endswith("0"):
        s1 = s2[:-1]
        out.extend([f"RM{s1}", s1])
    return out


def _sen_ans(val):
    """Return accepted variants for a sen amount."""
    v = str(int(val))
    return [f"{v} sen", f"{v}sen", v]


META = {
    "id": "s2-mm-v2-t4",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "MM",
    "subject_zh": "数学",
    "volume": "V2",
    "topic_num": 4,
    "title_zh": "单元 4：钱币",
    "title_en": "Topic 4: Money (up to RM100)",
    "subtitle": "CW Tuition Centre · S2 MM V2 完整互动练习册（第 1–16 页 · 含马来西亚币值概念实验室）",
    "accent": "#0d9488",
    "accent_dark": "#0f766e",
    "accent_soft": "#f0fdfa",
    "drive_source_url": "https://drive.google.com/file/d/184LlfysxfJWWly7_UA-zxrcllPvE8C1D/view",
    "lab_type": "s2_money_myr",
    "modules": [
        {"id": "m1", "label": "Module 1 · 测验 8：RM100 以内的钱币（第 1–6 页）", "pages": [1, 2, 3, 4, 5, 6]},
        {"id": "m2", "label": "Module 2 · 第 8 课：钱币强化（第 7–10 页）", "pages": [7, 8, 9, 10]},
        {"id": "m3", "label": "Module 3 · 练习四至七：乘除、理财与解决问题（第 11–16 页）", "pages": [11, 12, 13, 14, 15, 16]},
    ],
}

PAGES = [
    # ===================== PAGE 1 (测验8 A 算盘币值 · B 数币值) =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 测验 8 钱币（A 算盘表示币值 · B 数一数写币值）",
        "sections": [
            {
                "code": "A",
                "title": "画/选出正确算珠以代表币值。[2 × 3 分]",
                "skill": "算珠盘与钱币对应",
                "questions": [
                    {
                        "id": "s2t4-p1-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": (
                            "选出正确显示 <b>RM50</b>（即 RM50.00）的算珠盘（红点右边两档代表仙）："
                            "<div style='display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:8px;margin-top:8px;'>"
                            f"<div><b>A</b>{svg_abacus(digits=[0, 0, 5, 0, 0, 0], cols=6, decimal_dot=2, rod_labels=['千', '百', '十', '个', '十仙', '仙'])}</div>"
                            f"<div><b>B</b>{svg_abacus(digits=[0, 0, 0, 5, 0, 0], cols=6, decimal_dot=2, rod_labels=['千', '百', '十', '个', '十仙', '仙'])}</div>"
                            f"<div><b>C</b>{svg_abacus(digits=[0, 5, 0, 0, 0, 0], cols=6, decimal_dot=2, rod_labels=['千', '百', '十', '个', '十仙', '仙'])}</div>"
                            "</div>"
                        ),
                        "options": ["A (RM50.00)", "B (RM5.00)", "C (RM500.00)"],
                        "answer": "A (RM50.00)",
                        "solution": "RM50.00 在十令吉档拨下 1 颗上珠（代表 5），其余档为 0 → 选 A。",
                    },
                    {
                        "id": "s2t4-p1-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": (
                            "选出正确显示 <b>RM100</b>（即 RM100.00）的算珠盘："
                            "<div style='display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:8px;margin-top:8px;'>"
                            f"<div><b>A</b>{svg_abacus(digits=[0, 0, 1, 0, 0, 0], cols=6, decimal_dot=2, rod_labels=['千', '百', '十', '个', '十仙', '仙'])}</div>"
                            f"<div><b>B</b>{svg_abacus(digits=[0, 1, 0, 0, 0, 0], cols=6, decimal_dot=2, rod_labels=['千', '百', '十', '个', '十仙', '仙'])}</div>"
                            f"<div><b>C</b>{svg_abacus(digits=[0, 0, 0, 1, 0, 0], cols=6, decimal_dot=2, rod_labels=['千', '百', '十', '个', '十仙', '仙'])}</div>"
                            "</div>"
                        ),
                        "options": ["A (RM10.00)", "B (RM100.00)", "C (RM1.00)"],
                        "answer": "B (RM100.00)",
                        "solution": "RM100.00 在百令吉档拨上 1 颗下珠（代表 1），其余档为 0 → 选 B。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "数一数，写出币值。[4 × 2 分]",
                "skill": "计算纸币与硬币总值",
                "questions": [
                    {"id": "s2t4-p1-B1", "num": "1", "type": "decimal", "prompt": f"数一数以下币值（可输入 RM66.80 或 66.80）：{svg_myr_money(notes=[50, 10, 5, 1], coins=[50, 20, 10])}", "answer": "RM66.80", "display": "RM66.80", "solution": "纸币：RM50 + RM10 + RM5 + RM1 = RM66；硬币：50 + 20 + 10 = 80 sen → RM66.80。"},
                    {"id": "s2t4-p1-B2", "num": "2", "type": "decimal", "prompt": f"数一数以下币值：{svg_myr_money(notes=[50, 10, 10, 5, 5], coins=[50, 20, 20, 20, 5])}", "answer": "RM81.15", "display": "RM81.15", "solution": "纸币 = RM80；硬币 = 50 + 20 + 20 + 20 + 5 = 115 sen = RM1.15 → RM81.15。"},
                    {"id": "s2t4-p1-B3", "num": "3", "type": "decimal", "prompt": f"数一数以下币值：{svg_myr_money(notes=[10, 5, 5, 5, 1, 1], coins=[50, 50, 20, 10, 10, 10, 10])}", "answer": "RM28.60", "display": "RM28.60", "solution": "纸币 = RM27；硬币 = 100 + 20 + 40 = 160 sen = RM1.60 → RM28.60。"},
                    {"id": "s2t4-p1-B4", "num": "4", "type": "decimal", "prompt": f"数一数以下币值：{svg_myr_money(notes=[50, 5, 5, 1, 1, 1], coins=[50, 50, 50, 20, 10, 10, 10, 10, 5])}", "answer": "RM65.15", "display": "RM65.15", "solution": "纸币 = RM63；硬币 = 150 + 20 + 40 + 5 = 215 sen = RM2.15 → RM65.15。"},
                ],
            },
        ],
    },
    # ===================== PAGE 2 (测验8 C-D 钱币加法) =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 测验 8 钱币（C 加一加 · D 连加）",
        "sections": [
            {
                "code": "C",
                "title": "加一加。[6 × 2 分]",
                "skill": "钱币加法运算",
                "questions": [
                    {"id": "s2t4-p2-C1", "num": "1", "type": "decimal", "prompt": "<b>RM25 + RM43 =</b>", "answer": "RM68", "display": "RM68", "solution": "RM25 + RM43 = RM68。"},
                    {"id": "s2t4-p2-C2", "num": "2", "type": "number", "prompt": "<b>80 sen + 90 sen =</b>", "answer": "170", "unit": "sen", "display": "170 sen", "solution": "80 sen + 90 sen = 170 sen。"},
                    {"id": "s2t4-p2-C3", "num": "3", "type": "decimal", "prompt": "<b>RM25.40 + RM34.30 =</b>", "answer": "RM59.70", "display": "RM59.70", "solution": "RM25.40 + RM34.30 = RM59.70。"},
                    {"id": "s2t4-p2-C4", "num": "4", "type": "decimal", "prompt": "<b>RM18.40 + RM33.95 =</b>", "answer": "RM52.35", "display": "RM52.35", "solution": "RM18.40 + RM33.95 = RM52.35。"},
                    {"id": "s2t4-p2-C5", "num": "5", "type": "decimal", "prompt": "<b>RM24.65 + RM25.55 =</b>", "answer": "RM50.20", "display": "RM50.20", "solution": "RM24.65 + RM25.55 = RM50.20。"},
                    {"id": "s2t4-p2-C6", "num": "6", "type": "decimal", "prompt": "<b>RM37.69 + RM39.75 =</b>", "answer": "RM77.44", "display": "RM77.44", "solution": "RM37.69 + RM39.75 = RM77.44。"},
                ],
            },
            {
                "code": "D",
                "title": "加加看（分步连加竖式）。[6 × 2 分]",
                "skill": "钱币连加运算",
                "questions": [
                    {"id": "s2t4-p2-D1", "num": "1", "type": "multi_text", "prompt": "<b>RM89 + RM8 = ( )，再 + RM9 =</b>", "fields": [{"label": "第一步和", "answers": _rm_ans(97)}, {"label": "最终答案", "answers": _rm_ans(106)}], "solution": "RM89 + RM8 = RM97；RM97 + RM9 = RM106。"},
                    {"id": "s2t4-p2-D2", "num": "2", "type": "multi_text", "prompt": "<b>80 sen + 40 sen = ( )，再 + 90 sen =</b>", "fields": [{"label": "第一步和 (sen)", "answers": _sen_ans(120)}, {"label": "最终答案 (sen)", "answers": _sen_ans(210)}], "solution": "80 + 40 = 120 sen；120 + 90 = 210 sen。"},
                    {"id": "s2t4-p2-D3", "num": "3", "type": "multi_text", "prompt": "<b>RM39.20 + RM10.20 = ( )，再 + RM30.40 =</b>", "fields": [{"label": "第一步和", "answers": _rm_ans(49.40)}, {"label": "最终答案", "answers": _rm_ans(79.80)}], "solution": "RM39.20 + RM10.20 = RM49.40；RM49.40 + RM30.40 = RM79.80。"},
                    {"id": "s2t4-p2-D4", "num": "4", "type": "multi_text", "prompt": "<b>RM15.90 + RM22.30 = ( )，再 + RM25.40 =</b>", "fields": [{"label": "第一步和", "answers": _rm_ans(38.20)}, {"label": "最终答案", "answers": _rm_ans(63.60)}], "solution": "RM15.90 + RM22.30 = RM38.20；RM38.20 + RM25.40 = RM63.60。"},
                    {"id": "s2t4-p2-D5", "num": "5", "type": "multi_text", "prompt": "<b>RM26.40 + RM31.20 = ( )，再 + RM35.70 =</b>", "fields": [{"label": "第一步和", "answers": _rm_ans(57.60)}, {"label": "最终答案", "answers": _rm_ans(93.30)}], "solution": "RM26.40 + RM31.20 = RM57.60；RM57.60 + RM35.70 = RM93.30。"},
                    {"id": "s2t4-p2-D6", "num": "6", "type": "multi_text", "prompt": "<b>RM33.95 + RM28.85 = ( )，再 + RM32.40 =</b>", "fields": [{"label": "第一步和", "answers": _rm_ans(62.80)}, {"label": "最终答案", "answers": _rm_ans(95.20)}], "solution": "RM33.95 + RM28.85 = RM62.80；RM62.80 + RM32.40 = RM95.20。"},
                ],
            },
        ],
    },
    # ===================== PAGE 3 (测验8 E-F 钱币减法) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 测验 8 钱币（E 减一减 · F 连减）",
        "sections": [
            {
                "code": "E",
                "title": "减一减。[6 × 2 分]",
                "skill": "钱币减法运算",
                "questions": [
                    {"id": "s2t4-p3-E1", "num": "1", "type": "decimal", "prompt": "<b>RM89 − RM36 =</b>", "answer": "RM53", "display": "RM53", "solution": "RM89 − RM36 = RM53。"},
                    {"id": "s2t4-p3-E2", "num": "2", "type": "number", "prompt": "<b>95 sen − 70 sen =</b>", "answer": "25", "unit": "sen", "display": "25 sen", "solution": "95 sen − 70 sen = 25 sen。"},
                    {"id": "s2t4-p3-E3", "num": "3", "type": "decimal", "prompt": "<b>RM48.70 − RM25.30 =</b>", "answer": "RM23.40", "display": "RM23.40", "solution": "RM48.70 − RM25.30 = RM23.40。"},
                    {"id": "s2t4-p3-E4", "num": "4", "type": "decimal", "prompt": "<b>RM89.40 − RM15.30 =</b>", "answer": "RM74.10", "display": "RM74.10", "solution": "RM89.40 − RM15.30 = RM74.10。"},
                    {"id": "s2t4-p3-E5", "num": "5", "type": "decimal", "prompt": "<b>RM75.50 − RM29.95 =</b>", "answer": "RM45.55", "display": "RM45.55", "solution": "RM75.50 − RM29.95 = RM45.55。"},
                    {"id": "s2t4-p3-E6", "num": "6", "type": "decimal", "prompt": "<b>RM80.05 − RM36.70 =</b>", "answer": "RM43.35", "display": "RM43.35", "solution": "RM80.05 − RM36.70 = RM43.35。"},
                ],
            },
            {
                "code": "F",
                "title": "减减看（分步连减竖式）。[6 × 2 分]",
                "skill": "钱币连减运算",
                "questions": [
                    {"id": "s2t4-p3-F1", "num": "1", "type": "multi_text", "prompt": "<b>RM45.70 − RM21.30 = ( )，再 − RM12.20 =</b>", "fields": [{"label": "第一步差", "answers": _rm_ans(24.40)}, {"label": "最终答案", "answers": _rm_ans(12.20)}], "solution": "RM45.70 − RM21.30 = RM24.40；RM24.40 − RM12.20 = RM12.20。"},
                    {"id": "s2t4-p3-F2", "num": "2", "type": "multi_text", "prompt": "<b>RM85.65 − RM12.30 = ( )，再 − RM32.10 =</b>", "fields": [{"label": "第一步差", "answers": _rm_ans(73.35)}, {"label": "最终答案", "answers": _rm_ans(41.25)}], "solution": "RM85.65 − RM12.30 = RM73.35；RM73.35 − RM32.10 = RM41.25。"},
                    {"id": "s2t4-p3-F3", "num": "3", "type": "multi_text", "prompt": "<b>RM96.25 − RM15.10 = ( )，再 − RM20.10 =</b>", "fields": [{"label": "第一步差", "answers": _rm_ans(81.15)}, {"label": "最终答案", "answers": _rm_ans(61.05)}], "solution": "RM96.25 − RM15.10 = RM81.15；RM81.15 − RM20.10 = RM61.05。"},
                    {"id": "s2t4-p3-F4", "num": "4", "type": "multi_text", "prompt": "<b>RM75.65 − RM28.70 = ( )，再 − RM18.40 =</b>", "fields": [{"label": "第一步差", "answers": _rm_ans(46.95)}, {"label": "最终答案", "answers": _rm_ans(28.55)}], "solution": "RM75.65 − RM28.70 = RM46.95；RM46.95 − RM18.40 = RM28.55。"},
                    {"id": "s2t4-p3-F5", "num": "5", "type": "multi_text", "prompt": "<b>RM62.90 − RM28.40 = ( )，再 − RM34.25 =</b>", "fields": [{"label": "第一步差", "answers": _rm_ans(34.50)}, {"label": "最终答案", "answers": _rm_ans(0.25)}], "solution": "RM62.90 − RM28.40 = RM34.50；RM34.50 − RM34.25 = RM0.25。"},
                    {"id": "s2t4-p3-F6", "num": "6", "type": "multi_text", "prompt": "<b>RM40.55 − RM28.60 = ( )，再 − RM10.40 =</b>", "fields": [{"label": "第一步差", "answers": _rm_ans(11.95)}, {"label": "最终答案", "answers": _rm_ans(1.55)}], "solution": "RM40.55 − RM28.60 = RM11.95；RM11.95 − RM10.40 = RM1.55。"},
                ],
            },
        ],
    },
    # ===================== PAGE 4 (测验8 G1-G3 应用题) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 测验 8 钱币（G 应用题 · 第 1–3 题）",
        "sections": [
            {
                "code": "G",
                "title": "解答有关钱币的应用题（第 1–3 题）。[6 × 3 分]",
                "skill": "钱币加法应用题",
                "questions": [
                    {"id": "s2t4-p4-G1", "num": "1", "type": "decimal", "prompt": f"勇生有 <b>2 张 RM10</b>，<b>5 张 RM1</b> 和 <b>4 枚 20 仙</b>。勇生共有多少钱？{svg_myr_money(notes=[10, 10, 1, 1, 1, 1, 1], coins=[20, 20, 20, 20])}", "answer": "RM25.80", "display": "RM25.80", "solution": "RM20 + RM5 + RM0.80 = RM25.80。"},
                    {"id": "s2t4-p4-G2", "num": "2", "type": "decimal", "prompt": "图 2 显示两种书籍的价格：<b>字典 RM48.20</b>，<b>杂志 RM12.40</b>。伟宏买了两种书籍各一本，他共需付多少钱？", "answer": "RM60.60", "display": "RM60.60", "solution": "RM48.20 + RM12.40 = RM60.60。"},
                    {"id": "s2t4-p4-G3", "num": "3", "type": "decimal", "prompt": "图 3 显示三种物品的价格：<b>鸡 RM18.40</b>，<b>鱼 RM12.70</b>，<b>食油 RM24.20</b>。林女士购买上述物品，共需付多少钱？", "answer": "RM55.30", "display": "RM55.30", "solution": "RM18.40 + RM12.70 + RM24.20 = RM55.30。"},
                ],
            },
        ],
    },
    # ===================== PAGE 5 (测验8 G4-G6 应用题) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 测验 8 钱币（G 应用题 · 第 4–6 题）",
        "sections": [
            {
                "code": "G",
                "title": "解答有关钱币的应用题（第 4–6 题）。",
                "skill": "钱币减法与比较应用题",
                "questions": [
                    {"id": "s2t4-p5-G4", "num": "4", "type": "decimal", "prompt": "嘉胜有 <b>RM48</b>，买了一个书包，付了 <b>RM36.90</b>。嘉胜还有多少钱？", "answer": "RM11.10", "display": "RM11.10", "solution": "RM48.00 − RM36.90 = RM11.10。"},
                    {"id": "s2t4-p5-G5", "num": "5", "type": "decimal", "prompt": "图 5 显示两种物品的价格：<b>白米 RM56.40</b>，<b>饼干 RM28.70</b>。这两种物品的价格相差多少？", "answer": "RM27.70", "display": "RM27.70", "solution": "RM56.40 − RM28.70 = RM27.70。"},
                    {
                        "id": "s2t4-p5-G6",
                        "num": "6",
                        "type": "multi_text",
                        "prompt": "图 6 显示两种日常用品的价格：<b>牙刷 RM8.90</b>，<b>牙膏 RM15.40</b>。哪种物品比较便宜？便宜了多少钱？",
                        "fields": [
                            {"label": "较便宜的物品", "answers": ["牙刷"]},
                            {"label": "便宜了", "answers": _rm_ans(6.50)},
                        ],
                        "solution": "RM15.40 − RM8.90 = RM6.50 → 牙刷比较便宜，便宜 RM6.50。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 6 (测验8 H 选择题) =====================
    {
        "page": 6,
        "module": "m1",
        "title": "第 6 页 · 测验 8 钱币（H 圈出正确答案 · 10 道选择题）",
        "sections": [
            {
                "code": "H",
                "title": "圈出正确的答案。[10 × 2 分]",
                "skill": "钱币综合选择题",
                "questions": [
                    {"id": "s2t4-p6-H1", "num": "1", "type": "choice", "prompt": f"图 1 显示一个算盘（红点右边两档为仙）。算盘上涂黑的算珠代表多少钱？{svg_abacus(digits=[0, 1, 0, 0, 0, 0], cols=6, decimal_dot=2, rod_labels=['千', '百', '十', '个', '十仙', '仙'], caption='图 1')}", "options": ["A RM1", "B RM10", "C RM50", "D RM100"], "answer": "D RM100", "solution": "百令吉档下珠 1 颗 = RM100（D）。"},
                    {"id": "s2t4-p6-H2", "num": "2", "type": "choice", "prompt": f"图 2 显示一些钱币。计算图 2 的币值：{svg_myr_money(notes=[50, 10, 5], coins=[50, 20, 10], caption='图 2')}", "options": ["A RM50.80", "B RM55.80", "C RM60.80", "D RM65.80"], "answer": "D RM65.80", "solution": "RM50 + RM10 + RM5 + 80 sen = RM65.80（D）。"},
                    {
                        "id": "s2t4-p6-H3",
                        "num": "3",
                        "type": "choice",
                        "prompt": (
                            "下列哪项的币值<b>最大</b>？"
                            "<div style='display:grid;grid-template-columns:1fr;gap:6px;margin-top:8px;'>"
                            f"<div><b>A</b>{svg_myr_money(notes=[50, 10, 5], coins=[50, 50])}</div>"
                            f"<div><b>B</b>{svg_myr_money(notes=[50, 5, 5], coins=[50, 10, 10])}</div>"
                            f"<div><b>C</b>{svg_myr_money(notes=[10, 10, 5], coins=[50, 10, 10, 10])}</div>"
                            f"<div><b>D</b>{svg_myr_money(notes=[10, 5, 5], coins=[50, 10, 10, 10, 10])}</div>"
                            "</div>"
                        ),
                        "options": ["A (RM66.00)", "B (RM60.70)", "C (RM25.80)", "D (RM20.90)"],
                        "answer": "A (RM66.00)",
                        "solution": "A = RM66.00，B = RM60.70，C = RM25.80，D = RM20.90 → A 最大。",
                    },
                    {"id": "s2t4-p6-H4", "num": "4", "type": "choice", "prompt": "<b>RM40 + RM20 =</b>", "options": ["A RM0.60", "B RM6.00", "C RM6.60", "D RM60.00"], "answer": "D RM60.00", "solution": "RM40 + RM20 = RM60.00（D）。"},
                    {"id": "s2t4-p6-H5", "num": "5", "type": "choice", "prompt": "<b>80 sen + 90 sen =</b>", "options": ["A 130 sen", "B 170 sen", "C 1 700 sen", "D 1 800 sen"], "answer": "B 170 sen", "solution": "80 + 90 = 170 sen（B）。"},
                    {"id": "s2t4-p6-H6", "num": "6", "type": "choice", "prompt": "<b>RM25.90 + RM30.10 =</b>", "options": ["A RM55", "B RM56", "C RM56.80", "D RM56.90"], "answer": "B RM56", "solution": "RM25.90 + RM30.10 = RM56.00（B）。"},
                    {"id": "s2t4-p6-H7", "num": "7", "type": "choice", "prompt": "<b>RM45 − RM12.40 − RM8.20 =</b>", "options": ["A RM24.40", "B RM31.60", "C RM32.60", "D RM36.80"], "answer": "A RM24.40", "solution": "RM45 − RM12.40 = RM32.60；RM32.60 − RM8.20 = RM24.40（A）。"},
                    {"id": "s2t4-p6-H8", "num": "8", "type": "choice", "prompt": "图 3 显示两种物品的价格：<b>书包 RM59.80</b>，<b>水瓶 RM12.50</b>。伟宏买了一个书包和一个水瓶，他共需付多少钱？", "options": ["A RM71.30", "B RM72.30", "C RM73.30", "D RM73.60"], "answer": "B RM72.30", "solution": "RM59.80 + RM12.50 = RM72.30（B）。"},
                    {"id": "s2t4-p6-H9", "num": "9", "type": "choice", "prompt": "林叔叔付 <b>RM60</b> 买了一件价格是 <b>RM52.80</b> 的衫衣，找回多少钱？", "options": ["A RM7.20", "B RM7.80", "C RM8.20", "D RM8.80"], "answer": "A RM7.20", "solution": "RM60.00 − RM52.80 = RM7.20（A）。"},
                    {"id": "s2t4-p6-H10", "num": "10", "type": "choice", "prompt": "一张书桌的价格是 <b>RM84.60</b>。书橱的价格比书桌便宜 <b>RM12.90</b>。计算一个书橱的价格。", "options": ["A RM71.70", "B RM72.30", "C RM96.50", "D RM97.50"], "answer": "A RM71.70", "solution": "RM84.60 − RM12.90 = RM71.70（A）。"},
                ],
            },
        ],
    },
    # ===================== PAGE 7 (第8课 Q1-Q5) =====================
    {
        "page": 7,
        "module": "m2",
        "title": "第 7 页 · 第 8 课 钱币强化（第 1–5 题）",
        "sections": [
            {
                "code": "第8课",
                "title": "币值读写、算盘与换钱（第 1–5 题）",
                "skill": "币值读写与等值兑换",
                "questions": [
                    {"id": "s2t4-p7-Q1", "num": "1", "type": "text", "prompt": f"以<b>文字</b>写出下图的币值：{svg_myr_money(notes=[50, 5, 1])}", "answers": ["五十六令吉"], "placeholder": "例如：五十六令吉", "solution": "RM50 + RM5 + RM1 = RM56 → 五十六令吉。"},
                    {"id": "s2t4-p7-Q2", "num": "2", "type": "decimal", "prompt": f"以<b>数字</b>写出下图的币值：{svg_myr_money(notes=[10, 10, 5], coins=[50, 20, 20, 10, 5])}", "answer": "RM26.05", "display": "RM26.05", "solution": "纸币 RM25 + 硬币 105 sen (RM1.05) = RM26.05。"},
                    {"id": "s2t4-p7-Q3a", "num": "3(a)", "type": "text", "prompt": f"以<b>文字</b>写出以下算盘显示的币值：{svg_abacus(digits=[0, 0, 1, 6, 0], cols=5, decimal_dot=2, rod_labels=['百', '十', '个', '十仙', '仙'])}", "answers": ["一令吉六十仙"], "placeholder": "例如：一令吉六十仙", "solution": "个令吉 1、十仙 6、个仙 0 → RM1.60 = 一令吉六十仙。"},
                    {"id": "s2t4-p7-Q3b", "num": "3(b)", "type": "text", "prompt": f"以<b>文字</b>写出以下算盘显示的币值：{svg_abacus(digits=[0, 7, 3, 4, 5], cols=5, decimal_dot=2, rod_labels=['百', '十', '个', '十仙', '仙'])}", "answers": ["七十三令吉四十五仙"], "placeholder": "例如：七十三令吉四十五仙", "solution": "十令吉 7、个令吉 3、十仙 4、个仙 5 → RM73.45 = 七十三令吉四十五仙。"},
                    {"id": "s2t4-p7-Q4", "num": "4", "type": "number", "prompt": f"1 张 RM50 可换成多少张 RM1？{svg_myr_money(notes=[50])}", "answer": "50", "unit": "张", "display": "50 张", "solution": "RM50 ÷ RM1 = 50 张。"},
                    {"id": "s2t4-p7-Q5", "num": "5", "type": "decimal", "prompt": "写出正确的币值：<b>5 张 RM10 和 10 张 RM5 =</b>", "answer": "RM100", "display": "RM100", "solution": "RM50 + RM50 = RM100。"},
                ],
            },
        ],
    },
    # ===================== PAGE 8 (第8课 Q6-Q10) =====================
    {
        "page": 8,
        "module": "m2",
        "title": "第 8 页 · 第 8 课 钱币强化（第 6–10 题）",
        "sections": [
            {
                "code": "第8课",
                "title": "币值组合与加减计算（第 6–10 题）",
                "skill": "钱币兑换与加减",
                "questions": [
                    {"id": "s2t4-p8-Q6", "num": "6", "type": "multi_number", "prompt": "填写正确的数量：<b>RM77 = [ ? ] 张 RM50 + 4 张 RM5 + [ ? ] 张 RM1</b>", "fields": [{"label": "RM50 张数", "answer": "1"}, {"label": "RM1 张数", "answer": "7"}], "solution": "1×RM50 + 4×RM5 (=RM20) + 7×RM1 = RM77。"},
                    {"id": "s2t4-p8-Q7", "num": "7", "type": "number", "prompt": f"<b>2 张 RM10</b> 可以换成多少枚 <b>50 sen</b>？{svg_myr_money(notes=[10, 10])}", "answer": "40", "unit": "枚", "display": "40 枚", "solution": "2 张 RM10 = RM20；RM1 可换 2 枚 50 sen → 20 × 2 = 40 枚。"},
                    {"id": "s2t4-p8-Q8", "num": "8", "type": "number", "prompt": "<b>75 sen</b> 与 <b>85 sen</b> 相差多少 sen？", "answer": "10", "unit": "sen", "display": "10 sen", "solution": "85 sen − 75 sen = 10 sen。"},
                    {"id": "s2t4-p8-Q9", "num": "9", "type": "decimal", "prompt": "<b>70 sen、95 sen 与 35 sen</b> 的总和是多少？以 <b>RM</b> 写出答案。", "answer": "RM2", "display": "RM2", "solution": "70 + 95 + 35 = 200 sen = RM2。"},
                    {
                        "id": "s2t4-p8-Q10",
                        "num": "10",
                        "type": "decimal",
                        "prompt": (
                            "这两组钱币的总和是多少？"
                            f"{svg_myr_money(notes=[10, 5], coins=[20], caption='第一组')}"
                            f"{svg_myr_money(notes=[50, 5], coins=[50, 20, 10], caption='第二组')}"
                        ),
                        "answer": "RM71",
                        "display": "RM71",
                        "solution": "RM15.20 + RM55.80 = RM71.00 = RM71。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 9 (第8课 Q11-Q15) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 第 8 课 钱币强化（第 11–15 题）",
        "sections": [
            {
                "code": "第8课",
                "title": "日常购物加减应用题（第 11–15 题）",
                "skill": "钱币应用题",
                "questions": [
                    {"id": "s2t4-p9-Q11", "num": "11", "type": "decimal", "prompt": "伟明有 <b>RM80</b>。他把 <b>RM30</b> 捐给灾民后，还剩多少钱？", "answer": "RM50", "display": "RM50", "solution": "RM80 − RM30 = RM50。"},
                    {"id": "s2t4-p9-Q12", "num": "12", "type": "decimal", "prompt": "拉曼原有 <b>RM23.50</b>。后来，奶奶给他 <b>RM5.50</b>。拉曼共有多少钱？", "answer": "RM29", "display": "RM29", "solution": "RM23.50 + RM5.50 = RM29.00 = RM29。"},
                    {"id": "s2t4-p9-Q13", "num": "13", "type": "decimal", "prompt": "一碟炒面的价格是 <b>RM4</b>，一片印度煎饼的价格则是 <b>80 sen</b>。一碟炒面比一片印度煎饼贵多少？", "answer": "RM3.20", "display": "RM3.20", "solution": "RM4.00 − RM0.80 = RM3.20。"},
                    {"id": "s2t4-p9-Q14", "num": "14", "type": "decimal", "prompt": "一本词典的价格是 <b>RM58</b>。立行有 <b>RM38.50</b>。他还需多少钱才可买词典？", "answer": "RM19.50", "display": "RM19.50", "solution": "RM58.00 − RM38.50 = RM19.50。"},
                    {"id": "s2t4-p9-Q15", "num": "15", "type": "decimal", "prompt": "伟杰有 <b>RM100</b>。他买了一个 <b>RM83.90</b> 的手表后，还剩多少钱？", "answer": "RM16.10", "display": "RM16.10", "solution": "RM100.00 − RM83.90 = RM16.10。"},
                ],
            },
        ],
    },
    # ===================== PAGE 10 (第8课 Q16-Q20) =====================
    {
        "page": 10,
        "module": "m2",
        "title": "第 10 页 · 第 8 课 钱币强化（第 16–20 题）",
        "sections": [
            {
                "code": "第8课",
                "title": "综合购物与找钱应用题（第 16–20 题）",
                "skill": "多步钱币应用题",
                "questions": [
                    {"id": "s2t4-p10-Q16", "num": "16", "type": "decimal", "prompt": "两个书包的价格分别是 <b>RM39.90</b> 和 <b>RM82.50</b>。它们的价格相差多少？", "answer": "RM42.60", "display": "RM42.60", "solution": "RM82.50 − RM39.90 = RM42.60。"},
                    {"id": "s2t4-p10-Q17", "num": "17", "type": "decimal", "prompt": "一个篮球的价格是 <b>RM52.75</b>。沙立给店员一张 <b>RM100</b>。店员须找回多少钱？", "answer": "RM47.25", "display": "RM47.25", "solution": "RM100.00 − RM52.75 = RM47.25。"},
                    {"id": "s2t4-p10-Q18", "num": "18", "type": "text", "prompt": "两种糕点价格：<b>九层糕每块 70 sen</b>，<b>咖喱角每个 80 sen</b>。蒂薇买 <b>2 个咖喱角</b>和 <b>1 块九层糕</b>。她须付多少令吉多少仙？（请以文字作答）", "answers": ["二令吉三十仙", "RM2.30", "两令吉三十仙"], "placeholder": "例如：二令吉三十仙", "solution": "80 sen + 80 sen + 70 sen = 230 sen = RM2.30 → 二令吉三十仙。"},
                    {"id": "s2t4-p10-Q19", "num": "19", "type": "decimal", "prompt": "丽芳买了三件文具：<b>铅笔 90 sen</b>，<b>水瓶 RM10</b>，<b>作业簿 RM3.40</b>。她须付多少钱？", "answer": "RM14.30", "display": "RM14.30", "solution": "RM0.90 + RM10.00 + RM3.40 = RM14.30。"},
                    {"id": "s2t4-p10-Q20", "num": "20", "type": "decimal", "prompt": "哥哥有 <b>RM32.80</b>。姐姐的钱比哥哥多 <b>RM12.50</b>。两人一共有多少钱？", "answer": "RM78.10", "display": "RM78.10", "solution": "姐姐有 RM32.80 + RM12.50 = RM45.30；两人共有 RM32.80 + RM45.30 = RM78.10。"},
                ],
            },
        ],
    },
    # ===================== PAGE 11 (练习四 币值的乘法) =====================
    {
        "page": 11,
        "module": "m3",
        "title": "第 11 页 · 练习四 币值的乘法（A 乘一乘）",
        "sections": [
            {
                "code": "A",
                "title": "乘一乘（学习标准 4.4.1：进行积在 RM100 以内的乘法）。",
                "skill": "币值的乘法",
                "stimulus": "<div style='display:flex;flex-wrap:wrap;gap:12px;font-weight:800;'><span>🍜 炒面：RM4</span><span>🥛 牛奶：RM2</span><span>🥟 咖喱角：RM1</span><span>🍹 果汁：RM3</span></div>",
                "questions": [
                    {"id": "s2t4-p11-A1", "num": "1", "type": "decimal", "prompt": "<b>3 × 🥛牛奶 (RM2) =</b>", "answer": "RM6", "display": "RM6", "solution": "3 × RM2 = RM6。"},
                    {"id": "s2t4-p11-A2", "num": "2", "type": "decimal", "prompt": "<b>7 × 🍜炒面 (RM4) =</b>", "answer": "RM28", "display": "RM28", "solution": "7 × RM4 = RM28。"},
                    {"id": "s2t4-p11-A3", "num": "3", "type": "decimal", "prompt": "<b>4 × 🍹果汁 (RM3) =</b>", "answer": "RM12", "display": "RM12", "solution": "4 × RM3 = RM12。"},
                    {"id": "s2t4-p11-A4", "num": "4", "type": "decimal", "prompt": "<b>6 × 🍹果汁 (RM3) =</b>", "answer": "RM18", "display": "RM18", "solution": "6 × RM3 = RM18。"},
                    {"id": "s2t4-p11-A5", "num": "5", "type": "decimal", "prompt": "<b>2 × 🥟咖喱角 (RM1) =</b>", "answer": "RM2", "display": "RM2", "solution": "2 × RM1 = RM2。"},
                    {"id": "s2t4-p11-A6", "num": "6", "type": "decimal", "prompt": "<b>9 × 🥛牛奶 (RM2) =</b>", "answer": "RM18", "display": "RM18", "solution": "9 × RM2 = RM18。"},
                ],
            },
        ],
    },
    # ===================== PAGE 12 (练习五 A-B 币值的除法) =====================
    {
        "page": 12,
        "module": "m3",
        "title": "第 12 页 · 练习五 币值的除法（A 连一连 · B 写商为 4 的除法算式）",
        "sections": [
            {
                "code": "A",
                "title": "除一除，连一连（学习标准 4.5.1：进行 RM100 以内的除法）。",
                "skill": "表内除法配对",
                "questions": [
                    {
                        "id": "s2t4-p12-A1",
                        "num": "1–6",
                        "type": "matching",
                        "prompt": "把每个除法算式与正确的商连一连：",
                        "left": ["1. 35 ÷ 5 =", "2. 50 ÷ 10 =", "3. 12 ÷ 2 =", "4. 60 ÷ 6 =", "5. 32 ÷ 4 =", "6. 27 ÷ 3 ="],
                        "right": ["8", "6", "9", "5", "10", "7"],
                        "answers": [5, 3, 1, 4, 0, 2],
                        "solution": "35÷5=7，50÷10=5，12÷2=6，60÷6=10，32÷4=8，27÷3=9。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "根据商，写出除法算式。（KBAT 创造 · i-THINK 圆圈图）",
                "skill": "构造商相同的除法算式",
                "questions": [
                    {
                        "id": "s2t4-p12-B1",
                        "num": "B",
                        "type": "multi_text",
                        "prompt": "圆圈图中心为「<b>商：4</b>」，范例已给出 <b>16 ÷ 4 = 4</b>。请再写出 <b>3 个</b>商为 4 的除法算式：",
                        "fields": [
                            {"label": "算式 1", "answers": ["8÷2=4", "12÷3=4", "20÷5=4", "24÷6=4", "28÷7=4", "32÷8=4", "36÷9=4", "40÷10=4", "4÷1=4", "8/2=4", "12/3=4", "20/5=4", "24/6=4", "28/7=4", "32/8=4", "36/9=4", "40/10=4"]},
                            {"label": "算式 2", "answers": ["12÷3=4", "8÷2=4", "20÷5=4", "24÷6=4", "28÷7=4", "32÷8=4", "36÷9=4", "40÷10=4", "4÷1=4", "12/3=4", "8/2=4", "20/5=4", "24/6=4", "28/7=4", "32/8=4", "36/9=4", "40/10=4"]},
                            {"label": "算式 3", "answers": ["20÷5=4", "8÷2=4", "12÷3=4", "24÷6=4", "28÷7=4", "32÷8=4", "36÷9=4", "40÷10=4", "4÷1=4", "20/5=4", "8/2=4", "12/3=4", "24/6=4", "28/7=4", "32/8=4", "36/9=4", "40/10=4"]},
                        ],
                        "solution": "官方参考答案：8 ÷ 2 = 4，12 ÷ 3 = 4，20 ÷ 5 = 4（亦接受 24÷6=4, 28÷7=4, 32÷8=4, 36÷9=4, 40÷10=4 等）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 13 (练习五 C-D 钱币除法) =====================
    {
        "page": 13,
        "module": "m3",
        "title": "第 13 页 · 练习五 币值的除法（C 算币值再求商 · D 圈出正确钱币组合）",
        "sections": [
            {
                "code": "C",
                "title": "写出钱币组合的币值，再计算其商。",
                "skill": "钱币组合与除法",
                "questions": [
                    {"id": "s2t4-p13-C1", "num": "1", "type": "multi_text", "prompt": f"先算出总币值，再除以 6：{svg_myr_money(notes=[5, 5, 5, 5, 1, 1, 1, 1])}", "fields": [{"label": "总币值", "answers": _rm_ans(24)}, {"label": "÷ 6 =", "answers": _rm_ans(4)}], "solution": "4 张 RM5 + 4 张 RM1 = RM24；RM24 ÷ 6 = RM4。"},
                    {"id": "s2t4-p13-C2", "num": "2", "type": "multi_text", "prompt": f"先算出总币值，再除以 7：{svg_myr_money(notes=[50, 1, 1, 1, 1, 1, 1])}", "fields": [{"label": "总币值", "answers": _rm_ans(56)}, {"label": "÷ 7 =", "answers": _rm_ans(8)}], "solution": "1 张 RM50 + 6 张 RM1 = RM56；RM56 ÷ 7 = RM8。"},
                    {"id": "s2t4-p13-C3", "num": "3", "type": "multi_text", "prompt": f"先算出总币值，再除以 3：{svg_myr_money(notes=[5, 5, 5, 1, 1, 1])}", "fields": [{"label": "总币值", "answers": _rm_ans(18)}, {"label": "÷ 3 =", "answers": _rm_ans(6)}], "solution": "3 张 RM5 + 3 张 RM1 = RM18；RM18 ÷ 3 = RM6。"},
                    {"id": "s2t4-p13-C4", "num": "4", "type": "multi_text", "prompt": f"先算出总币值，再除以 8：{svg_myr_money(notes=[10, 10, 10, 10, 1, 1, 1, 1, 1, 1, 1, 1])}", "fields": [{"label": "总币值", "answers": _rm_ans(48)}, {"label": "÷ 8 =", "answers": _rm_ans(6)}], "solution": "4 张 RM10 + 8 张 RM1 = RM48；RM48 ÷ 8 = RM6。"},
                ],
            },
            {
                "code": "D",
                "title": "除一除，然后选出正确的钱币组合。",
                "skill": "钱币除法与凑币组合",
                "questions": [
                    {
                        "id": "s2t4-p13-D1",
                        "num": "1",
                        "type": "choice_and_proof",
                        "prompt": f"计算 <b>RM28 ÷ 4 =</b>，并从图中纸币（3张 RM5、3张 RM1）选出对应的钱币组合：{svg_myr_money(notes=[5, 5, 5, 1, 1, 1])}",
                        "fields": [{"label": "商 (RM)", "answer": "7"}],
                        "choice_label": "对应钱币组合：",
                        "options": ["1 张 RM5 + 2 张 RM1", "2 张 RM5 + 1 张 RM1", "1 张 RM5 + 3 张 RM1"],
                        "choice_answer": "1 张 RM5 + 2 张 RM1",
                        "solution": "RM28 ÷ 4 = RM7，对应 1 张 RM5 + 2 张 RM1。",
                    },
                    {
                        "id": "s2t4-p13-D2",
                        "num": "2",
                        "type": "choice_and_proof",
                        "prompt": f"计算 <b>RM30 ÷ 6 =</b>，并从图中纸币（6张 RM1）选出对应的钱币组合：{svg_myr_money(notes=[1, 1, 1, 1, 1, 1])}",
                        "fields": [{"label": "商 (RM)", "answer": "5"}],
                        "choice_label": "对应钱币组合：",
                        "options": ["4 张 RM1", "5 张 RM1", "6 张 RM1"],
                        "choice_answer": "5 张 RM1",
                        "solution": "RM30 ÷ 6 = RM5，对应 5 张 RM1。",
                    },
                    {
                        "id": "s2t4-p13-D3",
                        "num": "3",
                        "type": "choice_and_proof",
                        "prompt": f"计算 <b>RM64 ÷ 8 =</b>，并从图中钱币（2张 RM5、2张 RM1、3枚 50sen）选出对应的钱币组合：{svg_myr_money(notes=[5, 5, 1, 1], coins=[50, 50, 50])}",
                        "fields": [{"label": "商 (RM)", "answer": "8"}],
                        "choice_label": "对应钱币组合：",
                        "options": ["1 张 RM5 + 2 张 RM1 + 2 枚 50 sen", "1 张 RM5 + 2 张 RM1 + 1 枚 50 sen", "2 张 RM5 + 1 张 RM1"],
                        "choice_answer": "1 张 RM5 + 2 张 RM1 + 2 枚 50 sen",
                        "solution": "RM64 ÷ 8 = RM8，对应 1 张 RM5 + 2 张 RM1 + 2 枚 50 sen（= RM5 + RM2 + RM1 = RM8）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 14 (练习六 有效地管理钱财) =====================
    {
        "page": 14,
        "module": "m3",
        "title": "第 14 页 · 练习六 有效地管理钱财（汉文的储蓄与消费记录表）",
        "sections": [
            {
                "code": "练习六",
                "title": "根据汉文的储蓄与消费，完成下表。（学习标准 4.6.1）",
                "skill": "记录零用、储蓄与消费",
                "stimulus": (
                    "<b>汉文的日记：</b>从 2022 年 8 月 1 日开始，妈妈每天给我的零用是 <b>RM3.00</b>。"
                    "上月结存为 <b>RM75.00</b>。8 月 1 日买蛋糕花了 RM1.00，当日储蓄 RM2.00。"
                    "<br><b>食堂价格：</b>🍞 面包 <b>90 sen (RM0.90)</b> · 🍰 蛋糕 <b>RM1.00</b> · 🍜 炒面 <b>RM1.50</b> · 🍛 椰浆饭 <b>RM1.20</b> · 🍳 炒饭 <b>RM2.50</b>。"
                ),
                "questions": [
                    {
                        "id": "s2t4-p14-T1",
                        "num": "1–6",
                        "type": "data_table",
                        "prompt": "完成第 1–6 行记录（输入如 RM3.00 或 3.00）：",
                        "headers": ["日期", "a 经济来源(零用)", "b 储蓄", "消费项目", "c 消费金额"],
                        "rows": [
                            {"label": "1. 2/8/2022", "cells": [{"answers": _rm_ans(3.00)}, {"answers": _rm_ans(1.80)}, {"fixed": "椰浆饭"}, {"answers": _rm_ans(1.20)}]},
                            {"label": "2. 3/8/2022", "cells": [{"answers": _rm_ans(3.00)}, {"answers": _rm_ans(2.10)}, {"fixed": "面包"}, {"answers": _rm_ans(0.90)}]},
                            {"label": "3. 4/8/2022", "cells": [{"answers": _rm_ans(3.00)}, {"answers": _rm_ans(0.50)}, {"fixed": "炒饭"}, {"answers": _rm_ans(2.50)}]},
                            {"label": "4. 5/8/2022", "cells": [{"answers": _rm_ans(3.00)}, {"answers": _rm_ans(1.50)}, {"fixed": "炒面"}, {"answers": _rm_ans(1.50)}]},
                            {"label": "5. 8/8/2022", "cells": [{"answers": _rm_ans(3.00)}, {"answers": _rm_ans(1.80)}, {"fixed": "椰浆饭"}, {"answers": _rm_ans(1.20)}]},
                            {"label": "6. 9/8/2022", "cells": [{"answers": _rm_ans(3.00)}, {"answers": _rm_ans(2.00)}, {"fixed": "蛋糕"}, {"answers": _rm_ans(1.00)}]},
                        ],
                        "solution": "每天零用 RM3.00，储蓄 = RM3.00 − 消费。1: 1.80/1.20；2: 2.10/0.90；3: 0.50/2.50；4: 1.50/1.50；5: 1.80/1.20；6: 2.00/1.00。",
                    },
                    {
                        "id": "s2t4-p14-T2",
                        "num": "7–12",
                        "type": "data_table",
                        "prompt": "完成第 7–11 行及第 12 行<b>总计</b>（提示：总计包含 1/8 上月结存 RM75.00 与 1/8 零用 RM3.00 / 储蓄 RM2.00 / 消费 RM1.00）：",
                        "headers": ["日期", "a 经济来源(零用)", "b 储蓄", "消费项目", "c 消费金额"],
                        "rows": [
                            {"label": "7. 10/8/2022", "cells": [{"answers": _rm_ans(3.00)}, {"answers": _rm_ans(0.50)}, {"fixed": "炒饭"}, {"answers": _rm_ans(2.50)}]},
                            {"label": "8. 11/8/2022", "cells": [{"answers": _rm_ans(3.00)}, {"answers": _rm_ans(2.10)}, {"fixed": "面包"}, {"answers": _rm_ans(0.90)}]},
                            {"label": "9. 12/8/2022", "cells": [{"answers": _rm_ans(3.00)}, {"answers": _rm_ans(1.50)}, {"fixed": "炒面"}, {"answers": _rm_ans(1.50)}]},
                            {"label": "10. 15/8/2022", "cells": [{"answers": _rm_ans(3.00)}, {"answers": _rm_ans(0.50)}, {"fixed": "炒饭"}, {"answers": _rm_ans(2.50)}]},
                            {"label": "11. 16/8/2022", "cells": [{"answers": _rm_ans(3.00)}, {"answers": _rm_ans(2.10)}, {"fixed": "面包"}, {"answers": _rm_ans(0.90)}]},
                            {"label": "12. 总计", "cells": [{"answers": _rm_ans(36.00)}, {"answers": _rm_ans(93.40)}, {"fixed": "合计"}, {"answers": _rm_ans(17.60)}]},
                        ],
                        "solution": "12 天零用总计 = 12 × RM3.00 = RM36.00；储蓄总计 = 上月结存 RM75.00 + 12 天储蓄 RM18.40 = RM93.40；消费总计 = RM17.60。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 15 (练习七 Q1-Q3 解决问题) =====================
    {
        "page": 15,
        "module": "m3",
        "title": "第 15 页 · 练习七 解决问题（第 1–3 题）",
        "sections": [
            {
                "code": "练习七",
                "title": "解答应用题（学习标准 4.7.1 · 第 1–3 题）。",
                "skill": "钱币储蓄与消费问题",
                "questions": [
                    {"id": "s2t4-p15-Q1", "num": "1", "type": "number", "prompt": "（KBAT 应用）哥哥想购买一辆价格为 <b>RM79.90</b> 的自行车。如果哥哥每个月存 <b>RM10</b>，他需要多少个月才有足够的钱购买自行车？", "answer": "8", "unit": "个月", "display": "8 个月", "solution": "7 个月只有 RM70（不够）；8 × RM10 = RM80 > RM79.90 → 需要 8 个月。"},
                    {"id": "s2t4-p15-Q2", "num": "2", "type": "decimal", "prompt": "小琪花了 <b>RM12</b> 买蛋糕，又花了 <b>RM30</b> 买一条裙子后，还剩下 <b>RM23</b>。她原有多少钱？", "answer": "RM65", "display": "RM65", "solution": "RM12 + RM30 + RM23 = RM65。"},
                    {"id": "s2t4-p15-Q3", "num": "3", "type": "decimal", "prompt": "美玲原有 <b>RM40</b>。她买了三样文具：<b>笔记本 RM3.90</b>、<b>削笔机 RM15.70</b>、<b>水彩盒 RM12.50</b>。她还剩下多少钱？", "answer": "RM7.90", "display": "RM7.90", "solution": "共花 RM3.90 + RM15.70 + RM12.50 = RM32.10；还剩 RM40.00 − RM32.10 = RM7.90。"},
                ],
            },
        ],
    },
    # ===================== PAGE 16 (练习七 Q4-Q6 解决问题) =====================
    {
        "page": 16,
        "module": "m3",
        "title": "第 16 页 · 练习七 解决问题（第 4–6 题）",
        "sections": [
            {
                "code": "练习七",
                "title": "解答应用题（第 4–6 题）。",
                "skill": "钱币乘除法与生活决策",
                "questions": [
                    {"id": "s2t4-p16-Q4", "num": "4", "type": "number", "prompt": "一个文具盒的价格是 <b>RM5</b>。陈老师付了 <b>RM45</b> 购买几个文具盒。他购买了多少个文具盒？", "answer": "9", "unit": "个", "display": "9 个", "solution": "RM45 ÷ RM5 = 9 个。"},
                    {"id": "s2t4-p16-Q5", "num": "5", "type": "decimal", "prompt": "（KBAT 应用）妹妹每天储蓄 <b>RM2</b>。<b>一个星期</b>后，妹妹共储蓄了多少钱？", "answer": "RM14", "display": "RM14", "solution": "一个星期 = 7 天；7 × RM2 = RM14。"},
                    {
                        "id": "s2t4-p16-Q6a",
                        "num": "6(a)",
                        "type": "choice_and_proof",
                        "prompt": "（KBAT 评价）一条连衣裙的价格是 <b>RM68</b>。美美有一张 <b>RM50</b>，爸爸再给了她一张 <b>RM20</b>。她的钱足够购买这条连衣裙吗？",
                        "choice_label": "结论：",
                        "options": ["足够", "不足够"],
                        "choice_answer": "足够",
                        "fields": [{"label": "美美共有 (RM)", "answer": "70"}],
                        "solution": "RM50 + RM20 = RM70，RM70 比 RM68 多，所以足够。",
                    },
                    {
                        "id": "s2t4-p16-Q6b",
                        "num": "6(b)",
                        "type": "choice_and_proof",
                        "prompt": "（KBAT 分析）承上题：美美还欠还是还剩多少钱？",
                        "choice_label": "情况：",
                        "options": ["还剩", "还欠"],
                        "choice_answer": "还剩",
                        "fields": [{"label": "金额 (RM)", "answer": "2"}],
                        "solution": "RM70 − RM68 = RM2 → 还剩 RM2。",
                    },
                ],
            },
        ],
    },
]


def verify():
    # Exact cent-level integer arithmetic verification
    assert (50 + 10 + 5 + 1) * 100 + (50 + 20 + 10) == 6680
    assert (50 + 10 + 10 + 5 + 5) * 100 + (50 + 20 * 3 + 5) == 8115
    assert (10 + 5 * 3 + 1 * 2) * 100 + (50 * 2 + 20 + 10 * 4) == 2860
    assert (50 + 5 * 2 + 1 * 3) * 100 + (50 * 3 + 20 + 10 * 4 + 5) == 6515
    assert 3769 + 3975 == 7744
    assert 3395 + 2885 == 6280 and 6280 + 3240 == 9520
    assert 8005 - 3670 == 4335
    assert 6290 - 2840 == 3450 and 3450 - 3425 == 25
    assert 4055 - 2860 == 1195 and 1195 - 1040 == 155
    assert 1840 + 1270 + 2420 == 5530 and 4800 - 3690 == 1110 and 5640 - 2870 == 2770 and 1540 - 890 == 650
    assert 4500 - 1240 - 820 == 2440 and 5980 + 1250 == 7230 and 6000 - 5280 == 720 and 8460 - 1290 == 7170
    assert 1520 + 5580 == 7100 and 3280 + (3280 + 1250) == 7810
    # Ledger (练习六) verification
    spending = [100, 120, 90, 250, 150, 120, 100, 250, 90, 150, 250, 90]
    savings = [300 - s for s in spending]
    assert len(spending) == 12
    assert 12 * 300 == 3600
    assert sum(spending) == 1760
    assert 7500 + sum(savings) == 9340
    # 练习七 verification
    assert 8 * 10 == 80 > 79.90 and 12 + 30 + 23 == 65 and 4000 - (390 + 1570 + 1250) == 790
    assert 45 // 5 == 9 and 7 * 2 == 14 and 50 + 20 == 70 and 70 - 68 == 2
    assert len(PAGES) == 16
    seen = set()
    for p in PAGES:
        for s in p["sections"]:
            for q in s["questions"]:
                assert q["id"] not in seen, f"Duplicate qid: {q['id']}"
                seen.add(q["id"])
    print(f"[OK] S2 MM V2 Topic 4 verified: {len(PAGES)} pages, {len(seen)} interactive questions!")


if __name__ == "__main__":
    verify()
