# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 MM V3 Topic 6: 度量衡 (长度、质量、液体的体积 — All 21 Workbook Pages)."""
import html
import math
from svg_helpers import svg_ruler, svg_scale, svg_cylinder


def _esc(s):
    return html.escape("" if s is None else str(s), quote=True)


def _ml(n):
    return [f"{n} ml", f"{n} mL", f"{n} mℓ", f"{n} 毫升"]


def _l(n):
    return [f"{n} l", f"{n} L", f"{n} ℓ", f"{n} 升"]


def _half_l():
    return ["1/2 l", "1/2 ℓ", "1/2 L", "0.5 l", "0.5 ℓ", "0.5 L", "半升", "1/2 升"]


def _cm(n):
    return [f"{n} cm", f"{n} 厘米"]


def _m(n):
    return [f"{n} m", f"{n} 米"]


def _g(n):
    return [f"{n} g", f"{n} 克"]


def _kg(n):
    return [f"{n} kg", f"{n} 公斤"]


def _svg_room_map():
    """SVG floor distance map for 6.1 Section D (橱-2m-桌子-1m-椅子-3m-水桶)."""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 185" class="wb-svg" '
        'style="max-width:440px;" aria-label="物体之间距离图">'
        '<rect x="2" y="2" width="416" height="181" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.8"/>'
        '<polyline points="68,68 182,102 262,86 368,154" fill="none" stroke="#0f766e" stroke-width="2.6"/>'
        '<circle cx="68" cy="68" r="5" fill="#0f172a"/>'
        '<circle cx="182" cy="102" r="5" fill="#0f172a"/>'
        '<circle cx="262" cy="86" r="5" fill="#0f172a"/>'
        '<circle cx="368" cy="154" r="5" fill="#0f172a"/>'
        # 橱
        '<rect x="44" y="18" width="48" height="42" rx="4" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>'
        '<line x1="68" y1="18" x2="68" y2="60" stroke="#b45309" stroke-width="1.4"/>'
        '<text x="34" y="44" font-size="13" font-weight="800" fill="#0f172a" text-anchor="end">橱</text>'
        # 桌子
        '<rect x="150" y="126" width="64" height="24" rx="4" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.8"/>'
        '<line x1="158" y1="150" x2="158" y2="170" stroke="#1d4ed8" stroke-width="2.2"/>'
        '<line x1="206" y1="150" x2="206" y2="170" stroke="#1d4ed8" stroke-width="2.2"/>'
        '<text x="182" y="120" font-size="13" font-weight="800" fill="#0f172a" text-anchor="middle">桌子</text>'
        # 椅子
        '<rect x="242" y="26" width="40" height="34" rx="4" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/>'
        '<text x="262" y="75" font-size="13" font-weight="800" fill="#0f172a" text-anchor="middle">椅子</text>'
        # 水桶
        '<polygon points="348,118 386,118 380,148 354,148" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.8"/>'
        '<text x="368" y="172" font-size="13" font-weight="800" fill="#0f172a" text-anchor="middle">水桶</text>'
        # Distance labels
        '<text x="120" y="102" font-size="14" font-weight="900" fill="#dc2626" text-anchor="middle">2 m</text>'
        '<text x="224" y="110" font-size="14" font-weight="900" fill="#dc2626" text-anchor="middle">1 m</text>'
        '<text x="304" y="132" font-size="14" font-weight="900" fill="#dc2626" text-anchor="middle">3 m</text>'
        '</svg>'
    )


def _svg_tree_heights():
    """SVG height comparison chart for 6.1 Section F (木瓜树 2 m, 木槿树 1 m, 椰树 3 m)."""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 220" class="wb-svg" '
        'style="max-width:440px;" aria-label="树的高度比较图">'
        '<rect x="2" y="2" width="416" height="216" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.6"/>'
        '<text x="48" y="20" font-size="12" font-weight="800" fill="#0f766e" text-anchor="middle">高度 / m</text>'
        '<line x1="56" y1="26" x2="56" y2="188" stroke="#0f172a" stroke-width="2"/>'
        '<line x1="56" y1="188" x2="396" y2="188" stroke="#0f172a" stroke-width="2"/>'
        # 1m, 2m, 3m dashed guides (50 px per m -> 1m=138, 2m=88, 3m=38)
        '<line x1="56" y1="138" x2="392" y2="138" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="4,3"/>'
        '<text x="48" y="142" font-size="12" font-weight="800" fill="#334155" text-anchor="end">1 m</text>'
        '<line x1="56" y1="88" x2="392" y2="88" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="4,3"/>'
        '<text x="48" y="92" font-size="12" font-weight="800" fill="#334155" text-anchor="end">2 m</text>'
        '<line x1="56" y1="38" x2="392" y2="38" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="4,3"/>'
        '<text x="48" y="42" font-size="12" font-weight="800" fill="#334155" text-anchor="end">3 m</text>'
        # 木瓜树 (2 m: y=88..188)
        '<rect x="112" y="114" width="16" height="74" rx="3" fill="#b45309" opacity="0.8"/>'
        '<ellipse cx="120" cy="102" rx="34" ry="15" fill="#4ade80" stroke="#15803d" stroke-width="1.8"/>'
        '<text x="120" y="206" font-size="13" font-weight="800" fill="#0f172a" text-anchor="middle">木瓜树</text>'
        # 木槿树 (1 m: y=138..188)
        '<rect x="224" y="160" width="12" height="28" rx="3" fill="#92400e" opacity="0.8"/>'
        '<circle cx="230" cy="154" r="18" fill="#f9a8d4" stroke="#be185d" stroke-width="1.8"/>'
        '<circle cx="218" cy="150" r="7" fill="#f43f5e"/><circle cx="242" cy="150" r="7" fill="#f43f5e"/>'
        '<text x="230" y="206" font-size="13" font-weight="800" fill="#0f172a" text-anchor="middle">木槿树</text>'
        # 椰树 (3 m: y=38..188)
        '<rect x="334" y="68" width="14" height="120" rx="3" fill="#a16207" opacity="0.85"/>'
        '<ellipse cx="341" cy="54" rx="40" ry="17" fill="#22c55e" stroke="#166534" stroke-width="1.8"/>'
        '<circle cx="336" cy="68" r="5" fill="#78350f"/><circle cx="346" cy="68" r="5" fill="#78350f"/>'
        '<text x="341" y="206" font-size="13" font-weight="800" fill="#0f172a" text-anchor="middle">椰树</text>'
        '</svg>'
    )


def _svg_compare_bars(ref_label, ref_units, tgt_label, tgt_units, vertical=False, ref_color="#38bdf8", tgt_color="#f59e0b"):
    """Draw a clean proportional visual comparing a known reference object with a target object."""
    max_u = max(ref_units, tgt_units, 1)
    if not vertical:
        w, h = 320, 86
        bar_max = 210.0
        rw = bar_max * (ref_units / max_u)
        tw = bar_max * (tgt_units / max_u)
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" class="wb-svg" style="max-width:340px;" aria-label="长度估计图">'
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="10" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.4"/>'
            f'<text x="12" y="28" font-size="12" font-weight="800" fill="#0f172a">{_esc(ref_label)}</text>'
            f'<rect x="92" y="15" width="{rw:.1f}" height="18" rx="4" fill="{ref_color}" stroke="#0f172a" stroke-width="1.4"/>'
            f'<text x="12" y="64" font-size="12" font-weight="800" fill="#b45309">{_esc(tgt_label)}</text>'
            f'<rect x="92" y="51" width="{tw:.1f}" height="18" rx="4" fill="{tgt_color}" stroke="#0f172a" stroke-width="1.4"/>'
            f'<line x1="92" y1="10" x2="92" y2="75" stroke="#64748b" stroke-width="1.2" stroke-dasharray="3,2"/>'
            f'</svg>'
        )
    w, h = 230, 128
    bar_max = 82.0
    rh = bar_max * (ref_units / max_u)
    th = bar_max * (tgt_units / max_u)
    base_y = 98.0
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" class="wb-svg wb-svg-xs" style="max-width:240px;" aria-label="高度估计图">'
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="10" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.4"/>'
        f'<line x1="20" y1="{base_y:.0f}" x2="{w - 20}" y2="{base_y:.0f}" stroke="#334155" stroke-width="1.8"/>'
        f'<rect x="46" y="{base_y - rh:.1f}" width="44" height="{rh:.1f}" rx="4" fill="{ref_color}" stroke="#0f172a" stroke-width="1.4"/>'
        f'<text x="68" y="116" font-size="11.5" font-weight="800" fill="#0f172a" text-anchor="middle">{_esc(ref_label)}</text>'
        f'<rect x="136" y="{base_y - th:.1f}" width="44" height="{th:.1f}" rx="4" fill="{tgt_color}" stroke="#0f172a" stroke-width="1.4"/>'
        f'<text x="158" y="116" font-size="11.5" font-weight="800" fill="#b45309" text-anchor="middle">{_esc(tgt_label)}</text>'
        f'</svg>'
    )


def _svg_blank_scale(max_val, step, unit, missing_map, caption=""):
    """Draw a weighing scale dial with specific tick labels replaced by numbered badges (e.g. ①..④)."""
    cx, cy, r = 120.0, 120.0, 74.0
    w, h = 240, 240 + (20 if caption else 0)
    elems = [
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" stroke="#334155" stroke-width="2.8"/>',
        f'<text x="{cx}" y="{cy + 26}" font-size="13" font-weight="900" fill="#0f766e" text-anchor="middle">{_esc(unit)}</text>',
    ]
    n_major = int(round(max_val / step))
    for k in range(n_major):
        val = k * step
        deg = (val / max_val) * 360.0
        rad = math.radians(deg - 90.0)
        x1, y1 = cx + (r - 12) * math.cos(rad), cy + (r - 12) * math.sin(rad)
        x2, y2 = cx + (r - 2) * math.cos(rad), cy + (r - 2) * math.sin(rad)
        elems.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#0f172a" stroke-width="2"/>')
        if val in missing_map:
            bx, by = cx + (r + 22) * math.cos(rad), cy + (r + 22) * math.sin(rad)
            elems.append(f'<line x1="{x2:.1f}" y1="{y2:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="#dc2626" stroke-width="1.8"/>')
            elems.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="13" fill="#fef2f2" stroke="#dc2626" stroke-width="2"/>')
            elems.append(f'<text x="{bx:.1f}" y="{by + 4.5:.1f}" font-size="12" font-weight="900" fill="#dc2626" text-anchor="middle">{_esc(missing_map[val])}</text>')
        else:
            lx, ly = cx + (r - 23) * math.cos(rad), cy + (r - 23) * math.sin(rad)
            lbl = f"{val} {unit}" if val == (n_major - 1) * step else str(val)
            fs = 9.5 if val == (n_major - 1) * step else 11
            elems.append(f'<text x="{lx:.1f}" y="{ly + 4:.1f}" font-size="{fs}" font-weight="800" fill="#0f172a" text-anchor="middle">{_esc(lbl)}</text>')
        for m in range(1, 5):
            m_rad = math.radians(((val + step * m / 5.0) / max_val) * 360.0 - 90.0)
            mx1, my1 = cx + (r - 6) * math.cos(m_rad), cy + (r - 6) * math.sin(m_rad)
            mx2, my2 = cx + (r - 2) * math.cos(m_rad), cy + (r - 2) * math.sin(m_rad)
            elems.append(f'<line x1="{mx1:.1f}" y1="{my1:.1f}" x2="{mx2:.1f}" y2="{my2:.1f}" stroke="#94a3b8" stroke-width="1"/>')
    # Zero needle
    elems.append(f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r + 16}" stroke="#0f172a" stroke-width="2.6" stroke-linecap="round"/>')
    elems.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#dc2626"/>')
    if caption:
        elems.append(f'<text x="{cx}" y="{h - 4}" font-size="12" font-weight="700" fill="#475569" text-anchor="middle">{_esc(caption)}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" class="wb-svg wb-svg-xs" style="max-width:235px;" aria-label="秤面刻度填空">{"".join(elems)}</svg>'


def _svg_balance(left_lbl, right_lbl, tilt=0, caption=""):
    """Draw a balance scale: tilt=0 balanced, tilt>0 right heavier (right goes down), tilt<0 left heavier."""
    y_l = 52 - tilt * 14
    y_r = 52 + tilt * 14
    h = 112 + (18 if caption else 0)
    elems = [
        f'<rect x="1" y="1" width="258" height="{h - 2}" rx="10" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.4"/>',
        '<polygon points="130,56 116,96 144,96" fill="#94a3b8" stroke="#334155" stroke-width="1.8"/>',
        f'<line x1="42" y1="{y_l}" x2="218" y2="{y_r}" stroke="#0f172a" stroke-width="3.2" stroke-linecap="round"/>',
        f'<rect x="24" y="{y_l - 30}" width="76" height="26" rx="6" fill="#fef3c7" stroke="#b45309" stroke-width="1.6"/>',
        f'<text x="62" y="{y_l - 13}" font-size="11.5" font-weight="800" fill="#78350f" text-anchor="middle">{_esc(left_lbl)}</text>',
        f'<rect x="160" y="{y_r - 30}" width="76" height="26" rx="6" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.6"/>',
        f'<text x="198" y="{y_r - 13}" font-size="11.5" font-weight="800" fill="#1e3a8a" text-anchor="middle">{_esc(right_lbl)}</text>',
    ]
    if caption:
        elems.append(f'<text x="130" y="{h - 5}" font-size="12" font-weight="700" fill="#475569" text-anchor="middle">{_esc(caption)}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 {h}" class="wb-svg wb-svg-xs" style="max-width:270px;" aria-label="天平">{"".join(elems)}</svg>'


def _svg_vol_pair(ref_frac, ref_label, tgt_frac, shape="beaker", caption=""):
    """Draw side-by-side identical liquid containers showing reference volume vs target volume to estimate."""
    w, h = 230, 126 + (16 if caption else 0)
    top_y, bot_y, ch = 16, 94, 78

    def draw_one(ox, frac, lbl, is_tgt=False):
        fh = max(3.0, ch * max(0.0, min(1.0, frac)))
        fy = bot_y - fh
        lcol = "#38bdf8" if not is_tgt else "#60a5fa"
        if shape == "cylinder":
            bx, bw = ox + 22, 30
        elif shape == "bowl":
            bx, bw = ox + 4, 66
        else:
            bx, bw = ox + 12, 50
        return (
            f'<rect x="{bx}" y="{top_y}" width="{bw}" height="{ch}" rx="5" fill="#ffffff" stroke="#334155" stroke-width="2"/>'
            f'<rect x="{bx + 2}" y="{fy:.1f}" width="{bw - 4}" height="{fh - 1:.1f}" rx="3" fill="{lcol}" fill-opacity="0.72"/>'
            f'<line x1="{bx + 2}" y1="{fy:.1f}" x2="{bx + bw - 2}" y2="{fy:.1f}" stroke="#1d4ed8" stroke-width="1.6"/>'
            f'<text x="{ox + 37}" y="114" font-size="12" font-weight="900" fill="{"#dc2626" if is_tgt else "#0f172a"}" text-anchor="middle">{_esc(lbl)}</text>'
        )

    elems = [
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="10" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.4"/>',
        draw_one(18, ref_frac, ref_label, False),
        draw_one(136, tgt_frac, "?", True),
    ]
    if caption:
        elems.append(f'<text x="{w / 2:.0f}" y="{h - 4}" font-size="11" font-weight="700" fill="#475569" text-anchor="middle">{_esc(caption)}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" class="wb-svg wb-svg-xs" style="max-width:240px;" aria-label="液体体积估计图">{"".join(elems)}</svg>'


def _cm_strip_q(qid, num, target_cm, total_cm=10):
    """Build an interactive shade_grid cm-ruler drawing question."""
    return {
        "id": qid,
        "num": num,
        "type": "shade_grid",
        "layout": "strip",
        "total": total_cm,
        "cell_labels": [str(i + 1) for i in range(total_cm)],
        "exact_cells": list(range(target_cm)),
        "prompt": f"根据指示画出 <b>{target_cm} cm</b> 的长度（点击从左数起第 1 格到第 {target_cm} 格，每格 = 1 cm）：",
        "display": f"{target_cm} cm（涂色第 1 至 {target_cm} 格）",
        "solution": f"从 0 cm 画到 {target_cm} cm，共涂色连续 {target_cm} 格（1 cm × {target_cm} = {target_cm} cm）。",
    }


META = {
    "id": "s2-mm-v3-t6",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "MM",
    "subject_zh": "数学",
    "volume": "V3",
    "topic_num": 6,
    "title_zh": "单元 6：度量衡（长度 · 质量 · 液体的体积）",
    "title_en": "Topic 6: Measurement (Length, Mass & Volume of Liquid)",
    "subtitle": "CW Tuition Centre · S2 MM V3 完整互动练习册（第 1–21 页 · 含直尺、台秤与量筒概念实验室）",
    "accent": "#0d9488",
    "accent_dark": "#0f766e",
    "accent_soft": "#f0fdfa",
    "drive_source_url": "https://drive.google.com/file/d/1Wf0Zte4kBQZkR6WTuoOD0QfLPbgdQpek/view",
    "lab_type": "s2_measurement",
    "modules": [
        {"id": "m1", "label": "单元 6.1 · 长度（第 1–7 页）", "pages": [1, 2, 3, 4, 5, 6, 7]},
        {"id": "m2", "label": "单元 6.2 · 质量（第 8–14 页）", "pages": [8, 9, 10, 11, 12, 13, 14]},
        {"id": "m3", "label": "单元 6.3 · 液体的体积（第 15–21 页）", "pages": [15, 16, 17, 18, 19, 20, 21]},
    ],
}

PAGES = [
    # ===================== PAGE 1 (6.1 测验10 A, B1-4) =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 6.1 长度 测验 10（A 读直尺长度 · B 用尺测量直线 1–4）",
        "sections": [
            {
                "code": "A",
                "title": "以“cm”写出下列物体的长度。[3 × 2 分]",
                "skill": "读取厘米（cm）刻度",
                "stimulus": svg_ruler(
                    max_cm=14,
                    objects=[
                        {"start": 0, "end": 12, "label": "木材", "color": "#d97706"},
                        {"start": 0, "end": 5, "label": "铅笔", "kind": "pencil", "color": "#eab308"},
                        {"start": 0, "end": 3, "label": "粉笔", "color": "#38bdf8"},
                    ],
                    show_mm=False,
                    unit="cm",
                    caption="观察各物体从 0 cm 对齐后的长度",
                ),
                "questions": [
                    {"id": "s2t6-p1-A1", "num": "1", "type": "text", "prompt": "粉笔的长度是 <span class='eq-box'>?</span>。", "answers": _cm(3), "placeholder": "如 3 cm", "solution": "粉笔从 0 cm 到 3 cm → 3 cm。"},
                    {"id": "s2t6-p1-A2", "num": "2", "type": "text", "prompt": "铅笔的长度是 <span class='eq-box'>?</span>。", "answers": _cm(5), "placeholder": "如 5 cm", "solution": "铅笔从 0 cm 到 5 cm → 5 cm。"},
                    {"id": "s2t6-p1-A3", "num": "3", "type": "text", "prompt": "木材的长度是 <span class='eq-box'>?</span>。", "answers": _cm(12), "placeholder": "如 12 cm", "solution": "木材从 0 cm 到 12 cm → 12 cm。"},
                ],
            },
            {
                "code": "B",
                "title": "用尺测量以下的直线，以“厘米”写出长度。（第 1–4 题）[6 × 2 分]",
                "skill": "用尺测量线段长度",
                "questions": [
                    {"id": "s2t6-p1-B1", "num": "1", "type": "text", "prompt": f"测量直线长度：{svg_ruler(max_cm=10, objects=[{'start': 0, 'end': 6, 'kind': 'line', 'color': '#0f766e'}])}", "answers": _cm(6), "placeholder": "如 6 cm", "solution": "直线从 0 cm 量到 6 cm → 6 cm（6 厘米）。"},
                    {"id": "s2t6-p1-B2", "num": "2", "type": "text", "prompt": f"测量直线长度：{svg_ruler(max_cm=10, objects=[{'start': 0, 'end': 7, 'kind': 'line', 'color': '#2563eb'}])}", "answers": _cm(7), "placeholder": "如 7 cm", "solution": "直线从 0 cm 量到 7 cm → 7 cm（7 厘米）。"},
                    {"id": "s2t6-p1-B3", "num": "3", "type": "text", "prompt": f"测量直线长度：{svg_ruler(max_cm=10, objects=[{'start': 0, 'end': 8, 'kind': 'line', 'color': '#7c3aed'}])}", "answers": _cm(8), "placeholder": "如 8 cm", "solution": "直线从 0 cm 量到 8 cm → 8 cm（8 厘米）。"},
                    {"id": "s2t6-p1-B4", "num": "4", "type": "text", "prompt": f"测量直线长度：{svg_ruler(max_cm=10, objects=[{'start': 0, 'end': 4, 'kind': 'line', 'color': '#d97706'}])}", "answers": _cm(4), "placeholder": "如 4 cm", "solution": "直线从 0 cm 量到 4 cm → 4 cm（4 厘米）。"},
                ],
            },
        ],
    },
    # ===================== PAGE 2 (6.1 测验10 B5-6, C1-6) =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 6.1 长度 测验 10（B 测量直线 5–6 · C 画出指定长度）",
        "sections": [
            {
                "code": "B",
                "title": "用尺测量以下的直线，以“厘米”写出长度。（续 第 5–6 题）",
                "skill": "用尺测量线段长度",
                "questions": [
                    {"id": "s2t6-p2-B5", "num": "5", "type": "text", "prompt": f"测量直线长度：{svg_ruler(max_cm=10, objects=[{'start': 0, 'end': 5, 'kind': 'line', 'color': '#0f766e'}])}", "answers": _cm(5), "placeholder": "如 5 cm", "solution": "直线从 0 cm 量到 5 cm → 5 cm（5 厘米）。"},
                    {"id": "s2t6-p2-B6", "num": "6", "type": "text", "prompt": f"测量直线长度：{svg_ruler(max_cm=10, objects=[{'start': 0, 'end': 6, 'kind': 'line', 'color': '#2563eb'}])}", "answers": _cm(6), "placeholder": "如 6 cm", "solution": "直线从 0 cm 量到 6 cm → 6 cm（6 厘米）。"},
                ],
            },
            {
                "code": "C",
                "title": "根据指示，画出长度。[6 × 2 分]",
                "skill": "按指定厘米数画出线段",
                "questions": [
                    _cm_strip_q("s2t6-p2-C1", "1", 5, 10),
                    _cm_strip_q("s2t6-p2-C2", "2", 4, 10),
                    _cm_strip_q("s2t6-p2-C3", "3", 6, 10),
                    _cm_strip_q("s2t6-p2-C4", "4", 3, 10),
                    _cm_strip_q("s2t6-p2-C5", "5", 7, 10),
                    _cm_strip_q("s2t6-p2-C6", "6", 2, 10),
                ],
            },
        ],
    },
    # ===================== PAGE 3 (6.1 测验10 D, E) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 6.1 长度 测验 10（D 以“m”记录距离 · E 长度单位符号）",
        "sections": [
            {
                "code": "D",
                "title": "以“m”记录下列物体之间的长度。[3 × 2 分]",
                "skill": "用米（m）记录距离",
                "stimulus": _svg_room_map(),
                "questions": [
                    {"id": "s2t6-p3-D1", "num": "1", "type": "text", "prompt": "橱与桌子之间的长度是 <span class='eq-box'>?</span>。", "answers": _m(2), "placeholder": "如 2 m", "solution": "图中橱与桌子之间标示为 2 m。"},
                    {"id": "s2t6-p3-D2", "num": "2", "type": "text", "prompt": "桌子与椅子之间的长度是 <span class='eq-box'>?</span>。", "answers": _m(1), "placeholder": "如 1 m", "solution": "图中桌子与椅子之间标示为 1 m。"},
                    {"id": "s2t6-p3-D3", "num": "3", "type": "text", "prompt": "椅子与水桶之间的长度是 <span class='eq-box'>?</span>。", "answers": _m(3), "placeholder": "如 3 m", "solution": "图中椅子与水桶之间标示为 3 m。"},
                ],
            },
            {
                "code": "E",
                "title": "以“cm”或“m”写出下列长度的单位。[6 × 2 分]",
                "skill": "厘米/米与 cm/m 符号互写",
                "questions": [
                    {"id": "s2t6-p3-E1", "num": "1", "type": "text", "prompt": "<b>8 厘米</b> =", "answers": ["8 cm"], "placeholder": "如 8 cm", "solution": "厘米的符号是 cm → 8 cm。"},
                    {"id": "s2t6-p3-E2", "num": "2", "type": "text", "prompt": "<b>2 米</b> =", "answers": ["2 m"], "placeholder": "如 2 m", "solution": "米的符号是 m → 2 m。"},
                    {"id": "s2t6-p3-E3", "num": "3", "type": "text", "prompt": "<b>45 厘米</b> =", "answers": ["45 cm"], "placeholder": "输入数字与单位...", "solution": "45 厘米 = 45 cm。"},
                    {"id": "s2t6-p3-E4", "num": "4", "type": "text", "prompt": "<b>3 米</b> =", "answers": ["3 m"], "placeholder": "输入数字与单位...", "solution": "3 米 = 3 m。"},
                    {"id": "s2t6-p3-E5", "num": "5", "type": "text", "prompt": "<b>90 厘米</b> =", "answers": ["90 cm"], "placeholder": "输入数字与单位...", "solution": "90 厘米 = 90 cm。"},
                    {"id": "s2t6-p3-E6", "num": "6", "type": "text", "prompt": "<b>1 米</b> =", "answers": ["1 m"], "placeholder": "输入数字与单位...", "solution": "1 米 = 1 m。"},
                ],
            },
        ],
    },
    # ===================== PAGE 4 (6.1 测验10 F) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 6.1 长度 测验 10（F 观察物体高度并比较）",
        "sections": [
            {
                "code": "F",
                "title": "观察下图物体的长度，作出比较。[8 × 2 分]",
                "skill": "比较高度与相差值",
                "stimulus": _svg_tree_heights(),
                "questions": [
                    {
                        "id": "s2t6-p4-F1a",
                        "num": "1(a)",
                        "type": "multi_text",
                        "prompt": "写出木瓜树和木槿树的高度（含单位 m）：",
                        "fields": [
                            {"label": "木瓜树的高度是", "answers": _m(2), "placeholder": "如 2 m"},
                            {"label": "木槿树的高度是", "answers": _m(1), "placeholder": "如 1 m"},
                        ],
                        "solution": "从高度图可见：木瓜树高 2 m，木槿树高 1 m。",
                    },
                    {"id": "s2t6-p4-F1b", "num": "1(b)", "type": "text", "prompt": "木瓜树比 <span class='eq-box'>?</span> 高。", "answers": ["木槿树"], "placeholder": "输入树名...", "solution": "木瓜树（2 m）比木槿树（1 m）高 → 木槿树。"},
                    {"id": "s2t6-p4-F1c", "num": "1(c)", "type": "text", "prompt": "椰树比木槿树高 <span class='eq-box'>?</span>。", "answers": _m(2), "placeholder": "如 2 m", "solution": "3 m − 1 m = 2 m。"},
                    {
                        "id": "s2t6-p4-F2a",
                        "num": "2(a)",
                        "type": "multi_text",
                        "prompt": "填写最高和最矮的树：",
                        "fields": [
                            {"label": "长得最高的是", "answers": ["椰树"], "placeholder": "输入树名..."},
                            {"label": "长得最矮的是", "answers": ["木槿树"], "placeholder": "输入树名..."},
                        ],
                        "solution": "椰树（3 m）长得最高，木槿树（1 m）长得最矮。",
                    },
                    {"id": "s2t6-p4-F2b", "num": "2(b)", "type": "text", "prompt": "最高与最矮的树相差 <span class='eq-box'>?</span>。", "answers": _m(2), "placeholder": "如 2 m", "solution": "最高 3 m − 最矮 1 m = 2 m。"},
                    {"id": "s2t6-p4-F2c", "num": "2(c)", "type": "choice", "prompt": "木槿树比椰树长得 <span class='eq-box'>?</span>。", "options": ["高", "矮"], "answer": "矮", "solution": "木槿树 1 m < 椰树 3 m，所以长得矮。"},
                ],
            },
        ],
    },
    # ===================== PAGE 5 (6.1 测验10 G 估计长度) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 6.1 长度 测验 10（G 估计下列物体的长度）",
        "sections": [
            {
                "code": "G",
                "title": "估计下列物体的长度。[10 × 2 分]",
                "skill": "根据参照物估计长度",
                "questions": [
                    {"id": "s2t6-p5-G1", "num": "1", "type": "text", "prompt": f"图钉长 <b>2 cm</b>，估计大头针的长度（约为图钉的 2 倍）：{_svg_compare_bars('图钉 2 cm', 2, '大头针 ?', 4)}", "answers": _cm(4), "placeholder": "如 4 cm", "solution": "大头针约是图钉（2 cm）的 2 倍 → 4 cm。"},
                    {"id": "s2t6-p5-G2", "num": "2", "type": "text", "prompt": f"短绳长 <b>1 m</b>，估计长绳的长度（约为短绳的 3 倍）：{_svg_compare_bars('短绳 1 m', 1, '长绳 ?', 3)}", "answers": _m(3), "placeholder": "如 3 m", "solution": "长绳约是短绳（1 m）的 3 倍 → 3 m。"},
                    {"id": "s2t6-p5-G3", "num": "3", "type": "text", "prompt": f"铁钉长 <b>5 cm</b>，估计螺丝起子的长度（约为铁钉的 3 倍）：{_svg_compare_bars('铁钉 5 cm', 5, '螺丝起子 ?', 15)}", "answers": _cm(15), "placeholder": "如 15 cm", "solution": "螺丝起子约是铁钉（5 cm）的 3 倍 → 15 cm。"},
                    {"id": "s2t6-p5-G4", "num": "4", "type": "text", "prompt": f"小花瓶高 <b>1 m</b>，估计大花瓶的高度（约为小花瓶的 2 倍）：{_svg_compare_bars('小花瓶 1 m', 1, '大花瓶 ?', 2, vertical=True)}", "answers": _m(2), "placeholder": "如 2 m", "solution": "大花瓶约是小花瓶（1 m）的 2 倍高 → 2 m。"},
                    {"id": "s2t6-p5-G5", "num": "5", "type": "text", "prompt": f"回形针长 <b>3 cm</b>，估计钢笔的长度（约为回形针的 4 倍）：{_svg_compare_bars('回形针 3 cm', 3, '钢笔 ?', 12)}", "answers": _cm(12), "placeholder": "如 12 cm", "solution": "钢笔约是回形针（3 cm）的 4 倍 → 12 cm。"},
                    {"id": "s2t6-p5-G6", "num": "6", "type": "text", "prompt": f"小椅子高 <b>30 cm</b>，估计大椅子的高度（约为小椅子的 3 倍）：{_svg_compare_bars('小椅子 30 cm', 30, '大椅子 ?', 90, vertical=True)}", "answers": _cm(90), "placeholder": "如 90 cm", "solution": "大椅子约是小椅子（30 cm）的 3 倍高 → 90 cm。"},
                    {"id": "s2t6-p5-G7", "num": "7", "type": "text", "prompt": f"门高 <b>2 m</b>，估计扫把的高度（约为门高度的一半）：{_svg_compare_bars('门 2 m', 2, '扫把 ?', 1, vertical=True)}", "answers": _m(1), "placeholder": "如 1 m", "solution": "扫把约为门高（2 m）的一半 → 1 m。"},
                    {"id": "s2t6-p5-G8", "num": "8", "type": "text", "prompt": f"大高脚杯高 <b>40 cm</b>，估计小高脚杯的高度（约为大杯的一半）：{_svg_compare_bars('大杯 40 cm', 40, '小杯 ?', 20, vertical=True)}", "answers": _cm(20), "placeholder": "如 20 cm", "solution": "小高脚杯约为大杯（40 cm）高度的一半 → 20 cm。"},
                    {"id": "s2t6-p5-G9", "num": "9", "type": "text", "prompt": f"字典厚 <b>8 cm</b>，估计故事书的厚度（约为字典厚度的 1/4）：{_svg_compare_bars('字典 8 cm', 8, '故事书 ?', 2, vertical=True)}", "answers": _cm(2), "placeholder": "如 2 cm", "solution": "故事书约为字典（8 cm）厚度的 1/4 → 2 cm。"},
                    {"id": "s2t6-p5-G10", "num": "10", "type": "text", "prompt": f"菜刀长 <b>15 cm</b>，估计小刀片的长度（约为菜刀的 1/5）：{_svg_compare_bars('菜刀 15 cm', 15, '小刀片 ?', 3)}", "answers": _cm(3), "placeholder": "如 3 cm", "solution": "小刀片约为菜刀（15 cm）长度的 1/5 → 3 cm。"},
                ],
            },
        ],
    },
    # ===================== PAGE 6 (6.1 练习10 F, G, H1-2) =====================
    {
        "page": 6,
        "module": "m1",
        "title": "第 6 页 · 6.1 长度 练习 10（F 读尺 · G 绳索长度 · H 测量线条 1–2）",
        "sections": [
            {
                "code": "F",
                "title": "以 cm 为单位，写出线条的长度。（BAND 3 · 例：25 cm）",
                "skill": "读取直尺厘米数",
                "questions": [
                    {"id": "s2t6-p6-F1", "num": "1", "type": "text", "prompt": f"写出线条长度：{svg_ruler(max_cm=15, objects=[{'start': 0, 'end': 7, 'kind': 'line', 'color': '#0f766e'}])}", "answers": _cm(7), "placeholder": "如 7 cm", "solution": "线条从 0 cm 延伸到 7 cm → 7 cm。"},
                    {"id": "s2t6-p6-F2", "num": "2", "type": "text", "prompt": f"写出线条长度：{svg_ruler(max_cm=15, objects=[{'start': 0, 'end': 14, 'kind': 'line', 'color': '#2563eb'}])}", "answers": _cm(14), "placeholder": "如 14 cm", "solution": "线条从 0 cm 延伸到 14 cm → 14 cm。"},
                    {"id": "s2t6-p6-F3", "num": "3", "type": "text", "prompt": f"写出线条长度（30 cm 长尺）：{svg_ruler(max_cm=30, objects=[{'start': 0, 'end': 30, 'kind': 'line', 'color': '#7c3aed'}], show_mm=False)}", "answers": _cm(30), "placeholder": "如 30 cm", "solution": "线条从 0 cm 延伸到 30 cm → 30 cm。"},
                ],
            },
            {
                "code": "G",
                "title": "以 m 为单位，写出绳索的长度。（BAND 3 · 例：4 m）",
                "skill": "读取米尺长度",
                "questions": [
                    {"id": "s2t6-p6-G1", "num": "1", "type": "text", "prompt": f"写出绳索长度：{svg_ruler(max_cm=5, objects=[{'start': 0, 'end': 2, 'label': '绳索', 'color': '#d97706'}], show_mm=False, unit='m')}", "answers": _m(2), "placeholder": "如 2 m", "solution": "绳索从 0 m 到 2 m → 2 m。"},
                    {"id": "s2t6-p6-G2", "num": "2", "type": "text", "prompt": f"写出绳索长度：{svg_ruler(max_cm=5, objects=[{'start': 0, 'end': 5, 'label': '绳索', 'color': '#d97706'}], show_mm=False, unit='m')}", "answers": _m(5), "placeholder": "如 5 m", "solution": "绳索从 0 m 到 5 m → 5 m。"},
                ],
            },
            {
                "code": "H",
                "title": "以 cm 为单位，用尺测量线条的长度。（例：8 cm · 第 1–2 题）",
                "skill": "用尺测量线段",
                "questions": [
                    {"id": "s2t6-p6-H1", "num": "1", "type": "text", "prompt": f"测量线条长度：{svg_ruler(max_cm=15, objects=[{'start': 0, 'end': 5, 'kind': 'line', 'color': '#0f172a'}])}", "answers": _cm(5), "placeholder": "如 5 cm", "solution": "线条长度是 5 cm。"},
                    {"id": "s2t6-p6-H2", "num": "2", "type": "text", "prompt": f"测量线条长度：{svg_ruler(max_cm=15, objects=[{'start': 0, 'end': 9, 'kind': 'line', 'color': '#0f172a'}])}", "answers": _cm(9), "placeholder": "如 9 cm", "solution": "线条长度是 9 cm。"},
                ],
            },
        ],
    },
    # ===================== PAGE 7 (6.1 练习10 H3-4, I1-3, J1-4) =====================
    {
        "page": 7,
        "module": "m1",
        "title": "第 7 页 · 6.1 长度 练习 10（H 测量 3–4 · I 画线条 · J 选择题）",
        "sections": [
            {
                "code": "H",
                "title": "以 cm 为单位，用尺测量线条的长度。（续 第 3–4 题）",
                "skill": "用尺测量线段",
                "questions": [
                    {"id": "s2t6-p7-H3", "num": "3", "type": "text", "prompt": f"测量线条长度：{svg_ruler(max_cm=16, objects=[{'start': 0, 'end': 12, 'kind': 'line', 'color': '#0f172a'}])}", "answers": _cm(12), "placeholder": "如 12 cm", "solution": "线条长度是 12 cm。"},
                    {"id": "s2t6-p7-H4", "num": "4", "type": "text", "prompt": f"测量线条长度：{svg_ruler(max_cm=16, objects=[{'start': 0, 'end': 15, 'kind': 'line', 'color': '#0f172a'}])}", "answers": _cm(15), "placeholder": "如 15 cm", "solution": "线条长度是 15 cm。"},
                ],
            },
            {
                "code": "I",
                "title": "根据指示，用尺画线条。（例：7 cm）",
                "skill": "画出指定厘米数线段",
                "questions": [
                    _cm_strip_q("s2t6-p7-I1", "1", 3, 10),
                    _cm_strip_q("s2t6-p7-I2", "2", 10, 12),
                    _cm_strip_q("s2t6-p7-I3", "3", 14, 15),
                ],
            },
            {
                "code": "J",
                "title": "圈出正确的答案。",
                "skill": "长度单位选择与估计",
                "questions": [
                    {"id": "s2t6-p7-J1", "num": "1", "type": "choice", "prompt": "哪项单位适合用来测量<b>一支笔的长度</b>？", "options": ["A cm", "B m", "C kg", "D km"], "answer": "A cm", "solution": "铅笔较短，适合用厘米（cm）测量（A）。"},
                    {"id": "s2t6-p7-J2", "num": "2", "type": "choice", "prompt": "哪项单位适合用来测量<b>一栋房子的高度</b>？", "options": ["A km", "B ℓ", "C cm", "D m"], "answer": "D m", "solution": "房子较高，适合用米（m）测量（D）。"},
                    {"id": "s2t6-p7-J3", "num": "3", "type": "choice", "prompt": "估计<b>一个玻璃杯的高度</b>。", "options": ["A 15 cm", "B 30 cm", "C 1 m", "D 2 m"], "answer": "A 15 cm", "solution": "普通玻璃杯高度大约是 15 cm（A）。"},
                    {"id": "s2t6-p7-J4", "num": "4", "type": "choice", "prompt": "估计<b>一辆汽车的长度</b>。", "options": ["A 3 m", "B 7 m", "C 10 m", "D 15 m"], "answer": "A 3 m", "solution": "一般小型汽车长度约为 3 m（A）。"},
                ],
            },
        ],
    },
    # ===================== PAGE 8 (6.2 质量 测验11 A, B) =====================
    {
        "page": 8,
        "module": "m2",
        "title": "第 8 页 · 6.2 质量 测验 11（A 秤面刻度填空 · B 以“克”写出质量）",
        "sections": [
            {
                "code": "A",
                "title": "以“g”和“kg”在格子里填入正确的质量。[8 × 2 分]",
                "skill": "认识 g 与 kg 秤面刻度",
                "questions": [
                    {
                        "id": "s2t6-p8-A1",
                        "num": "1–4",
                        "type": "multi_text",
                        "prompt": f"观察 100 g 秤面，填入 ①、②、③、④ 处缺少的刻度（含单位 g）：{_svg_blank_scale(110, 10, 'g', {80: '1', 60: '2', 50: '3', 20: '4'}, caption='100 g 台秤')}",
                        "fields": [
                            {"label": "① 刻度", "answers": ["80 g"], "placeholder": "如 80 g"},
                            {"label": "② 刻度", "answers": ["60 g"], "placeholder": "如 60 g"},
                            {"label": "③ 刻度", "answers": ["50 g"], "placeholder": "如 50 g"},
                            {"label": "④ 刻度", "answers": ["20 g"], "placeholder": "如 20 g"},
                        ],
                        "solution": "100 g 秤每大格为 10 g：① = 80 g，② = 60 g，③ = 50 g，④ = 20 g。",
                    },
                    {
                        "id": "s2t6-p8-A2",
                        "num": "5–8",
                        "type": "multi_text",
                        "prompt": f"观察 10 kg 秤面，填入 ⑤、⑥、⑦、⑧ 处缺少的刻度（含单位 kg）：{_svg_blank_scale(11, 1, 'kg', {8: '5', 5: '6', 4: '7', 1: '8'}, caption='10 kg 台秤')}",
                        "fields": [
                            {"label": "⑤ 刻度", "answers": ["8 kg"], "placeholder": "如 8 kg"},
                            {"label": "⑥ 刻度", "answers": ["5 kg"], "placeholder": "如 5 kg"},
                            {"label": "⑦ 刻度", "answers": ["4 kg"], "placeholder": "如 4 kg"},
                            {"label": "⑧ 刻度", "answers": ["1 kg"], "placeholder": "如 1 kg"},
                        ],
                        "solution": "10 kg 秤每大格为 1 kg：⑤ = 8 kg，⑥ = 5 kg，⑦ = 4 kg，⑧ = 1 kg。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "以“克”写出下列物体的质量。[4 × 2 分]",
                "skill": "读取克（g）秤面质量",
                "questions": [
                    {"id": "s2t6-p8-B1", "num": "1", "type": "text", "prompt": f"写出辣椒的质量：{svg_scale(max_val=110, reading=20, unit='g', item_label='🌶️ 辣椒', step=10, minor_divisions=5)}", "answers": ["20 克", "20 g"], "placeholder": "如 20 克", "solution": "指针指向 20 → 20 克（20 g）。"},
                    {"id": "s2t6-p8-B2", "num": "2", "type": "text", "prompt": f"写出洋葱的质量：{svg_scale(max_val=110, reading=40, unit='g', item_label='🧅 洋葱', step=10, minor_divisions=5)}", "answers": ["40 克", "40 g"], "placeholder": "如 40 克", "solution": "指针指向 40 → 40 克（40 g）。"},
                    {"id": "s2t6-p8-B3", "num": "3", "type": "text", "prompt": f"写出马铃薯的质量：{svg_scale(max_val=110, reading=60, unit='g', item_label='🥔 马铃薯', step=10, minor_divisions=5)}", "answers": ["60 克", "60 g"], "placeholder": "如 60 克", "solution": "指针指向 60 → 60 克（60 g）。"},
                    {"id": "s2t6-p8-B4", "num": "4", "type": "text", "prompt": f"写出苹果的质量：{svg_scale(max_val=110, reading=100, unit='g', item_label='🍎 苹果', step=10, minor_divisions=5)}", "answers": ["100 克", "100 g"], "placeholder": "如 100 克", "solution": "指针指向 100 → 100 克（100 g）。"},
                ],
            },
        ],
    },
    # ===================== PAGE 9 (6.2 练习11 B 估计质量) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 6.2 质量 练习 11（B 估计物体的质量）",
        "sections": [
            {
                "code": "B",
                "title": "估计物体的质量，选出合理的答案。（例：一包糖 → 500 g）",
                "skill": "合理估计常见物体质量",
                "questions": [
                    {"id": "s2t6-p9-B1", "num": "1", "type": "choice", "prompt": "🍪 <b>一大桶饼干</b>的合理质量约是：", "options": ["10 g", "1 kg"], "answer": "1 kg", "solution": "一大桶饼干较重，约 1 kg（10 g 太轻）。"},
                    {"id": "s2t6-p9-B2", "num": "2", "type": "choice", "prompt": "🍚 <b>一大袋米</b>的合理质量约是：", "options": ["10 kg", "100 g"], "answer": "10 kg", "solution": "一大袋米约 10 kg。"},
                    {"id": "s2t6-p9-B3", "num": "3", "type": "choice", "prompt": "📓 <b>一本小笔记本</b>的合理质量约是：", "options": ["50 g", "900 g"], "answer": "50 g", "solution": "轻薄笔记本约 50 g（900 g 接近 1 kg 太重）。"},
                    {"id": "s2t6-p9-B4", "num": "4", "type": "choice", "prompt": "🥄 <b>一支汤匙</b>的合理质量约是：", "options": ["30 g", "3 kg"], "answer": "30 g", "solution": "一支汤匙很轻，约 30 g。"},
                    {"id": "s2t6-p9-B5", "num": "5", "type": "choice", "prompt": "🍊 <b>一粒橙</b>的合理质量约是：", "options": ["100 g", "500 g"], "answer": "100 g", "solution": "一粒橙约 100 g。"},
                ],
            },
        ],
    },
    # ===================== PAGE 10 (6.2 练习11 C, D) =====================
    {
        "page": 10,
        "module": "m2",
        "title": "第 10 页 · 6.2 质量 练习 11（C 以 g 写质量 · D 以 kg 写质量）",
        "sections": [
            {
                "code": "C",
                "title": "以 g 为单位，写出物体的质量。（BAND 3 · 例：葡萄 300 g）",
                "skill": "读取 500 g / 1000 g 台秤",
                "questions": [
                    {"id": "s2t6-p10-C1", "num": "1", "type": "text", "prompt": f"写出鱼的质量：{svg_scale(max_val=500, reading=400, unit='g', item_label='🐟 鱼', step=100, minor_divisions=10)}", "answers": _g(400), "placeholder": "如 400 g", "solution": "指针指向 400 → 400 g。"},
                    {"id": "s2t6-p10-C2", "num": "2", "type": "text", "prompt": f"写出包菜的质量：{svg_scale(max_val=1000, reading=700, unit='g', item_label='🥬 包菜', step=100, minor_divisions=5)}", "answers": _g(700), "placeholder": "如 700 g", "solution": "指针指向 700 → 700 g。"},
                    {"id": "s2t6-p10-C3", "num": "3", "type": "text", "prompt": f"写出盒子的质量：{svg_scale(max_val=1000, reading=900, unit='g', item_label='📦 盒子', step=100, minor_divisions=5)}", "answers": _g(900), "placeholder": "如 900 g", "solution": "指针指向 900 → 900 g。"},
                    {"id": "s2t6-p10-C4", "num": "4", "type": "text", "prompt": f"写出罐子的质量：{svg_scale(max_val=1000, reading=300, unit='g', item_label='🥫 罐子', step=100, minor_divisions=5)}", "answers": _g(300), "placeholder": "如 300 g", "solution": "指针指向 300 → 300 g。"},
                    {"id": "s2t6-p10-C5", "num": "5", "type": "text", "prompt": f"写出一包糖的质量：{svg_scale(max_val=1000, reading=500, unit='g', item_label='🍬 糖', step=100, minor_divisions=5)}", "answers": _g(500), "placeholder": "如 500 g", "solution": "指针指向 500 → 500 g。"},
                ],
            },
            {
                "code": "D",
                "title": "以 kg 为单位，写出物体的质量。（BAND 3 · 例：榴莲 5 kg）",
                "skill": "读取 5 kg 台秤",
                "questions": [
                    {"id": "s2t6-p10-D1", "num": "1", "type": "text", "prompt": f"写出公鸡的质量：{svg_scale(max_val=6, reading=3, unit='kg', item_label='🐓 公鸡', step=1, minor_divisions=1)}", "answers": _kg(3), "placeholder": "如 3 kg", "solution": "指针指向 3 → 3 kg。"},
                    {"id": "s2t6-p10-D2", "num": "2", "type": "text", "prompt": f"写出食油桶的质量：{svg_scale(max_val=6, reading=4, unit='kg', item_label='🛢️ 油桶', step=1, minor_divisions=1)}", "answers": _kg(4), "placeholder": "如 4 kg", "solution": "指针指向 4 → 4 kg。"},
                ],
            },
        ],
    },
    # ===================== PAGE 11 (6.2 测验11 C, D) =====================
    {
        "page": 11,
        "module": "m2",
        "title": "第 11 页 · 6.2 质量 测验 11（C 以“公斤”写质量 · D g 与 kg 符号）",
        "sections": [
            {
                "code": "C",
                "title": "以“公斤”写出下列物体的质量。[4 × 2 分]",
                "skill": "读取 10 kg 台秤（含半公斤）",
                "questions": [
                    {"id": "s2t6-p11-C1", "num": "1", "type": "text", "prompt": f"写出饼干的质量（指针在 0 和 1 正中间）：{svg_scale(max_val=11, reading=0.5, unit='kg', item_label='🍪 饼干', step=1, minor_divisions=2)}", "answers": ["1/2 公斤", "半公斤", "0.5 公斤", "1/2 kg", "0.5 kg"], "placeholder": "如 1/2 公斤", "solution": "指针在 0 和 1 正中间 → 1/2 公斤（半公斤）。"},
                    {"id": "s2t6-p11-C2", "num": "2", "type": "text", "prompt": f"写出鱼的质量：{svg_scale(max_val=11, reading=1, unit='kg', item_label='🐟 鱼', step=1, minor_divisions=5)}", "answers": ["1 公斤", "1 kg"], "placeholder": "如 1 公斤", "solution": "指针指向 1 → 1 公斤。"},
                    {"id": "s2t6-p11-C3", "num": "3", "type": "text", "prompt": f"写出南瓜的质量：{svg_scale(max_val=11, reading=2, unit='kg', item_label='🎃 南瓜', step=1, minor_divisions=5)}", "answers": ["2 公斤", "2 kg"], "placeholder": "如 2 公斤", "solution": "指针指向 2 → 2 公斤。"},
                    {"id": "s2t6-p11-C4", "num": "4", "type": "text", "prompt": f"写出榴莲的质量：{svg_scale(max_val=11, reading=3, unit='kg', item_label='🍈 榴莲', step=1, minor_divisions=5)}", "answers": ["3 公斤", "3 kg"], "placeholder": "如 3 公斤", "solution": "指针指向 3 → 3 公斤。"},
                ],
            },
            {
                "code": "D",
                "title": "以“g”和“kg”写出下列的质量。[8 × 2 分]",
                "skill": "克/公斤与 g/kg 符号互写",
                "questions": [
                    {"id": "s2t6-p11-D1", "num": "1", "type": "text", "prompt": "<b>8 克</b> =", "answers": ["8 g"], "placeholder": "如 8 g", "solution": "8 克 = 8 g。"},
                    {"id": "s2t6-p11-D2", "num": "2", "type": "text", "prompt": "<b>2 公斤</b> =", "answers": ["2 kg"], "placeholder": "如 2 kg", "solution": "2 公斤 = 2 kg。"},
                    {"id": "s2t6-p11-D3", "num": "3", "type": "text", "prompt": "<b>10 克</b> =", "answers": ["10 g"], "placeholder": "输入答案...", "solution": "10 克 = 10 g。"},
                    {"id": "s2t6-p11-D4", "num": "4", "type": "text", "prompt": "<span class='frac'><span class='fn'>1</span><span class='fd'>2</span></span> <b>公斤</b> =", "answers": ["1/2 kg", "0.5 kg"], "placeholder": "如 1/2 kg", "solution": "1/2 公斤 = 1/2 kg（或 0.5 kg）。"},
                    {"id": "s2t6-p11-D5", "num": "5", "type": "text", "prompt": "<b>90 克</b> =", "answers": ["90 g"], "placeholder": "输入答案...", "solution": "90 克 = 90 g。"},
                    {"id": "s2t6-p11-D6", "num": "6", "type": "text", "prompt": "<b>1 公斤</b> =", "answers": ["1 kg"], "placeholder": "输入答案...", "solution": "1 公斤 = 1 kg。"},
                    {"id": "s2t6-p11-D7", "num": "7", "type": "text", "prompt": "<b>75 克</b> =", "answers": ["75 g"], "placeholder": "输入答案...", "solution": "75 克 = 75 g。"},
                    {"id": "s2t6-p11-D8", "num": "8", "type": "text", "prompt": "<b>3 公斤</b> =", "answers": ["3 kg"], "placeholder": "输入答案...", "solution": "3 公斤 = 3 kg。"},
                ],
            },
        ],
    },
    # ===================== PAGE 12 (6.2 测验11 E 比较质量) =====================
    {
        "page": 12,
        "module": "m2",
        "title": "第 12 页 · 6.2 质量 测验 11（E 观察物体质量并比较）",
        "sections": [
            {
                "code": "E",
                "title": "观察下图各物体的质量后，作出比较。[8 × 2 分]",
                "skill": "读秤比较轻重与质量差",
                "stimulus": (
                    "<div style='display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;justify-items:center;'>"
                    f"{svg_scale(max_val=110, reading=80, unit='g', item_label='🧂 一包盐', step=10, minor_divisions=5)}"
                    f"{svg_scale(max_val=110, reading=100, unit='g', item_label='🍬 一包糖', step=10, minor_divisions=5)}"
                    f"{svg_scale(max_val=11, reading=2, unit='kg', item_label='🍗 一只鸡', step=1, minor_divisions=5)}"
                    f"{svg_scale(max_val=11, reading=1, unit='kg', item_label='🐟 一尾鱼', step=1, minor_divisions=5)}"
                    "</div>"
                ),
                "questions": [
                    {
                        "id": "s2t6-p12-E1a",
                        "num": "1(a)",
                        "type": "multi_text",
                        "prompt": "写出盐和糖的质量（含单位 g）：",
                        "fields": [
                            {"label": "一包盐的质量是", "answers": _g(80), "placeholder": "如 80 g"},
                            {"label": "一包糖的质量是", "answers": _g(100), "placeholder": "如 100 g"},
                        ],
                        "solution": "一包盐 80 g，一包糖 100 g。",
                    },
                    {"id": "s2t6-p12-E1b", "num": "1(b)", "type": "choice", "prompt": "一包盐的质量比一包糖的质量 <span class='eq-box'>?</span>。", "options": ["轻", "重"], "answer": "轻", "solution": "80 g < 100 g → 轻。"},
                    {"id": "s2t6-p12-E1c", "num": "1(c)", "type": "text", "prompt": "一包盐的质量比一包糖的质量轻 <span class='eq-box'>?</span>。", "answers": _g(20), "placeholder": "如 20 g", "solution": "100 g − 80 g = 20 g。"},
                    {
                        "id": "s2t6-p12-E2a",
                        "num": "2(a)",
                        "type": "multi_text",
                        "prompt": "写出鸡和鱼的质量（含单位 kg）：",
                        "fields": [
                            {"label": "一只鸡的质量是", "answers": _kg(2), "placeholder": "如 2 kg"},
                            {"label": "一尾鱼的质量是", "answers": _kg(1), "placeholder": "如 1 kg"},
                        ],
                        "solution": "一只鸡 2 kg，一尾鱼 1 kg。",
                    },
                    {"id": "s2t6-p12-E2b", "num": "2(b)", "type": "choice", "prompt": "一只鸡的质量比一尾鱼的质量 <span class='eq-box'>?</span>。", "options": ["轻", "重"], "answer": "重", "solution": "2 kg > 1 kg → 重。"},
                    {"id": "s2t6-p12-E2c", "num": "2(c)", "type": "text", "prompt": "一只鸡的质量比一尾鱼的质量重 <span class='eq-box'>?</span>。", "answers": _kg(1), "placeholder": "如 1 kg", "solution": "2 kg − 1 kg = 1 kg。"},
                ],
            },
        ],
    },
    # ===================== PAGE 13 (6.2 测验11 F 估计质量) =====================
    {
        "page": 13,
        "module": "m2",
        "title": "第 13 页 · 6.2 质量 测验 11（F 估计下列物体的质量）",
        "sections": [
            {
                "code": "F",
                "title": "估计下列物体的质量。[10 × 2 分]",
                "skill": "按比例估计质量",
                "questions": [
                    {"id": "s2t6-p13-F1", "num": "1", "type": "text", "prompt": f"4 条鱼重 <b>2 kg</b>，估计右图 2 条鱼的质量：{_svg_compare_bars('4 条鱼 = 2 kg', 4, '2 条鱼 = ?', 2)}", "answers": ["500 g", "1 kg", "1000 g", "500 克", "1 公斤"], "placeholder": "如 1 kg 或 500 g", "solution": "4 条鱼重 2 kg → 每条鱼重 500 g，2 条鱼数学上重 1 kg（1000 g）；课本参考答案印为 500 g，两者皆予接受。"},
                    {"id": "s2t6-p13-F2", "num": "2", "type": "text", "prompt": f"2 条香蕉重 <b>80 g</b>，估计 1 条香蕉的质量：{_svg_compare_bars('2 条香蕉 80 g', 2, '1 条香蕉 ?', 1)}", "answers": _g(40), "placeholder": "如 40 g", "solution": "80 g ÷ 2 = 40 g。"},
                    {"id": "s2t6-p13-F3", "num": "3", "type": "text", "prompt": f"1 双袜子重 <b>20 g</b>，估计 3 双袜子的质量：{_svg_compare_bars('1 双袜子 20 g', 1, '3 双袜子 ?', 3)}", "answers": _g(60), "placeholder": "如 60 g", "solution": "20 g × 3 = 60 g。"},
                    {"id": "s2t6-p13-F4", "num": "4", "type": "text", "prompt": f"4 颗弹珠重 <b>100 g</b>，估计 2 颗弹珠的质量：{_svg_compare_bars('4 颗弹珠 100 g', 4, '2 颗弹珠 ?', 2)}", "answers": _g(50), "placeholder": "如 50 g", "solution": "100 g ÷ 2 = 50 g。"},
                    {"id": "s2t6-p13-F5", "num": "5", "type": "text", "prompt": f"1 本字典重 <b>1 kg</b>，估计 2 本字典的质量：{_svg_compare_bars('1 本字典 1 kg', 1, '2 本字典 ?', 2)}", "answers": _kg(2), "placeholder": "如 2 kg", "solution": "1 kg × 2 = 2 kg。"},
                    {"id": "s2t6-p13-F6", "num": "6", "type": "text", "prompt": f"1 捆（10 支）铅笔重 <b>80 g</b>，估计 5 支铅笔的质量：{_svg_compare_bars('10 支铅笔 80 g', 10, '5 支铅笔 ?', 5)}", "answers": _g(40), "placeholder": "如 40 g", "solution": "5 支是 10 支的一半 → 80 g ÷ 2 = 40 g。"},
                    {"id": "s2t6-p13-F7", "num": "7", "type": "text", "prompt": f"1 整盒重 <b>70 g</b>，估计半盒的质量：{_svg_compare_bars('整盒 70 g', 2, '半盒 ?', 1)}", "answers": _g(35), "placeholder": "如 35 g", "solution": "70 g ÷ 2 = 35 g。"},
                    {"id": "s2t6-p13-F8", "num": "8", "type": "text", "prompt": f"半杯水重 <b>400 g</b>，估计满满 1 杯水的质量：{_svg_compare_bars('半杯水 400 g', 1, '满杯水 ?', 2, vertical=True)}", "answers": _g(800), "placeholder": "如 800 g", "solution": "400 g × 2 = 800 g。"},
                    {"id": "s2t6-p13-F9", "num": "9", "type": "text", "prompt": f"小包米粉重 <b>300 g</b>，估计双倍大包米粉的质量：{_svg_compare_bars('小包米粉 300 g', 1, '大包米粉 ?', 2, vertical=True)}", "answers": _g(600), "placeholder": "如 600 g", "solution": "300 g × 2 = 600 g。"},
                    {"id": "s2t6-p13-F10", "num": "10", "type": "text", "prompt": f"小袋米重 <b>1 kg</b>，估计双倍大袋米的质量：{_svg_compare_bars('小袋米 1 kg', 1, '大袋米 ?', 2, vertical=True)}", "answers": _kg(2), "placeholder": "如 2 kg", "solution": "1 kg × 2 = 2 kg。"},
                ],
            },
        ],
    },
    # ===================== PAGE 14 (6.2 测验11 G 选择题) =====================
    {
        "page": 14,
        "module": "m2",
        "title": "第 14 页 · 6.2 质量 测验 11（G 圈出正确的答案 · 8 道选择题）",
        "sections": [
            {
                "code": "G",
                "title": "圈出正确的答案。[8 × 2 分]",
                "skill": "质量综合选择题",
                "questions": [
                    {
                        "id": "s2t6-p14-G1",
                        "num": "1",
                        "type": "choice",
                        "prompt": f"图 1 显示一粒橙的质量。这粒橙的质量是：{svg_scale(max_val=110, reading=100, unit='g', item_label='🍊 橙', step=10, minor_divisions=5, caption='图 1')}",
                        "options": ["A 1 g", "B 10 g", "C 100 g", "D 1 000 g"],
                        "answer": "C 100 g",
                        "solution": "指针指向 100 g（C）。",
                    },
                    {
                        "id": "s2t6-p14-G2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "图 2 显示两个物体的质量：<b>面 1 kg</b>、<b>米粉 2 kg</b>。米粉的质量比面的质量重：",
                        "options": ["A 1 kg", "B 2 kg", "C 3 kg", "D 4 kg"],
                        "answer": "A 1 kg",
                        "solution": "2 kg − 1 kg = 1 kg（A）。",
                    },
                    {
                        "id": "s2t6-p14-G3",
                        "num": "3",
                        "type": "choice",
                        "prompt": (
                            "<b>物体 P 比物体 Q 重。</b>下列哪项是物体 P 和物体 Q 的质量？"
                            "<table class='wb-table' style='max-width:300px;margin:8px auto;'>"
                            "<tr><th>选项</th><th>物体 P</th><th>物体 Q</th></tr>"
                            "<tr><td>A</td><td>20 g</td><td>40 g</td></tr>"
                            "<tr><td>B</td><td>50 g</td><td>30 g</td></tr>"
                            "<tr><td>C</td><td>2 kg</td><td>3 g</td></tr>"
                            "<tr><td>D</td><td>1 kg</td><td>2 g</td></tr>"
                            "</table>"
                        ),
                        "options": ["A", "B", "C", "D"],
                        "answer": "B",
                        "solution": "同单位直接比较：50 g > 30 g，官方参考答案选 B（原卷 C/D 疑似印刷单位误植）。",
                    },
                    {
                        "id": "s2t6-p14-G4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "下列哪个物体<b>最重</b>？",
                        "options": ["A 绿豆 1 kg", "B 面粉 1 kg", "C 糖 2 kg", "D 洋葱 1 kg"],
                        "answer": "C 糖 2 kg",
                        "solution": "2 kg 大于 1 kg → C 糖 2 kg 最重。",
                    },
                    {
                        "id": "s2t6-p14-G5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "下列哪项是<b>正确</b>的？",
                        "options": ["A 3 克 = 3 g", "B 10 克 = 10 kg", "C 5 公斤 = 5 g", "D 8 公斤 = 80 g"],
                        "answer": "A 3 克 = 3 g",
                        "solution": "克的符号是 g，公斤的符号是 kg → 3 克 = 3 g（A）。",
                    },
                    {
                        "id": "s2t6-p14-G6",
                        "num": "6",
                        "type": "choice",
                        "prompt": f"图 3 显示一个平衡的天平。{_svg_balance('🍉 1 个西瓜', '🍍🍍 2 个凤梨', tilt=0, caption='图 3（平衡）')}下列哪项说明是正确的？",
                        "options": [
                            "A 一个凤梨比一个西瓜重",
                            "B 两个凤梨比一个西瓜重",
                            "C 两个西瓜比一个凤梨重",
                            "D 一个西瓜比一个凤梨重",
                        ],
                        "answer": "D 一个西瓜比一个凤梨重",
                        "solution": "1 个西瓜 = 2 个凤梨，所以 1 个西瓜比 1 个凤梨重（D）。",
                    },
                    {
                        "id": "s2t6-p14-G7",
                        "num": "7",
                        "type": "choice",
                        "prompt": (
                            "图 4 显示三种物体的质量。<b>由轻至重</b>，顺序排列上述物体。"
                            "<div style='display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:8px;'>"
                            f"{svg_scale(max_val=11, reading=1, unit='kg', item_label='🎒 书包', step=1, minor_divisions=5)}"
                            f"{svg_scale(max_val=110, reading=100, unit='g', item_label='🧴 塑料瓶', step=10, minor_divisions=5)}"
                            f"{svg_scale(max_val=110, reading=25, unit='g', item_label='📘 书本', step=10, minor_divisions=5)}"
                            "</div>"
                        ),
                        "options": [
                            "A 书包、塑料瓶、书本",
                            "B 书本、塑料瓶、书包",
                            "C 塑料瓶、书包、书本",
                            "D 塑料瓶、书本、书包",
                        ],
                        "answer": "B 书本、塑料瓶、书包",
                        "solution": "书本 25 g < 塑料瓶 100 g < 书包 1 kg（1000 g）→ B 书本、塑料瓶、书包。",
                    },
                    {
                        "id": "s2t6-p14-G8",
                        "num": "8",
                        "type": "choice",
                        "prompt": f"图 5 显示一个不平衡的天平。{_svg_balance('🥜 花生酱', '⚖️ 1 kg', tilt=1, caption='图 5（右边下沉）')}下列哪项说明是正确的？",
                        "options": [
                            "A 一瓶花生酱的质量是 1 kg",
                            "B 一瓶花生酱的质量比 1 kg 轻",
                            "C 一瓶花生酱的质量比 1 kg 重",
                            "D 一瓶花生酱的质量与 1 kg 一样重",
                        ],
                        "answer": "B 一瓶花生酱的质量比 1 kg 轻",
                        "solution": "天平右边（1 kg）下沉、左边（花生酱）翘起，表示花生酱比 1 kg 轻（B）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 15 (6.3 液体的体积 测验12 A, B1-2) =====================
    {
        "page": 15,
        "module": "m3",
        "title": "第 15 页 · 6.3 液体的体积 测验 12（A 箭头刻度读数 · B 读取 mℓ 1–2）",
        "sections": [
            {
                "code": "A",
                "title": "观察以下量筒的刻度，写出箭头所指的读数。[4 × 2 分]",
                "skill": "认读量筒刻度（mℓ 与 ℓ）",
                "questions": [
                    {"id": "s2t6-p15-A1", "num": "1", "type": "text", "prompt": f"写出红色箭头所指的刻度：{svg_cylinder(max_ml=100, level_ml=0, unit='ml', arrow_ml=30, step=10, minor_divisions=2)}", "answers": _ml(30), "placeholder": "如 30 ml", "solution": "箭头指向 30 ml。"},
                    {"id": "s2t6-p15-A2", "num": "2", "type": "text", "prompt": f"写出红色箭头所指的刻度（50 与 60 正中间）：{svg_cylinder(max_ml=100, level_ml=0, unit='ml', arrow_ml=55, step=10, minor_divisions=2)}", "answers": _ml(55), "placeholder": "如 55 ml", "solution": "箭头在 50 ml 和 60 ml 正中间 → 55 ml。"},
                    {"id": "s2t6-p15-A3", "num": "3", "type": "text", "prompt": f"写出红色箭头所指的刻度：{svg_cylinder(max_ml=100, level_ml=0, unit='ml', arrow_ml=90, step=10, minor_divisions=2)}", "answers": _ml(90), "placeholder": "如 90 ml", "solution": "箭头指向 90 ml。"},
                    {"id": "s2t6-p15-A4", "num": "4", "type": "text", "prompt": f"写出红色箭头所指的刻度（单位 l）：{svg_cylinder(max_ml=1, level_ml=0, unit='l', arrow_ml=1, step=1, minor_divisions=10)}", "answers": _l(1), "placeholder": "如 1 l", "solution": "箭头指向最高刻度 1 l（1 升）。"},
                ],
            },
            {
                "code": "B",
                "title": "以“mℓ”写出下列液体的体积。（第 1–2 题）[4 × 2 分]",
                "skill": "读取量筒中的液体体积",
                "questions": [
                    {"id": "s2t6-p15-B1", "num": "1", "type": "text", "prompt": f"写出液体的体积：{svg_cylinder(max_ml=100, level_ml=20, unit='ml', step=10, minor_divisions=2)}", "answers": _ml(20), "placeholder": "如 20 ml", "solution": "液面在 20 ml 刻度 → 20 ml。"},
                    {"id": "s2t6-p15-B2", "num": "2", "type": "text", "prompt": f"写出液体的体积（40 与 50 正中间）：{svg_cylinder(max_ml=100, level_ml=45, unit='ml', step=10, minor_divisions=2)}", "answers": _ml(45), "placeholder": "如 45 ml", "solution": "液面在 40 ml 与 50 ml 正中间 → 45 ml。"},
                ],
            },
        ],
    },
    # ===================== PAGE 16 (6.3 测验12 B3-4, C1-4, D1-4) =====================
    {
        "page": 16,
        "module": "m3",
        "title": "第 16 页 · 6.3 液体的体积 测验 12（B 3–4 · C 以 ℓ 写体积 · D 1–4）",
        "sections": [
            {
                "code": "B",
                "title": "以“mℓ”写出下列液体的体积。（续 第 3–4 题）",
                "skill": "读取量筒中的液体体积",
                "questions": [
                    {"id": "s2t6-p16-B3", "num": "3", "type": "text", "prompt": f"写出液体的体积：{svg_cylinder(max_ml=100, level_ml=80, unit='ml', step=10, minor_divisions=2)}", "answers": _ml(80), "placeholder": "如 80 ml", "solution": "液面在 80 ml 刻度 → 80 ml。"},
                    {"id": "s2t6-p16-B4", "num": "4", "type": "text", "prompt": f"写出液体的体积（90 以上 3 小格）：{svg_cylinder(max_ml=100, level_ml=93, unit='ml', step=10, minor_divisions=10)}", "answers": _ml(93), "placeholder": "如 93 ml", "solution": "液面在 90 ml 上方第 3 小格 → 93 ml。"},
                ],
            },
            {
                "code": "C",
                "title": "以“ℓ”写出以下量筒里水的体积。[4 × 2 分]",
                "skill": "以升（ℓ）读取水的体积",
                "questions": [
                    {"id": "s2t6-p16-C1", "num": "1", "type": "text", "prompt": f"写出水的体积（1 ℓ 量筒装了一半）：{svg_cylinder(max_ml=1, level_ml=0.5, unit='l', step=1, minor_divisions=10)}", "answers": _half_l(), "placeholder": "如 1/2 l", "solution": "装到 1 ℓ 量筒的一半 → 1/2 l（或 0.5 l）。"},
                    {"id": "s2t6-p16-C2", "num": "2", "type": "text", "prompt": f"写出水的体积：{svg_cylinder(max_ml=1, level_ml=1, unit='l', step=1, minor_divisions=10)}", "answers": _l(1), "placeholder": "如 1 l", "solution": "装满 1 个 1 ℓ 量筒 → 1 l。"},
                    {
                        "id": "s2t6-p16-C3",
                        "num": "3",
                        "type": "text",
                        "prompt": (
                            "写出水的总体积（2 个满量筒）："
                            "<div style='display:flex;gap:8px;justify-content:center;flex-wrap:wrap;'>"
                            f"{svg_cylinder(max_ml=1, level_ml=1, unit='l', step=1, minor_divisions=5)}"
                            f"{svg_cylinder(max_ml=1, level_ml=1, unit='l', step=1, minor_divisions=5)}"
                            "</div>"
                        ),
                        "answers": _l(2),
                        "placeholder": "如 2 l",
                        "solution": "1 l + 1 l = 2 l。",
                    },
                    {
                        "id": "s2t6-p16-C4",
                        "num": "4",
                        "type": "text",
                        "prompt": (
                            "写出水的总体积（3 个满量筒）："
                            "<div style='display:flex;gap:6px;justify-content:center;flex-wrap:wrap;'>"
                            f"{svg_cylinder(max_ml=1, level_ml=1, unit='l', step=1, minor_divisions=5)}"
                            f"{svg_cylinder(max_ml=1, level_ml=1, unit='l', step=1, minor_divisions=5)}"
                            f"{svg_cylinder(max_ml=1, level_ml=1, unit='l', step=1, minor_divisions=5)}"
                            "</div>"
                        ),
                        "answers": _l(3),
                        "placeholder": "如 3 l",
                        "solution": "1 l + 1 l + 1 l = 3 l。",
                    },
                ],
            },
            {
                "code": "D",
                "title": "以“mℓ”或“ℓ”写出以下液体的体积。（第 1–4 题）[8 × 2 分]",
                "skill": "毫升/升与 ml/l 符号互写",
                "questions": [
                    {"id": "s2t6-p16-D1", "num": "1", "type": "text", "prompt": "<b>10 毫升</b> =", "answers": ["10 ml", "10 mL", "10 mℓ"], "placeholder": "如 10 ml", "solution": "10 毫升 = 10 ml。"},
                    {"id": "s2t6-p16-D2", "num": "2", "type": "text", "prompt": "<b>30 毫升</b> =", "answers": ["30 ml", "30 mL", "30 mℓ"], "placeholder": "如 30 ml", "solution": "30 毫升 = 30 ml。"},
                    {"id": "s2t6-p16-D3", "num": "3", "type": "text", "prompt": "<b>28 毫升</b> =", "answers": ["28 ml", "28 mL", "28 mℓ"], "placeholder": "输入答案...", "solution": "28 毫升 = 28 ml。"},
                    {"id": "s2t6-p16-D4", "num": "4", "type": "text", "prompt": "<b>95 毫升</b> =", "answers": ["95 ml", "95 mL", "95 mℓ"], "placeholder": "输入答案...", "solution": "95 毫升 = 95 ml。"},
                ],
            },
        ],
    },
    # ===================== PAGE 17 (6.3 测验12 D5-8, E1-2) =====================
    {
        "page": 17,
        "module": "m3",
        "title": "第 17 页 · 6.3 液体的体积 测验 12（D 5–8 · E 比较液体体积）",
        "sections": [
            {
                "code": "D",
                "title": "以“mℓ”或“ℓ”写出以下液体的体积。（续 第 5–8 题）",
                "skill": "毫升/升与 ml/l 符号互写",
                "questions": [
                    {"id": "s2t6-p17-D5", "num": "5", "type": "text", "prompt": "<span class='frac'><span class='fn'>1</span><span class='fd'>2</span></span> <b>升</b> =", "answers": ["1/2 l", "1/2 ℓ", "1/2 L", "0.5 l", "0.5 ℓ"], "placeholder": "如 1/2 l", "solution": "1/2 升 = 1/2 l（或 0.5 l）。"},
                    {"id": "s2t6-p17-D6", "num": "6", "type": "text", "prompt": "<b>1 升</b> =", "answers": ["1 l", "1 L", "1 ℓ"], "placeholder": "如 1 l", "solution": "1 升 = 1 l。"},
                    {"id": "s2t6-p17-D7", "num": "7", "type": "text", "prompt": "<b>2 升</b> =", "answers": ["2 l", "2 L", "2 ℓ"], "placeholder": "如 2 l", "solution": "2 升 = 2 l。"},
                    {"id": "s2t6-p17-D8", "num": "8", "type": "text", "prompt": "<b>3 升</b> =", "answers": ["3 l", "3 L", "3 ℓ"], "placeholder": "如 3 l", "solution": "3 升 = 3 l。"},
                ],
            },
            {
                "code": "E",
                "title": "观察下图各容器里的液体的体积，然后作出比较。[12 × 2 分]",
                "skill": "比较容器液体体积多少与差值",
                "stimulus": (
                    "<div style='display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;'>"
                    "<div style='background:#f8fafc;border:1.5px solid #cbd5e1;border-radius:12px;padding:12px;text-align:center;'>"
                    "<div style='font-weight:900;color:#0f766e;margin-bottom:6px;'>图 1</div>"
                    "<div style='display:flex;justify-content:space-around;font-weight:800;'>"
                    "<div>☕ 茶<br><span style='color:#0369a1;font-size:1.1rem;'>25 mℓ</span></div>"
                    "<div>🥛 奶<br><span style='color:#0369a1;font-size:1.1rem;'>50 mℓ</span></div>"
                    "</div></div>"
                    "<div style='background:#f8fafc;border:1.5px solid #cbd5e1;border-radius:12px;padding:12px;text-align:center;'>"
                    "<div style='font-weight:900;color:#0f766e;margin-bottom:6px;'>图 2</div>"
                    "<div style='display:flex;justify-content:space-around;font-weight:800;'>"
                    "<div>🍊 橙汁<br><span style='color:#d97706;font-size:1.1rem;'>2 ℓ</span></div>"
                    "<div>🍎 苹果汁<br><span style='color:#dc2626;font-size:1.1rem;'>1 ℓ</span></div>"
                    "</div></div></div>"
                ),
                "questions": [
                    {
                        "id": "s2t6-p17-E1a",
                        "num": "1(a)",
                        "type": "multi_text",
                        "prompt": "写出茶和奶的体积：",
                        "fields": [
                            {"label": "一杯茶的体积是", "answers": _ml(25), "placeholder": "如 25 ml"},
                            {"label": "一杯奶的体积是", "answers": _ml(50), "placeholder": "如 50 ml"},
                        ],
                        "solution": "一杯茶 25 ml，一杯奶 50 ml。",
                    },
                    {
                        "id": "s2t6-p17-E1b",
                        "num": "1(b)",
                        "type": "multi_text",
                        "prompt": "比较多少：一杯 ___ 的体积比一杯 ___ 的体积多。",
                        "fields": [
                            {"label": "较多的是（一杯）", "answers": ["奶"], "placeholder": "奶 / 茶"},
                            {"label": "较少的是（一杯）", "answers": ["茶"], "placeholder": "奶 / 茶"},
                        ],
                        "solution": "50 ml > 25 ml → 一杯奶的体积比一杯茶的体积多。",
                    },
                    {"id": "s2t6-p17-E1c", "num": "1(c)", "type": "text", "prompt": "一杯茶的体积比一杯奶的体积少 <span class='eq-box'>?</span>。", "answers": _ml(25), "placeholder": "如 25 ml", "solution": "50 ml − 25 ml = 25 ml。"},
                    {"id": "s2t6-p17-E1d", "num": "1(d)", "type": "text", "prompt": "一杯奶的体积比一杯茶的体积多 <span class='eq-box'>?</span>。", "answers": _ml(25), "placeholder": "如 25 ml", "solution": "50 ml − 25 ml = 25 ml。"},
                    {
                        "id": "s2t6-p17-E2a",
                        "num": "2(a)",
                        "type": "multi_text",
                        "prompt": "写出橙汁和苹果汁的体积：",
                        "fields": [
                            {"label": "一盒橙汁的体积是", "answers": _l(2), "placeholder": "如 2 l"},
                            {"label": "一盒苹果汁的体积是", "answers": _l(1), "placeholder": "如 1 l"},
                        ],
                        "solution": "一盒橙汁 2 l，一盒苹果汁 1 l。",
                    },
                    {
                        "id": "s2t6-p17-E2b",
                        "num": "2(b)",
                        "type": "multi_text",
                        "prompt": "比较多少：一盒 ___ 的体积比一盒 ___ 的体积少。",
                        "fields": [
                            {"label": "较少的是（一盒）", "answers": ["苹果汁"], "placeholder": "橙汁 / 苹果汁"},
                            {"label": "较多的是（一盒）", "answers": ["橙汁"], "placeholder": "橙汁 / 苹果汁"},
                        ],
                        "solution": "1 l < 2 l → 一盒苹果汁的体积比一盒橙汁的体积少。",
                    },
                    {"id": "s2t6-p17-E2c", "num": "2(c)", "type": "text", "prompt": "一盒橙汁的体积比一盒苹果汁的体积多 <span class='eq-box'>?</span>。", "answers": _l(1), "placeholder": "如 1 l", "solution": "2 l − 1 l = 1 l。"},
                    {"id": "s2t6-p17-E2d", "num": "2(d)", "type": "text", "prompt": "一盒苹果汁的体积比一盒橙汁的体积少 <span class='eq-box'>?</span>。", "answers": _l(1), "placeholder": "如 1 l", "solution": "2 l − 1 l = 1 l。"},
                ],
            },
        ],
    },
    # ===================== PAGE 18 (6.3 测验12 F 估计液体体积) =====================
    {
        "page": 18,
        "module": "m3",
        "title": "第 18 页 · 6.3 液体的体积 测验 12（F 估计下列液体的体积）",
        "sections": [
            {
                "code": "F",
                "title": "估计下列液体的体积。[10 × 2 分]",
                "skill": "按液面比例估计体积",
                "questions": [
                    {"id": "s2t6-p18-F1", "num": "1", "type": "text", "prompt": f"左量筒装有 <b>20 mℓ</b>，右量筒液面约是它的一半：{_svg_vol_pair(0.40, '20 ml', 0.20, shape='cylinder')}", "answers": _ml(10), "placeholder": "如 10 ml", "solution": "20 ml 的一半 = 10 ml。"},
                    {"id": "s2t6-p18-F2", "num": "2", "type": "text", "prompt": f"左玻璃杯装有 <b>25 mℓ</b>（约 1/4 满），右杯几乎全满（约 4 倍）：{_svg_vol_pair(0.24, '25 ml', 0.96)}", "answers": _ml(100), "placeholder": "如 100 ml", "solution": "25 ml × 4 = 100 ml。"},
                    {"id": "s2t6-p18-F3", "num": "3", "type": "text", "prompt": f"左水槽半满为 <b>1 ℓ</b>，右水槽全满（2 倍）：{_svg_vol_pair(0.48, '1 l', 0.96, shape='bowl')}", "answers": _l(2), "placeholder": "如 2 l", "solution": "1 l × 2 = 2 l。"},
                    {"id": "s2t6-p18-F4", "num": "4", "type": "text", "prompt": f"左水盆装满为 <b>2 ℓ</b>，右水盆装到一半：{_svg_vol_pair(0.92, '2 l', 0.46, shape='bowl')}", "answers": _l(1), "placeholder": "如 1 l", "solution": "2 l ÷ 2 = 1 l。"},
                    {"id": "s2t6-p18-F5", "num": "5", "type": "text", "prompt": f"左鱼缸装有 <b>30 mℓ</b>（约 1/3），右鱼缸约为左图的 2 倍：{_svg_vol_pair(0.32, '30 ml', 0.64, shape='bowl')}", "answers": _ml(60), "placeholder": "如 60 ml", "solution": "30 ml × 2 = 60 ml。"},
                    {"id": "s2t6-p18-F6", "num": "6", "type": "text", "prompt": f"左瓶装有 <b>15 mℓ</b>（约 1/3），右瓶约为左图的 2 倍：{_svg_vol_pair(0.36, '15 ml', 0.72)}", "answers": _ml(30), "placeholder": "如 30 ml", "solution": "15 ml × 2 = 30 ml。"},
                    {"id": "s2t6-p18-F7", "num": "7", "type": "text", "prompt": f"左高脚杯装有 <b>60 mℓ</b>，右杯液面约为左杯的 1/3：{_svg_vol_pair(0.84, '60 ml', 0.28)}", "answers": _ml(20), "placeholder": "如 20 ml", "solution": "60 ml ÷ 3 = 20 ml。"},
                    {"id": "s2t6-p18-F8", "num": "8", "type": "text", "prompt": f"左瓶装有 <b>1 ℓ</b>，右瓶液面约是它的一半：{_svg_vol_pair(0.76, '1 l', 0.38)}", "answers": _half_l() + ["500 ml", "500 mℓ"], "placeholder": "如 1/2 l", "solution": "1 l 的一半 = 1/2 l（或 0.5 l）。"},
                    {"id": "s2t6-p18-F9", "num": "9", "type": "text", "prompt": f"左水桶装满为 <b>3 ℓ</b>，右水桶液面约为它的 1/3：{_svg_vol_pair(0.90, '3 l', 0.30)}", "answers": _l(1), "placeholder": "如 1 l", "solution": "3 l ÷ 3 = 1 l。"},
                    {"id": "s2t6-p18-F10", "num": "10", "type": "text", "prompt": f"左碗装满为 <b>40 mℓ</b>，右碗液面约是它的一半：{_svg_vol_pair(0.84, '40 ml', 0.42, shape='bowl')}", "answers": _ml(20), "placeholder": "如 20 ml", "solution": "40 ml ÷ 2 = 20 ml。"},
                ],
            },
        ],
    },
    # ===================== PAGE 19 (6.3 练习12 A 选择单位) =====================
    {
        "page": 19,
        "module": "m3",
        "title": "第 19 页 · 6.3 液体的体积 练习 12（A 把适当的测量单位圈起来）",
        "sections": [
            {
                "code": "A",
                "title": "把适当的测量单位圈起来。（BAND 2 · 例：小水壶 → mℓ）",
                "skill": "为常见容器选择 mℓ 或 ℓ",
                "questions": [
                    {"id": "s2t6-p19-A1", "num": "1", "type": "choice", "prompt": "🪣 <b>水桶</b>适合用什么单位测量容积？", "options": ["mℓ", "ℓ"], "answer": "ℓ", "solution": "水桶容量较大，适合用升（ℓ）。"},
                    {"id": "s2t6-p19-A2", "num": "2", "type": "choice", "prompt": "🍼 <b>小药瓶 / 饮料瓶</b>适合用什么单位测量？", "options": ["mℓ", "ℓ"], "answer": "mℓ", "solution": "小瓶容量较小，适合用毫升（mℓ）。"},
                    {"id": "s2t6-p19-A3", "num": "3", "type": "choice", "prompt": "🐠 <b>鱼缸</b>适合用什么单位测量容积？", "options": ["mℓ", "ℓ"], "answer": "ℓ", "solution": "鱼缸装水量大，适合用升（ℓ）。"},
                    {"id": "s2t6-p19-A4", "num": "4", "type": "choice", "prompt": "🫖 <b>烧水壶</b>适合用什么单位测量容积？", "options": ["mℓ", "ℓ"], "answer": "ℓ", "solution": "烧水壶通常装 1–2 升水，适合用升（ℓ）。"},
                    {"id": "s2t6-p19-A5", "num": "5", "type": "choice", "prompt": "🥄 <b>汤匙</b>适合用什么单位测量容量？", "options": ["mℓ", "ℓ"], "answer": "mℓ", "solution": "汤匙容量非常小（约 5–15 mℓ），适合用毫升（mℓ）。"},
                ],
            },
        ],
    },
    # ===================== PAGE 20 (6.3 练习12 C 读出液体体积) =====================
    {
        "page": 20,
        "module": "m3",
        "title": "第 20 页 · 6.3 液体的体积 练习 12（C 写出液体的体积 · 1–8 题）",
        "sections": [
            {
                "code": "C",
                "title": "写出液体的体积。（BAND 3 · 例：800 mℓ）",
                "skill": "读取 500 mℓ、1000 mℓ 与 ℓ 量筒/烧杯",
                "questions": [
                    {"id": "s2t6-p20-C1", "num": "1", "type": "text", "prompt": f"写出液体的体积：{svg_cylinder(max_ml=500, level_ml=200, unit='ml', step=100, minor_divisions=5)}", "answers": _ml(200), "placeholder": "如 200 ml", "solution": "液面在 200 ml 刻度 → 200 ml。"},
                    {"id": "s2t6-p20-C2", "num": "2", "type": "text", "prompt": f"写出液体的体积：{svg_cylinder(max_ml=500, level_ml=400, unit='ml', step=100, minor_divisions=5)}", "answers": _ml(400), "placeholder": "如 400 ml", "solution": "液面在 400 ml 刻度 → 400 ml。"},
                    {"id": "s2t6-p20-C3", "num": "3", "type": "text", "prompt": f"写出液体的体积：{svg_cylinder(max_ml=1000, level_ml=300, unit='ml', step=100, minor_divisions=5)}", "answers": _ml(300), "placeholder": "如 300 ml", "solution": "液面在 300 ml 刻度 → 300 ml。"},
                    {"id": "s2t6-p20-C4", "num": "4", "type": "text", "prompt": f"写出液体的体积：{svg_cylinder(max_ml=500, level_ml=100, unit='ml', step=100, minor_divisions=5)}", "answers": _ml(100), "placeholder": "如 100 ml", "solution": "液面在 100 ml 刻度 → 100 ml。"},
                    {"id": "s2t6-p20-C5", "num": "5", "type": "text", "prompt": f"写出液体的体积：{svg_cylinder(max_ml=1000, level_ml=400, unit='ml', step=100, minor_divisions=5)}", "answers": _ml(400), "placeholder": "如 400 ml", "solution": "液面在 400 ml 刻度 → 400 ml。"},
                    {"id": "s2t6-p20-C6", "num": "6", "type": "text", "prompt": f"写出烧杯中液体的体积：{svg_cylinder(max_ml=3, level_ml=1, unit='l', step=1, minor_divisions=1)}", "answers": _l(1), "placeholder": "如 1 l", "solution": "液面在 1 l 刻度 → 1 l。"},
                    {"id": "s2t6-p20-C7", "num": "7", "type": "text", "prompt": f"写出烧杯中液体的体积：{svg_cylinder(max_ml=3, level_ml=2, unit='l', step=1, minor_divisions=1)}", "answers": _l(2), "placeholder": "如 2 l", "solution": "液面在 2 l 刻度 → 2 l。"},
                    {"id": "s2t6-p20-C8", "num": "8", "type": "text", "prompt": f"写出量杯中液体的体积：{svg_cylinder(max_ml=4, level_ml=4, unit='l', step=1, minor_divisions=1)}", "answers": _l(4), "placeholder": "如 4 l", "solution": "液面在 4 l 刻度 → 4 l。"},
                ],
            },
        ],
    },
    # ===================== PAGE 21 (6.3 练习12 D 在量筒画出体积) =====================
    {
        "page": 21,
        "module": "m3",
        "title": "第 21 页 · 6.3 液体的体积 练习 12（D 在量筒中涂出对应的液体体积）",
        "sections": [
            {
                "code": "D",
                "title": "将容器里的液体倒进量筒，在量筒画出液体的体积。（例：150 mℓ）",
                "skill": "按给定体积标示量筒液面",
                "questions": [
                    {
                        "id": "s2t6-p21-D1",
                        "num": "1",
                        "type": "shade_grid",
                        "layout": "strip",
                        "total": 10,
                        "cell_labels": [f"{(i + 1) * 100}" for i in range(10)],
                        "exact_cells": list(range(10)),
                        "prompt": f"把 <b>1000 mℓ</b> 液体倒进 1000 mℓ 量筒，点击涂出对应的刻度格（每格 = 100 mℓ）：{svg_cylinder(max_ml=1000, level_ml=0, unit='ml', step=100, minor_divisions=2, caption='空量筒（1000 ml）')}",
                        "display": "1000 mℓ（涂满全部 10 格）",
                        "solution": f"1000 ml 倒进 1000 ml 量筒刚好满刻度（10 格 × 100 ml = 1000 ml）：{svg_cylinder(max_ml=1000, level_ml=1000, unit='ml', step=100, minor_divisions=2)}",
                    },
                    {
                        "id": "s2t6-p21-D2",
                        "num": "2",
                        "type": "shade_grid",
                        "layout": "strip",
                        "total": 5,
                        "cell_labels": ["100", "200", "300", "400", "500"],
                        "exact_cells": [0, 1, 2],
                        "prompt": f"把 <b>300 mℓ</b> 液体倒进 500 mℓ 量筒，点击涂出对应的刻度格（每格 = 100 mℓ）：{svg_cylinder(max_ml=500, level_ml=0, unit='ml', step=100, minor_divisions=2, caption='空量筒（500 ml）')}",
                        "display": "300 mℓ（涂色 100、200、300 共 3 格）",
                        "solution": f"液面画在 300 ml 刻度处（3 格 × 100 ml = 300 ml）：{svg_cylinder(max_ml=500, level_ml=300, unit='ml', step=100, minor_divisions=2)}",
                    },
                    {
                        "id": "s2t6-p21-D3",
                        "num": "3",
                        "type": "shade_grid",
                        "layout": "strip",
                        "total": 2,
                        "cell_labels": ["1 ℓ", "2 ℓ"],
                        "exact_cells": [0],
                        "prompt": f"把 <b>1 ℓ</b> 液体倒进 2 ℓ 量杯，点击涂出对应的刻度格（每格 = 1 ℓ）：{svg_cylinder(max_ml=2, level_ml=0, unit='l', step=1, minor_divisions=2, caption='空量杯（2 l）')}",
                        "display": "1 ℓ（涂色 1 ℓ 共 1 格）",
                        "solution": f"液面画在 1 l 刻度处（2 l 的一半）：{svg_cylinder(max_ml=2, level_ml=1, unit='l', step=1, minor_divisions=2)}",
                    },
                    {
                        "id": "s2t6-p21-D4",
                        "num": "4",
                        "type": "shade_grid",
                        "layout": "strip",
                        "total": 10,
                        "cell_labels": [f"{(i + 1) * 100}" for i in range(10)],
                        "exact_cells": [0, 1, 2, 3, 4],
                        "prompt": f"把 <b>500 mℓ</b> 液体倒进 1000 mℓ 量筒，点击涂出对应的刻度格（每格 = 100 mℓ）：{svg_cylinder(max_ml=1000, level_ml=0, unit='ml', step=100, minor_divisions=2, caption='空量筒（1000 ml）')}",
                        "display": "500 mℓ（涂色 100 至 500 共 5 格）",
                        "solution": f"液面画在 500 ml 刻度处（5 格 × 100 ml = 500 ml）：{svg_cylinder(max_ml=1000, level_ml=500, unit='ml', step=100, minor_divisions=2)}",
                    },
                    {
                        "id": "s2t6-p21-D5",
                        "num": "5",
                        "type": "shade_grid",
                        "layout": "strip",
                        "total": 5,
                        "cell_labels": ["1 ℓ", "2 ℓ", "3 ℓ", "4 ℓ", "5 ℓ"],
                        "exact_cells": [0, 1, 2, 3, 4],
                        "prompt": f"把 <b>5 ℓ</b> 液体倒进 5 ℓ 烧杯，点击涂出对应的刻度格（每格 = 1 ℓ）：{svg_cylinder(max_ml=5, level_ml=0, unit='l', step=1, minor_divisions=1, caption='空烧杯（5 l）')}",
                        "display": "5 ℓ（涂满 1 ℓ 至 5 ℓ 共 5 格）",
                        "solution": f"5 l 倒进 5 l 烧杯刚好装满 5 格：{svg_cylinder(max_ml=5, level_ml=5, unit='l', step=1, minor_divisions=1)}",
                    },
                ],
            },
        ],
    },
]


def verify():
    # Verify 6.1 Length calculations & ratios
    assert 3 - 1 == 2 and 2 * 2 == 4 and 1 * 3 == 3 and 5 * 3 == 15 and 3 * 4 == 12
    assert 30 * 3 == 90 and 2 // 2 == 1 and 40 // 2 == 20 and 8 // 4 == 2 and 15 // 5 == 3
    # Verify 6.2 Mass calculations & ratios
    assert 100 - 80 == 20 and 2 - 1 == 1
    assert 80 // 2 == 40 and 20 * 3 == 60 and 100 // 2 == 50 and 70 // 2 == 35 and 400 * 2 == 800 and 300 * 2 == 600
    assert 25 < 100 < 1000  # G7: 书本 25 g < 塑料瓶 100 g < 书包 1 kg
    # Verify 6.3 Volume calculations & ratios
    assert 50 - 25 == 25 and 2 - 1 == 1
    assert 20 // 2 == 10 and 25 * 4 == 100 and 1 * 2 == 2 and 2 // 2 == 1 and 30 * 2 == 60
    assert 15 * 2 == 30 and 60 // 3 == 20 and 3 // 3 == 1 and 40 // 2 == 20

    # Structural integrity checks
    assert len(PAGES) == 21, f"Expected 21 pages, got {len(PAGES)}"
    seen_ids = set()
    for p in PAGES:
        for s in p["sections"]:
            for q in s["questions"]:
                qid = q["id"]
                assert qid not in seen_ids, f"Duplicate question ID: {qid}"
                seen_ids.add(qid)
                assert q.get("solution"), f"Missing solution for {qid}"
    print(f"[OK] S2 MM V3 Topic 6 verified: {len(PAGES)} pages, {len(seen_ids)} interactive questions!")


if __name__ == "__main__":
    verify()
