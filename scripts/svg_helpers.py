# -*- coding: utf-8 -*-
"""Reusable crisp inline SVG generators for Primary Math workbooks (S2-S6)."""


def svg_abacus(h, t, o, cols=3, arrow_col=None, caption=""):
    """
    Draw a Malaysian SJKC soroban/abacus showing 3-digit number (h, t, o).
    cols=3 shows 百位/十位/个位; cols=6 shows 6 rods with rightmost 3 active.
    arrow_col: 'h', 't', or 'o' to draw a downward indicator arrow over that rod.
    """
    digits = [0] * (cols - 3) + [h, t, o]
    rod_w = 34
    pad_x = 26
    w = pad_x * 2 + rod_w * (cols - 1)
    top_y = 26 if arrow_col else 14
    beam_y = top_y + 34
    bot_y = beam_y + 82
    h_svg = bot_y + (22 if caption else 14)

    arrow_idx = None
    if arrow_col == "h":
        arrow_idx = cols - 3
    elif arrow_col == "t":
        arrow_idx = cols - 2
    elif arrow_col == "o":
        arrow_idx = cols - 1

    elems = [
        f'<rect x="6" y="{top_y}" width="{w-12}" height="{bot_y-top_y}" rx="8" fill="#fdfbf7" stroke="#334155" stroke-width="2.5"/>',
        f'<rect x="8" y="{beam_y-3}" width="{w-16}" height="6" fill="#334155"/>',
    ]

    place_labels = {cols - 3: "百位", cols - 2: "十位", cols - 1: "个位"}
    for i, val in enumerate(digits):
        cx = pad_x + i * rod_w
        elems.append(f'<line x1="{cx}" y1="{top_y+2}" x2="{cx}" y2="{bot_y-2}" stroke="#94a3b8" stroke-width="2"/>')
        if cols == 3 and i in place_labels:
            elems.append(f'<text x="{cx}" y="{top_y-4}" font-size="11" font-weight="800" fill="#475569" text-anchor="middle">{place_labels[i]}</text>')
        if arrow_idx == i:
            elems.append(f'<path d="M{cx},4 L{cx},{top_y-4} M{cx-5},{top_y-9} L{cx},{top_y-3} L{cx+5},{top_y-9}" stroke="#dc2626" stroke-width="2.4" fill="none" stroke-linecap="round"/>')

        upper_on = val >= 5
        lower_cnt = val % 5
        # Upper bead (value 5)
        uy = beam_y - 10 if upper_on else top_y + 11
        ufill = "#0f172a" if upper_on else "#ffffff"
        elems.append(f'<ellipse cx="{cx}" cy="{uy}" rx="10" ry="6.5" fill="{ufill}" stroke="#0f172a" stroke-width="1.6"/>')

        # 4 lower beads (value 1 each)
        for b in range(4):
            if b < lower_cnt:
                ly = beam_y + 11 + b * 14
                lfill = "#0f172a"
            else:
                ly = bot_y - 10 - (3 - b) * 14
                lfill = "#ffffff"
            elems.append(f'<ellipse cx="{cx}" cy="{ly}" rx="10" ry="6.5" fill="{lfill}" stroke="#0f172a" stroke-width="1.6"/>')

    if caption:
        elems.append(f'<text x="{w/2}" y="{h_svg-4}" font-size="12" font-weight="700" fill="#475569" text-anchor="middle">{caption}</text>')
    return f'<svg viewBox="0 0 {w} {h_svg}" class="wb-svg wb-svg-sm" style="max-width:{min(w+40,290)}px;" aria-label="算珠盘">{"".join(elems)}</svg>'


def svg_blocks(h, t, o):
    """Draw Base-10 blocks: h x 100-squares, t x 10-rods, o x 1-cubes."""
    elems = []
    x = 10
    # 100-squares (max 4 per row if h > 4)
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
            elems.append(f'<line x1="{gx:.1f}" y1="{by}" x2="{gx:.1f}" y2="{by+sq}" stroke="#7dd3fc" stroke-width="0.7"/>')
            elems.append(f'<line x1="{bx}" y1="{gy:.1f}" x2="{bx+sq}" y2="{gy:.1f}" stroke="#7dd3fc" stroke-width="0.7"/>')
        elems.append(f'<text x="{bx+sq/2}" y="{by+sq/2+5}" font-size="13" font-weight="900" fill="#0c4a6e" text-anchor="middle">100</text>')

    rows_h = (h + 3) // 4 if h else 1
    x = 10 + (min(h, 4) * (sq + 10)) if h else 10
    if h > 4:
        x = 10 + 4 * (sq + 10)
    # 10-rods
    for i in range(t):
        rx = x + i * 14
        elems.append(f'<rect x="{rx}" y="10" width="10" height="56" rx="2" fill="#fef3c7" stroke="#b45309" stroke-width="1.4"/>')
        for g in range(1, 10):
            gy = 10 + g * 5.6
            elems.append(f'<line x1="{rx}" y1="{gy:.1f}" x2="{rx+10}" y2="{gy:.1f}" stroke="#fcd34d" stroke-width="0.8"/>')
    if t:
        x += t * 14 + 10
    # 1-cubes (2 columns)
    for i in range(o):
        cx = x + (i // 5) * 15
        cy = 10 + (i % 5) * 12
        elems.append(f'<rect x="{cx}" y="{cy}" width="10" height="10" rx="2" fill="#dcfce7" stroke="#15803d" stroke-width="1.4"/>')
    if o:
        x += ((o + 4) // 5) * 15 + 10

    total_w = max(x + 10, 220)
    total_h = max(rows_h * (sq + 10) + 12, 80)
    return f'<svg viewBox="0 0 {total_w} {total_h}" class="wb-svg" style="max-width:{min(total_w+60,420)}px;" aria-label="百格块图">{"".join(elems)}</svg>'


def svg_beads_jars(hundreds=0, tens=0, ones=0, ten_label="10"):
    """Draw jars of 100, rings/bundles of 10, and single beads."""
    elems = []
    x = 12
    for i in range(hundreds):
        elems.append(f'<rect x="{x}" y="14" width="46" height="56" rx="8" fill="#fffbeb" stroke="#b45309" stroke-width="2"/>')
        elems.append(f'<ellipse cx="{x+23}" cy="14" rx="23" ry="6" fill="#fde68a" stroke="#b45309" stroke-width="1.8"/>')
        elems.append(f'<text x="{x+23}" y="48" font-size="14" font-weight="900" fill="#78350f" text-anchor="middle">100</text>')
        x += 56
    for i in range(tens):
        cx, cy = x + 20, 38
        elems.append(f'<circle cx="{cx}" cy="{cy}" r="18" fill="#eff6ff" stroke="#2563eb" stroke-width="2" stroke-dasharray="5,3"/>')
        elems.append(f'<text x="{cx}" y="{cy+5}" font-size="12" font-weight="900" fill="#1e40af" text-anchor="middle">{ten_label}</text>')
        x += 44
    for i in range(ones):
        cx = x + 8 + (i % 5) * 16
        cy = 28 + (i // 5) * 20
        elems.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="#f43f5e" stroke="#881337" stroke-width="1.4"/>')
    if ones:
        x += min(ones, 5) * 16 + 14
    w = max(x + 10, 220)
    return f'<svg viewBox="0 0 {w} 84" class="wb-svg" style="max-width:{min(w+40,420)}px;" aria-label="珠子数量图">{"".join(elems)}</svg>'


def svg_number_line(ticks, labels, arrows=None, width=420):
    """
    Draw a crisp number line with `ticks` evenly spaced vertical marks.
    labels: dict of {tick_index: text}
    arrows: list of (tick_index, label_text) pointing up to tick.
    """
    pad = 30
    y = 32
    step = (width - pad * 2) / max(1, ticks - 1)
    h = 84 if arrows else 64
    elems = [
        f'<line x1="12" y1="{y}" x2="{width-12}" y2="{y}" stroke="#1e293b" stroke-width="2.2"/>',
        f'<polygon points="10,{y} 18,{y-5} 18,{y+5}" fill="#1e293b"/>',
        f'<polygon points="{width-10},{y} {width-18},{y-5} {width-18},{y+5}" fill="#1e293b"/>',
    ]
    for i in range(ticks):
        tx = pad + i * step
        is_major = i in labels
        t_len = 9 if is_major else 5
        elems.append(f'<line x1="{tx:.1f}" y1="{y-t_len}" x2="{tx:.1f}" y2="{y+t_len}" stroke="#1e293b" stroke-width="{2 if is_major else 1.4}"/>')
        if i in labels:
            elems.append(f'<text x="{tx:.1f}" y="{y+25}" font-size="13" font-weight="800" fill="#0f172a" text-anchor="middle">{labels[i]}</text>')
    if arrows:
        for idx, txt in arrows:
            tx = pad + idx * step
            elems.append(f'<line x1="{tx:.1f}" y1="{y+30}" x2="{tx:.1f}" y2="{y+12}" stroke="#dc2626" stroke-width="2"/>')
            elems.append(f'<polygon points="{tx:.1f},{y+10} {tx-4:.1f},{y+17} {tx+4:.1f},{y+17}" fill="#dc2626"/>')
            elems.append(f'<rect x="{tx-20:.1f}" y="{y+31}" width="40" height="22" rx="6" fill="#fef2f2" stroke="#dc2626" stroke-width="1.6"/>')
            elems.append(f'<text x="{tx:.1f}" y="{y+46}" font-size="12" font-weight="900" fill="#b91c1c" text-anchor="middle">{txt}</text>')
    return f'<svg viewBox="0 0 {width} {h}" class="wb-svg" aria-label="数目线">{"".join(elems)}</svg>'


def svg_groups(num_groups, per_group, emoji="🍎", label_each=None):
    """Draw grouped items for counting/multiplication/division visuals."""
    boxes = []
    for g in range(num_groups):
        if label_each:
            inner = f"<span style='font-weight:900;font-size:0.95rem;color:#0f766e;'>{label_each}</span>"
        else:
            inner = "".join(emoji for _ in range(per_group))
        boxes.append(f"<span style='display:inline-flex;align-items:center;justify-content:center;padding:5px 8px;border:1.5px dashed #94a3b8;border-radius:10px;background:#fff;font-size:1.02rem;line-height:1.2;'>{inner}</span>")
    return f"<div style='display:flex;flex-wrap:wrap;gap:6px;margin:8px 0;'>{''.join(boxes)}</div>"
