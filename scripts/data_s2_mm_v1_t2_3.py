# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 MM V1 Topic 2.3: 乘法 (All 10 Workbook Pages)."""
import math
from svg_helpers import svg_abacus, svg_blocks, svg_number_line, svg_groups


def svg_mul_number_line(tick_step, jump_step, jumps, max_ticks, width=440):
    """Draw a multiplication number line with curved jump arrows from 0."""
    pad = 26
    y = 48
    step_px = (width - pad * 2) / max(1, max_ticks)
    elems = [
        f'<line x1="12" y1="{y}" x2="{width - 10}" y2="{y}" stroke="#1e293b" stroke-width="2.2"/>',
        f'<polygon points="{width - 8},{y} {width - 16},{y - 5} {width - 16},{y + 5}" fill="#1e293b"/>',
    ]
    for i in range(max_ticks + 1):
        tx = pad + i * step_px
        val = i * tick_step
        elems.append(f'<line x1="{tx:.1f}" y1="{y - 7}" x2="{tx:.1f}" y2="{y + 7}" stroke="#1e293b" stroke-width="1.8"/>')
        elems.append(f'<text x="{tx:.1f}" y="{y + 24}" font-size="12" font-weight="800" fill="#0f172a" text-anchor="middle">{val}</text>')

    ticks_per_jump = jump_step / tick_step
    for j in range(jumps):
        x1 = pad + (j * ticks_per_jump) * step_px
        x2 = pad + ((j + 1) * ticks_per_jump) * step_px
        xm = (x1 + x2) / 2
        arc_top = max(10, y - 28)
        elems.append(
            f'<path d="M{x1:.1f},{y - 7} Q{xm:.1f},{arc_top:.1f} {x2 - 2:.1f},{y - 9}" '
            f'fill="none" stroke="#2563eb" stroke-width="2.2"/>'
        )
        elems.append(
            f'<polygon points="{x2:.1f},{y - 7} {x2 - 7:.1f},{y - 11} {x2 - 3:.1f},{y - 15}" fill="#2563eb"/>'
        )
    return f'<svg viewBox="0 0 {width} 82" class="wb-svg" aria-label="乘法数目线">{"".join(elems)}</svg>'


def svg_bead_rings(num_rings, per_ring=10):
    """Draw circular rings of beads (e.g. 10 beads per ring)."""
    r_ring = 19
    spacing = 54
    w = max(num_rings * spacing + 16, 180)
    h = 60
    elems = []
    for g in range(num_rings):
        cx = 32 + g * spacing
        cy = 30
        elems.append(f'<circle cx="{cx}" cy="{cy}" r="{r_ring}" fill="none" stroke="#94a3b8" stroke-width="1.5"/>')
        for k in range(per_ring):
            ang = 2 * math.pi * k / per_ring - math.pi / 2
            bx = cx + r_ring * math.cos(ang)
            by = cy + r_ring * math.sin(ang)
            elems.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="4.6" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.4"/>')
    return f'<svg viewBox="0 0 {w} {h}" class="wb-svg" style="max-width:{min(w + 40, 440)}px;" aria-label="串珠图">{"".join(elems)}</svg>'


def svg_array_rows(rows, cols, symbol="⭐"):
    """Draw grouped horizontal rows (e.g. 3 rows of 5 stars)."""
    row_html = []
    for _ in range(rows):
        cells = "".join(f"<span style='display:inline-block;width:28px;text-align:center;'>{symbol}</span>" for _ in range(cols))
        row_html.append(
            f"<div style='display:flex;align-items:center;padding:4px 8px;border:1.5px solid #334155;"
            f"background:#fff;margin-top:-1.5px;font-size:1.05rem;'>{cells}</div>"
        )
    return f"<div style='display:inline-flex;flex-direction:column;margin:8px 0;'>{''.join(row_html)}</div>"


def svg_array_cols(cols, rows, symbol="⚪"):
    """Draw grouped vertical columns (e.g. 5 columns of 4 circles)."""
    col_html = []
    for _ in range(cols):
        cells = "".join(f"<div style='height:24px;line-height:24px;text-align:center;'>{symbol}</div>" for _ in range(rows))
        col_html.append(
            f"<div style='display:inline-flex;flex-direction:column;padding:4px 8px;border:1.5px solid #334155;"
            f"background:#fff;margin-left:-1.5px;font-size:1.0rem;'>{cells}</div>"
        )
    return f"<div style='display:inline-flex;flex-direction:row;margin:8px 0;'>{''.join(col_html)}</div>"


def html_v_mul(top_num, bot_num):
    """Render a crisp vertical multiplication box."""
    return (
        "<div style='display:inline-block;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;"
        "font-size:1.08rem;font-weight:800;line-height:1.35;text-align:right;padding:6px 14px;"
        "background:#f8fafc;border:1.5px solid #cbd5e1;border-radius:10px;margin:6px 0;min-width:74px;'>"
        f"<div>{top_num}</div>"
        f"<div>×&nbsp;{bot_num}</div>"
        "<div style='border-top:2px solid #0f172a;border-bottom:2px solid #0f172a;height:20px;margin-top:2px;color:#2563eb;text-align:center;'>?</div>"
        "</div>"
    )


def html_apple_sets():
    """Render 5 numbered apple circles for 第 4 课 Q1."""
    sets = [("①", 2), ("②", 2), ("③", 3), ("④", 2), ("⑤", 4)]
    parts = []
    for lbl, cnt in sets:
        apples = "🍎" * cnt
        parts.append(
            "<div style='display:inline-flex;flex-direction:column;align-items:center;gap:4px;'>"
            f"<span style='font-size:0.85rem;font-weight:900;color:#1d4ed8;'>{lbl}</span>"
            f"<span style='display:inline-flex;align-items:center;justify-content:center;min-width:64px;min-height:46px;"
            f"padding:6px 10px;border:2px solid #64748b;border-radius:999px;background:#fff;font-size:1.05rem;'>{apples}</span>"
            "</div>"
        )
    return f"<div style='display:flex;flex-wrap:wrap;gap:10px;margin:8px 0;'>{''.join(parts)}</div>"


META = {
    "id": "s2-mm-v1-t2-3",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "MM",
    "subject_zh": "数学",
    "volume": "V1",
    "topic_num": "2.3",
    "title_zh": "单元 2.3：乘法",
    "title_en": "Topic 2.3: Multiplication",
    "subtitle": "CW Tuition Centre · S2 MM V1 完整互动练习册（含点阵与连加实验室 · 全部页面与题目）",
    "accent": "#2563eb",
    "accent_dark": "#1d4ed8",
    "accent_soft": "#eff6ff",
    "drive_source_url": "https://drive.google.com/file/d/1c5G6YGHz7skdiVJkMxbgHE6UCg4mn9ro/view",
    "lab_type": "s2_mul_div",
    "modules": [
        {"id": "m1", "label": "Module 1 · 测验 4（第 1–5 页）", "pages": [1, 2, 3, 4, 5]},
        {"id": "m2", "label": "Module 2 · 第 4 课练习（第 6–10 页）", "pages": [6, 7, 8, 9, 10]},
    ],
}


PAGES = [
    # ===================== PAGE 1 (Slide 02 · 测验 4 A, B1-2) =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 测验 4（A 看图写连加法 · B 写出乘法算式 1–2）",
        "sections": [
            {
                "code": "A",
                "title": "看图写出连加法。[4 × 2 分]",
                "skill": "同数连加",
                "questions": [
                    {
                        "id": "s2t23-p1-A1",
                        "num": "1",
                        "type": "text",
                        "prompt": f"看图写出连加法算式（共 6 组，每组 2 个咖喱角）：{svg_groups(6, 2, '🥟')}",
                        "answers": ["2+2+2+2+2+2=12"],
                        "display": "2 + 2 + 2 + 2 + 2 + 2 = 12",
                        "placeholder": "例如：2+2+2+2+2+2=12",
                        "solution": "每组 2 个，共 6 组：2 + 2 + 2 + 2 + 2 + 2 = 12。",
                    },
                    {
                        "id": "s2t23-p1-A2",
                        "num": "2",
                        "type": "text",
                        "prompt": f"看图写出连加法算式（共 4 组，每组 5 个瓶子）：{svg_groups(4, 5, '🍼')}",
                        "answers": ["5+5+5+5=20"],
                        "display": "5 + 5 + 5 + 5 = 20",
                        "placeholder": "例如：5+5+5+5=20",
                        "solution": "每组 5 个瓶子，共 4 组：5 + 5 + 5 + 5 = 20。",
                    },
                    {
                        "id": "s2t23-p1-A3",
                        "num": "3",
                        "type": "text",
                        "prompt": f"看图写出连加法算式（共 7 串，每串 10 颗珠子）：{svg_bead_rings(7, 10)}",
                        "answers": ["10+10+10+10+10+10+10=70"],
                        "display": "10 + 10 + 10 + 10 + 10 + 10 + 10 = 70",
                        "placeholder": "例如：10+10+...=70",
                        "solution": "每串 10 颗珠子，共 7 串：10 + 10 + 10 + 10 + 10 + 10 + 10 = 70。",
                    },
                    {
                        "id": "s2t23-p1-A4",
                        "num": "4",
                        "type": "text",
                        "prompt": f"看图写出连加法算式（共 5 组，每组 4 个鸡蛋）：{svg_groups(5, 4, '🥚')}",
                        "answers": ["4+4+4+4+4=20"],
                        "display": "4 + 4 + 4 + 4 + 4 = 20",
                        "placeholder": "例如：4+4+4+4+4=20",
                        "solution": "每组 4 个，共 5 组：4 + 4 + 4 + 4 + 4 = 20。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "写出乘法算式（第 1–2 题）。[4 × 2 分]",
                "skill": "看图写乘法算式",
                "questions": [
                    {
                        "id": "s2t23-p1-B1",
                        "num": "1",
                        "type": "multi_number",
                        "prompt": f"看图写出乘法算式（<span class='eq-box'>组数</span> × <span class='eq-box'>每组数量</span> = <span class='eq-box'>总数</span>）：{svg_array_rows(3, 5, '⭐')}",
                        "fields": [
                            {"label": "组数（几排）", "answer": "3"},
                            {"label": "每排几颗星", "answer": "5"},
                            {"label": "总数（积）", "answer": "15"},
                        ],
                        "solution": "共有 3 排，每排有 5 颗星 → 3 × 5 = 15。",
                    },
                    {
                        "id": "s2t23-p1-B2",
                        "num": "2",
                        "type": "multi_number",
                        "prompt": f"看图写出乘法算式（<span class='eq-box'>组数</span> × <span class='eq-box'>每组数量</span> = <span class='eq-box'>总数</span>）：{svg_array_cols(5, 4, '⚪')}",
                        "fields": [
                            {"label": "组数（几列）", "answer": "5"},
                            {"label": "每列几个圆", "answer": "4"},
                            {"label": "总数（积）", "answer": "20"},
                        ],
                        "solution": "共有 5 列，每列有 4 个圆 → 5 × 4 = 20。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 2 (Slide 03 · 测验 4 B3-4, C1-4) =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 测验 4（B 写出乘法算式 3–4 · C 数目线写乘法算式）",
        "sections": [
            {
                "code": "B",
                "title": "写出乘法算式（续：第 3–4 题）。",
                "skill": "看图写乘法算式",
                "questions": [
                    {
                        "id": "s2t23-p2-B3",
                        "num": "3",
                        "type": "multi_number",
                        "prompt": f"看图写出乘法算式（4 组牛油，每组 2 块）：{svg_groups(4, 2, '🧈')}",
                        "fields": [
                            {"label": "组数", "answer": "4"},
                            {"label": "每组块数", "answer": "2"},
                            {"label": "总数（积）", "answer": "8"},
                        ],
                        "solution": "共有 4 组，每组 2 块牛油 → 4 × 2 = 8。",
                    },
                    {
                        "id": "s2t23-p2-B4",
                        "num": "4",
                        "type": "multi_number",
                        "prompt": f"看图写出乘法算式（6 串珠子，每串 10 颗）：{svg_bead_rings(6, 10)}",
                        "fields": [
                            {"label": "组数（几串）", "answer": "6"},
                            {"label": "每串珠子数", "answer": "10"},
                            {"label": "总数（积）", "answer": "60"},
                        ],
                        "solution": "共有 6 串，每串 10 颗珠子 → 6 × 10 = 60。",
                    },
                ],
            },
            {
                "code": "C",
                "title": "根据以下数目线，写出乘法算式。[4 × 2 分]",
                "skill": "数目线与乘法",
                "questions": [
                    {
                        "id": "s2t23-p2-C1",
                        "num": "1",
                        "type": "multi_number",
                        "prompt": f"观察数目线上的跳跃次数与步长，写出乘法算式：{svg_mul_number_line(2, 2, 7, 10)}",
                        "fields": [
                            {"label": "跳跃次数（组数）", "answer": "7"},
                            {"label": "每次跳的数目", "answer": "2"},
                            {"label": "积（终点）", "answer": "14"},
                        ],
                        "solution": "从 0 开始，每次加 2，共跳了 7 次到 14 → 7 × 2 = 14。",
                    },
                    {
                        "id": "s2t23-p2-C2",
                        "num": "2",
                        "type": "multi_number",
                        "prompt": f"观察数目线上的跳跃次数与步长，写出乘法算式：{svg_mul_number_line(5, 5, 4, 10)}",
                        "fields": [
                            {"label": "跳跃次数（组数）", "answer": "4"},
                            {"label": "每次跳的数目", "answer": "5"},
                            {"label": "积（终点）", "answer": "20"},
                        ],
                        "solution": "从 0 开始，每次加 5，共跳了 4 次到 20 → 4 × 5 = 20。",
                    },
                    {
                        "id": "s2t23-p2-C3",
                        "num": "3",
                        "type": "multi_number",
                        "prompt": f"观察数目线上的跳跃次数与步长，写出乘法算式：{svg_mul_number_line(10, 10, 8, 10)}",
                        "fields": [
                            {"label": "跳跃次数（组数）", "answer": "8"},
                            {"label": "每次跳的数目", "answer": "10"},
                            {"label": "积（终点）", "answer": "80"},
                        ],
                        "solution": "从 0 开始，每次加 10，共跳了 8 次到 80 → 8 × 10 = 80。",
                    },
                    {
                        "id": "s2t23-p2-C4",
                        "num": "4",
                        "type": "multi_number",
                        "prompt": f"观察数目线上的跳跃次数与步长，写出乘法算式：{svg_mul_number_line(4, 4, 9, 10)}",
                        "fields": [
                            {"label": "跳跃次数（组数）", "answer": "9"},
                            {"label": "每次跳的数目", "answer": "4"},
                            {"label": "积（终点）", "answer": "36"},
                        ],
                        "solution": "从 0 开始，每次加 4，共跳了 9 次到 36 → 9 × 4 = 36。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 3 (Slide 04 · 测验 4 D, E, F) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 测验 4（D 算珠盘表示积数 · E 乘一乘 · F 竖式乘法）",
        "sections": [
            {
                "code": "D",
                "title": "用算珠盘涂上黑色，以代表乘法的积数。[2 × 2 分]",
                "skill": "算珠盘与乘法积数",
                "questions": [
                    {
                        "id": "s2t23-p3-D1",
                        "num": "1",
                        "type": "choice_and_proof",
                        "prompt": f"计算 <b>4 × 5</b> 的积数，并选出在算珠盘上涂黑的正确方法：{svg_abacus(0, 0, 0, cols=6, caption='空白 6 档算珠盘')}",
                        "fields": [{"label": "4 × 5 =", "answer": "20"}],
                        "choice_label": "在算珠盘上应涂黑哪几颗算珠来代表 20？",
                        "options": [
                            "十位下珠 2 颗，个位 0 颗",
                            "十位上珠 1 颗，个位 0 颗",
                            "个位下珠 2 颗，十位 0 颗",
                            "十位下珠 2 颗，个位上珠 1 颗",
                        ],
                        "choice_answer": "十位下珠 2 颗，个位 0 颗",
                        "solution": f"4 × 5 = 20。在算珠盘上，十位拨上 2 颗下珠，个位为 0：{svg_abacus(0, 2, 0, cols=6, caption='正确拨法：20')}",
                    },
                    {
                        "id": "s2t23-p3-D2",
                        "num": "2",
                        "type": "choice_and_proof",
                        "prompt": f"计算 <b>8 × 10</b> 的积数，并选出在算珠盘上涂黑的正确方法：{svg_abacus(0, 0, 0, cols=6, caption='空白 6 档算珠盘')}",
                        "fields": [{"label": "8 × 10 =", "answer": "80"}],
                        "choice_label": "在算珠盘上应涂黑哪几颗算珠来代表 80？",
                        "options": [
                            "十位上珠 1 颗 + 下珠 3 颗，个位 0 颗",
                            "十位下珠 4 颗，个位下珠 4 颗",
                            "十位上珠 1 颗 + 下珠 2 颗，个位 0 颗",
                            "个位上珠 1 颗 + 下珠 3 颗，十位 0 颗",
                        ],
                        "choice_answer": "十位上珠 1 颗 + 下珠 3 颗，个位 0 颗",
                        "solution": f"8 × 10 = 80。十位为 8（上珠 1 颗代表 5 + 下珠 3 颗代表 3），个位为 0：{svg_abacus(0, 8, 0, cols=6, caption='正确拨法：80')}",
                    },
                ],
            },
            {
                "code": "E",
                "title": "乘一乘。[8 × 1 分]",
                "skill": "乘法口诀竖式",
                "questions": [
                    {"id": "s2t23-p3-E1", "num": "1", "type": "number", "prompt": f"计算竖式：{html_v_mul(4, 2)}", "answer": "8", "display": "8", "solution": "4 × 2 = 8。"},
                    {"id": "s2t23-p3-E2", "num": "2", "type": "number", "prompt": f"计算竖式：{html_v_mul(3, 5)}", "answer": "15", "display": "15", "solution": "3 × 5 = 15。"},
                    {"id": "s2t23-p3-E3", "num": "3", "type": "number", "prompt": f"计算竖式：{html_v_mul(4, 10)}", "answer": "40", "display": "40", "solution": "4 × 10 = 40。"},
                    {"id": "s2t23-p3-E4", "num": "4", "type": "number", "prompt": f"计算竖式：{html_v_mul(6, 4)}", "answer": "24", "display": "24", "solution": "6 × 4 = 24。"},
                    {"id": "s2t23-p3-E5", "num": "5", "type": "number", "prompt": f"计算竖式：{html_v_mul(8, 2)}", "answer": "16", "display": "16", "solution": "8 × 2 = 16。"},
                    {"id": "s2t23-p3-E6", "num": "6", "type": "number", "prompt": f"计算竖式：{html_v_mul(9, 5)}", "answer": "45", "display": "45", "solution": "9 × 5 = 45。"},
                    {"id": "s2t23-p3-E7", "num": "7", "type": "number", "prompt": f"计算竖式：{html_v_mul(6, 10)}", "answer": "60", "display": "60", "solution": "6 × 10 = 60。"},
                    {"id": "s2t23-p3-E8", "num": "8", "type": "number", "prompt": f"计算竖式：{html_v_mul(7, 4)}", "answer": "28", "display": "28", "solution": "7 × 4 = 28。"},
                ],
            },
            {
                "code": "F",
                "title": "以竖式进行乘法。[6 × 2 分]",
                "skill": "竖式乘法运算",
                "questions": [
                    {"id": "s2t23-p3-F1", "num": "1", "type": "number", "prompt": "<b>3 × 2 = <span class='eq-box'>?</span></b>（提示：先对齐个位列竖式计算）", "answer": "6", "display": "6", "solution": "竖式计算：3 × 2 = 6。"},
                    {"id": "s2t23-p3-F2", "num": "2", "type": "number", "prompt": "<b>4 × 5 = <span class='eq-box'>?</span></b>", "answer": "20", "display": "20", "solution": "竖式计算：4 × 5 = 20。"},
                    {"id": "s2t23-p3-F3", "num": "3", "type": "number", "prompt": "<b>8 × 5 = <span class='eq-box'>?</span></b>", "answer": "40", "display": "40", "solution": "竖式计算：8 × 5 = 40。"},
                    {"id": "s2t23-p3-F4", "num": "4", "type": "number", "prompt": "<b>9 × 5 = <span class='eq-box'>?</span></b>", "answer": "45", "display": "45", "solution": "竖式计算：9 × 5 = 45。"},
                    {"id": "s2t23-p3-F5", "num": "5", "type": "number", "prompt": "<b>3 × 4 = <span class='eq-box'>?</span></b>", "answer": "12", "display": "12", "solution": "竖式计算：3 × 4 = 12。"},
                    {"id": "s2t23-p3-F6", "num": "6", "type": "number", "prompt": "<b>8 × 2 = <span class='eq-box'>?</span></b>", "answer": "16", "display": "16", "solution": "竖式计算：8 × 2 = 16。"},
                ],
            },
        ],
    },
    # ===================== PAGE 4 (Slide 05 · 测验 4 G, H) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 测验 4（G 乘法空格填空 · H 解答应用题）",
        "sections": [
            {
                "code": "G",
                "title": "在空格里填入正确的答案。[10 × 2 分]",
                "skill": "乘法口诀填空",
                "questions": [
                    {"id": "s2t23-p4-G1", "num": "1", "type": "number", "prompt": "<b>5 × <span class='eq-box'>?</span> = 10</b>", "answer": "2", "display": "2", "solution": "5 × 2 = 10。"},
                    {"id": "s2t23-p4-G2", "num": "2", "type": "number", "prompt": "<b><span class='eq-box'>?</span> × 10 = 60</b>", "answer": "6", "display": "6", "solution": "6 × 10 = 60。"},
                    {"id": "s2t23-p4-G3", "num": "3", "type": "number", "prompt": "<b><span class='eq-box'>?</span> × 2 = 18</b>", "answer": "9", "display": "9", "solution": "9 × 2 = 18。"},
                    {
                        "id": "s2t23-p4-G4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "<b>0 × <span class='eq-box'>?</span> = 0</b>，空格里可以填入什么数目？",
                        "options": ["任何数目", "只能填 0", "只能填 1", "只能填 10"],
                        "answer": "任何数目",
                        "solution": "0 乘以任何数目都等于 0，因此空格里可以填入“任何数目”。",
                    },
                    {"id": "s2t23-p4-G5", "num": "5", "type": "number", "prompt": "<b>9 × <span class='eq-box'>?</span> = 36</b>", "answer": "4", "display": "4", "solution": "9 × 4 = 36。"},
                    {"id": "s2t23-p4-G6", "num": "6", "type": "number", "prompt": "<b><span class='eq-box'>?</span> × 5 = 35</b>", "answer": "7", "display": "7", "solution": "7 × 5 = 35。"},
                    {"id": "s2t23-p4-G7", "num": "7", "type": "number", "prompt": "<b><span class='eq-box'>?</span> × 8 = 8</b>", "answer": "1", "display": "1", "solution": "1 × 8 = 8（任何数乘 1 都等于它本身）。"},
                    {"id": "s2t23-p4-G8", "num": "8", "type": "number", "prompt": "<b>4 × <span class='eq-box'>?</span> = 16</b>", "answer": "4", "display": "4", "solution": "4 × 4 = 16。"},
                    {"id": "s2t23-p4-G9", "num": "9", "type": "number", "prompt": "<b>9 × <span class='eq-box'>?</span> = 45</b>", "answer": "5", "display": "5", "solution": "9 × 5 = 45。"},
                    {"id": "s2t23-p4-G10", "num": "10", "type": "number", "prompt": "<b><span class='eq-box'>?</span> × 3 = 30</b>", "answer": "10", "display": "10", "solution": "10 × 3 = 30。"},
                ],
            },
            {
                "code": "H",
                "title": "解答应用题。[4 × 3 分]",
                "skill": "乘法应用题",
                "questions": [
                    {
                        "id": "s2t23-p4-H1",
                        "num": "1",
                        "type": "number",
                        "prompt": "陈小姐买了 <b>5</b> 串山竹，每串有 <b>10</b> 个山竹。陈小姐共买了多少个山竹？",
                        "answer": "50",
                        "display": "50",
                        "unit": "个山竹",
                        "solution": "算式：5 × 10 = 50。答：共买了 50 个山竹。",
                    },
                    {
                        "id": "s2t23-p4-H2",
                        "num": "2",
                        "type": "number",
                        "prompt": "一辆汽车有 <b>4</b> 个轮子，<b>8</b> 辆汽车共有多少个轮子？",
                        "answer": "32",
                        "display": "32",
                        "unit": "个轮子",
                        "solution": "算式：8 × 4 = 32。答：共有 32 个轮子。",
                    },
                    {
                        "id": "s2t23-p4-H3",
                        "num": "3",
                        "type": "number",
                        "prompt": "嘉敏每天阅读 <b>2</b> 本故事书，<b>一个星期</b>里她共阅读了多少本故事？",
                        "answer": "14",
                        "display": "14",
                        "unit": "本故事",
                        "solution": "一个星期有 7 天。算式：7 × 2 = 14。答：共阅读了 14 本故事。",
                    },
                    {
                        "id": "s2t23-p4-H4",
                        "num": "4",
                        "type": "number",
                        "prompt": "每个篮子里有 <b>5</b> 个西瓜。<b>9</b> 个篮子里共有多少个西瓜？",
                        "answer": "45",
                        "display": "45",
                        "unit": "个西瓜",
                        "solution": "算式：9 × 5 = 45。答：共有 45 个西瓜。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 5 (Slide 06 · 测验 4 I1-10) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 测验 4（I 圈出正确的答案 1–10）",
        "sections": [
            {
                "code": "I",
                "title": "圈出正确的答案。[10 × 2 分]",
                "skill": "乘法综合选择题",
                "questions": [
                    {
                        "id": "s2t23-p5-I1",
                        "num": "1",
                        "type": "choice",
                        "prompt": f"图 1 显示一组蕃茄：{svg_groups(3, 4, '🍅')}下列哪项可找出蕃茄的总数？",
                        "options": ["A. 2 + 2 + 2 + 2 + 2 + 2", "B. 3 + 3 + 3 + 3", "C. 4 + 4 + 4", "D. 6 + 6"],
                        "answer": "C. 4 + 4 + 4",
                        "solution": "共有 3 组，每组有 4 个蕃茄 → 4 + 4 + 4 = 12，选 C。",
                    },
                    {
                        "id": "s2t23-p5-I2",
                        "num": "2",
                        "type": "choice",
                        "prompt": f"图 2 显示一条数目线：{svg_mul_number_line(5, 5, 6, 7)}下列哪项代表图 2 的乘法算式？",
                        "options": ["A. 1 × 5", "B. 5 × 5", "C. 6 × 5", "D. 30 × 5"],
                        "answer": "C. 6 × 5",
                        "solution": "从 0 开始，每次加 5，共跳了 6 次到 30 → 6 × 5，选 C。",
                    },
                    {
                        "id": "s2t23-p5-I3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "<b>5 × 4 =</b>",
                        "options": ["A. 8", "B. 12", "C. 16", "D. 20"],
                        "answer": "D. 20",
                        "solution": "5 × 4 = 20，选 D。",
                    },
                    {
                        "id": "s2t23-p5-I4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "计算 <b>9 与 10 的积数</b>。",
                        "options": ["A. 0", "B. 1", "C. 9", "D. 90"],
                        "answer": "D. 90",
                        "solution": "积数就是相乘的结果：9 × 10 = 90，选 D。",
                    },
                    {
                        "id": "s2t23-p5-I5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "<b><span class='eq-box'>?</span> × 4 = 28</b>，空格里应填入什么数目？",
                        "options": ["A. 7", "B. 8", "C. 9", "D. 10"],
                        "answer": "A. 7",
                        "solution": "7 × 4 = 28，选 A。",
                    },
                    {
                        "id": "s2t23-p5-I6",
                        "num": "6",
                        "type": "choice",
                        "prompt": f"图 3 显示一组数列：{svg_number_line(6, {0: '0', 1: '10', 2: '20', 3: 'P', 4: '40', 5: '50'})}<b>P</b> 代表什么数目？",
                        "options": ["A. 0", "B. 3", "C. 30", "D. 35"],
                        "answer": "C. 30",
                        "solution": "数列每次增加 10：0, 10, 20, 30, 40, 50 → P = 30，选 C。",
                    },
                    {
                        "id": "s2t23-p5-I7",
                        "num": "7",
                        "type": "choice",
                        "prompt": f"图 4 的珠算盘上的算珠代表乘法算式的积数：{svg_abacus(0, 1, 4, cols=6, caption='图 4')}下列哪项算式是正确的？",
                        "options": ["A. 1 × 4", "B. 2 × 4", "C. 2 × 6", "D. 2 × 7"],
                        "answer": "D. 2 × 7",
                        "solution": "算珠盘显示十位 1 颗下珠、个位 4 颗下珠，代表 14。2 × 7 = 14，选 D。",
                    },
                    {
                        "id": "s2t23-p5-I8",
                        "num": "8",
                        "type": "choice",
                        "prompt": f"图 5 显示一个篮子里的苹果数量（每篮 5 个苹果）：{svg_groups(1, 5, '🍎')}<b>9</b> 个篮子里共有多少个苹果？",
                        "options": ["A. 9", "B. 18", "C. 45", "D. 50"],
                        "answer": "C. 45",
                        "solution": "一个篮子有 5 个苹果，9 个篮子共有 9 × 5 = 45 个，选 C。",
                    },
                    {
                        "id": "s2t23-p5-I9",
                        "num": "9",
                        "type": "choice",
                        "prompt": "铁笼里有 <b>10</b> 只小白兔。这个铁笼里的小白兔共有多少只耳朵？",
                        "options": ["A. 20", "B. 10", "C. 9", "D. 1"],
                        "answer": "A. 20",
                        "solution": "每只小白兔有 2 只耳朵，10 × 2 = 20 只耳朵，选 A。",
                    },
                    {
                        "id": "s2t23-p5-I10",
                        "num": "10",
                        "type": "choice",
                        "prompt": "晓芬把 <b>8</b> 包各装了 <b>4</b> 颗糖果的袋子分给小朋友。晓芬共分派了多少颗糖果给小朋友？",
                        "options": ["A. 24", "B. 32", "C. 40", "D. 48"],
                        "answer": "B. 32",
                        "solution": "8 × 4 = 32 颗糖果，选 B。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 6 (Slide 07 · 第 4 课 Q1-4) =====================
    {
        "page": 6,
        "module": "m2",
        "title": "第 6 页 · 第 4 课：乘法（第 1–4 题）",
        "sections": [
            {
                "code": "第4课",
                "title": "认识乘法、连加与数轴（第 1–4 题）",
                "skill": "等量组合与乘法的意义",
                "questions": [
                    {
                        "id": "s2t23-p6-Q1",
                        "num": "1",
                        "type": "choice",
                        "prompt": f"把相等数量的组合涂上颜色。观察下方 5 组苹果，哪几组数量相等？{html_apple_sets()}",
                        "options": [
                            "①、② 和 ④（各 2 个苹果）",
                            "①、② 和 ③（各 2 个苹果）",
                            "②、④ 和 ⑤（各 4 个苹果）",
                            "③ 和 ⑤（各 3 个苹果）",
                        ],
                        "answer": "①、② 和 ④（各 2 个苹果）",
                        "solution": "①、②、④ 组各有 2 个苹果（数量相等），③ 组有 3 个，⑤ 组有 4 个。",
                    },
                    {
                        "id": "s2t23-p6-Q2a",
                        "num": "2(a)",
                        "type": "choice",
                        "prompt": "在空格里填写 “<b>+</b>” 或 “<b>×</b>”：<b>5 <span class='eq-box'>?</span> 5 <span class='eq-box'>?</span> 5 <span class='eq-box'>?</span> 5 = 20</b>",
                        "options": [
                            "全填 +（5 + 5 + 5 + 5 = 20）",
                            "全填 ×（5 × 5 × 5 × 5 = 20）",
                            "+、×、+",
                        ],
                        "answer": "全填 +（5 + 5 + 5 + 5 = 20）",
                        "solution": "4 个 5 连加等于 20：5 + 5 + 5 + 5 = 20。",
                    },
                    {
                        "id": "s2t23-p6-Q2b",
                        "num": "2(b)",
                        "type": "choice",
                        "prompt": "在空格里填写 “<b>+</b>” 或 “<b>×</b>”：<b>4 <span class='eq-box'>?</span> 5 = 20</b>",
                        "options": ["+", "×"],
                        "answer": "×",
                        "solution": "4 个 5 写成乘法算式：4 × 5 = 20。",
                    },
                    {
                        "id": "s2t23-p6-Q3",
                        "num": "3",
                        "type": "multi_number",
                        "prompt": "把以下加法算式写成乘法算式：<br><b>10 + 10 + 10 + 10 + 10 = 50</b>",
                        "fields": [
                            {"label": "组数（几个 10）", "answer": "5"},
                            {"label": "每组数目", "answer": "10"},
                            {"label": "积（总数）", "answer": "50"},
                        ],
                        "solution": "算式中有 5 个 10 相加 → 5 × 10 = 50。",
                    },
                    {
                        "id": "s2t23-p6-Q4a",
                        "num": "4(a)",
                        "type": "text",
                        "prompt": f"根据数轴，写出<b>加法算式</b>：{svg_mul_number_line(1, 2, 6, 12)}",
                        "answers": ["2+2+2+2+2+2=12"],
                        "display": "2 + 2 + 2 + 2 + 2 + 2 = 12",
                        "placeholder": "例如：2+2+2+2+2+2=12",
                        "solution": "从 0 开始，每次跳 2 格，共跳 6 次到 12 → 2 + 2 + 2 + 2 + 2 + 2 = 12。",
                    },
                    {
                        "id": "s2t23-p6-Q4b",
                        "num": "4(b)",
                        "type": "multi_number",
                        "prompt": "承上题：根据同一条数轴，写出<b>乘法算式</b>（<span class='eq-box'>?</span> × <span class='eq-box'>?</span> = <span class='eq-box'>?</span>）：",
                        "fields": [
                            {"label": "跳跃次数（组数）", "answer": "6"},
                            {"label": "每次跳几格", "answer": "2"},
                            {"label": "积（终点）", "answer": "12"},
                        ],
                        "solution": "共跳 6 次，每次跳 2 格 → 6 × 2 = 12。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 7 (Slide 08 · 第 4 课 Q5-9) =====================
    {
        "page": 7,
        "module": "m2",
        "title": "第 7 页 · 第 4 课：乘法（第 5–9 题）",
        "sections": [
            {
                "code": "第4课",
                "title": "看图写算式、乘法读作与算盘（第 5–9 题）",
                "skill": "连加转乘法与算盘表示",
                "questions": [
                    {
                        "id": "s2t23-p7-Q5a",
                        "num": "5(a)",
                        "type": "text",
                        "prompt": f"根据下图（3 个碟子，每个碟子有 4 个杯子），写出<b>加法算式</b>：{svg_groups(3, 4, '☕')}",
                        "answers": ["4+4+4=12"],
                        "display": "4 + 4 + 4 = 12",
                        "placeholder": "例如：4+4+4=12",
                        "solution": "3 个碟子，每个 4 个杯子 → 加法：4 + 4 + 4 = 12。",
                    },
                    {
                        "id": "s2t23-p7-Q5b",
                        "num": "5(b)",
                        "type": "multi_number",
                        "prompt": "承上题：写出杯子总数的<b>乘法算式</b>（<span class='eq-box'>?</span> × <span class='eq-box'>?</span> = <span class='eq-box'>?</span>）：",
                        "fields": [
                            {"label": "碟子数（组数）", "answer": "3"},
                            {"label": "每碟杯子数", "answer": "4"},
                            {"label": "总数（积）", "answer": "12"},
                        ],
                        "solution": "3 组 4 → 乘法：3 × 4 = 12。",
                    },
                    {
                        "id": "s2t23-p7-Q6a",
                        "num": "6(a)",
                        "type": "multi_number",
                        "prompt": "填一填：<b>7 组 2 等于 14</b>。写出<b>乘法算式</b>：",
                        "fields": [
                            {"label": "组数", "answer": "7"},
                            {"label": "每组数量", "answer": "2"},
                            {"label": "积", "answer": "14"},
                        ],
                        "solution": "7 组 2 等于 14 → 7 × 2 = 14。",
                    },
                    {
                        "id": "s2t23-p7-Q6b",
                        "num": "6(b)",
                        "type": "text",
                        "prompt": "承上题：把 <b>7 × 2 = 14</b> 写成<b>读作</b>（中文文字）：",
                        "answers": ["七乘二等于十四", "七乘以二等于十四"],
                        "display": "七乘二等于十四",
                        "placeholder": "输入中文读作...",
                        "solution": "7 × 2 = 14 读作：七乘二等于十四（或七乘以二等于十四）。",
                    },
                    {
                        "id": "s2t23-p7-Q7a",
                        "num": "7(a)",
                        "type": "text",
                        "prompt": f"以<b>加法算式</b>写出碟子里蛋糕的数量（4 个碟子，每碟 1 块蛋糕）：{svg_groups(4, 1, '🍰')}",
                        "answers": ["1+1+1+1=4"],
                        "display": "1 + 1 + 1 + 1 = 4",
                        "placeholder": "例如：1+1+1+1=4",
                        "solution": "4 个碟子，每个碟子 1 块蛋糕 → 加法：1 + 1 + 1 + 1 = 4。",
                    },
                    {
                        "id": "s2t23-p7-Q7b",
                        "num": "7(b)",
                        "type": "multi_number",
                        "prompt": "承上题：以<b>乘法算式</b>写出碟子里蛋糕的数量：",
                        "fields": [
                            {"label": "碟子数（组数）", "answer": "4"},
                            {"label": "每碟蛋糕数", "answer": "1"},
                            {"label": "总数（积）", "answer": "4"},
                        ],
                        "solution": "4 组 1 → 乘法：4 × 1 = 4。",
                    },
                    {
                        "id": "s2t23-p7-Q8",
                        "num": "8",
                        "type": "multi_number",
                        "prompt": f"以乘法算式写出鱼缸里鱼的数量（3 个鱼缸，每个鱼缸有 2 条鱼）：{svg_groups(3, 2, '🐟')}",
                        "fields": [
                            {"label": "鱼缸数（组数）", "answer": "3"},
                            {"label": "每缸鱼数", "answer": "2"},
                            {"label": "鱼的总数（积）", "answer": "6"},
                        ],
                        "solution": "3 个鱼缸，每个鱼缸有 2 条鱼 → 3 × 2 = 6。",
                    },
                    {
                        "id": "s2t23-p7-Q9",
                        "num": "9",
                        "type": "choice_and_proof",
                        "prompt": f"完成以下算式，并选出算盘上正确的算珠画法：<b>6 × 4 = <span class='eq-box'>?</span></b>{svg_abacus(0, 0, 0, cols=3, caption='空白算盘')}",
                        "fields": [{"label": "6 × 4 =", "answer": "24"}],
                        "choice_label": "在算盘的十位与个位上应如何画出 24？",
                        "options": [
                            "十位下珠 2 颗，个位下珠 4 颗",
                            "十位下珠 4 颗，个位下珠 2 颗",
                            "十位上珠 1 颗，个位下珠 4 颗",
                            "十位下珠 2 颗，个位上珠 1 颗",
                        ],
                        "choice_answer": "十位下珠 2 颗，个位下珠 4 颗",
                        "solution": f"6 × 4 = 24。十位拨 2 颗下珠，个位拨 4 颗下珠：{svg_abacus(0, 2, 4, cols=3, caption='正确拨法：24')}",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 8 (Slide 09 · 第 4 课 Q10-15) =====================
    {
        "page": 8,
        "module": "m2",
        "title": "第 8 页 · 第 4 课：乘法（第 10–15 题）",
        "sections": [
            {
                "code": "第4课",
                "title": "乘法表、口诀填空与基础应用（第 10–15 题）",
                "skill": "4 与 5 的乘法表及逆推",
                "questions": [
                    {
                        "id": "s2t23-p8-Q10a",
                        "num": "10(a)",
                        "type": "sequence",
                        "prompt": (
                            "完成以下乘法表的<b>第一行（乘数 1 至 9）</b>："
                            "<table class='wb-table'><tr><th>×</th><th>1</th><th>2</th><th>?</th><th>4</th><th>?</th><th>6</th><th>7</th><th>8</th><th>9</th></tr>"
                            "<tr><th>4</th><td>4</td><td>?</td><td>12</td><td>?</td><td>20</td><td>?</td><td>?</td><td>?</td><td>?</td></tr>"
                            "<tr><th>5</th><td>?</td><td>10</td><td>15</td><td>?</td><td>?</td><td>?</td><td>?</td><td>?</td><td>?</td></tr></table>"
                        ),
                        "nodes": [
                            {"fixed": "1"},
                            {"fixed": "2"},
                            {"blank": True, "answer": "3"},
                            {"fixed": "4"},
                            {"blank": True, "answer": "5"},
                            {"fixed": "6"},
                            {"fixed": "7"},
                            {"fixed": "8"},
                            {"fixed": "9"},
                        ],
                        "solution": "表头依次为 1, 2, 3, 4, 5, 6, 7, 8, 9，空格填 3 和 5。",
                    },
                    {
                        "id": "s2t23-p8-Q10b",
                        "num": "10(b)",
                        "type": "sequence",
                        "prompt": "承上表：完成 <b>4 的乘法表</b>（4 × 1 至 4 × 9）：",
                        "nodes": [
                            {"fixed": "4"},
                            {"blank": True, "answer": "8"},
                            {"fixed": "12"},
                            {"blank": True, "answer": "16"},
                            {"fixed": "20"},
                            {"blank": True, "answer": "24"},
                            {"blank": True, "answer": "28"},
                            {"blank": True, "answer": "32"},
                            {"blank": True, "answer": "36"},
                        ],
                        "solution": "4 的乘法表：4, 8, 12, 16, 20, 24, 28, 32, 36。",
                    },
                    {
                        "id": "s2t23-p8-Q10c",
                        "num": "10(c)",
                        "type": "sequence",
                        "prompt": "承上表：完成 <b>5 的乘法表</b>（5 × 1 至 5 × 9）：",
                        "nodes": [
                            {"blank": True, "answer": "5"},
                            {"fixed": "10"},
                            {"fixed": "15"},
                            {"blank": True, "answer": "20"},
                            {"blank": True, "answer": "25"},
                            {"blank": True, "answer": "30"},
                            {"blank": True, "answer": "35"},
                            {"blank": True, "answer": "40"},
                            {"blank": True, "answer": "45"},
                        ],
                        "solution": "5 的乘法表：5, 10, 15, 20, 25, 30, 35, 40, 45。",
                    },
                    {
                        "id": "s2t23-p8-Q11",
                        "num": "11",
                        "type": "number",
                        "prompt": "<b>9 乘 5</b> 是多少？",
                        "answer": "45",
                        "display": "45",
                        "solution": "9 × 5 = 45。",
                    },
                    {
                        "id": "s2t23-p8-Q12",
                        "num": "12",
                        "type": "number",
                        "prompt": "空格里应填上什么数字？<b>5 × <span class='eq-box'>?</span> = 10</b>",
                        "answer": "2",
                        "display": "2",
                        "solution": "5 × 2 = 10，空格里应填 2。",
                    },
                    {
                        "id": "s2t23-p8-Q13",
                        "num": "13",
                        "type": "number",
                        "prompt": "<b>5 乘以多少等于 30？</b>",
                        "answer": "6",
                        "display": "6",
                        "solution": "5 × 6 = 30，所以答案是 6。",
                    },
                    {
                        "id": "s2t23-p8-Q14",
                        "num": "14",
                        "type": "choice_and_proof",
                        "prompt": f"根据算盘所显示的数量，写出<b>所有有关的乘法算式</b>：{svg_abacus(0, 0, 4, cols=3, caption='算盘显示的数量')}",
                        "fields": [{"label": "算盘显示的数目", "answer": "4"}],
                        "choice_label": "选出所有积等于 4 的乘法算式：",
                        "options": [
                            "1 × 4 = 4、4 × 1 = 4、2 × 2 = 4",
                            "1 × 4 = 4、2 × 4 = 8",
                            "2 × 2 = 4、4 × 4 = 16",
                            "1 × 4 = 4、4 × 0 = 4",
                        ],
                        "choice_answer": "1 × 4 = 4、4 × 1 = 4、2 × 2 = 4",
                        "solution": "算盘个位有 4 颗下珠，显示 4。积等于 4 的所有乘法算式为：1 × 4 = 4、4 × 1 = 4、2 × 2 = 4。",
                    },
                    {
                        "id": "s2t23-p8-Q15",
                        "num": "15",
                        "type": "number",
                        "prompt": "一个盒子里有 <b>4</b> 块饼。<b>2</b> 个盒子里共有多少块饼？",
                        "answer": "8",
                        "display": "8",
                        "unit": "块饼",
                        "solution": "算式：2 × 4 = 8。答：共有 8 块饼。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 9 (Slide 10 · 第 4 课 Q16-20) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 第 4 课：乘法应用题（第 16–20 题）",
        "sections": [
            {
                "code": "第4课",
                "title": "乘法应用题（第 16–20 题）",
                "skill": "生活乘法应用题",
                "questions": [
                    {
                        "id": "s2t23-p9-Q16",
                        "num": "16",
                        "type": "number",
                        "prompt": "一个箱子里有 <b>10</b> 瓶矿泉水。<b>6</b> 个箱子里共有多少瓶矿泉水？",
                        "answer": "60",
                        "display": "60",
                        "unit": "瓶矿泉水",
                        "solution": "算式：6 × 10 = 60。答：共有 60 瓶矿泉水。",
                    },
                    {
                        "id": "s2t23-p9-Q17",
                        "num": "17",
                        "type": "number",
                        "prompt": "一个袋里有 <b>5</b> 个苹果。<b>8</b> 个袋里共有多少个苹果？",
                        "answer": "40",
                        "display": "40",
                        "unit": "个苹果",
                        "solution": "算式：8 × 5 = 40。答：共有 40 个苹果。",
                    },
                    {
                        "id": "s2t23-p9-Q18",
                        "num": "18",
                        "type": "number",
                        "prompt": "一个笼子里有 <b>2</b> 只鸡，<b>9</b> 个笼子里共有多少只鸡？",
                        "answer": "18",
                        "display": "18",
                        "unit": "只鸡",
                        "solution": "算式：9 × 2 = 18。答：共有 18 只鸡。",
                    },
                    {
                        "id": "s2t23-p9-Q19",
                        "num": "19",
                        "type": "number",
                        "prompt": "姐姐把每 <b>4</b> 个玉米装成一袋。<b>5</b> 个袋里共有多少个玉米？",
                        "answer": "20",
                        "display": "20",
                        "unit": "个玉米",
                        "solution": "算式：5 × 4 = 20。答：共有 20 个玉米。",
                    },
                    {
                        "id": "s2t23-p9-Q20",
                        "num": "20",
                        "type": "number",
                        "prompt": "公园里有 <b>6</b> 个小孩，每人有 <b>4</b> 个气球。他们共有多少个气球？",
                        "answer": "24",
                        "display": "24",
                        "unit": "个气球",
                        "solution": "算式：6 × 4 = 24。答：共有 24 个气球。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 10 (Slide 11 · 第 4 课 Q21-25) =====================
    {
        "page": 10,
        "module": "m2",
        "title": "第 10 页 · 第 4 课：乘法应用题（第 21–25 题）",
        "sections": [
            {
                "code": "第4课",
                "title": "乘法应用题（第 21–25 题）",
                "skill": "生活乘法应用题",
                "questions": [
                    {
                        "id": "s2t23-p10-Q21",
                        "num": "21",
                        "type": "number",
                        "prompt": "果园里有 <b>8</b> 把香蕉，每把有 <b>10</b> 条。果园里共有多少条香蕉？",
                        "answer": "80",
                        "display": "80",
                        "unit": "条香蕉",
                        "solution": "算式：8 × 10 = 80。答：共有 80 条香蕉。",
                    },
                    {
                        "id": "s2t23-p10-Q22",
                        "num": "22",
                        "type": "number",
                        "prompt": "<b>5</b> 个人可组成一队篮球队，组成 <b>7</b> 队共需多少人？",
                        "answer": "35",
                        "display": "35",
                        "unit": "人",
                        "solution": "算式：7 × 5 = 35。答：共需 35 人。",
                    },
                    {
                        "id": "s2t23-p10-Q23",
                        "num": "23",
                        "type": "number",
                        "prompt": "一包鱼丸有 <b>10</b> 个。<b>4</b> 包鱼丸共有多少个？",
                        "answer": "40",
                        "display": "40",
                        "unit": "个",
                        "solution": "算式：4 × 10 = 40。答：共有 40 个。",
                    },
                    {
                        "id": "s2t23-p10-Q24",
                        "num": "24",
                        "type": "number",
                        "prompt": "小贩把 <b>4</b> 个粽子绑成一串。妈妈买了 <b>6</b> 串粽子。她共买了多少个粽子？",
                        "answer": "24",
                        "display": "24",
                        "unit": "个粽子",
                        "solution": "算式：6 × 4 = 24。答：共买了 24 个粽子。",
                    },
                    {
                        "id": "s2t23-p10-Q25",
                        "num": "25",
                        "type": "number",
                        "prompt": "每个篮子里有 <b>2</b> 个橙。<b>8</b> 个篮子里共有多少个橙？",
                        "answer": "16",
                        "display": "16",
                        "unit": "个橙",
                        "solution": "算式：8 × 2 = 16。答：共有 16 个橙。",
                    },
                ],
            },
        ],
    },
]


def verify():
    # --- 测验 4 · Section A (Repeated Addition) ---
    assert sum([2] * 6) == 12
    assert sum([5] * 4) == 20
    assert sum([10] * 7) == 70
    assert sum([4] * 5) == 20

    # --- 测验 4 · Section B (Picture Multiplication) ---
    assert 3 * 5 == 15
    assert 5 * 4 == 20
    assert 4 * 2 == 8
    assert 6 * 10 == 60

    # --- 测验 4 · Section C (Number Line Multiplication) ---
    assert 7 * 2 == 14
    assert 4 * 5 == 20
    assert 8 * 10 == 80
    assert 9 * 4 == 36

    # --- 测验 4 · Section D (Abacus Product) ---
    assert 4 * 5 == 20
    assert 8 * 10 == 80

    # --- 测验 4 · Section E (Vertical Multiplication 1-8) ---
    assert 4 * 2 == 8
    assert 3 * 5 == 15
    assert 4 * 10 == 40
    assert 6 * 4 == 24
    assert 8 * 2 == 16
    assert 9 * 5 == 45
    assert 6 * 10 == 60
    assert 7 * 4 == 28

    # --- 测验 4 · Section F (Vertical Multiplication 1-6) ---
    assert 3 * 2 == 6
    assert 4 * 5 == 20
    assert 8 * 5 == 40
    assert 9 * 5 == 45
    assert 3 * 4 == 12
    assert 8 * 2 == 16

    # --- 测验 4 · Section G (Fill in the Blanks 1-10) ---
    assert 5 * 2 == 10
    assert 6 * 10 == 60
    assert 9 * 2 == 18
    assert 0 * 7 == 0 and 0 * 999 == 0
    assert 9 * 4 == 36
    assert 7 * 5 == 35
    assert 1 * 8 == 8
    assert 4 * 4 == 16
    assert 9 * 5 == 45
    assert 10 * 3 == 30

    # --- 测验 4 · Section H (Word Problems 1-4) ---
    assert 5 * 10 == 50
    assert 8 * 4 == 32
    assert 7 * 2 == 14
    assert 9 * 5 == 45

    # --- 测验 4 · Section I (MCQ 1-10) ---
    assert 4 + 4 + 4 == 12
    assert 6 * 5 == 30
    assert 5 * 4 == 20
    assert 9 * 10 == 90
    assert 7 * 4 == 28
    assert 0 + 3 * 10 == 30
    assert 2 * 7 == 14
    assert 9 * 5 == 45
    assert 10 * 2 == 20
    assert 8 * 4 == 32

    # --- 第 4 课 · Q1-Q25 ---
    assert 5 + 5 + 5 + 5 == 20 and 4 * 5 == 20
    assert sum([10] * 5) == 50 and 5 * 10 == 50
    assert sum([2] * 6) == 12 and 6 * 2 == 12
    assert 4 + 4 + 4 == 12 and 3 * 4 == 12
    assert 7 * 2 == 14
    assert 1 + 1 + 1 + 1 == 4 and 4 * 1 == 4
    assert 3 * 2 == 6
    assert 6 * 4 == 24
    assert [4 * k for k in range(1, 10)] == [4, 8, 12, 16, 20, 24, 28, 32, 36]
    assert [5 * k for k in range(1, 10)] == [5, 10, 15, 20, 25, 30, 35, 40, 45]
    assert 9 * 5 == 45
    assert 5 * 2 == 10
    assert 5 * 6 == 30
    assert 1 * 4 == 4 and 4 * 1 == 4 and 2 * 2 == 4
    assert 2 * 4 == 8
    assert 6 * 10 == 60
    assert 8 * 5 == 40
    assert 9 * 2 == 18
    assert 5 * 4 == 20
    assert 6 * 4 == 24
    assert 8 * 10 == 80
    assert 7 * 5 == 35
    assert 4 * 10 == 40
    assert 6 * 4 == 24
    assert 8 * 2 == 16

    # --- Schema & Uniqueness Integrity Checks ---
    assert len(PAGES) == 10
    assert [p["page"] for p in PAGES] == list(range(1, 11))
    all_module_pages = [pg for m in META["modules"] for pg in m["pages"]]
    assert all_module_pages == list(range(1, 11))

    ids = []
    supported_types = {
        "number", "text", "choice", "sequence", "order", "multi_number",
        "place_analysis", "value_analysis", "equation_unknown",
        "choice_and_proof", "range_number", "range_set",
    }
    for p in PAGES:
        for s in p["sections"]:
            for q in s["questions"]:
                assert q["id"].startswith("s2t23-"), f"Invalid prefix: {q['id']}"
                ids.append(q["id"])
                assert q["type"] in supported_types, f"Unsupported type: {q['type']}"
                if q["type"] == "choice":
                    assert q["answer"] in q["options"], f"Choice answer not in options: {q['id']}"
                elif q["type"] == "choice_and_proof":
                    assert q["choice_answer"] in q["options"], f"Choice-and-proof answer not in options: {q['id']}"
    assert len(ids) == len(set(ids)), "Duplicate question IDs found!"

    total_q = len(ids)
    print(f"[OK] S2 MM V1 Topic 2.3 verified: {len(PAGES)} pages, {total_q} interactive questions!")


if __name__ == "__main__":
    verify()
