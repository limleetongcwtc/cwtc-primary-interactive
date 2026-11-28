# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 MM V1 Topic 2.4: 除法 (All 10 Workbook Pages, 82 Questions)."""
from svg_helpers import svg_abacus, svg_groups


def svg_div_number_line(ticks, labels, start_idx, step_ticks, hops, arc_below=False, width=480):
    """Draw a division number line with backward subtraction jump arcs."""
    pad = 28
    step = (width - pad * 2) / max(1, ticks - 1)
    if arc_below:
        y = 26
        h = 92
    else:
        y = 50
        h = 84

    elems = [
        f'<line x1="12" y1="{y}" x2="{width-14}" y2="{y}" stroke="#1e293b" stroke-width="2.2"/>',
        f'<polygon points="{width-8},{y} {width-18},{y-5} {width-18},{y+5}" fill="#1e293b"/>',
    ]
    for i in range(ticks):
        tx = pad + i * step
        is_major = i in labels
        t_len = 8 if is_major else 5
        elems.append(
            f'<line x1="{tx:.1f}" y1="{y-t_len}" x2="{tx:.1f}" y2="{y+t_len}" '
            f'stroke="#1e293b" stroke-width="{2 if is_major else 1.3}"/>'
        )
        if i in labels:
            ly = y + 24 if not arc_below else y + 22
            elems.append(
                f'<text x="{tx:.1f}" y="{ly}" font-size="12" font-weight="800" '
                f'fill="#0f172a" text-anchor="middle">{labels[i]}</text>'
            )

    # Backward jump arcs (right to left)
    for k in range(hops):
        r_idx = start_idx - k * step_ticks
        l_idx = r_idx - step_ticks
        rx = pad + r_idx * step
        lx = pad + l_idx * step
        mx = (rx + lx) / 2
        if not arc_below:
            cy = y - 34
            ay = y - 10
            elems.append(
                f'<path d="M{rx:.1f},{ay} Q{mx:.1f},{cy} {lx+2:.1f},{ay}" '
                f'fill="none" stroke="#7c3aed" stroke-width="2.1"/>'
            )
            elems.append(
                f'<polygon points="{lx:.1f},{ay+1} {lx+7:.1f},{ay-5} {lx+8:.1f},{ay+2}" fill="#7c3aed"/>'
            )
        else:
            cy = y + 66
            ay = y + 30
            elems.append(
                f'<path d="M{rx:.1f},{ay} Q{mx:.1f},{cy} {lx+2:.1f},{ay}" '
                f'fill="none" stroke="#7c3aed" stroke-width="2.1"/>'
            )
            elems.append(
                f'<polygon points="{lx:.1f},{ay-1} {lx+8:.1f},{ay-2} {lx+6:.1f},{ay+6}" fill="#7c3aed"/>'
            )

    return (
        f'<svg viewBox="0 0 {width} {h}" class="wb-svg" '
        f'style="max-width:{width}px;" aria-label="除法数目线">{"".join(elems)}</svg>'
    )


def html_long_div(divisor, dividend):
    """Render clean SJKC vertical division bracket: divisor ) dividend."""
    return (
        '<span style="display:inline-flex;align-items:baseline;font-weight:900;'
        'font-size:1.15rem;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;margin:2px 6px;">'
        f'<span style="padding-right:4px;color:#6d28d9;">{divisor}</span>'
        '<span style="border-left:2.2px solid #0f172a;border-top:2.2px solid #0f172a;'
        f'border-top-left-radius:9px;padding:1px 10px 0 7px;color:#0f172a;">{dividend}</span></span>'
    )


def svg_apple_box(count_text="40 个", caption="图 3"):
    """Draw crate of apples labeled with total count (Page 5 I7)."""
    return (
        '<svg viewBox="0 0 220 105" class="wb-svg wb-svg-xs" style="max-width:210px;" aria-label="一箱 40 个苹果">'
        '<rect x="26" y="28" width="144" height="54" rx="6" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>'
        '<polygon points="170,28 194,14 194,66 170,82" fill="#fde68a" stroke="#b45309" stroke-width="2"/>'
        '<polygon points="26,28 50,14 194,14 170,28" fill="#fffbeb" stroke="#b45309" stroke-width="2"/>'
        '<text x="98" y="25" font-size="14" text-anchor="middle">🍎🍎🍎🍎🍎🍎</text>'
        f'<text x="98" y="62" font-size="18" font-weight="900" fill="#78350f" text-anchor="middle">{count_text}</text>'
        f'<text x="110" y="99" font-size="12" font-weight="700" fill="#475569" text-anchor="middle">{caption}</text>'
        '</svg>'
    )


def svg_abacus_transition(left_svg, right_svg):
    """Place two abacus diagrams side-by-side with a right arrow between them (Page 8 Q14)."""
    return (
        '<div style="display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:8px 0;">'
        f'<div>{left_svg}</div>'
        '<div style="font-size:1.6rem;font-weight:900;color:#7c3aed;">➔</div>'
        f'<div>{right_svg}</div>'
        '</div>'
    )


def html_pencils_eight():
    """Page 6 Q1: 8 pencils with first 2 grouped in a dashed box."""
    return (
        '<div style="display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:8px 0;font-size:1.25rem;">'
        '<span style="border:2px dashed #7c3aed;border-radius:10px;padding:4px 8px;background:#f5f3ff;">✏️ ✏️</span>'
        '<span>✏️</span><span>✏️</span><span>✏️</span><span>✏️</span><span>✏️</span><span>✏️</span>'
        '</div>'
    )


def html_carrots_baskets():
    """Page 7 Q7: 6 carrots above 2 baskets."""
    return (
        '<div style="display:flex;flex-direction:column;align-items:flex-start;gap:6px;margin:8px 0;'
        'padding:10px 14px;background:#fff;border:1.5px dashed #cbd5e1;border-radius:12px;">'
        '<div style="font-size:1.3rem;letter-spacing:6px;">🥕 🥕 🥕 🥕 🥕 🥕</div>'
        '<div style="font-size:0.9rem;color:#7c3aed;font-weight:800;padding-left:12px;">↙&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;↘（平分放入 2 个篮子）</div>'
        '<div style="display:flex;gap:48px;padding-left:16px;font-size:1.5rem;"><span>🧺</span><span>🧺</span></div>'
        '</div>'
    )


META = {
    "id": "s2-mm-v1-t2-4",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "MM",
    "subject_zh": "数学",
    "volume": "V1",
    "topic_num": "2.4",
    "title_zh": "单元 2.4：除法",
    "title_en": "Topic 2.4: Division",
    "subtitle": "CW Tuition Centre · S2 MM V1 完整互动练习册（含平均分与余数实验室 · 全部页面与题目）",
    "accent": "#7c3aed",
    "accent_dark": "#6d28d9",
    "accent_soft": "#f5f3ff",
    "drive_source_url": "https://drive.google.com/file/d/1liZW_Eogbg2oLhgqlibLmsVkmjm19aM9/view",
    "lab_type": "s2_mul_div",
    "modules": [
        {"id": "m1", "label": "Module 1 · 测验 5：除法（第 1–5 页）", "pages": [1, 2, 3, 4, 5]},
        {"id": "m2", "label": "Module 2 · 第 5 课：除法强化（第 6–10 页）", "pages": [6, 7, 8, 9, 10]},
    ],
}

PAGES = [
    # ===================== PAGE 1 (slide_02_1.jpg: 测验 5 A1-4, B1-2) =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 测验 5（A 分组法 · B 平分法上）",
        "sections": [
            {
                "code": "A",
                "title": "看图写出除法算式。（分组法）[4 × 2 分]",
                "skill": "除法分组法",
                "questions": [
                    {
                        "id": "s2t24-p1-A1",
                        "num": "1",
                        "type": "multi_number",
                        "prompt": (
                            f"2 个 2 个分组，<b>12</b> 支粉笔可分成 <span class='eq-box'>?</span> 组。"
                            f"写出除法算式：<span class='eq-box'>?</span> ÷ <span class='eq-box'>?</span> = <span class='eq-box'>?</span>"
                            f"{svg_groups(6, 2, '🖍️')}"
                        ),
                        "fields": [
                            {"label": "被除数（粉笔总数）", "answer": "12"},
                            {"label": "除数（每组数量）", "answer": "2"},
                            {"label": "商（可分成几组）", "answer": "6"},
                        ],
                        "display": "12 ÷ 2 = 6（可分成 6 组）",
                        "solution": "12 支粉笔，2 个 2 个分组，共可分成 6 组：12 ÷ 2 = 6。",
                    },
                    {
                        "id": "s2t24-p1-A2",
                        "num": "2",
                        "type": "multi_number",
                        "prompt": (
                            f"5 个 5 个分组，<b>35</b> 个玻璃弹珠可分成 <span class='eq-box'>?</span> 组。"
                            f"写出除法算式：<span class='eq-box'>?</span> ÷ <span class='eq-box'>?</span> = <span class='eq-box'>?</span>"
                            f"{svg_groups(7, 5, '🔵')}"
                        ),
                        "fields": [
                            {"label": "被除数（弹珠总数）", "answer": "35"},
                            {"label": "除数（每组数量）", "answer": "5"},
                            {"label": "商（可分成几组）", "answer": "7"},
                        ],
                        "display": "35 ÷ 5 = 7（可分成 7 组）",
                        "solution": "35 个玻璃弹珠，5 个 5 个分组，共可分成 7 组：35 ÷ 5 = 7。",
                    },
                    {
                        "id": "s2t24-p1-A3",
                        "num": "3",
                        "type": "multi_number",
                        "prompt": (
                            f"10 个 10 个分组，<b>40</b> 个星星可分成 <span class='eq-box'>?</span> 组。"
                            f"写出除法算式：<span class='eq-box'>?</span> ÷ <span class='eq-box'>?</span> = <span class='eq-box'>?</span>"
                            f"{svg_groups(4, 10, label_each='⭐ × 10')}"
                        ),
                        "fields": [
                            {"label": "被除数（星星总数）", "answer": "40"},
                            {"label": "除数（每组数量）", "answer": "10"},
                            {"label": "商（可分成几组）", "answer": "4"},
                        ],
                        "display": "40 ÷ 10 = 4（可分成 4 组）",
                        "solution": "40 个星星，10 个 10 个分组，共可分成 4 组：40 ÷ 10 = 4。",
                    },
                    {
                        "id": "s2t24-p1-A4",
                        "num": "4",
                        "type": "multi_number",
                        "prompt": (
                            f"4 个 4 个分组，<b>24</b> 朵玫瑰花可分成 <span class='eq-box'>?</span> 组。"
                            f"写出除法算式：<span class='eq-box'>?</span> ÷ <span class='eq-box'>?</span> = <span class='eq-box'>?</span>"
                            f"{svg_groups(6, 4, '🌹')}"
                        ),
                        "fields": [
                            {"label": "被除数（玫瑰花总数）", "answer": "24"},
                            {"label": "除数（每组数量）", "answer": "4"},
                            {"label": "商（可分成几组）", "answer": "6"},
                        ],
                        "display": "24 ÷ 4 = 6（可分成 6 组）",
                        "solution": "24 朵玫瑰花，4 个 4 个分组，共可分成 6 组：24 ÷ 4 = 6。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "看图写出除法算式。（平分法）[4 × 2 分 · 第 1–2 题]",
                "skill": "除法平分法",
                "questions": [
                    {
                        "id": "s2t24-p1-B1",
                        "num": "1",
                        "type": "multi_number",
                        "prompt": (
                            f"<b>20</b> 把尺平分成 <b>2</b> 组，每组有 <span class='eq-box'>?</span> 把。"
                            f"写出除法算式：<span class='eq-box'>?</span> ÷ <span class='eq-box'>?</span> = <span class='eq-box'>?</span>"
                            f"{svg_groups(2, 10, label_each='📏 × 10 把')}"
                        ),
                        "fields": [
                            {"label": "被除数（尺总数）", "answer": "20"},
                            {"label": "除数（平分成几组）", "answer": "2"},
                            {"label": "商（每组有几把）", "answer": "10"},
                        ],
                        "display": "20 ÷ 2 = 10（每组有 10 把）",
                        "solution": "20 把尺平分成 2 组，每组有 10 把：20 ÷ 2 = 10。",
                    },
                    {
                        "id": "s2t24-p1-B2",
                        "num": "2",
                        "type": "multi_number",
                        "prompt": (
                            f"<b>15</b> 个苹果平分成 <b>5</b> 组，每组有 <span class='eq-box'>?</span> 个。"
                            f"写出除法算式：<span class='eq-box'>?</span> ÷ <span class='eq-box'>?</span> = <span class='eq-box'>?</span>"
                            f"{svg_groups(5, 3, '🍎')}"
                        ),
                        "fields": [
                            {"label": "被除数（苹果总数）", "answer": "15"},
                            {"label": "除数（平分成几组）", "answer": "5"},
                            {"label": "商（每组有几个）", "answer": "3"},
                        ],
                        "display": "15 ÷ 5 = 3（每组有 3 个）",
                        "solution": "15 个苹果平分成 5 组，每组有 3 个：15 ÷ 5 = 3。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 2 (slide_03_1.jpg: 测验 5 B3-4, C1-4) =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 测验 5（B 平分法下 · C 数目线除法）",
        "sections": [
            {
                "code": "B",
                "title": "看图写出除法算式。（平分法 · 第 3–4 题）",
                "skill": "除法平分法",
                "questions": [
                    {
                        "id": "s2t24-p2-B3",
                        "num": "3",
                        "type": "multi_number",
                        "prompt": (
                            f"<b>30</b> 根蜡烛，平均分成 <b>10</b> 组，每组有 <span class='eq-box'>?</span> 根。"
                            f"写出除法算式：<span class='eq-box'>?</span> ÷ <span class='eq-box'>?</span> = <span class='eq-box'>?</span>"
                            f"{svg_groups(10, 3, '🕯️')}"
                        ),
                        "fields": [
                            {"label": "被除数（蜡烛总数）", "answer": "30"},
                            {"label": "除数（平分成几组）", "answer": "10"},
                            {"label": "商（每组有几根）", "answer": "3"},
                        ],
                        "display": "30 ÷ 10 = 3（每组有 3 根）",
                        "solution": "30 根蜡烛平均分成 10 组，每组有 3 根：30 ÷ 10 = 3。",
                    },
                    {
                        "id": "s2t24-p2-B4",
                        "num": "4",
                        "type": "multi_number",
                        "prompt": (
                            f"<b>24</b> 支铅笔，平均分成 <b>4</b> 组，每组有 <span class='eq-box'>?</span> 支。"
                            f"写出除法算式：<span class='eq-box'>?</span> ÷ <span class='eq-box'>?</span> = <span class='eq-box'>?</span>"
                            f"{svg_groups(4, 6, '✏️')}"
                        ),
                        "fields": [
                            {"label": "被除数（铅笔总数）", "answer": "24"},
                            {"label": "除数（平分成几组）", "answer": "4"},
                            {"label": "商（每组有几支）", "answer": "6"},
                        ],
                        "display": "24 ÷ 4 = 6（每组有 6 支）",
                        "solution": "24 支铅笔平均分成 4 组，每组有 6 支：24 ÷ 4 = 6。",
                    },
                ],
            },
            {
                "code": "C",
                "title": "根据以下数目线，写出除法算式。[4 × 2 分]",
                "skill": "数目线除法",
                "questions": [
                    {
                        "id": "s2t24-p2-C1",
                        "num": "1",
                        "type": "multi_number",
                        "prompt": (
                            "观察数目线上的连续回跳（每次减 2），写出除法算式："
                            f"{svg_div_number_line(11, {i: str(i*2) for i in range(11)}, start_idx=9, step_ticks=1, hops=9)}"
                        ),
                        "fields": [
                            {"label": "被除数（起点）", "answer": "18"},
                            {"label": "除数（每跳一格减几）", "answer": "2"},
                            {"label": "商（共跳了几次）", "answer": "9"},
                        ],
                        "display": "18 ÷ 2 = 9",
                        "solution": "从 18 开始，每次往回跳 2（连减 2），跳了 9 次到达 0 → 18 ÷ 2 = 9。",
                    },
                    {
                        "id": "s2t24-p2-C2",
                        "num": "2",
                        "type": "multi_number",
                        "prompt": (
                            "观察数目线上的连续回跳（每次减 4），写出除法算式："
                            f"{svg_div_number_line(11, {i: str(i*4) for i in range(11)}, start_idx=5, step_ticks=1, hops=5)}"
                        ),
                        "fields": [
                            {"label": "被除数（起点）", "answer": "20"},
                            {"label": "除数（每跳一格减几）", "answer": "4"},
                            {"label": "商（共跳了几次）", "answer": "5"},
                        ],
                        "display": "20 ÷ 4 = 5",
                        "solution": "从 20 开始，每次往回跳 4（连减 4），跳了 5 次到达 0 → 20 ÷ 4 = 5。",
                    },
                    {
                        "id": "s2t24-p2-C3",
                        "num": "3",
                        "type": "multi_number",
                        "prompt": (
                            "观察数目线上的连续回跳（每次减 5），写出除法算式："
                            f"{svg_div_number_line(11, {i: str(i*5) for i in range(11)}, start_idx=9, step_ticks=1, hops=9)}"
                        ),
                        "fields": [
                            {"label": "被除数（起点）", "answer": "45"},
                            {"label": "除数（每跳一格减几）", "answer": "5"},
                            {"label": "商（共跳了几次）", "answer": "9"},
                        ],
                        "display": "45 ÷ 5 = 9",
                        "solution": "从 45 开始，每次往回跳 5（连减 5），跳了 9 次到达 0 → 45 ÷ 5 = 9。",
                    },
                    {
                        "id": "s2t24-p2-C4",
                        "num": "4",
                        "type": "multi_number",
                        "prompt": (
                            "观察数目线上的连续回跳（每次减 10），写出除法算式："
                            f"{svg_div_number_line(11, {i: str(i*10) for i in range(11)}, start_idx=7, step_ticks=1, hops=7)}"
                        ),
                        "fields": [
                            {"label": "被除数（起点）", "answer": "70"},
                            {"label": "除数（每跳一格减几）", "answer": "10"},
                            {"label": "商（共跳了几次）", "answer": "7"},
                        ],
                        "display": "70 ÷ 10 = 7",
                        "solution": "从 70 开始，每次往回跳 10（连减 10），跳了 7 次到达 0 → 70 ÷ 10 = 7。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 3 (slide_04_1.jpg: 测验 5 D1-2, E1-8, F1-6) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 测验 5（D 算珠盘 · E 除一除 · F 竖式除法）",
        "sections": [
            {
                "code": "D",
                "title": "用算珠盘涂上黑色，以代表除法的商数。[2 × 2 分]",
                "skill": "算珠盘表示商",
                "questions": [
                    {
                        "id": "s2t24-p3-D1",
                        "num": "1",
                        "type": "number",
                        "prompt": (
                            f"计算商数：<b>35 ÷ 5 =</b> <span class='eq-box'>?</span>"
                            f"{svg_abacus(0, 0, 0, cols=6, caption='空白算珠盘（请先求出商数）')}"
                        ),
                        "answer": "7",
                        "display": "7",
                        "solution": (
                            "35 ÷ 5 = 7。在算珠盘最右侧个位杆上涂黑 1 颗上珠（5）和 2 颗下珠（2）代表 7："
                            f"{svg_abacus(0, 0, 7, cols=6, caption='标准答案：7')}"
                        ),
                    },
                    {
                        "id": "s2t24-p3-D2",
                        "num": "2",
                        "type": "number",
                        "prompt": (
                            f"计算商数：<b>24 ÷ 4 =</b> <span class='eq-box'>?</span>"
                            f"{svg_abacus(0, 0, 0, cols=6, caption='空白算珠盘（请先求出商数）')}"
                        ),
                        "answer": "6",
                        "display": "6",
                        "solution": (
                            "24 ÷ 4 = 6。在算珠盘最右侧个位杆上涂黑 1 颗上珠（5）和 1 颗下珠（1）代表 6："
                            f"{svg_abacus(0, 0, 6, cols=6, caption='标准答案：6')}"
                        ),
                    },
                ],
            },
            {
                "code": "E",
                "title": "除一除。[8 × 1 分]",
                "skill": "除法竖式计算",
                "questions": [
                    {"id": "s2t24-p3-E1", "num": "1", "type": "number", "prompt": f"计算：{html_long_div(2, 16)}（即 16 ÷ 2）", "answer": "8", "display": "8", "solution": "2 × 8 = 16 → 16 ÷ 2 = 8。"},
                    {"id": "s2t24-p3-E2", "num": "2", "type": "number", "prompt": f"计算：{html_long_div(2, 18)}（即 18 ÷ 2）", "answer": "9", "display": "9", "solution": "2 × 9 = 18 → 18 ÷ 2 = 9。"},
                    {"id": "s2t24-p3-E3", "num": "3", "type": "number", "prompt": f"计算：{html_long_div(4, 12)}（即 12 ÷ 4）", "answer": "3", "display": "3", "solution": "4 × 3 = 12 → 12 ÷ 4 = 3。"},
                    {"id": "s2t24-p3-E4", "num": "4", "type": "number", "prompt": f"计算：{html_long_div(4, 28)}（即 28 ÷ 4）", "answer": "7", "display": "7", "solution": "4 × 7 = 28 → 28 ÷ 4 = 7。"},
                    {"id": "s2t24-p3-E5", "num": "5", "type": "number", "prompt": f"计算：{html_long_div(5, 15)}（即 15 ÷ 5）", "answer": "3", "display": "3", "solution": "5 × 3 = 15 → 15 ÷ 5 = 3。"},
                    {"id": "s2t24-p3-E6", "num": "6", "type": "number", "prompt": f"计算：{html_long_div(5, 40)}（即 40 ÷ 5）", "answer": "8", "display": "8", "solution": "5 × 8 = 40 → 40 ÷ 5 = 8。"},
                    {"id": "s2t24-p3-E7", "num": "7", "type": "number", "prompt": f"计算：{html_long_div(10, 80)}（即 80 ÷ 10）", "answer": "8", "display": "8", "solution": "10 × 8 = 80 → 80 ÷ 10 = 8。"},
                    {"id": "s2t24-p3-E8", "num": "8", "type": "number", "prompt": f"计算：{html_long_div(10, 90)}（即 90 ÷ 10）", "answer": "9", "display": "9", "solution": "10 × 9 = 90 → 90 ÷ 10 = 9。"},
                ],
            },
            {
                "code": "F",
                "title": "以竖式进行除法。[6 × 2 分]",
                "skill": "表内除法竖式",
                "questions": [
                    {"id": "s2t24-p3-F1", "num": "1", "type": "number", "prompt": f"<b>20 ÷ 2 =</b> <span class='eq-box'>?</span>　{html_long_div(2, 20)}", "answer": "10", "display": "10", "solution": "2 × 10 = 20 → 20 ÷ 2 = 10。"},
                    {"id": "s2t24-p3-F2", "num": "2", "type": "number", "prompt": "<b>20 ÷ 5 =</b> <span class='eq-box'>?</span>", "answer": "4", "display": "4", "solution": "5 × 4 = 20 → 20 ÷ 5 = 4。"},
                    {"id": "s2t24-p3-F3", "num": "3", "type": "number", "prompt": "<b>16 ÷ 4 =</b> <span class='eq-box'>?</span>", "answer": "4", "display": "4", "solution": "4 × 4 = 16 → 16 ÷ 4 = 4。"},
                    {"id": "s2t24-p3-F4", "num": "4", "type": "number", "prompt": "<b>70 ÷ 10 =</b> <span class='eq-box'>?</span>", "answer": "7", "display": "7", "solution": "10 × 7 = 70 → 70 ÷ 10 = 7。"},
                    {"id": "s2t24-p3-F5", "num": "5", "type": "number", "prompt": "<b>10 ÷ 2 =</b> <span class='eq-box'>?</span>", "answer": "5", "display": "5", "solution": "2 × 5 = 10 → 10 ÷ 2 = 5。"},
                    {"id": "s2t24-p3-F6", "num": "6", "type": "number", "prompt": "<b>32 ÷ 4 =</b> <span class='eq-box'>?</span>", "answer": "8", "display": "8", "solution": "4 × 8 = 32 → 32 ÷ 4 = 8。"},
                ],
            },
        ],
    },
    # ===================== PAGE 4 (slide_05_1.jpg: 测验 5 G1-10, H1-4) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 测验 5（G 除法填空 · H 解答应用题）",
        "sections": [
            {
                "code": "G",
                "title": "在空格里填入正确的答案。[10 × 2 分]",
                "skill": "除法逆向填空",
                "questions": [
                    {"id": "s2t24-p4-G1", "num": "1", "type": "number", "prompt": "<b>12 ÷ <span class='eq-box'>?</span> = 6</b>", "answer": "2", "display": "2", "solution": "除数 = 被除数 ÷ 商 = 12 ÷ 6 = 2（验算：12 ÷ 2 = 6）。"},
                    {"id": "s2t24-p4-G2", "num": "2", "type": "number", "prompt": "<b><span class='eq-box'>?</span> ÷ 4 = 3</b>", "answer": "12", "display": "12", "solution": "被除数 = 商 × 除数 = 3 × 4 = 12（验算：12 ÷ 4 = 3）。"},
                    {"id": "s2t24-p4-G3", "num": "3", "type": "number", "prompt": "<b><span class='eq-box'>?</span> ÷ 2 = 7</b>", "answer": "14", "display": "14", "solution": "被除数 = 7 × 2 = 14（验算：14 ÷ 2 = 7）。"},
                    {"id": "s2t24-p4-G4", "num": "4", "type": "number", "prompt": "<b>15 ÷ <span class='eq-box'>?</span> = 3</b>", "answer": "5", "display": "5", "solution": "除数 = 15 ÷ 3 = 5（验算：15 ÷ 5 = 3）。"},
                    {"id": "s2t24-p4-G5", "num": "5", "type": "number", "prompt": "<b>32 ÷ <span class='eq-box'>?</span> = 8</b>", "answer": "4", "display": "4", "solution": "除数 = 32 ÷ 8 = 4（验算：32 ÷ 4 = 8）。"},
                    {"id": "s2t24-p4-G6", "num": "6", "type": "number", "prompt": "<b><span class='eq-box'>?</span> ÷ 9 = 5</b>", "answer": "45", "display": "45", "solution": "被除数 = 5 × 9 = 45（验算：45 ÷ 9 = 5）。"},
                    {"id": "s2t24-p4-G7", "num": "7", "type": "number", "prompt": "<b><span class='eq-box'>?</span> ÷ 10 = 6</b>", "answer": "60", "display": "60", "solution": "被除数 = 6 × 10 = 60（验算：60 ÷ 10 = 6）。"},
                    {"id": "s2t24-p4-G8", "num": "8", "type": "number", "prompt": "<b>16 ÷ <span class='eq-box'>?</span> = 4</b>", "answer": "4", "display": "4", "solution": "除数 = 16 ÷ 4 = 4（验算：16 ÷ 4 = 4）。"},
                    {"id": "s2t24-p4-G9", "num": "9", "type": "number", "prompt": "<b>45 ÷ <span class='eq-box'>?</span> = 9</b>", "answer": "5", "display": "5", "solution": "除数 = 45 ÷ 9 = 5（验算：45 ÷ 5 = 9）。"},
                    {"id": "s2t24-p4-G10", "num": "10", "type": "number", "prompt": "<b><span class='eq-box'>?</span> ÷ 2 = 9</b>", "answer": "18", "display": "18", "solution": "被除数 = 9 × 2 = 18（验算：18 ÷ 2 = 9）。"},
                ],
            },
            {
                "code": "H",
                "title": "解答应用题。[4 × 3 分]",
                "skill": "除法应用题",
                "questions": [
                    {
                        "id": "s2t24-p4-H1",
                        "num": "1",
                        "type": "number",
                        "prompt": "美珍把 <b>20</b> 个小蛋糕平分装入 <b>2</b> 个塑料容器里。计算每个容器里小蛋糕的数量。",
                        "unit": "个小蛋糕",
                        "answer": "10",
                        "display": "10 个小蛋糕",
                        "solution": "20 ÷ 2 = 10。答：每个容器里有 10 个小蛋糕。",
                    },
                    {
                        "id": "s2t24-p4-H2",
                        "num": "2",
                        "type": "number",
                        "prompt": "林先生把 <b>40</b> 张椅子平分排成 <b>5</b> 行，每行有多少张椅子？",
                        "unit": "张椅子",
                        "answer": "8",
                        "display": "8 张椅子",
                        "solution": "40 ÷ 5 = 8。答：每行有 8 张椅子。",
                    },
                    {
                        "id": "s2t24-p4-H3",
                        "num": "3",
                        "type": "number",
                        "prompt": "<b>10</b> 个学生平分 <b>90</b> 瓶酸乳。计算每个学生所获得的酸乳数量。",
                        "unit": "瓶酸乳",
                        "answer": "9",
                        "display": "9 瓶酸乳",
                        "solution": "90 ÷ 10 = 9。答：每个学生获得 9 瓶酸乳。",
                    },
                    {
                        "id": "s2t24-p4-H4",
                        "num": "4",
                        "badge": "易错陷阱",
                        "type": "number",
                        "prompt": "嘉芬、艾玲和 <b>2</b> 个朋友平分 <b>24</b> 支铅笔，每人可分得多少支铅笔？",
                        "unit": "支铅笔",
                        "answer": "6",
                        "display": "6 支铅笔",
                        "solution": "注意总人数：嘉芬（1）+ 艾玲（1）+ 2 个朋友 = 4 人！24 ÷ 4 = 6。答：每人可分得 6 支铅笔。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 5 (slide_06_1.jpg: 测验 5 I1-10) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 测验 5（I 选择题 1–10）",
        "sections": [
            {
                "code": "I",
                "title": "圈出正确的答案。[10 × 2 分]",
                "skill": "除法综合选择题",
                "questions": [
                    {
                        "id": "s2t24-p5-I1",
                        "num": "1",
                        "type": "choice",
                        "prompt": f"图 1 显示一群星星被平分成若干组别。下列哪项代表图 1 的除法算式？{svg_groups(4, 6, '⭐')}",
                        "options": ["A. 6 ÷ 4 = 24", "B. 4 ÷ 6 = 24", "C. 6 ÷ 24 = 4", "D. 24 ÷ 4 = 6"],
                        "answer": "D. 24 ÷ 4 = 6",
                        "display": "D. 24 ÷ 4 = 6",
                        "solution": "共有 4 × 6 = 24 颗星星，平分成 4 组，每组 6 颗 → 24 ÷ 4 = 6（选 D）。",
                    },
                    {
                        "id": "s2t24-p5-I2",
                        "num": "2",
                        "type": "choice",
                        "prompt": (
                            f"图 2 的算珠盘上的算珠代表所得的商数。下列哪项算式的商数与图 2 相同？"
                            f"{svg_abacus(0, 0, 9, cols=6, caption='图 2')}"
                        ),
                        "options": ["A. 12 ÷ 2", "B. 16 ÷ 4", "C. 45 ÷ 5", "D. 50 ÷ 10"],
                        "answer": "C. 45 ÷ 5",
                        "display": "C. 45 ÷ 5",
                        "solution": "图 2 个位有 1 颗上珠（5）+ 4 颗下珠（4）= 9。验算选项：A=6，B=4，C=45 ÷ 5 = 9，D=5 → 选 C。",
                    },
                    {
                        "id": "s2t24-p5-I3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "<b>20 ÷ 10 =</b>",
                        "options": ["A. 0", "B. 1", "C. 2", "D. 10"],
                        "answer": "C. 2",
                        "display": "C. 2",
                        "solution": "10 × 2 = 20 → 20 ÷ 10 = 2（选 C）。",
                    },
                    {
                        "id": "s2t24-p5-I4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "<b>28 ÷ <span class='eq-box'>?</span> = 4</b>，在空格里须填入什么数目？",
                        "options": ["A. 2", "B. 5", "C. 6", "D. 7"],
                        "answer": "D. 7",
                        "display": "D. 7",
                        "solution": "28 ÷ 4 = 7（验算：28 ÷ 7 = 4）→ 选 D。",
                    },
                    {
                        "id": "s2t24-p5-I5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "<b>25</b> 除以 <b>5</b>，商数是多少？",
                        "options": ["A. 2", "B. 5", "C. 10", "D. 25"],
                        "answer": "B. 5",
                        "display": "B. 5",
                        "solution": "25 ÷ 5 = 5（选 B）。",
                    },
                    {
                        "id": "s2t24-p5-I6",
                        "num": "6",
                        "type": "choice",
                        "prompt": "下列哪一组是正确的？",
                        "options": ["A. 14 ÷ 2 = 7", "B. 12 ÷ 4 = 4", "C. 45 ÷ 5 = 8", "D. 50 ÷ 10 = 6"],
                        "answer": "A. 14 ÷ 2 = 7",
                        "display": "A. 14 ÷ 2 = 7",
                        "solution": "14 ÷ 2 = 7 正确；12 ÷ 4 应为 3，45 ÷ 5 应为 9，50 ÷ 10 应为 5 → 选 A。",
                    },
                    {
                        "id": "s2t24-p5-I7",
                        "num": "7",
                        "type": "choice",
                        "prompt": (
                            f"图 3 显示一个箱子里的苹果数量。把图 3 的苹果平分装入 <b>5</b> 个塑料袋里，每个塑料袋可装多少个苹果？"
                            f"{svg_apple_box('40 个', '图 3')}"
                        ),
                        "options": ["A. 4", "B. 8", "C. 10", "D. 20"],
                        "answer": "B. 8",
                        "display": "B. 8",
                        "solution": "箱子里有 40 个苹果，40 ÷ 5 = 8 个（选 B）。",
                    },
                    {
                        "id": "s2t24-p5-I8",
                        "num": "8",
                        "badge": "易错陷阱",
                        "type": "choice",
                        "prompt": "林太太烘制了 <b>24</b> 个蛋糕，她把这些蛋糕平分给张太太和 <b>3</b> 个邻居。计算张太太获得的蛋糕数量。",
                        "options": ["A. 6", "B. 8", "C. 64", "D. 72"],
                        "answer": "A. 6",
                        "display": "A. 6",
                        "solution": "总人数 = 张太太（1）+ 3 个邻居 = 4 人 → 24 ÷ 4 = 6 个（选 A）。",
                    },
                    {
                        "id": "s2t24-p5-I9",
                        "num": "9",
                        "type": "choice",
                        "prompt": "美芬和康凯平分 <b>18</b> 支颜色笔，每人可分得多少支颜色笔？",
                        "options": ["A. 2", "B. 9", "C. 18", "D. 36"],
                        "answer": "B. 9",
                        "display": "B. 9",
                        "solution": "美芬和康凯共 2 人 → 18 ÷ 2 = 9 支（选 B）。",
                    },
                    {
                        "id": "s2t24-p5-I10",
                        "num": "10",
                        "type": "choice",
                        "prompt": "<b>30</b> 个学生平分排成 <b>5</b> 行。计算每行里的学生人数。",
                        "options": ["A. 1", "B. 5", "C. 6", "D. 8"],
                        "answer": "C. 6",
                        "display": "C. 6",
                        "solution": "30 ÷ 5 = 6 人（选 C）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 6 (slide_07_1.png: 第 5 课 Q1-4) =====================
    {
        "page": 6,
        "module": "m2",
        "title": "第 6 页 · 第 5 课：除法（第 1–4 题）",
        "sections": [
            {
                "code": "第5课",
                "title": "看图与数轴写出除法算式（第 1–4 题）",
                "skill": "除法概念与算式",
                "questions": [
                    {
                        "id": "s2t24-p6-Q1",
                        "num": "1",
                        "type": "number",
                        "prompt": f"把图中的铅笔两支两支地分组，可分成多少组？{html_pencils_eight()}可分成 <span class='eq-box'>?</span> 组。",
                        "unit": "组",
                        "answer": "4",
                        "display": "4 组",
                        "solution": "图中有 8 支铅笔，每 2 支一组：8 ÷ 2 = 4 组。",
                    },
                    {
                        "id": "s2t24-p6-Q2",
                        "num": "2",
                        "type": "multi_number",
                        "prompt": (
                            "根据下图，写出除法算式：<span class='eq-box'>?</span> ÷ <b>2</b> = <span class='eq-box'>?</span>"
                            f"{svg_groups(5, 2, '🍪')}"
                        ),
                        "fields": [
                            {"label": "被除数（饼干总数）", "answer": "10"},
                            {"label": "商（共几盘）", "answer": "5"},
                        ],
                        "display": "10 ÷ 2 = 5",
                        "solution": "5 盘饼干，每盘 2 片，共 10 片饼干：10 ÷ 2 = 5。",
                    },
                    {
                        "id": "s2t24-p6-Q3",
                        "num": "3",
                        "type": "multi_number",
                        "prompt": (
                            "根据数轴，完成除法算式：<span class='eq-box'>?</span> ÷ <span class='eq-box'>?</span> = <span class='eq-box'>?</span>"
                            f"{svg_div_number_line(17, {i: str(i) for i in range(17)}, start_idx=16, step_ticks=4, hops=4)}"
                        ),
                        "fields": [
                            {"label": "被除数（起点）", "answer": "16"},
                            {"label": "除数（每次减几）", "answer": "4"},
                            {"label": "商（共跳了几次）", "answer": "4"},
                        ],
                        "display": "16 ÷ 4 = 4",
                        "solution": "从 16 开始，每次向左跳 4 格（16 → 12 → 8 → 4 → 0），共跳 4 次：16 ÷ 4 = 4。",
                    },
                    {
                        "id": "s2t24-p6-Q4",
                        "num": "4",
                        "type": "multi_number",
                        "prompt": (
                            "根据以下的图和说明，完成除法算式：把兔子平分成 <b>5</b> 组。"
                            "<span class='eq-box'>?</span> ÷ <span class='eq-box'>?</span> = <span class='eq-box'>?</span>"
                            f"{svg_groups(5, 2, '🐇')}"
                        ),
                        "fields": [
                            {"label": "被除数（兔子总数）", "answer": "10"},
                            {"label": "除数（平分成几组）", "answer": "5"},
                            {"label": "商（每组有几只）", "answer": "2"},
                        ],
                        "display": "10 ÷ 5 = 2",
                        "solution": "图中共有 10 只兔子，平分成 5 组，每组 2 只：10 ÷ 5 = 2。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 7 (slide_08_1.png: 第 5 课 Q5-9) =====================
    {
        "page": 7,
        "module": "m2",
        "title": "第 7 页 · 第 5 课：除法（第 5–9 题）",
        "sections": [
            {
                "code": "第5课",
                "title": "除法文字读法、平分图与数轴（第 5–9 题）",
                "skill": "除法读写与平分",
                "questions": [
                    {
                        "id": "s2t24-p7-Q5",
                        "num": "5",
                        "type": "text",
                        "prompt": "以<b>文字</b>写出以下算式：<b>30 ÷ 5 = 6</b>",
                        "answers": ["三十除以五等于六"],
                        "display": "三十除以五等于六",
                        "placeholder": "输入中文文字...",
                        "solution": "30 ÷ 5 = 6 读作：三十除以五等于六（注意“÷”读作“除以”）。",
                    },
                    {
                        "id": "s2t24-p7-Q6",
                        "num": "6",
                        "type": "multi_number",
                        "prompt": (
                            "根据下图（5 条鱼分别放进 5 个鱼缸），写出除法算式："
                            "<span class='eq-box'>?</span> ÷ <span class='eq-box'>?</span> = <span class='eq-box'>?</span>"
                            f"{svg_groups(5, 1, label_each='🐠 ↓ 🥣')}"
                        ),
                        "fields": [
                            {"label": "被除数（鱼的总数）", "answer": "5"},
                            {"label": "除数（鱼缸数量）", "answer": "5"},
                            {"label": "商（每缸几条鱼）", "answer": "1"},
                        ],
                        "display": "5 ÷ 5 = 1",
                        "solution": "5 条鱼平分放进 5 个鱼缸，每个鱼缸有 1 条鱼：5 ÷ 5 = 1。",
                    },
                    {
                        "id": "s2t24-p7-Q7",
                        "num": "7",
                        "type": "multi_number",
                        "prompt": (
                            "平分以下的胡萝卜放入 2 个篮子，然后完成除法算式："
                            "<span class='eq-box'>?</span> ÷ <span class='eq-box'>?</span> = <span class='eq-box'>?</span>"
                            f"{html_carrots_baskets()}"
                        ),
                        "fields": [
                            {"label": "被除数（胡萝卜总数）", "answer": "6"},
                            {"label": "除数（篮子数量）", "answer": "2"},
                            {"label": "商（每篮几根）", "answer": "3"},
                        ],
                        "display": "6 ÷ 2 = 3",
                        "solution": "6 根胡萝卜平分装入 2 个篮子，每个篮子装 3 根：6 ÷ 2 = 3。",
                    },
                    {
                        "id": "s2t24-p7-Q8",
                        "num": "8",
                        "type": "multi_number",
                        "prompt": (
                            "观察下图（一盒 8 粒鸡蛋平分装进 2 个盘子），完成除法算式："
                            "<span class='eq-box'>?</span> ÷ <b>2</b> = <span class='eq-box'>?</span>"
                            f"{svg_groups(2, 4, '🥚')}"
                        ),
                        "fields": [
                            {"label": "被除数（鸡蛋总数）", "answer": "8"},
                            {"label": "商（每盘几个）", "answer": "4"},
                        ],
                        "display": "8 ÷ 2 = 4",
                        "solution": "8 个鸡蛋平分装到 2 个盘子，每盘有 4 个：8 ÷ 2 = 4。",
                    },
                    {
                        "id": "s2t24-p7-Q9",
                        "num": "9",
                        "type": "multi_number",
                        "prompt": (
                            "根据数轴，写出除法算式："
                            f"{svg_div_number_line(21, {0:'0', 5:'5', 10:'10', 15:'15', 20:'20'}, start_idx=20, step_ticks=5, hops=4, arc_below=True)}"
                        ),
                        "fields": [
                            {"label": "被除数（起点）", "answer": "20"},
                            {"label": "除数（每次减几）", "answer": "5"},
                            {"label": "商（共跳了几次）", "answer": "4"},
                        ],
                        "display": "20 ÷ 5 = 4",
                        "solution": "从 20 开始，每次向左跳 5 格（20 → 15 → 10 → 5 → 0），共跳 4 次：20 ÷ 5 = 4。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 8 (slide_09_1.png: 第 5 课 Q10-14) =====================
    {
        "page": 8,
        "module": "m2",
        "title": "第 8 页 · 第 5 课：除法（第 10–14 题 · 连减、乘除与算珠盘）",
        "sections": [
            {
                "code": "第5课",
                "title": "连减、乘除互逆与算珠盘除法（第 10–14 题）",
                "skill": "连减与乘除关系",
                "questions": [
                    {
                        "id": "s2t24-p8-Q10",
                        "num": "10",
                        "type": "multi_number",
                        "prompt": (
                            "根据以下减法算式，写出除法算式：<div class='clue-box'>"
                            "<b>15 − 5 = 10</b><br><b>10 − 5 = 5</b><br><b>5 − 5 = 0</b></div>"
                        ),
                        "fields": [
                            {"label": "被除数", "answer": "15"},
                            {"label": "除数", "answer": "5"},
                            {"label": "商（连续减了几次）", "answer": "3"},
                        ],
                        "display": "15 ÷ 5 = 3",
                        "solution": "15 连续减去 3 次 5 正好等于 0 → 15 ÷ 5 = 3。",
                    },
                    {
                        "id": "s2t24-p8-Q11a",
                        "num": "11(a)",
                        "type": "number",
                        "prompt": "在空格里填上正确的数字：<b>30 ÷ 10 =</b> <span class='eq-box'>?</span>",
                        "answer": "3",
                        "display": "3",
                        "solution": "30 里面有 3 个 10 → 30 ÷ 10 = 3。",
                    },
                    {
                        "id": "s2t24-p8-Q11b",
                        "num": "11(b)",
                        "type": "number",
                        "prompt": "在空格里填上正确的数字：<b>30 − <span class='eq-box'>?</span> = 20</b>",
                        "answer": "10",
                        "display": "10",
                        "solution": "30 − 10 = 20（连减法验证 30 ÷ 10 的第 1 步）。",
                    },
                    {
                        "id": "s2t24-p8-Q11c",
                        "num": "11(c)",
                        "type": "number",
                        "prompt": "在空格里填上正确的数字：<b>20 − <span class='eq-box'>?</span> = 10</b>",
                        "answer": "10",
                        "display": "10",
                        "solution": "20 − 10 = 10（连减法验证 30 ÷ 10 的第 2 步）。",
                    },
                    {
                        "id": "s2t24-p8-Q11d",
                        "num": "11(d)",
                        "type": "number",
                        "prompt": "在空格里填上正确的数字：<b>10 − <span class='eq-box'>?</span> = 0</b>",
                        "answer": "10",
                        "display": "10",
                        "solution": "10 − 10 = 0（共减了 3 次 10，故 30 ÷ 10 = 3）。",
                    },
                    {
                        "id": "s2t24-p8-Q12a",
                        "num": "12(a)",
                        "type": "number",
                        "prompt": "在空格里填写正确的答案：<b>8 ÷ 2 =</b> <span class='eq-box'>?</span>",
                        "answer": "4",
                        "display": "4",
                        "solution": "8 ÷ 2 = 4。",
                    },
                    {
                        "id": "s2t24-p8-Q12b",
                        "num": "12(b)",
                        "type": "number",
                        "prompt": "在空格里填写正确的答案：<b><span class='eq-box'>?</span> × 2 = 8</b>",
                        "answer": "4",
                        "display": "4",
                        "solution": "乘法与除法互为逆运算：4 × 2 = 8。",
                    },
                    {
                        "id": "s2t24-p8-Q13a",
                        "num": "13(a)",
                        "type": "number",
                        "prompt": "空格里应填上什么数字？<b><span class='eq-box'>?</span> × 4 = 32</b>",
                        "answer": "8",
                        "display": "8",
                        "solution": "8 × 4 = 32。",
                    },
                    {
                        "id": "s2t24-p8-Q13b",
                        "num": "13(b)",
                        "type": "number",
                        "prompt": "空格里应填上什么数字？<b>32 ÷ 4 =</b> <span class='eq-box'>?</span>",
                        "answer": "8",
                        "display": "8",
                        "solution": "由 8 × 4 = 32 可知 32 ÷ 4 = 8。",
                    },
                    {
                        "id": "s2t24-p8-Q14a",
                        "num": "14(a)",
                        "type": "multi_number",
                        "prompt": (
                            "看图完成除法算式（左盘为原数/被除数，右盘左起第 2 档为商数）："
                            "<span class='eq-box'>?</span> ÷ <span class='eq-box'>?</span> = <span class='eq-box'>?</span>"
                            f"{svg_abacus_transition(svg_abacus(0, 0, 8, cols=4, caption='原数（被除数）'), svg_abacus(2, 0, 0, cols=4, caption='结果（商数）'))}"
                        ),
                        "fields": [
                            {"label": "被除数（左盘读数）", "answer": "8"},
                            {"label": "除数", "answer": "4"},
                            {"label": "商数（右盘读数）", "answer": "2"},
                        ],
                        "display": "8 ÷ 4 = 2",
                        "solution": "左盘个位 = 5 + 3 = 8（被除数）；右盘商数档 = 2；因为 8 ÷ 2 = 4，所以除法算式为 8 ÷ 4 = 2。",
                    },
                    {
                        "id": "s2t24-p8-Q14b",
                        "num": "14(b)",
                        "type": "multi_number",
                        "prompt": (
                            "看图完成除法算式（左盘为原数/被除数，右盘左起第 2 档为商数）："
                            "<span class='eq-box'>?</span> ÷ <span class='eq-box'>?</span> = <span class='eq-box'>?</span>"
                            f"{svg_abacus_transition(svg_abacus(0, 4, 5, cols=4, caption='原数（被除数）'), svg_abacus(9, 0, 0, cols=4, caption='结果（商数）'))}"
                        ),
                        "fields": [
                            {"label": "被除数（左盘读数）", "answer": "45"},
                            {"label": "除数", "answer": "5"},
                            {"label": "商数（右盘读数）", "answer": "9"},
                        ],
                        "display": "45 ÷ 5 = 9",
                        "solution": "左盘十位 4、个位 5 → 45（被除数）；右盘商数档 5 + 4 = 9；因为 45 ÷ 9 = 5，所以除法算式为 45 ÷ 5 = 9。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 9 (slide_10_1.png: 第 5 课 Q15-19) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 第 5 课：除法应用题（第 15–19 题）",
        "sections": [
            {
                "code": "第5课",
                "title": "解答应用题（第 15–19 题）",
                "skill": "除法应用题强化",
                "questions": [
                    {
                        "id": "s2t24-p9-Q15",
                        "num": "15",
                        "type": "number",
                        "prompt": "姐姐把 <b>20</b> 条鱼平分给一些猫，每只猫得到 <b>4</b> 条鱼，可分给多少只猫？",
                        "unit": "只猫",
                        "answer": "5",
                        "display": "5 只猫",
                        "solution": "20 ÷ 4 = 5。答：可分给 5 只猫。",
                    },
                    {
                        "id": "s2t24-p9-Q16",
                        "num": "16",
                        "type": "number",
                        "prompt": "妈妈把 <b>16</b> 个红毛丹平分给 <b>2</b> 个孩子。每个孩子可得多少个红毛丹？",
                        "unit": "个红毛丹",
                        "answer": "8",
                        "display": "8 个红毛丹",
                        "solution": "16 ÷ 2 = 8。答：每个孩子可得 8 个红毛丹。",
                    },
                    {
                        "id": "s2t24-p9-Q17",
                        "num": "17",
                        "type": "number",
                        "prompt": "一名工人把 <b>60</b> 个鸡蛋分成每 <b>10</b> 个一盒，可分成多少盒？",
                        "unit": "盒",
                        "answer": "6",
                        "display": "6 盒",
                        "solution": "60 ÷ 10 = 6。答：可分成 6 盒。",
                    },
                    {
                        "id": "s2t24-p9-Q18",
                        "num": "18",
                        "type": "number",
                        "prompt": "林伯伯把 <b>30</b> 个月饼平分装成 <b>5</b> 盒，每个盒里有多少个月饼？",
                        "unit": "个月饼",
                        "answer": "6",
                        "display": "6 个月饼",
                        "solution": "30 ÷ 5 = 6。答：每个盒里有 6 个月饼。",
                    },
                    {
                        "id": "s2t24-p9-Q19",
                        "num": "19",
                        "type": "number",
                        "prompt": "妈妈把 <b>40</b> 串葡萄平分成 <b>10</b> 盘。每盘有多少串葡萄？",
                        "unit": "串葡萄",
                        "answer": "4",
                        "display": "4 串葡萄",
                        "solution": "40 ÷ 10 = 4。答：每盘有 4 串葡萄。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 10 (slide_11_1.png: 第 5 课 Q20-24) =====================
    {
        "page": 10,
        "module": "m2",
        "title": "第 10 页 · 第 5 课：除法应用题（第 20–24 题）",
        "sections": [
            {
                "code": "第5课",
                "title": "解答应用题（第 20–24 题）",
                "skill": "除法应用题强化",
                "questions": [
                    {
                        "id": "s2t24-p10-Q20",
                        "num": "20",
                        "type": "number",
                        "prompt": "弟弟把 <b>36</b> 片巧克力平分给 <b>4</b> 个朋友，每个朋友得多少片巧克力？",
                        "unit": "片巧克力",
                        "answer": "9",
                        "display": "9 片巧克力",
                        "solution": "36 ÷ 4 = 9。答：每个朋友得 9 片巧克力。",
                    },
                    {
                        "id": "s2t24-p10-Q21",
                        "num": "21",
                        "type": "number",
                        "prompt": "礼堂里的 <b>40</b> 张桌子被平分排成 <b>5</b> 行。每行有多少张桌子？",
                        "unit": "张桌子",
                        "answer": "8",
                        "display": "8 张桌子",
                        "solution": "40 ÷ 5 = 8。答：每行有 8 张桌子。",
                    },
                    {
                        "id": "s2t24-p10-Q22",
                        "num": "22",
                        "type": "number",
                        "prompt": "哥哥把 <b>28</b> 个西瓜平分装进 <b>4</b> 个箩。每个箩有多少个西瓜？",
                        "unit": "个西瓜",
                        "answer": "7",
                        "display": "7 个西瓜",
                        "solution": "28 ÷ 4 = 7。答：每个箩有 7 个西瓜。",
                    },
                    {
                        "id": "s2t24-p10-Q23",
                        "num": "23",
                        "type": "number",
                        "prompt": "叔叔把 <b>10</b> 个豆沙包平分给 <b>10</b> 个小孩。每个小孩得多少个豆沙包？",
                        "unit": "个豆沙包",
                        "answer": "1",
                        "display": "1 个豆沙包",
                        "solution": "10 ÷ 10 = 1。答：每个小孩得 1 个豆沙包。",
                    },
                    {
                        "id": "s2t24-p10-Q24",
                        "num": "24",
                        "badge": "隐含人数",
                        "type": "number",
                        "prompt": "爸爸把 <b>24</b> 个山竹平分给<b>子康、子健、子辉和子信</b>。每人可得多少个山竹？",
                        "unit": "个山竹",
                        "answer": "6",
                        "display": "6 个山竹",
                        "solution": "共有 4 个孩子（子康、子健、子辉、子信）：24 ÷ 4 = 6。答：每人可得 6 个山竹。",
                    },
                ],
            },
        ],
    },
]


def verify():
    # 1. Structural & uniqueness assertions
    allowed_types = {
        "number", "divrem", "text", "choice", "sequence", "order",
        "multi_number", "place_analysis", "value_analysis",
        "equation_unknown", "choice_and_proof", "range_number", "range_set",
    }
    q_by_id = {}
    page_nums = [p["page"] for p in PAGES]
    assert page_nums == list(range(1, 11)), f"Expected pages 1..10, got {page_nums}"
    mod_pages = [pg for m in META["modules"] for pg in m["pages"]]
    assert mod_pages == page_nums, f"Module pages mismatch: {mod_pages}"

    for p in PAGES:
        for s in p["sections"]:
            for q in s["questions"]:
                qid = q["id"]
                assert qid.startswith("s2t24-"), f"Invalid id prefix: {qid}"
                assert qid not in q_by_id, f"Duplicate id: {qid}"
                assert q["type"] in allowed_types, f"Unsupported type: {q['type']}"
                q_by_id[qid] = q

    # 2. Mathematical verification against official answer keys (Slide 12)
    # 测验 5 A (Grouping)
    for qid, a, b, c in [
        ("s2t24-p1-A1", 12, 2, 6),
        ("s2t24-p1-A2", 35, 5, 7),
        ("s2t24-p1-A3", 40, 10, 4),
        ("s2t24-p1-A4", 24, 4, 6),
    ]:
        assert a // b == c and a % b == 0
        assert [f["answer"] for f in q_by_id[qid]["fields"]] == [str(a), str(b), str(c)]

    # 测验 5 B (Sharing)
    for qid, a, b, c in [
        ("s2t24-p1-B1", 20, 2, 10),
        ("s2t24-p1-B2", 15, 5, 3),
        ("s2t24-p2-B3", 30, 10, 3),
        ("s2t24-p2-B4", 24, 4, 6),
    ]:
        assert a // b == c and a % b == 0
        assert [f["answer"] for f in q_by_id[qid]["fields"]] == [str(a), str(b), str(c)]

    # 测验 5 C (Number line division)
    for qid, a, b, c in [
        ("s2t24-p2-C1", 18, 2, 9),
        ("s2t24-p2-C2", 20, 4, 5),
        ("s2t24-p2-C3", 45, 5, 9),
        ("s2t24-p2-C4", 70, 10, 7),
    ]:
        assert a // b == c and a % b == 0
        assert [f["answer"] for f in q_by_id[qid]["fields"]] == [str(a), str(b), str(c)]

    # 测验 5 D (Abacus quotient)
    assert 35 // 5 == int(q_by_id["s2t24-p3-D1"]["answer"]) == 7
    assert 24 // 4 == int(q_by_id["s2t24-p3-D2"]["answer"]) == 6

    # 测验 5 E (Long division)
    for qid, a, b in [
        ("s2t24-p3-E1", 16, 2), ("s2t24-p3-E2", 18, 2), ("s2t24-p3-E3", 12, 4), ("s2t24-p3-E4", 28, 4),
        ("s2t24-p3-E5", 15, 5), ("s2t24-p3-E6", 40, 5), ("s2t24-p3-E7", 80, 10), ("s2t24-p3-E8", 90, 10),
    ]:
        assert a % b == 0 and a // b == int(q_by_id[qid]["answer"])

    # 测验 5 F (Vertical division)
    for qid, a, b in [
        ("s2t24-p3-F1", 20, 2), ("s2t24-p3-F2", 20, 5), ("s2t24-p3-F3", 16, 4),
        ("s2t24-p3-F4", 70, 10), ("s2t24-p3-F5", 10, 2), ("s2t24-p3-F6", 32, 4),
    ]:
        assert a % b == 0 and a // b == int(q_by_id[qid]["answer"])

    # 测验 5 G (Fill in blanks)
    assert 12 // int(q_by_id["s2t24-p4-G1"]["answer"]) == 6
    assert int(q_by_id["s2t24-p4-G2"]["answer"]) // 4 == 3
    assert int(q_by_id["s2t24-p4-G3"]["answer"]) // 2 == 7
    assert 15 // int(q_by_id["s2t24-p4-G4"]["answer"]) == 3
    assert 32 // int(q_by_id["s2t24-p4-G5"]["answer"]) == 8
    assert int(q_by_id["s2t24-p4-G6"]["answer"]) // 9 == 5
    assert int(q_by_id["s2t24-p4-G7"]["answer"]) // 10 == 6
    assert 16 // int(q_by_id["s2t24-p4-G8"]["answer"]) == 4
    assert 45 // int(q_by_id["s2t24-p4-G9"]["answer"]) == 9
    assert int(q_by_id["s2t24-p4-G10"]["answer"]) // 2 == 9

    # 测验 5 H (Word problems)
    assert 20 // 2 == int(q_by_id["s2t24-p4-H1"]["answer"]) == 10
    assert 40 // 5 == int(q_by_id["s2t24-p4-H2"]["answer"]) == 8
    assert 90 // 10 == int(q_by_id["s2t24-p4-H3"]["answer"]) == 9
    assert 24 // (1 + 1 + 2) == int(q_by_id["s2t24-p4-H4"]["answer"]) == 6

    # 测验 5 I (MCQ 1-10: D, C, C, D, B, A, B, A, B, C)
    expected_i = [
        ("s2t24-p5-I1", "D. 24 ÷ 4 = 6"),
        ("s2t24-p5-I2", "C. 45 ÷ 5"),
        ("s2t24-p5-I3", "C. 2"),
        ("s2t24-p5-I4", "D. 7"),
        ("s2t24-p5-I5", "B. 5"),
        ("s2t24-p5-I6", "A. 14 ÷ 2 = 7"),
        ("s2t24-p5-I7", "B. 8"),
        ("s2t24-p5-I8", "A. 6"),
        ("s2t24-p5-I9", "B. 9"),
        ("s2t24-p5-I10", "C. 6"),
    ]
    for qid, ans in expected_i:
        assert q_by_id[qid]["answer"] == ans
        assert ans in q_by_id[qid]["options"]
    assert 24 // 4 == 6 and 45 // 5 == 9 and 20 // 10 == 2 and 28 // 7 == 4 and 25 // 5 == 5
    assert 14 // 2 == 7 and 40 // 5 == 8 and 24 // (1 + 3) == 6 and 18 // 2 == 9 and 30 // 5 == 6

    # 第 5 课 Q1-Q14
    assert 8 // 2 == int(q_by_id["s2t24-p6-Q1"]["answer"]) == 4
    assert [f["answer"] for f in q_by_id["s2t24-p6-Q2"]["fields"]] == ["10", "5"] and 10 // 2 == 5
    assert [f["answer"] for f in q_by_id["s2t24-p6-Q3"]["fields"]] == ["16", "4", "4"] and 16 // 4 == 4
    assert [f["answer"] for f in q_by_id["s2t24-p6-Q4"]["fields"]] == ["10", "5", "2"] and 10 // 5 == 2
    assert q_by_id["s2t24-p7-Q5"]["answers"] == ["三十除以五等于六"]
    assert [f["answer"] for f in q_by_id["s2t24-p7-Q6"]["fields"]] == ["5", "5", "1"] and 5 // 5 == 1
    assert [f["answer"] for f in q_by_id["s2t24-p7-Q7"]["fields"]] == ["6", "2", "3"] and 6 // 2 == 3
    assert [f["answer"] for f in q_by_id["s2t24-p7-Q8"]["fields"]] == ["8", "4"] and 8 // 2 == 4
    assert [f["answer"] for f in q_by_id["s2t24-p7-Q9"]["fields"]] == ["20", "5", "4"] and 20 // 5 == 4
    assert [f["answer"] for f in q_by_id["s2t24-p8-Q10"]["fields"]] == ["15", "5", "3"] and 15 // 5 == 3
    assert 30 // 10 == int(q_by_id["s2t24-p8-Q11a"]["answer"]) == 3
    assert 30 - int(q_by_id["s2t24-p8-Q11b"]["answer"]) == 20
    assert 20 - int(q_by_id["s2t24-p8-Q11c"]["answer"]) == 10
    assert 10 - int(q_by_id["s2t24-p8-Q11d"]["answer"]) == 0
    assert 8 // 2 == int(q_by_id["s2t24-p8-Q12a"]["answer"]) == 4
    assert int(q_by_id["s2t24-p8-Q12b"]["answer"]) * 2 == 8
    assert int(q_by_id["s2t24-p8-Q13a"]["answer"]) * 4 == 32
    assert 32 // 4 == int(q_by_id["s2t24-p8-Q13b"]["answer"]) == 8
    assert [f["answer"] for f in q_by_id["s2t24-p8-Q14a"]["fields"]] == ["8", "4", "2"] and 8 // 4 == 2
    assert [f["answer"] for f in q_by_id["s2t24-p8-Q14b"]["fields"]] == ["45", "5", "9"] and 45 // 5 == 9

    # 第 5 课 Q15-Q24 (Word problems)
    for qid, a, b in [
        ("s2t24-p9-Q15", 20, 4),
        ("s2t24-p9-Q16", 16, 2),
        ("s2t24-p9-Q17", 60, 10),
        ("s2t24-p9-Q18", 30, 5),
        ("s2t24-p9-Q19", 40, 10),
        ("s2t24-p10-Q20", 36, 4),
        ("s2t24-p10-Q21", 40, 5),
        ("s2t24-p10-Q22", 28, 4),
        ("s2t24-p10-Q23", 10, 10),
        ("s2t24-p10-Q24", 24, 4),
    ]:
        assert a % b == 0 and a // b == int(q_by_id[qid]["answer"])

    total_q = len(q_by_id)
    print(f"[OK] S2 MM V1 Topic 2.4 verified: {len(PAGES)} pages, {total_q} interactive questions!")


if __name__ == "__main__":
    verify()
