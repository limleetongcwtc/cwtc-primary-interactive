# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 SC V4 Topic 10: 工艺 (All 4 Workbook Pages)."""


def _svg_t10_workflow():
    """S01 概念流程图：模型组件 7 步操作流程。"""
    steps = [
        ("1", "选择要装配的模型", "#2563eb"),
        ("2", "根据图片说明手册，找出所需组件", "#0284c7"),
        ("3", "根据装配步骤，开始进行装配", "#0d9488"),
        ("4", "展示与介绍作品", "#059669"),
        ("5", "按装配步骤相反的次序拆卸组件", "#d97706"),
        ("6", "把组件分类放回盒子里", "#ea580c"),
        ("7", "把盒子放回收藏处", "#7c3aed"),
    ]
    boxes = []
    for idx, (num, txt, col) in enumerate(steps):
        row = idx // 4
        col_i = idx % 4
        x = 16 + col_i * 158
        y = 18 + row * 74
        boxes.append(
            f'<rect x="{x}" y="{y}" width="144" height="54" rx="10" fill="#ffffff" stroke="{col}" stroke-width="2"/>'
            f'<circle cx="{x + 18}" cy="{y + 18}" r="11" fill="{col}"/>'
            f'<text x="{x + 18}" y="{y + 22}" text-anchor="middle" font-size="11" font-weight="900" fill="#fff">{num}</text>'
            f'<text x="{x + 34}" y="{y + 22}" font-size="10.5" font-weight="800" fill="#1e293b">{txt[:7]}</text>'
            f'<text x="{x + 12}" y="{y + 42}" font-size="10.5" font-weight="700" fill="#334155">{txt[7:]}</text>'
        )
        if idx < 3:
            boxes.append(f'<path d="M{x + 146},{y + 27} L{x + 156},{y + 27}" stroke="#64748b" stroke-width="2.2" marker-end="url(#t10arr)"/>')
        elif idx == 3:
            boxes.append(f'<path d="M{x + 72},{y + 56} L{x + 72},{y + 66} L88,{y + 66} L88,{y + 72}" fill="none" stroke="#64748b" stroke-width="2" marker-end="url(#t10arr)"/>')
        elif idx < 6:
            boxes.append(f'<path d="M{x + 146},{y + 27} L{x + 156},{y + 27}" stroke="#64748b" stroke-width="2.2" marker-end="url(#t10arr)"/>')
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 648 164" class="wb-svg" style="max-width:650px;" aria-label="模型组件操作流程图">'
        '<defs><marker id="t10arr" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto">'
        '<path d="M0,0 L7,3.5 L0,7 Z" fill="#64748b"/></marker></defs>'
        '<rect x="2" y="2" width="644" height="160" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        + "".join(boxes)
        + "</svg>"
    )


def _svg_crane_manual():
    """S02 起重机模型图片说明手册与 21 种组件列表。"""
    parts = [
        ("黄色长扁条×1", "#eab308", "bar"),
        ("灰色长扁条×1", "#64748b", "bar"),
        ("黑色L型长扁条×1", "#1e293b", "lbar"),
        ("灰色阔U型扁条×2", "#64748b", "ubar"),
        ("灰色窄U型扁条×2", "#475569", "ubar"),
        ("灰色绳子×1", "#475569", "rope"),
        ("黑色滑轮×2", "#1e293b", "ring"),
        ("黑色小齿轮×1", "#1e293b", "gear"),
        ("黑色大齿轮×1", "#0f172a", "gear"),
        ("黑色横纹轴×2", "#1e293b", "axle"),
        ("灰色小圆柱×1", "#64748b", "axle"),
        ("灰色横纹轴×1", "#64748b", "axle"),
        ("红色横纹轴×1", "#dc2626", "axle"),
        ("灰色圆头螺丝帽×2", "#64748b", "nut"),
        ("黄色六角螺丝帽×11", "#ca8a04", "nut"),
        ("黄色小平行戒×2", "#eab308", "ring"),
        ("黄色大平行戒×6", "#ca8a04", "ring"),
        ("黄色圆头螺丝×1", "#eab308", "screw"),
        ("绿色六角螺丝×4", "#16a34a", "screw"),
        ("黑色摇手×1", "#1e293b", "crank"),
        ("黑色挂钩×1", "#1e293b", "hook"),
    ]
    cells = []
    for i, (label, col, kind) in enumerate(parts):
        r = i // 7
        c = i % 7
        x = 12 + c * 92
        y = 114 + r * 58
        if kind == "bar":
            ico = f'<rect x="{x + 18}" y="{y + 12}" width="52" height="11" rx="5" fill="{col}"/><circle cx="{x + 28}" cy="{y + 17.5}" r="2" fill="#fff"/><circle cx="{x + 44}" cy="{y + 17.5}" r="2" fill="#fff"/><circle cx="{x + 60}" cy="{y + 17.5}" r="2" fill="#fff"/>'
        elif kind == "lbar":
            ico = f'<path d="M{x + 24},{y + 22} L{x + 56},{y + 22} L{x + 56},{y + 8}" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
        elif kind == "ubar":
            ico = f'<path d="M{x + 26},{y + 9} L{x + 26},{y + 23} L{x + 62},{y + 23} L{x + 62},{y + 9}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
        elif kind == "rope":
            ico = f'<circle cx="{x + 44}" cy="{y + 17}" r="9" fill="none" stroke="{col}" stroke-width="2.5"/><path d="M{x + 35},{y + 12} Q{x + 25},{y + 7} {x + 20},{y + 15}" fill="none" stroke="{col}" stroke-width="2"/>'
        elif kind == "ring":
            ico = f'<circle cx="{x + 44}" cy="{y + 17}" r="9" fill="none" stroke="{col}" stroke-width="4.5"/>'
        elif kind == "gear":
            ico = f'<circle cx="{x + 44}" cy="{y + 17}" r="9" fill="{col}" stroke="{col}" stroke-width="3" stroke-dasharray="3,2"/><circle cx="{x + 44}" cy="{y + 17}" r="3" fill="#fff"/>'
        elif kind == "axle":
            ico = f'<line x1="{x + 24}" y1="{y + 17}" x2="{x + 64}" y2="{y + 17}" stroke="{col}" stroke-width="5" stroke-dasharray="4,2"/>'
        elif kind == "nut":
            ico = f'<polygon points="{x + 44},{y + 8} {x + 52},{y + 13} {x + 52},{y + 21} {x + 44},{y + 26} {x + 36},{y + 21} {x + 36},{y + 13}" fill="{col}"/><circle cx="{x + 44}" cy="{y + 17}" r="3.2" fill="#fff"/>'
        elif kind == "screw":
            ico = f'<rect x="{x + 36}" y="{y + 8}" width="16" height="6" rx="2" fill="{col}"/><rect x="{x + 41}" y="{y + 14}" width="6" height="12" rx="1.5" fill="{col}"/>'
        elif kind == "crank":
            ico = f'<path d="M{x + 28},{y + 10} L{x + 38},{y + 23} L{x + 60},{y + 20}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        else:
            ico = f'<rect x="{x + 39}" y="{y + 6}" width="10" height="8" rx="2" fill="{col}"/><path d="M{x + 44},{y + 14} L{x + 44},{y + 20} C{x + 44},{y + 26} {x + 34},{y + 26} {x + 35},{y + 20}" fill="none" stroke="{col}" stroke-width="3" stroke-linecap="round"/>'
        cells.append(
            f'<rect x="{x}" y="{y}" width="88" height="52" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.2"/>'
            + ico
            + f'<text x="{x + 44}" y="{y + 44}" text-anchor="middle" font-size="8.6" font-weight="700" fill="#1e293b">{label}</text>'
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 296" class="wb-svg" style="max-width:660px;" aria-label="起重机模型图片说明手册">'
        '<rect x="3" y="3" width="654" height="290" rx="14" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.8"/>'
        # Crane illustration on top-left
        '<rect x="26" y="88" width="84" height="10" rx="4" fill="#64748b"/>'
        '<rect x="62" y="28" width="12" height="64" rx="3" fill="#94a3b8"/>'
        '<circle cx="48" cy="48" r="12" fill="#1e293b" stroke="#0f172a" stroke-dasharray="3,2" stroke-width="2.5"/>'
        '<circle cx="48" cy="48" r="4" fill="#fff"/>'
        '<path d="M24,66 L48,58" stroke="#1e293b" stroke-width="3.2" stroke-linecap="round"/>'
        '<line x1="72" y1="36" x2="128" y2="16" stroke="#eab308" stroke-width="8" stroke-linecap="round"/>'
        '<circle cx="128" cy="16" r="5" fill="#1e293b"/>'
        '<line x1="128" y1="21" x2="128" y2="66" stroke="#475569" stroke-width="2"/>'
        '<path d="M128,66 L128,74 C128,80 119,80 120,74" fill="none" stroke="#1e293b" stroke-width="2.8" stroke-linecap="round"/>'
        # Title cloud
        '<rect x="176" y="16" width="456" height="74" rx="32" fill="#eff6ff" stroke="#3b82f6" stroke-width="2" stroke-dasharray="6,3"/>'
        '<text x="404" y="47" text-anchor="middle" font-size="21" font-weight="900" fill="#1e3a8a">起重机模型 · 图片说明手册</text>'
        '<text x="404" y="72" text-anchor="middle" font-size="12.5" font-weight="700" fill="#2563eb">【组件列表】数一数下方共有多少种不同的组件</text>'
        + "".join(cells)
        + "</svg>"
    )


def _svg_crane_steps():
    """S03 装配起重机 6 个步骤图（P, Q, R, S, T, U）。"""
    cards = [
        ("P", "在竖直支架顶端安装横臂连接片与螺丝帽", "#2563eb",
         '<rect x="26" y="76" width="52" height="7" rx="3" fill="#64748b"/>'
         '<rect x="49" y="28" width="8" height="50" rx="2" fill="#94a3b8"/>'
         '<rect x="52" y="24" width="30" height="7" rx="3" fill="#1e293b"/>'
         '<circle cx="80" cy="28" r="4" fill="#eab308"/><path d="M88,28 L72,28" stroke="#dc2626" stroke-width="2"/>'),
        ("Q", "在斜吊臂上安装滑轮与横纹轴", "#0284c7",
         '<rect x="18" y="76" width="44" height="6" rx="2" fill="#64748b"/>'
         '<rect x="37" y="34" width="7" height="44" fill="#94a3b8"/>'
         '<circle cx="28" cy="48" r="9" fill="#1e293b"/>'
         '<line x1="44" y1="36" x2="82" y2="18" stroke="#eab308" stroke-width="6" stroke-linecap="round"/>'
         '<circle cx="70" cy="24" r="6" fill="#0f172a" stroke="#dc2626" stroke-width="2"/>'),
        ("R", "把长斜吊臂连接到支架顶端的 L 型片上", "#0d9488",
         '<rect x="18" y="76" width="44" height="6" rx="2" fill="#64748b"/>'
         '<rect x="37" y="34" width="7" height="44" fill="#94a3b8"/>'
         '<circle cx="28" cy="48" r="9" fill="#1e293b"/>'
         '<line x1="62" y1="42" x2="90" y2="20" stroke="#eab308" stroke-width="6" stroke-linecap="round"/>'
         '<path d="M60,40 L48,34" stroke="#dc2626" stroke-width="2"/>'),
        ("S", "先安装底部阔 U 型底座与竖直主支架", "#7c3aed",
         '<rect x="24" y="74" width="58" height="9" rx="3" fill="#64748b"/>'
         '<rect x="49" y="22" width="10" height="54" rx="3" fill="#94a3b8"/>'
         '<circle cx="54" cy="54" r="4" fill="#eab308"/><circle cx="72" cy="54" r="4" fill="#16a34a"/>'
         '<path d="M68,54 L59,54" stroke="#dc2626" stroke-width="2"/>'),
        ("T", "在支架侧面装上大齿轮与小齿轮传动部（提示：第 3 步）", "#d97706",
         '<rect x="24" y="76" width="52" height="7" rx="3" fill="#64748b"/>'
         '<rect x="46" y="28" width="8" height="50" fill="#94a3b8"/>'
         '<circle cx="38" cy="42" r="11" fill="#1e293b" stroke="#d97706" stroke-width="2.5" stroke-dasharray="3,2"/>'
         '<circle cx="38" cy="58" r="7" fill="#334155"/>'
         '<path d="M54,48 L72,42" stroke="#1e293b" stroke-width="3"/>'),
        ("U", "绕上绳子并挂上挂钩，完成起重机模型", "#059669",
         '<rect x="16" y="76" width="44" height="6" rx="2" fill="#64748b"/>'
         '<rect x="35" y="32" width="7" height="46" fill="#94a3b8"/>'
         '<circle cx="26" cy="46" r="9" fill="#1e293b"/>'
         '<line x1="42" y1="36" x2="76" y2="18" stroke="#eab308" stroke-width="6" stroke-linecap="round"/>'
         '<line x1="76" y1="20" x2="76" y2="56" stroke="#475569" stroke-width="2"/>'
         '<path d="M76,56 L76,63 C76,68 69,68 70,63" fill="none" stroke="#dc2626" stroke-width="2.5"/>'),
    ]
    out = []
    for idx, (ltr, desc, col, art) in enumerate(cards):
        r = idx // 3
        c = idx % 3
        x = 10 + c * 212
        y = 10 + r * 124
        out.append(
            f'<g transform="translate({x},{y})">'
            f'<rect x="0" y="0" width="202" height="114" rx="12" fill="#fff" stroke="{col}" stroke-width="1.8"/>'
            f'<rect x="8" y="8" width="26" height="22" rx="7" fill="{col}"/>'
            f'<text x="21" y="23" text-anchor="middle" font-size="13" font-weight="900" fill="#fff">{ltr}</text>'
            f'<g transform="translate(46,0)">{art}</g>'
            f'<text x="101" y="102" text-anchor="middle" font-size="9.5" font-weight="700" fill="#334155">{desc[:16]}</text>'
            f'</g>'
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 646 258" class="wb-svg" style="max-width:650px;" aria-label="装配起重机步骤图">'
        '<rect x="2" y="2" width="642" height="254" rx="14" fill="#f8fafc" stroke="#cbd5e1"/>'
        + "".join(out)
        + "</svg>"
    )


def _svg_parts_q1():
    """S04 A1: 齿轮、圆轮片与多孔长框（组件）。"""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 130" class="wb-svg wb-svg-xs" style="max-width:290px;" aria-label="多个模型组件">'
        '<rect x="2" y="2" width="296" height="126" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>'
        '<circle cx="95" cy="40" r="22" fill="#94a3b8" stroke="#334155" stroke-width="3.5" stroke-dasharray="4,2"/>'
        '<circle cx="95" cy="40" r="8" fill="#fff" stroke="#334155" stroke-width="1.5"/>'
        '<circle cx="185" cy="40" r="20" fill="#cbd5e1" stroke="#334155" stroke-width="2.5"/>'
        '<path d="M185,30 L185,50 M175,40 L195,40" stroke="#fff" stroke-width="5"/>'
        '<rect x="65" y="76" width="170" height="36" rx="5" fill="#e2e8f0" stroke="#334155" stroke-width="2.2"/>'
        '<rect x="78" y="86" width="144" height="16" rx="2" fill="#fff" stroke="#64748b" stroke-width="1.5"/>'
        + "".join(f'<circle cx="{76 + i * 16}" cy="81" r="2.2" fill="#475569"/><circle cx="{76 + i * 16}" cy="107" r="2.2" fill="#475569"/>' for i in range(10))
        + "</svg>"
    )


def _svg_tracked_crane_q5():
    """S04 A5 (KBAT): 履带起重机模型与组件 P (1个)、Q (2个大齿轮)。"""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 190" class="wb-svg" style="max-width:460px;" aria-label="履带起重机模型与组件P和Q">'
        '<rect x="2" y="2" width="456" height="186" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>'
        # Model on left
        '<text x="120" y="22" text-anchor="middle" font-size="12" font-weight="800" fill="#334155">履带起重机模型</text>'
        # Track & 2 big gears Q (front + back) + small wheel
        '<rect x="46" y="138" width="134" height="28" rx="14" fill="none" stroke="#334155" stroke-width="4" stroke-dasharray="6,3"/>'
        '<circle cx="64" cy="152" r="11" fill="#64748b" stroke="#1e293b" stroke-width="2"/>'
        '<circle cx="152" cy="142" r="19" fill="#475569" stroke="#0f172a" stroke-width="3" stroke-dasharray="4,2"/>'
        '<circle cx="152" cy="142" r="5" fill="#fff"/>'
        '<circle cx="164" cy="152" r="19" fill="#334155" stroke="#0f172a" stroke-width="3" stroke-dasharray="4,2"/>'
        '<circle cx="164" cy="152" r="5" fill="#fff"/>'
        # Body & boom
        '<rect x="64" y="106" width="60" height="32" rx="6" fill="#94a3b8" stroke="#334155" stroke-width="2"/>'
        '<rect x="136" y="42" width="12" height="96" rx="3" fill="#64748b"/>'
        '<rect x="52" y="54" width="136" height="11" rx="4" fill="#475569"/>'
        '<rect x="116" y="34" width="74" height="9" rx="3" fill="#334155"/>'
        '<circle cx="148" cy="74" r="13" fill="#94a3b8" stroke="#334155" stroke-width="2"/>'
        # Component P installed once
        '<path d="M150,94 L180,94 L180,82" fill="none" stroke="#dc2626" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
        # Hook
        '<line x1="66" y1="65" x2="66" y2="96" stroke="#334155" stroke-width="1.8"/>'
        '<rect x="61" y="96" width="10" height="10" rx="2" fill="#cbd5e1" stroke="#334155"/>'
        # Divider
        '<line x1="236" y1="20" x2="236" y2="170" stroke="#cbd5e1" stroke-dasharray="4,3"/>'
        # Component P
        '<rect x="256" y="36" width="84" height="112" rx="10" fill="#fff" stroke="#dc2626" stroke-width="1.8"/>'
        '<path d="M274,108 L322,108 L322,74" fill="none" stroke="#dc2626" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
        '<text x="298" y="138" text-anchor="middle" font-size="14" font-weight="900" fill="#dc2626">组件 P</text>'
        # Component Q
        '<rect x="356" y="36" width="88" height="112" rx="10" fill="#fff" stroke="#2563eb" stroke-width="1.8"/>'
        '<circle cx="400" cy="90" r="26" fill="#475569" stroke="#0f172a" stroke-width="4" stroke-dasharray="5,2.5"/>'
        '<circle cx="400" cy="90" r="7" fill="#fff"/>'
        '<text x="400" y="138" text-anchor="middle" font-size="14" font-weight="900" fill="#2563eb">组件 Q</text>'
        '</svg>'
    )


def _svg_windmill_model():
    """S05 B: 风车模型图（1 个六槽圆轮 + 2 个底座块 + 6 根长条块）。"""
    blades = []
    # 5 fan blades + 1 vertical stand bar = 6 bars total
    for deg in (-90, -30, 30, 150, 210):
        blades.append(
            f'<g transform="translate(150,82) rotate({deg})">'
            f'<rect x="18" y="-6" width="48" height="12" rx="3" fill="#93c5fd" stroke="#1e3a8a" stroke-width="1.8"/>'
            f'</g>'
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 198" class="wb-svg" style="max-width:360px;" aria-label="风车模型图">'
        '<rect x="2" y="2" width="356" height="194" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>'
        # 6th bar going down as stand
        '<rect x="144" y="96" width="12" height="58" rx="3" fill="#93c5fd" stroke="#1e3a8a" stroke-width="1.8"/>'
        + "".join(blades)
        # Central 6-slot hub (1 piece)
        + '<circle cx="150" cy="82" r="20" fill="#fde68a" stroke="#92400e" stroke-width="2.2"/>'
        '<circle cx="150" cy="82" r="7" fill="#fff" stroke="#92400e" stroke-width="1.8"/>'
        # 2 base blocks (left + right)
        '<rect x="92" y="152" width="58" height="22" rx="3" fill="#cbd5e1" stroke="#334155" stroke-width="2"/>'
        '<rect x="150" y="152" width="58" height="22" rx="3" fill="#cbd5e1" stroke="#334155" stroke-width="2"/>'
        '<rect x="136" y="136" width="14" height="16" fill="#94a3b8" stroke="#334155" stroke-width="1.6"/>'
        '<rect x="150" y="136" width="14" height="16" fill="#94a3b8" stroke="#334155" stroke-width="1.6"/>'
        # Callout labels
        '<text x="275" y="48" font-size="11" font-weight="800" fill="#92400e">● 圆形连接毂：中央</text>'
        '<text x="275" y="96" font-size="11" font-weight="800" fill="#1e3a8a">● 长条积木：5扇叶 + 1立柱</text>'
        '<text x="275" y="164" font-size="11" font-weight="800" fill="#334155">● 底座积木块：左右拼合</text>'
        '</svg>'
    )


def _svg_storage_pq():
    """S05 B(c): 储存组件方式 P（杂乱堆放） vs Q（分类整齐存放）。"""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 156" class="wb-svg" style="max-width:460px;" aria-label="组件储存对比图 P 与 Q">'
        '<rect x="2" y="2" width="456" height="152" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>'
        # Box P: messy
        '<rect x="18" y="26" width="196" height="114" rx="10" fill="#fff" stroke="#dc2626" stroke-width="2"/>'
        '<rect x="26" y="34" width="26" height="22" rx="6" fill="#dc2626"/>'
        '<text x="39" y="49" text-anchor="middle" font-size="13" font-weight="900" fill="#fff">P</text>'
        '<g transform="translate(60,42)">'
        '<rect x="10" y="16" width="46" height="10" rx="2" fill="#94a3b8" transform="rotate(24 30 20)"/>'
        '<rect x="44" y="28" width="52" height="10" rx="2" fill="#64748b" transform="rotate(-18 70 32)"/>'
        '<circle cx="32" cy="54" r="14" fill="#cbd5e1" stroke="#334155" stroke-width="2"/>'
        '<rect x="52" y="50" width="44" height="11" rx="2" fill="#94a3b8" transform="rotate(35 72 56)"/>'
        '<circle cx="96" cy="24" r="12" fill="#cbd5e1" stroke="#334155" stroke-width="2"/>'
        '<rect x="6" y="42" width="38" height="9" rx="2" fill="#475569" transform="rotate(-32 25 46)"/>'
        '</g>'
        '<text x="116" y="132" text-anchor="middle" font-size="11" font-weight="800" fill="#991b1b">全部杂乱堆在一个盒子里</text>'
        # Box Q: neatly sorted compartments
        '<rect x="246" y="26" width="196" height="114" rx="10" fill="#fff" stroke="#059669" stroke-width="2"/>'
        '<rect x="254" y="34" width="26" height="22" rx="6" fill="#059669"/>'
        '<text x="267" y="49" text-anchor="middle" font-size="13" font-weight="900" fill="#fff">Q</text>'
        '<g transform="translate(290,38)">'
        '<rect x="0" y="0" width="136" height="74" rx="4" fill="#ecfdf5" stroke="#059669" stroke-width="1.8"/>'
        '<line x1="46" y1="0" x2="46" y2="74" stroke="#059669" stroke-width="1.5"/>'
        '<line x1="92" y1="0" x2="92" y2="74" stroke="#059669" stroke-width="1.5"/>'
        '<line x1="0" y1="37" x2="136" y2="37" stroke="#059669" stroke-width="1.5"/>'
        '<circle cx="23" cy="18" r="10" fill="#a7f3d0" stroke="#065f46" stroke-width="1.5"/>'
        '<circle cx="23" cy="55" r="10" fill="#a7f3d0" stroke="#065f46" stroke-width="1.5"/>'
        '<rect x="54" y="8" width="30" height="7" rx="2" fill="#34d399"/><rect x="54" y="20" width="30" height="7" rx="2" fill="#34d399"/>'
        '<rect x="54" y="46" width="30" height="7" rx="2" fill="#10b981"/><rect x="54" y="58" width="30" height="7" rx="2" fill="#10b981"/>'
        '<rect x="100" y="8" width="28" height="20" rx="3" fill="#6ee7b7" stroke="#065f46"/>'
        '<rect x="100" y="45" width="28" height="20" rx="3" fill="#6ee7b7" stroke="#065f46"/>'
        '</g>'
        '<text x="344" y="132" text-anchor="middle" font-size="11" font-weight="800" fill="#065f46">按形状分类整齐放入格子里</text>'
        '</svg>'
    )


META = {
    "id": "s2-sc-v4-t10",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "SC",
    "subject_zh": "科学",
    "volume": "V4",
    "topic_num": 10,
    "title_zh": "单元 10：工艺（模型组件）",
    "title_en": "Topic 10: Technology (Building Sets)",
    "subtitle": "CW Tuition Centre · S2 SC V4 完整互动练习册（第 1–4 页 · 含模型组件工艺概念实验室）",
    "accent": "#2563eb",
    "accent_dark": "#1d4ed8",
    "accent_soft": "#eff6ff",
    "ui_lang": "zh",
    "sol_label": "🔬 科学解析",
    "drive_source_url": "https://drive.google.com/file/d/1r1TWCUUOFXzuQz_REeW8ZYju8DCQ15-M/view",
    "lab_type": "s2_sc_lab",
    "lab_config": {
        "title": "单元 10 工艺 · 模型组件思维导图",
        "cards": [
            {
                "group": "认识模型组件",
                "icon": "🧩",
                "term": "模型组件 (Set Binaan)",
                "summary": "由各种不同形状与颜色的组件、连接件和图片说明手册组成，可装配成多种模型。",
                "example": "起重机、风车、小汽车、直升机等模型套装。",
            },
            {
                "group": "认识模型组件",
                "icon": "📖",
                "term": "图片说明手册 (Manual Bergambar)",
                "summary": "在装配模型前必须先阅读的指南，列明组件列表（种类与数量）及装配步骤。",
                "example": "起重机图片说明手册列出了 21 种组件及逐步组装示意图。",
            },
            {
                "group": "装配与拆卸",
                "icon": "🔧",
                "term": "按步骤装配模型",
                "summary": "先选择模型，再依据组件列表找出所需组件，最后按照图片说明手册的次序逐步装配。",
                "example": "先装稳固底座与支架，再装齿轮传动部，最后装吊臂与挂钩。",
            },
            {
                "group": "装配与拆卸",
                "icon": "🔄",
                "term": "按相反次序拆卸",
                "summary": "完成展示后，应按照与装配步骤相反的次序小心地拆卸组件，不损坏组件也不伤害自己。",
                "example": "拆起重机时，先取下最后装上的绳子与挂钩，最后才拆底座。",
            },
            {
                "group": "收纳与保养",
                "icon": "📦",
                "term": "分类整齐储存",
                "summary": "拆卸后把组件按种类整齐放回原装分格盒子里，并把盒子放回收藏处，方便下次使用。",
                "example": "齿轮、长扁条、螺丝和螺丝帽各归其格，避免零件遗失。",
            },
            {
                "group": "常见组件",
                "icon": "⚙️",
                "term": "常用机械组件",
                "summary": "包括长扁条、U型扁条、L型扁条、大/小齿轮、滑轮、横纹轴、摇手、螺丝与螺丝帽。",
                "example": "转动摇手带动大小齿轮旋转，通过滑轮与绳子吊起挂钩上的重物。",
            },
        ],
        "classify": {
            "title": "科学分类挑战：正确操作 vs 错误做法",
            "instruction": "先点击上方分类箱，再把下方模型组件的操作行为正确归类！",
            "groups": [
                {"id": "g0", "label": "✅ 正确操作规范", "color": "#059669"},
                {"id": "g1", "label": "❌ 错误/危险做法", "color": "#dc2626"},
            ],
            "items": [
                {"label": "📖 装配前先阅读图片说明手册", "group": "g0"},
                {"label": "🔄 按装配相反次序小心拆卸", "group": "g0"},
                {"label": "📦 把组件分类整齐放回分格盒", "group": "g0"},
                {"label": "💥 用力掰断卡住的塑料组件", "group": "g1"},
                {"label": "🗑️ 把所有零件杂乱倒进大袋子", "group": "g1"},
                {"label": "🙈 不看说明书胡乱拼装", "group": "g1"},
            ],
        },
        "experiment": {
            "title": "互动观察台：模型组件装配与收纳流程对比",
            "prompt": "点击切换不同的操作方式，观察对模型完成度与零件安全的影响！",
            "cases": [
                {
                    "label": "📖 按图片说明手册逐步装配",
                    "icon": "🏗️",
                    "status": "ok",
                    "result": "快速找齐 21 种组件，每一步精准吻合，起重机结构稳固且摇手运转顺畅！",
                    "conclusion": "图片说明手册能清晰指引所需组件种类与先后次序，提高装配效率。",
                },
                {
                    "label": "🔄 按相反次序小心拆卸并分类收纳",
                    "icon": "📦",
                    "status": "ok",
                    "result": "所有螺丝、齿轮与扁条完好无损，零件无遗失，下次组装时一目了然！",
                    "conclusion": "按相反次序小心拆卸可保护组件不损坏、不伤手，分类放回原装盒最方便下次使用。",
                },
                {
                    "label": "💥 硬拉硬拆并随意堆放零件",
                    "icon": "⚠️",
                    "status": "err",
                    "result": "塑料轴断裂、小螺丝遗失，手指还差点被尖角划伤，下次无法再拼成完整模型。",
                    "conclusion": "粗暴拆卸不仅损坏组件，还可能伤害自己；杂乱堆放容易遗失关键小零件。",
                },
            ],
        },
    },
    "modules": [
        {"id": "m1", "label": "Module 1 · 模型组件基础练习（第 1–2 页）", "pages": [1, 2]},
        {"id": "m2", "label": "Module 2 · 评估 10（第 3–4 页）", "pages": [3, 4]},
    ],
}

PAGES = [
    # ===================== PAGE 1 (S01 流程导图 + S02 模型组件 A) =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 模型组件（操作流程图 · A 观察图片说明手册）",
        "sections": [
            {
                "code": "A",
                "title": "观察以下的图片说明手册，然后选出正确的答案。[10.1.2 TP1]",
                "skill": "阅读图片说明手册与组件列表",
                "stimulus": (
                    "<div style='margin-bottom:10px;'><b>📌 单元笔记 · 模型组件 7 步完整流程：</b></div>"
                    + _svg_t10_workflow()
                    + "<div style='margin-top:12px;'><b>📖 起重机模型图片说明手册：</b></div>"
                    + _svg_crane_manual()
                ),
                "questions": [
                    {
                        "id": "s2scv4t10-p1-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "上述的图片说明手册显示了什么？",
                        "options": ["组件编号", "组件价格", "组件列表"],
                        "answer": "组件列表",
                        "solution": "手册下方清楚列出了装配起重机所需的各种组件名称、图样和数量，这称为「组件列表」。",
                    },
                    {
                        "id": "s2scv4t10-p1-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "装置起重机需要多少种组件？",
                        "options": ["18", "20", "21"],
                        "answer": "21",
                        "solution": "数一数手册中的组件列表：第 1 行 6 种 + 第 2 行 7 种 + 第 3 行 8 种 = 共 21 种不同的组件。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 2 (S03 模型组件 B) =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 模型组件（B 顺序排列装配起重机的步骤）",
        "sections": [
            {
                "code": "B",
                "title": "顺序排列装配起重机的步骤。[10.1.3 TP2]",
                "skill": "按图片说明手册次序装配模型",
                "stimulus": _svg_crane_steps(),
                "questions": [
                    {
                        "id": "s2scv4t10-p2-B1",
                        "num": "B",
                        "type": "order",
                        "prompt": "观察上方 6 个装配步骤图（提示：第 3 步是 <b>T</b>），按从第 1 步到第 6 步的正确先后次序点击排列：",
                        "items": [
                            "P（支架顶端装连接片）",
                            "Q（吊臂上装滑轮与轴）",
                            "R（连接斜吊臂到顶端）",
                            "S（安装底座与竖直支架）",
                            "T（支架侧面装齿轮部）",
                            "U（绕绳子并系上挂钩）",
                        ],
                        "answer": [
                            "S（安装底座与竖直支架）",
                            "P（支架顶端装连接片）",
                            "T（支架侧面装齿轮部）",
                            "R（连接斜吊臂到顶端）",
                            "Q（吊臂上装滑轮与轴）",
                            "U（绕绳子并系上挂钩）",
                        ],
                        "solution": "正确装配次序为：S → P → T → R → Q → U。先固定底座与立柱（S），装顶部连接片（P），装大小齿轮传动部（T），接上斜吊臂（R），装滑轮（Q），最后穿绳挂钩（U）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 3 (S04 评估 10 A) =====================
    {
        "page": 3,
        "module": "m2",
        "title": "第 3 页 · 评估 10（A 选择题 1–5）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。",
                "skill": "模型组件概念、说明书作用与组件分析",
                "questions": [
                    {
                        "id": "s2scv4t10-p3-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": f"下图显示一些物体。上图的物体是什么？{_svg_parts_q1()}",
                        "options": ["A 模型", "B 组件", "C 模型组件", "D 图片说明手册"],
                        "answer": "B 组件",
                        "solution": "图中单个的齿轮、圆轮片和多孔框条都是用来拼装模型的单个零件，称为「组件」（B）。",
                    },
                    {
                        "id": "s2scv4t10-p3-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "哪项是装配模型的组件前须做的事？",
                        "options": [
                            "A 拆卸组件",
                            "B 讲解模型的功用",
                            "C 阅读图片说明手册",
                            "D 把组件放进原装盒",
                        ],
                        "answer": "C 阅读图片说明手册",
                        "solution": "装配模型前必须先阅读图片说明手册，以了解所需组件的种类、数量与装配步骤（C）。",
                    },
                    {
                        "id": "s2scv4t10-p3-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "哪项是图片说明手册必须显示的资料？",
                        "options": [
                            "A 模型组件的价格",
                            "B 拆卸各模型的步骤",
                            "C 画模型设计图的方法",
                            "D 装配各模型所需的组件种类",
                        ],
                        "answer": "D 装配各模型所需的组件种类",
                        "solution": "图片说明手册必须显示装配各模型所需的组件种类与数量（组件列表）及装配步骤（D）。",
                    },
                    {
                        "id": "s2scv4t10-p3-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "为什么我们须小心地拆卸组件？",
                        "options": [
                            "A 组件很贵",
                            "B 避免被老师责骂",
                            "C 下次挑选组件时更方便",
                            "D 不损坏组件，也不伤害自己",
                        ],
                        "answer": "D 不损坏组件，也不伤害自己",
                        "solution": "小心拆卸组件可以防止损坏零件，同时避免用力过猛划伤或夹伤自己（D）。",
                    },
                    {
                        "id": "s2scv4t10-p3-A5",
                        "num": "5",
                        "type": "choice",
                        "prompt": f"【KBAT 分析】下图显示一个履带起重机模型和两个组件，<b>P</b> 和 <b>Q</b>。这个模型用了多少个组件 P 和 Q？{_svg_tracked_crane_q5()}",
                        "options": [
                            "A  P：1 个，Q：2 个",
                            "B  P：1 个，Q：4 个",
                            "C  P：1 个，Q：5 个",
                            "D  P：2 个，Q：5 个",
                        ],
                        "answer": "A  P：1 个，Q：2 个",
                        "solution": "观察模型：L 形摇手（P）装在支架右侧，共用了 1 个；大型齿轮（Q）装在履带后轮左右两侧，共用了 2 个。因此选 A。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 4 (S05 评估 10 B) =====================
    {
        "page": 4,
        "module": "m2",
        "title": "第 4 页 · 评估 10（B 回答以下的问题）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下的问题。",
                "skill": "清点模型组件数量、拆卸次序与储存方法",
                "stimulus": f"<b>观察下图显示的风车模型：</b>{_svg_windmill_model()}",
                "questions": [
                    {
                        "id": "s2scv4t10-p4-Ba",
                        "num": "(a)",
                        "type": "data_table",
                        "prompt": "根据上方的风车模型图，写出这个模型所需的各组件数量（个）：",
                        "headers": ["项目", "圆形连接毂", "底座积木块", "长条积木块"],
                        "rows": [
                            {
                                "label": "数量（个）",
                                "cells": [
                                    {"answers": ["1"], "numeric": True},
                                    {"answers": ["2"], "numeric": True},
                                    {"answers": ["6"], "numeric": True},
                                ],
                            }
                        ],
                        "solution": "风车模型中央用了 1 个圆形连接毂，底部由左右 2 个底座积木块拼成，四周扇叶 5 根加中央支撑柱 1 根共用了 6 根长条积木块。答案依次为：1、2、6。",
                    },
                    {
                        "id": "s2scv4t10-p4-Bb",
                        "num": "(b)",
                        "type": "inline_choice",
                        "prompt": "选出正确的答案，以完成说明：",
                        "segments": [
                            "我们根据装配步骤 ",
                            {"options": ["相同", "相反"], "answer": "相反"},
                            " 的次序来拆卸组件。",
                        ],
                        "solution": "拆卸组件时，应按照与装配步骤「相反」的次序，从最后装上的组件开始逐步拆起。",
                    },
                    {
                        "id": "s2scv4t10-p4-Bc",
                        "num": "(c)",
                        "type": "choice",
                        "prompt": f"怎样储存模型的组件？选出正确的字母。{_svg_storage_pq()}",
                        "options": [
                            "P（全部杂乱堆放在一个盒子里）",
                            "Q（按种类分类整齐摆放在分格盒子里）",
                        ],
                        "answer": "Q（按种类分类整齐摆放在分格盒子里）",
                        "solution": "应像 Q 那样将组件分类整齐地放回原装分格盒子里，避免零件损坏或遗失，也方便下次寻找。",
                    },
                ],
            },
        ],
    },
]


def verify():
    """Verify page count, unique question IDs, and answer-key consistency for S2 SC V4 T10."""
    assert META["subject"] == "SC", "Subject MUST be canonical 'SC'"
    assert META["volume"] == "V4"
    assert len(PAGES) == 4, f"Expected 4 pages, got {len(PAGES)}"
    seen = set()
    total_q = 0
    for p in PAGES:
        for s in p["sections"]:
            for q in s["questions"]:
                qid = q["id"]
                assert qid not in seen, f"Duplicate QID: {qid}"
                seen.add(qid)
                total_q += 1
    assert total_q == 11, f"Expected 11 questions, got {total_q}"
    # Cross-check official answer keys (Assessment S33[1] & S33[3])
    qmap = {q["id"]: q for p in PAGES for s in p["sections"] for q in s["questions"]}
    assert qmap["s2scv4t10-p1-A1"]["answer"] == "组件列表"
    assert qmap["s2scv4t10-p1-A2"]["answer"] == "21"
    assert [x[0] for x in qmap["s2scv4t10-p2-B1"]["answer"]] == ["S", "P", "T", "R", "Q", "U"]
    assert qmap["s2scv4t10-p3-A1"]["answer"].startswith("B")
    assert qmap["s2scv4t10-p3-A2"]["answer"].startswith("C")
    assert qmap["s2scv4t10-p3-A3"]["answer"].startswith("D")
    assert qmap["s2scv4t10-p3-A4"]["answer"].startswith("D")
    assert qmap["s2scv4t10-p3-A5"]["answer"].startswith("A")
    assert [c["answers"][0] for c in qmap["s2scv4t10-p4-Ba"]["rows"][0]["cells"]] == ["1", "2", "6"]
    assert qmap["s2scv4t10-p4-Bb"]["segments"][1]["answer"] == "相反"
    assert qmap["s2scv4t10-p4-Bc"]["answer"].startswith("Q")
    print(f"[VERIFY OK] {META['id']}: {len(PAGES)} pages, {total_q} questions verified against official keys.")
