# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 MM V1 Topic 2.2: 1000 以内的减法 (All 13 Workbook Pages)."""
from svg_helpers import svg_abacus, svg_blocks, svg_number_line


def _vsub(a, b):
    """Render a crisp vertical subtraction layout matching the workbook."""
    sa = f"{a:>4}"
    sb = f"{b:>4}"
    return (
        "<div style='display:inline-block;margin:6px 0 2px;padding:8px 16px;"
        "background:#fffbeb;border:1.5px solid #fde68a;border-radius:10px;"
        "font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:1.08rem;"
        "font-weight:800;line-height:1.45;color:#0f172a;letter-spacing:0.12em;'>"
        f"<div style='text-align:right;white-space:pre;'>  {sa}</div>"
        f"<div style='text-align:right;white-space:pre;border-bottom:2px solid #0f172a;padding-bottom:2px;'>− {sb}</div>"
        "<div style='text-align:right;color:#d97706;padding-top:2px;'>?</div>"
        "</div>"
    )


def _vsub3(a, b, c):
    """Render a 3-number stacked vertical subtraction layout matching Page 3 (F & G)."""
    sa = f"{a:>4}"
    sb = f"{b:>4}"
    sc = f"{c:>4}"
    return (
        "<div style='display:inline-block;margin:6px 0 2px;padding:8px 16px;"
        "background:#fffbeb;border:1.5px solid #fde68a;border-radius:10px;"
        "font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:1.05rem;"
        "font-weight:800;line-height:1.45;color:#0f172a;letter-spacing:0.12em;'>"
        f"<div style='text-align:right;white-space:pre;'>  {sa}</div>"
        f"<div style='text-align:right;white-space:pre;border-bottom:2px solid #0f172a;padding-bottom:2px;'>− {sb}</div>"
        "<div style='text-align:right;color:#d97706;padding:2px 0;'>(  ①  )</div>"
        f"<div style='text-align:right;white-space:pre;border-bottom:2px solid #0f172a;padding-bottom:2px;'>− {sc}</div>"
        "<div style='text-align:right;color:#b45309;padding-top:2px;'>②</div>"
        "</div>"
    )


def _flow_row(items, arrow="→"):
    """Place SVG visuals side-by-side connected by arrows."""
    parts = []
    for idx, item in enumerate(items):
        if idx > 0:
            parts.append(
                f"<span style='font-size:1.35rem;font-weight:900;color:#b45309;align-self:center;'>{arrow}</span>"
            )
        parts.append(f"<div style='display:inline-flex;align-items:center;'>{item}</div>")
    return f"<div style='display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:8px 0;'>{''.join(parts)}</div>"


def _cards(*nums):
    """Render number cards matching the workbook."""
    chips = "".join(
        "<span style='display:inline-block;padding:6px 16px;margin:4px 6px 4px 0;"
        "border-radius:10px;background:#fef3c7;border:2px solid #d97706;"
        f"font-weight:900;font-size:1.1rem;color:#78350f;'>{n}</span>"
        for n in nums
    )
    return f"<div style='margin:6px 0;'>{chips}</div>"


META = {
    "id": "s2-mm-v1-t2-2",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "MM",
    "subject_zh": "数学",
    "volume": "V1",
    "topic_num": "2.2",
    "title_zh": "单元 2.2：1000 以内的减法",
    "title_en": "Topic 2.2: Subtraction within 1000",
    "subtitle": "CW Tuition Centre · S2 MM V1 完整互动练习册（含借位竖式实验室 · 全部页面与题目）",
    "accent": "#d97706",
    "accent_dark": "#b45309",
    "accent_soft": "#fffbeb",
    "drive_source_url": "https://drive.google.com/file/d/16LZJ7GgYpgxlyED4-r4lA1x95quFOYs8/view",
    "lab_type": "s2_add_sub",
    "modules": [
        {"id": "m1", "label": "Module 1 · 测验 3（第 1–5 页）", "pages": [1, 2, 3, 4, 5]},
        {"id": "m2", "label": "Module 2 · 练习 3（第 6–9 页）", "pages": [6, 7, 8, 9]},
        {"id": "m3", "label": "Module 3 · 第 3 课强化（第 10–13 页）", "pages": [10, 11, 12, 13]},
    ],
}

_MATCH_B_OPTS = ["725 − 125", "998 − 345", "617 − 88", "700 − 344", "619 − 84"]

PAGES = [
    # ===================== PAGE 1 (测验 3 A-C · slide_02) =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 测验 3（A 不借位减法 · B 借位减法 · C 算珠盘）",
        "sections": [
            {
                "code": "A",
                "title": "减一减。（不借位）[6 × 1 分]",
                "skill": "不借位减法",
                "questions": [
                    {"id": "s2t22-p1-A1", "num": "1", "type": "number", "prompt": f"计算以下减法：{_vsub(698, 6)}", "answer": "692", "display": "692", "solution": "个位 8 − 6 = 2，十位 9、百位 6 不变 → 698 − 6 = 692。"},
                    {"id": "s2t22-p1-A2", "num": "2", "type": "number", "prompt": f"计算以下减法：{_vsub(473, 42)}", "answer": "431", "display": "431", "solution": "个位 3 − 2 = 1，十位 7 − 4 = 3，百位 4 → 473 − 42 = 431。"},
                    {"id": "s2t22-p1-A3", "num": "3", "type": "number", "prompt": f"计算以下减法：{_vsub(386, 123)}", "answer": "263", "display": "263", "solution": "个位 6 − 3 = 3，十位 8 − 2 = 6，百位 3 − 1 = 2 → 386 − 123 = 263。"},
                    {"id": "s2t22-p1-A4", "num": "4", "type": "number", "prompt": f"计算以下减法：{_vsub(708, 203)}", "answer": "505", "display": "505", "solution": "个位 8 − 3 = 5，十位 0 − 0 = 0，百位 7 − 2 = 5 → 708 − 203 = 505。"},
                    {"id": "s2t22-p1-A5", "num": "5", "type": "number", "prompt": f"计算以下减法：{_vsub(547, 404)}", "answer": "143", "display": "143", "solution": "个位 7 − 4 = 3，十位 4 − 0 = 4，百位 5 − 4 = 1 → 547 − 404 = 143。"},
                    {"id": "s2t22-p1-A6", "num": "6", "type": "number", "prompt": f"计算以下减法：{_vsub(895, 294)}", "answer": "601", "display": "601", "solution": "个位 5 − 4 = 1，十位 9 − 9 = 0，百位 8 − 2 = 6 → 895 − 294 = 601。"},
                ],
            },
            {
                "code": "B",
                "title": "减减看。（借位）[6 × 1 分]",
                "skill": "借位减法",
                "questions": [
                    {"id": "s2t22-p1-B1", "num": "1", "type": "number", "prompt": f"计算以下借位减法：{_vsub(423, 8)}", "answer": "415", "display": "415", "solution": "个位 3 不够减 8，向十位借 1：13 − 8 = 5，十位剩 1，百位 4 → 423 − 8 = 415。"},
                    {"id": "s2t22-p1-B2", "num": "2", "type": "number", "prompt": f"计算以下借位减法：{_vsub(749, 89)}", "answer": "660", "display": "660", "solution": "个位 9 − 9 = 0；十位 4 不够减 8，向百位借 1：14 − 8 = 6，百位剩 6 → 749 − 89 = 660。"},
                    {"id": "s2t22-p1-B3", "num": "3", "type": "number", "prompt": f"计算以下借位减法：{_vsub(524, 292)}", "answer": "232", "display": "232", "solution": "个位 4 − 2 = 2；十位 12 − 9 = 3（向百位借 1）；百位 4 − 2 = 2 → 524 − 292 = 232。"},
                    {"id": "s2t22-p1-B4", "num": "4", "type": "number", "prompt": f"计算以下借位减法：{_vsub(805, 248)}", "answer": "557", "display": "557", "solution": "连续借位：805 拆作 7 个百 + 9 个十 + 15 个一；15 − 8 = 7，9 − 4 = 5，7 − 2 = 5 → 557。"},
                    {"id": "s2t22-p1-B5", "num": "5", "type": "number", "prompt": f"计算以下借位减法：{_vsub(376, 169)}", "answer": "207", "display": "207", "solution": "个位 16 − 9 = 7（向十位借 1）；十位 6 − 6 = 0；百位 3 − 1 = 2 → 376 − 169 = 207。"},
                    {"id": "s2t22-p1-B6", "num": "6", "type": "number", "prompt": f"计算以下借位减法：{_vsub(641, 593)}", "answer": "48", "display": "48", "solution": "个位 11 − 3 = 8；十位 13 − 9 = 4；百位 5 − 5 = 0 → 641 − 593 = 48。"},
                ],
            },
            {
                "code": "C",
                "title": "用算珠盘上涂色，以显示差数。[2 × 2 分]",
                "skill": "算珠盘表示差数",
                "questions": [
                    {
                        "id": "s2t22-p1-C1",
                        "num": "1",
                        "type": "number",
                        "prompt": f"先算出差数，再核对算珠盘表示：<b>435 − 124 = <span class='eq-box'>?</span></b>{svg_abacus(4, 3, 5, cols=6, caption='被减数 435（请减去 124）')}",
                        "answer": "311",
                        "display": "311",
                        "solution": f"435 − 124 = 311（百位下 3 颗、十位下 1 颗、个位下 1 颗）。<br>{svg_abacus(3, 1, 1, cols=6, caption='差数 311 的算珠盘答案')}",
                    },
                    {
                        "id": "s2t22-p1-C2",
                        "num": "2",
                        "type": "number",
                        "prompt": f"先算出差数，再核对算珠盘表示：<b>509 − 217 = <span class='eq-box'>?</span></b>{svg_abacus(5, 0, 9, cols=6, caption='被减数 509（请减去 217）')}",
                        "answer": "292",
                        "display": "292",
                        "solution": f"509 − 217 = 292（百位下 2 颗、十位上 1 下 4 颗 = 9、个位下 2 颗）。<br>{svg_abacus(2, 9, 2, cols=6, caption='差数 292 的算珠盘答案')}",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 2 (测验 3 D-E · slide_03) =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 测验 3（D 竖式减法 · E 填空格）",
        "sections": [
            {
                "code": "D",
                "title": "以竖式做减法。[6 × 2 分]",
                "skill": "竖式减法",
                "questions": [
                    {"id": "s2t22-p2-D1", "num": "1", "type": "number", "prompt": f"<b>498 − 32 = <span class='eq-box'>?</span></b>{_vsub(498, 32)}", "answer": "466", "display": "466", "solution": "498 − 32 = 466（不借位）。"},
                    {"id": "s2t22-p2-D2", "num": "2", "type": "number", "prompt": "<b>657 − 125 = <span class='eq-box'>?</span></b>", "answer": "532", "display": "532", "solution": "个位 7 − 5 = 2，十位 5 − 2 = 3，百位 6 − 1 = 5 → 657 − 125 = 532。"},
                    {"id": "s2t22-p2-D3", "num": "3", "type": "number", "prompt": "<b>597 − 69 = <span class='eq-box'>?</span></b>", "answer": "528", "display": "528", "solution": "个位 17 − 9 = 8（向十位借 1），十位 8 − 6 = 2，百位 5 → 597 − 69 = 528。"},
                    {"id": "s2t22-p2-D4", "num": "4", "type": "number", "prompt": "<b>324 − 18 = <span class='eq-box'>?</span></b>", "answer": "306", "display": "306", "solution": "个位 14 − 8 = 6（向十位借 1），十位 1 − 1 = 0，百位 3 → 324 − 18 = 306。"},
                    {"id": "s2t22-p2-D5", "num": "5", "type": "number", "prompt": "<b>706 − 294 = <span class='eq-box'>?</span></b>", "answer": "412", "display": "412", "solution": "个位 6 − 4 = 2；十位 10 − 9 = 1（向百位借 1）；百位 6 − 2 = 4 → 706 − 294 = 412。"},
                    {"id": "s2t22-p2-D6", "num": "6", "type": "number", "prompt": "<b>825 − 378 = <span class='eq-box'>?</span></b>", "answer": "447", "display": "447", "solution": "个位 15 − 8 = 7；十位 11 − 7 = 4；百位 7 − 3 = 4 → 825 − 378 = 447。"},
                ],
            },
            {
                "code": "E",
                "title": "把正确的数目填入空格里。[4 × 2 分]",
                "skill": "减法未知数",
                "questions": [
                    {"id": "s2t22-p2-E1", "num": "1", "type": "number", "prompt": "<b>648 − <span class='eq-box'>?</span> = 312</b>", "answer": "336", "display": "336", "solution": "求减数：减数 = 被减数 − 差 = 648 − 312 = 336。"},
                    {"id": "s2t22-p2-E2", "num": "2", "type": "number", "prompt": "<b>164 − <span class='eq-box'>?</span> = 90</b>", "answer": "74", "display": "74", "solution": "求减数：164 − 90 = 74。"},
                    {"id": "s2t22-p2-E3", "num": "3", "type": "number", "prompt": "<b><span class='eq-box'>?</span> − 107 = 843</b>", "answer": "950", "display": "950", "solution": "求被减数：被减数 = 差 + 减数 = 843 + 107 = 950。"},
                    {"id": "s2t22-p2-E4", "num": "4", "type": "number", "prompt": "<b><span class='eq-box'>?</span> − 342 = 492</b>", "answer": "834", "display": "834", "solution": "求被减数：492 + 342 = 834。"},
                ],
            },
        ],
    },
    # ===================== PAGE 3 (测验 3 F-G · slide_04) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 测验 3（F 不借位连减 · G 借位连减）",
        "sections": [
            {
                "code": "F",
                "title": "连减法。（不借位）[6 × 2 分]",
                "skill": "不借位连减法",
                "questions": [
                    {
                        "id": "s2t22-p3-F1",
                        "num": "1",
                        "type": "multi_number",
                        "prompt": f"依次填入括号 ① 和最终差数 ②：{_vsub3(343, 21, 12)}",
                        "fields": [{"label": "① 343 − 21 =", "answer": "322"}, {"label": "② 再 − 12 =", "answer": "310"}],
                        "solution": "第一步：343 − 21 = 322；第二步：322 − 12 = 310。",
                    },
                    {
                        "id": "s2t22-p3-F2",
                        "num": "2",
                        "type": "multi_number",
                        "prompt": f"依次填入括号 ① 和最终差数 ②：{_vsub3(478, 32, 43)}",
                        "fields": [{"label": "① 478 − 32 =", "answer": "446"}, {"label": "② 再 − 43 =", "answer": "403"}],
                        "solution": "第一步：478 − 32 = 446；第二步：446 − 43 = 403。",
                    },
                    {
                        "id": "s2t22-p3-F3",
                        "num": "3",
                        "type": "multi_number",
                        "prompt": f"依次填入括号 ① 和最终差数 ②：{_vsub3(956, 31, 113)}",
                        "fields": [{"label": "① 956 − 31 =", "answer": "925"}, {"label": "② 再 − 113 =", "answer": "812"}],
                        "solution": "第一步：956 − 31 = 925；第二步：925 − 113 = 812。",
                    },
                    {
                        "id": "s2t22-p3-F4",
                        "num": "4",
                        "type": "multi_number",
                        "prompt": f"依次填入括号 ① 和最终差数 ②：{_vsub3(789, 132, 213)}",
                        "fields": [{"label": "① 789 − 132 =", "answer": "657"}, {"label": "② 再 − 213 =", "answer": "444"}],
                        "solution": "第一步：789 − 132 = 657；第二步：657 − 213 = 444。",
                    },
                    {
                        "id": "s2t22-p3-F5",
                        "num": "5",
                        "type": "multi_number",
                        "prompt": f"依次填入括号 ① 和最终差数 ②：{_vsub3(875, 212, 132)}",
                        "fields": [{"label": "① 875 − 212 =", "answer": "663"}, {"label": "② 再 − 132 =", "answer": "531"}],
                        "solution": "第一步：875 − 212 = 663；第二步：663 − 132 = 531。",
                    },
                    {
                        "id": "s2t22-p3-F6",
                        "num": "6",
                        "type": "multi_number",
                        "prompt": f"依次填入括号 ① 和最终差数 ②：{_vsub3(696, 203, 342)}",
                        "fields": [{"label": "① 696 − 203 =", "answer": "493"}, {"label": "② 再 − 342 =", "answer": "151"}],
                        "solution": "第一步：696 − 203 = 493；第二步：493 − 342 = 151。",
                    },
                ],
            },
            {
                "code": "G",
                "title": "三个数目连减法。（借位）[6 × 2 分]",
                "skill": "借位连减法",
                "questions": [
                    {
                        "id": "s2t22-p3-G1",
                        "num": "1",
                        "type": "multi_number",
                        "prompt": f"依次填入括号 ① 和最终差数 ②：{_vsub3(453, 29, 32)}",
                        "fields": [{"label": "① 453 − 29 =", "answer": "424"}, {"label": "② 再 − 32 =", "answer": "392"}],
                        "solution": "第一步：453 − 29 = 424；第二步：424 − 32 = 392。",
                    },
                    {
                        "id": "s2t22-p3-G2",
                        "num": "2",
                        "type": "multi_number",
                        "prompt": f"依次填入括号 ① 和最终差数 ②：{_vsub3(607, 93, 78)}",
                        "fields": [{"label": "① 607 − 93 =", "answer": "514"}, {"label": "② 再 − 78 =", "answer": "436"}],
                        "solution": "第一步：607 − 93 = 514；第二步：514 − 78 = 436。",
                    },
                    {
                        "id": "s2t22-p3-G3",
                        "num": "3",
                        "type": "multi_number",
                        "prompt": f"依次填入括号 ① 和最终差数 ②：{_vsub3(343, 129, 48)}",
                        "fields": [{"label": "① 343 − 129 =", "answer": "214"}, {"label": "② 再 − 48 =", "answer": "166"}],
                        "solution": "第一步：343 − 129 = 214；第二步：214 − 48 = 166。",
                    },
                    {
                        "id": "s2t22-p3-G4",
                        "num": "4",
                        "type": "multi_number",
                        "prompt": f"依次填入括号 ① 和最终差数 ②：{_vsub3(546, 298, 123)}",
                        "fields": [{"label": "① 546 − 298 =", "answer": "248"}, {"label": "② 再 − 123 =", "answer": "125"}],
                        "solution": "第一步：546 − 298 = 248；第二步：248 − 123 = 125。",
                    },
                    {
                        "id": "s2t22-p3-G5",
                        "num": "5",
                        "type": "multi_number",
                        "prompt": f"依次填入括号 ① 和最终差数 ②：{_vsub3(893, 109, 378)}",
                        "fields": [{"label": "① 893 − 109 =", "answer": "784"}, {"label": "② 再 − 378 =", "answer": "406"}],
                        "solution": "第一步：893 − 109 = 784；第二步：784 − 378 = 406。",
                    },
                    {
                        "id": "s2t22-p3-G6",
                        "num": "6",
                        "type": "multi_number",
                        "prompt": f"依次填入括号 ① 和最终差数 ②：{_vsub3(709, 399, 297)}",
                        "fields": [{"label": "① 709 − 399 =", "answer": "310"}, {"label": "② 再 − 297 =", "answer": "13"}],
                        "solution": "第一步：709 − 399 = 310；第二步：310 − 297 = 13。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 4 (测验 3 H-I · slide_05) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 测验 3（H 连减未知数 · I 解答应用题）",
        "sections": [
            {
                "code": "H",
                "title": "把正确的数目填入空格里。[4 × 2 分]",
                "skill": "连减未知数",
                "questions": [
                    {"id": "s2t22-p4-H1", "num": "1", "type": "number", "prompt": "<b>428 − <span class='eq-box'>?</span> − 109 = 89</b>", "answer": "230", "display": "230", "solution": "先算 428 − 109 = 319，再算 319 − 89 = 230。验算：428 − 230 − 109 = 89。"},
                    {"id": "s2t22-p4-H2", "num": "2", "type": "number", "prompt": "<b>804 − 21 − <span class='eq-box'>?</span> = 413</b>", "answer": "370", "display": "370", "solution": "先算 804 − 21 = 783，再算 783 − 413 = 370。"},
                    {"id": "s2t22-p4-H3", "num": "3", "type": "number", "prompt": "<b><span class='eq-box'>?</span> − 245 − 39 = 708</b>", "answer": "992", "display": "992", "solution": "逆向加法：708 + 39 + 245 = 747 + 245 = 992。"},
                    {"id": "s2t22-p4-H4", "num": "4", "type": "number", "prompt": "<b><span class='eq-box'>?</span> − 175 − 234 = 343</b>", "answer": "752", "display": "752", "solution": "逆向加法：343 + 234 + 175 = 577 + 175 = 752。"},
                ],
            },
            {
                "code": "I",
                "title": "解答应用题。[4 × 3 分]",
                "skill": "减法应用题",
                "questions": [
                    {"id": "s2t22-p4-I1", "num": "1", "type": "number", "prompt": "两个数目的和是 <b>492</b>。其中一个数目是 <b>210</b>，另外一个数目是什么？", "answer": "282", "display": "282", "solution": "492 − 210 = 282。答：是 282。"},
                    {"id": "s2t22-p4-I2", "num": "2", "type": "number", "unit": "个", "prompt": "篮子里原有 <b>708</b> 个红毛丹，其中 <b>126</b> 个坏了。篮子里还有多少个好的红毛丹？", "answer": "582", "display": "582 个", "solution": "708 − 126 = 582。答：还有 582 个好的红毛丹。"},
                    {
                        "id": "s2t22-p4-I3",
                        "num": "3",
                        "type": "number",
                        "unit": "个",
                        "prompt": "下表显示一所学校的女生与总学生人数：<table class='wb-table'><tr><th>女生人数</th><th>男生人数</th><th>总学生人数</th></tr><tr><td>244</td><td><b>?</b></td><td>968</td></tr></table>计算这所学校里男生的人数。",
                        "answer": "724",
                        "display": "724 个",
                        "solution": "968 − 244 = 724。答：有 724 个男生。",
                    },
                    {"id": "s2t22-p4-I4", "num": "4", "type": "number", "unit": "本", "prompt": "图书馆里有 <b>850</b> 本图书，其中 <b>245</b> 本是马来文图书，<b>169</b> 本是英文图书，其余的是华文图书。这所图书馆里有多少本华文图书？", "answer": "436", "display": "436 本", "solution": "850 − 245 − 169 = 605 − 169 = 436。答：有 436 本华文图书。"},
                ],
            },
        ],
    },
    # ===================== PAGE 5 (测验 3 J · slide_06) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 测验 3（J 圈出正确的答案 · 选择题 1–10）",
        "sections": [
            {
                "code": "J",
                "title": "圈出正确的答案。[10 × 2 分]",
                "skill": "减法综合选择题",
                "questions": [
                    {"id": "s2t22-p5-J1", "num": "1", "type": "choice", "prompt": "<b>689 − 73 =</b>", "options": ["A. 606", "B. 616", "C. 752", "D. 762"], "answer": "B. 616", "solution": "689 − 73 = 616 → B。"},
                    {"id": "s2t22-p5-J2", "num": "2", "type": "choice", "prompt": "<b>345</b> 与 <b>763</b> 相差多少？", "options": ["A. 408", "B. 418", "C. 422", "D. 432"], "answer": "B. 418", "solution": "求相差用大数减小数：763 − 345 = 418 → B。"},
                    {"id": "s2t22-p5-J3", "num": "3", "type": "choice", "prompt": "<b>569</b> 比 <b>327</b> 多了多少？", "options": ["A. 242", "B. 252", "C. 886", "D. 896"], "answer": "A. 242", "solution": "569 − 327 = 242 → A。"},
                    {
                        "id": "s2t22-p5-J4",
                        "num": "4",
                        "type": "choice",
                        "prompt": f"图 1 显示一条数目线：{svg_number_line(6, {0: '438', 1: '448', 2: 'P', 4: '478', 5: '488'})}<b>1 000 − P =</b>",
                        "options": ["A. 458", "B. 468", "C. 532", "D. 542"],
                        "answer": "D. 542",
                        "solution": "每格 +10：438, 448, P = 458, 468, 478, 488。1 000 − 458 = 542 → D。",
                    },
                    {
                        "id": "s2t22-p5-J5",
                        "num": "5",
                        "type": "choice",
                        "prompt": f"图 2 显示一个算盘所代表的数目：{svg_abacus(5, 1, 2, cols=7, caption='图 2')}下列哪项的差与图 2 所代表的数目等值？",
                        "options": ["A. 293 − 124", "B. 678 − 413", "C. 834 − 322", "D. 962 − 413"],
                        "answer": "C. 834 − 322",
                        "solution": "图 2 算盘显示 512（百位上 1 颗 = 5，十位下 1 颗 = 1，个位下 2 颗 = 2）。核对选项：A=169, B=265, C=834 − 322 = 512, D=549 → C。",
                    },
                    {"id": "s2t22-p5-J6", "num": "6", "type": "choice", "prompt": "<b>763 − 412 − 210 =</b>", "options": ["A. 141", "B. 151", "C. 351", "D. 553"], "answer": "A. 141", "solution": "763 − 412 = 351；351 − 210 = 141 → A。"},
                    {"id": "s2t22-p5-J7", "num": "7", "type": "choice", "prompt": "<b><span class='eq-box'>?</span> − 492 = 178</b><br>空格内应填入什么数目？", "options": ["A. 304", "B. 314", "C. 660", "D. 670"], "answer": "D. 670", "solution": "被减数 = 178 + 492 = 670 → D。"},
                    {"id": "s2t22-p5-J8", "num": "8", "type": "choice", "prompt": "洁惠有 <b>159</b> 支铅笔，她给朋友们 <b>68</b> 支铅笔后，还剩多少支铅笔？", "options": ["A. 91", "B. 111", "C. 217", "D. 227"], "answer": "A. 91", "solution": "159 − 68 = 91 支 → A。"},
                    {"id": "s2t22-p5-J9", "num": "9", "type": "choice", "prompt": "篮子里有 <b>725</b> 个红皮球，<b>319</b> 个青皮球。青皮球和红皮球的数量相差多少？", "options": ["A. 406", "B. 414", "C. 425", "D. 434"], "answer": "A. 406", "solution": "725 − 319 = 406 → A。"},
                    {
                        "id": "s2t22-p5-J10",
                        "num": "10",
                        "type": "choice",
                        "prompt": "表 1 显示两种水果的数量和全部水果的总数量：<table class='wb-table'><tr><th>水果</th><th>红毛丹</th><th>香蕉</th><th>芒果</th><th>总数</th></tr><tr><td><b>数量</b></td><td>215</td><td>348</td><td><b>?</b></td><td>800</td></tr></table>计算芒果的数量。",
                        "options": ["A. 237", "B. 452", "C. 563", "D. 585"],
                        "answer": "A. 237",
                        "solution": "800 − 215 − 348 = 585 − 348 = 237 → A。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 6 (练习 3 A · slide_07) =====================
    {
        "page": 6,
        "module": "m2",
        "title": "第 6 页 · 练习 3（A 竖式减法 1–11）",
        "sections": [
            {
                "code": "A",
                "title": "减一减。[BAND 3 · 例：475 − 224 = 251]",
                "skill": "竖式减法",
                "questions": [
                    {"id": "s2t22-p6-A1", "num": "1", "type": "number", "prompt": f"计算以下减法：{_vsub(590, 300)}", "answer": "290", "display": "290", "solution": "590 − 300 = 290。"},
                    {"id": "s2t22-p6-A2", "num": "2", "type": "number", "prompt": f"计算以下减法：{_vsub(652, 30)}", "answer": "622", "display": "622", "solution": "652 − 30 = 622。"},
                    {"id": "s2t22-p6-A3", "num": "3", "type": "number", "prompt": f"计算以下减法：{_vsub(776, 523)}", "answer": "253", "display": "253", "solution": "776 − 523 = 253。"},
                    {"id": "s2t22-p6-A4", "num": "4", "type": "number", "prompt": f"计算以下减法：{_vsub(619, 505)}", "answer": "114", "display": "114", "solution": "619 − 505 = 114。"},
                    {"id": "s2t22-p6-A5", "num": "5", "type": "number", "prompt": f"计算以下减法：{_vsub(673, 365)}", "answer": "308", "display": "308", "solution": "个位 13 − 5 = 8（借 1），十位 6 − 6 = 0，百位 6 − 3 = 3 → 308。"},
                    {"id": "s2t22-p6-A6", "num": "6", "type": "number", "prompt": f"计算以下减法：{_vsub(893, 659)}", "answer": "234", "display": "234", "solution": "个位 13 − 9 = 4（借 1），十位 8 − 5 = 3，百位 8 − 6 = 2 → 234。"},
                    {"id": "s2t22-p6-A7", "num": "7", "type": "number", "prompt": f"计算以下减法：{_vsub(325, 176)}", "answer": "149", "display": "149", "solution": "个位 15 − 6 = 9，十位 11 − 7 = 4，百位 2 − 1 = 1 → 149。"},
                    {"id": "s2t22-p6-A8", "num": "8", "type": "number", "prompt": f"计算以下减法：{_vsub(520, 209)}", "answer": "311", "display": "311", "solution": "个位 10 − 9 = 1，十位 1 − 0 = 1，百位 5 − 2 = 3 → 311。"},
                    {"id": "s2t22-p6-A9", "num": "9", "type": "number", "prompt": f"计算以下减法：{_vsub(627, 558)}", "answer": "69", "display": "69", "solution": "个位 17 − 8 = 9，十位 11 − 5 = 6，百位 5 − 5 = 0 → 69。"},
                    {"id": "s2t22-p6-A10", "num": "10", "type": "number", "prompt": f"计算以下减法：{_vsub(820, 369)}", "answer": "451", "display": "451", "solution": "个位 10 − 9 = 1，十位 11 − 6 = 5，百位 7 − 3 = 4 → 451。"},
                    {"id": "s2t22-p6-A11", "num": "11", "type": "number", "prompt": f"计算以下减法：{_vsub(603, 566)}", "answer": "37", "display": "37", "solution": "连续借位：13 − 6 = 7，9 − 6 = 3，5 − 5 = 0 → 37。"},
                ],
            },
        ],
    },
    # ===================== PAGE 7 (练习 3 B-C · slide_08) =====================
    {
        "page": 7,
        "module": "m2",
        "title": "第 7 页 · 练习 3（B 差数配对 · C 根据算盘写算式）",
        "sections": [
            {
                "code": "B",
                "title": "把差数相等的算式连起来。[BAND 3 · 例：225 − 47 = 325 − 147 = 178]",
                "skill": "等值减法配对",
                "questions": [
                    {"id": "s2t22-p7-B1", "num": "1", "type": "choice", "prompt": "哪道算式的差数与 <b>900 − 300</b> 相等？", "options": _MATCH_B_OPTS, "answer": "725 − 125", "solution": "900 − 300 = 600，而 725 − 125 = 600。"},
                    {"id": "s2t22-p7-B2", "num": "2", "type": "choice", "prompt": "哪道算式的差数与 <b>698 − 45</b> 相等？", "options": _MATCH_B_OPTS, "answer": "998 − 345", "solution": "698 − 45 = 653，而 998 − 345 = 653（同加 300 差不变）。"},
                    {"id": "s2t22-p7-B3", "num": "3", "type": "choice", "prompt": "哪道算式的差数与 <b>960 − 425</b> 相等？", "options": _MATCH_B_OPTS, "answer": "619 − 84", "solution": "960 − 425 = 535，而 619 − 84 = 535。"},
                    {"id": "s2t22-p7-B4", "num": "4", "type": "choice", "prompt": "哪道算式的差数与 <b>612 − 256</b> 相等？", "options": _MATCH_B_OPTS, "answer": "700 − 344", "solution": "612 − 256 = 356，而 700 − 344 = 356。"},
                    {"id": "s2t22-p7-B5", "num": "5", "type": "choice", "prompt": "哪道算式的差数与 <b>722 − 193</b> 相等？", "options": _MATCH_B_OPTS, "answer": "617 − 88", "solution": "722 − 193 = 529，而 617 − 88 = 529。"},
                ],
            },
            {
                "code": "C",
                "title": "根据算盘写算式。[BAND 3 · 例：530 − 25 = 505]",
                "skill": "算盘与减法算式",
                "questions": [
                    {
                        "id": "s2t22-p7-C1",
                        "num": "1",
                        "type": "multi_number",
                        "prompt": (
                            "读出左右两个算盘，完成减法算式：<b><span class='eq-box'>①</span> − 690 = <span class='eq-box'>②</span></b>"
                            + _flow_row([
                                svg_abacus(7, 5, 2, cols=3, caption="原来（被减数）"),
                                svg_abacus(0, 6, 2, cols=3, caption="结果（差数）"),
                            ])
                        ),
                        "fields": [{"label": "① 被减数（左算盘）", "answer": "752"}, {"label": "② 差数（右算盘）", "answer": "62"}],
                        "solution": "左算盘 = 752（百位 7、十位 5、个位 2）；右算盘 = 62（百位 0、十位 6、个位 2）。算式：752 − 690 = 62。",
                    },
                    {
                        "id": "s2t22-p7-C2",
                        "num": "2",
                        "type": "multi_number",
                        "prompt": (
                            "读出左右两个算盘，完成减法算式：<b><span class='eq-box'>①</span> − 49 = <span class='eq-box'>②</span></b>"
                            + _flow_row([
                                svg_abacus(3, 6, 2, cols=3, caption="原来（被减数）"),
                                svg_abacus(3, 1, 3, cols=3, caption="结果（差数）"),
                            ])
                        ),
                        "fields": [{"label": "① 被减数（左算盘）", "answer": "362"}, {"label": "② 差数（右算盘）", "answer": "313"}],
                        "solution": "左算盘 = 362（百位 3、十位 6、个位 2）；右算盘 = 313（百位 3、十位 1、个位 3）。算式：362 − 49 = 313。",
                    },
                    {
                        "id": "s2t22-p7-C3",
                        "num": "3",
                        "type": "multi_number",
                        "prompt": (
                            "读出算盘并完成减法算式：<b>923 − <span class='eq-box'>①</span> = <span class='eq-box'>②</span></b>"
                            + _flow_row([
                                svg_abacus(9, 2, 3, cols=3, caption="原来（923）"),
                                svg_abacus(2, 7, 5, cols=3, caption="结果（差数）"),
                            ])
                        ),
                        "fields": [{"label": "① 减数（减少了多少）", "answer": "648"}, {"label": "② 差数（右算盘）", "answer": "275"}],
                        "solution": "左算盘 = 923，右算盘 = 275（百位 2、十位 7、个位 5）。减数 = 923 − 275 = 648。算式：923 − 648 = 275。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 8 (练习 3 D-E1 · slide_09) =====================
    {
        "page": 8,
        "module": "m2",
        "title": "第 8 页 · 练习 3（D 直式演算 · E 应用题 1）",
        "sections": [
            {
                "code": "D",
                "title": "以直式演算。[BAND 3 · 例：350 − 86 = 264]",
                "skill": "直式减法与连减",
                "questions": [
                    {"id": "s2t22-p8-D1", "num": "1", "type": "number", "prompt": "<b>467 − 22 − 125 = <span class='eq-box'>?</span></b>", "answer": "320", "display": "320", "solution": "467 − 22 = 445；445 − 125 = 320。"},
                    {"id": "s2t22-p8-D2", "num": "2", "type": "number", "prompt": "<b>683 − 50 = <span class='eq-box'>?</span></b>", "answer": "633", "display": "633", "solution": "十位 8 − 5 = 3，个位与百位不变 → 683 − 50 = 633。"},
                    {"id": "s2t22-p8-D3", "num": "3", "type": "number", "prompt": "<b>606 − 192 − 82 = <span class='eq-box'>?</span></b>", "answer": "332", "display": "332", "solution": "606 − 192 = 414；414 − 82 = 332。"},
                    {"id": "s2t22-p8-D4", "num": "4", "type": "number", "prompt": "<b>703 − 411 = <span class='eq-box'>?</span></b>", "answer": "292", "display": "292", "solution": "个位 3 − 1 = 2；十位 10 − 1 = 9（借 1）；百位 6 − 4 = 2 → 292。"},
                    {"id": "s2t22-p8-D5", "num": "5", "type": "number", "prompt": "<b>810 − 427 − 287 = <span class='eq-box'>?</span></b>", "answer": "96", "display": "96", "solution": "810 − 427 = 383；383 − 287 = 96。"},
                ],
            },
            {
                "code": "E",
                "title": "解答应用题。[BAND 4]",
                "skill": "减法应用题",
                "questions": [
                    {"id": "s2t22-p8-E1", "num": "1", "type": "number", "unit": "个", "prompt": "一个盒子里有 <b>500</b> 个人心果，卖出 <b>393</b> 个，还剩几个？", "answer": "107", "display": "107 个", "solution": "500 − 393 = 107 个。"},
                ],
            },
        ],
    },
    # ===================== PAGE 9 (练习 3 E2-F · slide_10) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 练习 3（E 应用题 2 · F 选择题）",
        "sections": [
            {
                "code": "E",
                "title": "解答应用题（续）。[BAND 4]",
                "skill": "减法应用题",
                "questions": [
                    {"id": "s2t22-p9-E2", "num": "2", "type": "number", "unit": "封", "prompt": "一名邮递员在某天要派送 <b>650</b> 封信。如果其中 <b>493</b> 封已送出，没送出的信还有多少封？", "answer": "157", "display": "157 封", "solution": "650 − 493 = 157 封。"},
                ],
            },
            {
                "code": "F",
                "title": "圈出正确的答案。[BAND 4]",
                "skill": "应用题选择题",
                "questions": [
                    {"id": "s2t22-p9-F1", "num": "1", "type": "choice", "prompt": "国雄有 <b>850</b> 包薯片。第一天卖出 <b>327</b> 包，第二天再卖出 <b>293</b> 包，没卖出的薯片还有多少包？", "options": ["A. 206", "B. 216", "C. 225", "D. 230"], "answer": "D. 230", "solution": "850 − 327 − 293 = 523 − 293 = 230 包 → D。"},
                    {"id": "s2t22-p9-F2", "num": "2", "type": "choice", "prompt": "某农场饲养的鸡一星期可下 <b>967</b> 个蛋。如果其中的 <b>423</b> 个已孵化，<b>214</b> 个打破了，还剩多少个完好的蛋？", "options": ["A. 753", "B. 544", "C. 330", "D. 209"], "answer": "C. 330", "solution": "967 − 423 − 214 = 544 − 214 = 330 个 → C。"},
                    {"id": "s2t22-p9-F3", "num": "3", "badge": "干扰条件", "type": "choice", "prompt": "<b>864</b> 盒牛奶捐赠给 400 名水灾灾民。如果前两天喝去 <b>240</b> 盒，还剩下多少盒牛奶？", "options": ["A. 624", "B. 480", "C. 464", "D. 384"], "answer": "A. 624", "solution": "注意“400 名灾民”是多余信息！864 − 240 = 624 盒 → A。"},
                    {"id": "s2t22-p9-F4", "num": "4", "type": "choice", "prompt": "一家制衣厂生产了 <b>689</b> 件时装以提供给三家服装店。A 店获得 <b>216</b> 件，B 店获得 <b>148</b> 件，问 C 店获得多少件？", "options": ["A. 364", "B. 325", "C. 316", "D. 309"], "answer": "B. 325", "solution": "689 − 216 − 148 = 473 − 148 = 325 件 → B。"},
                ],
            },
        ],
    },
    # ===================== PAGE 10 (第 3 课 Q1-5 · slide_11) =====================
    {
        "page": 10,
        "module": "m3",
        "title": "第 10 页 · 第 3 课强化（第 1–5 题）",
        "sections": [
            {
                "code": "第3课",
                "title": "1 000 以内的减法（第 1–5 题）",
                "skill": "基础与图文减法",
                "questions": [
                    {"id": "s2t22-p10-Q1", "num": "1", "type": "number", "prompt": "<b>468</b> 与 <b>7</b> 相差多少？", "answer": "461", "display": "461", "solution": "468 − 7 = 461。"},
                    {"id": "s2t22-p10-Q2", "num": "2", "type": "number", "prompt": "<b>703</b> 减去 <b>685</b> 后，还剩多少？", "answer": "18", "display": "18", "solution": "703 − 685 = 18（连续借位：13 − 5 = 8，9 − 8 = 1，6 − 6 = 0）。"},
                    {
                        "id": "s2t22-p10-Q3",
                        "num": "3",
                        "type": "number",
                        "unit": "块",
                        "prompt": (
                            "这两组积木相差多少块？"
                            + _flow_row([svg_blocks(1, 4, 0), svg_blocks(0, 7, 5)], arrow="vs")
                        ),
                        "answer": "65",
                        "display": "65 块",
                        "solution": "第一组积木 = 100 + 40 = 140 块；第二组积木 = 70 + 5 = 75 块。相差：140 − 75 = 65 块。",
                    },
                    {
                        "id": "s2t22-p10-Q4",
                        "num": "4",
                        "type": "number",
                        "prompt": f"观察数目线：{svg_number_line(11, {0: '560', 1: 'K', 4: '600', 7: 'L', 8: '640'})}<b>K</b> 与 <b>L</b> 的值相差多少？",
                        "answer": "60",
                        "display": "60",
                        "solution": "560 到 600 共 4 格，每格 +10：K = 570，L = 630。相差：630 − 570 = 60。",
                    },
                    {
                        "id": "s2t22-p10-Q5",
                        "num": "5",
                        "type": "number",
                        "prompt": f"观察以下两张数字卡：{_cards(98, 905)}这两个数目相差多少？",
                        "answer": "807",
                        "display": "807",
                        "solution": "大数减小数：905 − 98 = 807。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 11 (第 3 课 Q6-9 · slide_12) =====================
    {
        "page": 11,
        "module": "m3",
        "title": "第 11 页 · 第 3 课强化（第 6–9 题 · 算盘减法与应用题）",
        "sections": [
            {
                "code": "第3课",
                "title": "看图完成减法算式与应用题（第 6–9 题）",
                "skill": "算盘减法与应用题",
                "questions": [
                    {
                        "id": "s2t22-p11-Q6",
                        "num": "6",
                        "type": "multi_number",
                        "prompt": (
                            "看图完成减法算式：<b><span class='eq-box'>①</span> − <span class='eq-box'>②</span> = <span class='eq-box'>③</span></b>"
                            + _flow_row([
                                svg_abacus(4, 2, 3, cols=3, caption="原来（被减数）"),
                                svg_abacus(1, 3, 2, cols=3, caption="减后（差数）"),
                            ])
                        ),
                        "fields": [
                            {"label": "① 被减数", "answer": "423"},
                            {"label": "② 减数", "answer": "291"},
                            {"label": "③ 差数", "answer": "132"},
                        ],
                        "solution": "开始算盘 = 423，最终算盘 = 132，减去的数量 = 423 − 132 = 291 → 算式：423 − 291 = 132。",
                    },
                    {
                        "id": "s2t22-p11-Q7",
                        "num": "7",
                        "type": "multi_number",
                        "prompt": (
                            "看图完成连减算式：<b><span class='eq-box'>①</span> − <span class='eq-box'>②</span> − <span class='eq-box'>③</span> = <span class='eq-box'>④</span></b>"
                            + _flow_row([
                                svg_abacus(4, 8, 5, cols=3, caption="开始"),
                                svg_abacus(4, 6, 4, cols=3, caption="第 1 次减后"),
                                svg_abacus(3, 3, 2, cols=3, caption="第 2 次减后"),
                            ])
                        ),
                        "fields": [
                            {"label": "① 被减数（开始）", "answer": "485"},
                            {"label": "② 第 1 次减去", "answer": "21"},
                            {"label": "③ 第 2 次减去", "answer": "132"},
                            {"label": "④ 最终差数", "answer": "332"},
                        ],
                        "solution": "开始 = 485；第 1 次减后 = 464（减去了 485 − 464 = 21）；第 2 次减后 = 332（减去了 464 − 332 = 132）。算式：485 − 21 − 132 = 332。",
                    },
                    {"id": "s2t22-p11-Q8", "num": "8", "type": "number", "unit": "块", "prompt": "西蒂原有 <b>546</b> 块积木，拿走 <b>230</b> 块后，还剩多少块？", "answer": "316", "display": "316 块", "solution": "546 − 230 = 316。答：还剩 316 块。"},
                    {"id": "s2t22-p11-Q9", "num": "9", "type": "number", "unit": "张", "prompt": "丽华收集了 <b>325</b> 张明信片，佳明则收集了 <b>190</b> 张。丽华的明信片比佳明的多了多少张？", "answer": "135", "display": "135 张", "solution": "325 − 190 = 135。答：多了 135 张。"},
                ],
            },
        ],
    },
    # ===================== PAGE 12 (第 3 课 Q10-14 · slide_13) =====================
    {
        "page": 12,
        "module": "m3",
        "title": "第 12 页 · 第 3 课强化（第 10–14 题 · 借位应用题）",
        "sections": [
            {
                "code": "第3课",
                "title": "生活减法应用题（第 10–14 题）",
                "skill": "借位减法应用题",
                "questions": [
                    {"id": "s2t22-p12-Q10", "num": "10", "type": "number", "unit": "个", "prompt": "哈山制作了 <b>120</b> 个蛋糕，卖了 <b>95</b> 个，还剩多少个？", "answer": "25", "display": "25 个", "solution": "120 − 95 = 25。答：还剩 25 个。"},
                    {"id": "s2t22-p12-Q11", "num": "11", "type": "number", "unit": "个", "prompt": "林太太烘制了 <b>124</b> 个月饼，卖了 <b>86</b> 个，还剩多少个？", "answer": "38", "display": "38 个", "solution": "124 − 86 = 38。答：还剩 38 个。"},
                    {"id": "s2t22-p12-Q12", "num": "12", "type": "number", "unit": "个", "prompt": "赛夫采了 <b>843</b> 个山竹。他把其中 <b>28</b> 个坏了的山竹丢掉，还剩多少个山竹？", "answer": "815", "display": "815 个", "solution": "843 − 28 = 815。答：还剩 815 个山竹。"},
                    {"id": "s2t22-p12-Q13", "num": "13", "type": "number", "unit": "双", "prompt": "在三月初，友友百货公司里有 <b>200</b> 双白鞋，在三月底时只剩 <b>45</b> 双。友友百货公司在三月卖了多少双白鞋？", "answer": "155", "display": "155 双", "solution": "200 − 45 = 155。答：卖了 155 双白鞋。"},
                    {"id": "s2t22-p12-Q14", "num": "14", "type": "number", "unit": "盘", "prompt": "李叔叔卖了 <b>163</b> 盘炒面和 <b>205</b> 盘炒饭。他所卖的这两种食物的数量相差多少盘？", "answer": "42", "display": "42 盘", "solution": "205 − 163 = 42。答：相差 42 盘。"},
                ],
            },
        ],
    },
    # ===================== PAGE 13 (第 3 课 Q15-18 · slide_14) =====================
    {
        "page": 13,
        "module": "m3",
        "title": "第 13 页 · 第 3 课强化（第 15–18 题 · 连减与表格压轴）",
        "sections": [
            {
                "code": "第3课",
                "title": "文字与连减应用题（第 15–18 题）",
                "skill": "连减应用题",
                "questions": [
                    {"id": "s2t22-p13-Q15", "num": "15", "type": "number", "unit": "个", "prompt": "妈妈有<b>二百二十</b>个鸡蛋，用了<b>一百八十三</b>个，还剩多少个？", "answer": "37", "display": "37 个", "solution": "二百二十 = 220，一百八十三 = 183；220 − 183 = 37。答：还剩 37 个。"},
                    {
                        "id": "s2t22-p13-Q16",
                        "num": "16",
                        "type": "number",
                        "unit": "名",
                        "prompt": "根据下表计算：<table class='wb-table'><tr><th>学校</th><th>学生人数</th></tr><tr><td>仁爱小学</td><td>783 名</td></tr><tr><td>育新小学</td><td>比仁爱小学少 149 名</td></tr><tr><td>益民小学</td><td>比育新小学少 25 名</td></tr></table>益民小学有多少名学生？",
                        "answer": "609",
                        "display": "609 名",
                        "solution": "育新小学：783 − 149 = 634 名；益民小学：634 − 25 = 609 名。答：有 609 名学生。",
                    },
                    {"id": "s2t22-p13-Q17", "num": "17", "type": "number", "unit": "个", "prompt": "晓芳煮了 <b>240</b> 个茶叶蛋。她在上午卖了 <b>73</b> 个茶叶蛋，在下午又卖了 <b>148</b> 个。她还剩多少个茶叶蛋？", "answer": "19", "display": "19 个", "solution": "240 − 73 − 148 = 167 − 148 = 19。答：还剩 19 个茶叶蛋。"},
                    {"id": "s2t22-p13-Q18", "num": "18", "type": "number", "unit": "所", "prompt": "阳光发展商建了 <b>252</b> 所房屋。其中 <b>76</b> 所是单层排屋，<b>138</b> 所是双层排屋，其余是独立式洋房。该发展商建了多少所独立式洋房？", "answer": "38", "display": "38 所", "solution": "252 − 76 − 138 = 176 − 138 = 38。答：建了 38 所独立式洋房。"},
                ],
            },
        ],
    },
]


def verify():
    # --- Module 1: 测验 3 (Pages 1-5) ---
    # Page 1 A (不借位)
    assert [698 - 6, 473 - 42, 386 - 123, 708 - 203, 547 - 404, 895 - 294] == [692, 431, 263, 505, 143, 601]
    # Page 1 B (借位)
    assert [423 - 8, 749 - 89, 524 - 292, 805 - 248, 376 - 169, 641 - 593] == [415, 660, 232, 557, 207, 48]
    # Page 1 C (算珠盘)
    assert [435 - 124, 509 - 217] == [311, 292]
    # Page 2 D (竖式)
    assert [498 - 32, 657 - 125, 597 - 69, 324 - 18, 706 - 294, 825 - 378] == [466, 532, 528, 306, 412, 447]
    # Page 2 E (未知数)
    assert [648 - 312, 164 - 90, 843 + 107, 492 + 342] == [336, 74, 950, 834]
    # Page 3 F (不借位连减)
    assert [(343 - 21, 343 - 21 - 12), (478 - 32, 478 - 32 - 43), (956 - 31, 956 - 31 - 113)] == [(322, 310), (446, 403), (925, 812)]
    assert [(789 - 132, 789 - 132 - 213), (875 - 212, 875 - 212 - 132), (696 - 203, 696 - 203 - 342)] == [(657, 444), (663, 531), (493, 151)]
    # Page 3 G (借位连减)
    assert [(453 - 29, 453 - 29 - 32), (607 - 93, 607 - 93 - 78), (343 - 129, 343 - 129 - 48)] == [(424, 392), (514, 436), (214, 166)]
    assert [(546 - 298, 546 - 298 - 123), (893 - 109, 893 - 109 - 378), (709 - 399, 709 - 399 - 297)] == [(248, 125), (784, 406), (310, 13)]
    # Page 4 H (连减未知数)
    assert [428 - 109 - 89, 804 - 21 - 413, 708 + 245 + 39, 343 + 175 + 234] == [230, 370, 992, 752]
    # Page 4 I (应用题)
    assert [492 - 210, 708 - 126, 968 - 244, 850 - 245 - 169] == [282, 582, 724, 436]
    # Page 5 J (选择题 1-10)
    assert 689 - 73 == 616
    assert 763 - 345 == 418
    assert 569 - 327 == 242
    assert 1000 - 458 == 542
    assert 834 - 322 == 512
    assert 763 - 412 - 210 == 141
    assert 178 + 492 == 670
    assert 159 - 68 == 91
    assert 725 - 319 == 406
    assert 800 - 215 - 348 == 237

    # --- Module 2: 练习 3 (Pages 6-9) ---
    # Page 6 A (1-11)
    assert [
        590 - 300, 652 - 30, 776 - 523, 619 - 505, 673 - 365, 893 - 659,
        325 - 176, 520 - 209, 627 - 558, 820 - 369, 603 - 566,
    ] == [290, 622, 253, 114, 308, 234, 149, 311, 69, 451, 37]
    # Page 7 B (连线配对)
    assert 900 - 300 == 725 - 125 == 600
    assert 698 - 45 == 998 - 345 == 653
    assert 960 - 425 == 619 - 84 == 535
    assert 612 - 256 == 700 - 344 == 356
    assert 722 - 193 == 617 - 88 == 529
    # Page 7 C (算盘)
    assert 752 - 690 == 62
    assert 362 - 49 == 313
    assert 923 - 648 == 275
    # Page 8 D (直式)
    assert [467 - 22 - 125, 683 - 50, 606 - 192 - 82, 703 - 411, 810 - 427 - 287] == [320, 633, 332, 292, 96]
    # Page 8-9 E (应用题)
    assert [500 - 393, 650 - 493] == [107, 157]
    # Page 9 F (选择题)
    assert [850 - 327 - 293, 967 - 423 - 214, 864 - 240, 689 - 216 - 148] == [230, 330, 624, 325]

    # --- Module 3: 第 3 课强化 (Pages 10-13) ---
    assert 468 - 7 == 461
    assert 703 - 685 == 18
    assert 140 - 75 == 65
    assert 630 - 570 == 60
    assert 905 - 98 == 807
    assert 423 - 291 == 132
    assert 485 - 21 - 132 == 332
    assert 546 - 230 == 316
    assert 325 - 190 == 135
    assert 120 - 95 == 25
    assert 124 - 86 == 38
    assert 843 - 28 == 815
    assert 200 - 45 == 155
    assert 205 - 163 == 42
    assert 220 - 183 == 37
    assert 783 - 149 - 25 == 609
    assert 240 - 73 - 148 == 19
    assert 252 - 76 - 138 == 38

    # --- Structural integrity checks ---
    valid_types = {
        "number", "text", "choice", "sequence", "order", "multi_number",
        "place_analysis", "value_analysis", "equation_unknown",
        "choice_and_proof", "range_number", "range_set",
    }
    seen_ids = set()
    page_nums = [p["page"] for p in PAGES]
    assert page_nums == list(range(1, 14)), f"Expected pages 1..13, got {page_nums}"
    mod_pages = [pn for m in META["modules"] for pn in m["pages"]]
    assert mod_pages == page_nums, f"Module pages {mod_pages} do not match PAGES {page_nums}"

    for p in PAGES:
        for s in p["sections"]:
            for q in s["questions"]:
                qid = q["id"]
                assert qid.startswith("s2t22-"), f"Bad ID prefix: {qid}"
                assert qid not in seen_ids, f"Duplicate ID: {qid}"
                seen_ids.add(qid)
                assert q["type"] in valid_types, f"Unsupported type {q['type']} in {qid}"
                if q["type"] == "choice":
                    assert q["answer"] in q["options"], f"Choice answer not in options for {qid}"

    total_q = len(seen_ids)
    print(f"[OK] S2 MM V1 Topic 2.2 verified: {len(PAGES)} pages, {total_q} interactive questions!")


if __name__ == "__main__":
    verify()
