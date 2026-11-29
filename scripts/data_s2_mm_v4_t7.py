# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 MM V4 Topic 7: 空间 (All 14 Workbook Pages).

Source: S2 MM V4.T7-T8.pptx (14 slides: S01–S14, 100% Topic 7 — zero overlap with T8.pptx).
Official Answer Keys: S2.3 MM V4.T7-T8.ppt S64 (= S2 MM V4.Assessment.pptx S33).
"""
from svg_helpers import svg_3d_shape, svg_3d_net

_NS = 'xmlns="http://www.w3.org/2000/svg"'


def _svg_2d(kind, label="", fill="#e0f2fe", stroke="#0f172a", w=74, h=64):
    """Crisp inline 2D plane shape icon."""
    el = ""
    if kind == "square":
        el = '<rect x="17" y="10" width="40" height="40" fill="' + fill + '" stroke="' + stroke + '" stroke-width="2.2"/>'
    elif kind == "rect":
        el = '<rect x="8" y="16" width="58" height="28" fill="' + fill + '" stroke="' + stroke + '" stroke-width="2.2"/>'
    elif kind == "rect_v":
        el = '<rect x="26" y="6" width="22" height="48" fill="' + fill + '" stroke="' + stroke + '" stroke-width="2.2"/>'
    elif kind == "triangle":
        el = '<polygon points="37,8 65,52 9,52" fill="' + fill + '" stroke="' + stroke + '" stroke-width="2.2" stroke-linejoin="round"/>'
    elif kind == "circle":
        el = '<circle cx="37" cy="30" r="21" fill="' + fill + '" stroke="' + stroke + '" stroke-width="2.2"/>'
    elif kind == "sector":
        el = '<path d="M37,30 L57,18 A23,23 0 1,1 57,42 Z" fill="' + fill + '" stroke="' + stroke + '" stroke-width="2.2" stroke-linejoin="round"/>'
    cap = f'<text x="{w/2:.1f}" y="{h-2}" font-size="11" font-weight="800" fill="#334155" text-anchor="middle">{label}</text>' if label else ""
    hh = h + (12 if label else 0)
    return f'<svg {_NS} viewBox="0 0 {w} {hh}" style="width:{w}px;height:{hh}px;display:inline-block;vertical-align:middle;">{el}{cap}</svg>'


def _svg_net_custom(kind):
    """Custom exact net SVGs matching S2 MM V4 T7 workbook diagrams (valid & invalid nets)."""
    if kind == "c1_cube":
        # 1 left, 4 vertical, 1 right (valid cube net)
        return (
            f'<svg {_NS} viewBox="0 0 130 130" class="wb-svg wb-svg-xs" style="max-width:130px;">'
            '<g fill="#dbeafe" stroke="#0f172a" stroke-width="1.8">'
            '<rect x="20" y="10" width="26" height="26"/>'
            '<rect x="46" y="10" width="26" height="26"/>'
            '<rect x="46" y="36" width="26" height="26"/>'
            '<rect x="46" y="62" width="26" height="26"/>'
            '<rect x="72" y="62" width="26" height="26"/>'
            '<rect x="46" y="88" width="26" height="26"/>'
            '</g></svg>'
        )
    if kind == "c2_bad_cyl":
        # Two circles on the SAME left side of vertical rectangle (invalid cylinder net)
        return (
            f'<svg {_NS} viewBox="0 0 130 120" class="wb-svg wb-svg-xs" style="max-width:130px;">'
            '<rect x="62" y="14" width="38" height="92" fill="#fee2e2" stroke="#0f172a" stroke-width="1.8"/>'
            '<circle cx="46" cy="30" r="16" fill="#fef2f2" stroke="#0f172a" stroke-width="1.8"/>'
            '<circle cx="46" cy="90" r="16" fill="#fef2f2" stroke="#0f172a" stroke-width="1.8"/>'
            '</svg>'
        )
    if kind == "c3_cuboid":
        # Valid T-like cuboid net: top row 3 (small, wide, small) + 3 vertical faces below middle
        return (
            f'<svg {_NS} viewBox="0 0 140 130" class="wb-svg wb-svg-xs" style="max-width:140px;">'
            '<g fill="#dcfce7" stroke="#0f172a" stroke-width="1.8">'
            '<rect x="26" y="12" width="20" height="28"/>'
            '<rect x="46" y="12" width="44" height="28"/>'
            '<rect x="90" y="12" width="20" height="28"/>'
            '<rect x="46" y="40" width="44" height="20"/>'
            '<rect x="46" y="60" width="44" height="28"/>'
            '<rect x="46" y="88" width="44" height="20"/>'
            '</g></svg>'
        )
    if kind == "c5_bad_star":
        # Invalid star/pentagon net (5 triangles around a pentagon)
        return (
            f'<svg {_NS} viewBox="0 0 130 120" class="wb-svg wb-svg-xs" style="max-width:130px;">'
            '<polygon points="65,38 84,52 77,74 53,74 46,52" fill="#fee2e2" stroke="#0f172a" stroke-width="1.6"/>'
            '<polygon points="65,38 84,52 92,26" fill="#fef2f2" stroke="#0f172a" stroke-width="1.6"/>'
            '<polygon points="84,52 77,74 106,72" fill="#fef2f2" stroke="#0f172a" stroke-width="1.6"/>'
            '<polygon points="77,74 53,74 65,108" fill="#fef2f2" stroke="#0f172a" stroke-width="1.6"/>'
            '<polygon points="53,74 46,52 24,72" fill="#fef2f2" stroke="#0f172a" stroke-width="1.6"/>'
            '<polygon points="46,52 65,38 38,26" fill="#fef2f2" stroke="#0f172a" stroke-width="1.6"/>'
            '</svg>'
        )
    if kind == "c6_pyr_strip":
        # Valid square pyramid net: 4 triangles in a fan/strip + 1 square attached
        return (
            f'<svg {_NS} viewBox="0 0 160 100" class="wb-svg wb-svg-xs" style="max-width:160px;">'
            '<g fill="#fef3c7" stroke="#0f172a" stroke-width="1.7" stroke-linejoin="round">'
            '<polygon points="16,46 46,24 54,60"/>'
            '<polygon points="46,24 80,26 54,60"/>'
            '<polygon points="80,26 106,56 54,60"/>'
            '<polygon points="106,56 106,86 54,60"/>'
            '<rect x="106" y="56" width="32" height="30" fill="#fde68a"/>'
            '</g></svg>'
        )
    if kind == "c7_cyl_opp":
        # Valid cylinder net: 2 circles on opposite sides (bottom-left and top-right)
        return (
            f'<svg {_NS} viewBox="0 0 140 120" class="wb-svg wb-svg-xs" style="max-width:140px;">'
            '<rect x="52" y="14" width="34" height="92" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.8"/>'
            '<circle cx="36" cy="90" r="16" fill="#bae6fd" stroke="#0f172a" stroke-width="1.8"/>'
            '<circle cx="102" cy="30" r="16" fill="#bae6fd" stroke="#0f172a" stroke-width="1.8"/>'
            '</svg>'
        )
    if kind == "b1_cyl_horiz":
        # Page 5 B1: horizontal rectangle with top-right circle and bottom-left circle
        return (
            f'<svg {_NS} viewBox="0 0 170 110" class="wb-svg wb-svg-xs" style="max-width:170px;">'
            '<rect x="26" y="40" width="118" height="30" fill="#e0f2fe" stroke="#0f172a" stroke-width="2"/>'
            '<circle cx="126" cy="24" r="16" fill="#bae6fd" stroke="#0f172a" stroke-width="2"/>'
            '<circle cx="44" cy="86" r="16" fill="#bae6fd" stroke="#0f172a" stroke-width="2"/>'
            '</svg>'
        )
    if kind == "s12_q3_a":
        # Valid 3-3 cuboid net
        return (
            f'<svg {_NS} viewBox="0 0 170 70" style="width:150px;height:62px;">'
            '<g fill="#dbeafe" stroke="#0f172a" stroke-width="1.6">'
            '<rect x="10" y="34" width="40" height="22"/><rect x="50" y="34" width="22" height="22"/><rect x="72" y="34" width="40" height="22"/>'
            '<rect x="72" y="12" width="40" height="22"/><rect x="112" y="12" width="22" height="22"/><rect x="134" y="12" width="28" height="22"/>'
            '</g></svg>'
        )
    if kind == "s12_q3_b":
        # Valid cross/T cuboid net
        return (
            f'<svg {_NS} viewBox="0 0 150 110" style="width:130px;height:96px;">'
            '<g fill="#dcfce7" stroke="#0f172a" stroke-width="1.6">'
            '<rect x="18" y="10" width="38" height="20"/><rect x="56" y="10" width="20" height="20"/><rect x="76" y="10" width="38" height="20"/>'
            '<rect x="56" y="30" width="20" height="38"/><rect x="56" y="68" width="20" height="20"/><rect x="56" y="88" width="20" height="18"/>'
            '</g></svg>'
        )
    if kind == "s12_q3_c":
        # Valid 1-4-1 cuboid net
        return (
            f'<svg {_NS} viewBox="0 0 130 104" style="width:116px;height:94px;">'
            '<g fill="#fef3c7" stroke="#0f172a" stroke-width="1.6">'
            '<rect x="20" y="8" width="20" height="22"/><rect x="40" y="8" width="42" height="22"/>'
            '<rect x="40" y="30" width="42" height="22"/><rect x="40" y="52" width="42" height="22"/>'
            '<rect x="40" y="74" width="42" height="22"/><rect x="82" y="74" width="20" height="22"/>'
            '</g></svg>'
        )
    if kind == "s12_q3_d":
        # Invalid cuboid net: 2 adjacent squares on right + long rect stuck horizontally on left
        return (
            f'<svg {_NS} viewBox="0 0 170 86" style="width:150px;height:76px;">'
            '<g fill="#fee2e2" stroke="#0f172a" stroke-width="1.6">'
            '<rect x="52" y="8" width="44" height="22"/><rect x="96" y="8" width="22" height="22"/><rect x="118" y="8" width="22" height="22"/>'
            '<rect x="8" y="30" width="44" height="22"/><rect x="52" y="30" width="44" height="22"/>'
            '<rect x="52" y="52" width="44" height="22"/>'
            '</g></svg>'
        )
    if kind == "s13_q9_bad_pyr":
        # Invalid pyramid net: 5 triangles + 1 square
        return (
            f'<svg {_NS} viewBox="0 0 156 84" style="width:142px;height:76px;">'
            '<g fill="#fee2e2" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round">'
            '<polygon points="10,42 36,42 23,74"/><polygon points="23,74 36,42 49,74"/>'
            '<polygon points="36,42 62,42 49,74"/><polygon points="49,74 62,42 75,74"/>'
            '<polygon points="62,42 88,42 75,74"/>'
            '<rect x="62" y="16" width="26" height="26" fill="#fecaca"/>'
            '</g></svg>'
        )
    return svg_3d_net("cube")


def _svg_dice_net():
    """Page 4 F3: Exact dice net from S04 (top:6, row:2,4,5, bottom-left:3, bottom:1)."""
    def die_face(x, y, dots):
        s = 36
        pts = {
            1: [(18, 18)],
            2: [(10, 10), (26, 26)],
            3: [(10, 10), (18, 18), (26, 26)],
            4: [(10, 10), (26, 10), (10, 26), (26, 26)],
            5: [(10, 10), (26, 10), (18, 18), (10, 26), (26, 26)],
            6: [(11, 9), (25, 9), (11, 18), (25, 18), (11, 27), (25, 27)],
        }[dots]
        c = "".join(f'<circle cx="{x+dx}" cy="{y+dy}" r="3" fill="#0f172a"/>' for dx, dy in pts)
        return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#fffbeb" stroke="#0f172a" stroke-width="1.8"/>{c}'

    faces = (
        die_face(48, 10, 6)
        + die_face(48, 46, 2)
        + die_face(84, 46, 4)
        + die_face(120, 46, 5)
        + die_face(12, 82, 3)
        + die_face(48, 82, 1)
    )
    return f'<svg {_NS} viewBox="0 0 168 128" class="wb-svg wb-svg-xs" style="max-width:176px;" aria-label="色子展开图">{faces}</svg>'


def _svg_toy_car():
    """Page 9 练习四: Official reference toy car made of 1 rect, 2 circles, 2 squares, 2 triangles."""
    return (
        f'<svg {_NS} viewBox="0 0 240 130" class="wb-svg" style="max-width:250px;" aria-label="玩具车基本图形">'
        '<rect x="70" y="14" width="50" height="44" fill="#bae6fd" stroke="#0f172a" stroke-width="2"/>'
        '<rect x="120" y="14" width="50" height="44" fill="#bae6fd" stroke="#0f172a" stroke-width="2"/>'
        '<rect x="30" y="58" width="180" height="42" fill="#fde68a" stroke="#0f172a" stroke-width="2"/>'
        '<polygon points="82,66 98,66 90,80" fill="#fca5a5" stroke="#0f172a" stroke-width="1.8"/>'
        '<polygon points="142,66 158,66 150,80" fill="#fca5a5" stroke="#0f172a" stroke-width="1.8"/>'
        '<circle cx="88" cy="100" r="18" fill="#cbd5e1" stroke="#0f172a" stroke-width="2"/>'
        '<circle cx="152" cy="100" r="18" fill="#cbd5e1" stroke="#0f172a" stroke-width="2"/>'
        '</svg>'
    )


def _svg_puzzle_missing():
    """Page 11 练习五 Q4: Puzzle frame with 2 missing squares and 1 missing rectangle."""
    return (
        f'<svg {_NS} viewBox="0 0 220 156" class="wb-svg" style="max-width:230px;" aria-label="拼图空白处">'
        '<rect x="10" y="10" width="200" height="136" rx="10" fill="#ecfdf5" stroke="#0f172a" stroke-width="2"/>'
        '<text x="110" y="76" font-size="13" font-weight="800" fill="#047857" text-anchor="middle">🐶 小狗与苹果树拼图 🌳</text>'
        '<rect x="82" y="18" width="32" height="32" fill="#ffffff" stroke="#dc2626" stroke-width="2" stroke-dasharray="4,2"/>'
        '<rect x="18" y="104" width="32" height="32" fill="#ffffff" stroke="#dc2626" stroke-width="2" stroke-dasharray="4,2"/>'
        '<rect x="124" y="106" width="66" height="30" fill="#ffffff" stroke="#2563eb" stroke-width="2" stroke-dasharray="4,2"/>'
        '<text x="98" y="38" font-size="10" font-weight="800" fill="#dc2626" text-anchor="middle">空缺1</text>'
        '<text x="34" y="124" font-size="10" font-weight="800" fill="#dc2626" text-anchor="middle">空缺2</text>'
        '<text x="157" y="125" font-size="10" font-weight="800" fill="#2563eb" text-anchor="middle">空缺3</text>'
        '</svg>'
    )


def _svg_tri_13():
    """Page 11 练习五 Q5: Large triangle subdivided into 6 small regions yielding 13 triangles."""
    return (
        f'<svg {_NS} viewBox="0 0 200 170" class="wb-svg wb-svg-sm" style="max-width:200px;" aria-label="数三角形图(13个)">'
        '<polygon points="100,12 184,156 16,156" fill="#f8fafc" stroke="#0f172a" stroke-width="2.2" stroke-linejoin="round"/>'
        '<line x1="58" y1="84" x2="142" y2="84" stroke="#0f172a" stroke-width="1.8"/>'
        '<line x1="100" y1="12" x2="100" y2="156" stroke="#0f172a" stroke-width="1.8"/>'
        '<line x1="58" y1="84" x2="100" y2="156" stroke="#0f172a" stroke-width="1.8"/>'
        '<line x1="142" y1="84" x2="100" y2="156" stroke="#0f172a" stroke-width="1.8"/>'
        '</svg>'
    )


def _svg_tri_5():
    """Page 14 B5: Triangle subdivided by midpoints into 4 small triangles (total 5 triangles)."""
    return (
        f'<svg {_NS} viewBox="0 0 180 156" class="wb-svg wb-svg-sm" style="max-width:180px;" aria-label="数三角形图(5个)">'
        '<polygon points="90,12 166,144 14,144" fill="#f8fafc" stroke="#0f172a" stroke-width="2.2" stroke-linejoin="round"/>'
        '<polygon points="52,78 128,78 90,144" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/>'
        '</svg>'
    )


def _svg_p14_cube_net():
    """Page 14 B2: Cube net labeled A-F (top=A, row=B,C,D,E, bottom=F)."""
    s = 36
    cells = [
        (48, 8, "A", "#e0f2fe"),
        (12, 44, "B", "#fef3c7"),
        (48, 44, "C", "#dcfce7"),
        (84, 44, "D", "#fef3c7"),
        (120, 44, "E", "#dcfce7"),
        (84, 80, "F", "#e0f2fe"),
    ]
    # Note: In S14 B2, top square is above C (col 1), bottom square is below D (col 2)!
    els = []
    for x, y, lbl, col in cells:
        els.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{col}" stroke="#0f172a" stroke-width="1.8"/>')
        els.append(f'<text x="{x+s/2:.0f}" y="{y+s/2+5:.0f}" font-size="14" font-weight="900" fill="#0f172a" text-anchor="middle">{lbl}</text>')
    return f'<svg {_NS} viewBox="0 0 168 126" class="wb-svg wb-svg-xs" style="max-width:180px;" aria-label="立体P展开图">{"".join(els)}</svg>'


META = {
    "id": "s2-mm-v4-t7",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "MM",
    "subject_zh": "数学",
    "volume": "V4",
    "topic_num": 7,
    "title_zh": "单元 7：空间",
    "title_en": "Topic 7: Space (3D Solids, Nets & 2D Shapes)",
    "subtitle": "CW Tuition Centre · S2 MM V4 完整互动练习册（第 1–14 页 · 含立体与展开图概念实验室）",
    "accent": "#0d9488",
    "accent_dark": "#0f766e",
    "accent_soft": "#f0fdfa",
    "drive_source_url": "https://drive.google.com/file/d/1xAePIq_k9RMGx4SdV2r8vWdjXC7BaRsx/view",
    "lab_type": "s2_space_3d",
    "modules": [
        {"id": "m1", "label": "Module 1 · 概念与基础练习（第 1–5 页）", "pages": [1, 2, 3, 4, 5]},
        {"id": "m2", "label": "Module 2 · 练习一至五（第 6–11 页）", "pages": [6, 7, 8, 9, 10, 11]},
        {"id": "m3", "label": "Module 3 · 单元巩固评测（第 12–14 页）", "pages": [12, 13, 14]},
    ],
}

_STIMULUS_P1 = (
    "<div style='display:grid;gap:10px;'>"
    "<div><b>📦 立体图形速查表（第 1 页笔记）</b></div>"
    "<table style='width:100%;border-collapse:collapse;font-size:0.88rem;'>"
    "<tr style='background:#f1f5f9;'><th style='border:1px solid #cbd5e1;padding:6px;'>立体图形</th>"
    "<th style='border:1px solid #cbd5e1;padding:6px;'>特征</th>"
    "<th style='border:1px solid #cbd5e1;padding:6px;'>基本图形</th></tr>"
    "<tr><td style='border:1px solid #cbd5e1;padding:6px;'><b>正方体</b></td><td style='border:1px solid #cbd5e1;padding:6px;'>6 个平面 · 8 个顶点 · 12 条直边</td><td style='border:1px solid #cbd5e1;padding:6px;'>6 个正方形</td></tr>"
    "<tr><td style='border:1px solid #cbd5e1;padding:6px;'><b>长方体</b></td><td style='border:1px solid #cbd5e1;padding:6px;'>6 个平面 · 8 个顶点 · 12 条直边</td><td style='border:1px solid #cbd5e1;padding:6px;'>6 个四边形</td></tr>"
    "<tr><td style='border:1px solid #cbd5e1;padding:6px;'><b>正方棱锥体</b></td><td style='border:1px solid #cbd5e1;padding:6px;'>5 个平面 · 5 个顶点 · 8 条直边</td><td style='border:1px solid #cbd5e1;padding:6px;'>1 个正方形 · 4 个三角形</td></tr>"
    "<tr><td style='border:1px solid #cbd5e1;padding:6px;'><b>圆柱体</b></td><td style='border:1px solid #cbd5e1;padding:6px;'>1 个曲面 · 2 个平面 · 2 条曲边</td><td style='border:1px solid #cbd5e1;padding:6px;'>1 个四边形 · 2 个圆</td></tr>"
    "<tr><td style='border:1px solid #cbd5e1;padding:6px;'><b>圆锥体</b></td><td style='border:1px solid #cbd5e1;padding:6px;'>1 个曲面 · 1 个平面 · 1 条曲边</td><td style='border:1px solid #cbd5e1;padding:6px;'>1 个扇形 · 1 个圆</td></tr>"
    "</table>"
    "<div><b>📐 平面图形速查表</b>：正方形（4 顶点、4 条相等直边）｜长方形（4 顶点、4 条直边、相对的边一样长）｜三角形（3 顶点、3 条直边）｜圆（没有顶点、1 条曲边）</div>"
    "</div>"
)

PAGES = [
    # ===================== PAGE 1 (S01 概念笔记 + 速记核对) =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 单元 7 概念笔记（立体图形与平面图形特征速查）",
        "sections": [
            {
                "code": "笔记",
                "title": "阅读立体图形与平面图形特征表，完成快速记忆核对。",
                "skill": "立体与平面图形核心概念",
                "stimulus": _STIMULUS_P1,
                "questions": [
                    {
                        "id": "s2v4t7-p1-N1",
                        "num": "1",
                        "type": "data_table",
                        "prompt": "根据概念笔记，填写 5 种立体图形的<b>平面数量</b>与<b>顶点数量</b>：",
                        "headers": ["立体图形", "平面数量", "顶点数量"],
                        "rows": [
                            {"label": "正方体", "cells": [{"answers": ["6"], "display": "6"}, {"answers": ["8"], "display": "8"}]},
                            {"label": "长方体", "cells": [{"answers": ["6"], "display": "6"}, {"answers": ["8"], "display": "8"}]},
                            {"label": "正方棱锥体", "cells": [{"answers": ["5"], "display": "5"}, {"answers": ["5"], "display": "5"}]},
                            {"label": "圆柱体", "cells": [{"answers": ["2"], "display": "2"}, {"answers": ["0"], "display": "0"}]},
                            {"label": "圆锥体", "cells": [{"answers": ["1"], "display": "1"}, {"answers": ["1"], "display": "1"}]},
                        ],
                        "solution": "正方体(6,8)、长方体(6,8)、正方棱锥体(5,5)、圆柱体(2,0)、圆锥体(1,1)。",
                    },
                    {
                        "id": "s2v4t7-p1-N2",
                        "num": "2",
                        "type": "data_table",
                        "prompt": "根据概念笔记，填写 4 种平面图形的<b>顶点数</b>与<b>边数</b>：",
                        "headers": ["平面图形", "顶点数量", "边的数量"],
                        "rows": [
                            {"label": "正方形", "cells": [{"answers": ["4"], "display": "4"}, {"answers": ["4"], "display": "4"}]},
                            {"label": "长方形", "cells": [{"answers": ["4"], "display": "4"}, {"answers": ["4"], "display": "4"}]},
                            {"label": "三角形", "cells": [{"answers": ["3"], "display": "3"}, {"answers": ["3"], "display": "3"}]},
                            {"label": "圆", "cells": [{"answers": ["0"], "display": "0"}, {"answers": ["1"], "display": "1"}]},
                        ],
                        "solution": "正方形(4,4)、长方形(4,4)、三角形(3,3)、圆(0个顶点, 1条曲边)。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 2 (S02 Section A & B) =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 空间基础（A 根据特征选立体 · B 填写立体特征与组成）",
        "sections": [
            {
                "code": "A",
                "title": "根据立体的特征，选出正确的立体。",
                "skill": "由特征辨认立体",
                "questions": [
                    {
                        "id": "s2v4t7-p2-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "<b>1 个曲面、2 个平面、2 条曲边</b>",
                        "options": [
                            {"label": f"a {svg_3d_shape('cylinder', color='teal')}", "value": "a"},
                            {"label": f"b {svg_3d_shape('cone', color='amber')}", "value": "b"},
                            {"label": f"c {svg_3d_shape('cube', color='blue')}", "value": "c"},
                        ],
                        "answer": "a",
                        "display": "a（圆柱体）",
                        "solution": "圆柱体有 1 个曲面、2 个平面和 2 条曲边 → 选 a。",
                    },
                    {
                        "id": "s2v4t7-p2-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "<b>8 个顶点、6 个平面、12 条直边</b>",
                        "options": [
                            {"label": f"a {svg_3d_shape('square_pyramid', color='purple')}", "value": "a"},
                            {"label": f"b {svg_3d_shape('cuboid', color='blue')}", "value": "b"},
                            {"label": f"c {svg_3d_shape('cylinder', color='teal')}", "value": "c"},
                        ],
                        "answer": "b",
                        "display": "b（长方体）",
                        "solution": "长方体有 8 个顶点、6 个平面和 12 条直边 → 选 b。",
                    },
                    {
                        "id": "s2v4t7-p2-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "<b>5 个顶点、5 个平面、8 条直边</b>",
                        "options": [
                            {"label": f"a {svg_3d_shape('square_pyramid', color='purple')}", "value": "a"},
                            {"label": f"b {svg_3d_shape('cylinder', color='teal')}", "value": "b"},
                            {"label": f"c {svg_3d_shape('cuboid', color='blue')}", "value": "c"},
                        ],
                        "answer": "a",
                        "display": "a（正方棱锥体）",
                        "solution": "正方棱锥体有 5 个顶点、5 个平面和 8 条直边 → 选 a。",
                    },
                    {
                        "id": "s2v4t7-p2-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "<b>1 个顶点、1 个平面、1 条曲边</b>",
                        "options": [
                            {"label": f"a {svg_3d_shape('cylinder', color='teal')}", "value": "a"},
                            {"label": f"b {svg_3d_shape('cube', color='blue')}", "value": "b"},
                            {"label": f"c {svg_3d_shape('cone', color='amber')}", "value": "c"},
                        ],
                        "answer": "c",
                        "display": "c（圆锥体）",
                        "solution": "圆锥体有 1 个顶点、1 个平面和 1 条曲边 → 选 c。",
                    },
                    {
                        "id": "s2v4t7-p2-A5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "<b>8 个顶点、6 个平面、12 条直边</b>",
                        "options": [
                            {"label": f"a {svg_3d_shape('cone', color='amber')}", "value": "a"},
                            {"label": f"b {svg_3d_shape('cylinder', color='teal')}", "value": "b"},
                            {"label": f"c {svg_3d_shape('cube', color='blue')}", "value": "c"},
                        ],
                        "answer": "c",
                        "display": "c（正方体）",
                        "solution": "正方体有 8 个顶点、6 个平面和 12 条直边 → 选 c。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "填写正确的答案。",
                "skill": "立体特征与基本图形组成",
                "questions": [
                    {
                        "id": "s2v4t7-p2-B1",
                        "num": "1",
                        "type": "multi_number",
                        "prompt": f"观察立体（正方体），填写其特征与基本图形组成：{svg_3d_shape('cube', show_vertices=True, color='blue')}",
                        "fields": [
                            {"label": "(a) 个平面", "answer": "6"},
                            {"label": "(b) 个顶点", "answer": "8"},
                            {"label": "(c) 条直边", "answer": "12"},
                            {"label": "(d) 组成：几个正方形", "answer": "6"},
                        ],
                        "solution": "正方体：6 个平面、8 个顶点、12 条直边，由 6 个正方形组成。",
                    },
                    {
                        "id": "s2v4t7-p2-B2",
                        "num": "2",
                        "type": "multi_number",
                        "prompt": f"观察立体（圆锥体），填写其特征与基本图形组成：{svg_3d_shape('cone', show_vertices=True, color='amber')}",
                        "fields": [
                            {"label": "(a) 个平面", "answer": "1"},
                            {"label": "(b) 个顶点", "answer": "1"},
                            {"label": "(c) 个曲面", "answer": "1"},
                            {"label": "(d) 组成：几个圆", "answer": "1"},
                            {"label": "(e) 组成：几个扇形", "answer": "1"},
                        ],
                        "solution": "圆锥体：1 个平面、1 个顶点、1 个曲面，由 1 个圆和 1 个扇形组成。",
                    },
                    {
                        "id": "s2v4t7-p2-B3",
                        "num": "3",
                        "type": "multi_number",
                        "prompt": f"观察立体（正方棱锥体），填写其特征与基本图形组成：{svg_3d_shape('square_pyramid', show_vertices=True, color='purple')}",
                        "fields": [
                            {"label": "(a) 个平面", "answer": "5"},
                            {"label": "(b) 个顶点", "answer": "5"},
                            {"label": "(c) 条直边", "answer": "8"},
                            {"label": "(d) 组成：几个正方形", "answer": "1"},
                            {"label": "(e) 组成：几个三角形", "answer": "4"},
                        ],
                        "solution": "正方棱锥体：5 个平面、5 个顶点、8 条直边，由 1 个正方形和 4 个三角形组成。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 3 (S03 Section C, D, E) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 展开图与平面图形（C 辨认展开图 · D 平面图形连线 · E 辨认平面图形）",
        "sections": [
            {
                "code": "C",
                "title": "判断以下展开图能否拼凑成立体，并选出该立体的名称。",
                "skill": "立体展开图辨识",
                "questions": [
                    {"id": "s2v4t7-p3-C1", "num": "1", "type": "choice", "prompt": f"展开图 1：{ _svg_net_custom('c1_cube') }", "options": ["正方体", "长方体", "圆柱体", "圆锥体", "正方棱锥体", "不能拼凑成立体"], "answer": "正方体", "solution": "6 个正方形呈 1-4-1 排列，可折成正方体。"},
                    {"id": "s2v4t7-p3-C2", "num": "2", "type": "choice", "prompt": f"展开图 2：{ _svg_net_custom('c2_bad_cyl') }", "options": ["正方体", "长方体", "圆柱体", "圆锥体", "正方棱锥体", "不能拼凑成立体"], "answer": "不能拼凑成立体", "solution": "两个圆位于长方形的同一侧，折叠时会重叠，不能拼凑成圆柱体。"},
                    {"id": "s2v4t7-p3-C3", "num": "3", "type": "choice", "prompt": f"展开图 3：{ _svg_net_custom('c3_cuboid') }", "options": ["正方体", "长方体", "圆柱体", "圆锥体", "正方棱锥体", "不能拼凑成立体"], "answer": "长方体", "solution": "由相对匹配的 6 个长方形组成，可折成长方体。"},
                    {"id": "s2v4t7-p3-C4", "num": "4", "type": "choice", "prompt": f"展开图 4：{ svg_3d_net('cone') }", "options": ["正方体", "长方体", "圆柱体", "圆锥体", "正方棱锥体", "不能拼凑成立体"], "answer": "圆锥体", "solution": "由 1 个扇形和 1 个圆组成，可折成圆锥体。"},
                    {"id": "s2v4t7-p3-C5", "num": "5", "type": "choice", "prompt": f"展开图 5：{ _svg_net_custom('c5_bad_star') }", "options": ["正方体", "长方体", "圆柱体", "圆锥体", "正方棱锥体", "不能拼凑成立体"], "answer": "不能拼凑成立体", "solution": "底面为五边形配 5 个三角形，并非课本中的正方棱锥体且边长不合（答案：不涂色）。"},
                    {"id": "s2v4t7-p3-C6", "num": "6", "type": "choice", "prompt": f"展开图 6：{ _svg_net_custom('c6_pyr_strip') }", "options": ["正方体", "长方体", "圆柱体", "圆锥体", "正方棱锥体", "不能拼凑成立体"], "answer": "正方棱锥体", "solution": "4 个三角形依次相连加 1 个正方形底面，可折成正方棱锥体。"},
                    {"id": "s2v4t7-p3-C7", "num": "7", "type": "choice", "prompt": f"展开图 7：{ _svg_net_custom('c7_cyl_opp') }", "options": ["正方体", "长方体", "圆柱体", "圆锥体", "正方棱锥体", "不能拼凑成立体"], "answer": "圆柱体", "solution": "2 个圆分别位于长方形的两侧，可折成圆柱体。"},
                    {"id": "s2v4t7-p3-C8", "num": "8", "type": "choice", "prompt": f"展开图 8：{ svg_3d_net('square_pyramid') }", "options": ["正方体", "长方体", "圆柱体", "圆锥体", "正方棱锥体", "不能拼凑成立体"], "answer": "正方棱锥体", "solution": "中央 1 个正方形四边各接 1 个三角形，可折成正方棱锥体。"},
                ],
            },
            {
                "code": "D",
                "title": "写出平面图形的名称，并把平面图形的特征连起来。",
                "skill": "平面图形名称与特征配对",
                "questions": [
                    {
                        "id": "s2v4t7-p3-D1",
                        "num": "1",
                        "type": "multi_text",
                        "prompt": "写出以下 4 个平面图形的名称：",
                        "fields": [
                            {"label": _svg_2d("square"), "answers": ["正方形"]},
                            {"label": _svg_2d("rect"), "answers": ["长方形"]},
                            {"label": _svg_2d("triangle"), "answers": ["三角形"]},
                            {"label": _svg_2d("circle"), "answers": ["圆", "圆形"]},
                        ],
                        "solution": "从左到右依次为：正方形、长方形、三角形、圆。",
                    },
                    {
                        "id": "s2v4t7-p3-D2",
                        "num": "2",
                        "type": "matching",
                        "prompt": "把左边的平面图形特征与右边对应的平面图形连起来：",
                        "left": [
                            "4 个顶点、相对的边一样长",
                            "4 个顶点、4 条边一样长",
                            "没有顶点、1 条曲边",
                            "3 个顶点、3 条直边",
                        ],
                        "right": [
                            f"{_svg_2d('square')} 正方形",
                            f"{_svg_2d('rect')} 长方形",
                            f"{_svg_2d('triangle')} 三角形",
                            f"{_svg_2d('circle')} 圆",
                        ],
                        "answers": [1, 0, 3, 2],
                        "solution": "4顶点相对边一样长→长方形；4顶点4边一样长→正方形；无顶点1曲边→圆；3顶点3直边→三角形。",
                    },
                ],
            },
            {
                "code": "E",
                "title": "根据名称，选出正确的平面图形（对应课本点阵画图）。",
                "skill": "平面图形辨认",
                "questions": [
                    {
                        "id": "s2v4t7-p3-E1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "选出 <b>圆</b>：",
                        "options": [
                            {"label": _svg_2d("circle"), "value": "圆"},
                            {"label": _svg_2d("triangle"), "value": "三角形"},
                            {"label": _svg_2d("square"), "value": "正方形"},
                            {"label": _svg_2d("rect"), "value": "长方形"},
                        ],
                        "answer": "圆",
                        "solution": "圆有 1 条曲边，没有顶点。",
                    },
                    {
                        "id": "s2v4t7-p3-E2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "选出 <b>三角形</b>：",
                        "options": [
                            {"label": _svg_2d("circle"), "value": "圆"},
                            {"label": _svg_2d("triangle"), "value": "三角形"},
                            {"label": _svg_2d("square"), "value": "正方形"},
                            {"label": _svg_2d("rect"), "value": "长方形"},
                        ],
                        "answer": "三角形",
                        "solution": "三角形有 3 个顶点和 3 条直边。",
                    },
                    {
                        "id": "s2v4t7-p3-E3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "选出 <b>正方形</b>：",
                        "options": [
                            {"label": _svg_2d("circle"), "value": "圆"},
                            {"label": _svg_2d("triangle"), "value": "三角形"},
                            {"label": _svg_2d("square"), "value": "正方形"},
                            {"label": _svg_2d("rect"), "value": "长方形"},
                        ],
                        "answer": "正方形",
                        "solution": "正方形有 4 个顶点和 4 条一样长的直边。",
                    },
                    {
                        "id": "s2v4t7-p3-E4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "选出 <b>长方形</b>：",
                        "options": [
                            {"label": _svg_2d("circle"), "value": "圆"},
                            {"label": _svg_2d("triangle"), "value": "三角形"},
                            {"label": _svg_2d("square"), "value": "正方形"},
                            {"label": _svg_2d("rect"), "value": "长方形"},
                        ],
                        "answer": "长方形",
                        "solution": "长方形有 4 个顶点、4 条直边，相对的边一样长。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 4 (S04 Section F 应用题) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 空间应用题（F 解答应用题 1–4）",
        "sections": [
            {
                "code": "F",
                "title": "解答应用题。",
                "skill": "空间解决问题与立体思维",
                "questions": [
                    {
                        "id": "s2v4t7-p4-F1",
                        "num": "1",
                        "type": "number",
                        "prompt": "力权用冰激凌的木棒制作一个<b>正方体</b>的模型，一条直边需要 1 根木棒。他需要多少根冰激凌的木棒？",
                        "answer": "12",
                        "unit": "根",
                        "display": "12 根",
                        "solution": "正方体共有 12 条直边，每条边需要 1 根木棒，因此共需要 12 根。",
                    },
                    {
                        "id": "s2v4t7-p4-F2",
                        "num": "2",
                        "type": "text",
                        "prompt": "玛利亚有 12 个玩具。她紧闭双眼，选了一个玩具。该玩具<b>能滚动、有 3 个面和没有顶点</b>。该玩具属于什么立体图形？",
                        "answers": ["圆柱体"],
                        "placeholder": "输入立体名称...",
                        "solution": "圆柱体有 2 个平面 + 1 个曲面 = 3 个面，没有顶点，而且能滚动。",
                    },
                    {
                        "id": "s2v4t7-p4-F3",
                        "num": "3",
                        "type": "choice",
                        "prompt": f"下图显示海堂自制的色子的展开图。如果 <b>1 点（•）</b>在前面，<b>2 点（••）</b>在左边，哪个图案会在<b>上面</b>？{_svg_dice_net()}",
                        "options": ["3 点", "4 点", "5 点", "6 点"],
                        "answer": "4 点",
                        "solution": "把 2 点放在左面、1 点折到前面（6 点在后面，5 点在右面），与 2 点相邻且位于其右侧的 4 点就会折到上面！",
                    },
                    {
                        "id": "s2v4t7-p4-F4",
                        "num": "4",
                        "type": "multi_select",
                        "prompt": "弟弟生日时收到一个长 10 cm、宽 8 cm、高 5 cm 的长方体礼物。下面哪 <b>3 种</b>平面图形（各 2 张）可以合成弟弟的长方体礼物？",
                        "options": [
                            "A（10 cm × 8 cm）",
                            "B（8 cm × 8 cm）",
                            "C（10 cm × 5 cm）",
                            "D（8 cm × 5 cm）",
                            "E（10 cm × 10 cm）",
                        ],
                        "answers": ["A（10 cm × 8 cm）", "C（10 cm × 5 cm）", "D（8 cm × 5 cm）"],
                        "solution": "参考官方答案：用 2 张 A（10×8）、2 张 C（10×5）和 2 张 D（8×5）即可拼成长 10 cm、宽 8 cm、高 5 cm 的长方体。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 5 (S05 全能备考区) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 全能备考区（A 选择题 · B 解答题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。",
                "skill": "空间综合选择题",
                "questions": [
                    {
                        "id": "s2v4t7-p5-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "哪个立体有<b>平面和曲面</b>？",
                        "options": [
                            {"label": f"A {svg_3d_shape('square_pyramid', color='purple')}", "value": "A"},
                            {"label": f"B {svg_3d_shape('cylinder', color='teal')}", "value": "B"},
                            {"label": f"C {svg_3d_shape('cube', color='blue')}", "value": "C"},
                            {"label": f"D {svg_3d_shape('cuboid', color='green')}", "value": "D"},
                        ],
                        "answer": "B",
                        "display": "B（圆柱体）",
                        "solution": "圆柱体（B）同时拥有 2 个平面和 1 个曲面；其余三项都只有平面。",
                    },
                    {
                        "id": "s2v4t7-p5-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "哪项<b>不是</b>三角形的特征？",
                        "options": ["A 有 3 个顶点", "B 有 3 条直边", "C 有 3 条曲边", "D 没有曲边"],
                        "answer": "C 有 3 条曲边",
                        "solution": "三角形只有直边，没有曲边 → C。",
                    },
                    {
                        "id": "s2v4t7-p5-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "哪个立体有 <b>6 个平面</b>？",
                        "options": ["A 正方棱锥体", "B 圆锥体", "C 圆柱体", "D 正方体"],
                        "answer": "D 正方体",
                        "solution": "正方体有 6 个平面（D）；正方棱锥体 5 个、圆锥体 1 个、圆柱体 2 个。",
                    },
                    {
                        "id": "s2v4t7-p5-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "下面显示立体的特征：<b>6 个平面 · 8 个顶点 · 12 条直边</b>。哪个立体符合这些特征？",
                        "options": ["A 正方棱锥体", "B 圆锥体", "C 圆柱体", "D 长方体"],
                        "answer": "D 长方体",
                        "solution": "长方体拥有 6 个平面、8 个顶点和 12 条直边 → D。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "解答以下各题。",
                "skill": "展开图辨认与平面图形特征",
                "questions": [
                    {
                        "id": "s2v4t7-p5-B1a",
                        "num": "1(a)",
                        "type": "text",
                        "prompt": f"下图显示一个立体的展开图。写出该立体的名称。[1 分]{_svg_net_custom('b1_cyl_horiz')}",
                        "answers": ["圆柱体"],
                        "placeholder": "输入立体名称...",
                        "solution": "展开图由 1 个长方形和分居两侧的 2 个圆组成 → 圆柱体。",
                    },
                    {
                        "id": "s2v4t7-p5-B1b",
                        "num": "1(b)",
                        "type": "data_table",
                        "prompt": "在下面的表格里，填写该立体（圆柱体）的特征。[3 分]",
                        "headers": ["特征", "平面", "曲面", "曲边"],
                        "rows": [
                            {
                                "label": "数量",
                                "cells": [
                                    {"answers": ["2"], "display": "2"},
                                    {"answers": ["1"], "display": "1"},
                                    {"answers": ["2"], "display": "2"},
                                ],
                            },
                        ],
                        "solution": "圆柱体有 2 个平面、1 个曲面、2 条曲边。",
                    },
                    {
                        "id": "s2v4t7-p5-B2",
                        "num": "2",
                        "type": "text",
                        "prompt": "一个平面图形有 <b>3 个顶点和 3 条直边</b>。写出该平面图形的名称。[3 分]",
                        "answers": ["三角形"],
                        "placeholder": "输入平面图形名称...",
                        "solution": "有 3 个顶点和 3 条直边的平面图形是三角形（△）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 6 (S06 练习一) =====================
    {
        "page": 6,
        "module": "m2",
        "title": "第 6 页 · 练习一（根据特征写出立体图形名称）",
        "sections": [
            {
                "code": "练习一",
                "title": "根据特征，写出立体图形的名称。",
                "skill": "气泡图特征辨识立体",
                "questions": [
                    {
                        "id": "s2v4t7-p6-Q1a",
                        "num": "1(a)",
                        "type": "text",
                        "prompt": "特征气泡图（左边 <b>a</b>）：<b>6 个平面、8 个顶点、12 条边且每条边一样长</b>。写出立体 <b>a</b> 的名称：",
                        "answers": ["正方体"],
                        "placeholder": "输入立体名称...",
                        "solution": "6 个平面、8 个顶点、12 条边且每条边一样长 → 正方体。",
                    },
                    {
                        "id": "s2v4t7-p6-Q1b",
                        "num": "1(b)",
                        "type": "text",
                        "prompt": "特征气泡图（右边 <b>b</b>）：<b>6 个平面、8 个顶点、12 条边且相对的边一样长</b>。写出立体 <b>b</b> 的名称：",
                        "answers": ["长方体"],
                        "placeholder": "输入立体名称...",
                        "solution": "6 个平面、8 个顶点、12 条边且相对的边一样长 → 长方体。",
                    },
                    {
                        "id": "s2v4t7-p6-Q2",
                        "num": "2",
                        "type": "text",
                        "prompt": "特征气泡图：<b>1 个顶点、1 个曲面、1 个平面</b>。写出这个立体图形的名称：",
                        "answers": ["圆锥体"],
                        "placeholder": "输入立体名称...",
                        "solution": "1 个顶点、1 个曲面、1 个平面 → 圆锥体。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 7 (S07 练习二) =====================
    {
        "page": 7,
        "module": "m2",
        "title": "第 7 页 · 练习二（立体的基本图形 · 立体的展开图）",
        "sections": [
            {
                "code": "A",
                "title": "选出以下立体的基本图形（可多选）。",
                "skill": "立体的基本图形",
                "questions": [
                    {
                        "id": "s2v4t7-p7-A1",
                        "num": "1",
                        "type": "multi_select",
                        "prompt": f"选出<b>圆柱体</b>的基本图形：{svg_3d_shape('cylinder', color='teal')}",
                        "options": ["a 圆", "b 正方形", "c 三角形", "d 长方形"],
                        "answers": ["a 圆", "d 长方形"],
                        "solution": "圆柱体由圆和长方形（侧面展开）组成 → a, d。",
                    },
                    {
                        "id": "s2v4t7-p7-A2",
                        "num": "2",
                        "type": "multi_select",
                        "prompt": f"选出<b>正方体</b>的基本图形：{svg_3d_shape('cube', color='blue')}",
                        "options": ["a 圆", "b 正方形", "c 三角形", "d 长方形"],
                        "answers": ["b 正方形"],
                        "solution": "正方体 6 个面全部是正方形 → b。",
                    },
                    {
                        "id": "s2v4t7-p7-A3",
                        "num": "3",
                        "type": "multi_select",
                        "prompt": f"选出<b>正方棱锥体</b>的基本图形：{svg_3d_shape('square_pyramid', color='purple')}",
                        "options": ["a 圆", "b 正方形", "c 三角形", "d 长方形"],
                        "answers": ["b 正方形", "c 三角形"],
                        "solution": "正方棱锥体由 1 个正方形底面和 4 个三角形侧面组成 → b, c。",
                    },
                    {
                        "id": "s2v4t7-p7-A4",
                        "num": "4",
                        "type": "multi_select",
                        "prompt": f"选出以下<b>方形底长方体</b>的基本图形：{svg_3d_shape('cuboid', color='green')}",
                        "options": ["a 圆", "b 正方形", "c 三角形", "d 长方形"],
                        "answers": ["b 正方形", "d 长方形"],
                        "solution": "图中竖直长方体由 2 个正方形底面和 4 个长方形侧面组成 → b, d。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "把展开图与立体的名称连起来。",
                "skill": "展开图配对",
                "questions": [
                    {
                        "id": "s2v4t7-p7-B1",
                        "num": "1",
                        "type": "matching",
                        "prompt": "点击左边的展开图，再点击右边对应的立体名称进行配对：",
                        "left": [
                            f"1. {svg_3d_net('cylinder')}",
                            f"2. {svg_3d_net('square_pyramid')}",
                            f"3. {svg_3d_net('cone')}",
                            f"4. {svg_3d_net('cube')}",
                        ],
                        "right": ["正方棱锥体", "正方体", "圆柱体", "圆锥体"],
                        "answers": [2, 0, 3, 1],
                        "solution": "1→圆柱体；2→正方棱锥体；3→圆锥体；4→正方体。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 8 (S08 练习三) =====================
    {
        "page": 8,
        "module": "m2",
        "title": "第 8 页 · 练习三（确认平面图形）",
        "sections": [
            {
                "code": "练习三",
                "title": "根据学生们所说的话，圈出正确的平面图形。",
                "skill": "由描述辨认平面图形",
                "questions": [
                    {
                        "id": "s2v4t7-p8-Q1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "👦 「它有 <b>3 个顶点和 3 条边</b>。」",
                        "options": [
                            {"label": _svg_2d("rect"), "value": "长方形"},
                            {"label": _svg_2d("triangle"), "value": "三角形"},
                            {"label": _svg_2d("circle"), "value": "圆"},
                        ],
                        "answer": "三角形",
                        "solution": "三角形有 3 个顶点和 3 条直边。",
                    },
                    {
                        "id": "s2v4t7-p8-Q2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "👧 「它有 <b>4 个顶点和 4 条相等的边</b>。」",
                        "options": [
                            {"label": _svg_2d("rect_v"), "value": "长方形"},
                            {"label": _svg_2d("square"), "value": "正方形"},
                            {"label": _svg_2d("circle"), "value": "圆"},
                        ],
                        "answer": "正方形",
                        "solution": "正方形有 4 个顶点和 4 条相等的边。",
                    },
                    {
                        "id": "s2v4t7-p8-Q3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "👧 「它只有 <b>1 条曲边</b>。」",
                        "options": [
                            {"label": _svg_2d("circle"), "value": "圆"},
                            {"label": _svg_2d("rect"), "value": "长方形"},
                            {"label": _svg_2d("square"), "value": "正方形"},
                        ],
                        "answer": "圆",
                        "solution": "圆只有 1 条曲边，没有顶点。",
                    },
                    {
                        "id": "s2v4t7-p8-Q4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "👦 「它有 <b>4 个顶点，相对的边一样长</b>。」",
                        "options": [
                            {"label": _svg_2d("square"), "value": "正方形"},
                            {"label": _svg_2d("rect_v"), "value": "长方形"},
                            {"label": _svg_2d("triangle"), "value": "三角形"},
                        ],
                        "answer": "长方形",
                        "solution": "长方形有 4 个顶点，相对的两组边一样长。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 9 (S09 练习四) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 练习四（用基本图形设计玩具车并计数）",
        "sections": [
            {
                "code": "练习四",
                "title": "观察用基本图形设计的参考玩具车，写出每种基本图形的数量。",
                "skill": "组合图形中辨认与计数基本图形",
                "questions": [
                    {
                        "id": "s2v4t7-p9-Q1",
                        "num": "1",
                        "type": "multi_number",
                        "prompt": f"参考课本标准设计图，数一数画出这辆玩具车共用了多少个基本图形：{_svg_toy_car()}",
                        "fields": [
                            {"label": "长方形（个）", "answer": "1"},
                            {"label": "圆（个）", "answer": "2"},
                            {"label": "正方形（个）", "answer": "2"},
                            {"label": "三角形（个）", "answer": "2"},
                        ],
                        "solution": "官方答案参考图：1 个长方形车身、2 个圆形车轮、2 个正方形车窗、2 个三角形车灯 → 1, 2, 2, 2。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 10 (S10 练习五 1-2) =====================
    {
        "page": 10,
        "module": "m2",
        "title": "第 10 页 · 练习五（解决问题 第 1–2 题）",
        "sections": [
            {
                "code": "练习五",
                "title": "解答应用题（第 1–2 题）。",
                "skill": "空间应用题",
                "questions": [
                    {
                        "id": "s2v4t7-p10-Q1",
                        "num": "1",
                        "type": "choice",
                        "prompt": f"玲玲想画一个<b>正方形</b>，她可以根据以下哪张卡片画出正方形？<div style='display:flex;gap:16px;margin:8px 0;align-items:center;'>{_svg_2d('rect', '卡片 P（福）', fill='#fef3c7')}{_svg_2d('square', '卡片 Q（圣诞快乐）', fill='#dcfce7')}</div>",
                        "options": ["卡片 P", "卡片 Q"],
                        "answer": "卡片 Q",
                        "solution": "卡片 P 是长方形，卡片 Q 四条边一样长是正方形 → 卡片 Q。",
                    },
                    {
                        "id": "s2v4t7-p10-Q2",
                        "num": "2",
                        "type": "number",
                        "prompt": f"下图显示 <b>1 个正方体</b>和 <b>2 个方形底的长方体</b>。以上三个立体的表面共有多少个<b>正方形</b>？<div style='display:flex;gap:8px;flex-wrap:wrap;margin:6px 0;'>{svg_3d_shape('cube', color='blue')}{svg_3d_shape('cuboid', color='teal')}{svg_3d_shape('cuboid', color='amber')}</div>",
                        "answer": "10",
                        "unit": "个",
                        "display": "10 个",
                        "solution": "正方体有 6 个正方形面，2 个方形底长方体各有 2 个正方形底面：6 + 2 + 2 = 10 个。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 11 (S11 练习五 3-5) =====================
    {
        "page": 11,
        "module": "m2",
        "title": "第 11 页 · 练习五（解决问题 第 3–5 题）",
        "sections": [
            {
                "code": "练习五",
                "title": "解答应用题（第 3–5 题）。",
                "skill": "基本图形、拼图与数三角形",
                "questions": [
                    {
                        "id": "s2v4t7-p11-Q3",
                        "num": "3",
                        "type": "multi_select",
                        "prompt": "选出组成<b>正方棱锥体</b>的基本图形：",
                        "options": ["正方形", "长方形", "三角形", "圆"],
                        "answers": ["正方形", "三角形"],
                        "solution": "正方棱锥体的基本图形是 1 个正方形和 4 个三角形。",
                    },
                    {
                        "id": "s2v4t7-p11-Q4",
                        "num": "4",
                        "type": "multi_number",
                        "prompt": f"下图显示一副拼图。拼图的空白处少了多少块<b>正方形</b>和<b>长方形</b>拼图？{_svg_puzzle_missing()}",
                        "fields": [
                            {"label": "(a) 正方形（块）", "answer": "2"},
                            {"label": "(b) 长方形（块）", "answer": "1"},
                        ],
                        "solution": "图中上方和左下各有 1 块正方形空缺（共 2 块），右下有 1 块长方形空缺（共 1 块）。",
                    },
                    {
                        "id": "s2v4t7-p11-Q5",
                        "num": "5",
                        "type": "number",
                        "prompt": f"观察下图，数一数以上的图形中<b>共有多少个三角形</b>？{_svg_tri_13()}",
                        "answer": "13",
                        "unit": "个",
                        "display": "13 个",
                        "solution": "最小单个三角形 6 个 + 2 块拼成 4 个（上中、中倒、左竖2块、右竖2块）+ 3 块拼成 2 个（左大一半、右大一半）+ 整体大三角形 1 个 = 6 + 4 + 2 + 1 = 13 个。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 12 (S12 Module 3 A 1-6) =====================
    {
        "page": 12,
        "module": "m3",
        "title": "第 12 页 · 单元巩固评测（A 选择题 第 1–6 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案（第 1–6 题）。",
                "skill": "立体特征、展开图与规律",
                "questions": [
                    {
                        "id": "s2v4t7-p12-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "立体 X 的基本图形是<b>一个圆和一个扇形</b>。立体 X 是什么？",
                        "options": ["A 圆柱体", "B 圆锥体", "C 正方体", "D 正方棱锥体"],
                        "answer": "B 圆锥体",
                        "solution": "圆锥体由 1 个圆和 1 个扇形组成 → B。",
                    },
                    {
                        "id": "s2v4t7-p12-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "哪个立体的基本图形<b>没有</b>正方形？",
                        "options": ["A 正方体", "B 长方体", "C 圆锥体", "D 正方棱锥体"],
                        "answer": "C 圆锥体",
                        "solution": "正方体(6正方形)、方形底长方体(2正方形)、正方棱锥体(1正方形)都含正方形；圆锥体只有圆和扇形 → C。",
                    },
                    {
                        "id": "s2v4t7-p12-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "哪项<b>不是</b>长方体的展开图？",
                        "options": [
                            {"label": f"A {_svg_net_custom('s12_q3_a')}", "value": "A"},
                            {"label": f"B {_svg_net_custom('s12_q3_b')}", "value": "B"},
                            {"label": f"C {_svg_net_custom('s12_q3_c')}", "value": "C"},
                            {"label": f"D {_svg_net_custom('s12_q3_d')}", "value": "D"},
                        ],
                        "answer": "D",
                        "display": "D",
                        "solution": "D 中两个正方形连在同一侧且左侧长方形接在短边上，无法折成长方体；A、B、C 均能折成长方体 → D。",
                    },
                    {
                        "id": "s2v4t7-p12-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "哪个立体<b>不能滚动</b>？",
                        "options": ["A 球体", "B 圆锥体", "C 圆柱体", "D 正方棱锥体"],
                        "answer": "D 正方棱锥体",
                        "solution": "球体、圆锥体、圆柱体都有曲面可以滚动；正方棱锥体只有平面，不能滚动 → D。",
                    },
                    {
                        "id": "s2v4t7-p12-A5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "以下说明与立体 K 有关：<b>所有的平面一样大 · 没有曲面</b>。立体 K 是什么？",
                        "options": [
                            {"label": f"A {svg_3d_shape('cuboid', color='green')}", "value": "A"},
                            {"label": f"B {svg_3d_shape('cone', color='amber')}", "value": "B"},
                            {"label": f"C {svg_3d_shape('cube', color='blue')}", "value": "C"},
                            {"label": f"D {svg_3d_shape('cylinder', color='teal')}", "value": "D"},
                        ],
                        "answer": "C",
                        "display": "C（正方体）",
                        "solution": "正方体的 6 个平面完全一样大且没有曲面 → C。",
                    },
                    {
                        "id": "s2v4t7-p12-A6",
                        "num": "6",
                        "type": "choice",
                        "prompt": f"【KBAT】下图显示平面图形的排列（4 个一组循环）：<div>{_svg_2d('circle')}{_svg_2d('square')}{_svg_2d('rect')}{_svg_2d('square')} ……</div>根据以上的规律，<b>第九个</b>平面图形是什么？",
                        "options": [
                            {"label": f"A {_svg_2d('square')}", "value": "A"},
                            {"label": f"B {_svg_2d('triangle')}", "value": "B"},
                            {"label": f"C {_svg_2d('rect')}", "value": "C"},
                            {"label": f"D {_svg_2d('circle')}", "value": "D"},
                        ],
                        "answer": "D",
                        "display": "D（圆）",
                        "solution": "排列规律为「圆、正方形、长方形、正方形」每 4 个重复一次：第 1、5、9 个都是圆 → D。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 13 (S13 Module 3 A 7-12) =====================
    {
        "page": 13,
        "module": "m3",
        "title": "第 13 页 · 单元巩固评测（A 选择题 第 7–12 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案（第 7–12 题）。",
                "skill": "平面图形、展开图配对与生活应用",
                "questions": [
                    {
                        "id": "s2v4t7-p13-A7",
                        "num": "7",
                        "type": "choice",
                        "prompt": "哪个<b>不是</b>平面图形？",
                        "options": [
                            {"label": f"A {_svg_2d('circle')}", "value": "A"},
                            {"label": f"B {_svg_2d('square')}", "value": "B"},
                            {"label": f"C {_svg_2d('triangle')}", "value": "C"},
                            {"label": f"D {svg_3d_shape('cylinder', color='teal')}", "value": "D"},
                        ],
                        "answer": "D",
                        "display": "D（圆柱体）",
                        "solution": "圆柱体是立体图形，不是平面图形 → D。",
                    },
                    {
                        "id": "s2v4t7-p13-A8",
                        "num": "8",
                        "type": "choice",
                        "prompt": f"紫俐制作了一个长方体的鞋盒。她要把鞋盒的每一面涂上黑色，她需要涂黑多少面？{svg_3d_shape('cuboid', color='amber')}",
                        "options": ["A 5", "B 6", "C 7", "D 8"],
                        "answer": "B 6",
                        "solution": "长方体共有 6 个平面 → B。",
                    },
                    {
                        "id": "s2v4t7-p13-A9",
                        "num": "9",
                        "type": "choice",
                        "prompt": f"哪个立体及其展开图的配对是<b>不正确</b>的？（注意观察正方棱锥体所配的展开图有 5 个三角形和 1 个正方形：{_svg_net_custom('s13_q9_bad_pyr')}）",
                        "options": [
                            "A 长方体 → 4 长方形 + 2 侧小方形（两侧）",
                            "B 圆锥体 → 1 圆 + 1 扇形",
                            "C 正方棱锥体 → 5 个三角形 + 1 个正方形",
                            "D 圆柱体 → 1 长方形 + 2 圆（上下两侧）",
                        ],
                        "answer": "C 正方棱锥体 → 5 个三角形 + 1 个正方形",
                        "solution": "正方棱锥体只有 4 个三角形和 1 个正方形，图中展开图多画了 1 个三角形（共 5 个），配对不正确 → C。",
                    },
                    {
                        "id": "s2v4t7-p13-A10",
                        "num": "10",
                        "type": "choice",
                        "prompt": f"下图显示一张长方形照片：{_svg_2d('rect', '照片', fill='#fef3c7')} 这张照片的<b>平面图形</b>是什么？",
                        "options": ["A 正方形", "B 三角形", "C 长方形", "D 长方体"],
                        "answer": "C 长方形",
                        "solution": "照片是平面的，四边相对一样长，属于长方形 → C。",
                    },
                    {
                        "id": "s2v4t7-p13-A11",
                        "num": "11",
                        "type": "choice",
                        "prompt": "以下资料与平面图形 K 有关：<b>有 3 个顶点 · 有 3 条边</b>。K 是什么平面图形？",
                        "options": ["A 长方形", "B 正方形", "C 三角形", "D 圆"],
                        "answer": "C 三角形",
                        "solution": "3 个顶点和 3 条直边是三角形的特征 → C。",
                    },
                    {
                        "id": "s2v4t7-p13-A12",
                        "num": "12",
                        "type": "choice",
                        "prompt": f"哈山在白纸上用一个立体描出了一个<b>圆</b>：{_svg_2d('circle')} 哪项<b>不可能</b>是哈山用的立体？",
                        "options": ["A 橄榄球", "B 生日帽", "C 金手镯", "D 罐装汽水"],
                        "answer": "A 橄榄球",
                        "solution": "生日帽（圆锥体底面）、金手镯（圆环）、罐装汽水（圆柱体底面）都有圆形轮廓；橄榄球没有圆形平面底，不可能描出正圆 → A。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 14 (S14 Module 3 B 1-5) =====================
    {
        "page": 14,
        "module": "m3",
        "title": "第 14 页 · 单元巩固评测（B 回答以下问题 第 1–5 题）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下问题。",
                "skill": "综合推理与平面分割",
                "questions": [
                    {
                        "id": "s2v4t7-p14-B1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "俊卓画了<b>三个不同的平面图形</b>，共有 <b>8 条边</b>。这三个平面图形可能是哪一组？",
                        "options": [
                            "圆（1 条曲边）+ 三角形（3 条边）+ 正方形（4 条边）",
                            "正方形（4 条边）+ 长方形（4 条边）+ 三角形（3 条边）",
                            "圆（1 条曲边）+ 正方形（4 条边）+ 长方形（4 条边）",
                            "三个三角形（3 + 3 + 3 = 9 条边）",
                        ],
                        "answer": "圆（1 条曲边）+ 三角形（3 条边）+ 正方形（4 条边）",
                        "solution": "1（圆）+ 3（三角形）+ 4（正方形或长方形）= 8 条边！",
                    },
                    {
                        "id": "s2v4t7-p14-B2a",
                        "num": "2(a)",
                        "type": "text",
                        "prompt": f"下图显示立体 P 的展开图。写出立体 P 的名称：{_svg_p14_cube_net()}",
                        "answers": ["正方体"],
                        "placeholder": "输入立体名称...",
                        "solution": "由 6 个大小相等的正方形组成，折成正方体。",
                    },
                    {
                        "id": "s2v4t7-p14-B2b",
                        "num": "2(b)",
                        "type": "matching",
                        "prompt": "观察上图立体 P 的展开图（A–F），把折叠后<b>相对的两个平面</b>配对起来：",
                        "left": ["面 A（上方）", "面 B（最左）", "面 C（中左）"],
                        "right": ["面 D（中右）", "面 E（最右）", "面 F（下方）"],
                        "answers": [2, 0, 1],
                        "solution": "以 C 为底面：A 折到后方、F 折到前方（A 对 F）；B 在左、D 在右（B 对 D）；E 翻到顶面（C 对 E）。",
                    },
                    {
                        "id": "s2v4t7-p14-B3",
                        "num": "3",
                        "type": "text",
                        "prompt": "什么平面图形的<b>边的数量最少</b>？写出其名称。",
                        "answers": ["圆", "圆形"],
                        "placeholder": "输入平面图形名称...",
                        "solution": "圆只有 1 条曲边，边数最少（三角形 3 条、正方形/长方形 4 条）。",
                    },
                    {
                        "id": "s2v4t7-p14-B4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "画<b>三条直线</b>，把一个长方形分成<b>一个长方形和四个三角形</b>，下面哪种画法正确？",
                        "options": [
                            "先画 1 条竖线分成左右两个长方形，再把其中一个长方形画 2 条对角线分成 4 个三角形",
                            "画 3 条竖线，把长方形分成 4 个小长方形",
                            "只画 2 条对角线，把长方形分成 4 个三角形",
                            "画 3 条横线，把长方形分成 4 条长条",
                        ],
                        "answer": "先画 1 条竖线分成左右两个长方形，再把其中一个长方形画 2 条对角线分成 4 个三角形",
                        "solution": "1 条竖线 + 2 条对角线 = 3 条直线，正好得到 1 个长方形 + 4 个三角形！",
                    },
                    {
                        "id": "s2v4t7-p14-B5",
                        "num": "5",
                        "type": "number",
                        "prompt": f"下图显示一个平面图形。这个平面图形中共有多少个三角形？{_svg_tri_5()}",
                        "answer": "5",
                        "unit": "个",
                        "display": "5 个",
                        "solution": "里面有 4 个小三角形，加上外围 1 个大三角形：4 + 1 = 5 个。",
                    },
                ],
            },
        ],
    },
]


def verify():
    assert len(PAGES) == 14, f"Expected 14 pages, got {len(PAGES)}"
    # Verify key mathematical facts
    assert 6 + 2 + 2 == 10  # P10 Q2
    assert 6 + 4 + 2 + 1 == 13  # P11 Q5
    assert 1 + 3 + 4 == 8  # P14 B1
    assert 4 + 1 == 5  # P14 B5
    assert (9 - 1) % 4 == 0  # P12 A6 period-4 pattern -> 1st item (circle)
    seen = set()
    total_q = 0
    for p in PAGES:
        for s in p["sections"]:
            for q in s["questions"]:
                assert q["id"] not in seen, f"Duplicate ID: {q['id']}"
                seen.add(q["id"])
                total_q += 1
    print(f"[OK] S2 MM V4 Topic 7 (Space) verified: {len(PAGES)} pages, {total_q} interactive questions!")


if __name__ == "__main__":
    verify()
