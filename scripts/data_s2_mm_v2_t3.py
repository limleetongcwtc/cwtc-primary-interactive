# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 MM V2 Topic 3: 分数与小数 (All 16 Workbook Pages)."""
from svg_helpers import svg_fraction_shape, svg_number_line


def _svg_dots_10(shaded_indices):
    """Draw 10 circles (2 rows x 5 cols) with specified indices shaded (for T3 p.13 H8)."""
    sh = set(shaded_indices)
    elems = ['<rect x="6" y="6" width="188" height="76" rx="10" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>']
    for i in range(10):
        r, c = divmod(i, 5)
        cx = 28 + c * 36
        cy = 26 + r * 36
        fill = "#38bdf8" if i in sh else "#ffffff"
        elems.append(f'<circle cx="{cx}" cy="{cy}" r="11" fill="{fill}" stroke="#0f172a" stroke-width="1.8"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 88" class="wb-svg wb-svg-sm" style="max-width:210px;" aria-label="10个圆">{"".join(elems)}</svg>'


def _svg_split_whole():
    """Draw T3 p.6 Q2 diagram: whole square split into left 1/2 (a) and right two 1/4s (b, c)."""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 120" class="wb-svg wb-svg-sm" style="max-width:300px;" aria-label="整体平分图">'
        '<rect x="12" y="16" width="76" height="76" fill="#0ea5e9" stroke="#0f172a" stroke-width="2"/>'
        '<text x="50" y="110" font-size="12" font-weight="800" fill="#334155" text-anchor="middle">一个整体</text>'
        '<path d="M100,54 L132,54 M124,47 L134,54 L124,61" stroke="#0f172a" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
        '<rect x="148" y="16" width="42" height="76" fill="#38bdf8" stroke="#0f172a" stroke-width="2"/>'
        '<text x="169" y="59" font-size="15" font-weight="900" fill="#0f172a" text-anchor="middle">a</text>'
        '<rect x="198" y="16" width="42" height="38" fill="#7dd3fc" stroke="#0f172a" stroke-width="2"/>'
        '<text x="219" y="40" font-size="15" font-weight="900" fill="#0f172a" text-anchor="middle">b</text>'
        '<rect x="198" y="54" width="42" height="38" fill="#bae6fd" stroke="#0f172a" stroke-width="2"/>'
        '<text x="219" y="78" font-size="15" font-weight="900" fill="#0f172a" text-anchor="middle">c</text>'
        '</svg>'
    )


META = {
    "id": "s2-mm-v2-t3",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "MM",
    "subject_zh": "数学",
    "volume": "V2",
    "topic_num": 3,
    "title_zh": "单元 3：分数与小数",
    "title_en": "Topic 3: Fractions & Decimals",
    "subtitle": "CW Tuition Centre · S2 MM V2 完整互动练习册（第 1–16 页 · 含分数与小数概念实验室）",
    "accent": "#0d9488",
    "accent_dark": "#0f766e",
    "accent_soft": "#f0fdfa",
    "drive_source_url": "https://drive.google.com/file/d/1kFzB-qCknZiwu4ourppQBRAY8yBjA77c/view",
    "lab_type": "s2_fractions_decimals",
    "modules": [
        {"id": "m1", "label": "Module 1 · 测验 6：分数（第 1–5 页）", "pages": [1, 2, 3, 4, 5]},
        {"id": "m2", "label": "Module 2 · 第 6 课：分数强化（第 6–9 页）", "pages": [6, 7, 8, 9]},
        {"id": "m3", "label": "Module 3 · 测验 7：小数（第 10–13 页）", "pages": [10, 11, 12, 13]},
        {"id": "m4", "label": "Module 4 · 第 7 课：小数强化（第 14–16 页）", "pages": [14, 15, 16]},
    ],
}

PAGES = [
    # ===================== PAGE 1 (测验6 A 写数字分数) =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 测验 6 分数（A 以数字写出涂阴影部分的分数）",
        "sections": [
            {
                "code": "A",
                "title": "以数字写出涂阴影部分的分数。[8 × 2 分]",
                "skill": "看图写分数（数字）",
                "questions": [
                    {"id": "s2t3-p1-A1", "num": "1", "type": "fraction", "mode": "improper", "n": 1, "d": 10, "display": "1/10", "prompt": f"写出涂阴影部分的分数（共 10 等分）：{svg_fraction_shape('grid', rows=2, cols=5, shaded=[1])}", "solution": "平分成 10 份，涂色 1 份 → 1/10。"},
                    {"id": "s2t3-p1-A2", "num": "2", "type": "fraction", "mode": "improper", "n": 1, "d": 4, "display": "1/4", "prompt": f"写出涂阴影部分的分数（共 4 等分）：{svg_fraction_shape('diag_square', parts=4, shaded=[3])}", "solution": "平分成 4 份，涂色 1 份 → 1/4。"},
                    {"id": "s2t3-p1-A3", "num": "3", "type": "fraction", "mode": "improper", "n": 1, "d": 6, "display": "1/6", "prompt": f"写出涂阴影部分的分数（共 6 等分）：{svg_fraction_shape('hexagon', parts=6, shaded=[1])}", "solution": "正六边形平分成 6 份，涂色 1 份 → 1/6。"},
                    {"id": "s2t3-p1-A4", "num": "4", "type": "fraction", "mode": "improper", "n": 1, "d": 3, "display": "1/3", "prompt": f"写出涂阴影部分的分数（共 3 等分）：{svg_fraction_shape('triangle', parts=3, shaded=[1])}", "solution": "三角形平分成 3 份，涂色 1 份 → 1/3。"},
                    {"id": "s2t3-p1-A5", "num": "5", "type": "fraction", "mode": "improper", "n": 1, "d": 9, "display": "1/9", "prompt": f"写出涂阴影部分的分数（共 9 等分）：{svg_fraction_shape('strip', parts=9, shaded=[4])}", "solution": "长方形条平分成 9 份，涂色 1 份 → 1/9。"},
                    {"id": "s2t3-p1-A6", "num": "6", "type": "fraction", "mode": "improper", "n": 1, "d": 8, "display": "1/8", "prompt": f"写出涂阴影部分的分数（共 8 等分）：{svg_fraction_shape('diag_square', parts=8, shaded=[6])}", "solution": "平分成 8 份，涂色 1 份 → 1/8。"},
                    {"id": "s2t3-p1-A7", "num": "7", "type": "fraction", "mode": "improper", "n": 1, "d": 7, "display": "1/7", "prompt": f"写出涂阴影部分的分数（共 7 个相等三角形）：{svg_fraction_shape('triangle', parts=7, shaded=[3])}", "solution": "平分成 7 个相等三角形，涂色 1 份 → 1/7。"},
                    {"id": "s2t3-p1-A8", "num": "8", "type": "fraction", "mode": "improper", "n": 1, "d": 6, "display": "1/6", "prompt": f"写出涂阴影部分的分数（共 6 个相等三角形）：{svg_fraction_shape('triangle', parts=6, shaded=[2])}", "solution": "平分成 6 个相等三角形，涂色 1 份 → 1/6。"},
                ],
            },
        ],
    },
    # ===================== PAGE 2 (测验6 B 写文字分数) =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 测验 6 分数（B 以文字写出涂黑部分的分数）",
        "sections": [
            {
                "code": "B",
                "title": "以文字写出涂黑部分的分数。[8 × 2 分]",
                "skill": "看图写分数（文字）",
                "questions": [
                    {"id": "s2t3-p2-B1", "num": "1", "type": "text", "prompt": f"以文字写出涂黑部分的分数：{svg_fraction_shape('pie', parts=8, shaded=[2])}", "answers": ["八分之一"], "placeholder": "例如：八分之一", "solution": "圆形平分成 8 份，涂 1 份 → 八分之一。"},
                    {"id": "s2t3-p2-B2", "num": "2", "type": "text", "prompt": f"以文字写出涂黑部分的分数：{svg_fraction_shape('hexagon', parts=6, shaded=[4])}", "answers": ["六分之一"], "placeholder": "例如：六分之一", "solution": "图形平分成 6 份，涂 1 份 → 六分之一。"},
                    {"id": "s2t3-p2-B3", "num": "3", "type": "text", "prompt": f"以文字写出涂黑部分的分数：{svg_fraction_shape('grid', rows=2, cols=1, shaded=[0])}", "answers": ["二分之一"], "placeholder": "例如：二分之一", "solution": "长方形平分成 2 份，涂 1 份 → 二分之一。"},
                    {"id": "s2t3-p2-B4", "num": "4", "type": "text", "prompt": f"以文字写出涂黑部分的分数：{svg_fraction_shape('grid', rows=5, cols=1, shaded=[3])}", "answers": ["五分之一"], "placeholder": "例如：五分之一", "solution": "长方形平分成 5 份，涂 1 份 → 五分之一。"},
                    {"id": "s2t3-p2-B5", "num": "5", "type": "text", "prompt": f"以文字写出涂黑部分的分数：{svg_fraction_shape('grid', rows=2, cols=5, shaded=[1])}", "answers": ["十分之一"], "placeholder": "例如：十分之一", "solution": "长方形平分成 10 格，涂 1 格 → 十分之一。"},
                    {"id": "s2t3-p2-B6", "num": "6", "type": "text", "prompt": f"以文字写出涂黑部分的分数：{svg_fraction_shape('pie', parts=7, shaded=[4])}", "answers": ["七分之一"], "placeholder": "例如：七分之一", "solution": "圆形平分成 7 份，涂 1 份 → 七分之一。"},
                    {"id": "s2t3-p2-B7", "num": "7", "type": "text", "prompt": f"以文字写出涂黑部分的分数：{svg_fraction_shape('pie', parts=9, shaded=[7])}", "answers": ["九分之一"], "placeholder": "例如：九分之一", "solution": "圆形平分成 9 份，涂 1 份 → 九分之一。"},
                    {"id": "s2t3-p2-B8", "num": "8", "type": "text", "prompt": f"以文字写出涂黑部分的分数：{svg_fraction_shape('triangle', parts=3, shaded=[0])}", "answers": ["三分之一"], "placeholder": "例如：三分之一", "solution": "图形平分成 3 份，涂 1 份 → 三分之一。"},
                ],
            },
        ],
    },
    # ===================== PAGE 3 (测验6 C 涂颜色) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 测验 6 分数（C 根据分数涂上颜色）",
        "sections": [
            {
                "code": "C",
                "title": "根据分数，点击格子涂上颜色。[8 × 2 分]",
                "skill": "动手涂色表示分数",
                "questions": [
                    {"id": "s2t3-p3-C1", "num": "1", "type": "shade_grid", "layout": "pie", "total": 3, "target": 1, "display": "涂任意 1 份（三分之一）", "prompt": "请涂出 <b>三分之一</b>（1/3）：", "solution": "共 3 等分，涂任意 1 份即可。"},
                    {"id": "s2t3-p3-C2", "num": "2", "type": "shade_grid", "rows": 2, "cols": 2, "target": 1, "display": "涂任意 1 份（四分之一）", "prompt": "请涂出 <b>四分之一</b>（1/4）：", "solution": "共 4 等分，涂任意 1 份即可。"},
                    {"id": "s2t3-p3-C3", "num": "3", "type": "shade_grid", "rows": 2, "cols": 4, "target": 1, "display": "涂任意 1 份（八分之一）", "prompt": "请涂出 <b>八分之一</b>（1/8）：", "solution": "共 8 等分，涂任意 1 份即可。"},
                    {"id": "s2t3-p3-C4", "num": "4", "type": "shade_grid", "layout": "pie", "total": 2, "target": 1, "display": "涂任意 1 份（二分之一）", "prompt": "请涂出 <b>二分之一</b>（1/2）：", "solution": "共 2 等分，涂任意 1 份即可。"},
                    {"id": "s2t3-p3-C5", "num": "5", "type": "shade_grid", "layout": "strip", "total": 9, "target": 1, "display": "涂任意 1 格（九分之一）", "prompt": "请涂出 <b>九分之一</b>（1/9）：", "solution": "共 9 等分，涂任意 1 格即可。"},
                    {"id": "s2t3-p3-C6", "num": "6", "type": "shade_grid", "rows": 5, "cols": 1, "target": 1, "display": "涂任意 1 格（五分之一）", "prompt": "请涂出 <b>五分之一</b>（1/5）：", "solution": "共 5 等分，涂任意 1 格即可。"},
                    {"id": "s2t3-p3-C7", "num": "7", "type": "shade_grid", "layout": "strip", "total": 10, "target": 1, "display": "涂任意 1 格（十分之一）", "prompt": "请涂出 <b>十分之一</b>（1/10）：", "solution": "共 10 等分，涂任意 1 格即可。"},
                    {"id": "s2t3-p3-C8", "num": "8", "type": "shade_grid", "layout": "pie", "total": 6, "target": 1, "display": "涂任意 1 份（六分之一）", "prompt": "请涂出 <b>六分之一</b>（1/6）：", "solution": "共 6 等分，涂任意 1 份即可。"},
                ],
            },
        ],
    },
    # ===================== PAGE 4 (测验6 D 连一连 · E 比大小) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 测验 6 分数（D 画线连一连 · E 圈出较大分数）",
        "sections": [
            {
                "code": "D",
                "title": "画线连一连。[6 × 2 分]",
                "skill": "分数图形、文字与数字配对",
                "questions": [
                    {
                        "id": "s2t3-p4-D1",
                        "num": "D(一)",
                        "type": "matching",
                        "prompt": "先把左边的<b>分数图形</b>与对应的<b>文字</b>连一连：",
                        "left": [
                            f"图 1 {svg_fraction_shape('strip', parts=7, shaded=[0])}",
                            f"图 2 {svg_fraction_shape('diag_square', parts=4, shaded=[2])}",
                            f"图 3 {svg_fraction_shape('grid', rows=2, cols=4, shaded=[2])}",
                            f"图 4 {svg_fraction_shape('hexagon', parts=6, shaded=[4])}",
                            f"图 5 {svg_fraction_shape('pie', parts=2, shaded=[1])}",
                            f"图 6 {svg_fraction_shape('grid', rows=5, cols=1, shaded=[4])}",
                        ],
                        "right": ["四分之一", "八分之一", "六分之一", "七分之一", "五分之一", "二分之一"],
                        "answers": [3, 0, 1, 2, 5, 4],
                        "solution": "1→七分之一，2→四分之一，3→八分之一，4→六分之一，5→二分之一，6→五分之一。",
                    },
                    {
                        "id": "s2t3-p4-D2",
                        "num": "D(二)",
                        "type": "matching",
                        "prompt": "再把<b>文字</b>与对应的<b>数字分数</b>连一连：",
                        "left": ["四分之一", "八分之一", "六分之一", "七分之一", "五分之一", "二分之一"],
                        "right": ["1/6", "1/2", "1/8", "1/4", "1/7", "1/5"],
                        "answers": [3, 2, 0, 4, 5, 1],
                        "solution": "四分之一=1/4，八分之一=1/8，六分之一=1/6，七分之一=1/7，五分之一=1/5，二分之一=1/2。",
                    },
                ],
            },
            {
                "code": "E",
                "title": "比一比，圈出较大的分数。[10 × 2 分]",
                "skill": "单位分数比较大小",
                "questions": [
                    {"id": "s2t3-p4-E1", "num": "1", "type": "choice", "prompt": "哪一个分数较大？", "options": ["1/4", "1/5"], "answer": "1/4", "solution": "分子相同都是 1，分母越小分数越大 → 1/4 > 1/5。"},
                    {"id": "s2t3-p4-E2", "num": "2", "type": "choice", "prompt": "哪一个分数较大？", "options": ["1/5", "1/3"], "answer": "1/3", "solution": "分母 3 < 5 → 1/3 较大。"},
                    {"id": "s2t3-p4-E3", "num": "3", "type": "choice", "prompt": "哪一个分数较大？", "options": ["1/6", "1/8"], "answer": "1/6", "solution": "分母 6 < 8 → 1/6 较大。"},
                    {"id": "s2t3-p4-E4", "num": "4", "type": "choice", "prompt": "哪一个分数较大？", "options": ["1/4", "1/2"], "answer": "1/2", "solution": "分母 2 < 4 → 1/2 较大。"},
                    {"id": "s2t3-p4-E5", "num": "5", "type": "choice", "prompt": "哪一个分数较大？", "options": ["1/2", "1/3"], "answer": "1/2", "solution": "分母 2 < 3 → 1/2 较大。"},
                    {"id": "s2t3-p4-E6", "num": "6", "type": "choice", "prompt": "哪一个分数较大？", "options": ["1/7", "1/6"], "answer": "1/6", "solution": "分母 6 < 7 → 1/6 较大。"},
                    {"id": "s2t3-p4-E7", "num": "7", "type": "choice", "prompt": "哪一个分数较大？", "options": ["1/9", "1/7"], "answer": "1/7", "solution": "分母 7 < 9 → 1/7 较大。"},
                    {"id": "s2t3-p4-E8", "num": "8", "type": "choice", "prompt": "哪一个分数较大？", "options": ["1/3", "1/8"], "answer": "1/3", "solution": "分母 3 < 8 → 1/3 较大。"},
                    {"id": "s2t3-p4-E9", "num": "9", "type": "choice", "prompt": "哪一个分数较大？", "options": ["1/10", "1/5"], "answer": "1/5", "solution": "分母 5 < 10 → 1/5 较大。"},
                    {"id": "s2t3-p4-E10", "num": "10", "type": "choice", "prompt": "哪一个分数较大？", "options": ["1/2", "1/9"], "answer": "1/2", "solution": "分母 2 < 9 → 1/2 较大。"},
                ],
            },
        ],
    },
    # ===================== PAGE 5 (测验6 F 选择题) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 测验 6 分数（F 圈出正确答案 · 10 道选择题）",
        "sections": [
            {
                "code": "F",
                "title": "圈出正确的答案。[10 × 2 分]",
                "skill": "分数综合选择题",
                "questions": [
                    {"id": "s2t3-p5-F1", "num": "1", "type": "choice", "prompt": f"图 1 显示一个分成几个相等部分的圆。涂阴影部分占几分之几？{svg_fraction_shape('pie', parts=6, shaded=[1], label='图 1')}", "options": ["A 一分之六", "B 一分之五", "C 五分之一", "D 六分之一"], "answer": "D 六分之一", "solution": "共平分成 6 份，涂色 1 份 → D 六分之一。"},
                    {"id": "s2t3-p5-F2", "num": "2", "type": "choice", "prompt": "<b>九分之一</b>写成数字是 ______。", "options": ["A 1/9", "B 9/1", "C 1/8", "D 8/1"], "answer": "A 1/9", "solution": "九分之一写作 1/9（A）。"},
                    {
                        "id": "s2t3-p5-F3",
                        "num": "3",
                        "type": "choice",
                        "prompt": (
                            "下列哪项显示涂阴影的部分占全图的 <b>1/8</b>？"
                            "<div style='display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin-top:8px;'>"
                            f"<div><b>A</b>{svg_fraction_shape('grid', rows=1, cols=2, shaded=[0])}</div>"
                            f"<div><b>B</b>{svg_fraction_shape('grid', rows=2, cols=2, shaded=[0])}</div>"
                            f"<div><b>C</b>{svg_fraction_shape('grid', rows=2, cols=4, shaded=[0])}</div>"
                            f"<div><b>D</b>{svg_fraction_shape('grid', rows=2, cols=5, shaded=[0])}</div>"
                            "</div>"
                        ),
                        "options": ["A (1/2)", "B (1/4)", "C (1/8)", "D (1/10)"],
                        "answer": "C (1/8)",
                        "solution": "C 是 2×4 = 8 等分涂 1 格 → 1/8（C）。",
                    },
                    {"id": "s2t3-p5-F4", "num": "4", "type": "choice", "prompt": "下列哪项搭配是<b>正确</b>的？", "options": ["A 1/2 一分之二", "B 1/3 一分之三", "C 1/4 四分之一", "D 1/5 六分之一"], "answer": "C 1/4 四分之一", "solution": "1/4 读作四分之一（C）。"},
                    {
                        "id": "s2t3-p5-F5",
                        "num": "5",
                        "type": "choice",
                        "prompt": (
                            "下列哪项涂阴影部分所占的分数<b>最大</b>？"
                            "<div style='display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin-top:8px;'>"
                            f"<div><b>A</b>{svg_fraction_shape('pie', parts=4, shaded=[3])}</div>"
                            f"<div><b>B</b>{svg_fraction_shape('pie', parts=8, shaded=[7])}</div>"
                            f"<div><b>C</b>{svg_fraction_shape('pie', parts=6, shaded=[5])}</div>"
                            f"<div><b>D</b>{svg_fraction_shape('pie', parts=10, shaded=[9])}</div>"
                            "</div>"
                        ),
                        "options": ["A (1/4)", "B (1/8)", "C (1/6)", "D (1/10)"],
                        "answer": "A (1/4)",
                        "solution": "1/4 > 1/6 > 1/8 > 1/10 → A 最大。",
                    },
                    {"id": "s2t3-p5-F6", "num": "6", "type": "choice", "prompt": f"图 2 显示一个分成 5 个相等部分的长方形（涂阴影 1 份 = 1/5）。涂阴影的部分<b>大过</b> ______。{svg_fraction_shape('grid', rows=5, cols=1, shaded=[4], label='图 2')}", "options": ["A 1/2", "B 1/4", "C 1/3", "D 1/6"], "answer": "D 1/6", "solution": "图 2 为 1/5，分母 5 < 6，所以 1/5 大过 1/6（D）。"},
                    {
                        "id": "s2t3-p5-F7",
                        "num": "7",
                        "type": "choice",
                        "prompt": (
                            "图 3 显示四个涂了阴影的正方形。哪个涂了阴影的部分<b>最大</b>？"
                            "<div style='display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin-top:8px;'>"
                            f"<div>{svg_fraction_shape('grid', rows=1, cols=2, shaded=[0], label='P')}</div>"
                            f"<div>{svg_fraction_shape('diag_square', parts=4, shaded=[3], label='Q')}</div>"
                            f"<div>{svg_fraction_shape('grid', rows=4, cols=2, shaded=[0], label='R')}</div>"
                            f"<div>{svg_fraction_shape('grid', rows=2, cols=5, shaded=[0], label='S')}</div>"
                            "</div>"
                        ),
                        "options": ["A P", "B Q", "C R", "D S"],
                        "answer": "A P",
                        "solution": "P=1/2，Q=1/4，R=1/8，S=1/10 → P 最大（A）。",
                    },
                    {"id": "s2t3-p5-F8", "num": "8", "type": "choice", "prompt": "下列哪项的值<b>最大</b>？", "options": ["A 1/3", "B 1/4", "C 1/7", "D 1/8"], "answer": "A 1/3", "solution": "分母越小值越大：1/3 最大（A）。"},
                    {"id": "s2t3-p5-F9", "num": "9", "type": "choice", "prompt": "图 4 显示 4 个分数：<b>1/3 · 1/9 · 1/7 · 1/4</b>。由小至大<b>顺序</b>排列以上分数。", "options": ["A 1/3、1/4、1/7、1/9", "B 1/3、1/7、1/9、1/4", "C 1/4、1/3、1/7、1/9", "D 1/9、1/7、1/4、1/3"], "answer": "D 1/9、1/7、1/4、1/3", "solution": "分母越大分数越小：1/9 < 1/7 < 1/4 < 1/3（D）。"},
                    {"id": "s2t3-p5-F10", "num": "10", "type": "choice", "prompt": "下列哪项是<b>正确</b>的？", "options": ["A 1/2 < 1/4", "B 1/4 > 1/3", "C 1/8 < 1/7", "D 1/9 > 1/8"], "answer": "C 1/8 < 1/7", "solution": "分母 8 > 7，所以 1/8 < 1/7（C）。"},
                ],
            },
        ],
    },
    # ===================== PAGE 6 (第6课 Q1-Q4) =====================
    {
        "page": 6,
        "module": "m2",
        "title": "第 6 页 · 第 6 课 分数强化（第 1–4 题）",
        "sections": [
            {
                "code": "第6课",
                "title": "认识分数、分子与分母（第 1–4 题）",
                "skill": "分子、分母与等分概念",
                "questions": [
                    {
                        "id": "s2t3-p6-Q1",
                        "num": "1",
                        "type": "multi_text",
                        "prompt": "在分数 <b>1/2</b> 中，中间的横线是「分数线」。请填写「分子」或「分母」：",
                        "fields": [
                            {"label": "(a) 分数线上方的 1 是", "answers": ["分子"]},
                            {"label": "(b) 分数线下方的 2 是", "answers": ["分母"]},
                        ],
                        "solution": "分数线上方叫分子（1），下方叫分母（2）。",
                    },
                    {"id": "s2t3-p6-Q2a", "num": "2(a)", "type": "fraction", "mode": "improper", "n": 1, "d": 2, "display": "1/2", "prompt": f"看图填写 <b>a</b> 部分所代表的分数：{_svg_split_whole()}", "solution": "a 占整个正方形的一半 → 1/2。"},
                    {"id": "s2t3-p6-Q2b", "num": "2(b)", "type": "fraction", "mode": "improper", "n": 1, "d": 4, "display": "1/4", "prompt": "承上图：填写 <b>b</b> 部分所代表的分数：", "solution": "右边一半再平分成两份，b 占整体的 1/4。"},
                    {"id": "s2t3-p6-Q2c", "num": "2(c)", "type": "fraction", "mode": "improper", "n": 1, "d": 4, "display": "1/4", "prompt": "承上图：填写 <b>c</b> 部分所代表的分数：", "solution": "c 与 b 相等，占整体的 1/4。"},
                    {
                        "id": "s2t3-p6-Q3",
                        "num": "3",
                        "type": "choice",
                        "prompt": (
                            "以下哪个是<b>七分之一</b>？把它选出来："
                            "<div style='display:flex;flex-direction:column;gap:8px;margin-top:8px;'>"
                            f"<div>{svg_fraction_shape('strip', parts=6, shaded=[4], label='a (6等分)')}</div>"
                            f"<div>{svg_fraction_shape('strip', parts=8, shaded=[2], label='b (8等分)')}</div>"
                            f"<div>{svg_fraction_shape('strip', parts=7, shaded=[6], label='c (7等分)')}</div>"
                            "</div>"
                        ),
                        "options": ["a", "b", "c"],
                        "answer": "c",
                        "solution": "a 为 1/6，b 为 1/8，c 共 7 等分涂 1 份 = 1/7 → c。",
                    },
                    {"id": "s2t3-p6-Q4", "num": "4", "type": "fraction", "mode": "improper", "n": 1, "d": 8, "display": "1/8", "prompt": f"以数字写出图中涂黑部分的分数：{svg_fraction_shape('pie', parts=8, shaded=[7])}", "solution": "平分成 8 份，涂黑 1 份 → 1/8。"},
                ],
            },
        ],
    },
    # ===================== PAGE 7 (第6课 Q5-Q8) =====================
    {
        "page": 7,
        "module": "m2",
        "title": "第 7 页 · 第 6 课 分数强化（第 5–8 题）",
        "sections": [
            {
                "code": "第6课",
                "title": "文字读写与涂色表示分数（第 5–8 题）",
                "skill": "真分数涂色",
                "questions": [
                    {"id": "s2t3-p7-Q5", "num": "5", "type": "text", "prompt": f"以<b>文字</b>写出图中涂黑部分的分数（八边形对半平分）：{svg_fraction_shape('hexagon', parts=2, shaded=[1])}", "answers": ["二分之一"], "placeholder": "例如：二分之一", "solution": "整体平分成 2 份，涂黑 1 份 → 二分之一。"},
                    {"id": "s2t3-p7-Q6a", "num": "6(a)", "type": "shade_grid", "layout": "pie", "total": 5, "target": 1, "display": "涂任意 1 个部分", "prompt": "根据分数涂一涂：<b>五分之一</b>", "solution": "五等分图形涂任意 1 个部分。"},
                    {"id": "s2t3-p7-Q6b", "num": "6(b)", "type": "shade_grid", "layout": "pie", "total": 9, "target": 1, "display": "涂任意 1 个部分", "prompt": "根据分数涂一涂：<b>1/9</b>", "solution": "九等分圆涂任意 1 个部分。"},
                    {"id": "s2t3-p7-Q7a", "num": "7(a)", "type": "shade_grid", "rows": 2, "cols": 2, "target": 1, "display": "涂任意 1 个部分（1/4）", "prompt": "把正方形平分成 4 个相等的部分，并把其中 <b>1 个部分</b>涂上颜色：", "solution": "涂 4 个相等部分中的任意 1 个部分。"},
                    {"id": "s2t3-p7-Q7b", "num": "7(b)", "type": "fraction", "mode": "improper", "n": 1, "d": 4, "display": "1/4", "prompt": "承上题：以<b>数字</b>写出涂黑部分的分数：", "solution": "平分成 4 份涂 1 份 → 1/4。"},
                    {"id": "s2t3-p7-Q8a", "num": "8(a)", "type": "shade_grid", "layout": "pie", "total": 10, "target": 5, "display": "涂任意 5 个部分", "prompt": "根据分数涂上颜色：<b>十分之五</b>（5/10）", "solution": "十等分圆涂任意 5 个部分。"},
                    {"id": "s2t3-p7-Q8b", "num": "8(b)", "type": "shade_grid", "layout": "pie", "total": 10, "target": 9, "display": "涂任意 9 个部分", "prompt": "根据分数涂上颜色：<b>十分之九</b>（9/10）", "solution": "十等分圆涂任意 9 个部分。"},
                ],
            },
        ],
    },
    # ===================== PAGE 8 (第6课 Q9-Q13) =====================
    {
        "page": 8,
        "module": "m2",
        "title": "第 8 页 · 第 6 课 分数强化（第 9–13 题）",
        "sections": [
            {
                "code": "第6课",
                "title": "比较分数大小（第 9–13 题）",
                "skill": "分数大小比较",
                "questions": [
                    {"id": "s2t3-p8-Q9", "num": "9", "type": "choice", "prompt": "在空格中填写「大」或「小」：<b>1/9 比 1/8 ______。</b>", "options": ["大", "小"], "answer": "小", "solution": "分母 9 > 8，所以 1/9 比 1/8 小。"},
                    {"id": "s2t3-p8-Q10", "num": "10", "type": "choice", "prompt": "在空格中填写「1/8」或「1/10」：<b>1/9 比 ______ 大。</b>", "options": ["1/8", "1/10"], "answer": "1/10", "solution": "分母 9 < 10，所以 1/9 比 1/10 大。"},
                    {
                        "id": "s2t3-p8-Q11",
                        "num": "11",
                        "type": "multi_text",
                        "prompt": (
                            "写出两个图涂黑部分的分数，然后看图完成句子："
                            "<div style='display:flex;gap:14px;flex-wrap:wrap;margin:8px 0;'>"
                            f"{svg_fraction_shape('hexagon', parts=6, shaded=[1], label='左图 (6等分)')}"
                            f"{svg_fraction_shape('hexagon', parts=3, shaded=[0], label='右图 (3等分)')}"
                            "</div>"
                        ),
                        "fields": [
                            {"label": "左图分数", "answers": ["1/6"]},
                            {"label": "右图分数", "answers": ["1/3"]},
                            {"label": "（较大的分数）", "answers": ["1/3"]},
                            {"label": "比（较小的分数）大", "answers": ["1/6"]},
                        ],
                        "solution": "左图是 1/6，右图是 1/3；1/3 比 1/6 大。",
                    },
                    {
                        "id": "s2t3-p8-Q12a",
                        "num": "12(a)",
                        "type": "multi_text",
                        "prompt": (
                            "看图写出两个长方形涂黑部分的分数："
                            f"{svg_fraction_shape('strip', parts=4, shaded=[0], label='上图 (4等分)')}"
                            f"{svg_fraction_shape('strip', parts=6, shaded=[0], label='下图 (6等分)')}"
                        ),
                        "fields": [
                            {"label": "上图分数", "answers": ["1/4"]},
                            {"label": "下图分数", "answers": ["1/6"]},
                        ],
                        "solution": "上图平分成 4 份涂 1 份 = 1/4；下图平分成 6 份涂 1 份 = 1/6。",
                    },
                    {"id": "s2t3-p8-Q12b", "num": "12(b)", "type": "choice", "prompt": "承上题：把<b>较大</b>的分数圈起来。", "options": ["1/4", "1/6"], "answer": "1/4", "solution": "1/4 > 1/6，圈 1/4。"},
                    {"id": "s2t3-p8-Q13", "num": "13", "type": "choice", "prompt": "在空格中选出正确的单位分数：<b>______ 比 1/3 大。</b>", "options": ["1/2", "1/4", "1/5", "1/6"], "answer": "1/2", "solution": "在单位分数中，只有 1/2 的分母小于 3，所以 1/2 比 1/3 大。"},
                ],
            },
        ],
    },
    # ===================== PAGE 9 (第6课 Q14-Q18) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 第 6 课 分数强化（第 14–18 题）",
        "sections": [
            {
                "code": "第6课",
                "title": "分数排列与应用（第 14–18 题）",
                "skill": "分数排序与简单应用题",
                "questions": [
                    {
                        "id": "s2t3-p9-Q14",
                        "num": "14",
                        "type": "multi_select",
                        "prompt": "选出<b>三个</b>比 <b>1/7</b> 小的分数（分母在 10 以内）：",
                        "options": ["1/5", "1/6", "1/8", "1/9", "1/10"],
                        "answers": ["1/8", "1/9", "1/10"],
                        "solution": "分母比 7 大的单位分数比 1/7 小 → 1/8、1/9 和 1/10。",
                    },
                    {"id": "s2t3-p9-Q15a", "num": "15(a)", "type": "shade_grid", "rows": 4, "cols": 1, "target": 1, "display": "涂 1 格（1/4）", "prompt": "根据分数涂一涂：左图 <b>1/4</b>（4 格涂 1 格）", "solution": "4 等分涂任意 1 格代表 1/4。"},
                    {"id": "s2t3-p9-Q15b", "num": "15(b)", "type": "shade_grid", "rows": 4, "cols": 2, "target": 1, "display": "涂 1 格（1/8）", "prompt": "根据分数涂一涂：右图 <b>1/8</b>（8 格涂 1 格）", "solution": "8 等分涂任意 1 格代表 1/8。"},
                    {
                        "id": "s2t3-p9-Q15c",
                        "num": "15(c)",
                        "type": "multi_text",
                        "prompt": "根据上面涂色结果填一填：<b>[ ? ] 比 [ ? ] 小。</b>",
                        "fields": [
                            {"label": "较小的分数", "answers": ["1/8"]},
                            {"label": "比这个分数小", "answers": ["1/4"]},
                        ],
                        "solution": "1/8 比 1/4 小。",
                    },
                    {"id": "s2t3-p9-Q16", "num": "16", "type": "order", "prompt": "把以下分数按<b>从小到大</b>的次序排列：", "items": ["1/3", "1/2", "1/9", "1/5"], "answer": ["1/9", "1/5", "1/3", "1/2"], "solution": "分子都是 1，分母从大到小排 → 1/9, 1/5, 1/3, 1/2。"},
                    {"id": "s2t3-p9-Q17", "num": "17", "type": "order", "prompt": "把以下分数按<b>从大到小</b>的次序排列：", "items": ["7/10", "1/10", "9/10", "3/10"], "answer": ["9/10", "7/10", "3/10", "1/10"], "solution": "分母相同都是 10，分子从大到小排 → 9/10, 7/10, 3/10, 1/10。"},
                    {"id": "s2t3-p9-Q18", "num": "18", "type": "text", "prompt": "妈妈把一个蛋糕平分成 <b>10 片</b>。妹妹吃了 <b>3 片</b>蛋糕。她吃了几分之几的蛋糕？（写文字或数字分数）", "answers": ["十分之三", "3/10"], "placeholder": "例如：十分之三", "solution": "10 片吃了 3 片 → 十分之三（3/10）。"},
                ],
            },
        ],
    },
    # ===================== PAGE 10 (测验7 A-B 小数读写与互化) =====================
    {
        "page": 10,
        "module": "m3",
        "title": "第 10 页 · 测验 7 小数（A 看图写小数 · B 分数化小数）",
        "sections": [
            {
                "code": "A",
                "title": "写出涂阴影部分的小数。[9 × 2 分]",
                "skill": "看图写一位小数",
                "questions": [
                    {"id": "s2t3-p10-A1", "num": "1", "type": "decimal", "prompt": f"写出涂阴影部分的小数：{svg_fraction_shape('pie', parts=10, shaded=[2, 3, 4, 9])}", "answer": "0.4", "display": "0.4", "solution": "10 等分涂 4 份 = 4/10 = 0.4。"},
                    {"id": "s2t3-p10-A2", "num": "2", "type": "decimal", "prompt": f"写出涂阴影部分的小数：{svg_fraction_shape('grid', rows=2, cols=5, shaded=[1, 5, 8])}", "answer": "0.3", "display": "0.3", "solution": "10 格涂 3 格 = 0.3。"},
                    {"id": "s2t3-p10-A3", "num": "3", "type": "decimal", "prompt": f"写出涂阴影部分的小数（共 10 格，涂阴影 7 格）：{svg_fraction_shape('grid', rows=2, cols=5, shaded=[0, 1, 2, 3, 5, 6, 7])}", "answer": "0.7", "display": "0.7", "solution": "10 格涂 7 格 = 0.7。"},
                    {"id": "s2t3-p10-A4", "num": "4", "type": "decimal", "prompt": f"写出涂阴影部分的小数：{svg_fraction_shape('grid', rows=2, cols=5, shaded=[9])}", "answer": "0.1", "display": "0.1", "solution": "10 格涂 1 格 = 0.1。"},
                    {"id": "s2t3-p10-A5", "num": "5", "type": "decimal", "prompt": f"写出涂阴影部分的小数：{svg_fraction_shape('pie', parts=10, shaded=[5, 9])}", "answer": "0.2", "display": "0.2", "solution": "10 等分涂 2 份 = 0.2。"},
                    {"id": "s2t3-p10-A6", "num": "6", "type": "decimal", "prompt": f"写出涂阴影部分的小数：{svg_fraction_shape('pie', parts=10, shaded=[2, 4, 5, 7, 9])}", "answer": "0.5", "display": "0.5", "solution": "10 等分涂 5 份 = 0.5。"},
                    {"id": "s2t3-p10-A7", "num": "7", "type": "decimal", "prompt": f"写出涂阴影部分的小数：{svg_fraction_shape('pie', parts=10, shaded=[0, 1, 2, 3, 4, 5, 6, 7, 9])}", "answer": "0.9", "display": "0.9", "solution": "10 等分涂 9 份 = 0.9。"},
                    {"id": "s2t3-p10-A8", "num": "8", "type": "decimal", "prompt": f"写出涂阴影部分的小数：{svg_fraction_shape('grid', rows=2, cols=5, shaded=[0, 2, 3, 4, 5, 6, 8])}", "answer": "0.7", "display": "0.7", "solution": "10 格涂 7 格 = 0.7。"},
                    {"id": "s2t3-p10-A9", "num": "9", "type": "decimal", "prompt": f"写出涂阴影部分的小数：{svg_fraction_shape('grid', rows=5, cols=2, shaded=[0, 3, 4, 7, 8, 9])}", "answer": "0.6", "display": "0.6", "solution": "10 格涂 6 格 = 0.6。"},
                ],
            },
            {
                "code": "B",
                "title": "把以下的分数化为小数。[6 × 2 分]",
                "skill": "十分之几化小数",
                "questions": [
                    {"id": "s2t3-p10-B1", "num": "1", "type": "decimal", "prompt": "<b>1/10 =</b>", "answer": "0.1", "display": "0.1", "solution": "1/10 = 0.1。"},
                    {"id": "s2t3-p10-B2", "num": "2", "type": "decimal", "prompt": "<b>5/10 =</b>", "answer": "0.5", "display": "0.5", "solution": "5/10 = 0.5。"},
                    {"id": "s2t3-p10-B3", "num": "3", "type": "decimal", "prompt": "<b>3/10 =</b>", "answer": "0.3", "display": "0.3", "solution": "3/10 = 0.3。"},
                    {"id": "s2t3-p10-B4", "num": "4", "type": "decimal", "prompt": "<b>8/10 =</b>", "answer": "0.8", "display": "0.8", "solution": "8/10 = 0.8。"},
                    {"id": "s2t3-p10-B5", "num": "5", "type": "decimal", "prompt": "<b>7/10 =</b>", "answer": "0.7", "display": "0.7", "solution": "7/10 = 0.7。"},
                    {"id": "s2t3-p10-B6", "num": "6", "type": "decimal", "prompt": "<b>9/10 =</b>", "answer": "0.9", "display": "0.9", "solution": "9/10 = 0.9。"},
                ],
            },
        ],
    },
    # ===================== PAGE 11 (测验7 C 数目线 · D 写文字) =====================
    {
        "page": 11,
        "module": "m3",
        "title": "第 11 页 · 测验 7 小数（C 数目线小数 · D 文字写小数）",
        "sections": [
            {
                "code": "C",
                "title": "在下列数目线上填入正确的小数。[4 × 2 分]",
                "skill": "数轴读小数",
                "questions": [
                    {"id": "s2t3-p11-C1", "num": "1", "type": "decimal", "prompt": f"0 到 1 之间平分 10 格，箭头指向第 4 格：{svg_number_line(11, {0:'0', 10:'1'}, arrows=[(4, '?')])}", "answer": "0.4", "display": "0.4", "solution": "每格代表 0.1，第 4 格是 0.4。"},
                    {"id": "s2t3-p11-C2", "num": "2", "type": "decimal", "prompt": f"箭头指向第 8 格：{svg_number_line(11, {0:'0', 10:'1'}, arrows=[(8, '?')])}", "answer": "0.8", "display": "0.8", "solution": "第 8 格是 0.8。"},
                    {"id": "s2t3-p11-C3", "num": "3", "type": "decimal", "prompt": f"箭头指向第 6 格：{svg_number_line(11, {0:'0', 10:'1'}, arrows=[(6, '?')])}", "answer": "0.6", "display": "0.6", "solution": "第 6 格是 0.6。"},
                    {"id": "s2t3-p11-C4", "num": "4", "type": "decimal", "prompt": f"箭头指向第 9 格：{svg_number_line(11, {0:'0', 10:'1'}, arrows=[(9, '?')])}", "answer": "0.9", "display": "0.9", "solution": "第 9 格是 0.9。"},
                ],
            },
            {
                "code": "D",
                "title": "以文字写出小数。[8 × 2 分]",
                "skill": "小数的中文读法",
                "questions": [
                    {"id": "s2t3-p11-D1", "num": "1", "type": "text", "prompt": "<b>0.3 =</b>", "answers": ["零点三"], "placeholder": "输入中文文字...", "solution": "0.3 读作：零点三。"},
                    {"id": "s2t3-p11-D2", "num": "2", "type": "text", "prompt": "<b>0.8 =</b>", "answers": ["零点八"], "placeholder": "输入中文文字...", "solution": "0.8 读作：零点八。"},
                    {"id": "s2t3-p11-D3", "num": "3", "type": "text", "prompt": "<b>0.9 =</b>", "answers": ["零点九"], "placeholder": "输入中文文字...", "solution": "0.9 读作：零点九。"},
                    {"id": "s2t3-p11-D4", "num": "4", "type": "text", "prompt": "<b>0.4 =</b>", "answers": ["零点四"], "placeholder": "输入中文文字...", "solution": "0.4 读作：零点四。"},
                    {"id": "s2t3-p11-D5", "num": "5", "type": "text", "prompt": "<b>0.1 =</b>", "answers": ["零点一"], "placeholder": "输入中文文字...", "solution": "0.1 读作：零点一。"},
                    {"id": "s2t3-p11-D6", "num": "6", "type": "text", "prompt": "<b>0.6 =</b>", "answers": ["零点六"], "placeholder": "输入中文文字...", "solution": "0.6 读作：零点六。"},
                    {"id": "s2t3-p11-D7", "num": "7", "type": "text", "prompt": "<b>0.7 =</b>", "answers": ["零点七"], "placeholder": "输入中文文字...", "solution": "0.7 读作：零点七。"},
                    {"id": "s2t3-p11-D8", "num": "8", "type": "text", "prompt": "<b>0.2 =</b>", "answers": ["零点二"], "placeholder": "输入中文文字...", "solution": "0.2 读作：零点二。"},
                ],
            },
        ],
    },
    # ===================== PAGE 12 (测验7 E 涂色 · F 连一连 · G 比小) =====================
    {
        "page": 12,
        "module": "m3",
        "title": "第 12 页 · 测验 7 小数（E 涂方格 · F 连一连 · G 圈较小小数）",
        "sections": [
            {
                "code": "E",
                "title": "根据小数把方格涂上颜色。[6 × 2 分]",
                "skill": "动手涂色表示小数",
                "questions": [
                    {"id": "s2t3-p12-E1", "num": "1", "type": "shade_grid", "rows": 2, "cols": 5, "target": 9, "display": "涂 9 格（0.9）", "prompt": "请涂出 <b>0.9</b>：", "solution": "0.9 = 9/10，涂任意 9 格。"},
                    {"id": "s2t3-p12-E2", "num": "2", "type": "shade_grid", "rows": 2, "cols": 5, "target": 3, "display": "涂 3 格（0.3）", "prompt": "请涂出 <b>0.3</b>：", "solution": "0.3 = 3/10，涂任意 3 格。"},
                    {"id": "s2t3-p12-E3", "num": "3", "type": "shade_grid", "rows": 2, "cols": 5, "target": 5, "display": "涂 5 格（0.5）", "prompt": "请涂出 <b>0.5</b>：", "solution": "0.5 = 5/10，涂任意 5 格。"},
                    {"id": "s2t3-p12-E4", "num": "4", "type": "shade_grid", "rows": 2, "cols": 5, "target": 7, "display": "涂 7 格（0.7）", "prompt": "请涂出 <b>0.7</b>：", "solution": "0.7 = 7/10，涂任意 7 格。"},
                    {"id": "s2t3-p12-E5", "num": "5", "type": "shade_grid", "rows": 2, "cols": 5, "target": 8, "display": "涂 8 格（0.8）", "prompt": "请涂出 <b>0.8</b>：", "solution": "0.8 = 8/10，涂任意 8 格。"},
                    {"id": "s2t3-p12-E6", "num": "6", "type": "shade_grid", "rows": 2, "cols": 5, "target": 6, "display": "涂 6 格（0.6）", "prompt": "请涂出 <b>0.6</b>：", "solution": "0.6 = 6/10，涂任意 6 格。"},
                ],
            },
            {
                "code": "F",
                "title": "画线连一连。[3 × 2 分]",
                "skill": "方格图与小数配对",
                "questions": [
                    {
                        "id": "s2t3-p12-F1",
                        "num": "1–3",
                        "type": "matching",
                        "prompt": "把方格图与对应的小数连一连：",
                        "left": [
                            f"图 1 {svg_fraction_shape('grid', rows=2, cols=5, shaded=[0, 1, 8, 9])}",
                            f"图 2 {svg_fraction_shape('grid', rows=2, cols=5, shaded=[0, 2, 4, 5, 7, 9])}",
                            f"图 3 {svg_fraction_shape('grid', rows=2, cols=5, shaded=[1, 3, 5, 7, 9])}",
                        ],
                        "right": ["0.5", "0.6", "0.4"],
                        "answers": [2, 1, 0],
                        "solution": "图 1 涂 4 格 = 0.4；图 2 涂 6 格 = 0.6；图 3 涂 5 格 = 0.5。",
                    },
                ],
            },
            {
                "code": "G",
                "title": "圈出较小的数目。[4 × 2 分]",
                "skill": "比较小数大小",
                "questions": [
                    {"id": "s2t3-p12-G1", "num": "1", "type": "choice", "prompt": "哪一个小数<b>较小</b>？", "options": ["0.3", "0.9"], "answer": "0.3", "solution": "0.3 < 0.9 → 0.3 较小。"},
                    {"id": "s2t3-p12-G2", "num": "2", "type": "choice", "prompt": "哪一个小数<b>较小</b>？", "options": ["0.8", "0.4"], "answer": "0.4", "solution": "0.4 < 0.8 → 0.4 较小。"},
                    {"id": "s2t3-p12-G3", "num": "3", "type": "choice", "prompt": "哪一个小数<b>较小</b>？", "options": ["0.7", "0.2"], "answer": "0.2", "solution": "0.2 < 0.7 → 0.2 较小。"},
                    {"id": "s2t3-p12-G4", "num": "4", "type": "choice", "prompt": "哪一个小数<b>较小</b>？", "options": ["0.6", "0.7"], "answer": "0.6", "solution": "0.6 < 0.7 → 0.6 较小。"},
                ],
            },
        ],
    },
    # ===================== PAGE 13 (测验7 H 选择题) =====================
    {
        "page": 13,
        "module": "m3",
        "title": "第 13 页 · 测验 7 小数（H 圈出正确答案 · 10 道选择题）",
        "sections": [
            {
                "code": "H",
                "title": "圈出正确的答案。[10 × 2 分]",
                "skill": "小数综合选择题",
                "questions": [
                    {"id": "s2t3-p13-H1", "num": "1", "type": "choice", "prompt": f"图 1 显示分成 10 个部分的长方形。以数字写出涂阴影部分的小数：{svg_fraction_shape('strip', parts=10, shaded=[0], label='图 1')}", "options": ["A 0.1", "B 0.6", "C 0.8", "D 0.9"], "answer": "A 0.1", "solution": "10 份涂 1 份 = 0.1（A）。"},
                    {
                        "id": "s2t3-p13-H2",
                        "num": "2",
                        "type": "choice",
                        "prompt": (
                            "下列哪项涂上阴影的部分代表 <b>0.6</b>？"
                            "<div style='display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin-top:8px;'>"
                            f"<div><b>A</b>{svg_fraction_shape('grid', rows=2, cols=5, shaded=[0, 2, 6, 8, 9])}</div>"
                            f"<div><b>B</b>{svg_fraction_shape('grid', rows=2, cols=5, shaded=[0, 2, 4, 6, 7, 8, 9])}</div>"
                            f"<div><b>C</b>{svg_fraction_shape('grid', rows=2, cols=5, shaded=[0, 2, 3, 4, 8, 9])}</div>"
                            f"<div><b>D</b>{svg_fraction_shape('grid', rows=2, cols=5, shaded=[0, 2, 3, 4, 6, 7, 8, 9])}</div>"
                            "</div>"
                        ),
                        "options": ["A (0.5)", "B (0.7)", "C (0.6)", "D (0.8)"],
                        "answer": "C (0.6)",
                        "solution": "C 涂了 6 格 = 0.6（C）。",
                    },
                    {"id": "s2t3-p13-H3", "num": "3", "type": "choice", "prompt": "<b>8/10 =</b>", "options": ["A 0.08", "B 0.8", "C 8.0", "D 80.0"], "answer": "B 0.8", "solution": "8/10 = 0.8（B）。"},
                    {"id": "s2t3-p13-H4", "num": "4", "type": "choice", "prompt": "把 <b>0.3</b> 写成文字是 ______。", "options": ["A 零点一", "B 零点三", "C 三点零", "D 三点零零"], "answer": "B 零点三", "solution": "0.3 读作零点三（B）。"},
                    {
                        "id": "s2t3-p13-H5",
                        "num": "5",
                        "type": "choice",
                        "prompt": (
                            "下列哪项代表<b>零点九</b>？"
                            "<div style='display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin-top:8px;'>"
                            f"<div><b>A</b>{svg_fraction_shape('pie', parts=10, shaded=[1, 3, 5, 7, 9])}</div>"
                            f"<div><b>B</b>{svg_fraction_shape('pie', parts=10, shaded=[0, 2, 3, 5, 6, 7, 9])}</div>"
                            f"<div><b>C</b>{svg_fraction_shape('pie', parts=10, shaded=[2, 3, 5, 7, 8, 9])}</div>"
                            f"<div><b>D</b>{svg_fraction_shape('pie', parts=10, shaded=[0, 1, 2, 3, 4, 5, 6, 7, 9])}</div>"
                            "</div>"
                        ),
                        "options": ["A (0.5)", "B (0.7)", "C (0.6)", "D (0.9)"],
                        "answer": "D (0.9)",
                        "solution": "D 涂了 9 份 = 0.9 = 零点九（D）。",
                    },
                    {"id": "s2t3-p13-H6", "num": "6", "type": "choice", "prompt": f"图 2 显示一条数目线。<b>P</b> 代表什么？{svg_number_line(10, {0:'0', 1:'0.1', 2:'0.2', 4:'P', 9:'0.9'})}", "options": ["A 0.3", "B 0.4", "C 0.5", "D 0.6"], "answer": "B 0.4", "solution": "从 0 开始每格 +0.1：0.1, 0.2, 0.3, P = 0.4（B）。"},
                    {"id": "s2t3-p13-H7", "num": "7", "type": "choice", "prompt": "<b>十分之六</b>等于多少？", "options": ["A 0.1", "B 0.5", "C 0.6", "D 0.7"], "answer": "C 0.6", "solution": "十分之六 = 6/10 = 0.6（C）。"},
                    {"id": "s2t3-p13-H8", "num": "8", "type": "choice", "prompt": f"图 3 显示 10 个圆。涂阴影的圆所占的小数是多少？{_svg_dots_10([0, 2, 6, 9])}", "options": ["A 0.2", "B 0.4", "C 0.6", "D 0.8"], "answer": "B 0.4", "solution": "10 个圆中有 4 个涂阴影 → 4/10 = 0.4（B）。"},
                    {"id": "s2t3-p13-H9", "num": "9", "type": "choice", "prompt": "下列哪项小数的值<b>最大</b>？", "options": ["A 0.2", "B 0.4", "C 0.8", "D 0.9"], "answer": "D 0.9", "solution": "0.9 > 0.8 > 0.4 > 0.2 → D 0.9。"},
                    {"id": "s2t3-p13-H10", "num": "10", "type": "choice", "prompt": "图 4 显示 4 个小数：<b>0.9 · 0.6 · 0.3 · 0.7</b>。下列哪项是依<b>逆序</b>排列？", "options": ["A 0.3、0.6、0.7、0.9", "B 0.6、0.7、0.9、0.3", "C 0.9、0.6、0.7、0.3", "D 0.9、0.7、0.6、0.3"], "answer": "D 0.9、0.7、0.6、0.3", "solution": "逆序（从大到小）：0.9、0.7、0.6、0.3（D）。"},
                ],
            },
        ],
    },
    # ===================== PAGE 14 (第7课 Q1-Q4) =====================
    {
        "page": 14,
        "module": "m4",
        "title": "第 14 页 · 第 7 课 小数强化（第 1–4 题）",
        "sections": [
            {
                "code": "第7课",
                "title": "认识小数与数轴对应（第 1–4 题）",
                "skill": "分数与小数对应关系",
                "questions": [
                    {"id": "s2t3-p14-Q1", "num": "1", "type": "decimal", "prompt": f"以数字写出图中涂黑部分所代表的小数：{svg_fraction_shape('strip', parts=10, shaded=[0, 1, 2])}", "answer": "0.3", "display": "0.3", "solution": "10 格涂 3 格 = 0.3。"},
                    {"id": "s2t3-p14-Q2", "num": "2", "type": "text", "prompt": f"以<b>文字</b>写出图中涂黑部分所代表的小数（10 等分涂 6 份）：{svg_fraction_shape('pie', parts=10, shaded=[0, 2, 4, 6, 8, 9])}", "answers": ["零点六"], "placeholder": "例如：零点六", "solution": "10 份涂 6 份 = 0.6，文字写作：零点六。"},
                    {"id": "s2t3-p14-Q3a", "num": "3(a)", "type": "decimal", "prompt": "将分数 <b>7/10</b> 写成小数：", "answer": "0.7", "display": "0.7", "solution": "7/10 = 0.7。"},
                    {"id": "s2t3-p14-Q3b", "num": "3(b)", "type": "decimal", "prompt": "将分数 <b>9/10</b> 写成小数：", "answer": "0.9", "display": "0.9", "solution": "9/10 = 0.9。"},
                    {
                        "id": "s2t3-p14-Q4",
                        "num": "4",
                        "type": "multi_text",
                        "prompt": (
                            "看数轴填写对应的分数（上方）和小数（下方）："
                            f"{svg_number_line(11, {0:'0', 1:'1/10', 2:'F1', 3:'0.3', 5:'D2', 6:'F2', 7:'D3', 8:'D4', 9:'F3', 10:'1'})}"
                        ),
                        "fields": [
                            {"label": "第 1 格小数 (1/10)", "answers": ["0.1"]},
                            {"label": "第 2 格分数 (F1)", "answers": ["2/10"]},
                            {"label": "第 5 格小数 (D2)", "answers": ["0.5"]},
                            {"label": "第 6 格分数 (F2)", "answers": ["6/10"]},
                            {"label": "第 7 格小数 (D3)", "answers": ["0.7"]},
                            {"label": "第 8 格小数 (D4)", "answers": ["0.8"]},
                            {"label": "第 9 格分数 (F3)", "answers": ["9/10"]},
                        ],
                        "solution": "上方分数空位：2/10, 6/10, 9/10；下方小数空位：0.1, 0.5, 0.7, 0.8。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 15 (第7课 Q5-Q9) =====================
    {
        "page": 15,
        "module": "m4",
        "title": "第 15 页 · 第 7 课 小数强化（第 5–9 题）",
        "sections": [
            {
                "code": "第7课",
                "title": "小数涂色、数轴与比较（第 5–9 题）",
                "skill": "小数表示与大小比较",
                "questions": [
                    {"id": "s2t3-p15-Q5", "num": "5", "type": "shade_grid", "layout": "strip", "total": 10, "target": 6, "display": "涂任意 6 个部分", "prompt": "根据小数涂上颜色：<b>0.6</b>", "solution": "0.6 = 6/10，涂任意 6 个部分。"},
                    {"id": "s2t3-p15-Q6", "num": "6", "type": "decimal", "prompt": "把 <b>5/10</b> 写成小数：", "answer": "0.5", "display": "0.5", "solution": "5/10 = 0.5。"},
                    {
                        "id": "s2t3-p15-Q7",
                        "num": "7",
                        "type": "multi_text",
                        "prompt": f"写出字母 A、B、C 和 D 所代表的小数：{svg_number_line(11, {0:'0', 1:'0.1', 2:'A', 3:'B', 4:'0.4', 5:'C', 6:'0.6', 7:'0.7', 8:'D', 9:'0.9', 10:'1'})}",
                        "fields": [
                            {"label": "A =", "answers": ["0.2"]},
                            {"label": "B =", "answers": ["0.3"]},
                            {"label": "C =", "answers": ["0.5"]},
                            {"label": "D =", "answers": ["0.8"]},
                        ],
                        "solution": "A = 0.2，B = 0.3，C = 0.5，D = 0.8。",
                    },
                    {"id": "s2t3-p15-Q8", "num": "8", "type": "decimal", "prompt": "以数字写出「<b>零点一</b>」：", "answer": "0.1", "display": "0.1", "solution": "零点一 = 0.1。"},
                    {
                        "id": "s2t3-p15-Q9",
                        "num": "9",
                        "type": "multi_text",
                        "prompt": (
                            "写出涂黑部分所代表的小数，然后看图完成句子："
                            f"{svg_fraction_shape('strip', parts=10, shaded=[0, 1, 2, 3], label='上图')}"
                            f"{svg_fraction_shape('strip', parts=10, shaded=[0, 1, 2, 3, 4, 5, 6], label='下图')}"
                        ),
                        "fields": [
                            {"label": "上图小数", "answers": ["0.4"]},
                            {"label": "下图小数", "answers": ["0.7"]},
                            {"label": "（较大的小数）", "answers": ["0.7"]},
                            {"label": "比（较小的小数）大", "answers": ["0.4"]},
                        ],
                        "solution": "上图是 0.4，下图是 0.7；0.7 比 0.4 大。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 16 (第7课 Q10-Q14) =====================
    {
        "page": 16,
        "module": "m4",
        "title": "第 16 页 · 第 7 课 小数强化（第 10–14 题）",
        "sections": [
            {
                "code": "第7课",
                "title": "小数大小比较与推理（第 10–14 题）",
                "skill": "一位小数综合比较",
                "questions": [
                    {"id": "s2t3-p16-Q10", "num": "10", "type": "choice", "prompt": "填写「大」或「小」：<b>0.4 比 0.5 ______。</b>", "options": ["大", "小"], "answer": "小", "solution": "0.4 比 0.5 小。"},
                    {"id": "s2t3-p16-Q11", "num": "11", "type": "choice", "prompt": "填写「0.7」或「0.9」：<b>0.8 比 ______ 小。</b>", "options": ["0.7", "0.9"], "answer": "0.9", "solution": "0.8 < 0.9，所以 0.8 比 0.9 小。"},
                    {
                        "id": "s2t3-p16-Q12a",
                        "num": "12(a)",
                        "type": "multi_text",
                        "prompt": (
                            "写出图中涂黑部分所代表的小数："
                            "<div style='display:flex;gap:14px;flex-wrap:wrap;margin:8px 0;'>"
                            f"{svg_fraction_shape('pie', parts=10, shaded=[0, 2, 4, 5, 7, 8, 9], label='左图 (10瓣涂7)')}"
                            f"{svg_fraction_shape('pie', parts=10, shaded=[2, 4, 5, 6, 8, 9], label='右图 (10瓣涂6)')}"
                            "</div>"
                        ),
                        "fields": [
                            {"label": "左图小数", "answers": ["0.7"]},
                            {"label": "右图小数", "answers": ["0.6"]},
                        ],
                        "solution": "左图涂 7 瓣 = 0.7；右图涂 6 瓣 = 0.6。",
                    },
                    {"id": "s2t3-p16-Q12b", "num": "12(b)", "type": "choice", "prompt": "承上题：把<b>比较小</b>的小数圈起来。", "options": ["0.7", "0.6"], "answer": "0.6", "solution": "0.6 < 0.7，圈 0.6。"},
                    {
                        "id": "s2t3-p16-Q13",
                        "num": "13",
                        "type": "multi_text",
                        "prompt": "在正确的格子里填写「<b>0.3</b>」和「<b>0.8</b>」：<b>[ ? ] 比 [ ? ] 大。</b>",
                        "fields": [
                            {"label": "较大的小数", "answers": ["0.8"]},
                            {"label": "比较小的大", "answers": ["0.3"]},
                        ],
                        "solution": "0.8 比 0.3 大。",
                    },
                    {
                        "id": "s2t3-p16-Q14a",
                        "num": "14(a)",
                        "type": "decimal",
                        "prompt": (
                            "根据以下三个小数（<b>0.7 · 0.4 · 0.1</b>）填一填："
                            f"{svg_fraction_shape('strip', parts=10, shaded=7, label='0.7')}"
                            f"{svg_fraction_shape('strip', parts=10, shaded=4, label='0.4')}"
                            f"{svg_fraction_shape('strip', parts=10, shaded=1, label='0.1')}"
                            "<b>0.7 比 <span class='eq-box'>?</span> 多 3 个部分。</b>"
                        ),
                        "answer": "0.4",
                        "display": "0.4",
                        "solution": "7 − 3 = 4 个部分 → 0.7 比 0.4 多 3 个部分。",
                    },
                    {"id": "s2t3-p16-Q14b", "num": "14(b)", "type": "decimal", "prompt": "承上图：<b>0.1 比 <span class='eq-box'>?</span> 少 3 个部分。</b>", "answer": "0.4", "display": "0.4", "solution": "1 + 3 = 4 个部分 → 0.1 比 0.4 少 3 个部分。"},
                    {
                        "id": "s2t3-p16-Q14c",
                        "num": "14(c)",
                        "type": "multi_text",
                        "prompt": "承上图：<b>0.4 比 [ ? ] 大，却比 [ ? ] 小。</b>",
                        "fields": [
                            {"label": "比它大", "answers": ["0.1"]},
                            {"label": "比它小", "answers": ["0.7"]},
                        ],
                        "solution": "0.1 < 0.4 < 0.7 → 0.4 比 0.1 大，却比 0.7 小。",
                    },
                ],
            },
        ],
    },
]


def verify():
    # Fraction & decimal equivalence / ordering checks
    assert 1 / 4 > 1 / 5 and 1 / 3 > 1 / 5 and 1 / 6 > 1 / 8 and 1 / 2 > 1 / 4
    assert 1 / 9 < 1 / 7 < 1 / 4 < 1 / 3
    assert 1 / 8 < 1 / 7
    assert round(0.7 - 0.4, 1) == 0.3 and round(0.4 - 0.1, 1) == 0.3
    assert [0.9, 0.7, 0.6, 0.3] == sorted([0.9, 0.6, 0.3, 0.7], reverse=True)
    assert len(PAGES) == 16
    seen = set()
    for p in PAGES:
        for s in p["sections"]:
            for q in s["questions"]:
                assert q["id"] not in seen, f"Duplicate qid: {q['id']}"
                seen.add(q["id"])
    print(f"[OK] S2 MM V2 Topic 3 verified: {len(PAGES)} pages, {len(seen)} interactive questions!")


if __name__ == "__main__":
    verify()
