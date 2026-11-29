# -*- coding: utf-8 -*-
"""Reusable crisp inline SVG generators for Primary Math & S2-S6 workbooks (Library v2)."""

import html
import itertools
import math

_SVG_NS = 'xmlns="http://www.w3.org/2000/svg"'
_SVG_UID = itertools.count(1)


def _uid(prefix: str) -> str:
    """Return a globally unique valid XML NCName ID for <clipPath>/<defs>."""
    return f"{prefix}-{next(_SVG_UID)}"


def _esc(text) -> str:
    """Escape text for safe XML 1.0 element body and double-quoted attributes."""
    return html.escape("" if text is None else str(text), quote=True)


def _fmt_num(val) -> str:
    """Format numeric axis/scale tick cleanly (100.0 -> '100', 0.5 -> '0.5')."""
    if isinstance(val, int) and not isinstance(val, bool):
        return str(val)
    f = float(val)
    if abs(f - round(f)) < 1e-9:
        return str(int(round(f)))
    return f"{f:g}"


def _auto_step(max_val, target_ticks=8):
    """Compute a clean 1 / 2 / 2.5 / 5 * 10^k major tick interval."""
    mv = max(1e-9, float(max_val))
    raw = mv / max(1, target_ticks)
    exp = math.floor(math.log10(raw))
    base = 10 ** exp
    for mult in (1.0, 2.0, 2.5, 5.0, 10.0):
        cand = mult * base
        if cand >= raw - 1e-12:
            return int(round(cand)) if abs(cand - round(cand)) < 1e-9 else round(cand, 6)
    return base * 10.0


def _polar(cx, cy, r, deg):
    """Return (x, y) on circle with 0 deg at 12 o'clock, increasing clockwise."""
    rad = math.radians(deg - 90.0)
    return cx + r * math.cos(rad), cy + r * math.sin(rad)


# ---------------------------------------------------------------------------
# 1. Existing 5 Helpers (100% Backward Compatible + XML 1.0 + decimal_dot)
# ---------------------------------------------------------------------------

def svg_abacus(
    h=0,
    t=0,
    o=0,
    cols=3,
    arrow_col=None,
    caption="",
    decimal_dot=False,
    decimal_places=2,
    digits=None,
    rod_labels=None,
):
    """
    Draw a Malaysian SJKC soroban/abacus showing digits on `cols` rods.
    Backward-compatible with svg_abacus(h, t, o, cols=3, arrow_col=None, caption="").
    Extended with decimal_dot (bool or int), decimal_places, digits list, and rod_labels.
    """
    if digits is None:
        n_cols = max(3, int(cols))
        raw_digits = [0] * (n_cols - 3) + [int(h), int(t), int(o)]
    else:
        d_list = [int(d) for d in digits]
        n_cols = max(1, int(cols), len(d_list))
        raw_digits = [0] * (n_cols - len(d_list)) + d_list
    clamped = [max(0, min(9, d)) for d in raw_digits]

    has_dot = False
    dp = 0
    if isinstance(decimal_dot, bool):
        if decimal_dot and n_cols >= 2:
            has_dot = True
            dp = max(1, min(int(decimal_places), n_cols - 1))
    elif isinstance(decimal_dot, (int, float)) and decimal_dot > 0 and n_cols >= 2:
        has_dot = True
        dp = max(1, min(int(decimal_dot), n_cols - 1))

    labels_map = {}
    if rod_labels is not None:
        if isinstance(rod_labels, dict):
            for k, v in rod_labels.items():
                idx = int(k)
                if 0 <= idx < n_cols:
                    labels_map[idx] = str(v)
        else:
            rl = list(rod_labels)
            offset = n_cols - len(rl)
            for idx_r, v in enumerate(rl):
                pos = offset + idx_r
                if 0 <= pos < n_cols and v is not None and str(v) != "":
                    labels_map[pos] = str(v)
    elif n_cols == 3 and not has_dot:
        labels_map = {0: "百位", 1: "十位", 2: "个位"}

    arrow_idx = None
    if arrow_col == "h":
        arrow_idx = n_cols - 3
    elif arrow_col == "t":
        arrow_idx = n_cols - 2
    elif arrow_col == "o":
        arrow_idx = n_cols - 1
    elif isinstance(arrow_col, int) and 0 <= arrow_col < n_cols:
        arrow_idx = arrow_col

    rod_w = 34
    pad_x = 26
    w = max(80, pad_x * 2 + rod_w * max(0, n_cols - 1))
    if arrow_idx is not None and labels_map:
        top_y = 36
    elif arrow_idx is not None:
        top_y = 26
    elif labels_map:
        top_y = 18
    else:
        top_y = 14
    beam_y = top_y + 34
    bot_y = beam_y + 82
    h_svg = bot_y + (22 if caption else 14)

    elems = [
        f'<rect x="6" y="{top_y}" width="{w - 12}" height="{bot_y - top_y}" rx="8" fill="#fdfbf7" stroke="#334155" stroke-width="2.5"/>',
    ]

    if has_dot:
        split_idx = n_cols - dp
        dot_x = pad_x + (split_idx - 0.5) * rod_w
        elems.append(
            f'<line x1="{dot_x:.1f}" y1="{top_y + 3}" x2="{dot_x:.1f}" y2="{bot_y - 3}" '
            f'stroke="#ef4444" stroke-width="1.3" stroke-dasharray="3,3" opacity="0.55"/>'
        )

    elems.append(f'<rect x="8" y="{beam_y - 3}" width="{w - 16}" height="6" fill="#334155"/>')

    for i, val in enumerate(clamped):
        cx = pad_x + i * rod_w
        elems.append(f'<line x1="{cx}" y1="{top_y + 2}" x2="{cx}" y2="{bot_y - 2}" stroke="#94a3b8" stroke-width="2"/>')
        if i in labels_map:
            elems.append(
                f'<text x="{cx}" y="{top_y - 4}" font-size="10.5" font-weight="800" '
                f'fill="#475569" text-anchor="middle">{_esc(labels_map[i])}</text>'
            )
        if arrow_idx == i:
            ay_bot = top_y - 16 if labels_map else top_y - 3
            elems.append(
                f'<path d="M{cx},3 L{cx},{ay_bot - 1} M{cx - 5},{ay_bot - 6} L{cx},{ay_bot} L{cx + 5},{ay_bot - 6}" '
                f'stroke="#dc2626" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
            )

        upper_on = val >= 5
        lower_cnt = val % 5
        uy = beam_y - 10 if upper_on else top_y + 11
        ufill = "#0f172a" if upper_on else "#ffffff"
        elems.append(f'<ellipse cx="{cx}" cy="{uy}" rx="10" ry="6.5" fill="{ufill}" stroke="#0f172a" stroke-width="1.6"/>')

        for b in range(4):
            if b < lower_cnt:
                ly = beam_y + 11 + b * 14
                lfill = "#0f172a"
            else:
                ly = bot_y - 10 - (3 - b) * 14
                lfill = "#ffffff"
            elems.append(f'<ellipse cx="{cx}" cy="{ly}" rx="10" ry="6.5" fill="{lfill}" stroke="#0f172a" stroke-width="1.6"/>')

    if has_dot:
        split_idx = n_cols - dp
        dot_x = pad_x + (split_idx - 0.5) * rod_w
        elems.append(
            f'<circle cx="{dot_x:.1f}" cy="{beam_y}" r="5.4" fill="#ffffff" stroke="#dc2626" stroke-width="1.8"/>'
        )
        elems.append(
            f'<circle cx="{dot_x:.1f}" cy="{beam_y}" r="2.8" fill="#dc2626"/>'
        )

    if caption:
        elems.append(
            f'<text x="{w / 2:.1f}" y="{h_svg - 4}" font-size="12" font-weight="700" '
            f'fill="#475569" text-anchor="middle">{_esc(caption)}</text>'
        )
    return (
        f'<svg {_SVG_NS} viewBox="0 0 {w} {h_svg}" class="wb-svg wb-svg-sm" '
        f'style="max-width:{min(w + 40, 320)}px;" aria-label="算珠盘">{"".join(elems)}</svg>'
    )


def svg_blocks(h, t, o):
    """Draw Base-10 blocks: h x 100-squares, t x 10-rods, o x 1-cubes."""
    h = max(0, int(h))
    t = max(0, int(t))
    o = max(0, int(o))
    elems = []
    sq = 56
    for i in range(h):
        col = i % 4
        row = i // 4
        bx = 10 + col * (sq + 10)
        by = 10 + row * (sq + 10)
        elems.append(f'<rect x="{bx}" y="{by}" width="{sq}" height="{sq}" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.6"/>')
        for g in range(1, 10):
            gx = bx + g * (sq / 10)
            gy = by + g * (sq / 10)
            elems.append(f'<line x1="{gx:.1f}" y1="{by}" x2="{gx:.1f}" y2="{by + sq}" stroke="#7dd3fc" stroke-width="0.7"/>')
            elems.append(f'<line x1="{bx}" y1="{gy:.1f}" x2="{bx + sq}" y2="{gy:.1f}" stroke="#7dd3fc" stroke-width="0.7"/>')
        elems.append(f'<text x="{bx + sq / 2}" y="{by + sq / 2 + 5}" font-size="13" font-weight="900" fill="#0c4a6e" text-anchor="middle">100</text>')

    rows_h = (h + 3) // 4 if h else 1
    x = 10 + (min(h, 4) * (sq + 10)) if h else 10
    if h > 4:
        x = 10 + 4 * (sq + 10)
    for i in range(t):
        rx = x + i * 14
        elems.append(f'<rect x="{rx}" y="10" width="10" height="56" rx="2" fill="#fef3c7" stroke="#b45309" stroke-width="1.4"/>')
        for g in range(1, 10):
            gy = 10 + g * 5.6
            elems.append(f'<line x1="{rx}" y1="{gy:.1f}" x2="{rx + 10}" y2="{gy:.1f}" stroke="#fcd34d" stroke-width="0.8"/>')
    if t:
        x += t * 14 + 10
    for i in range(o):
        cx = x + (i // 5) * 15
        cy = 10 + (i % 5) * 12
        elems.append(f'<rect x="{cx}" y="{cy}" width="10" height="10" rx="2" fill="#dcfce7" stroke="#15803d" stroke-width="1.4"/>')
    if o:
        x += ((o + 4) // 5) * 15 + 10

    total_w = max(x + 10, 220)
    total_h = max(rows_h * (sq + 10) + 12, 80)
    return (
        f'<svg {_SVG_NS} viewBox="0 0 {total_w} {total_h}" class="wb-svg" '
        f'style="max-width:{min(total_w + 60, 420)}px;" aria-label="百格块图">{"".join(elems)}</svg>'
    )


def svg_beads_jars(hundreds=0, tens=0, ones=0, ten_label="10"):
    """Draw jars of 100, rings/bundles of 10, and single beads."""
    hundreds = max(0, int(hundreds))
    tens = max(0, int(tens))
    ones = max(0, int(ones))
    elems = []
    x = 12
    for _ in range(hundreds):
        elems.append(f'<rect x="{x}" y="14" width="46" height="56" rx="8" fill="#fffbeb" stroke="#b45309" stroke-width="2"/>')
        elems.append(f'<ellipse cx="{x + 23}" cy="14" rx="23" ry="6" fill="#fde68a" stroke="#b45309" stroke-width="1.8"/>')
        elems.append(f'<text x="{x + 23}" y="48" font-size="14" font-weight="900" fill="#78350f" text-anchor="middle">100</text>')
        x += 56
    for _ in range(tens):
        cx, cy = x + 20, 38
        elems.append(f'<circle cx="{cx}" cy="{cy}" r="18" fill="#eff6ff" stroke="#2563eb" stroke-width="2" stroke-dasharray="5,3"/>')
        elems.append(f'<text x="{cx}" y="{cy + 5}" font-size="12" font-weight="900" fill="#1e40af" text-anchor="middle">{_esc(ten_label)}</text>')
        x += 44
    for i in range(ones):
        cx = x + 8 + (i % 5) * 16
        cy = 28 + (i // 5) * 20
        elems.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="#f43f5e" stroke="#881337" stroke-width="1.4"/>')
    if ones:
        x += min(ones, 5) * 16 + 14
    w = max(x + 10, 220)
    return (
        f'<svg {_SVG_NS} viewBox="0 0 {w} 84" class="wb-svg" '
        f'style="max-width:{min(w + 40, 420)}px;" aria-label="珠子数量图">{"".join(elems)}</svg>'
    )


def svg_number_line(ticks, labels, arrows=None, width=420):
    """
    Draw a crisp number line with `ticks` evenly spaced vertical marks.
    labels: dict of {tick_index: text}
    arrows: list of (tick_index, label_text) pointing up to tick.
    """
    ticks = max(2, int(ticks))
    labels = labels or {}
    pad = 30
    y = 32
    step = (width - pad * 2) / max(1, ticks - 1)
    h = 84 if arrows else 64
    elems = [
        f'<line x1="12" y1="{y}" x2="{width - 12}" y2="{y}" stroke="#1e293b" stroke-width="2.2"/>',
        f'<polygon points="10,{y} 18,{y - 5} 18,{y + 5}" fill="#1e293b"/>',
        f'<polygon points="{width - 10},{y} {width - 18},{y - 5} {width - 18},{y + 5}" fill="#1e293b"/>',
    ]
    for i in range(ticks):
        tx = pad + i * step
        is_major = i in labels
        t_len = 9 if is_major else 5
        elems.append(
            f'<line x1="{tx:.1f}" y1="{y - t_len}" x2="{tx:.1f}" y2="{y + t_len}" '
            f'stroke="#1e293b" stroke-width="{2 if is_major else 1.4}"/>'
        )
        if i in labels:
            elems.append(
                f'<text x="{tx:.1f}" y="{y + 25}" font-size="13" font-weight="800" '
                f'fill="#0f172a" text-anchor="middle">{_esc(labels[i])}</text>'
            )
    if arrows:
        for idx, txt in arrows:
            tx = pad + idx * step
            elems.append(f'<line x1="{tx:.1f}" y1="{y + 30}" x2="{tx:.1f}" y2="{y + 12}" stroke="#dc2626" stroke-width="2"/>')
            elems.append(f'<polygon points="{tx:.1f},{y + 10} {tx - 4:.1f},{y + 17} {tx + 4:.1f},{y + 17}" fill="#dc2626"/>')
            elems.append(f'<rect x="{tx - 20:.1f}" y="{y + 31}" width="40" height="22" rx="6" fill="#fef2f2" stroke="#dc2626" stroke-width="1.6"/>')
            elems.append(
                f'<text x="{tx:.1f}" y="{y + 46}" font-size="12" font-weight="900" '
                f'fill="#b91c1c" text-anchor="middle">{_esc(txt)}</text>'
            )
    return f'<svg {_SVG_NS} viewBox="0 0 {width} {h}" class="wb-svg" aria-label="数目线">{"".join(elems)}</svg>'


def svg_groups(num_groups, per_group, emoji="🍎", label_each=None):
    """Draw grouped items for counting/multiplication/division visuals (flex HTML)."""
    boxes = []
    esc_emoji = _esc(emoji)
    esc_lbl = _esc(label_each) if label_each else None
    for _ in range(max(0, int(num_groups))):
        if esc_lbl:
            inner = f"<span style='font-weight:900;font-size:0.95rem;color:#0f766e;'>{esc_lbl}</span>"
        else:
            inner = "".join(esc_emoji for _ in range(max(0, int(per_group))))
        boxes.append(
            "<span style='display:inline-flex;align-items:center;justify-content:center;padding:5px 8px;"
            "border:1.5px dashed #94a3b8;border-radius:10px;background:#fff;font-size:1.02rem;line-height:1.2;'>"
            f"{inner}</span>"
        )
    return f"<div style='display:flex;flex-wrap:wrap;gap:6px;margin:8px 0;'>{''.join(boxes)}</div>"


# ---------------------------------------------------------------------------
# 2. New Helper #1: svg_fraction_shape
# ---------------------------------------------------------------------------

def _factor_grid(parts):
    """Factor positive integer `parts` into (rows, cols) closest to square with rows <= cols."""
    n = max(1, int(parts))
    best = (1, n)
    root = int(math.isqrt(n))
    for r in range(root, 0, -1):
        if n % r == 0:
            best = (r, n // r)
            break
    return best


def _poly_pts(pts):
    return " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)


def _perimeter_wedges(center, verts, parts):
    """Split a convex polygon perimeter into `parts` equal arc-length wedges radiating from `center`."""
    n_v = len(verts)
    edge_lens = []
    cum = [0.0]
    for i in range(n_v):
        x0, y0 = verts[i]
        x1, y1 = verts[(i + 1) % n_v]
        d = math.hypot(x1 - x0, y1 - y0)
        edge_lens.append(d)
        cum.append(cum[-1] + d)
    total_p = cum[-1]

    def pt_at(dist):
        d = dist % total_p
        for idx in range(n_v):
            if d <= cum[idx + 1] + 1e-9 or idx == n_v - 1:
                t = (d - cum[idx]) / max(1e-9, edge_lens[idx])
                x0, y0 = verts[idx]
                x1, y1 = verts[(idx + 1) % n_v]
                return (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t)
        return verts[0]

    polys = []
    step = total_p / parts
    for k in range(parts):
        d0 = k * step
        d1 = (k + 1) * step
        pts = [center, pt_at(d0)]
        for idx in range(1, n_v):
            if d0 + 1e-6 < cum[idx] < d1 - 1e-6:
                pts.append(verts[idx])
        pts.append(verts[0] if k == parts - 1 else pt_at(d1))
        polys.append(pts)
    return polys


def svg_fraction_shape(
    kind="grid",
    parts=4,
    shaded=1,
    rows=None,
    cols=None,
    fill="#38bdf8",
    stroke="#0f172a",
    bg="#ffffff",
    size=144,
    label="",
):
    """
    Draw a fraction visual shape.
    kind: 'grid' | 'strip' | 'pie' | 'diag_square' | 'hexagon' | 'triangle' (plus aliases).
    shaded: int count (0..total) OR list/tuple/set of 0-based shaded indices.
    """
    raw_kind = str(kind or "grid").strip().lower().replace("-", "_").replace(" ", "_")
    kind_map = {
        "grid": "grid", "rect_grid": "grid", "rectangle": "grid", "square_grid": "grid",
        "strip": "strip", "bar": "strip", "row": "strip",
        "pie": "pie", "circle": "pie", "sector": "pie",
        "diag_square": "diag_square", "diagonal_square": "diag_square", "diag": "diag_square", "x_square": "diag_square",
        "hexagon": "hexagon", "hex": "hexagon",
        "triangle": "triangle", "tri": "triangle", "triangles": "triangle",
    }
    norm_kind = kind_map.get(raw_kind, "grid")
    parts_n = max(1, int(parts))
    size = max(80, int(size))
    fill_esc = _esc(fill)
    stroke_esc = _esc(stroke)
    bg_esc = _esc(bg)
    lbl_h = 20 if label else 0

    def norm_shaded(total_cnt):
        if isinstance(shaded, (list, tuple, set)):
            return {int(i) for i in shaded if 0 <= int(i) < total_cnt}
        return set(range(max(0, min(int(shaded), total_cnt))))

    elems = []
    css_cls = "wb-svg wb-svg-xs"
    max_w = None

    if norm_kind == "grid":
        if rows is not None and cols is not None:
            r, c = max(1, int(rows)), max(1, int(cols))
        elif rows is not None:
            r = max(1, int(rows))
            c = max(1, math.ceil(parts_n / r))
        elif cols is not None:
            c = max(1, int(cols))
            r = max(1, math.ceil(parts_n / c))
        else:
            r, c = _factor_grid(parts_n)
        total = r * c
        sh = norm_shaded(total)
        cw = min(38, max(14, int(196 / c)))
        ch = cw if (r * cw <= 140) else min(38, max(14, int(140 / r)))
        pad = 8
        gw, gh = c * cw, r * ch
        w, h = gw + 2 * pad, gh + 2 * pad + lbl_h
        for rr in range(r):
            for cc in range(c):
                idx = rr * c + cc
                cf = fill_esc if idx in sh else bg_esc
                elems.append(
                    f'<rect x="{pad + cc * cw}" y="{pad + rr * ch}" width="{cw}" height="{ch}" '
                    f'fill="{cf}" stroke="{stroke_esc}" stroke-width="1.6"/>'
                )
        elems.append(
            f'<rect x="{pad}" y="{pad}" width="{gw}" height="{gh}" fill="none" stroke="{stroke_esc}" stroke-width="2.2"/>'
        )
        if w > 210:
            css_cls = "wb-svg"
            max_w = min(w + 24, 380)

    elif norm_kind == "strip":
        sh = norm_shaded(parts_n)
        bar_w = min(340, max(180, parts_n * 34))
        bar_h = 42
        pad = 10
        seg_w = bar_w / parts_n
        w, h = bar_w + 2 * pad, bar_h + 2 * pad + lbl_h
        for i in range(parts_n):
            cf = fill_esc if i in sh else bg_esc
            elems.append(
                f'<rect x="{pad + i * seg_w:.2f}" y="{pad}" width="{seg_w:.2f}" height="{bar_h}" '
                f'fill="{cf}" stroke="{stroke_esc}" stroke-width="1.6"/>'
            )
        elems.append(
            f'<rect x="{pad}" y="{pad}" width="{bar_w}" height="{bar_h}" fill="none" stroke="{stroke_esc}" stroke-width="2.2"/>'
        )
        css_cls = "wb-svg"
        max_w = min(w + 24, 380)

    elif norm_kind == "pie":
        sh = norm_shaded(parts_n)
        w, h = size, size + lbl_h
        cx = cy = size / 2.0
        r = size * 0.42
        if parts_n == 1:
            cf = fill_esc if 0 in sh else bg_esc
            elems.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{cf}" stroke="{stroke_esc}" stroke-width="2.2"/>')
        else:
            for i in range(parts_n):
                a0 = -math.pi / 2.0 + 2.0 * math.pi * i / parts_n
                a1 = -math.pi / 2.0 + 2.0 * math.pi * (i + 1) / parts_n
                x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
                x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
                large = 1 if (a1 - a0) > math.pi else 0
                cf = fill_esc if i in sh else bg_esc
                elems.append(
                    f'<path d="M{cx:.2f},{cy:.2f} L{x0:.2f},{y0:.2f} A{r:.2f},{r:.2f} 0 {large},1 {x1:.2f},{y1:.2f} Z" '
                    f'fill="{cf}" stroke="{stroke_esc}" stroke-width="1.6"/>'
                )
            elems.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{stroke_esc}" stroke-width="2.2"/>')

    elif norm_kind == "diag_square":
        sh = norm_shaded(parts_n)
        w, h = size, size + lbl_h
        s = min(116.0, size - 20.0)
        pad = (size - s) / 2.0
        cx = cy = size / 2.0
        tl, tr = (pad, pad), (pad + s, pad)
        br, bl = (pad + s, pad + s), (pad, pad + s)
        tm, rm = (cx, pad), (pad + s, cy)
        bm, lm = (cx, pad + s), (pad, cy)
        c_pt = (cx, cy)
        if parts_n == 1:
            polys = [[tl, tr, br, bl]]
        elif parts_n == 2:
            polys = [[tl, tr, br], [tl, br, bl]]
        elif parts_n == 4:
            polys = [[tl, tr, c_pt], [tr, br, c_pt], [br, bl, c_pt], [bl, tl, c_pt]]
        elif parts_n == 8:
            polys = [
                [c_pt, tl, tm], [c_pt, tm, tr], [c_pt, tr, rm], [c_pt, rm, br],
                [c_pt, br, bm], [c_pt, bm, bl], [c_pt, bl, lm], [c_pt, lm, tl],
            ]
        else:
            polys = _perimeter_wedges(c_pt, [tl, tr, br, bl], parts_n)
        for i, poly in enumerate(polys):
            cf = fill_esc if i in sh else bg_esc
            elems.append(f'<polygon points="{_poly_pts(poly)}" fill="{cf}" stroke="{stroke_esc}" stroke-width="1.6"/>')
        elems.append(f'<rect x="{pad:.2f}" y="{pad:.2f}" width="{s:.2f}" height="{s:.2f}" fill="none" stroke="{stroke_esc}" stroke-width="2.2"/>')

    elif norm_kind == "hexagon":
        sh = norm_shaded(parts_n)
        w, h = size, size + lbl_h
        cx = cy = size / 2.0
        r = size * 0.40
        c_pt = (cx, cy)
        verts = [
            (cx + r * math.cos(math.radians(60 * k - 120)), cy + r * math.sin(math.radians(60 * k - 120)))
            for k in range(6)
        ]
        if parts_n == 1:
            polys = [verts]
        elif parts_n == 2:
            polys = [[verts[5], verts[0], verts[1], verts[2]], [verts[2], verts[3], verts[4], verts[5]]]
        elif parts_n == 3:
            polys = [[c_pt, verts[2 * k], verts[2 * k + 1], verts[(2 * k + 2) % 6]] for k in range(3)]
        elif parts_n == 6:
            polys = [[c_pt, verts[k], verts[(k + 1) % 6]] for k in range(6)]
        elif parts_n == 12:
            polys = []
            for k in range(6):
                v0, v1 = verts[k], verts[(k + 1) % 6]
                mid = ((v0[0] + v1[0]) / 2.0, (v0[1] + v1[1]) / 2.0)
                polys.append([c_pt, v0, mid])
                polys.append([c_pt, mid, v1])
        else:
            polys = _perimeter_wedges(c_pt, verts, parts_n)
        for i, poly in enumerate(polys):
            cf = fill_esc if i in sh else bg_esc
            elems.append(f'<polygon points="{_poly_pts(poly)}" fill="{cf}" stroke="{stroke_esc}" stroke-width="1.6"/>')
        elems.append(f'<polygon points="{_poly_pts(verts)}" fill="none" stroke="{stroke_esc}" stroke-width="2.2"/>')

    else:  # triangle
        sh = norm_shaded(parts_n)
        root_n = int(math.isqrt(parts_n))
        is_sq = root_n * root_n == parts_n and root_n >= 2
        if parts_n in (1, 2, 3) or is_sq:
            base = 124.0
            ht = base * math.sqrt(3.0) / 2.0
            pad = 12.0
            cx = pad + base / 2.0
            apex = (cx, pad)
            bl = (pad, pad + ht)
            br = (pad + base, pad + ht)
            w = int(round(base + 2 * pad))
            h = int(round(ht + 2 * pad + lbl_h))
            if parts_n == 1:
                polys = [[apex, br, bl]]
            elif parts_n == 2:
                bm = (cx, pad + ht)
                polys = [[apex, bl, bm], [apex, bm, br]]
            elif parts_n == 3:
                g_pt = (cx, pad + 2.0 * ht / 3.0)
                polys = [[g_pt, apex, br], [g_pt, br, bl], [g_pt, bl, apex]]
            else:
                def tri_pt(rr, jj):
                    # rr in 0..root_n, jj in 0..rr
                    y = pad + ht * (rr / root_n)
                    left_x = cx - (base / 2.0) * (rr / root_n)
                    x = left_x + (base / root_n) * jj
                    return (x, y)

                polys = []
                for rr in range(root_n):
                    for jj in range(rr + 1):
                        polys.append([tri_pt(rr, jj), tri_pt(rr + 1, jj), tri_pt(rr + 1, jj + 1)])
                        if jj < rr:
                            polys.append([tri_pt(rr, jj), tri_pt(rr, jj + 1), tri_pt(rr + 1, jj + 1)])
            for i, poly in enumerate(polys):
                cf = fill_esc if i in sh else bg_esc
                elems.append(f'<polygon points="{_poly_pts(poly)}" fill="{cf}" stroke="{stroke_esc}" stroke-width="1.6"/>')
            elems.append(f'<polygon points="{_poly_pts([apex, br, bl])}" fill="none" stroke="{stroke_esc}" stroke-width="2.2"/>')
        else:
            # Horizontal strip of alternating upright & inverted congruent equilateral triangles
            tw = max(24.0, min(42.0, 260.0 / (parts_n * 0.5 + 0.5)))
            th = tw * math.sqrt(3.0) / 2.0
            pad = 10.0
            w = int(round(pad * 2 + (parts_n + 1) * (tw / 2.0)))
            h = int(round(pad * 2 + th + lbl_h))
            for i in range(parts_n):
                x0 = pad + i * (tw / 2.0)
                if i % 2 == 0:
                    poly = [(x0, pad + th), (x0 + tw / 2.0, pad), (x0 + tw, pad + th)]
                else:
                    poly = [(x0, pad), (x0 + tw, pad), (x0 + tw / 2.0, pad + th)]
                cf = fill_esc if i in sh else bg_esc
                elems.append(f'<polygon points="{_poly_pts(poly)}" fill="{cf}" stroke="{stroke_esc}" stroke-width="1.8"/>')
            if w > 210:
                css_cls = "wb-svg"
                max_w = min(w + 24, 380)

    if label:
        elems.append(
            f'<text x="{w / 2.0:.1f}" y="{h - 5}" font-size="12" font-weight="800" '
            f'fill="#334155" text-anchor="middle">{_esc(label)}</text>'
        )
    style = f' style="max-width:{max_w}px;"' if max_w else ""
    return f'<svg {_SVG_NS} viewBox="0 0 {w} {h}" class="{css_cls}"{style} aria-label="分数图形">{"".join(elems)}</svg>'


# ---------------------------------------------------------------------------
# 3. New Helper #2: svg_myr_money
# ---------------------------------------------------------------------------

_MYR_NOTES = {
    100: {"fill": "#f3e8ff", "band": "#a855f7", "stroke": "#6b21a8", "text": "#581c87"},
    50:  {"fill": "#ccfbf1", "band": "#14b8a6", "stroke": "#0f766e", "text": "#115e59"},
    20:  {"fill": "#ffedd5", "band": "#f97316", "stroke": "#c2410c", "text": "#9a3412"},
    10:  {"fill": "#fee2e2", "band": "#ef4444", "stroke": "#b91c1c", "text": "#991b1b"},
    5:   {"fill": "#dcfce7", "band": "#22c55e", "stroke": "#15803d", "text": "#166534"},
    1:   {"fill": "#dbeafe", "band": "#3b82f6", "stroke": "#1d4ed8", "text": "#1e3a8a"},
}

_MYR_COINS = {
    50: {"r": 22, "fill": "#fef08a", "stroke": "#a16207", "text": "#713f12", "fs": 13},
    20: {"r": 19, "fill": "#fef08a", "stroke": "#a16207", "text": "#713f12", "fs": 12},
    10: {"r": 17, "fill": "#e2e8f0", "stroke": "#64748b", "text": "#1e293b", "fs": 11},
    5:  {"r": 15, "fill": "#f1f5f9", "stroke": "#64748b", "text": "#334155", "fs": 10},
}


def _parse_denom(val):
    if isinstance(val, (int, float)) and not isinstance(val, bool):
        return int(round(val))
    s = str(val).strip().upper()
    for tok in ("RINGGIT", "RM", "SEN", "CENTS", "CENT", "S", " "):
        s = s.replace(tok, "")
    return int(round(float(s)))


def _parse_money_items(raw, valid_denoms):
    if raw is None:
        return []
    out = []
    if isinstance(raw, dict):
        parsed_pairs = []
        for k, qty in raw.items():
            d = _parse_denom(k)
            if d in valid_denoms and int(qty) > 0:
                parsed_pairs.append((d, int(qty)))
        parsed_pairs.sort(key=lambda kv: -kv[0])
        for d, qty in parsed_pairs:
            out.extend([d] * qty)
    elif isinstance(raw, (int, float, str)):
        d = _parse_denom(raw)
        if d in valid_denoms:
            out.append(d)
    else:
        for item in raw:
            if isinstance(item, (list, tuple)) and len(item) == 2:
                d = _parse_denom(item[0])
                qty = int(item[1])
                if d in valid_denoms and qty > 0:
                    out.extend([d] * qty)
            else:
                d = _parse_denom(item)
                if d in valid_denoms:
                    out.append(d)
    return out


def svg_myr_money(
    notes=None,
    coins=None,
    caption="",
    show_total=False,
    max_per_row=4,
):
    """Draw authentic Malaysian Ringgit (RM100..RM1) banknotes and sen (50/20/10/5) coins."""
    note_list = _parse_money_items(notes, _MYR_NOTES)
    coin_list = _parse_money_items(coins, _MYR_COINS)
    max_per_row = max(1, int(max_per_row))
    max_coins_row = 7

    pad = 12
    note_w, note_h, gap_x, gap_y = 98, 50, 10, 10
    coin_slot = 50
    coin_row_h = 50

    n_note_rows = math.ceil(len(note_list) / max_per_row) if note_list else 0
    n_coin_rows = math.ceil(len(coin_list) / max_coins_row) if coin_list else 0
    note_cols = min(len(note_list), max_per_row) if note_list else 0
    coin_cols = min(len(coin_list), max_coins_row) if coin_list else 0

    notes_w = (note_cols * note_w + max(0, note_cols - 1) * gap_x) if note_cols else 0
    coins_w = (coin_cols * coin_slot) if coin_cols else 0
    inner_w = max(notes_w, coins_w, 160)
    w = inner_w + 2 * pad

    cur_y = pad
    elems = []

    if not note_list and not coin_list:
        body_h = 54
        elems.append(
            f'<rect x="{pad}" y="{cur_y}" width="{inner_w}" height="{body_h}" rx="8" '
            f'fill="#ffffff" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="5,4"/>'
        )
        elems.append(
            f'<text x="{w / 2:.1f}" y="{cur_y + 33}" font-size="16" font-weight="800" '
            f'fill="#64748b" text-anchor="middle">RM0.00</text>'
        )
        cur_y += body_h
    else:
        for idx, d in enumerate(note_list):
            spec = _MYR_NOTES[d]
            rr = idx // max_per_row
            cc = idx % max_per_row
            nx = pad + cc * (note_w + gap_x)
            ny = cur_y + rr * (note_h + gap_y)
            elems.append(
                f'<rect x="{nx}" y="{ny}" width="{note_w}" height="{note_h}" rx="5" '
                f'fill="{spec["fill"]}" stroke="{spec["stroke"]}" stroke-width="1.8"/>'
            )
            elems.append(
                f'<rect x="{nx + 3.5}" y="{ny + 3.5}" width="{note_w - 7}" height="{note_h - 7}" rx="3" '
                f'fill="none" stroke="{spec["stroke"]}" stroke-width="0.8" opacity="0.55"/>'
            )
            elems.append(
                f'<rect x="{nx + 4}" y="{ny + 4}" width="14" height="{note_h - 8}" rx="2" '
                f'fill="{spec["band"]}" opacity="0.28"/>'
            )
            elems.append(
                f'<circle cx="{nx + note_w - 15}" cy="{ny + note_h / 2:.1f}" r="9" '
                f'fill="{spec["band"]}" opacity="0.20"/>'
            )
            elems.append(
                f'<text x="{nx + note_w / 2:.1f}" y="{ny + 11}" font-size="5.5" font-weight="700" '
                f'fill="{spec["text"]}" text-anchor="middle" opacity="0.8">RINGGIT MALAYSIA</text>'
            )
            elems.append(
                f'<text x="{nx + note_w / 2 + 2:.1f}" y="{ny + 33}" font-size="18" font-weight="900" '
                f'fill="{spec["text"]}" text-anchor="middle">RM{d}</text>'
            )
            elems.append(
                f'<text x="{nx + note_w - 7}" y="{ny + 13}" font-size="8.5" font-weight="800" '
                f'fill="{spec["text"]}" text-anchor="end">{d}</text>'
            )
            elems.append(
                f'<text x="{nx + 7}" y="{ny + note_h - 6}" font-size="8.5" font-weight="800" '
                f'fill="{spec["text"]}" text-anchor="start">{d}</text>'
            )
        if n_note_rows:
            cur_y += n_note_rows * note_h + (n_note_rows - 1) * gap_y
            if coin_list:
                cur_y += 10

        for idx, c in enumerate(coin_list):
            spec = _MYR_COINS[c]
            rr = idx // max_coins_row
            cc = idx % max_coins_row
            cx = pad + cc * coin_slot + coin_slot / 2.0
            cy = cur_y + rr * coin_row_h + coin_row_h / 2.0
            r = spec["r"]
            elems.append(
                f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{spec["fill"]}" '
                f'stroke="{spec["stroke"]}" stroke-width="2"/>'
            )
            elems.append(
                f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r - 3.5:.1f}" fill="none" '
                f'stroke="{spec["stroke"]}" stroke-width="1" stroke-dasharray="2.5,2" opacity="0.7"/>'
            )
            elems.append(
                f'<text x="{cx:.1f}" y="{cy + 2:.1f}" font-size="{spec["fs"]}" font-weight="900" '
                f'fill="{spec["text"]}" text-anchor="middle">{c}</text>'
            )
            elems.append(
                f'<text x="{cx:.1f}" y="{cy + 10.5:.1f}" font-size="7.5" font-weight="700" '
                f'fill="{spec["text"]}" text-anchor="middle">sen</text>'
            )
        if n_coin_rows:
            cur_y += n_coin_rows * coin_row_h

    footer_lines = []
    if show_total:
        total_sen = sum(note_list) * 100 + sum(coin_list)
        footer_lines.append(f"RM{total_sen // 100}.{total_sen % 100:02d}")
    if caption:
        footer_lines.append(str(caption))

    footer_h = 20 * len(footer_lines)
    h = cur_y + pad + footer_h
    bg_card = (
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="10" '
        f'fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>'
    )
    footer_elems = []
    for idx, line in enumerate(footer_lines):
        fy = cur_y + pad + 12 + idx * 20 - 4
        col = "#0f766e" if (show_total and idx == 0) else "#475569"
        fw = "900" if (show_total and idx == 0) else "700"
        footer_elems.append(
            f'<text x="{w / 2:.1f}" y="{fy}" font-size="12.5" font-weight="{fw}" '
            f'fill="{col}" text-anchor="middle">{_esc(line)}</text>'
        )

    return (
        f'<svg {_SVG_NS} viewBox="0 0 {w} {h}" class="wb-svg" '
        f'style="max-width:{min(w + 20, 460)}px;" aria-label="马来西亚钱币">'
        f'{bg_card}{"".join(elems)}{"".join(footer_elems)}</svg>'
    )


# ---------------------------------------------------------------------------
# 4. New Helper #3: svg_clock
# ---------------------------------------------------------------------------

def svg_clock(
    hour=12,
    minute=0,
    show_min_ticks=True,
    show_min_labels=False,
    size=180,
    caption="",
):
    """Draw a crisp analog clock with accurate hour and minute hand angles."""
    size = max(120, int(size))
    w = size
    h = size + (22 if caption else 0)
    cx = cy = size / 2.0
    r = size * (0.37 if show_min_labels else 0.44)

    hour_deg = ((float(hour) % 12.0) * 30.0) + ((float(minute) % 60.0) * 0.5)
    min_deg = (float(minute) % 60.0) * 6.0

    elems = [
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#ffffff" stroke="#334155" stroke-width="3.2"/>',
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r - 3:.1f}" fill="none" stroke="#e2e8f0" stroke-width="1"/>',
    ]

    for k in range(60):
        deg = k * 6.0
        if k % 5 == 0:
            x1, y1 = _polar(cx, cy, r - 10, deg)
            x2, y2 = _polar(cx, cy, r - 3, deg)
            elems.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#0f172a" stroke-width="2.2"/>')
        elif show_min_ticks:
            x1, y1 = _polar(cx, cy, r - 6.5, deg)
            x2, y2 = _polar(cx, cy, r - 3, deg)
            elems.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#94a3b8" stroke-width="1.2"/>')

    num_fs = size * 0.082
    for hr in range(1, 13):
        nx, ny = _polar(cx, cy, r - 19, hr * 30.0)
        elems.append(
            f'<text x="{nx:.2f}" y="{ny + num_fs * 0.35:.2f}" font-size="{num_fs:.1f}" '
            f'font-weight="800" fill="#0f172a" text-anchor="middle">{hr}</text>'
        )

    if show_min_labels:
        m_fs = size * 0.056
        for m in range(0, 60, 5):
            mx, my = _polar(cx, cy, r + 12, m * 6.0)
            mlbl = "00" if m == 0 else str(m)
            elems.append(
                f'<text x="{mx:.2f}" y="{my + m_fs * 0.35:.2f}" font-size="{m_fs:.1f}" '
                f'font-weight="800" fill="#0f766e" text-anchor="middle">{mlbl}</text>'
            )

    hx0, hy0 = _polar(cx, cy, -r * 0.12, hour_deg)
    hx1, hy1 = _polar(cx, cy, r * 0.52, hour_deg)
    elems.append(
        f'<line x1="{hx0:.2f}" y1="{hy0:.2f}" x2="{hx1:.2f}" y2="{hy1:.2f}" '
        f'stroke="#0f172a" stroke-width="4.6" stroke-linecap="round"/>'
    )

    mx0, my0 = _polar(cx, cy, -r * 0.14, min_deg)
    mx1, my1 = _polar(cx, cy, r * 0.77, min_deg)
    elems.append(
        f'<line x1="{mx0:.2f}" y1="{my0:.2f}" x2="{mx1:.2f}" y2="{my1:.2f}" '
        f'stroke="#2563eb" stroke-width="3.0" stroke-linecap="round"/>'
    )

    elems.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.5" fill="#dc2626" stroke="#ffffff" stroke-width="1.5"/>')

    if caption:
        elems.append(
            f'<text x="{cx:.1f}" y="{h - 5}" font-size="12" font-weight="700" '
            f'fill="#475569" text-anchor="middle">{_esc(caption)}</text>'
        )
    return (
        f'<svg {_SVG_NS} viewBox="0 0 {w} {h}" class="wb-svg wb-svg-xs" '
        f'style="max-width:{min(size + 20, 210)}px;" aria-label="时钟">{"".join(elems)}</svg>'
    )


# ---------------------------------------------------------------------------
# 5. New Helper #4: svg_ruler
# ---------------------------------------------------------------------------

def svg_ruler(
    max_cm=15,
    objects=None,
    start_cm=0,
    show_mm=True,
    unit="cm",
    width=440,
    caption="",
):
    """Draw a calibrated cm/mm ruler with aligned object/line markers and non-zero start guides."""
    width = max(240, int(width))
    start_f = float(start_cm)
    max_f = max(start_f + 1.0, float(max_cm))
    span = max_f - start_f

    norm_objs = []
    if objects is not None:
        raw_list = [objects] if isinstance(objects, dict) else list(objects)
        palette = ["#f59e0b", "#3b82f6", "#10b981", "#ec4899"]
        for idx, item in enumerate(raw_list):
            if isinstance(item, dict):
                s_val = float(item.get("start", start_f))
                e_val = float(item.get("end", s_val + 1))
                norm_objs.append({
                    "start": min(s_val, e_val),
                    "end": max(s_val, e_val),
                    "label": str(item.get("label", "")),
                    "color": str(item.get("color", palette[idx % len(palette)])),
                    "kind": str(item.get("kind", "bar")).strip().lower(),
                    "show_guides": bool(item.get("show_guides", True)),
                })
            elif isinstance(item, (list, tuple)) and len(item) >= 2:
                s_val, e_val = float(item[0]), float(item[1])
                norm_objs.append({
                    "start": min(s_val, e_val),
                    "end": max(s_val, e_val),
                    "label": str(item[2]) if len(item) > 2 else "",
                    "color": str(item[3]) if len(item) > 3 else palette[idx % len(palette)],
                    "kind": "bar",
                    "show_guides": True,
                })

    pad_l, pad_r = 22.0, 24.0
    scale_w = width - pad_l - pad_r

    def x_of(cm_val):
        return pad_l + (float(cm_val) - start_f) / span * scale_w

    row_h = 34
    ruler_y = 14 + len(norm_objs) * row_h
    ruler_h = 46
    h = ruler_y + ruler_h + 12 + (20 if caption else 0)
    elems = []

    for idx, obj in enumerate(norm_objs):
        oy = 12 + idx * row_h
        x0 = x_of(obj["start"])
        x1 = x_of(obj["end"])
        ow = max(6.0, x1 - x0)
        col = _esc(obj["color"])
        kind = obj["kind"]

        if obj["show_guides"]:
            elems.append(
                f'<line x1="{x0:.2f}" y1="{oy + 18}" x2="{x0:.2f}" y2="{ruler_y}" '
                f'stroke="#dc2626" stroke-width="1.3" stroke-dasharray="3,2"/>'
            )
            elems.append(
                f'<line x1="{x1:.2f}" y1="{oy + 18}" x2="{x1:.2f}" y2="{ruler_y}" '
                f'stroke="#dc2626" stroke-width="1.3" stroke-dasharray="3,2"/>'
            )

        if kind == "pencil":
            eraser_w = min(10.0, ow * 0.18)
            tip_w = min(14.0, ow * 0.25)
            body_x = x0 + eraser_w
            body_w = max(2.0, ow - eraser_w - tip_w)
            by = oy + 12
            bh = 13
            elems.append(f'<rect x="{x0:.2f}" y="{by}" width="{eraser_w:.2f}" height="{bh}" rx="3" fill="#fda4af" stroke="#881337" stroke-width="1.2"/>')
            elems.append(f'<rect x="{body_x:.2f}" y="{by}" width="{body_w:.2f}" height="{bh}" fill="{col}" stroke="#334155" stroke-width="1.2"/>')
            cone_x = body_x + body_w
            elems.append(
                f'<polygon points="{cone_x:.2f},{by} {x1:.2f},{by + bh / 2:.2f} {cone_x:.2f},{by + bh}" '
                f'fill="#fde68a" stroke="#334155" stroke-width="1.2"/>'
            )
            lead_x = cone_x + tip_w * 0.65
            elems.append(
                f'<polygon points="{lead_x:.2f},{by + bh * 0.32:.2f} {x1:.2f},{by + bh / 2:.2f} {lead_x:.2f},{by + bh * 0.68:.2f}" '
                f'fill="#1e293b"/>'
            )
        elif kind == "line":
            ly = oy + 19
            elems.append(f'<line x1="{x0:.2f}" y1="{ly}" x2="{x1:.2f}" y2="{ly}" stroke="{col}" stroke-width="3.2" stroke-linecap="round"/>')
            elems.append(f'<line x1="{x0:.2f}" y1="{ly - 6}" x2="{x0:.2f}" y2="{ly + 6}" stroke="{col}" stroke-width="2.2"/>')
            elems.append(f'<line x1="{x1:.2f}" y1="{ly - 6}" x2="{x1:.2f}" y2="{ly + 6}" stroke="{col}" stroke-width="2.2"/>')
        else:
            elems.append(
                f'<rect x="{x0:.2f}" y="{oy + 11}" width="{ow:.2f}" height="16" rx="4" '
                f'fill="{col}" fill-opacity="0.88" stroke="#1e293b" stroke-width="1.3"/>'
            )

        if obj["label"]:
            elems.append(
                f'<text x="{(x0 + x1) / 2.0:.2f}" y="{oy + 8}" font-size="11" font-weight="800" '
                f'fill="#0f172a" text-anchor="middle">{_esc(obj["label"])}</text>'
            )

    elems.append(
        f'<rect x="8" y="{ruler_y}" width="{width - 16}" height="{ruler_h}" rx="5" '
        f'fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>'
    )

    c_start = int(math.floor(start_f))
    c_end = int(math.ceil(max_f))
    draw_fine_mm = show_mm and (scale_w / (span * 10.0) >= 2.0)

    for c in range(c_start, c_end + 1):
        if start_f - 1e-9 <= c <= max_f + 1e-9:
            tx = x_of(c)
            elems.append(f'<line x1="{tx:.2f}" y1="{ruler_y}" x2="{tx:.2f}" y2="{ruler_y + 16}" stroke="#0f172a" stroke-width="1.6"/>')
            elems.append(
                f'<text x="{tx:.2f}" y="{ruler_y + 32}" font-size="11" font-weight="800" '
                f'fill="#0f172a" text-anchor="middle">{c}</text>'
            )
        if show_mm and c < c_end:
            for mm in range(1, 10):
                val = c + mm * 0.1
                if val > max_f + 1e-9 or val < start_f - 1e-9:
                    continue
                if mm == 5:
                    tx = x_of(val)
                    elems.append(f'<line x1="{tx:.2f}" y1="{ruler_y}" x2="{tx:.2f}" y2="{ruler_y + 11}" stroke="#334155" stroke-width="1.1"/>')
                elif draw_fine_mm:
                    tx = x_of(val)
                    elems.append(f'<line x1="{tx:.2f}" y1="{ruler_y}" x2="{tx:.2f}" y2="{ruler_y + 7}" stroke="#64748b" stroke-width="0.8"/>')

    elems.append(
        f'<text x="{width - 14}" y="{ruler_y + ruler_h - 5}" font-size="9.5" font-weight="800" '
        f'fill="#92400e" text-anchor="end">{_esc(unit)}</text>'
    )

    if caption:
        elems.append(
            f'<text x="{width / 2.0:.1f}" y="{h - 4}" font-size="12" font-weight="700" '
            f'fill="#475569" text-anchor="middle">{_esc(caption)}</text>'
        )
    return f'<svg {_SVG_NS} viewBox="0 0 {width} {h}" class="wb-svg" aria-label="直尺">{"".join(elems)}</svg>'


# ---------------------------------------------------------------------------
# 6. New Helper #5: svg_cylinder
# ---------------------------------------------------------------------------

def svg_cylinder(
    max_ml=1000,
    level_ml=500,
    unit="ml",
    arrow_ml=None,
    step=None,
    minor_divisions=2,
    liquid_color="#60a5fa",
    label="",
    caption="",
):
    """Draw a graduated measuring cylinder with meniscus liquid fill and optional pointer arrow."""
    max_v = max(1e-6, float(max_ml))
    lvl_v = max(0.0, min(max_v, float(level_ml)))
    step_v = float(step) if (step is not None and float(step) > 0) else float(_auto_step(max_v, target_ticks=8))
    minor_div = max(1, int(minor_divisions))

    has_arrow = arrow_ml is not None
    w = 192 if has_arrow else 164
    top_off = 18 if label else 0
    h = 228 + top_off + (20 if caption else 0)

    x_l = 48 if has_arrow else 26
    cyl_w = 72
    x_r = x_l + cyl_w
    cx = x_l + cyl_w / 2.0
    y_top = 24 + top_off
    y_max = 44 + top_off
    y_zero = 200 + top_off
    scale_h = y_zero - y_max
    y_base = 210 + top_off

    def y_of(v):
        frac = max(0.0, min(1.0, float(v) / max_v))
        return y_zero - frac * scale_h

    elems = []
    if label:
        elems.append(
            f'<text x="{cx:.1f}" y="14" font-size="12" font-weight="800" '
            f'fill="#0f172a" text-anchor="middle">{_esc(label)}</text>'
        )

    # Glass backdrop
    elems.append(f'<rect x="{x_l}" y="{y_top}" width="{cyl_w}" height="{y_base - y_top}" fill="#f8fafc" stroke="none"/>')

    # Liquid fill + 3D meniscus
    if lvl_v > 0:
        y_lvl = y_of(lvl_v)
        lcol = _esc(liquid_color)
        elems.append(
            f'<rect x="{x_l + 2}" y="{y_lvl:.2f}" width="{cyl_w - 4}" height="{max(1.0, (y_base - 4) - y_lvl):.2f}" '
            f'fill="{lcol}" fill-opacity="0.72"/>'
        )
        elems.append(
            f'<ellipse cx="{cx:.1f}" cy="{y_lvl:.2f}" rx="{cyl_w / 2 - 2:.1f}" ry="5" '
            f'fill="#bfdbfe" stroke="#2563eb" stroke-width="1.5"/>'
        )

    # Subtle vertical glass highlight
    elems.append(
        f'<rect x="{x_l + 6}" y="{y_top + 6}" width="7" height="{y_base - y_top - 14}" rx="3" '
        f'fill="#ffffff" opacity="0.45"/>'
    )

    # Graduated ticks on right wall
    n_major = max(1, int(math.floor(max_v / step_v + 1e-9)))
    for k in range(1, n_major + 1):
        val = k * step_v
        if val > max_v + 1e-6:
            break
        yt = y_of(val)
        elems.append(f'<line x1="{x_r - 18}" y1="{yt:.2f}" x2="{x_r}" y2="{yt:.2f}" stroke="#0f172a" stroke-width="1.6"/>')
        elems.append(
            f'<text x="{x_r + 6}" y="{yt + 3.5:.2f}" font-size="10.5" font-weight="700" '
            f'fill="#0f172a" text-anchor="start">{_esc(_fmt_num(val))}</text>'
        )
        if minor_div >= 2:
            prev_val = (k - 1) * step_v
            for m in range(1, minor_div):
                mv = prev_val + (step_v * m / minor_div)
                if mv < max_v - 1e-9:
                    ym = y_of(mv)
                    elems.append(f'<line x1="{x_r - 10}" y1="{ym:.2f}" x2="{x_r}" y2="{ym:.2f}" stroke="#475569" stroke-width="1.0"/>')

    # Unit header
    elems.append(
        f'<text x="{x_r + 6}" y="{y_top + 6}" font-size="11" font-weight="900" '
        f'fill="#0f766e" text-anchor="start">{_esc(unit)}</text>'
    )

    # Glass walls, top rim, pedestal base
    elems.append(
        f'<path d="M{x_l},{y_top} L{x_l},{y_base} L{x_r},{y_base} L{x_r},{y_top}" '
        f'fill="none" stroke="#334155" stroke-width="2.2"/>'
    )
    elems.append(
        f'<ellipse cx="{cx:.1f}" cy="{y_top}" rx="{cyl_w / 2:.1f}" ry="6" '
        f'fill="#ffffff" fill-opacity="0.35" stroke="#334155" stroke-width="2"/>'
    )
    elems.append(
        f'<rect x="{x_l - 12}" y="{y_base}" width="{cyl_w + 24}" height="8" rx="4" '
        f'fill="#cbd5e1" stroke="#334155" stroke-width="1.8"/>'
    )

    if has_arrow:
        ya = y_of(arrow_ml)
        ax_tip = x_l - 3
        elems.append(f'<line x1="8" y1="{ya:.2f}" x2="{ax_tip - 8}" y2="{ya:.2f}" stroke="#dc2626" stroke-width="2.4" stroke-linecap="round"/>')
        elems.append(
            f'<polygon points="{ax_tip},{ya:.2f} {ax_tip - 10},{ya - 5:.2f} {ax_tip - 10},{ya + 5:.2f}" fill="#dc2626"/>'
        )

    if caption:
        elems.append(
            f'<text x="{w / 2.0:.1f}" y="{h - 4}" font-size="12" font-weight="700" '
            f'fill="#475569" text-anchor="middle">{_esc(caption)}</text>'
        )
    return (
        f'<svg {_SVG_NS} viewBox="0 0 {w} {h}" class="wb-svg wb-svg-xs" '
        f'style="max-width:192px;" aria-label="量筒">{"".join(elems)}</svg>'
    )


# ---------------------------------------------------------------------------
# 7. New Helper #6: svg_scale
# ---------------------------------------------------------------------------

def svg_scale(
    max_val=1000,
    reading=250,
    unit="g",
    item_label="",
    step=None,
    minor_divisions=5,
    caption="",
):
    """Draw a dial weighing scale with pan, optional item badge, graduated 360-deg dial, and needle."""
    max_v = max(1e-6, float(max_val))
    read_v = max(0.0, float(reading))
    step_v = float(step) if (step is not None and float(step) > 0) else float(_auto_step(max_v, target_ticks=10))
    minor_div = max(1, int(minor_divisions))

    w = 210
    top_extra = 28 if item_label else 0
    h = 216 + top_extra + (20 if caption else 0)
    cx = 105.0
    pan_y = 14 + top_extra
    body_y = pan_y + 28
    cy = body_y + 78.0
    r = 64.0

    elems = []
    if item_label:
        elems.append(
            f'<rect x="46" y="8" width="118" height="28" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="1.6"/>'
        )
        elems.append(
            f'<text x="{cx:.1f}" y="27" font-size="12" font-weight="800" fill="#78350f" text-anchor="middle">{_esc(item_label)}</text>'
        )

    # Pan & stem
    elems.append(
        f'<path d="M40,{pan_y} L170,{pan_y} L158,{pan_y + 14} L52,{pan_y + 14} Z" '
        f'fill="#e2e8f0" stroke="#334155" stroke-width="2"/>'
    )
    elems.append(f'<rect x="97" y="{pan_y + 14}" width="16" height="14" fill="#94a3b8" stroke="#334155" stroke-width="1.6"/>')

    # Housing body + collar + feet
    elems.append(
        f'<path d="M44,{body_y + 8} Q44,{body_y} 54,{body_y} L156,{body_y} Q166,{body_y} 166,{body_y + 8} '
        f'L182,{body_y + 148} Q184,{body_y + 158} 172,{body_y + 158} L38,{body_y + 158} Q26,{body_y + 158} 28,{body_y + 148} Z" '
        f'fill="#f1f5f9" stroke="#334155" stroke-width="2.2"/>'
    )
    elems.append(f'<rect x="76" y="{body_y}" width="58" height="7" rx="3" fill="#0d9488"/>')
    elems.append(f'<rect x="40" y="{body_y + 158}" width="26" height="6" rx="3" fill="#475569"/>')
    elems.append(f'<rect x="144" y="{body_y + 158}" width="26" height="6" rx="3" fill="#475569"/>')

    # Circular dial
    elems.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#ffffff" stroke="#334155" stroke-width="2.4"/>')
    elems.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r - 2.5:.1f}" fill="none" stroke="#e2e8f0" stroke-width="1"/>')

    n_major = max(2, int(round(max_v / step_v)))
    for k in range(n_major):
        val = k * step_v
        deg = (val / max_v) * 360.0
        x1, y1 = _polar(cx, cy, r - 11, deg)
        x2, y2 = _polar(cx, cy, r - 2, deg)
        elems.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#0f172a" stroke-width="2"/>')
        lx, ly = _polar(cx, cy, r - 21, deg)
        elems.append(
            f'<text x="{lx:.2f}" y="{ly + 3.5:.2f}" font-size="10" font-weight="800" '
            f'fill="#0f172a" text-anchor="middle">{_esc(_fmt_num(val))}</text>'
        )
        for m in range(1, minor_div):
            m_deg = ((val + step_v * m / minor_div) / max_v) * 360.0
            is_mid = (minor_div % 2 == 0) and (m == minor_div // 2)
            t_in = r - 8.5 if is_mid else r - 6
            mx1, my1 = _polar(cx, cy, t_in, m_deg)
            mx2, my2 = _polar(cx, cy, r - 2, m_deg)
            elems.append(
                f'<line x1="{mx1:.2f}" y1="{my1:.2f}" x2="{mx2:.2f}" y2="{my2:.2f}" '
                f'stroke="#64748b" stroke-width="{1.3 if is_mid else 0.9}"/>'
            )

    elems.append(
        f'<text x="{cx:.1f}" y="{cy + 25:.1f}" font-size="12" font-weight="900" '
        f'fill="#0f766e" text-anchor="middle">{_esc(unit)}</text>'
    )

    needle_deg = (read_v / max_v) * 360.0
    tip = _polar(cx, cy, r - 12, needle_deg)
    sh_l = _polar(cx, cy, 3.5, needle_deg - 90.0)
    sh_r = _polar(cx, cy, 3.5, needle_deg + 90.0)
    tail = _polar(cx, cy, -12.0, needle_deg)
    elems.append(
        f'<polygon points="{_poly_pts([tip, sh_r, tail, sh_l])}" fill="#dc2626" stroke="#991b1b" stroke-width="0.8"/>'
    )
    elems.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5" fill="#1e293b" stroke="#ffffff" stroke-width="1.5"/>')

    if caption:
        elems.append(
            f'<text x="{cx:.1f}" y="{h - 4}" font-size="12" font-weight="700" '
            f'fill="#475569" text-anchor="middle">{_esc(caption)}</text>'
        )
    return (
        f'<svg {_SVG_NS} viewBox="0 0 {w} {h}" class="wb-svg wb-svg-xs" '
        f'style="max-width:210px;" aria-label="台秤">{"".join(elems)}</svg>'
    )


# ---------------------------------------------------------------------------
# 8. New Helpers #7 & #8: svg_3d_shape & svg_3d_net
# ---------------------------------------------------------------------------

_SHAPE_3D_ALIASES = {
    "cube": "cube", "正方体": "cube", "立方体": "cube",
    "cuboid": "cuboid", "rectangular_prism": "cuboid", "box": "cuboid", "长方体": "cuboid",
    "square_pyramid": "square_pyramid", "pyramid": "square_pyramid",
    "正方棱锥体": "square_pyramid", "棱锥体": "square_pyramid", "四棱锥": "square_pyramid", "角锥体": "square_pyramid",
    "cylinder": "cylinder", "圆柱体": "cylinder", "圆柱": "cylinder",
    "cone": "cone", "圆锥体": "cone", "圆锥": "cone",
    "sphere": "sphere", "球体": "sphere", "球": "sphere",
}

_SHAPE_3D_THEMES = {
    "blue":   ("#bae6fd", "#38bdf8", "#0284c7", "#0c4a6e"),
    "teal":   ("#99f6e4", "#2dd4bf", "#0d9488", "#134e4a"),
    "amber":  ("#fde68a", "#fbbf24", "#d97706", "#78350f"),
    "purple": ("#e9d5ff", "#a855f7", "#7e22ce", "#581c87"),
    "green":  ("#bbf7d0", "#4ade80", "#16a34a", "#14532d"),
}


def _normalize_3d_name(name):
    raw = str(name or "").strip().lower().replace("-", "_").replace(" ", "_")
    if raw in _SHAPE_3D_ALIASES:
        return _SHAPE_3D_ALIASES[raw]
    # Also check original stripped Chinese directly
    orig = str(name or "").strip()
    if orig in _SHAPE_3D_ALIASES:
        return _SHAPE_3D_ALIASES[orig]
    raise ValueError(f"Unknown 3D shape name: {name!r}. Supported: cube, cuboid, square_pyramid, cylinder, cone, sphere (and ZH aliases).")


def _resolve_3d_palette(color):
    key = str(color or "blue").strip().lower()
    if key in _SHAPE_3D_THEMES:
        return _SHAPE_3D_THEMES[key]
    c = _esc(color)
    return (c, c, c, "#0f172a")


def svg_3d_shape(
    name,
    show_hidden_edges=True,
    show_vertices=False,
    color="blue",
    caption="",
):
    """Draw a shaded 3D solid (cube, cuboid, square_pyramid, cylinder, cone, sphere) with EN/ZH aliases."""
    shape = _normalize_3d_name(name)
    c_top, c_front, c_side, c_stroke = _resolve_3d_palette(color)
    custom_hex = str(color or "blue").strip().lower() not in _SHAPE_3D_THEMES
    op_top = ' fill-opacity="0.55"' if custom_hex else ""
    op_front = ' fill-opacity="0.82"' if custom_hex else ""
    op_side = ' fill-opacity="1.0"' if custom_hex else ""

    w = 180
    h = 156 + (20 if caption else 0)
    elems = []
    verts = []

    if shape == "cube":
        fl_t, fr_t, fr_b, fl_b = (42, 60), (114, 60), (114, 132), (42, 132)
        bl_t, br_t, br_b, bl_b = (72, 36), (144, 36), (144, 108), (72, 108)
        verts = [fl_t, fr_t, fr_b, fl_b, bl_t, br_t, br_b, bl_b]
        elems.append(f'<polygon points="{_poly_pts([fl_t, fr_t, br_t, bl_t])}" fill="{c_top}"{op_top} stroke="{c_stroke}" stroke-width="2" stroke-linejoin="round"/>')
        elems.append(f'<polygon points="{_poly_pts([fl_t, fr_t, fr_b, fl_b])}" fill="{c_front}"{op_front} stroke="{c_stroke}" stroke-width="2" stroke-linejoin="round"/>')
        elems.append(f'<polygon points="{_poly_pts([fr_t, br_t, br_b, fr_b])}" fill="{c_side}"{op_side} stroke="{c_stroke}" stroke-width="2" stroke-linejoin="round"/>')
        if show_hidden_edges:
            for p0, p1 in ((bl_t, bl_b), (bl_b, fl_b), (bl_b, br_b)):
                elems.append(f'<line x1="{p0[0]}" y1="{p0[1]}" x2="{p1[0]}" y2="{p1[1]}" stroke="{c_stroke}" stroke-width="1.4" stroke-dasharray="4,3" opacity="0.55"/>')

    elif shape == "cuboid":
        fl_t, fr_t, fr_b, fl_b = (24, 66), (128, 66), (128, 128), (24, 128)
        bl_t, br_t, br_b, bl_b = (56, 42), (160, 42), (160, 104), (56, 104)
        verts = [fl_t, fr_t, fr_b, fl_b, bl_t, br_t, br_b, bl_b]
        elems.append(f'<polygon points="{_poly_pts([fl_t, fr_t, br_t, bl_t])}" fill="{c_top}"{op_top} stroke="{c_stroke}" stroke-width="2" stroke-linejoin="round"/>')
        elems.append(f'<polygon points="{_poly_pts([fl_t, fr_t, fr_b, fl_b])}" fill="{c_front}"{op_front} stroke="{c_stroke}" stroke-width="2" stroke-linejoin="round"/>')
        elems.append(f'<polygon points="{_poly_pts([fr_t, br_t, br_b, fr_b])}" fill="{c_side}"{op_side} stroke="{c_stroke}" stroke-width="2" stroke-linejoin="round"/>')
        if show_hidden_edges:
            for p0, p1 in ((bl_t, bl_b), (bl_b, fl_b), (bl_b, br_b)):
                elems.append(f'<line x1="{p0[0]}" y1="{p0[1]}" x2="{p1[0]}" y2="{p1[1]}" stroke="{c_stroke}" stroke-width="1.4" stroke-dasharray="4,3" opacity="0.55"/>')

    elif shape == "square_pyramid":
        apex = (90, 20)
        fl, fr, br, bl = (34, 126), (118, 126), (150, 94), (66, 94)
        verts = [apex, fl, fr, br, bl]
        if show_hidden_edges:
            elems.append(f'<polygon points="{_poly_pts([fl, fr, br, bl])}" fill="{c_top}" fill-opacity="0.35" stroke="none"/>')
        elems.append(f'<polygon points="{_poly_pts([apex, fl, fr])}" fill="{c_front}"{op_front} stroke="{c_stroke}" stroke-width="2" stroke-linejoin="round"/>')
        elems.append(f'<polygon points="{_poly_pts([apex, fr, br])}" fill="{c_side}"{op_side} stroke="{c_stroke}" stroke-width="2" stroke-linejoin="round"/>')
        if show_hidden_edges:
            for p0, p1 in ((apex, bl), (fl, bl), (bl, br)):
                elems.append(f'<line x1="{p0[0]}" y1="{p0[1]}" x2="{p1[0]}" y2="{p1[1]}" stroke="{c_stroke}" stroke-width="1.4" stroke-dasharray="4,3" opacity="0.6"/>')

    elif shape == "cylinder":
        cx, rx, ry, y_top, y_bot = 90, 44, 14, 38, 124
        elems.append(
            f'<path d="M{cx - rx},{y_top} L{cx - rx},{y_bot} A{rx},{ry} 0 0,0 {cx + rx},{y_bot} '
            f'L{cx + rx},{y_top} Z" fill="{c_front}"{op_front} stroke="{c_stroke}" stroke-width="2"/>'
        )
        elems.append(
            f'<ellipse cx="{cx}" cy="{y_top}" rx="{rx}" ry="{ry}" fill="{c_top}"{op_top} stroke="{c_stroke}" stroke-width="2"/>'
        )
        if show_hidden_edges:
            elems.append(
                f'<path d="M{cx - rx},{y_bot} A{rx},{ry} 0 0,1 {cx + rx},{y_bot}" '
                f'fill="none" stroke="{c_stroke}" stroke-width="1.4" stroke-dasharray="4,3" opacity="0.6"/>'
            )

    elif shape == "cone":
        apex = (90, 20)
        cx, cy, rx, ry = 90, 124, 46, 15
        verts = [apex]
        elems.append(
            f'<path d="M{apex[0]},{apex[1]} L{cx - rx},{cy} A{rx},{ry} 0 0,0 {cx + rx},{cy} Z" '
            f'fill="{c_front}"{op_front} stroke="{c_stroke}" stroke-width="2" stroke-linejoin="round"/>'
        )
        if show_hidden_edges:
            elems.append(
                f'<path d="M{cx - rx},{cy} A{rx},{ry} 0 0,1 {cx + rx},{cy}" '
                f'fill="none" stroke="{c_stroke}" stroke-width="1.4" stroke-dasharray="4,3" opacity="0.6"/>'
            )

    else:  # sphere
        cx, cy, r = 90, 78, 52
        elems.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c_front}"{op_front} stroke="{c_stroke}" stroke-width="2.2"/>')
        elems.append(f'<ellipse cx="{cx - 14}" cy="{cy - 18}" rx="14" ry="9" fill="#ffffff" opacity="0.35"/>')
        if show_hidden_edges:
            elems.append(f'<path d="M{cx - r},{cy} A{r},16 0 0,1 {cx + r},{cy}" fill="none" stroke="{c_stroke}" stroke-width="1.3" stroke-dasharray="4,3" opacity="0.55"/>')
        elems.append(f'<path d="M{cx - r},{cy} A{r},16 0 0,0 {cx + r},{cy}" fill="none" stroke="{c_stroke}" stroke-width="1.4" opacity="0.7"/>')

    if show_vertices:
        for vx, vy in verts:
            elems.append(f'<circle cx="{vx}" cy="{vy}" r="4.2" fill="#ef4444" stroke="#ffffff" stroke-width="1.4"/>')

    if caption:
        elems.append(
            f'<text x="{w / 2.0:.1f}" y="{h - 4}" font-size="12" font-weight="700" '
            f'fill="#475569" text-anchor="middle">{_esc(caption)}</text>'
        )
    return (
        f'<svg {_SVG_NS} viewBox="0 0 {w} {h}" class="wb-svg wb-svg-xs" '
        f'style="max-width:185px;" aria-label="立体图形">{"".join(elems)}</svg>'
    )


def _get_face_attr(container, idx, default):
    if container is None:
        return default
    if isinstance(container, dict):
        if idx in container:
            return container[idx]
        if str(idx) in container:
            return container[str(idx)]
        return default
    if isinstance(container, (list, tuple)) and 0 <= idx < len(container):
        val = container[idx]
        return default if val is None else val
    return default


def svg_3d_net(
    name,
    face_colors=None,
    face_labels=None,
    caption="",
):
    """Draw a fold-accurate 2D net for cube, cuboid, square_pyramid, cylinder, or cone."""
    shape = _normalize_3d_name(name)
    if shape == "sphere":
        raise ValueError("Sphere does not have a flat 2D net.")

    elems = []
    cap_h = 20 if caption else 0

    def face_col(idx, default="#e0f2fe"):
        return _esc(_get_face_attr(face_colors, idx, default))

    def face_lbl(idx):
        val = _get_face_attr(face_labels, idx, "")
        return _esc(val) if val != "" else ""

    def put_label(cx, cy, idx):
        lbl = face_lbl(idx)
        if lbl:
            elems.append(
                f'<text x="{cx:.1f}" y="{cy + 4.5:.1f}" font-size="13" font-weight="800" '
                f'fill="#0f172a" text-anchor="middle">{lbl}</text>'
            )

    if shape == "cube":
        w, h = 184, 136 + cap_h
        s = 38
        rects = [(52, 11), (14, 49), (52, 49), (90, 49), (128, 49), (52, 87)]
        for idx, (rx, ry) in enumerate(rects):
            elems.append(f'<rect x="{rx}" y="{ry}" width="{s}" height="{s}" fill="{face_col(idx)}" stroke="none"/>')
        # Outer cut perimeter
        outer = (
            "M52,11 L90,11 L90,49 L166,49 L166,87 L90,87 L90,125 L52,125 L52,87 L14,87 L14,49 L52,49 Z"
        )
        elems.append(f'<path d="{outer}" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/>')
        # Internal fold lines
        for x1, y1, x2, y2 in (
            (52, 49, 90, 49), (52, 87, 90, 87), (52, 49, 52, 87), (90, 49, 90, 87), (128, 49, 128, 87)
        ):
            elems.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#475569" stroke-width="1.5" stroke-dasharray="4,3"/>')
        for idx, (rx, ry) in enumerate(rects):
            put_label(rx + s / 2.0, ry + s / 2.0, idx)

    elif shape == "cuboid":
        w, h = 184, 120 + cap_h
        rects = [
            (40, 12, 52, 26),   # 0 Top
            (14, 38, 26, 44),   # 1 Left
            (40, 38, 52, 44),   # 2 Center
            (92, 38, 26, 44),   # 3 Right
            (118, 38, 52, 44),  # 4 Back
            (40, 82, 52, 26),   # 5 Bottom
        ]
        for idx, (rx, ry, rw, rh) in enumerate(rects):
            elems.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" fill="{face_col(idx)}" stroke="none"/>')
        outer = (
            "M40,12 L92,12 L92,38 L170,38 L170,82 L92,82 L92,108 L40,108 L40,82 L14,82 L14,38 L40,38 Z"
        )
        elems.append(f'<path d="{outer}" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/>')
        for x1, y1, x2, y2 in (
            (40, 38, 92, 38), (40, 82, 92, 82), (40, 38, 40, 82), (92, 38, 92, 82), (118, 38, 118, 82)
        ):
            elems.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#475569" stroke-width="1.5" stroke-dasharray="4,3"/>')
        for idx, (rx, ry, rw, rh) in enumerate(rects):
            put_label(rx + rw / 2.0, ry + rh / 2.0, idx)

    elif shape == "square_pyramid":
        w, h = 180, 180 + cap_h
        elems.append(f'<rect x="68" y="68" width="44" height="44" fill="{face_col(0)}" stroke="none"/>')
        tris = [
            [(68, 68), (112, 68), (90, 26)],    # 1 Top
            [(112, 68), (112, 112), (154, 90)], # 2 Right
            [(112, 112), (68, 112), (90, 154)], # 3 Bottom
            [(68, 112), (68, 68), (26, 90)],    # 4 Left
        ]
        for idx, tri in enumerate(tris, start=1):
            elems.append(f'<polygon points="{_poly_pts(tri)}" fill="{face_col(idx)}" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/>')
        # Re-stroke base square as dashed fold lines
        elems.append('<rect x="68" y="68" width="44" height="44" fill="none" stroke="#475569" stroke-width="1.5" stroke-dasharray="4,3"/>')
        put_label(90, 90, 0)
        put_label(90, 52, 1)
        put_label(128, 90, 2)
        put_label(90, 128, 3)
        put_label(52, 90, 4)

    elif shape == "cylinder":
        w, h = 180, 172 + cap_h
        elems.append(f'<rect x="24" y="58" width="132" height="56" fill="{face_col(0, "#fef3c7")}" stroke="#0f172a" stroke-width="2"/>')
        elems.append(f'<circle cx="90" cy="37" r="21" fill="{face_col(1, "#e0f2fe")}" stroke="#0f172a" stroke-width="2"/>')
        elems.append(f'<circle cx="90" cy="135" r="21" fill="{face_col(2, "#e0f2fe")}" stroke="#0f172a" stroke-width="2"/>')
        put_label(90, 86, 0)
        put_label(90, 37, 1)
        put_label(90, 135, 2)

    else:  # cone
        w, h = 180, 156 + cap_h
        ax, ay = 90.0, 18.0
        rs = 74.0
        # 120 deg sector centered downward (angles 30 deg and 150 deg from +x axis)
        x_r = ax + rs * math.cos(math.radians(30))
        y_r = ay + rs * math.sin(math.radians(30))
        x_l = ax + rs * math.cos(math.radians(150))
        y_l = ay + rs * math.sin(math.radians(150))
        r_base = rs / 3.0
        cy_base = ay + rs + r_base
        elems.append(
            f'<path d="M{ax:.1f},{ay:.1f} L{x_r:.2f},{y_r:.2f} A{rs:.1f},{rs:.1f} 0 0,1 {x_l:.2f},{y_l:.2f} Z" '
            f'fill="{face_col(0, "#fef3c7")}" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/>'
        )
        elems.append(
            f'<circle cx="{ax:.1f}" cy="{cy_base:.2f}" r="{r_base:.2f}" '
            f'fill="{face_col(1, "#e0f2fe")}" stroke="#0f172a" stroke-width="2"/>'
        )
        put_label(ax, ay + rs * 0.62, 0)
        put_label(ax, cy_base, 1)

    if caption:
        elems.append(
            f'<text x="{w / 2.0:.1f}" y="{h - 4}" font-size="12" font-weight="700" '
            f'fill="#475569" text-anchor="middle">{_esc(caption)}</text>'
        )
    return (
        f'<svg {_SVG_NS} viewBox="0 0 {w} {h}" class="wb-svg wb-svg-xs" '
        f'style="max-width:210px;" aria-label="立体展开图">{"".join(elems)}</svg>'
    )


# ---------------------------------------------------------------------------
# 9. New Helpers #9, #10, #11: svg_tally, svg_bar_chart, svg_pictograph
# ---------------------------------------------------------------------------

def svg_tally(
    count,
    color="#0f172a",
    slash_color="#dc2626",
    stroke_width=2.6,
    height=32,
    max_groups_per_row=5,
):
    """Draw 5-gate tally marks (4 vertical strokes + 1 diagonal slash per group of 5)."""
    cnt = max(0, int(count))
    height = max(22, int(height))
    max_gpr = max(1, int(max_groups_per_row))
    col_esc = _esc(color)
    slash_esc = _esc(slash_color)

    if cnt == 0:
        return (
            f'<svg {_SVG_NS} viewBox="0 0 40 {height}" class="wb-svg wb-svg-xs" '
            f'style="max-width:52px;" aria-label="计数符号 0">'
            f'<line x1="12" y1="{height / 2:.1f}" x2="28" y2="{height / 2:.1f}" '
            f'stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/></svg>'
        )

    n_full = cnt // 5
    rem = cnt % 5
    n_clusters = n_full + (1 if rem else 0)
    dx = 7
    bar_h = height - 10
    group_w = 38
    pad_x = 8
    pad_y = 5

    cols = min(n_clusters, max_gpr)
    rows = math.ceil(n_clusters / max_gpr)
    w = max(40, pad_x * 2 + cols * group_w - 10)
    h = rows * height
    elems = []

    for c_idx in range(n_clusters):
        rr = c_idx // max_gpr
        cc = c_idx % max_gpr
        gx = pad_x + cc * group_w
        gy = pad_y + rr * height
        is_full = c_idx < n_full
        strokes = 4 if is_full else rem
        for k in range(strokes):
            lx = gx + k * dx
            elems.append(
                f'<line x1="{lx}" y1="{gy}" x2="{lx}" y2="{gy + bar_h}" '
                f'stroke="{col_esc}" stroke-width="{stroke_width}" stroke-linecap="round"/>'
            )
        if is_full:
            elems.append(
                f'<line x1="{gx - 3}" y1="{gy + bar_h - 2}" x2="{gx + 3 * dx + 3}" y2="{gy + 2}" '
                f'stroke="{slash_esc}" stroke-width="{stroke_width}" stroke-linecap="round"/>'
            )

    return (
        f'<svg {_SVG_NS} viewBox="0 0 {w} {h}" class="wb-svg wb-svg-xs" '
        f'style="max-width:{min(w + 12, 240)}px;" aria-label="计数符号 {cnt}">{"".join(elems)}</svg>'
    )


_CHART_PALETTE = [
    "#0d9488", "#3b82f6", "#f59e0b", "#ec4899",
    "#8b5cf6", "#10b981", "#ef4444", "#06b6d4",
]


def _parse_chart_items(items):
    """Normalize dict / list-of-tuples / list-of-dicts into [(label, float_val, opt_color), ...]."""
    if not items:
        return []
    out = []
    if isinstance(items, dict):
        for k, v in items.items():
            out.append((str(k), max(0.0, float(v)), None))
    else:
        for item in items:
            if isinstance(item, dict):
                lbl = str(item.get("label", item.get("name", "")))
                val = max(0.0, float(item.get("value", item.get("count", 0))))
                col = item.get("color")
                out.append((lbl, val, col))
            elif isinstance(item, (list, tuple)) and len(item) >= 2:
                lbl = str(item[0])
                val = max(0.0, float(item[1]))
                col = item[2] if len(item) > 2 else None
                out.append((lbl, val, col))
    return out


def svg_bar_chart(
    items,
    orientation="v",
    title="",
    y_label="",
    x_label="",
    max_val=None,
    step=None,
    show_values=False,
    colors=None,
    width=440,
    height=None,
):
    """Draw a vertical ('v') or horizontal ('h') bar chart with clean CJK-friendly labels."""
    parsed = _parse_chart_items(items)
    width = max(260, int(width))
    orient = str(orientation or "v").strip().lower()
    is_h = orient in ("h", "horizontal")
    pal = list(colors) if colors else _CHART_PALETTE

    data_max = max((v for _, v, _ in parsed), default=0.0)
    if step is None or float(step) <= 0:
        step_v = float(_auto_step(max(data_max, float(max_val) if max_val else 5.0), target_ticks=6))
    else:
        step_v = float(step)
    if max_val is None or float(max_val) <= 0:
        max_v = max(step_v, math.ceil(max(data_max, 1.0) / step_v) * step_v)
    else:
        max_v = max(float(max_val), step_v)

    ticks = []
    k = 0
    while k * step_v <= max_v + 1e-9 and k <= 25:
        ticks.append(k * step_v)
        k += 1

    elems = []

    if not is_h:
        h = int(height) if height else (246 if title else 224)
        pad_l = 48
        pad_r = 22
        pad_t = 44 if (title and y_label) else (32 if (title or y_label) else 18)
        pad_b = 46 if x_label else 32
        plot_w = width - pad_l - pad_r
        plot_h = max(60, h - pad_t - pad_b)
        y_base = pad_t + plot_h

        elems.append(f'<rect x="1" y="1" width="{width - 2}" height="{h - 2}" rx="12" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>')
        if title:
            elems.append(f'<text x="{width / 2.0:.1f}" y="20" font-size="13.5" font-weight="900" fill="#0f172a" text-anchor="middle">{_esc(title)}</text>')
        if y_label:
            elems.append(f'<text x="{pad_l - 4}" y="{pad_t - 8}" font-size="11" font-weight="800" fill="#475569" text-anchor="start">{_esc(y_label)}</text>')
        if x_label:
            elems.append(f'<text x="{pad_l + plot_w / 2.0:.1f}" y="{h - 8}" font-size="11" font-weight="800" fill="#475569" text-anchor="middle">{_esc(x_label)}</text>')

        for tv in ticks:
            ty = y_base - (tv / max_v) * plot_h
            elems.append(f'<line x1="{pad_l}" y1="{ty:.2f}" x2="{width - pad_r}" y2="{ty:.2f}" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="3,3"/>')
            elems.append(f'<text x="{pad_l - 8}" y="{ty + 4:.2f}" font-size="10.5" font-weight="700" fill="#475569" text-anchor="end">{_esc(_fmt_num(tv))}</text>')

        if parsed:
            slot_w = plot_w / len(parsed)
            bar_w = min(46.0, slot_w * 0.56)
            for idx, (lbl, val, col) in enumerate(parsed):
                bar_col = _esc(col or pal[idx % len(pal)])
                cx = pad_l + (idx + 0.5) * slot_w
                bh = max(0.0, min(plot_h, (val / max_v) * plot_h))
                by = y_base - bh
                if bh > 0:
                    elems.append(
                        f'<rect x="{cx - bar_w / 2.0:.2f}" y="{by:.2f}" width="{bar_w:.2f}" height="{bh:.2f}" '
                        f'rx="3" fill="{bar_col}" fill-opacity="0.88"/>'
                    )
                if show_values:
                    elems.append(
                        f'<text x="{cx:.2f}" y="{max(pad_t + 10, by - 5):.2f}" font-size="10.5" font-weight="800" '
                        f'fill="#0f172a" text-anchor="middle">{_esc(_fmt_num(val))}</text>'
                    )
                elems.append(
                    f'<text x="{cx:.2f}" y="{y_base + 17}" font-size="11" font-weight="800" '
                    f'fill="#0f172a" text-anchor="middle">{_esc(lbl)}</text>'
                )

        # Axes on top
        elems.append(f'<line x1="{pad_l}" y1="{pad_t}" x2="{pad_l}" y2="{y_base}" stroke="#334155" stroke-width="2"/>')
        elems.append(f'<line x1="{pad_l}" y1="{y_base}" x2="{width - pad_r}" y2="{y_base}" stroke="#334155" stroke-width="2"/>')
    else:
        row_h = 34
        max_lbl_chars = max((len(lbl) for lbl, _, _ in parsed), default=3)
        pad_l = max(68, min(116, max_lbl_chars * 13 + 18))
        pad_r = 32
        pad_t = 36 if title else (26 if y_label else 18)
        pad_b = 44 if x_label else 32
        h = int(height) if height else max(160, pad_t + pad_b + max(1, len(parsed)) * row_h + 10)
        plot_w = max(80, width - pad_l - pad_r)
        plot_h = max(40, h - pad_t - pad_b)
        y_base = pad_t + plot_h

        elems.append(f'<rect x="1" y="1" width="{width - 2}" height="{h - 2}" rx="12" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>')
        if title:
            elems.append(f'<text x="{width / 2.0:.1f}" y="22" font-size="13.5" font-weight="900" fill="#0f172a" text-anchor="middle">{_esc(title)}</text>')
        if y_label:
            elems.append(f'<text x="{pad_l - 8}" y="{pad_t - 6}" font-size="10.5" font-weight="800" fill="#475569" text-anchor="end">{_esc(y_label)}</text>')
        if x_label:
            elems.append(f'<text x="{pad_l + plot_w / 2.0:.1f}" y="{h - 8}" font-size="11" font-weight="800" fill="#475569" text-anchor="middle">{_esc(x_label)}</text>')

        for tv in ticks:
            tx = pad_l + (tv / max_v) * plot_w
            elems.append(f'<line x1="{tx:.2f}" y1="{pad_t}" x2="{tx:.2f}" y2="{y_base}" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="3,3"/>')
            elems.append(f'<text x="{tx:.2f}" y="{y_base + 16}" font-size="10.5" font-weight="700" fill="#475569" text-anchor="middle">{_esc(_fmt_num(tv))}</text>')

        if parsed:
            slot_h = plot_h / len(parsed)
            bar_h = min(22.0, slot_h * 0.62)
            for idx, (lbl, val, col) in enumerate(parsed):
                bar_col = _esc(col or pal[idx % len(pal)])
                cy = pad_t + (idx + 0.5) * slot_h
                bw = max(0.0, min(plot_w, (val / max_v) * plot_w))
                if bw > 0:
                    elems.append(
                        f'<rect x="{pad_l}" y="{cy - bar_h / 2.0:.2f}" width="{bw:.2f}" height="{bar_h:.2f}" '
                        f'rx="3" fill="{bar_col}" fill-opacity="0.88"/>'
                    )
                elems.append(
                    f'<text x="{pad_l - 8}" y="{cy + 4:.2f}" font-size="11" font-weight="800" '
                    f'fill="#0f172a" text-anchor="end">{_esc(lbl)}</text>'
                )
                if show_values:
                    elems.append(
                        f'<text x="{pad_l + bw + 5:.2f}" y="{cy + 4:.2f}" font-size="10.5" font-weight="800" '
                        f'fill="#0f172a" text-anchor="start">{_esc(_fmt_num(val))}</text>'
                    )

        elems.append(f'<line x1="{pad_l}" y1="{pad_t}" x2="{pad_l}" y2="{y_base}" stroke="#334155" stroke-width="2"/>')
        elems.append(f'<line x1="{pad_l}" y1="{y_base}" x2="{width - pad_r}" y2="{y_base}" stroke="#334155" stroke-width="2"/>')

    return f'<svg {_SVG_NS} viewBox="0 0 {width} {h}" class="wb-svg" aria-label="条形统计图">{"".join(elems)}</svg>'


def svg_pictograph(
    items,
    icon="⭐",
    scale=1,
    title="",
    key_label="",
    width=440,
    icon_size=22,
):
    """
    Draw a pictograph supporting exact fractional/half icons via unique <clipPath> IDs.
    Supports BOTH value=11, scale=2 (5.5 icons) AND value=5.5, scale=1 (5.5 icons).
    """
    parsed = _parse_chart_items(items)
    width = max(260, int(width))
    scale_f = float(scale) if (scale is not None and float(scale) > 0) else 1.0
    esc_icon = _esc(icon)

    max_lbl_chars = max((len(lbl) for lbl, _, _ in parsed), default=3)
    label_w = max(84, min(124, max_lbl_chars * 13 + 22))
    track_w = max(120, width - label_w - 20)
    max_slots = max((math.ceil(v / scale_f - 1e-9) for _, v, _ in parsed), default=1)
    max_slots = max(1, max_slots)

    cell_w = min(float(icon_size) + 6.0, track_w / max_slots)
    fs = min(float(icon_size), max(12.0, cell_w - 3.0))

    title_h = 32 if title else 0
    row_h = max(34, int(fs + 16))
    n_rows = max(1, len(parsed))
    footer_h = 30
    h = title_h + n_rows * row_h + footer_h + 4

    defs = []
    elems = [
        f'<rect x="1" y="1" width="{width - 2}" height="{h - 2}" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6"/>'
    ]

    if title:
        elems.append(f'<rect x="2" y="2" width="{width - 4}" height="{title_h}" rx="10" fill="#f1f5f9"/>')
        elems.append(
            f'<text x="{width / 2.0:.1f}" y="22" font-size="13.5" font-weight="900" '
            f'fill="#0f172a" text-anchor="middle">{_esc(title)}</text>'
        )

    body_top = title_h + 2
    # Vertical divider between labels and icon track
    elems.append(
        f'<line x1="{label_w}" y1="{body_top}" x2="{label_w}" y2="{body_top + n_rows * row_h}" '
        f'stroke="#cbd5e1" stroke-width="1.4"/>'
    )

    for idx, (lbl, val, _) in enumerate(parsed):
        ry = body_top + idx * row_h
        if idx > 0:
            elems.append(f'<line x1="2" y1="{ry}" x2="{width - 2}" y2="{ry}" stroke="#e2e8f0" stroke-width="1.2"/>')
        elems.append(
            f'<text x="{label_w - 10}" y="{ry + row_h / 2.0 + 4.5:.1f}" font-size="12" font-weight="800" '
            f'fill="#0f172a" text-anchor="end">{_esc(lbl)}</text>'
        )

        num_icons = max(0.0, float(val) / scale_f)
        full_cnt = int(math.floor(num_icons + 1e-9))
        frac = num_icons - full_cnt
        if frac < 0.05:
            frac = 0.0

        iy = ry + row_h / 2.0 + fs * 0.36
        for j in range(full_cnt):
            ix = label_w + 12 + (j + 0.5) * cell_w
            elems.append(
                f'<text x="{ix:.1f}" y="{iy:.1f}" font-size="{fs:.1f}" text-anchor="middle">{esc_icon}</text>'
            )

        if frac > 0.0:
            ix = label_w + 12 + (full_cnt + 0.5) * cell_w
            cid = _uid("picto-clip")
            box_x = ix - cell_w / 2.0
            box_y = iy - fs * 0.92
            clip_w = cell_w * frac
            defs.append(
                f'<clipPath id="{cid}">'
                f'<rect x="{box_x:.2f}" y="{box_y:.2f}" width="{clip_w:.2f}" height="{fs * 1.35:.2f}"/>'
                f'</clipPath>'
            )
            elems.append(
                f'<g clip-path="url(#{cid})">'
                f'<text x="{ix:.1f}" y="{iy:.1f}" font-size="{fs:.1f}" text-anchor="middle">{esc_icon}</text>'
                f'</g>'
            )

    footer_y = body_top + n_rows * row_h
    elems.append(f'<line x1="2" y1="{footer_y}" x2="{width - 2}" y2="{footer_y}" stroke="#cbd5e1" stroke-width="1.4"/>')
    if key_label:
        kl = str(key_label)
        if str(icon) in kl:
            legend_txt = _esc(kl)
        elif any(k in kl.lower() for k in ("代表", "=", "represents", "mewakili")):
            legend_txt = f"{esc_icon} {_esc(kl)}"
        else:
            legend_txt = f"{esc_icon} = {_esc(kl)}"
    else:
        legend_txt = f"图例：每个 {esc_icon} 代表 {_esc(_fmt_num(scale_f))}"

    elems.append(
        f'<text x="{width / 2.0:.1f}" y="{footer_y + 20}" font-size="11.5" font-weight="800" '
        f'fill="#475569" text-anchor="middle">{legend_txt}</text>'
    )

    defs_str = f'<defs>{"".join(defs)}</defs>' if defs else ""
    return f'<svg {_SVG_NS} viewBox="0 0 {width} {h}" class="wb-svg" aria-label="象形统计图">{defs_str}{"".join(elems)}</svg>'
