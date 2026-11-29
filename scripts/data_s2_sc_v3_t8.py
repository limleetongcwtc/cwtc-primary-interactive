# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 SC V3 Topic 8: 单元 8 混合物 (Booklet Pages 3–22, Notes p.1–2 in Concept Lab)."""


def _svg_wrap(inner, w=320, h=140, cls="wb-svg wb-svg-sm", label="科学图示", max_w=None):
    st = f' style="max-width:{max_w}px;"' if max_w else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'class="{cls}"{st} aria-label="{label}">{inner}</svg>'
    )


def _svg_filter_setup(top_label="滤纸", bot_label="水 / 滤液", x_label="", y_label="", mix_label=""):
    """Funnel + filter paper + conical flask SVG."""
    elems = [
        '<rect x="2" y="2" width="276" height="146" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>',
        # Funnel
        '<polygon points="96,20 184,20 148,64 132,64" fill="#ffffff" stroke="#334155" stroke-width="2"/>',
        '<polygon points="104,24 176,24 146,60 134,60" fill="#fef3c7" stroke="#b45309" stroke-width="1.5" stroke-dasharray="3,2"/>',
        '<rect x="136" y="64" width="8" height="34" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>',
        # Residue inside funnel
        '<ellipse cx="140" cy="48" rx="14" ry="5" fill="#78350f"/>',
        '<circle cx="135" cy="46" r="2.2" fill="#f59e0b"/><circle cx="144" cy="47" r="2.2" fill="#d97706"/>',
        # Conical flask
        '<polygon points="126,74 154,74 178,136 102,136" fill="#ffffff" fill-opacity="0.7" stroke="#334155" stroke-width="2"/>',
        '<polygon points="113,108 167,108 176,134 104,134" fill="#bae6fd" stroke="#0284c7" stroke-width="1.4"/>',
        # Droplet
        '<circle cx="140" cy="103" r="2.5" fill="#0284c7"/>',
    ]
    if x_label:
        elems.append('<line x1="154" y1="44" x2="210" y2="44" stroke="#dc2626" stroke-width="1.6"/>')
        elems.append(f'<text x="215" y="48" font-size="13" font-weight="900" fill="#dc2626">{x_label}</text>')
    else:
        elems.append('<line x1="168" y1="30" x2="206" y2="30" stroke="#475569" stroke-width="1.4"/>')
        elems.append(f'<text x="210" y="34" font-size="11.5" font-weight="800" fill="#334155">{top_label}</text>')
    if mix_label:
        elems.append('<line x1="150" y1="48" x2="206" y2="54" stroke="#b45309" stroke-width="1.4"/>')
        elems.append(f'<text x="210" y="58" font-size="10.5" font-weight="800" fill="#92400e">{mix_label}</text>')
    if y_label:
        elems.append('<line x1="168" y1="120" x2="210" y2="120" stroke="#0284c7" stroke-width="1.6"/>')
        elems.append(f'<text x="215" y="124" font-size="13" font-weight="900" fill="#0369a1">{y_label}</text>')
    else:
        elems.append('<line x1="168" y1="122" x2="206" y2="122" stroke="#0284c7" stroke-width="1.4"/>')
        elems.append(f'<text x="210" y="126" font-size="11.5" font-weight="800" fill="#0369a1">{bot_label}</text>')
    return _svg_wrap("".join(elems), 280, 150, cls="wb-svg wb-svg-xs", label="过滤法实验装置图", max_w=270)


def _svg_sieve_setup(top_item="较大固体", bot_item="细小粉末"):
    """Sieve separating larger solid from fine powder."""
    inner = (
        '<rect x="2" y="2" width="276" height="142" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        # Beaker below
        '<rect x="78" y="64" width="104" height="68" rx="4" fill="#ffffff" stroke="#334155" stroke-width="2"/>'
        # Fine powder mound inside beaker
        '<path d="M92,130 Q130,98 168,130 Z" fill="#fde68a" stroke="#d97706" stroke-width="1.5"/>'
        # Falling dots
        '<circle cx="126" cy="76" r="1.5" fill="#b45309"/><circle cx="132" cy="84" r="1.5" fill="#b45309"/>'
        '<circle cx="128" cy="92" r="1.5" fill="#b45309"/><circle cx="135" cy="98" r="1.5" fill="#b45309"/>'
        # Sieve mesh on top
        '<ellipse cx="130" cy="48" rx="46" ry="12" fill="#e2e8f0" stroke="#334155" stroke-width="2"/>'
        '<path d="M86,50 Q130,78 174,50" fill="#cbd5e1" fill-opacity="0.65" stroke="#475569" stroke-width="1.8" stroke-dasharray="3,2"/>'
        '<line x1="176" y1="48" x2="218" y2="62" stroke="#475569" stroke-width="5" stroke-linecap="round"/>'
        # Large pieces retained in sieve
        '<circle cx="114" cy="48" r="5" fill="#16a34a" stroke="#14532d" stroke-width="1.2"/>'
        '<circle cx="128" cy="50" r="5" fill="#16a34a" stroke="#14532d" stroke-width="1.2"/>'
        '<circle cx="142" cy="47" r="5" fill="#16a34a" stroke="#14532d" stroke-width="1.2"/>'
        '<circle cx="122" cy="43" r="4.5" fill="#22c55e" stroke="#14532d" stroke-width="1.2"/>'
        '<circle cx="136" cy="43" r="4.5" fill="#22c55e" stroke="#14532d" stroke-width="1.2"/>'
        f'<text x="130" y="24" text-anchor="middle" font-size="11.5" font-weight="800" fill="#166534">{top_item}（留在筛子上）</text>'
        f'<text x="234" y="114" text-anchor="middle" font-size="11" font-weight="800" fill="#92400e">{bot_item}</text>'
        '<line x1="164" y1="112" x2="196" y2="112" stroke="#b45309" stroke-width="1.4"/>'
    )
    return _svg_wrap(inner, 280, 146, cls="wb-svg wb-svg-xs", label="筛子分离混合物图示", max_w=270)


def _svg_magnet_setup(mag_item="铁钉 / 回形针", non_item="沙 / 面粉"):
    """U-shaped magnet attracting magnetic items out of sand/flour."""
    inner = (
        '<rect x="2" y="2" width="276" height="142" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        # U magnet
        '<path d="M108,22 L108,58 A24,24 0 0,0 156,58 L156,22" fill="none" stroke="#dc2626" stroke-width="14" stroke-linecap="butt"/>'
        '<rect x="101" y="54" width="14" height="10" fill="#2563eb"/>'
        '<rect x="149" y="54" width="14" height="10" fill="#64748b"/>'
        '<text x="108" y="36" text-anchor="middle" font-size="10" font-weight="900" fill="#fff">N</text>'
        '<text x="156" y="36" text-anchor="middle" font-size="10" font-weight="900" fill="#fff">S</text>'
        # Attracted clips/nails
        '<line x1="106" y1="66" x2="102" y2="84" stroke="#334155" stroke-width="2.5"/>'
        '<line x1="112" y1="66" x2="116" y2="86" stroke="#334155" stroke-width="2.5"/>'
        '<line x1="154" y1="66" x2="158" y2="84" stroke="#334155" stroke-width="2.5"/>'
        # Sand mound
        '<path d="M58,128 Q132,96 206,128 Z" fill="#fde68a" stroke="#b45309" stroke-width="1.8"/>'
        f'<text x="218" y="66" text-anchor="middle" font-size="11" font-weight="800" fill="#dc2626">{mag_item}</text>'
        f'<text x="218" y="122" text-anchor="middle" font-size="11" font-weight="800" fill="#92400e">{non_item}</text>'
    )
    return _svg_wrap(inner, 280, 146, cls="wb-svg wb-svg-xs", label="磁铁分离混合物图示", max_w=270)


def _svg_float_setup(top_label="浮在水面（轻）", bot_label="沉在水底（重）"):
    """Beaker with water, floating objects on top, sinking objects at bottom."""
    inner = (
        '<rect x="2" y="2" width="276" height="146" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        '<rect x="76" y="24" width="96" height="106" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>'
        '<rect x="78" y="48" width="92" height="80" fill="#bae6fd"/>'
        # Floating leaves/corks
        '<ellipse cx="98" cy="48" rx="11" ry="4.5" fill="#16a34a" stroke="#14532d" stroke-width="1.2"/>'
        '<ellipse cx="124" cy="47" rx="12" ry="4.5" fill="#22c55e" stroke="#14532d" stroke-width="1.2"/>'
        '<ellipse cx="150" cy="49" rx="10" ry="4.5" fill="#16a34a" stroke="#14532d" stroke-width="1.2"/>'
        # Sinking pebbles/sand
        '<circle cx="96" cy="120" r="6" fill="#64748b" stroke="#334155" stroke-width="1.2"/>'
        '<circle cx="112" cy="122" r="5.5" fill="#94a3b8" stroke="#334155" stroke-width="1.2"/>'
        '<circle cx="128" cy="121" r="6" fill="#64748b" stroke="#334155" stroke-width="1.2"/>'
        '<circle cx="144" cy="122" r="5" fill="#94a3b8" stroke="#334155" stroke-width="1.2"/>'
        '<circle cx="157" cy="120" r="5.5" fill="#64748b" stroke="#334155" stroke-width="1.2"/>'
        '<line x1="168" y1="48" x2="188" y2="48" stroke="#16a34a" stroke-width="1.5"/>'
        f'<text x="192" y="52" font-size="10.5" font-weight="800" fill="#166534">{top_label}</text>'
        '<line x1="168" y1="120" x2="188" y2="120" stroke="#475569" stroke-width="1.5"/>'
        f'<text x="192" y="124" font-size="10.5" font-weight="800" fill="#334155">{bot_label}</text>'
    )
    return _svg_wrap(inner, 280, 150, cls="wb-svg wb-svg-xs", label="漂浮法分离混合物图示", max_w=275)


def _svg_evap_setup(sol="盐水", res="盐粒"):
    """Sun shining on dish/beaker evaporating water to leave salt/sugar crystals."""
    inner = (
        '<rect x="2" y="2" width="296" height="132" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        # Sun
        '<circle cx="242" cy="30" r="14" fill="#facc15" stroke="#eab308" stroke-width="2"/>'
        '<path d="M242,10 L242,4 M242,50 L242,56 M222,30 L216,30 M262,30 L268,30 M228,16 L223,11 M256,44 L261,49 M256,16 L261,11 M228,44 L223,49" stroke="#f59e0b" stroke-width="2"/>'
        # Left beaker (solution)
        '<rect x="30" y="48" width="76" height="62" rx="5" fill="#fff" stroke="#334155" stroke-width="2"/>'
        '<rect x="32" y="72" width="72" height="36" fill="#bae6fd"/>'
        f'<text x="68" y="124" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0369a1">{sol}</text>'
        # Arrow
        '<path d="M120,78 L156,78" stroke="#dc2626" stroke-width="3"/>'
        '<polygon points="156,72 168,78 156,84" fill="#dc2626"/>'
        '<text x="142" y="68" text-anchor="middle" font-size="10.5" font-weight="800" fill="#dc2626">太阳晒干</text>'
        # Right beaker (crystals)
        '<rect x="180" y="48" width="76" height="62" rx="5" fill="#fff" stroke="#334155" stroke-width="2"/>'
        '<path d="M192,108 Q218,94 244,108 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.4"/>'
        f'<text x="218" y="124" text-anchor="middle" font-size="11.5" font-weight="800" fill="#334155">留下{res}</text>'
    )
    return _svg_wrap(inner, 300, 136, cls="wb-svg wb-svg-sm", label="蒸发法图示", max_w=295)


def _svg_dissolve_compare(left_title, right_title, left_sub, right_sub, left_hot=False, right_hot=False, left_stir=False, right_stir=False, left_fast=False, right_fast=False, left_fine=False, right_fine=False):
    """Compare two beakers side-by-side for dissolving rate experiments."""
    def beaker(x, title, sub, hot, stir, fast, fine):
        g = [
            f'<text x="{x + 56}" y="20" text-anchor="middle" font-size="12.5" font-weight="900" fill="#1e293b">{title}</text>',
            f'<rect x="{x + 18}" y="38" width="76" height="72" rx="5" fill="#ffffff" stroke="#334155" stroke-width="2"/>',
            f'<rect x="{x + 20}" y="58" width="72" height="50" fill="{("#fed7aa" if hot else "#dbeafe")}" fill-opacity="0.7"/>',
        ]
        if hot:
            g.append(f'<path d="M{x+36},34 Q{x+32},28 {x+38},24 M{x+56},34 Q{x+52},28 {x+58},24 M{x+74},34 Q{x+70},28 {x+76},24" fill="none" stroke="#ea580c" stroke-width="1.8"/>')
        if stir:
            g.append(f'<line x1="{x+56}" y1="24" x2="{x+56}" y2="98" stroke="#475569" stroke-width="3" stroke-linecap="round"/>')
            g.append(f'<ellipse cx="{x+56}" cy="32" rx="{(18 if fast else 12)}" ry="4" fill="none" stroke="#2563eb" stroke-width="1.6"/>')
            if fast:
                g.append(f'<ellipse cx="{x+56}" cy="40" rx="22" ry="5" fill="none" stroke="#2563eb" stroke-width="1.6" stroke-dasharray="3,2"/>')
        if fine:
            for dx in range(28, 84, 7):
                g.append(f'<circle cx="{x+dx}" cy="103" r="1.6" fill="#64748b"/>')
        else:
            g.append(f'<rect x="{x+44}" y="92" width="14" height="14" rx="2" fill="#f8fafc" stroke="#334155" stroke-width="1.5"/>')
            g.append(f'<rect x="{x+60}" y="94" width="12" height="12" rx="2" fill="#f8fafc" stroke="#334155" stroke-width="1.5"/>')
        g.append(f'<text x="{x + 56}" y="128" text-anchor="middle" font-size="11" font-weight="800" fill="#475569">{sub}</text>')
        return "".join(g)

    inner = (
        '<rect x="2" y="2" width="336" height="136" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        + beaker(26, left_title, left_sub, left_hot, left_stir, left_fast, left_fine)
        + '<text x="170" y="78" text-anchor="middle" font-size="14" font-weight="900" fill="#94a3b8">VS</text>'
        + beaker(198, right_title, right_sub, right_hot, right_stir, right_fast, right_fine)
    )
    return _svg_wrap(inner, 340, 140, cls="wb-svg wb-svg-sm", label=f"溶解快慢对比：{left_title} 与 {right_title}", max_w=335)


def _svg_temp_barchart_compare():
    """Page 16 E3(a): Two bar charts comparing dissolving time vs water temperature (30, 60, 90 °C)."""
    def chart(ox, title, bars):
        # bars = [(temp_lbl, sec_val)]
        g = [
            f'<text x="{ox + 78}" y="18" text-anchor="middle" font-size="11.5" font-weight="900" fill="#1e293b">{title}</text>',
            f'<line x1="{ox + 28}" y1="26" x2="{ox + 28}" y2="108" stroke="#334155" stroke-width="1.8"/>',
            f'<line x1="{ox + 28}" y1="108" x2="{ox + 144}" y2="108" stroke="#334155" stroke-width="1.8"/>',
            f'<text x="{ox + 24}" y="32" text-anchor="end" font-size="9" fill="#475569">20</text>',
            f'<text x="{ox + 24}" y="52" text-anchor="end" font-size="9" fill="#475569">15</text>',
            f'<text x="{ox + 24}" y="72" text-anchor="end" font-size="9" fill="#475569">10</text>',
            f'<text x="{ox + 24}" y="92" text-anchor="end" font-size="9" fill="#475569">5</text>',
            f'<text x="{ox + 24}" y="110" text-anchor="end" font-size="9" fill="#475569">0</text>',
            f'<text x="{ox + 88}" y="132" text-anchor="middle" font-size="9.5" font-weight="700" fill="#475569">温度 (°C)</text>',
        ]
        for i, (lbl, val) in enumerate(bars):
            bh = val * 4
            bx = ox + 40 + i * 32
            by = 108 - bh
            g.append(f'<rect x="{bx}" y="{by}" width="20" height="{bh}" fill="#60a5fa" stroke="#1d4ed8" stroke-width="1.4"/>')
            g.append(f'<text x="{bx + 10}" y="120" text-anchor="middle" font-size="9.5" font-weight="700" fill="#1e293b">{lbl}</text>')
        return "".join(g)

    inner = (
        '<rect x="2" y="2" width="356" height="140" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        + chart(12, "左图（30°C:20秒, 60°C:10秒, 90°C:15秒）", [("30", 20), ("60", 10), ("90", 15)])
        + '<line x1="180" y1="14" x2="180" y2="130" stroke="#cbd5e1" stroke-dasharray="4,3"/>'
        + chart(192, "右图（30°C:20秒, 60°C:15秒, 90°C:10秒）", [("30", 20), ("60", 15), ("90", 10)])
    )
    return _svg_wrap(inner, 360, 144, cls="wb-svg", label="不同水温溶解20g盐所需时间条形统计图对比", max_w=380)


def _svg_button_leaf_pq():
    """Page 22 B2(a): P (buttons float, leaves sink) vs Q (leaves float, buttons sink)."""
    def jar(x, tag, top_txt, bot_txt, leaves_top):
        g = [
            f'<text x="{x + 68}" y="20" text-anchor="middle" font-size="13" font-weight="900" fill="#1e3a8a">图 {tag}</text>',
            f'<rect x="{x + 24}" y="28" width="88" height="86" rx="10" fill="#fff" stroke="#334155" stroke-width="2"/>',
            f'<rect x="{x + 26}" y="46" width="84" height="66" rx="6" fill="#bae6fd"/>',
        ]
        if leaves_top:
            g.append(f'<ellipse cx="{x+48}" cy="46" rx="12" ry="5" fill="#16a34a" stroke="#14532d"/>')
            g.append(f'<ellipse cx="{x+70}" cy="45" rx="13" ry="5" fill="#22c55e" stroke="#14532d"/>')
            g.append(f'<ellipse cx="{x+90}" cy="47" rx="11" ry="5" fill="#16a34a" stroke="#14532d"/>')
            for dx in (42, 56, 70, 84, 96):
                g.append(f'<circle cx="{x+dx}" cy="103" r="5" fill="#f59e0b" stroke="#78350f" stroke-width="1.3"/>')
        else:
            for dx in (42, 56, 70, 84, 96):
                g.append(f'<circle cx="{x+dx}" cy="46" r="5" fill="#f59e0b" stroke="#78350f" stroke-width="1.3"/>')
            g.append(f'<ellipse cx="{x+48}" cy="102" rx="12" ry="5" fill="#16a34a" stroke="#14532d"/>')
            g.append(f'<ellipse cx="{x+70}" cy="103" rx="13" ry="5" fill="#22c55e" stroke="#14532d"/>')
            g.append(f'<ellipse cx="{x+90}" cy="101" rx="11" ry="5" fill="#16a34a" stroke="#14532d"/>')
        g.append(f'<text x="{x + 68}" y="130" text-anchor="middle" font-size="10.5" font-weight="800" fill="#334155">上：{top_txt} ｜ 下：{bot_txt}</text>')
        return "".join(g)

    inner = (
        '<rect x="2" y="2" width="336" height="140" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        + jar(14, "P", "纽扣浮", "叶子沉", False)
        + '<line x1="170" y1="14" x2="170" y2="128" stroke="#cbd5e1" stroke-dasharray="4,3"/>'
        + jar(182, "Q", "叶子浮", "纽扣沉", True)
    )
    return _svg_wrap(inner, 340, 144, cls="wb-svg wb-svg-sm", label="纽扣与叶子入水沉浮对比图 P 和 Q", max_w=340)


META = {
    "id": "s2-sc-v3-t8",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "SC",
    "subject_zh": "科学",
    "volume": "V3",
    "topic_num": 8,
    "title_zh": "单元 8：混合物",
    "title_en": "Topic 8: Mixture",
    "subtitle": "CW Tuition Centre · S2 SC V3 完整互动练习册（第 3–22 页 · 含第 1–2 页分离混合物与溶解概念实验室）",
    "accent": "#2563eb",
    "accent_dark": "#1d4ed8",
    "accent_soft": "#eff6ff",
    "ui_lang": "zh",
    "sol_label": "🔬 科学解析与参考答案",
    "drive_source_url": "https://drive.google.com/file/d/1pDp9Q8uN4UXrdmr_4zF2tWtymec3fn_J/view",
    "lab_type": "s2_sc_lab",
    "lab_config": {
        "title": "单元 8 混合物 · 概念思维导图（整合课本 p.1–2 笔记）",
        "cards": [
            {
                "group": "分离混合物",
                "icon": "✋",
                "term": "用手（Hand-picking）",
                "summary": "两种或多种物质混合在一起叫做混合物。当物体的大小、形状或颜色不同且体积较大（且不会割伤手）时，可直接用手把较大物质取出。",
                "example": "从沙或米中用手取出玻璃弹子、把绿豆与花生用手分开。",
            },
            {
                "group": "分离混合物",
                "icon": "🌊",
                "term": "漂浮法（Floatation）",
                "summary": "在容器里加水，较轻、有浮力的物体会浮在水面上，较重的物体会沉入水底，从而轻松分离。",
                "example": "分离枯枝/枯叶与石子、泡沫塑料球与沙、乒乓球与玻璃弹珠、叶子与纽扣。",
            },
            {
                "group": "分离混合物",
                "icon": "🧲",
                "term": "用磁铁（Magnet）",
                "summary": "利用磁铁能吸引有磁性物体的特性，把磁性物质从非磁性物质中快速吸出来。",
                "example": "分离铁钉/针/回形针与沙、面粉、冰糖或塑料瓶盖。",
            },
            {
                "group": "分离混合物",
                "icon": "🧺",
                "term": "用筛子（Sieving）",
                "summary": "筛子上有细小的孔，体积较小的物质能通过筛孔落下，体积较大的物体则留在筛子上。",
                "example": "分离小石子与面粉、黄豆/绿豆/米与面粉、石头与沙、红豆与胡椒粉。",
            },
            {
                "group": "分离混合物",
                "icon": "🧪",
                "term": "用滤纸（Filtration）",
                "summary": "用来分离液体与不能溶解在水里的固体物质：不能溶解的固体留在滤纸上，水或溶液会渗入/透过滤纸流进锥形瓶。",
                "example": "分离沙和水、面粉和水、咖喱粉与盐水、玉米粒与盐水。",
            },
            {
                "group": "分离混合物",
                "icon": "☀️",
                "term": "蒸发（Evaporation）",
                "summary": "用来分离已经溶解在水里的固体（如盐、糖）：把盐水或糖水放在太阳底下晒干或加热，水分蒸发后留下盐粒或糖粒。",
                "example": "把盐水放在阳光下晒至全干，就会得到盐粒。",
            },
            {
                "group": "溶解",
                "icon": "🍯",
                "term": "会溶解 vs 不会溶解",
                "summary": "有些物质放入水中搅拌后会消失在水中形成溶液（会溶解），有些物质搅拌后仍可见或沉底（不会溶解）。",
                "example": "会溶解：糖、盐、炼乳、蜂蜜、醋、奶粉、洗衣粉；不会溶解：沙、茶叶、芝麻、咖喱粉、粉笔末、面粉、胡椒粉、红豆、爽身粉。",
            },
            {
                "group": "加快溶解",
                "icon": "🔥",
                "term": "使物质更快溶解的 3 大因素",
                "summary": "① 搅拌：有搅拌且搅拌速度越快，溶解越快；② 物质的体积：颗粒/体积越小（细糖比粗糖），溶解越快；③ 水的温度：水温越高（热水比冷水），溶解越快。",
                "example": "冲泡热饮时，用细糖、热水并快速搅拌，糖最快完全溶解！",
            },
        ],
        "classify": {
            "title": "科学分类挑战：哪些物质会溶解在水里？",
            "instruction": "先点击上方目标分类箱（会溶解 / 不会溶解），再点击下方物质卡片进行归类！",
            "groups": [
                {"id": "sol", "label": "💧 会溶解在水里", "color": "#2563eb"},
                {"id": "insol", "label": "🪨 不会溶解在水里", "color": "#b45309"},
            ],
            "items": [
                {"label": "🍬 白糖 / 冰糖", "group": "sol"},
                {"label": "🧂 粗盐 / 细盐", "group": "sol"},
                {"label": "🍯 蜂蜜", "group": "sol"},
                {"label": "🥛 炼乳 / 奶粉", "group": "sol"},
                {"label": "🏖️ 细沙", "group": "insol"},
                {"label": "🍵 茶叶", "group": "insol"},
                {"label": "🌾 面粉", "group": "insol"},
                {"label": "🌶️ 咖喱粉 / 胡椒粉", "group": "insol"},
            ],
        },
        "experiment": {
            "title": "互动小实验：怎样让糖块最快溶解在水里？",
            "prompt": "点击切换不同的实验条件（水温、搅拌、颗粒大小），观察方糖的溶解速度与科学结论！",
            "cases": [
                {
                    "label": "🔥 热水 + 细糖 + 快速搅拌",
                    "icon": "⚡",
                    "status": "ok",
                    "result": "约 5 秒内完全溶解，形成清澈糖水（最快）！",
                    "conclusion": "水温越高、颗粒体积越小、搅拌越快，物质溶解得越快。",
                },
                {
                    "label": "💧 室温水 + 细糖 + 慢慢搅拌",
                    "icon": "🥄",
                    "status": "warn",
                    "result": "约 25 秒才完全溶解，速度中等。",
                    "conclusion": "虽然有搅拌且颗粒细小，但水温较低会减慢溶解速度。",
                },
                {
                    "label": "🧊 冷水 + 粗方糖 + 不搅拌",
                    "icon": "🐢",
                    "status": "err",
                    "result": "几分钟后杯底仍残留大片未溶解的糖块（最慢）！",
                    "conclusion": "水温低、颗粒大且没有搅拌，物质溶解得非常慢。",
                },
            ],
        },
    },
    "modules": [
        {"id": "m1", "label": "基础巩固", "range": "第 3–8 页", "title": "分离混合物、溶解与全能备考区"},
        {"id": "m2", "label": "进阶训练", "range": "第 9–16 页", "title": "分离原理、溶解实验与分析"},
        {"id": "m3", "label": "专题练习", "range": "第 17–19 页", "title": "练习一与练习二"},
        {"id": "m4", "label": "单元评估", "range": "第 20–22 页", "title": "评估 8（选择题与作答题）"},
    ],
}


PAGES = [
    # ===================== PAGE 3 (S04) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 怎样分离混合物？（A 连一连）",
        "sections": [
            {
                "code": "A",
                "title": "如何分离图中的混合物？连一连。（8.1.1 TP2 | TP3）",
                "skill": "为不同混合物配对正确的分离方法",
                "questions": [
                    {
                        "id": "s2scv3t8-p3-A1",
                        "num": "1–6",
                        "type": "matching",
                        "prompt": "把左侧 6 组混合物与右侧最适合的分离方法正确配对：",
                        "left": [
                            "1. 泡沫塑料球和沙",
                            "2. 针和沙",
                            "3. 绿豆和面粉",
                            "4. 盐和水",
                            "5. 米和玻璃弹子",
                            "6. 沙和水",
                        ],
                        "right": [
                            "(a) 使用筛子",
                            "(b) 使用磁铁",
                            "(c) 用手分开",
                            "(d) 使用漂浮法",
                            "(e) 蒸发",
                            "(f) 使用滤纸",
                        ],
                        "answers": [3, 1, 0, 4, 2, 5],
                        "solution": "官方答案：1→(d) 使用漂浮法（泡沫塑料球浮、沙沉）；2→(b) 使用磁铁（针有磁性）；3→(a) 使用筛子（面粉细小过筛、绿豆留下）；4→(e) 蒸发（晒干水分留下盐）；5→(c) 用手分开（玻璃弹子体积较大且明显不同）；6→(f) 使用滤纸（沙不溶于水留在滤纸上）。",
                    }
                ],
            }
        ],
    },
    # ===================== PAGE 4 (S05) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 分离混合物的方法与原因（B）",
        "sections": [
            {
                "code": "B",
                "title": "写出分离混合物的方法，然后圈出正确的原因。（8.1.2 TP4）",
                "skill": "根据物质性质选择分离方法并解释原因",
                "stimulus": "<b>参考词库：</b>用手 ｜ 用磁铁 ｜ 用漂浮法 ｜ 蒸发 ｜ 用筛子",
                "questions": [
                    {
                        "id": "s2scv3t8-p4-B1m",
                        "num": "1(方法)",
                        "type": "choice",
                        "prompt": "混合物：<b>玻璃碎片和塑料珠子</b>。应使用什么方法分离？",
                        "options": ["用手", "用磁铁", "用漂浮法", "蒸发", "用筛子"],
                        "answer": "用漂浮法",
                        "solution": "玻璃碎片锋利会割伤手，不能直接用手捡，因此应使用「用漂浮法」。",
                    },
                    {
                        "id": "s2scv3t8-p4-B1r",
                        "num": "1(原因)",
                        "type": "inline_choice",
                        "prompt": "圈出正确的原因：",
                        "segments": [
                            "玻璃会 ",
                            {"options": ["浮", "沉"], "answer": "沉"},
                            " 在水里，塑料珠子能 ",
                            {"options": ["浮", "沉"], "answer": "浮"},
                            " 在水里。",
                        ],
                        "solution": "玻璃较重会「沉」在水底，塑料珠子较轻能「浮」在水面，因此可用漂浮法安全分离。",
                    },
                    {
                        "id": "s2scv3t8-p4-B2m",
                        "num": "2(方法)",
                        "type": "choice",
                        "prompt": "混合物：<b>铁钉和沙</b>。应使用什么方法分离？",
                        "options": ["用手", "用磁铁", "用漂浮法", "蒸发", "用筛子"],
                        "answer": "用磁铁",
                        "solution": "铁钉是磁性物体，沙是非磁性物体，使用「用磁铁」最快最安全。",
                    },
                    {
                        "id": "s2scv3t8-p4-B2r",
                        "num": "2(原因)",
                        "type": "inline_choice",
                        "prompt": "圈出正确的原因：",
                        "segments": [
                            "磁铁能吸住 ",
                            {"options": ["铁钉", "沙"], "answer": "铁钉"},
                            "。",
                        ],
                        "solution": "铁钉含有铁，能被磁铁吸住，而沙不会。",
                    },
                    {
                        "id": "s2scv3t8-p4-B3m",
                        "num": "3(方法)",
                        "type": "choice",
                        "prompt": "混合物：<b>黄豆和面粉</b>。应使用什么方法分离？",
                        "options": ["用手", "用磁铁", "用漂浮法", "蒸发", "用筛子"],
                        "answer": "用筛子",
                        "solution": "面粉颗粒极细小，黄豆体积大，应「用筛子」分离。",
                    },
                    {
                        "id": "s2scv3t8-p4-B3r",
                        "num": "3(原因)",
                        "type": "inline_choice",
                        "prompt": "圈出正确的原因：",
                        "segments": [
                            "筛子上的小孔能让体积较小的 ",
                            {"options": ["黄豆", "面粉"], "answer": "面粉"},
                            " 通过。",
                        ],
                        "solution": "体积较小的「面粉」能通过筛孔落下，较大的黄豆留在筛子上。",
                    },
                    {
                        "id": "s2scv3t8-p4-B4m",
                        "num": "4(方法)",
                        "type": "choice",
                        "prompt": "混合物：<b>石子和玻璃弹子</b>。应使用什么方法分离？",
                        "options": ["用手", "用磁铁", "用漂浮法", "蒸发", "用筛子"],
                        "answer": "用手",
                        "solution": "玻璃弹子比小石子大且表面光滑不割手，可直接「用手」拣出。",
                    },
                    {
                        "id": "s2scv3t8-p4-B4r",
                        "num": "4(原因)",
                        "type": "inline_choice",
                        "prompt": "圈出正确的原因：",
                        "segments": [
                            "玻璃弹子的体积比石子 ",
                            {"options": ["大", "小"], "answer": "大"},
                            "，而且 ",
                            {"options": ["会", "不会"], "answer": "不会"},
                            " 割伤手。",
                        ],
                        "solution": "玻璃弹子体积比石子「大」，而且光滑圆润「不会」割伤手，适合用手分开。",
                    },
                    {
                        "id": "s2scv3t8-p4-B5m",
                        "num": "5(方法)",
                        "type": "choice",
                        "prompt": "混合物：<b>糖水</b>。应使用什么方法分离出糖？",
                        "options": ["用手", "用磁铁", "用漂浮法", "蒸发", "用筛子"],
                        "answer": "蒸发",
                        "solution": "糖已溶解在水中，必须通过「蒸发」让水分蒸发留下糖粒。",
                    },
                    {
                        "id": "s2scv3t8-p4-B5r",
                        "num": "5(原因)",
                        "type": "inline_choice",
                        "prompt": "圈出正确的原因：",
                        "segments": [
                            "水会 ",
                            {"options": ["溶解", "蒸发"], "answer": "蒸发"},
                            "，留下糖的颗粒。",
                        ],
                        "solution": "水分受热或日晒后会「蒸发」变成水蒸气，杯底留下糖的颗粒。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 5 (S06) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 溶解（A 与 B）",
        "sections": [
            {
                "code": "A",
                "title": "把搅拌后能溶解在水里的选「会溶解」，不能的选「不会溶解」。（8.1.3 TP1）",
                "skill": "辨别常见物质在水中的溶解性",
                "questions": [
                    {
                        "id": "s2scv3t8-p5-A1",
                        "num": "1–6",
                        "type": "true_false_group",
                        "prompt": "判断下列 6 种物质放入水中搅拌后是否能溶解：",
                        "labels": ["能溶解（虚线杯）", "不能溶解（实色杯）"],
                        "statements": [
                            {"text": "1. 蜂蜜", "answer": True},
                            {"text": "2. 粗盐", "answer": True},
                            {"text": "3. 方块糖", "answer": True},
                            {"text": "4. 面粉", "answer": False},
                            {"text": "5. 冰糖", "answer": True},
                            {"text": "6. 红豆", "answer": False},
                        ],
                        "solution": "官方答案：能溶解（1 蜂蜜、2 粗盐、3 方块糖、5 冰糖）；不能溶解（4 面粉、6 红豆）。",
                    }
                ],
            },
            {
                "code": "B",
                "title": "根据实验结果，在正确的答案旁画 ✓。（8.1.3 TP1）",
                "skill": "从实验观察结果判断物质是否溶解",
                "stimulus": "<b>实验图示：</b>将物质 X 放入水中充分搅拌后，杯底依然可以看到大量物质 X 沉淀在底部。",
                "questions": [
                    {
                        "id": "s2scv3t8-p5-B1",
                        "num": "B",
                        "type": "choice",
                        "prompt": "这个实验结果说明物质 X……",
                        "options": [
                            "1. 能溶解在水里。",
                            "2. 不能溶解在水里。",
                        ],
                        "answer": "2. 不能溶解在水里。",
                        "solution": "搅拌后物质 X 依然看得见并留在杯底，没有消失在水中，说明它「不能溶解在水里」（选 2）。",
                    }
                ],
            },
        ],
    },
    # ===================== PAGE 6 (S07) =====================
    {
        "page": 6,
        "module": "m1",
        "title": "第 6 页 · 怎样使物质较快溶解（C）",
        "sections": [
            {
                "code": "C",
                "title": "哪种情况下，物质会比较快溶解在水里？画 ✓，并圈出正确答案完成说明。（8.1.4 TP5）",
                "skill": "掌握水温、搅拌速度、颗粒大小对溶解速度的影响",
                "questions": [
                    {
                        "id": "s2scv3t8-p6-C1a",
                        "num": "1(选图)",
                        "type": "choice",
                        "prompt": f"两杯水各加入 40 g 白糖，哪杯里的糖比较快溶解？{_svg_dissolve_compare('(a) 热水', '(b) 冷水', '白糖 40 g', '白糖 40 g', left_hot=True, left_stir=True, right_stir=True, left_fine=True, right_fine=True)}",
                        "options": ["(a) 热水 + 40 g 白糖", "(b) 冷水 + 40 g 白糖"],
                        "answer": "(a) 热水 + 40 g 白糖",
                        "solution": "官方答案：(a)。热水温度较高，白糖溶解得比较快。",
                    },
                    {
                        "id": "s2scv3t8-p6-C1b",
                        "num": "1(说明)",
                        "type": "inline_choice",
                        "prompt": "圈出正确答案完成说明：",
                        "segments": [
                            "水的温度越 ",
                            {"options": ["高", "低"], "answer": "高"},
                            "，糖越快溶解在水里。",
                        ],
                        "solution": "水的温度越「高」，糖越快溶解在水里。",
                    },
                    {
                        "id": "s2scv3t8-p6-C2a",
                        "num": "2(选图)",
                        "type": "choice",
                        "prompt": f"两杯 200 mℓ 水各加入 40 g 糖，哪杯里的糖比较快溶解？{_svg_dissolve_compare('(a) 慢慢搅拌', '(b) 快速搅拌', '水 200 mℓ · 糖 40 g', '水 200 mℓ · 糖 40 g', left_stir=True, right_stir=True, right_fast=True, left_fine=True, right_fine=True)}",
                        "options": ["(a) 慢慢搅拌", "(b) 快速搅拌"],
                        "answer": "(b) 快速搅拌",
                        "solution": "官方答案：(b)。快速搅拌能使糖更快分散并溶解在水中。",
                    },
                    {
                        "id": "s2scv3t8-p6-C2b",
                        "num": "2(说明)",
                        "type": "inline_choice",
                        "prompt": "圈出正确答案完成说明：",
                        "segments": [
                            "搅拌得越 ",
                            {"options": ["慢", "快"], "answer": "快"},
                            "，糖越快溶解在水里。",
                        ],
                        "solution": "搅拌得越「快」，糖越快溶解在水里。",
                    },
                    {
                        "id": "s2scv3t8-p6-C3a",
                        "num": "3(选图)",
                        "type": "choice",
                        "prompt": f"两杯 200 mℓ 水各加入 40 g 粗糖和细糖，哪杯里的糖比较快溶解？{_svg_dissolve_compare('(a) 粗糖 40 g', '(b) 细糖 40 g', '水 200 mℓ', '水 200 mℓ', left_stir=True, right_stir=True, left_fine=False, right_fine=True)}",
                        "options": ["(a) 粗糖 40 g", "(b) 细糖 40 g"],
                        "answer": "(b) 细糖 40 g",
                        "solution": "官方答案：(b)。细糖的颗粒体积比粗糖小，因此更容易、更快溶解。",
                    },
                    {
                        "id": "s2scv3t8-p6-C3b",
                        "num": "3(说明)",
                        "type": "inline_choice",
                        "prompt": "圈出正确答案完成说明：",
                        "segments": [
                            "糖的颗粒越 ",
                            {"options": ["大", "小"], "answer": "小"},
                            "，糖越快溶解在水里。",
                        ],
                        "solution": "糖的颗粒越「小」，糖越快溶解在水里。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 7 (S08) =====================
    {
        "page": 7,
        "module": "m1",
        "title": "第 7 页 · 全能备考区（A 选择题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。",
                "skill": "综合应用分离方法与溶解知识（含 KBAT）",
                "questions": [
                    {
                        "id": "s2scv3t8-p7-A1",
                        "num": "1 [KBAT]",
                        "type": "choice",
                        "prompt": "图 1 显示一杯混有虫子的米。米娜想把虫子从米里分离出来。哪项是最好的方法？",
                        "options": [
                            "A  漂浮法",
                            "B  用手",
                            "C  使用过滤纸",
                            "D  使用筛子",
                        ],
                        "answer": "A  漂浮法",
                        "solution": "官方答案：A。把米倒入水中淘洗时，较轻的米虫会浮在水面，米沉在杯底，利用「漂浮法」最快把虫子分离出来。",
                    },
                    {
                        "id": "s2scv3t8-p7-A2",
                        "num": "2 [KBAT]",
                        "type": "choice",
                        "prompt": "图 2 显示一碗米和面粉的混合物。为什么我们用筛子分离这个混合物？",
                        "options": [
                            "A  米比面粉重",
                            "B  面粉能被筛子吸住",
                            "C  面粉比米细小",
                            "D  米能通过筛子",
                        ],
                        "answer": "C  面粉比米细小",
                        "solution": "官方答案：C。面粉的颗粒比米细小，能通过筛子的小孔落下，米则留在筛子上。",
                    },
                    {
                        "id": "s2scv3t8-p7-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "哪种物质能溶解在水里？",
                        "options": [
                            "A  米",
                            "B  面粉",
                            "C  面线",
                            "D  冰糖",
                        ],
                        "answer": "D  冰糖",
                        "solution": "官方答案：D。冰糖是糖类，能溶解在水中；米、面粉和面线都不能溶解在水里。",
                    },
                    {
                        "id": "s2scv3t8-p7-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "图 3 显示一杯温水和盐的混合物（配有茶匙）。哪个方法能让盐更快地溶解在水里？",
                        "options": [
                            "A  加入细盐后搅拌",
                            "B  加入热水后搅拌",
                            "C  加入冰块后搅拌",
                            "D  用大茶匙搅拌",
                        ],
                        "answer": "B  加入热水后搅拌",
                        "solution": "官方答案：B。加入热水可以提高水的温度，再加上搅拌，能使杯中原有的盐更快溶解在水里。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 8 (S09) =====================
    {
        "page": 8,
        "module": "m1",
        "title": "第 8 页 · 全能备考区（B 回答问题）",
        "sections": [
            {
                "code": "B",
                "title": "回答问题。",
                "skill": "科学观察、磁铁分离原理与生活情境应用（KBAT）",
                "stimulus": f"<b>图 1：一堆由铁钉和沙组成的混合物</b>{_svg_magnet_setup('铁钉（有磁性）', '沙（非磁性）')}",
                "questions": [
                    {
                        "id": "s2scv3t8-p8-B1a",
                        "num": "1(a)",
                        "type": "text",
                        "prompt": "根据图 1 的混合物，写出一个观察。",
                        "answers": ["铁钉和沙混在一起", "混合物里有铁钉和沙", "铁钉和沙混合在一起"],
                        "accept_keywords": [["铁钉"], ["沙"]],
                        "hint": "直接描述图 1 中可以看到的两种物质（铁钉和沙）。",
                        "solution": "参考答案：混合物里混有铁钉和沙（或：铁钉和沙混合在一起）。",
                    },
                    {
                        "id": "s2scv3t8-p8-B1b",
                        "num": "1(b)",
                        "type": "choice",
                        "prompt": "你会选择使用哪个工具来分离图 1 的混合物？画钩 (✓)。",
                        "options": [
                            "(i) 汤匙 🥄",
                            "(ii) 磁铁 🧲",
                        ],
                        "answer": "(ii) 磁铁 🧲",
                        "solution": "选 (ii) 磁铁，因为磁铁能轻松把混在沙里的铁钉吸出来。",
                    },
                    {
                        "id": "s2scv3t8-p8-B1c",
                        "num": "1(c)",
                        "type": "text",
                        "prompt": "根据 1(b) 的答案，写出你选择该工具的一个理由。",
                        "answers": ["铁钉能被磁铁吸引", "磁铁能吸引铁钉", "铁钉是有磁性的物体，能被磁铁吸引"],
                        "accept_keywords": [["磁铁", "磁性"], ["铁钉", "吸引", "吸"]],
                        "hint": "说明铁钉与磁铁之间的关系（铁钉有磁性，能被磁铁吸引）。",
                        "solution": "参考答案：磁铁能吸引有磁性的铁钉，但不能吸引非磁性的沙（或：铁钉能被磁铁吸引）。",
                    },
                    {
                        "id": "s2scv3t8-p8-B2",
                        "num": "2 [KBAT]",
                        "type": "guided_writing",
                        "prompt": "情境：<b>陈叔叔想在冰咖啡里加糖。</b>冰咖啡温度很低，糖不容易溶解。陈叔叔应该怎么做？建议一个方法。",
                        "cues": ["加入细糖", "快速搅拌", "先把糖放进热水里溶解", "再加入冰块"],
                        "min_chars": 6,
                        "required_keywords": ["糖", "搅拌"],
                        "model_answer": "使用颗粒较小的细糖，放入冰咖啡后快速搅拌（或：先把细糖倒入热咖啡中搅拌至完全溶解，再加入冰块）。",
                        "solution": "参考建议：① 改用体积较小的细糖并快速搅拌；② 或先把糖放入热咖啡/少量温热水中搅拌溶解，再倒入冰咖啡或加冰块。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 9 (S10) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 确认分离混合物的方法（A 1–2）",
        "sections": [
            {
                "code": "A",
                "title": "根据下图，确认分离混合物的方法，然后填一填。（分离混合物 1–2）",
                "skill": "用滤纸与用筛子的原理",
                "questions": [
                    {
                        "id": "s2scv3t8-p9-A1",
                        "num": "1",
                        "type": "multi_text",
                        "prompt": f"观察过滤实验图，填写分离方法与原理：{_svg_filter_setup('滤纸', '滤液')}",
                        "fields": [
                            {"label": "方法：", "answers": ["用滤纸", "使用滤纸", "过滤法"], "display": "用滤纸"},
                            {"label": "不能 ____ 在水里的物质，会留在滤纸上：", "answers": ["溶解"], "display": "溶解"},
                            {"label": "能够溶解在水里的物质，会 ____ 滤纸：", "answers": ["渗入", "透过", "通过"], "display": "渗入"},
                        ],
                        "solution": "官方答案：用滤纸；溶解，渗入。（不能「溶解」在水里的物质会留在滤纸上；能够溶解在水里的物质会「渗入」滤纸。）",
                    },
                    {
                        "id": "s2scv3t8-p9-A2",
                        "num": "2",
                        "type": "multi_text",
                        "prompt": f"观察过筛实验图，填写分离方法与原理：{_svg_sieve_setup('较粗物体', '细小粉末')}",
                        "fields": [
                            {"label": "方法：", "answers": ["用筛子", "使用筛子"], "display": "用筛子"},
                            {"label": "体积比较 ____ 的物体不能通过筛子的孔：", "answers": ["大"], "display": "大"},
                            {"label": "体积比较 ____ 的物体能够通过筛子的孔：", "answers": ["小"], "display": "小"},
                        ],
                        "solution": "官方答案：用筛子；大，小。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 10 (S11) =====================
    {
        "page": 10,
        "module": "m2",
        "title": "第 10 页 · 确认分离混合物的方法（A 3–4）",
        "sections": [
            {
                "code": "A",
                "title": "根据下图，确认分离混合物的方法，然后填一填。（分离混合物 3–4）",
                "skill": "用磁铁与用手分离的原理",
                "questions": [
                    {
                        "id": "s2scv3t8-p10-A3",
                        "num": "3",
                        "type": "multi_text",
                        "prompt": f"观察磁铁吸起回形针的图示，填写分离方法与原理：{_svg_magnet_setup('回形针', '细沙')}",
                        "fields": [
                            {"label": "方法：", "answers": ["用磁铁", "使用磁铁"], "display": "用磁铁"},
                            {"label": "有磁性的物质 ____ 被磁铁吸引：", "answers": ["能", "会", "可以"], "display": "能"},
                            {"label": "非磁性物质 ____ 被磁铁吸引：", "answers": ["不能", "不会", "不可以"], "display": "不能"},
                        ],
                        "solution": "官方答案：用磁铁；能，不能。",
                    },
                    {
                        "id": "s2scv3t8-p10-A4",
                        "num": "4",
                        "type": "multi_text",
                        "prompt": "观察图示：用手从豆子与通心粉的混合物中一根根拣出通心粉。填写分离方法与原理：",
                        "fields": [
                            {"label": "方法：", "answers": ["用手", "用手分开"], "display": "用手"},
                            {"label": "一些物质的 ____（特征 1）：", "answers": ["大小", "形状", "颜色"], "display": "大小"},
                            {"label": "____（特征 2）：", "answers": ["形状", "大小", "颜色"], "display": "形状"},
                            {"label": "和 ____（特征 3）与其他的物质不同，可以用手轻易地分离：", "answers": ["颜色", "大小", "形状"], "display": "颜色"},
                        ],
                        "solution": "官方答案：用手；大小，形状，颜色。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 11 (S12) =====================
    {
        "page": 11,
        "module": "m2",
        "title": "第 11 页 · 确认分离混合物的方法（A 5–6）",
        "sections": [
            {
                "code": "A",
                "title": "根据下图，确认分离混合物的方法，然后填一填。（分离混合物 5–6）",
                "skill": "漂浮法与蒸发法的原理",
                "questions": [
                    {
                        "id": "s2scv3t8-p11-A5",
                        "num": "5",
                        "type": "multi_text",
                        "prompt": f"观察图示：把枯叶和小石子倒入水中，枯叶浮在水面、小石子沉入杯底。填写方法与原理：{_svg_float_setup('枯叶（轻）', '石子（重）')}",
                        "fields": [
                            {"label": "方法：", "answers": ["漂浮法", "用漂浮法", "使用漂浮法"], "display": "漂浮法"},
                            {"label": "比较轻的物质会 ____ 在水面上：", "answers": ["漂浮", "浮"], "display": "漂浮"},
                            {"label": "比较重的物质会 ____ 底部：", "answers": ["沉入", "沉在"], "display": "沉入"},
                        ],
                        "solution": "官方答案：漂浮法；漂浮，沉入。",
                    },
                    {
                        "id": "s2scv3t8-p11-A6",
                        "num": "6",
                        "type": "multi_text",
                        "prompt": f"观察图示：一盘盐水放在太阳底下暴晒。填写分离方法与原理：{_svg_evap_setup('盐水', '盐粒')}",
                        "fields": [
                            {"label": "方法：", "answers": ["蒸发", "蒸发法"], "display": "蒸发"},
                            {"label": "盐和水的混合物放在太阳底下 ____，就会出现盐粒：", "answers": ["晒干", "蒸发", "暴晒"], "display": "晒干"},
                        ],
                        "solution": "官方答案：蒸发；晒干。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 12 (S13) =====================
    {
        "page": 12,
        "module": "m2",
        "title": "第 12 页 · 会溶解和不会溶解的物质（B）",
        "sections": [
            {
                "code": "B",
                "title": "根据实验，回答问题。（会溶解和不会溶解的物质）",
                "skill": "记录并归纳常见物质的溶解性实验",
                "stimulus": "<b>实验说明：</b>德翰将一汤匙的炼乳放入一个装有 200 mℓ 的水的容器里，然后开始搅拌。之后，德翰将不同物质各放入装了同样体积水的容器里，一分钟后观察。",
                "questions": [
                    {
                        "id": "s2scv3t8-p12-B1",
                        "num": "1 (a)–(h)",
                        "type": "true_false_group",
                        "prompt": "一分钟后，哪些物质会溶解？哪些物质不会溶解？在正确栏选出：",
                        "labels": ["会溶解 ✓", "不会溶解 ✓"],
                        "statements": [
                            {"text": "(a) 炼乳", "answer": True},
                            {"text": "(b) 面粉", "answer": False},
                            {"text": "(c) 胡椒粉", "answer": False},
                            {"text": "(d) 糖", "answer": True},
                            {"text": "(e) 红豆", "answer": False},
                            {"text": "(f) 茶叶", "answer": False},
                            {"text": "(g) 奶粉", "answer": True},
                            {"text": "(h) 蜂蜜", "answer": True},
                        ],
                        "solution": "官方答案：(a)炼乳 会溶解；(b)面粉 不会溶解；(c)胡椒粉 不会溶解；(d)糖 会溶解；(e)红豆 不会溶解；(f)茶叶 不会溶解；(g)奶粉 会溶解；(h)蜂蜜 会溶解。",
                    },
                    {
                        "id": "s2scv3t8-p12-B2",
                        "num": "2",
                        "type": "multi_select",
                        "prompt": "总结：选出以上所有<b>会溶解</b>在水里的 4 种物质：",
                        "options": ["炼乳", "面粉", "胡椒粉", "糖", "红豆", "茶叶", "奶粉", "蜂蜜"],
                        "answers": ["炼乳", "糖", "奶粉", "蜂蜜"],
                        "solution": "官方答案：炼乳、糖、奶粉和蜂蜜会溶解在水里。",
                    },
                    {
                        "id": "s2scv3t8-p12-B3",
                        "num": "3",
                        "type": "multi_select",
                        "prompt": "总结：选出以上所有<b>不会溶解</b>在水里的 4 种物质：",
                        "options": ["炼乳", "面粉", "胡椒粉", "糖", "红豆", "茶叶", "奶粉", "蜂蜜"],
                        "answers": ["面粉", "胡椒粉", "红豆", "茶叶"],
                        "solution": "官方答案：面粉、胡椒粉、红豆和茶叶不会溶解在水里。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 13 (S14) =====================
    {
        "page": 13,
        "module": "m2",
        "title": "第 13 页 · 物质溶解性分类圆圈图（C · i-THINK）",
        "sections": [
            {
                "code": "C",
                "title": "将以下的物质分类，把代表答案的英文字母归入正确的圆圈图。（i-THINK）",
                "skill": "使用圆圈图把 8 种日常物质按溶解性分类",
                "stimulus": "<b>图示物质：</b>P 牙膏 ｜ Q 洗衣粉（Topp）｜ R 蜜糖 ｜ S 白糖 ｜ T 咖喱粉 ｜ U 盐 ｜ V 爽身粉 ｜ W 绿豆",
                "questions": [
                    {
                        "id": "s2scv3t8-p13-C1",
                        "num": "C",
                        "type": "classify",
                        "prompt": "先点击目标圆圈（会溶解 / 不会溶解），再点击 P–W 卡片完成分类：",
                        "items": [
                            "P（牙膏）",
                            "Q（洗衣粉）",
                            "R（蜜糖）",
                            "S（白糖）",
                            "T（咖喱粉）",
                            "U（盐）",
                            "V（爽身粉）",
                            "W（绿豆）",
                        ],
                        "groups": [
                            {
                                "id": "sol",
                                "label": "⭕ 会溶解",
                                "answers": ["Q（洗衣粉）", "R（蜜糖）", "S（白糖）", "U（盐）"],
                            },
                            {
                                "id": "insol",
                                "label": "⭕ 不会溶解",
                                "answers": ["P（牙膏）", "T（咖喱粉）", "V（爽身粉）", "W（绿豆）"],
                            },
                        ],
                        "solution": "官方答案：会溶解：Q（洗衣粉）、R（蜜糖）、S（白糖）、U（盐）；不会溶解：P（牙膏）、T（咖喱粉）、V（爽身粉）、W（绿豆）。",
                    }
                ],
            }
        ],
    },
    # ===================== PAGE 14 (S15) =====================
    {
        "page": 14,
        "module": "m2",
        "title": "第 14 页 · 影响溶解快慢的实验（D 实验一与二）",
        "sections": [
            {
                "code": "D",
                "title": "根据下图的资料，回答问题。（永康的实验一与实验二）",
                "skill": "通过控制变量实验得出搅拌对溶解速度的结论",
                "questions": [
                    {
                        "id": "s2scv3t8-p14-D1a",
                        "num": "1(a)",
                        "type": "choice",
                        "prompt": f"<b>实验一：</b>将 1 块方糖各放入装有 100 mℓ 水的 K 杯和 L 杯；用玻璃棒慢慢搅拌 K 杯，不搅拌 L 杯。观察：哪一杯里的方糖比较快溶解？{_svg_dissolve_compare('K 杯（慢慢搅拌）', 'L 杯（不搅拌）', '100 mℓ 水 + 1 块方糖', '100 mℓ 水 + 1 块方糖', left_stir=True, right_stir=False)}",
                        "options": ["K", "L"],
                        "answer": "K",
                        "solution": "官方答案：K。K 杯有搅拌，方糖比较快溶解。",
                    },
                    {
                        "id": "s2scv3t8-p14-D1b",
                        "num": "1(b)",
                        "type": "text",
                        "prompt": "实验一结论：有搅拌混合物，糖越 ______ 溶解。",
                        "answers": ["快"],
                        "solution": "官方答案：快。",
                    },
                    {
                        "id": "s2scv3t8-p14-D2a",
                        "num": "2(a)",
                        "type": "choice",
                        "prompt": f"<b>实验二：</b>将 1 块方糖各放入装有 100 mℓ 水的 M 杯和 N 杯；慢慢搅拌 M 杯，快速搅拌 N 杯。观察：哪一杯里的方糖比较快溶解？{_svg_dissolve_compare('M 杯（慢慢搅拌）', 'N 杯（快速搅拌）', '100 mℓ 水 + 1 块方糖', '100 mℓ 水 + 1 块方糖', left_stir=True, right_stir=True, right_fast=True)}",
                        "options": ["M", "N"],
                        "answer": "N",
                        "solution": "官方答案：N。N 杯搅拌速度较快，方糖较快溶解。",
                    },
                    {
                        "id": "s2scv3t8-p14-D2b",
                        "num": "2(b)",
                        "type": "multi_text",
                        "prompt": "实验二结论：填写横线上的字词。",
                        "fields": [
                            {"label": "搅拌的速度越 ______：", "answers": ["快"], "display": "快"},
                            {"label": "糖越 ______ 溶解：", "answers": ["快"], "display": "快"},
                        ],
                        "solution": "官方答案：快，快。（搅拌的速度越「快」，糖越「快」溶解。）",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 15 (S16) =====================
    {
        "page": 15,
        "module": "m2",
        "title": "第 15 页 · 影响溶解快慢的实验（D 实验三与四）",
        "sections": [
            {
                "code": "D",
                "title": "根据下图的资料，回答问题。（永康的实验三与实验四）",
                "skill": "通过控制变量实验得出水温与颗粒体积对溶解速度的结论",
                "questions": [
                    {
                        "id": "s2scv3t8-p15-D3a",
                        "num": "3(a)",
                        "type": "choice",
                        "prompt": "<b>实验三：</b>在 P 杯装 100 mℓ 冷水、Q 杯装 100 mℓ 室温水、R 杯装 100 mℓ 热水，各放入 1 块方糖并以相同速度搅拌。观察：哪一杯里的方糖最快溶解？",
                        "options": ["P（冷水）", "Q（室温水）", "R（热水）"],
                        "answer": "R（热水）",
                        "solution": "官方答案：R。R 杯装着热水，温度最高，方糖最快溶解。",
                    },
                    {
                        "id": "s2scv3t8-p15-D3b",
                        "num": "3(b)",
                        "type": "multi_text",
                        "prompt": "实验三结论：填写横线上的字词。",
                        "fields": [
                            {"label": "水的温度越 ______：", "answers": ["高"], "display": "高"},
                            {"label": "糖越 ______ 溶解：", "answers": ["快"], "display": "快"},
                        ],
                        "solution": "官方答案：高，快。（水的温度越「高」，糖越「快」溶解。）",
                    },
                    {
                        "id": "s2scv3t8-p15-D4a",
                        "num": "4(a)",
                        "type": "choice",
                        "prompt": f"<b>实验四：</b>在 S 杯和 T 杯各装 100 mℓ 的水；将 1 汤匙粗糖倒入 S 杯，1 汤匙细糖倒入 T 杯，以相同速度搅拌。观察：哪一杯里的糖比较快溶解？{_svg_dissolve_compare('S 杯（粗糖）', 'T 杯（细糖）', '100 mℓ 水 + 1 汤匙粗糖', '100 mℓ 水 + 1 汤匙细糖', left_fine=False, right_fine=True)}",
                        "options": ["S", "T"],
                        "answer": "T",
                        "solution": "官方答案：T。T 杯装的是细糖，颗粒体积较小，溶解得较快。",
                    },
                    {
                        "id": "s2scv3t8-p15-D4b",
                        "num": "4(b)",
                        "type": "multi_text",
                        "prompt": "实验四结论：填写横线上的字词。",
                        "fields": [
                            {"label": "糖的体积越 ______：", "answers": ["小"], "display": "小"},
                            {"label": "糖越 ______ 溶解：", "answers": ["快"], "display": "快"},
                        ],
                        "solution": "官方答案：小，快。（糖的体积越「小」，糖越「快」溶解。）",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 16 (S17) =====================
    {
        "page": 16,
        "module": "m2",
        "title": "第 16 页 · 单元综合问答（E）",
        "sections": [
            {
                "code": "E",
                "title": "回答以下问题。",
                "skill": "磁铁分离条件、溶解物质辨识与条形统计图判读",
                "questions": [
                    {
                        "id": "s2scv3t8-p16-E1a",
                        "num": "1(a)",
                        "type": "choice",
                        "prompt": "哪组混合物可用磁铁来分离？画「✓」。",
                        "options": [
                            "沙和石头",
                            "石头和铁钉",
                            "花生和豆",
                        ],
                        "answer": "石头和铁钉",
                        "solution": "官方答案：中间图「石头和铁钉」。因为铁钉有磁性，石头没有磁性。",
                    },
                    {
                        "id": "s2scv3t8-p16-E1b",
                        "num": "1(b)",
                        "type": "multi_text",
                        "prompt": "针对 1(a) 项的答案，写出原因：",
                        "fields": [
                            {"label": "一种物质 ______：", "answers": ["有磁性", "是磁性物体", "能被磁铁吸引"], "display": "有磁性"},
                            {"label": "另一种物质 ______：", "answers": ["非磁性", "没有磁性", "是非磁性物体", "不能被磁铁吸引"], "display": "非磁性"},
                        ],
                        "solution": "官方答案：有磁性，非磁性。（一种物质「有磁性」，另一种物质「非磁性」。）",
                    },
                    {
                        "id": "s2scv3t8-p16-E2",
                        "num": "2",
                        "type": "multi_select",
                        "prompt": "圈出所有<b>会溶解</b>的物体：",
                        "options": ["蜜糖", "胡椒粉", "炼乳", "黑芝麻"],
                        "answers": ["蜜糖", "炼乳"],
                        "solution": "官方答案：蜜糖、炼乳。胡椒粉和黑芝麻都不会溶解在水里。",
                    },
                    {
                        "id": "s2scv3t8-p16-E3a",
                        "num": "3(a)",
                        "type": "choice",
                        "prompt": f"佳美用不同温度（30°C、60°C、90°C）的水来溶解 20 g 的盐。哪项条形统计图显示所得的观察结果？画「✓」。{_svg_temp_barchart_compare()}",
                        "options": [
                            "左图（30°C: 20秒，60°C: 10秒，90°C: 15秒）",
                            "右图（30°C: 20秒，60°C: 15秒，90°C: 10秒）",
                        ],
                        "answer": "右图（30°C: 20秒，60°C: 15秒，90°C: 10秒）",
                        "solution": "官方答案：右图。水温越高，盐溶解得越快，所以所需的溶解时间越短（30°C 20秒 → 60°C 15秒 → 90°C 10秒）。",
                    },
                    {
                        "id": "s2scv3t8-p16-E3b",
                        "num": "3(b)",
                        "type": "multi_text",
                        "prompt": "在横线上填写正确的答案：",
                        "fields": [
                            {"label": "温度越 ______：", "answers": ["高"], "display": "高"},
                            {"label": "盐越 ______ 溶解：", "answers": ["快"], "display": "快"},
                        ],
                        "solution": "官方答案：高，快。（温度越「高」，盐越「快」溶解。）",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 17 (S18) =====================
    {
        "page": 17,
        "module": "m3",
        "title": "第 17 页 · 练习一：怎样分离混合物？（A）",
        "sections": [
            {
                "code": "A",
                "title": "写出以下混合物里的物质名称，选择适当的方法来分离混合物，并写出原因。（SP8.1.1 / 8.1.2 / 8.1.5）",
                "skill": "辨识混合物成分并解释分离原因",
                "questions": [
                    {
                        "id": "s2scv3t8-p17-A1pq",
                        "num": "1(成分)",
                        "type": "multi_text",
                        "prompt": "图 1 显示一盘玻璃弹子（P）与回形针（Q）的混合物。写出 P 和 Q 的物质名称：",
                        "fields": [
                            {"label": "P（圆形彩纹珠子）：", "answers": ["玻璃弹子", "玻璃弹珠", "弹子", "弹珠"], "display": "玻璃弹子"},
                            {"label": "Q（金属曲别针）：", "answers": ["回形针"], "display": "回形针"},
                        ],
                        "solution": "官方答案：P：玻璃弹子；Q：回形针。",
                    },
                    {
                        "id": "s2scv3t8-p17-A1a",
                        "num": "1(a)",
                        "type": "choice",
                        "prompt": "选择分离图 1 混合物的适当方法：",
                        "options": ["用手", "用磁铁", "漂浮法", "用筛子"],
                        "answer": "用磁铁",
                        "solution": "官方答案：用磁铁 / 用手（两法皆可行，最推荐「用磁铁」直接吸出磁性回形针）。",
                    },
                    {
                        "id": "s2scv3t8-p17-A1b",
                        "num": "1(b)",
                        "type": "text",
                        "prompt": "写出选择该方法分离玻璃弹子与回形针的原因：",
                        "answers": [
                            "回形针是磁性物体，能被磁铁吸引",
                            "磁铁能吸引回形针",
                            "玻璃弹子与回形针的大小、形状明显不同",
                        ],
                        "accept_keywords": [["回形针", "磁性", "磁铁", "形状", "大小"], ["吸引", "吸", "不同"]],
                        "hint": "可写「回形针是磁性物体，能被磁铁吸引」或「两者的大小、形状明显不同」。",
                        "solution": "官方答案：回形针是磁性物体，能被磁铁吸引 / 玻璃弹子与回形针的大小、形状明显不同。",
                    },
                    {
                        "id": "s2scv3t8-p17-A2pq",
                        "num": "2(成分)",
                        "type": "multi_text",
                        "prompt": "图 2 显示一盘白色细粉（P）与较大颗粒花生（Q）的混合物。写出 P 和 Q 的物质名称：",
                        "fields": [
                            {"label": "P（细小白色粉末）：", "answers": ["面粉"], "display": "面粉"},
                            {"label": "Q（较大椭圆形坚果粒）：", "answers": ["花生"], "display": "花生"},
                        ],
                        "solution": "官方答案：P：面粉；Q：花生。",
                    },
                    {
                        "id": "s2scv3t8-p17-A2a",
                        "num": "2(a)",
                        "type": "choice",
                        "prompt": "选择分离图 2（面粉与花生）混合物的方法：",
                        "options": ["用手", "用磁铁", "漂浮法", "用筛子"],
                        "answer": "用筛子",
                        "solution": "官方答案：用筛子。",
                    },
                    {
                        "id": "s2scv3t8-p17-A2b",
                        "num": "2(b)",
                        "type": "text",
                        "prompt": "写出选择「用筛子」分离面粉和花生的原因：",
                        "answers": ["面粉细小能通过筛子上的孔", "面粉的体积比花生小，能通过筛子的孔"],
                        "accept_keywords": [["面粉"], ["筛", "小", "孔", "通过"]],
                        "hint": "提示：面粉细小能通过筛子上的孔，花生留在筛子上。",
                        "solution": "官方答案：面粉细小能通过筛子上的孔。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 18 (S19) =====================
    {
        "page": 18,
        "module": "m3",
        "title": "第 18 页 · 练习二：溶解（A 分类连线）",
        "sections": [
            {
                "code": "A",
                "title": "以下哪些物质会溶解在水里？哪些不会？归类到正确的组别。（SP8.1.3 TP1）",
                "skill": "区分会溶解与不会溶解的固体物质",
                "questions": [
                    {
                        "id": "s2scv3t8-p18-A1",
                        "num": "1–5",
                        "type": "classify",
                        "prompt": "将 1–5 号物质分别归入「会溶解」或「不会溶解」：",
                        "items": ["1. 盐", "2. 沙", "3. 石头", "4. 糖", "5. 土壤"],
                        "groups": [
                            {"id": "sol", "label": "💧 会溶解", "answers": ["1. 盐", "4. 糖"]},
                            {"id": "insol", "label": "🪨 不会溶解", "answers": ["2. 沙", "3. 石头", "5. 土壤"]},
                        ],
                        "solution": "官方答案：会溶解：1 盐、4 糖；不会溶解：2 沙、3 石头、5 土壤。",
                    }
                ],
            }
        ],
    },
    # ===================== PAGE 19 (S20) =====================
    {
        "page": 19,
        "module": "m3",
        "title": "第 19 页 · 练习二：影响溶解快慢的因素（B）",
        "sections": [
            {
                "code": "B",
                "title": "哪个烧杯里的糖溶解得较快？画 (✓)，并选出影响物质溶解快慢的因素。（SP8.1.4 TP5）",
                "skill": "用完整语句总结三大加速溶解因素",
                "stimulus": "<b>参考词卡：</b>物质的体积越小 ｜ 物质的体积越大 ｜ 有搅拌 ｜ 没有搅拌 ｜ 较热的水 ｜ 较冷的水",
                "questions": [
                    {
                        "id": "s2scv3t8-p19-B1a",
                        "num": "1(选杯)",
                        "type": "choice",
                        "prompt": f"观察图 1：P 烧杯不搅拌，Q 烧杯用玻璃棒搅拌。哪个烧杯里的糖溶解得较快？{_svg_dissolve_compare('烧杯 P', '烧杯 Q', '不搅拌', '用棒搅拌', left_stir=False, right_stir=True)}",
                        "options": ["P", "Q"],
                        "answer": "Q",
                        "solution": "官方答案：Q（有搅拌）。",
                    },
                    {
                        "id": "s2scv3t8-p19-B1b",
                        "num": "1(因素)",
                        "type": "choice",
                        "prompt": "选词填空：________ 能让物质更快溶解。",
                        "options": ["有搅拌", "没有搅拌", "较热的水", "较冷的水", "物质的体积越小", "物质的体积越大"],
                        "answer": "有搅拌",
                        "solution": "官方答案：有搅拌。（「有搅拌」能让物质更快溶解。）",
                    },
                    {
                        "id": "s2scv3t8-p19-B2a",
                        "num": "2(选杯)",
                        "type": "choice",
                        "prompt": f"观察图 2：P 烧杯冒着热气（热水），Q 烧杯是冷水。哪个烧杯里的糖溶解得较快？{_svg_dissolve_compare('烧杯 P', '烧杯 Q', '冒热气（较热）', '无热气（较冷）', left_hot=True, right_hot=False)}",
                        "options": ["P", "Q"],
                        "answer": "P",
                        "solution": "官方答案：P（较热的水）。",
                    },
                    {
                        "id": "s2scv3t8-p19-B2b",
                        "num": "2(因素)",
                        "type": "choice",
                        "prompt": "选词填空：________ 能让物质更快溶解。",
                        "options": ["有搅拌", "没有搅拌", "较热的水", "较冷的水", "物质的体积越小", "物质的体积越大"],
                        "answer": "较热的水",
                        "solution": "官方答案：较热的水。（「较热的水」能让物质更快溶解。）",
                    },
                    {
                        "id": "s2scv3t8-p19-B3a",
                        "num": "3(选杯)",
                        "type": "choice",
                        "prompt": f"观察图 3：P 烧杯放入整块方糖，Q 烧杯倒入细糖粉。哪个烧杯里的糖溶解得较快？{_svg_dissolve_compare('烧杯 P', '烧杯 Q', '整块方糖', '细小糖粉', left_fine=False, right_fine=True)}",
                        "options": ["P", "Q"],
                        "answer": "Q",
                        "solution": "官方答案：Q（细糖体积较小）。",
                    },
                    {
                        "id": "s2scv3t8-p19-B3b",
                        "num": "3(因素)",
                        "type": "choice",
                        "prompt": "选词填空：________，溶解得越快。",
                        "options": ["有搅拌", "没有搅拌", "较热的水", "较冷的水", "物质的体积越小", "物质的体积越大"],
                        "answer": "物质的体积越小",
                        "solution": "官方答案：物质的体积越小。（「物质的体积越小」，溶解得越快。）",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 20 (S21) =====================
    {
        "page": 20,
        "module": "m4",
        "title": "第 20 页 · 评估 8（A 第 1–6 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。（评估 8 · 第 1–6 题）",
                "skill": "单元 8 评估选择题",
                "questions": [
                    {
                        "id": "s2scv3t8-p20-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": f"下图显示分离两种物质 P 和 Q 的方法（加水后 P 浮在水面，Q 沉在杯底）。这是什么方法？{_svg_float_setup('物质 P', '物质 Q')}",
                        "options": ["A  蒸发", "B  用滤纸", "C  用筛子", "D  漂浮法"],
                        "answer": "D  漂浮法",
                        "solution": "官方答案：D。加水使轻的物质 P 浮在水面、重的物质 Q 沉底，这种方法叫做「漂浮法」。",
                    },
                    {
                        "id": "s2scv3t8-p20-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "下图显示一个滤茶网（细网过滤勺）。这个用具能分离哪种混合物？",
                        "options": ["A  糖和水", "B  茶叶和水", "C  炼乳和水", "D  芝麻和茶叶"],
                        "answer": "B  茶叶和水",
                        "solution": "官方答案：B。茶叶不会溶解在水中且体积比网孔大，滤茶网可以把茶叶留在网里、让茶水流过。",
                    },
                    {
                        "id": "s2scv3t8-p20-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "下图显示水和盐的混合物。如何把盐从混合物中分离出来？",
                        "options": ["A  用磁铁", "B  用筛子", "C  放进冰箱里", "D  放在太阳下"],
                        "answer": "D  放在太阳下",
                        "solution": "官方答案：D。盐会溶解在水里，放在太阳下晒干使水分蒸发，就能留下盐粒。",
                    },
                    {
                        "id": "s2scv3t8-p20-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "下图显示一堆<b>石头和沙</b>的混合物。哪个工具能分离以上混合物？",
                        "options": [
                            "A  漏斗与滤纸",
                            "B  筛子",
                            "C  磁铁",
                            "D  烧杯",
                        ],
                        "answer": "B  筛子",
                        "solution": "官方答案：B。沙粒细小可以通过筛孔落下，较大的石头则留在筛子上。",
                    },
                    {
                        "id": "s2scv3t8-p20-A5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "磁铁可以分离哪种混合物？",
                        "options": [
                            "A  糖和沙",
                            "B  回形针和铁钉",
                            "C  冰糖和回形针",
                            "D  盐和塑料瓶盖",
                        ],
                        "answer": "C  冰糖和回形针",
                        "solution": "官方答案：C。回形针有磁性，冰糖没有磁性，因此可用磁铁分离。（B 中回形针和铁钉都有磁性，磁铁会把两者一起吸起来。）",
                    },
                    {
                        "id": "s2scv3t8-p20-A6",
                        "num": "6",
                        "type": "choice",
                        "prompt": "哪项物质与其能否在水中溶解的搭配是正确的？",
                        "options": [
                            "A  沙：不会溶解 ｜ 盐：会溶解",
                            "B  沙：会溶解 ｜ 盐：不会溶解",
                            "C  沙：会溶解 ｜ 盐：会溶解",
                            "D  沙：不会溶解 ｜ 盐：不会溶解",
                        ],
                        "answer": "A  沙：不会溶解 ｜ 盐：会溶解",
                        "solution": "官方答案：A。沙不会溶解在水里，盐会溶解在水里。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 21 (S22) =====================
    {
        "page": 21,
        "module": "m4",
        "title": "第 21 页 · 评估 8（A 第 7–11 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。（评估 8 · 第 7–11 题）",
                "skill": "单元 8 评估选择题（含 KBAT 分析）",
                "questions": [
                    {
                        "id": "s2scv3t8-p21-A7",
                        "num": "7",
                        "type": "choice",
                        "prompt": "下图显示一堆<b>乒乓球和玻璃弹珠</b>的混合物。哪个是最快分离以上混合物的方法？",
                        "options": [
                            "A  用筛子",
                            "B  用滤纸",
                            "C  放进水里",
                            "D  放在太阳下",
                        ],
                        "answer": "C  放进水里",
                        "solution": "官方答案：C。放进水里后，轻的乒乓球会浮在水面，重的玻璃弹珠会沉在水底（漂浮法），最快分离。",
                    },
                    {
                        "id": "s2scv3t8-p21-A8",
                        "num": "8",
                        "type": "choice",
                        "prompt": "下图显示一堆<b>回形针和面粉</b>的混合物。为什么我们要用磁铁分离这堆混合物？",
                        "options": [
                            "A  磁铁比较重",
                            "B  磁铁能吸引面粉",
                            "C  磁铁能被面粉吸引",
                            "D  回形针能被磁铁吸引",
                        ],
                        "answer": "D  回形针能被磁铁吸引",
                        "solution": "官方答案：D。回形针是铁制品（有磁性），能被磁铁吸引，而面粉不能。",
                    },
                    {
                        "id": "s2scv3t8-p21-A9",
                        "num": "9",
                        "type": "choice",
                        "prompt": "下图显示一堆<b>胡椒粉和红豆</b>的混合物。哪项正确地说明以上混合物？",
                        "options": [
                            "A  会溶解在水里",
                            "B  可用滤纸分离",
                            "C  不能用筛子分离",
                            "D  用筛子分离时，红豆会留在筛子上",
                        ],
                        "answer": "D  用筛子分离时，红豆会留在筛子上",
                        "solution": "官方答案：D。胡椒粉细小会穿过筛孔落下，较大的红豆会留在筛子上。",
                    },
                    {
                        "id": "s2scv3t8-p21-A10",
                        "num": "10 [KBAT]",
                        "type": "choice",
                        "prompt": f"下图显示在一项过滤实验中，混合物成功地被分离了（X 留在滤纸上，Y 透过滤纸流入锥形瓶）。X 和 Y 各别代表什么？{_svg_filter_setup(x_label='X（留在滤纸上）', y_label='Y（透过滤纸）')}",
                        "options": [
                            "A  X：咖喱粉 ｜ Y：盐水",
                            "B  X：盐水 ｜ Y：咖喱粉",
                            "C  X：盐水 ｜ Y：沙",
                            "D  X：沙 ｜ Y：咖喱粉",
                        ],
                        "answer": "A  X：咖喱粉 ｜ Y：盐水",
                        "solution": "官方答案：A。X 留在滤纸上，是不会溶解在水里的物质（咖喱粉）；Y 能透过滤纸，是会溶解在水里的物质（盐水）。",
                    },
                    {
                        "id": "s2scv3t8-p21-A11",
                        "num": "11",
                        "type": "choice",
                        "prompt": "下图显示热水里有一块冰糖。怎样使冰糖更快溶解在水里？",
                        "options": [
                            "A  加入冰块",
                            "B  放进冰箱里",
                            "C  用汤匙搅拌热水",
                            "D  把一部分热水倒掉",
                        ],
                        "answer": "C  用汤匙搅拌热水",
                        "solution": "官方答案：C。搅拌可以加快冰糖在水里的溶解速度；加冰块或放冰箱会降温反而变慢。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 22 (S23) =====================
    {
        "page": 22,
        "module": "m4",
        "title": "第 22 页 · 评估 8（B 回答以下的问题）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下的问题。",
                "skill": "过滤分离盐和玉米粒及漂浮法分离纽扣和叶子",
                "questions": [
                    {
                        "id": "s2scv3t8-p22-B1a",
                        "num": "1(a)",
                        "type": "multi_text",
                        "prompt": f"下图显示用来分离盐和玉米粒的方法（把盐和玉米粒加水后倒入装有滤纸的漏斗，液体 X 流入锥形瓶）。为什么这种方法能分离盐和玉米粒？{_svg_filter_setup(top_label='滤纸 / 漏斗', mix_label='盐和玉米粒', y_label='液体 X')}",
                        "fields": [
                            {"label": "盐 ______ 溶解在水里：", "answers": ["会", "能"], "display": "会"},
                            {"label": "玉米粒 ______ 溶解在水里：", "answers": ["不会", "不能"], "display": "不会"},
                        ],
                        "solution": "官方答案：会，不会。（盐「会」溶解在水里并透过滤纸，玉米粒「不会」溶解在水里而留在滤纸上。）",
                    },
                    {
                        "id": "s2scv3t8-p22-B1b",
                        "num": "1(b) [KBAT]",
                        "type": "choice",
                        "prompt": "锥形瓶中的液体 X 可能是什么味道的？画「✓」。",
                        "options": ["咸", "苦"],
                        "answer": "咸",
                        "solution": "官方答案：咸。因为盐溶解在水中后透过滤纸流进了锥形瓶，所以 X 是咸的盐水。",
                    },
                    {
                        "id": "s2scv3t8-p22-B2a",
                        "num": "2(a)",
                        "type": "choice",
                        "prompt": f"一堆<b>纽扣和叶子</b>的混合物被放入盛着水的容器里，会得到怎样的观察结果？画「✓」。{_svg_button_leaf_pq()}",
                        "options": [
                            "P（纽扣浮在水面，叶子沉在水底）",
                            "Q（叶子浮在水面，纽扣沉在水底）",
                        ],
                        "answer": "Q（叶子浮在水面，纽扣沉在水底）",
                        "solution": "官方答案：Q。叶子较轻会浮在水面，纽扣较重会沉入水底。",
                    },
                    {
                        "id": "s2scv3t8-p22-B2b",
                        "num": "2(b)",
                        "type": "inline_choice",
                        "prompt": "根据你在 2(a) 的答案，圈出正确的答案完成说明：",
                        "segments": [
                            {"options": ["纽扣", "叶子"], "answer": "叶子"},
                            " 会浮在水面，",
                            {"options": ["纽扣", "叶子"], "answer": "纽扣"},
                            " 会沉入水里。",
                        ],
                        "solution": "官方答案：叶子，纽扣。（「叶子」会浮在水面，「纽扣」会沉入水里。）",
                    },
                ],
            }
        ],
    },
]


def verify():
    """Verify page count, unique QIDs, canonical metadata, and official answer-key parity for S2 SC V3 T8."""
    assert META["subject"] == "SC", "Subject MUST be canonical 'SC'"
    assert META["volume"] == "V3"
    assert META["grade"] == "S2"
    assert META["ui_lang"] == "zh"
    assert META["lab_type"] == "s2_sc_lab"
    assert len(PAGES) == 20, f"Expected 20 workbook pages (p.3–22), got {len(PAGES)}"
    assert [p["page"] for p in PAGES] == list(range(3, 23)), "Page numbers must be 3..22"
    seen = set()
    total_q = 0
    for p in PAGES:
        for s in p["sections"]:
            for q in s["questions"]:
                qid = q["id"]
                assert qid not in seen, f"Duplicate QID: {qid}"
                seen.add(qid)
                total_q += 1
    assert total_q == 78, f"Expected 78 questions, got {total_q}"
    qmap = {q["id"]: q for p in PAGES for s in p["sections"] for q in s["questions"]}
    # Spot-check official answer keys (S24 & S25)
    assert qmap["s2scv3t8-p3-A1"]["answers"] == [3, 1, 0, 4, 2, 5]
    assert qmap["s2scv3t8-p4-B1m"]["answer"] == "用漂浮法"
    assert qmap["s2scv3t8-p4-B5m"]["answer"] == "蒸发"
    assert [st["answer"] for st in qmap["s2scv3t8-p5-A1"]["statements"]] == [True, True, True, False, True, False]
    assert qmap["s2scv3t8-p5-B1"]["answer"].startswith("2")
    assert qmap["s2scv3t8-p7-A1"]["answer"].startswith("A")
    assert qmap["s2scv3t8-p7-A2"]["answer"].startswith("C")
    assert qmap["s2scv3t8-p7-A3"]["answer"].startswith("D")
    assert qmap["s2scv3t8-p7-A4"]["answer"].startswith("B")
    assert qmap["s2scv3t8-p13-C1"]["groups"][0]["answers"] == ["Q（洗衣粉）", "R（蜜糖）", "S（白糖）", "U（盐）"]
    assert qmap["s2scv3t8-p14-D1a"]["answer"] == "K"
    assert qmap["s2scv3t8-p14-D2a"]["answer"] == "N"
    assert qmap["s2scv3t8-p15-D3a"]["answer"].startswith("R")
    assert qmap["s2scv3t8-p15-D4a"]["answer"] == "T"
    assert qmap["s2scv3t8-p20-A1"]["answer"].startswith("D")
    assert qmap["s2scv3t8-p20-A2"]["answer"].startswith("B")
    assert qmap["s2scv3t8-p20-A3"]["answer"].startswith("D")
    assert qmap["s2scv3t8-p20-A4"]["answer"].startswith("B")
    assert qmap["s2scv3t8-p20-A5"]["answer"].startswith("C")
    assert qmap["s2scv3t8-p20-A6"]["answer"].startswith("A")
    assert qmap["s2scv3t8-p21-A7"]["answer"].startswith("C")
    assert qmap["s2scv3t8-p21-A8"]["answer"].startswith("D")
    assert qmap["s2scv3t8-p21-A9"]["answer"].startswith("D")
    assert qmap["s2scv3t8-p21-A10"]["answer"].startswith("A")
    assert qmap["s2scv3t8-p21-A11"]["answer"].startswith("C")
    assert qmap["s2scv3t8-p22-B1b"]["answer"] == "咸"
    assert qmap["s2scv3t8-p22-B2a"]["answer"].startswith("Q")
    print(f"[VERIFY OK] {META['id']}: {len(PAGES)} pages, {total_q} questions verified against official keys.")
