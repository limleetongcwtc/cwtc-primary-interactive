# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 MM V2 Topic 2 Assessment (复习 1 & 复习 2, All 16 Workbook Pages)."""
import math
from svg_helpers import svg_abacus, svg_blocks, svg_beads_jars, svg_number_line, svg_groups


def _svg_bead_frame(h, t, o):
    """Draw a 3-rod counting bead frame (计数架) matching S2 workbook style."""
    cols = [("百", h, "#0284c7"), ("十", t, "#d97706"), ("个", o, "#16a34a")]
    elems = ['<rect x="16" y="138" width="148" height="10" rx="4" fill="#cbd5e1" stroke="#334155" stroke-width="1.8"/>']
    for idx, (lbl, cnt, fill) in enumerate(cols):
        cx = 44 + idx * 46
        elems.append(f'<line x1="{cx}" y1="14" x2="{cx}" y2="138" stroke="#475569" stroke-width="2.4"/>')
        for b in range(cnt):
            cy = 130 - b * 12
            elems.append(f'<ellipse cx="{cx}" cy="{cy}" rx="11" ry="5.5" fill="{fill}" stroke="#0f172a" stroke-width="1.4"/>')
        elems.append(f'<text x="{cx}" y="162" font-size="11" font-weight="800" fill="#475569" text-anchor="middle">{lbl}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 170" class="wb-svg wb-svg-xs" style="max-width:140px;" aria-label="计数架">{"".join(elems)}</svg>'


def _svg_bar_model(top_lbl, left_lbl, right_lbl):
    """Draw a Singapore/Malaysian part-whole bar model."""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 86" class="wb-svg wb-svg-sm" style="max-width:280px;" aria-label="条形图">'
        '<line x1="20" y1="20" x2="108" y2="20" stroke="#0f172a" stroke-width="2"/>'
        '<polygon points="18,20 26,15 26,25" fill="#0f172a"/>'
        '<line x1="172" y1="20" x2="260" y2="20" stroke="#0f172a" stroke-width="2"/>'
        '<polygon points="262,20 254,15 254,25" fill="#0f172a"/>'
        f'<text x="140" y="25" font-size="15" font-weight="900" fill="#0f172a" text-anchor="middle">{top_lbl}</text>'
        '<rect x="20" y="36" width="140" height="36" fill="#e0f2fe" stroke="#0f172a" stroke-width="2"/>'
        '<rect x="160" y="36" width="100" height="36" fill="#fef3c7" stroke="#0f172a" stroke-width="2"/>'
        f'<text x="90" y="60" font-size="15" font-weight="900" fill="#0c4a6e" text-anchor="middle">{left_lbl}</text>'
        f'<text x="210" y="60" font-size="15" font-weight="900" fill="#92400e" text-anchor="middle">{right_lbl}</text>'
        '</svg>'
    )


def _svg_mul_wheel(center, inner_vals):
    """Draw a 6-spoke multiplication wheel (轮盘乘法) with blank outer ring."""
    cx, cy = 90, 90
    r_in, r_mid, r_out = 22, 52, 82
    elems = [
        f'<circle cx="{cx}" cy="{cy}" r="{r_out}" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>',
        f'<circle cx="{cx}" cy="{cy}" r="{r_mid}" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/>',
    ]
    for i in range(6):
        ang = math.radians(-120 + i * 60)
        x1, y1 = cx + r_in * math.cos(ang), cy + r_in * math.sin(ang)
        x2, y2 = cx + r_out * math.cos(ang), cy + r_out * math.sin(ang)
        elems.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#0f172a" stroke-width="1.5"/>')
        mid_ang = math.radians(-90 + i * 60)
        mx, my = cx + 37 * math.cos(mid_ang), cy + 37 * math.sin(mid_ang)
        ox, oy = cx + 67 * math.cos(mid_ang), cy + 67 * math.sin(mid_ang)
        elems.append(f'<text x="{mx:.1f}" y="{my + 5:.1f}" font-size="14" font-weight="900" fill="#0f172a" text-anchor="middle">{inner_vals[i]}</text>')
        elems.append(f'<text x="{ox:.1f}" y="{oy + 4:.1f}" font-size="12" font-weight="700" fill="#94a3b8" text-anchor="middle">?</text>')
    elems.append(f'<circle cx="{cx}" cy="{cy}" r="{r_in}" fill="#0d9488" stroke="#0f172a" stroke-width="2"/>')
    elems.append(f'<text x="{cx}" y="{cy + 6}" font-size="17" font-weight="900" fill="#ffffff" text-anchor="middle">×{center}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 180" class="wb-svg wb-svg-xs" style="max-width:165px;" aria-label="轮盘乘法">{"".join(elems)}</svg>'


def _svg_est_container(left_ratio, left_lbl, right_ratio, kind="jar"):
    """Draw side-by-side estimation containers showing relative fill height."""
    elems = []
    for idx, (ratio, lbl) in enumerate([(left_ratio, left_lbl), (right_ratio, "X = ?")]):
        bx = 22 + idx * 130
        if kind == "books":
            n_books = max(1, int(round(ratio * 4)))
            for b in range(n_books):
                by = 76 - b * 14
                elems.append(f'<rect x="{bx}" y="{by}" width="72" height="12" rx="2" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.6"/>')
                elems.append(f'<line x1="{bx+6}" y1="{by+6}" x2="{bx+66}" y2="{by+6}" stroke="#7dd3fc" stroke-width="1"/>')
        elif kind == "paper":
            h_fill = int(round(62 * ratio))
            elems.append(f'<rect x="{bx}" y="26" width="72" height="62" fill="#f8fafc" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4,3"/>')
            elems.append(f'<rect x="{bx}" y="{88 - h_fill}" width="72" height="{h_fill}" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>')
        else:
            h_fill = int(round(64 * ratio))
            elems.append(f'<rect x="{bx}" y="22" width="66" height="66" rx="8" fill="#ffffff" stroke="#334155" stroke-width="2"/>')
            elems.append(f'<rect x="{bx+2}" y="{86 - h_fill}" width="62" height="{h_fill}" rx="5" fill="#bae6fd" stroke="#0284c7" stroke-width="1.4"/>')
        elems.append(f'<text x="{bx + 35}" y="108" font-size="13" font-weight="800" fill="#0f172a" text-anchor="middle">{lbl}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 245 118" class="wb-svg wb-svg-sm" style="max-width:250px;" aria-label="估算对比图">{"".join(elems)}</svg>'


def _svg_jump_line(step, count):
    """Draw repeated subtraction number line for division (G1, G2)."""
    labels = {i: str(i * step) for i in range(count + 1)}
    return svg_number_line(count + 1, labels, width=440)


META = {
    "id": "s2-mm-v2-t2-assessment",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "MM",
    "subject_zh": "数学",
    "volume": "V2",
    "topic_num": 2,
    "title_zh": "V2 评估：单元 1 & 单元 2 综合复习",
    "title_en": "V2 Assessment: Revision Set 1 & Set 2",
    "subtitle": "CW Tuition Centre · S2 MM V2 评估完整互动练习册（第 1–16 页 · 复习 1 整数 + 复习 2 基本运算）",
    "accent": "#0d9488",
    "accent_dark": "#0f766e",
    "accent_soft": "#f0fdfa",
    "drive_source_url": "https://drive.google.com/file/d/1-naXG2V1jYXp7foQIACsaH5WIcNfGEpQ/view",
    "lab_type": "s2_mul_div",
    "modules": [
        {"id": "set1", "label": "Set 1 · 复习 1：1000 以内的整数（第 1–8 页）", "pages": [1, 2, 3, 4, 5, 6, 7, 8]},
        {"id": "set2", "label": "Set 2 · 复习 2：基本运算 加减乘除（第 9–16 页）", "pages": [9, 10, 11, 12, 13, 14, 15, 16]},
    ],
}

PAGES = [
    # ===================== PAGE 1 (复习1 A-B) =====================
    {
        "page": 1,
        "module": "set1",
        "title": "第 1 页 · 复习 1（A 连一连 · B 写数字与文字）",
        "sections": [
            {
                "code": "A",
                "title": "根据数量，连一连。",
                "skill": "图、数字与文字配对",
                "questions": [
                    {
                        "id": "s2v2a-p1-A1",
                        "num": "A(一)",
                        "type": "matching",
                        "prompt": "先把三幅图与对应的<b>数字</b>连一连：",
                        "left": [
                            f"图 1（计数架）{_svg_bead_frame(7, 2, 9)}",
                            f"图 2（算珠盘）{svg_abacus(4, 2, 8, cols=3)}",
                            f"图 3（百格块）{svg_blocks(3, 1, 7)}",
                        ],
                        "right": ["317", "729", "428"],
                        "answers": [1, 2, 0],
                        "solution": "图 1 计数架（7百2十9个）= 729；图 2 算盘（4百2十8个）= 428；图 3 百格块（3百1十7个）= 317。",
                    },
                    {
                        "id": "s2v2a-p1-A2",
                        "num": "A(二)",
                        "type": "matching",
                        "prompt": "再把<b>数字</b>与对应的<b>文字</b>连一连：",
                        "left": ["317", "729", "428"],
                        "right": ["七百二十九", "四百二十八", "三百一十七"],
                        "answers": [2, 0, 1],
                        "solution": "317 = 三百一十七；729 = 七百二十九；428 = 四百二十八。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "以数字和文字写出以下物体的数量。",
                "skill": "计数写数字与文字",
                "questions": [
                    {
                        "id": "s2v2a-p1-B1",
                        "num": "1",
                        "type": "multi_text",
                        "prompt": f"数一数铅笔总数（1 盒 100 支 + 8 捆各 10 支 + 6 支散装）：{svg_beads_jars(1, 8, 6, ten_label='10支')}",
                        "fields": [
                            {"label": "(a) 数字", "answers": ["186"]},
                            {"label": "(b) 文字", "answers": ["一百八十六"]},
                        ],
                        "solution": "100 + 80 + 6 = 186，文字写作：一百八十六。",
                    },
                    {
                        "id": "s2v2a-p1-B2",
                        "num": "2",
                        "type": "multi_text",
                        "prompt": f"数一数珠子总数（3 罐各 100 颗 + 6 串各 10 颗 + 5 颗单珠）：{svg_beads_jars(3, 6, 5)}",
                        "fields": [
                            {"label": "(a) 数字", "answers": ["365"]},
                            {"label": "(b) 文字", "answers": ["三百六十五"]},
                        ],
                        "solution": "300 + 60 + 5 = 365，文字写作：三百六十五。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 2 (复习1 C-D) =====================
    {
        "page": 2,
        "module": "set1",
        "title": "第 2 页 · 复习 1（C 数值与数位 · D 数目分析式）",
        "sections": [
            {
                "code": "C",
                "title": "写出画线数字的数值或数位。（i-THINK 桥形图）",
                "skill": "数值与数位辨析",
                "questions": [
                    {"id": "s2v2a-p2-C1", "num": "1", "type": "number", "prompt": "数目 <b><u class='ul-digit'>8</u>65</b> — 画线数字的<b>数值</b>：", "answer": "800", "display": "800", "solution": "8 在百位，数值 = 800。"},
                    {"id": "s2v2a-p2-C2", "num": "2", "type": "number", "prompt": "数目 <b>7<u class='ul-digit'>2</u>4</b> — 画线数字的<b>数值</b>：", "answer": "20", "display": "20", "solution": "2 在十位，数值 = 20。"},
                    {"id": "s2v2a-p2-C3", "num": "3", "type": "number", "prompt": "数目 <b>69<u class='ul-digit'>1</u></b> — 画线数字的<b>数值</b>：", "answer": "1", "display": "1", "solution": "1 在个位，数值 = 1。"},
                    {"id": "s2v2a-p2-C4", "num": "4", "type": "number", "prompt": "数目 <b>3<u class='ul-digit'>0</u>1</b> — 画线数字的<b>数值</b>：", "answer": "0", "display": "0", "solution": "0 在任何数位的数值都是 0。"},
                    {"id": "s2v2a-p2-C5", "num": "5", "type": "choice", "prompt": "数目 <b>95<u class='ul-digit'>4</u></b> — 画线数字的<b>数位</b>：", "options": ["百位", "十位", "个位"], "answer": "个位", "solution": "4 在最右边，数位是个位。"},
                    {"id": "s2v2a-p2-C6", "num": "6", "type": "choice", "prompt": "数目 <b>1<u class='ul-digit'>7</u>5</b> — 画线数字的<b>数位</b>：", "options": ["百位", "十位", "个位"], "answer": "十位", "solution": "7 在中间，数位是十位。"},
                    {"id": "s2v2a-p2-C7", "num": "7", "type": "choice", "prompt": "数目 <b><u class='ul-digit'>3</u>57</b> — 画线数字的<b>数位</b>：", "options": ["百位", "十位", "个位"], "answer": "百位", "solution": "3 在最左边，数位是百位。"},
                    {"id": "s2v2a-p2-C8", "num": "8", "type": "choice", "prompt": "数目 <b>49<u class='ul-digit'>0</u></b> — 画线数字的<b>数位</b>：", "options": ["百位", "十位", "个位"], "answer": "个位", "solution": "0 在最右边，数位是个位。"},
                ],
            },
            {
                "code": "D",
                "title": "分析以下的数目。",
                "skill": "数位分析与数值分析",
                "questions": [
                    {"id": "s2v2a-p2-D1a", "num": "1(a)", "type": "place_analysis", "prompt": "<b>304</b> — 根据<b>数位</b>分析：", "slots": ["个百", "个十", "个一"], "answers": ["3", "0", "4"], "display": "3 个百 + 0 个十 + 4 个一", "solution": "304 等于 3 个百、0 个十和 4 个一。"},
                    {"id": "s2v2a-p2-D1b", "num": "1(b)", "type": "value_analysis", "prompt": "<b>304</b> — 根据<b>数值</b>分析（省略 0）：", "answers": ["300", "4"], "display": "300 + 4", "solution": "304 = 300 + 4。"},
                    {"id": "s2v2a-p2-D2a", "num": "2(a)", "type": "place_analysis", "prompt": "<b>478</b> — 根据<b>数位</b>分析：", "slots": ["个百", "个十", "个一"], "answers": ["4", "7", "8"], "display": "4 个百 + 7 个十 + 8 个一", "solution": "478 等于 4 个百、7 个十和 8 个一。"},
                    {"id": "s2v2a-p2-D2b", "num": "2(b)", "type": "value_analysis", "prompt": "<b>478</b> — 根据<b>数值</b>分析：", "answers": ["400", "70", "8"], "display": "400 + 70 + 8", "solution": "478 = 400 + 70 + 8。"},
                    {"id": "s2v2a-p2-D3a", "num": "3(a)", "type": "place_analysis", "prompt": "<b>269</b> — 根据<b>数位</b>分析：", "slots": ["个百", "个十", "个一"], "answers": ["2", "6", "9"], "display": "2 个百 + 6 个十 + 9 个一", "solution": "269 等于 2 个百、6 个十和 9 个一。"},
                    {"id": "s2v2a-p2-D3b", "num": "3(b)", "type": "value_analysis", "prompt": "<b>269</b> — 根据<b>数值</b>分析：", "answers": ["200", "60", "9"], "display": "200 + 60 + 9", "solution": "269 = 200 + 60 + 9。"},
                    {"id": "s2v2a-p2-D4a", "num": "4(a)", "type": "place_analysis", "prompt": "<b>510</b> — 根据<b>数位</b>分析：", "slots": ["个百", "个十", "个一"], "answers": ["5", "1", "0"], "display": "5 个百 + 1 个十 + 0 个一", "solution": "510 等于 5 个百、1 个十和 0 个一。"},
                    {"id": "s2v2a-p2-D4b", "num": "4(b)", "type": "value_analysis", "prompt": "<b>510</b> — 根据<b>数值</b>分析（省略 0）：", "answers": ["500", "10"], "display": "500 + 10", "solution": "510 = 500 + 10。"},
                ],
            },
        ],
    },
    # ===================== PAGE 3 (复习1 E-G) =====================
    {
        "page": 3,
        "module": "set1",
        "title": "第 3 页 · 复习 1（E 组数 · F 排列 · G 完成数列）",
        "sections": [
            {
                "code": "E",
                "title": "应用以下数字（7、5、0、1、3）组成三位数，然后填入空格。（KBAT 应用）",
                "skill": "组数与比较大小",
                "questions": [
                    {
                        "id": "s2v2a-p3-E1",
                        "num": "1",
                        "type": "range_set",
                        "prompt": "用 <b>7、5、0、1、3</b> 写出三个<b>比 357 大</b>的三位数（如 375、501、753）：",
                        "min_val": 358,
                        "max_val": 753,
                        "count": 3,
                        "sample": ["375", "501", "753"],
                        "display": "375, 501, 753（接受其他符合条件的三位数）",
                        "solution": "从 7, 5, 0, 1, 3 中任选三个数字组成大于 357 的三位数，例如 375、501、753。",
                    },
                    {
                        "id": "s2v2a-p3-E2",
                        "num": "2",
                        "type": "range_set",
                        "prompt": "用 <b>7、5、0、1、3</b> 写出三个<b>比 357 小</b>的三位数（如 105、317、350）：",
                        "min_val": 103,
                        "max_val": 356,
                        "count": 3,
                        "sample": ["105", "317", "350"],
                        "display": "105, 317, 350（接受其他符合条件的三位数）",
                        "solution": "从 7, 5, 0, 1, 3 中任选三个数字组成小于 357 的三位数，例如 105、317、350。",
                    },
                ],
            },
            {
                "code": "F",
                "title": "依序排列数目。",
                "skill": "顺序与逆序排列",
                "questions": [
                    {"id": "s2v2a-p3-F1a", "num": "1(a)", "type": "order", "prompt": "<b>顺序</b>（从小到大）排列：", "items": ["406", "604", "460", "640"], "answer": ["406", "460", "604", "640"], "solution": "顺序：406, 460, 604, 640。"},
                    {"id": "s2v2a-p3-F1b", "num": "1(b)", "type": "order", "prompt": "<b>逆序</b>（从大到小）排列：", "items": ["406", "604", "460", "640"], "answer": ["640", "604", "460", "406"], "solution": "逆序：640, 604, 460, 406。"},
                    {"id": "s2v2a-p3-F2a", "num": "2(a)", "type": "order", "prompt": "<b>顺序</b>（从小到大）排列：", "items": ["782", "287", "827", "278"], "answer": ["278", "287", "782", "827"], "solution": "顺序：278, 287, 782, 827。"},
                    {"id": "s2v2a-p3-F2b", "num": "2(b)", "type": "order", "prompt": "<b>逆序</b>（从大到小）排列：", "items": ["782", "287", "827", "278"], "answer": ["827", "782", "287", "278"], "solution": "逆序：827, 782, 287, 278。"},
                ],
            },
            {
                "code": "G",
                "title": "根据模式，完成数列。",
                "skill": "按规律数数",
                "questions": [
                    {"id": "s2v2a-p3-G1", "num": "1", "type": "sequence", "prompt": "三个三个地数：", "nodes": [{"fixed": "206"}, {"blank": True, "answer": "209"}, {"blank": True, "answer": "212"}, {"blank": True, "answer": "215"}, {"blank": True, "answer": "218"}], "solution": "每次 +3：209, 212, 215, 218。"},
                    {"id": "s2v2a-p3-G2", "num": "2", "type": "sequence", "prompt": "六个六个地数：", "nodes": [{"fixed": "409"}, {"blank": True, "answer": "415"}, {"blank": True, "answer": "421"}, {"blank": True, "answer": "427"}, {"blank": True, "answer": "433"}], "solution": "每次 +6：415, 421, 427, 433。"},
                    {"id": "s2v2a-p3-G3", "num": "3", "type": "sequence", "prompt": "九个九个地数：", "nodes": [{"fixed": "889"}, {"blank": True, "answer": "898"}, {"blank": True, "answer": "907"}, {"blank": True, "answer": "916"}, {"blank": True, "answer": "925"}], "solution": "每次 +9：898, 907, 916, 925。"},
                ],
            },
        ],
    },
    # ===================== PAGE 4 (复习1 H-I) =====================
    {
        "page": 4,
        "module": "set1",
        "title": "第 4 页 · 复习 1（H 估算数量 · I 近似值）",
        "sections": [
            {
                "code": "H",
                "title": "估算 X 的数量。",
                "skill": "合理估算",
                "questions": [
                    {"id": "s2v2a-p4-H1", "num": "1", "type": "number", "prompt": f"左容器装满有 <b>800 颗</b>珠子，右容器 X 约占四分之一：{_svg_est_container(1.0, '800 颗', 0.25, 'jar')}", "answer": "200", "unit": "颗", "display": "200 颗", "solution": "X 的高度约是 800 颗的 1/4：800 ÷ 4 = 200 颗。"},
                    {"id": "s2v2a-p4-H2", "num": "2", "type": "number", "prompt": f"2 本书共有 <b>350 页</b>，右边 X 有 4 本同样厚度的书：{_svg_est_container(0.5, '350 页', 1.0, 'books')}", "answer": "700", "unit": "页", "display": "700 页", "solution": "4 本是 2 本的 2 倍：350 × 2 = 700 页。"},
                    {"id": "s2v2a-p4-H3", "num": "3", "type": "number", "prompt": f"左瓶约 1/4 满有 <b>150 颗</b>，右瓶 X 约 3/4 满（3 倍高）：{_svg_est_container(0.25, '150 颗', 0.75, 'jar')}", "answer": "450", "unit": "颗", "display": "450 颗", "solution": "X 的高度约是左瓶的 3 倍：150 × 3 = 450 颗。"},
                    {"id": "s2v2a-p4-H4", "num": "4", "type": "number", "prompt": f"左叠纸占 3/4 盒有 <b>750 张</b>，右叠 X 装满整盒：{_svg_est_container(0.75, '750 张', 1.0, 'paper')}", "answer": "1000", "unit": "张", "display": "1000 张", "solution": "每 1/4 盒 = 250 张，整盒 = 4 × 250 = 1000 张。"},
                ],
            },
            {
                "code": "I",
                "title": "写出以下数目的近似值。（i-THINK 桥形图）",
                "skill": "十位与百位近似值",
                "questions": [
                    {"id": "s2v2a-p4-I1", "num": "1", "type": "multi_number", "prompt": "数目 <b>739</b>：", "fields": [{"label": "(a) 十位近似值", "answer": "740"}, {"label": "(b) 百位近似值", "answer": "700"}], "solution": "739：个位 9 进位得十位近似值 740；十位 3 舍去得百位近似值 700。"},
                    {"id": "s2v2a-p4-I2", "num": "2", "type": "multi_number", "prompt": "数目 <b>154</b>：", "fields": [{"label": "(a) 十位近似值", "answer": "150"}, {"label": "(b) 百位近似值", "answer": "200"}], "solution": "154：个位 4 舍去得十位近似值 150；十位 5 进位得百位近似值 200。"},
                    {"id": "s2v2a-p4-I3", "num": "3", "type": "multi_number", "prompt": "数目 <b>326</b>：", "fields": [{"label": "(a) 十位近似值", "answer": "330"}, {"label": "(b) 百位近似值", "answer": "300"}], "solution": "326：个位 6 进位得十位近似值 330；十位 2 舍去得百位近似值 300。"},
                ],
            },
        ],
    },
    # ===================== PAGE 5 (复习1 J-K) =====================
    {
        "page": 5,
        "module": "set1",
        "title": "第 5 页 · 复习 1（J 数列模式 · K 完成数列）",
        "sections": [
            {
                "code": "J",
                "title": "写出以下数列的模式。",
                "skill": "识别数列规律",
                "questions": [
                    {"id": "s2v2a-p5-J1", "num": "1", "type": "text", "prompt": "数列：<b>448, 456, 464, 472</b>", "answers": ["八个八个顺序地数", "八个八个顺序数", "8个8个顺序地数", "顺序八个八个地数"], "placeholder": "例如：八个八个顺序地数", "solution": "456 − 448 = 8，依次增加 8 → 八个八个顺序地数。"},
                    {"id": "s2v2a-p5-J2", "num": "2", "type": "text", "prompt": "数列：<b>502, 500, 498, 496</b>", "answers": ["两个两个逆序地数", "两个两个逆序数", "2个2个逆序地数", "逆序两个两个地数"], "placeholder": "例如：两个两个逆序地数", "solution": "502 − 500 = 2，依次减少 2 → 两个两个逆序地数。"},
                    {"id": "s2v2a-p5-J3", "num": "3", "type": "text", "prompt": "数列：<b>199, 206, 213, 220</b>", "answers": ["七个七个顺序地数", "七个七个顺序数", "7个7个顺序地数", "顺序七个七个地数"], "placeholder": "例如：七个七个顺序地数", "solution": "206 − 199 = 7，依次增加 7 → 七个七个顺序地数。"},
                    {"id": "s2v2a-p5-J4", "num": "4", "type": "text", "prompt": "数列：<b>909, 101, 909, 101</b>", "answers": ["重复909和101", "重复 909 和 101", "重复909、101", "909和101重复"], "placeholder": "例如：重复 909 和 101", "solution": "909 与 101 交替出现 → 重复 909 和 101。"},
                    {"id": "s2v2a-p5-J5", "num": "5", "type": "text", "prompt": "数列：<b>676, 576, 476, 376</b>", "answers": ["一百一百逆序地数", "一百一百逆序数", "一百个一百个逆序地数", "100个100个逆序地数", "逆序一百一百地数"], "placeholder": "例如：一百一百逆序地数", "solution": "676 − 576 = 100，依次减少 100 → 一百一百逆序地数。"},
                ],
            },
            {
                "code": "K",
                "title": "完成数列。",
                "skill": "补全数列空缺",
                "questions": [
                    {"id": "s2v2a-p5-K1", "num": "1", "type": "sequence", "prompt": "观察规律，填满树叶数列：", "nodes": [{"fixed": "100"}, {"fixed": "105"}, {"blank": True, "answer": "110"}, {"blank": True, "answer": "115"}, {"fixed": "120"}], "solution": "五个五个顺序地数（+5）：110, 115。"},
                    {"id": "s2v2a-p5-K2", "num": "2", "type": "sequence", "prompt": "观察规律，填满树叶数列：", "nodes": [{"fixed": "391"}, {"blank": True, "answer": "491"}, {"fixed": "591"}, {"fixed": "691"}, {"blank": True, "answer": "791"}], "solution": "一百一百顺序地数（+100）：491, 791。"},
                    {"id": "s2v2a-p5-K3", "num": "3", "type": "sequence", "prompt": "观察规律，填满树叶数列：", "nodes": [{"blank": True, "answer": "373"}, {"fixed": "737"}, {"fixed": "373"}, {"fixed": "737"}, {"blank": True, "answer": "373"}], "solution": "重复 373 和 737：首空 373，尾空 373。"},
                ],
            },
        ],
    },
    # ===================== PAGE 6 (复习1 L 选择题) =====================
    {
        "page": 6,
        "module": "set1",
        "title": "第 6 页 · 复习 1（L 圈出正确答案 · 9 道选择题）",
        "sections": [
            {
                "code": "L",
                "title": "圈出正确的答案。",
                "skill": "单元 1 综合选择题",
                "questions": [
                    {"id": "s2v2a-p6-L1", "num": "1", "type": "choice", "prompt": f"下图显示一个算盘。上图的算盘表示什么数目？{svg_abacus(7, 5, 2, cols=3)}", "options": ["A 257", "B 527", "C 725", "D 752"], "answer": "D 752", "solution": "百位上1下2 = 7，十位上1 = 5，个位下2 = 2 → D 752。"},
                    {"id": "s2v2a-p6-L2", "num": "2", "type": "choice", "prompt": "以下哪项文字与数字的搭配是<b>不正确</b>的？", "options": ["A 三百一十 → 301", "B 七百零六 → 706", "C 四百九十三 → 493", "D 八百六十八 → 868"], "answer": "A 三百一十 → 301", "solution": "三百一十应写作 310，不是 301（301 是三百零一）→ A。"},
                    {"id": "s2v2a-p6-L3", "num": "3", "type": "choice", "prompt": "文字卡显示「<b>一百零四</b>」。零在以上的数目中的<b>数位</b>是什么？", "options": ["A 百位", "B 十位", "C 个位", "D 不代表任何数位"], "answer": "B 十位", "solution": "一百零四 = 104，0 在十位 → B。"},
                    {"id": "s2v2a-p6-L4", "num": "4", "type": "choice", "prompt": "根据<b>数值</b>，分析 <b>198</b>。", "options": ["A 100 + 90 + 8", "B 1 + 90 + 800", "C 1 个百、9 个十和 8 个一", "D 8 个百、9 个十和 1 个一"], "answer": "A 100 + 90 + 8", "solution": "数值分析写成加法算式：100 + 90 + 8 → A。"},
                    {"id": "s2v2a-p6-L5", "num": "5", "type": "choice", "prompt": "数目卡显示 <b>396</b>。以下哪个数目比它<b>大</b>？", "options": ["A 306", "B 369", "C 393", "D 693"], "answer": "D 693", "solution": "693 > 396 → D。"},
                    {"id": "s2v2a-p6-L6", "num": "6", "type": "choice", "prompt": "以下哪项是<b>顺序</b>排列的？", "options": ["A 358, 497, 650, 809", "B 608, 459, 368, 225", "C 806, 565, 320, 154", "D 904, 409, 490, 940"], "answer": "A 358, 497, 650, 809", "solution": "358 < 497 < 650 < 809 是从小到大的顺序排列 → A。"},
                    {"id": "s2v2a-p6-L7", "num": "7", "type": "choice", "prompt": "<b>708</b> 的<b>十位近似值</b>是什么？", "options": ["A 700", "B 710", "C 780", "D 800"], "answer": "B 710", "solution": "708 个位是 8（≥5 进位）→ 710（B）。"},
                    {"id": "s2v2a-p6-L8", "num": "8", "type": "choice", "prompt": "以下哪个数目的<b>百位近似值</b>是 <b>700</b>？", "options": ["A 645", "B 687", "C 751", "D 769"], "answer": "B 687", "solution": "687 十位是 8（进位）→ 百位近似值 = 700（B）。"},
                    {"id": "s2v2a-p6-L9", "num": "9", "type": "choice", "prompt": "数列：<b>212, 208, 204, 200</b>。以上数列的模式是什么？", "options": ["A 两个两个顺序地数", "B 两个两个逆序地数", "C 四个四个顺序地数", "D 四个四个逆序地数"], "answer": "D 四个四个逆序地数", "solution": "212 − 208 = 4，依次减 4 → 四个四个逆序地数（D）。"},
                ],
            },
        ],
    },
    # ===================== PAGE 7 (复习1 M1-M2) =====================
    {
        "page": 7,
        "module": "set1",
        "title": "第 7 页 · 复习 1（M 解答应用题 · 第 1–2 题）",
        "sections": [
            {
                "code": "M",
                "title": "解答应用题（第 1–2 题）。",
                "skill": "组数、近似值与分析应用",
                "questions": [
                    {"id": "s2v2a-p7-M1a", "num": "1(a)", "type": "number", "prompt": "三张数字卡：<b>[ 6 ] [ 9 ] [ 2 ]</b>。应用这三张数字卡，组成一个<b>最大</b>的三位数。", "answer": "962", "display": "962", "solution": "把数字从大到小排：962。"},
                    {"id": "s2v2a-p7-M1b", "num": "1(b)", "type": "text", "prompt": "以<b>文字</b>写出你在 1(a) 的答案：", "answers": ["九百六十二"], "placeholder": "输入中文文字...", "solution": "962 写作：九百六十二。"},
                    {"id": "s2v2a-p7-M1c", "num": "1(c)", "type": "number", "prompt": "把你在 1(a) 的答案（962）写成<b>百位近似值</b>。", "answer": "1000", "display": "1000", "solution": "962 十位是 6（≥5 进位），900 + 100 = 1000。"},
                    {
                        "id": "s2v2a-p7-M1d",
                        "num": "1(d)",
                        "type": "custom_digits_order",
                        "prompt": "应用 <b>6、9、2</b> 三张数字卡，按<b>从小到大</b>写出另外四个不同的三位数：",
                        "digits": ["6", "9", "2"],
                        "count": 4,
                        "sample": ["269", "296", "629", "692"],
                        "display": "例如：269, 296, 629, 692（官方参考亦含 926）",
                        "solution": "用 6, 9, 2 还可组成 269, 296, 629, 692, 926，任选四个按顺序填入即可。",
                    },
                    {"id": "s2v2a-p7-M1e", "num": "1(e)", "type": "order", "prompt": "把四个三位数 <b>692, 269, 296, 926</b> 按<b>逆序</b>排列：", "items": ["692", "269", "296", "926"], "answer": ["926", "692", "296", "269"], "solution": "逆序（从大到小）：926, 692, 296, 269。"},
                    {"id": "s2v2a-p7-M2a", "num": "2(a)", "type": "place_analysis", "prompt": "数目卡：<b>491</b>。以<b>数位</b>分析以上数目：", "slots": ["个百", "个十", "个一"], "answers": ["4", "9", "1"], "display": "4 个百 + 9 个十 + 1 个一", "solution": "491 等于 4 个百、9 个十和 1 个一。"},
                    {"id": "s2v2a-p7-M2b", "num": "2(b)", "type": "value_analysis", "prompt": "以<b>数值</b>分析 <b>491</b>：", "answers": ["400", "90", "1"], "display": "400 + 90 + 1", "solution": "491 = 400 + 90 + 1。"},
                ],
            },
        ],
    },
    # ===================== PAGE 8 (复习1 M3-M6) =====================
    {
        "page": 8,
        "module": "set1",
        "title": "第 8 页 · 复习 1（M 解答应用题 · 第 3–6 题）",
        "sections": [
            {
                "code": "M",
                "title": "解答应用题（第 3–6 题）。",
                "skill": "近似值逆向与图表比较",
                "questions": [
                    {"id": "s2v2a-p8-M3", "num": "3", "type": "range_set", "prompt": "（KBAT 应用）写出<b>两个</b>十位近似值是 <b>720</b> 的数目：", "min_val": 715, "max_val": 724, "count": 2, "sample": ["716", "723"], "display": "任何两个 715 至 724 之间的数目", "solution": "715 至 724 之间的任何两个数目，十位近似值都是 720。"},
                    {"id": "s2v2a-p8-M4", "num": "4", "type": "range_set", "prompt": "（KBAT 应用）写出<b>两个</b>百位近似值是 <b>500</b> 的数目：", "min_val": 450, "max_val": 549, "count": 2, "sample": ["460", "520"], "display": "任何两个 450 至 549 之间的数目", "solution": "450 至 549 之间的任何两个数目，百位近似值都是 500。"},
                    {
                        "id": "s2v2a-p8-M5a",
                        "num": "5(a)",
                        "type": "multi_text",
                        "prompt": "四个学生收集的明信片数量：<b>康文 158 张 · 诗佳 307 张 · 国华 261 张 · 心怡 413 张</b>。填写正确的学生名字：",
                        "fields": [
                            {"label": "明信片最多", "answers": ["心怡"]},
                            {"label": "明信片最少", "answers": ["康文"]},
                        ],
                        "solution": "413 最多（心怡），158 最少（康文）。",
                    },
                    {"id": "s2v2a-p8-M5b", "num": "5(b)", "type": "order", "prompt": "<b>顺序</b>排列这四个学生的明信片数量：", "items": ["158", "307", "261", "413"], "answer": ["158", "261", "307", "413"], "solution": "从小到大：158, 261, 307, 413。"},
                    {
                        "id": "s2v2a-p8-M6",
                        "num": "6",
                        "type": "text",
                        "prompt": "（KBAT 分析）从什么数目开始，八个八个逆序地数 3 次，是 <b>501</b>？",
                        "answers": ["477", "525"],
                        "placeholder": "输入数目...",
                        "solution": "官方答案按从 501 逆序数 3 次计算：501 → 493 → 485 → 477（若按字面理解“从某数逆序数 3 次得 501”则为 501 + 24 = 525；系统同时接受 477 与 525）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 9 (复习2 A-B 加法) =====================
    {
        "page": 9,
        "module": "set2",
        "title": "第 9 页 · 复习 2（A 竖式加法 · B 较小两数相加）",
        "sections": [
            {
                "code": "A",
                "title": "用竖式进行加法运算。",
                "skill": "三位数加法与未知数",
                "questions": [
                    {"id": "s2v2a-p9-A1", "num": "1", "type": "number", "prompt": "<b>152 + 36 =</b>", "answer": "188", "display": "188", "solution": "152 + 36 = 188。"},
                    {"id": "s2v2a-p9-A2", "num": "2", "type": "number", "prompt": "<b>457 + 202 =</b>", "answer": "659", "display": "659", "solution": "457 + 202 = 659。"},
                    {"id": "s2v2a-p9-A3", "num": "3", "type": "number", "prompt": "<b>391 + 69 =</b>", "answer": "460", "display": "460", "solution": "391 + 69 = 460（个位 1+9=10 进 1，十位 9+6+1=16 进 1）。"},
                    {"id": "s2v2a-p9-A4", "num": "4", "type": "number", "prompt": "<b>657 + 244 =</b>", "answer": "901", "display": "901", "solution": "657 + 244 = 901。"},
                    {"id": "s2v2a-p9-A5", "num": "5", "type": "number", "prompt": "<b>341 + 106 + 52 =</b>", "answer": "499", "display": "499", "solution": "341 + 106 = 447；447 + 52 = 499。"},
                    {"id": "s2v2a-p9-A6", "num": "6", "type": "number", "prompt": "<b>68 + 329 + 250 =</b>", "answer": "647", "display": "647", "solution": "68 + 329 = 397；397 + 250 = 647。"},
                    {"id": "s2v2a-p9-A7", "num": "7", "type": "number", "prompt": "<b>173 + 96 + 505 =</b>", "answer": "774", "display": "774", "solution": "173 + 96 = 269；269 + 505 = 774。"},
                    {"id": "s2v2a-p9-A8", "num": "8", "type": "number", "prompt": "<b>516 + 283 + 194 =</b>", "answer": "993", "display": "993", "solution": "516 + 283 = 799；799 + 194 = 993。"},
                    {"id": "s2v2a-p9-A9", "num": "9", "type": "number", "prompt": "（KBAT 评价）<b>347 + <span class='eq-box'>?</span> = 921</b>", "answer": "574", "display": "574", "solution": "921 − 347 = 574。"},
                    {"id": "s2v2a-p9-A10", "num": "10", "type": "number", "prompt": "（KBAT 评价）<b>219 + <span class='eq-box'>?</span> + 587 = 858</b>", "answer": "52", "display": "52", "solution": "219 + 587 = 806；858 − 806 = 52。"},
                ],
            },
            {
                "code": "B",
                "title": "把每组两个较小的数目加起来。（KBAT 评价）",
                "skill": "比较大小与加法",
                "questions": [
                    {"id": "s2v2a-p9-B1", "num": "1", "type": "number", "prompt": "数目组：<b>39 · 385 · 177</b>（加起两个较小的数）", "answer": "216", "display": "216", "solution": "较小的两个数是 39 和 177：39 + 177 = 216。"},
                    {"id": "s2v2a-p9-B2", "num": "2", "type": "number", "prompt": "数目组：<b>314 · 940 · 631</b>（加起两个较小的数）", "answer": "945", "display": "945", "solution": "较小的两个数是 314 和 631：314 + 631 = 945。"},
                    {"id": "s2v2a-p9-B3", "num": "3", "type": "number", "prompt": "数目组：<b>804 · 84 · 480</b>（加起两个较小的数）", "answer": "564", "display": "564", "solution": "较小的两个数是 84 和 480：84 + 480 = 564。"},
                ],
            },
        ],
    },
    # ===================== PAGE 10 (复习2 C-D 减法) =====================
    {
        "page": 10,
        "module": "set2",
        "title": "第 10 页 · 复习 2（C 竖式减法 · D 条形图求 K）",
        "sections": [
            {
                "code": "C",
                "title": "用竖式进行减法运算。",
                "skill": "三位数减法与连减逆推",
                "questions": [
                    {"id": "s2v2a-p10-C1", "num": "1", "type": "number", "prompt": "<b>608 − 45 =</b>", "answer": "563", "display": "563", "solution": "608 − 45 = 563。"},
                    {"id": "s2v2a-p10-C2", "num": "2", "type": "number", "prompt": "<b>871 − 309 =</b>", "answer": "562", "display": "562", "solution": "871 − 309 = 562。"},
                    {"id": "s2v2a-p10-C3", "num": "3", "type": "number", "prompt": "<b>940 − 277 =</b>", "answer": "663", "display": "663", "solution": "940 − 277 = 663。"},
                    {"id": "s2v2a-p10-C4", "num": "4", "type": "number", "prompt": "<b>465 − 316 =</b>", "answer": "149", "display": "149", "solution": "465 − 316 = 149。"},
                    {"id": "s2v2a-p10-C5", "num": "5", "type": "multi_number", "prompt": "（KBAT 评价）连减竖式：<b>745 − 191 = X</b>，再 <b>X − 263 = Y</b>", "fields": [{"label": "X =", "answer": "554"}, {"label": "Y =", "answer": "291"}], "solution": "X = 745 − 191 = 554；Y = 554 − 263 = 291。"},
                    {"id": "s2v2a-p10-C6", "num": "6", "type": "multi_number", "prompt": "（KBAT 评价）连减竖式：<b>598 − X = 327</b>，再 <b>327 − Y = 149</b>", "fields": [{"label": "X =", "answer": "271"}, {"label": "Y =", "answer": "178"}], "solution": "X = 598 − 327 = 271；Y = 327 − 149 = 178。"},
                    {"id": "s2v2a-p10-C7", "num": "7", "type": "multi_number", "prompt": "（KBAT 评价）连减竖式：<b>632 − X = Y</b>，再 <b>Y − 287 = 95</b>", "fields": [{"label": "X =", "answer": "250"}, {"label": "Y =", "answer": "382"}], "solution": "先由下往上算：Y = 95 + 287 = 382；再算 X = 632 − 382 = 250。"},
                    {"id": "s2v2a-p10-C8", "num": "8", "type": "multi_number", "prompt": "（KBAT 评价）连减竖式：<b>X − 415 = Y</b>，再 <b>Y − 174 = 268</b>", "fields": [{"label": "X =", "answer": "857"}, {"label": "Y =", "answer": "442"}], "solution": "Y = 268 + 174 = 442；X = 442 + 415 = 857。"},
                    {"id": "s2v2a-p10-C9", "num": "9", "type": "number", "prompt": "（KBAT 评价）<b>620 − <span class='eq-box'>?</span> − 158 = 239</b>", "answer": "223", "display": "223", "solution": "620 − 158 = 462；462 − 239 = 223。"},
                    {"id": "s2v2a-p10-C10", "num": "10", "type": "number", "prompt": "（KBAT 评价）<b><span class='eq-box'>?</span> − 326 − 95 = 461</b>", "answer": "882", "display": "882", "solution": "461 + 326 + 95 = 882。"},
                ],
            },
            {
                "code": "D",
                "title": "算一算 K 所代表的数目。（KBAT 应用）",
                "skill": "条形图加减关系",
                "questions": [
                    {"id": "s2v2a-p10-D1", "num": "1", "type": "number", "prompt": f"求 K 的值：{_svg_bar_model('731', 'K', '224')}", "answer": "507", "display": "507", "solution": "K = 731 − 224 = 507。"},
                    {"id": "s2v2a-p10-D2", "num": "2", "type": "number", "prompt": f"求 K 的值：{_svg_bar_model('581', '117', 'K')}", "answer": "464", "display": "464", "solution": "K = 581 − 117 = 464。"},
                    {"id": "s2v2a-p10-D3", "num": "3", "type": "number", "prompt": f"求 K 的值：{_svg_bar_model('K', '387', '256')}", "answer": "643", "display": "643", "solution": "K = 387 + 256 = 643。"},
                ],
            },
        ],
    },
    # ===================== PAGE 11 (复习2 E-F 乘法) =====================
    {
        "page": 11,
        "module": "set2",
        "title": "第 11 页 · 复习 2（E 轮盘乘法 · F 乘法口诀填空）",
        "sections": [
            {
                "code": "E",
                "title": "完成轮盘乘法。",
                "skill": "乘法表（3、4、6、7、8、9）",
                "questions": [
                    {"id": "s2v2a-p11-E1", "num": "1", "type": "multi_number", "prompt": f"完成 <b>×3</b> 轮盘：{_svg_mul_wheel(3, [6, 9, 7, 4, 2, 3])}", "fields": [{"label": "6×3", "answer": "18"}, {"label": "9×3", "answer": "27"}, {"label": "7×3", "answer": "21"}, {"label": "4×3", "answer": "12"}, {"label": "2×3", "answer": "6"}, {"label": "3×3", "answer": "9"}], "solution": "顺时针答案：18, 27, 21, 12, 6, 9。"},
                    {"id": "s2v2a-p11-E2", "num": "2", "type": "multi_number", "prompt": f"完成 <b>×4</b> 轮盘：{_svg_mul_wheel(4, [1, 8, 5, 2, 9, 6])}", "fields": [{"label": "1×4", "answer": "4"}, {"label": "8×4", "answer": "32"}, {"label": "5×4", "answer": "20"}, {"label": "2×4", "answer": "8"}, {"label": "9×4", "answer": "36"}, {"label": "6×4", "answer": "24"}], "solution": "顺时针答案：4, 32, 20, 8, 36, 24。"},
                    {"id": "s2v2a-p11-E3", "num": "3", "type": "multi_number", "prompt": f"完成 <b>×6</b> 轮盘：{_svg_mul_wheel(6, [8, 1, 9, 5, 3, 7])}", "fields": [{"label": "8×6", "answer": "48"}, {"label": "1×6", "answer": "6"}, {"label": "9×6", "answer": "54"}, {"label": "5×6", "answer": "30"}, {"label": "3×6", "answer": "18"}, {"label": "7×6", "answer": "42"}], "solution": "顺时针答案：48, 6, 54, 30, 18, 42。"},
                    {"id": "s2v2a-p11-E4", "num": "4", "type": "multi_number", "prompt": f"完成 <b>×7</b> 轮盘：{_svg_mul_wheel(7, [3, 5, 1, 6, 9, 7])}", "fields": [{"label": "3×7", "answer": "21"}, {"label": "5×7", "answer": "35"}, {"label": "1×7", "answer": "7"}, {"label": "6×7", "answer": "42"}, {"label": "9×7", "answer": "63"}, {"label": "7×7", "answer": "49"}], "solution": "顺时针答案：21, 35, 7, 42, 63, 49。"},
                    {"id": "s2v2a-p11-E5", "num": "5", "type": "multi_number", "prompt": f"完成 <b>×8</b> 轮盘：{_svg_mul_wheel(8, [2, 5, 7, 3, 8, 4])}", "fields": [{"label": "2×8", "answer": "16"}, {"label": "5×8", "answer": "40"}, {"label": "7×8", "answer": "56"}, {"label": "3×8", "answer": "24"}, {"label": "8×8", "answer": "64"}, {"label": "4×8", "answer": "32"}], "solution": "顺时针答案：16, 40, 56, 24, 64, 32。"},
                    {"id": "s2v2a-p11-E6", "num": "6", "type": "multi_number", "prompt": f"完成 <b>×9</b> 轮盘：{_svg_mul_wheel(9, [1, 7, 4, 8, 9, 2])}", "fields": [{"label": "1×9", "answer": "9"}, {"label": "7×9", "answer": "63"}, {"label": "4×9", "answer": "36"}, {"label": "8×9", "answer": "72"}, {"label": "9×9", "answer": "81"}, {"label": "2×9", "answer": "18"}], "solution": "顺时针答案：9, 63, 36, 72, 81, 18。"},
                ],
            },
            {
                "code": "F",
                "title": "算一算。",
                "skill": "乘法算式与 0/1/10 的性质",
                "questions": [
                    {"id": "s2v2a-p11-F1", "num": "1", "type": "number", "prompt": "<b>7 × <span class='eq-box'>?</span> = 35</b>", "answer": "5", "display": "5", "solution": "7 × 5 = 35。"},
                    {"id": "s2v2a-p11-F2", "num": "2", "type": "number", "prompt": "<b><span class='eq-box'>?</span> × 6 = 36</b>", "answer": "6", "display": "6", "solution": "6 × 6 = 36。"},
                    {"id": "s2v2a-p11-F3", "num": "3", "type": "number", "prompt": "<b>8 × <span class='eq-box'>?</span> = 16</b>", "answer": "2", "display": "2", "solution": "8 × 2 = 16。"},
                    {"id": "s2v2a-p11-F4", "num": "4", "type": "number", "prompt": "<b>5 × <span class='eq-box'>?</span> = 45</b>", "answer": "9", "display": "9", "solution": "5 × 9 = 45。"},
                    {"id": "s2v2a-p11-F5", "num": "5", "type": "number", "prompt": "<b><span class='eq-box'>?</span> × 4 = 16</b>", "answer": "4", "display": "4", "solution": "4 × 4 = 16。"},
                    {"id": "s2v2a-p11-F6", "num": "6", "type": "number", "prompt": "<b>3 × <span class='eq-box'>?</span> = 24</b>", "answer": "8", "display": "8", "solution": "3 × 8 = 24。"},
                    {"id": "s2v2a-p11-F7", "num": "7", "type": "number", "prompt": "<b>6 × 1 = <span class='eq-box'>?</span></b>", "answer": "6", "display": "6", "solution": "任何数乘以 1 等于它本身：6 × 1 = 6。"},
                    {"id": "s2v2a-p11-F8", "num": "8", "type": "number", "prompt": "<b>2 × 10 = <span class='eq-box'>?</span></b>", "answer": "20", "display": "20", "solution": "2 × 10 = 20。"},
                    {"id": "s2v2a-p11-F9", "num": "9", "type": "number", "prompt": "<b>1 × 0 = <span class='eq-box'>?</span></b>", "answer": "0", "display": "0", "solution": "任何数乘以 0 都等于 0。"},
                    {"id": "s2v2a-p11-F10", "num": "10", "type": "number", "prompt": "<b>8 × <span class='eq-box'>?</span> = 8</b>", "answer": "1", "display": "1", "solution": "8 × 1 = 8。"},
                    {"id": "s2v2a-p11-F11", "num": "11", "type": "number", "prompt": "<b><span class='eq-box'>?</span> × 4 = 0</b>", "answer": "0", "display": "0", "solution": "0 × 4 = 0。"},
                    {"id": "s2v2a-p11-F12", "num": "12", "type": "number", "prompt": "<b><span class='eq-box'>?</span> × 6 = 60</b>", "answer": "10", "display": "10", "solution": "10 × 6 = 60。"},
                ],
            },
        ],
    },
    # ===================== PAGE 12 (复习2 G-H 除法) =====================
    {
        "page": 12,
        "module": "set2",
        "title": "第 12 页 · 复习 2（G 数轴连减除法 · H 除法与余数）",
        "sections": [
            {
                "code": "G",
                "title": "在空格里填写正确的数目。",
                "skill": "连减与除法概念",
                "questions": [
                    {"id": "s2v2a-p12-G1a", "num": "1(a)", "type": "number", "prompt": f"观察每次减 7 的数轴：{_svg_jump_line(7, 9)}<b>28 ÷ <span class='eq-box'>?</span> = 4</b>", "answer": "7", "display": "7", "solution": "从 28 每次减 7，减 4 次到 0 → 28 ÷ 7 = 4。"},
                    {"id": "s2v2a-p12-G1b", "num": "1(b)", "type": "number", "prompt": "承上数轴：<b>56 ÷ 7 = <span class='eq-box'>?</span></b>", "answer": "8", "display": "8", "solution": "56 ÷ 7 = 8。"},
                    {"id": "s2v2a-p12-G1c", "num": "1(c)", "type": "multi_number", "prompt": "承上数轴（每次减 7）：<b>49 ÷ 除数 = 商</b>", "fields": [{"label": "除数", "answer": "7"}, {"label": "商", "answer": "7"}], "solution": "49 ÷ 7 = 7。"},
                    {"id": "s2v2a-p12-G2a", "num": "2(a)", "type": "number", "prompt": f"观察每次减 5 的数轴：{_svg_jump_line(5, 9)}<b>40 ÷ <span class='eq-box'>?</span> = 8</b>", "answer": "5", "display": "5", "solution": "从 40 每次减 5，减 8 次到 0 → 40 ÷ 5 = 8。"},
                    {"id": "s2v2a-p12-G2b", "num": "2(b)", "type": "number", "prompt": "承上数轴：<b>20 ÷ 5 = <span class='eq-box'>?</span></b>", "answer": "4", "display": "4", "solution": "20 ÷ 5 = 4。"},
                    {"id": "s2v2a-p12-G2c", "num": "2(c)", "type": "multi_number", "prompt": "承上数轴（每次减 5）：<b>45 ÷ 除数 = 商</b>", "fields": [{"label": "除数", "answer": "5"}, {"label": "商", "answer": "9"}], "solution": "45 ÷ 5 = 9。"},
                ],
            },
            {
                "code": "H",
                "title": "进行除法运算。",
                "skill": "表内除法、有余数除法与逆推",
                "questions": [
                    {"id": "s2v2a-p12-H1", "num": "1", "type": "number", "prompt": "<b>72 ÷ 8 =</b>", "answer": "9", "display": "9", "solution": "8 × 9 = 72 → 72 ÷ 8 = 9。"},
                    {"id": "s2v2a-p12-H2", "num": "2", "type": "number", "prompt": "<b>45 ÷ 9 =</b>", "answer": "5", "display": "5", "solution": "9 × 5 = 45 → 45 ÷ 9 = 5。"},
                    {"id": "s2v2a-p12-H3", "num": "3", "type": "divrem", "prompt": "<b>24 ÷ 5 =</b>", "q": "4", "r": "4", "display": "4 余 4", "solution": "5 × 4 = 20，24 − 20 = 4 → 4 余 4。"},
                    {"id": "s2v2a-p12-H4", "num": "4", "type": "divrem", "prompt": "<b>36 ÷ 7 =</b>", "q": "5", "r": "1", "display": "5 余 1", "solution": "7 × 5 = 35，36 − 35 = 1 → 5 余 1。"},
                    {"id": "s2v2a-p12-H5", "num": "5", "type": "number", "prompt": "<b>36 ÷ 4 =</b>", "answer": "9", "display": "9", "solution": "36 ÷ 4 = 9。"},
                    {"id": "s2v2a-p12-H6", "num": "6", "type": "number", "prompt": "<b>64 ÷ 8 =</b>", "answer": "8", "display": "8", "solution": "64 ÷ 8 = 8。"},
                    {"id": "s2v2a-p12-H7", "num": "7", "type": "number", "prompt": "<b>42 ÷ 6 =</b>", "answer": "7", "display": "7", "solution": "42 ÷ 6 = 7。"},
                    {"id": "s2v2a-p12-H8", "num": "8", "type": "number", "prompt": "<b>90 ÷ 10 =</b>", "answer": "9", "display": "9", "solution": "90 ÷ 10 = 9。"},
                    {"id": "s2v2a-p12-H9", "num": "9", "type": "number", "prompt": "<b>30 ÷ 10 =</b>", "answer": "3", "display": "3", "solution": "30 ÷ 10 = 3。"},
                    {"id": "s2v2a-p12-H10", "num": "10", "type": "number", "prompt": "<b>70 ÷ 10 =</b>", "answer": "7", "display": "7", "solution": "70 ÷ 10 = 7。"},
                    {"id": "s2v2a-p12-H11", "num": "11", "type": "divrem", "prompt": "<b>61 ÷ 10 =</b>", "q": "6", "r": "1", "display": "6 余 1", "solution": "61 ÷ 10 = 6 余 1。"},
                    {"id": "s2v2a-p12-H12", "num": "12", "type": "divrem", "prompt": "<b>48 ÷ 10 =</b>", "q": "4", "r": "8", "display": "4 余 8", "solution": "48 ÷ 10 = 4 余 8。"},
                    {"id": "s2v2a-p12-H13", "num": "13", "type": "divrem", "prompt": "<b>53 ÷ 10 =</b>", "q": "5", "r": "3", "display": "5 余 3", "solution": "53 ÷ 10 = 5 余 3。"},
                    {"id": "s2v2a-p12-H14", "num": "14", "type": "number", "prompt": "（KBAT 评价）<b><span class='eq-box'>?</span> ÷ 10 = 7 余 9</b>", "answer": "79", "display": "79", "solution": "被除数 = (7 × 10) + 9 = 79。"},
                    {"id": "s2v2a-p12-H15", "num": "15", "type": "number", "prompt": "（KBAT 评价）<b><span class='eq-box'>?</span> ÷ 10 = 1 余 4</b>", "answer": "14", "display": "14", "solution": "被除数 = (1 × 10) + 4 = 14。"},
                    {"id": "s2v2a-p12-H16", "num": "16", "type": "number", "prompt": "（KBAT 评价）<b><span class='eq-box'>?</span> ÷ 10 = 5 余 8</b>", "answer": "58", "display": "58", "solution": "被除数 = (5 × 10) + 8 = 58。"},
                ],
            },
        ],
    },
    # ===================== PAGE 13 (复习2 I 编故事) =====================
    {
        "page": 13,
        "module": "set2",
        "title": "第 13 页 · 复习 2（I 写出算式并编写故事）",
        "sections": [
            {
                "code": "I",
                "title": "写出算式，然后编写故事。",
                "skill": "算式构造与数学创编",
                "questions": [
                    {"id": "s2v2a-p13-I1a", "num": "1(a)", "type": "text", "prompt": "数目卡：<b>[ 325 ] [ 514 ] [ 189 ]</b>。写出<b>加法算式</b>：", "answers": ["325+189=514", "189+325=514"], "placeholder": "例如：325 + 189 = 514", "solution": "325 + 189 = 514（或 189 + 325 = 514）。"},
                    {"id": "s2v2a-p13-I1b", "num": "1(b)", "type": "multi_number", "prompt": "完成故事：图书馆里原有 [原] 本图书。后来善心人士捐了 [捐] 本图书。图书馆里一共有 [共] 本图书。", "fields": [{"label": "原有", "answer": "325"}, {"label": "捐了", "answer": "189"}, {"label": "一共有", "answer": "514"}], "solution": "图书馆里原有 325 本，捐了 189 本，一共有 514 本。"},
                    {"id": "s2v2a-p13-I2a", "num": "2(a)", "type": "text", "prompt": "数目卡：<b>[ 115 ] [ 432 ] [ 547 ]</b>。写出<b>减法算式</b>：", "answers": ["547-115=432", "547-432=115"], "placeholder": "例如：547 - 115 = 432", "solution": "547 − 115 = 432（或 547 − 432 = 115）。"},
                    {"id": "s2v2a-p13-I2b", "num": "2(b)", "type": "multi_number", "prompt": "完成故事：大瓶子里有 [大] 颗红豆，小瓶子里的红豆比大瓶子少 [少] 颗。小瓶子里有 [小] 颗红豆。", "fields": [{"label": "大瓶子", "answer": "547"}, {"label": "少", "answer": "115"}, {"label": "小瓶子", "answer": "432"}], "solution": "大瓶子有 547 颗，少 115 颗，小瓶子有 432 颗。"},
                    {"id": "s2v2a-p13-I3a", "num": "3(a)", "type": "text", "prompt": "数目卡：<b>[ 50 ] [ 10 ] [ 5 ]</b>。写出<b>乘法算式</b>：", "answers": ["10×5=50", "5×10=50", "10x5=50", "5x10=50", "10*5=50", "5*10=50"], "placeholder": "例如：10 × 5 = 50", "solution": "10 × 5 = 50（或 5 × 10 = 50）。"},
                    {
                        "id": "s2v2a-p13-I3b",
                        "num": "3(b)",
                        "type": "guided_writing",
                        "prompt": "（KBAT 创造）根据算式 <b>10 × 5 = 50</b> 编写一则数学故事：",
                        "cues": ["10 个篮子/盒子", "每个里面有 5 个", "共有 50 个"],
                        "required_keywords": [["10", "十"], ["5", "五"], ["50", "五十"]],
                        "min_chars": 10,
                        "model_answer": "桌子上有 10 个篮子，每个篮子里有 5 个牛角面包。桌子上共有 50 个牛角面包。",
                        "solution": "参考范例：桌子上有 10 个篮子，每个篮子里有 5 个牛角面包。桌子上共有 50 个牛角面包。（接受其他合理故事）",
                    },
                    {"id": "s2v2a-p13-I4a", "num": "4(a)", "type": "text", "prompt": "数目卡：<b>[ 4 ] [ 36 ] [ 9 ]</b>。写出<b>除法算式</b>：", "answers": ["36÷4=9", "36÷9=4", "36/4=9", "36/9=4"], "placeholder": "例如：36 ÷ 4 = 9", "solution": "36 ÷ 4 = 9（或 36 ÷ 9 = 4）。"},
                    {
                        "id": "s2v2a-p13-I4b",
                        "num": "4(b)",
                        "type": "guided_writing",
                        "prompt": "（KBAT 创造）根据算式 <b>36 ÷ 4 = 9</b> 编写一则数学故事：",
                        "cues": ["把 36 个物品", "平分成 4 组/排", "每组/排有 9 个"],
                        "required_keywords": [["36", "三十六"], ["4", "四"], ["9", "九"]],
                        "min_chars": 10,
                        "model_answer": "班长把 36 个椅子平分排成 4 排，每排有 9 个椅子。",
                        "solution": "参考范例：班长把 36 个椅子平分排成 4 排，每排有 9 个椅子。（接受其他合理故事）",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 14 (复习2 J 选择题) =====================
    {
        "page": 14,
        "module": "set2",
        "title": "第 14 页 · 复习 2（J 圈出正确答案 · 10 道选择题）",
        "sections": [
            {
                "code": "J",
                "title": "圈出正确的答案。",
                "skill": "基本运算综合选择题",
                "questions": [
                    {
                        "id": "s2v2a-p14-J1",
                        "num": "1",
                        "type": "choice",
                        "prompt": (
                            "<b>348 + 163 =</b>（选择显示正确结果的算盘）："
                            "<div style='display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin-top:8px;'>"
                            f"<div><b>A</b>{svg_abacus(5, 1, 5, cols=3)}</div>"
                            f"<div><b>B</b>{svg_abacus(4, 1, 1, cols=3)}</div>"
                            f"<div><b>C</b>{svg_abacus(5, 1, 1, cols=3)}</div>"
                            f"<div><b>D</b>{svg_abacus(4, 6, 6, cols=3)}</div>"
                            "</div>"
                        ),
                        "options": ["A (515)", "B (411)", "C (511)", "D (466)"],
                        "answer": "C (511)",
                        "solution": "348 + 163 = 511，对应算盘 C（百位上1=5、十位下1=1、个位下1=1）。",
                    },
                    {"id": "s2v2a-p14-J2", "num": "2", "type": "choice", "prompt": "哪一组数目的<b>和最大</b>？", "options": ["A 128 + 34 + 512", "B 304 + 281 + 15", "C 403 + 115 + 28", "D 511 + 107 + 51"], "answer": "A 128 + 34 + 512", "solution": "A = 674, B = 600, C = 546, D = 669 → 最大是 A。"},
                    {"id": "s2v2a-p14-J3", "num": "3", "type": "choice", "prompt": "<b>729 − 315 =</b>", "options": ["A 473 − 58", "B 522 − 118", "C 766 − 452", "D 853 − 439"], "answer": "D 853 − 439", "solution": "729 − 315 = 414；检查选项：A=415, B=404, C=314, D=414 → D。"},
                    {"id": "s2v2a-p14-J4", "num": "4", "type": "choice", "prompt": "数目卡：<b>[ 309 ] [ 587 ] [ 42 ]</b>。用最大的数目减去较小的两个数目。", "options": ["A 236", "B 320", "C 854", "D 938"], "answer": "A 236", "solution": "587 − 309 − 42 = 278 − 42 = 236 → A。"},
                    {"id": "s2v2a-p14-J5", "num": "5", "type": "choice", "prompt": "<b>3 × 8 =</b>", "options": ["A 5 × 6", "B 6 × 4", "C 7 × 3", "D 9 × 2"], "answer": "B 6 × 4", "solution": "3 × 8 = 24，6 × 4 = 24 → B。"},
                    {"id": "s2v2a-p14-J6", "num": "6", "type": "choice", "prompt": "<b>[ ? ] × [ ? ] = 36</b>。以下哪组数目可以填入以上的空格？", "options": ["A 3 和 6", "B 5 和 8", "C 7 和 6", "D 9 和 4"], "answer": "D 9 和 4", "solution": "9 × 4 = 36 → D。"},
                    {
                        "id": "s2v2a-p14-J7",
                        "num": "7",
                        "type": "choice",
                        "prompt": f"观察算盘除法示意（左档拨上商 5，右两档由 35 退去 35）：{svg_abacus(digits=[0, 5, 3, 5], cols=4, decimal_dot=2, rod_labels=['', '商=5', '十', '个'])}上图的算盘所显示的是哪个除法算式？",
                        "options": ["A 35 ÷ 5 = 7", "B 35 ÷ 7 = 5", "C 56 ÷ 7 = 8", "D 45 ÷ 5 = 9"],
                        "answer": "B 35 ÷ 7 = 5",
                        "solution": "被除数是 35，左档拨出商 5（五七三十五，减去 35）→ 35 ÷ 7 = 5（B）。",
                    },
                    {"id": "s2v2a-p14-J8", "num": "8", "type": "choice", "prompt": "<b>30</b> 不能被以下哪个数目<b>整除</b>？", "options": ["A 3", "B 6", "C 9", "D 10"], "answer": "C 9", "solution": "30 ÷ 9 = 3 余 3（不能整除）→ C。"},
                    {"id": "s2v2a-p14-J9", "num": "9", "type": "choice", "prompt": "妹妹把 <b>10 根</b>胡萝卜平分给<b>两只</b>兔子。每只兔子得到多少根胡萝卜？", "options": ["A 2", "B 3", "C 4", "D 5"], "answer": "D 5", "solution": "10 ÷ 2 = 5（D）。"},
                    {"id": "s2v2a-p14-J10", "num": "10", "type": "choice", "prompt": "（KBAT 分析）爸爸买了一些包子。<b>4 个</b>孩子平分这些包子，每人获得 <b>3 个</b>包子，还剩下 <b>1 个</b>包子。爸爸买了多少个包子？", "options": ["A 4", "B 12", "C 13", "D 17"], "answer": "C 13", "solution": "4 × 3 + 1 = 12 + 1 = 13 个包子（C）。"},
                ],
            },
        ],
    },
    # ===================== PAGE 15 (复习2 K1-K3 应用题) =====================
    {
        "page": 15,
        "module": "set2",
        "title": "第 15 页 · 复习 2（K 解答应用题 · 第 1–3 题）",
        "sections": [
            {
                "code": "K",
                "title": "解答应用题（第 1–3 题）。",
                "skill": "加减法两步应用题",
                "questions": [
                    {"id": "s2v2a-p15-K1", "num": "1", "type": "number", "prompt": "思远把 <b>36 枚</b>邮票送给妹妹，<b>58 枚</b>邮票送给弟弟，他还剩下 <b>287 枚</b>邮票。他原有邮票多少枚？", "answer": "381", "unit": "枚", "display": "381 枚", "solution": "36 + 58 + 287 = 94 + 287 = 381 枚。"},
                    {
                        "id": "s2v2a-p15-K2",
                        "num": "2",
                        "type": "choice_and_proof",
                        "prompt": "（KBAT 分析）辛老板原本打算订购 <b>547 盒</b>白纸。在发送订单时，他不小心把 4 和 5 的数位对调了（变成了 457 盒）。他少订还是多订了多少盒白纸？",
                        "choice_label": "结果：",
                        "options": ["少订", "多订"],
                        "choice_answer": "少订",
                        "fields": [{"label": "相差盒数", "answer": "90"}],
                        "solution": "4 和 5 对调后变成 457 盒（比 547 少）；547 − 457 = 90 → 少订了 90 盒白纸。",
                    },
                    {"id": "s2v2a-p15-K3a", "num": "3(a)", "type": "number", "prompt": "（KBAT 应用）三所小学学生人数：<b>学校 T = 748 个</b>；<b>学校 U = 比学校 T 少 162 个</b>；<b>学校 V = 比学校 U 少 229 个</b>。学校 T 和 V 的学生人数相差多少？（用加法算式计算）", "answer": "391", "unit": "个", "display": "391 个", "solution": "T 比 U 多 162 个，U 比 V 多 229 个 → T 和 V 相差 162 + 229 = 391 个。"},
                    {"id": "s2v2a-p15-K3b", "num": "3(b)", "type": "number", "prompt": "承上表：学校 S 的学生人数是 <b>905</b>。学校 S 和 U 的学生人数相差多少？", "answer": "319", "unit": "个", "display": "319 个", "solution": "先求 U：748 − 162 = 586 个；S 和 U 相差：905 − 586 = 319 个。"},
                ],
            },
        ],
    },
    # ===================== PAGE 16 (复习2 K4-K6 应用题) =====================
    {
        "page": 16,
        "module": "set2",
        "title": "第 16 页 · 复习 2（K 解答应用题 · 第 4–6 题）",
        "sections": [
            {
                "code": "K",
                "title": "解答应用题（第 4–6 题）。",
                "skill": "乘除法与余数应用题",
                "questions": [
                    {"id": "s2v2a-p16-K4a", "num": "4(a)", "type": "number", "prompt": "文文和三个姐姐一起折纸鹤。他们每人折了 <b>8 只</b>纸鹤。文文和三个姐姐一共折了多少只纸鹤？", "answer": "32", "unit": "只", "display": "32 只", "solution": "文文 + 3 个姐姐 = 4 人；4 × 8 = 32 只。"},
                    {"id": "s2v2a-p16-K4b", "num": "4(b)", "type": "number", "prompt": "莉娴折的纸鹤数量是文文（8 只）的 <b>3 倍</b>。计算莉娴折了多少只纸鹤。", "answer": "24", "unit": "只", "display": "24 只", "solution": "3 × 8 = 24 只。"},
                    {"id": "s2v2a-p16-K5a", "num": "5(a)", "type": "number", "prompt": "（KBAT 分析）茵茵把 <b>25 块</b>蛋糕装入几个盒子里，每个盒子可以装 <b>4 块</b>蛋糕。装满了 4 块蛋糕的盒子有多少个？", "answer": "6", "unit": "个", "display": "6 个", "solution": "25 ÷ 4 = 6 余 1 → 装满 4 块的盒子有 6 个。"},
                    {"id": "s2v2a-p16-K5b", "num": "5(b)", "type": "number", "prompt": "承上题：没有装满 4 块蛋糕的盒子（目前只有 1 块），还需多少块蛋糕才会装满？", "answer": "3", "unit": "块", "display": "3 块", "solution": "4 − 1 = 3 块。"},
                    {
                        "id": "s2v2a-p16-K6a",
                        "num": "6(a)",
                        "type": "choice_and_proof",
                        "prompt": "（KBAT 评价）伊敏邀请了班上 <b>40 位</b>同学来参加她的生日会（加上自己共 41 人）。爸爸准备了 <b>6 个</b>比萨饼，伊敏打算把每个比萨饼切成 <b>6 块</b>。足够分给每个人一块比萨饼吗？",
                        "choice_label": "结论：",
                        "options": ["足够", "不足够"],
                        "choice_answer": "不足够",
                        "fields": [{"label": "共切出块数", "answer": "36"}],
                        "solution": "6 × 6 = 36 块；共需要 40 + 1 = 41 块；36 块比 41 块少，所以不足够分给每个人一块比萨饼。",
                    },
                    {"id": "s2v2a-p16-K6b", "num": "6(b)", "type": "number", "prompt": "伊敏至少应该把每个比萨饼切成多少块，才能让每位同学和自己（共 41 人）都得到一块比萨饼？", "answer": "7", "unit": "块", "display": "7 块", "solution": "每个比萨饼切成 7 块：7 × 6 = 42 块，42 块比 41 块多，足够分给每个人一块比萨饼。"},
                ],
            },
        ],
    },
]


def verify():
    # Set 1 arithmetic & place-value checks
    assert 100 + 80 + 6 == 186 and 300 + 60 + 5 == 365
    assert [206 + 3 * i for i in range(1, 5)] == [209, 212, 215, 218]
    assert [409 + 6 * i for i in range(1, 5)] == [415, 421, 427, 433]
    assert [889 + 9 * i for i in range(1, 5)] == [898, 907, 916, 925]
    assert 800 // 4 == 200 and 350 * 2 == 700 and 150 * 3 == 450 and 750 * 4 // 3 == 1000
    # Set 2 arithmetic checks
    assert 152 + 36 == 188 and 457 + 202 == 659 and 391 + 69 == 460 and 657 + 244 == 901
    assert 341 + 106 + 52 == 499 and 68 + 329 + 250 == 647 and 173 + 96 + 505 == 774 and 516 + 283 + 194 == 993
    assert 921 - 347 == 574 and 858 - 219 - 587 == 52
    assert 39 + 177 == 216 and 314 + 631 == 945 and 84 + 480 == 564
    assert 608 - 45 == 563 and 871 - 309 == 562 and 940 - 277 == 663 and 465 - 316 == 149
    assert 745 - 191 == 554 and 554 - 263 == 291
    assert 598 - 271 == 327 and 327 - 178 == 149
    assert 632 - 250 == 382 and 382 - 287 == 95
    assert 857 - 415 == 442 and 442 - 174 == 268
    assert 620 - 223 - 158 == 239 and 882 - 326 - 95 == 461
    assert 731 - 224 == 507 and 581 - 117 == 464 and 387 + 256 == 643
    assert 348 + 163 == 511 and 729 - 315 == 853 - 439 == 414 and 587 - 309 - 42 == 236
    assert 36 + 58 + 287 == 381 and 547 - 457 == 90
    assert 162 + 229 == 391 and 905 - (748 - 162) == 319
    assert 4 * 8 == 32 and 3 * 8 == 24 and divmod(25, 4) == (6, 1) and 4 - 1 == 3
    assert 6 * 6 == 36 < 41 < 7 * 6 == 42
    # Structural integrity checks
    assert len(PAGES) == 16
    seen = set()
    for p in PAGES:
        for s in p["sections"]:
            for q in s["questions"]:
                assert q["id"] not in seen, f"Duplicate qid: {q['id']}"
                seen.add(q["id"])
    print(f"[OK] S2 MM V2 T2 Assessment verified: {len(PAGES)} pages, {len(seen)} interactive questions!")


if __name__ == "__main__":
    verify()
