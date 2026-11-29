# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 SC V4 Topic 9: 地球 (All 24 Workbook Pages)."""


def _svg_water_sources_grid():
    """S04 水 A: 6 种天然水源插图（1泉眼 2湖泊 3河流 4海 5水井 6雨）。"""
    scenes = [
        ("1", "泉水从地下石头间涌出", "#0284c7",
         '<rect x="6" y="40" width="128" height="36" fill="#bae6fd"/>'
         '<path d="M40,42 Q70,22 100,42 Z" fill="#94a3b8"/>'
         '<path d="M70,48 Q64,28 56,36 M70,48 Q70,22 70,34 M70,48 Q76,28 84,36" fill="none" stroke="#0284c7" stroke-width="2.6" stroke-linecap="round"/>'
         '<ellipse cx="70" cy="56" rx="28" ry="8" fill="none" stroke="#0369a1" stroke-width="1.6"/>'),
        ("2", "四周被陆地和群山环绕的静水", "#0d9488",
         '<path d="M6,34 L36,16 L70,28 L104,14 L134,34 L134,76 L6,76 Z" fill="#bbf7d0"/>'
         '<ellipse cx="70" cy="54" rx="46" ry="16" fill="#38bdf8" stroke="#0369a1" stroke-width="1.6"/>'
         '<line x1="48" y1="52" x2="66" y2="52" stroke="#e0f2fe" stroke-width="1.6"/>'
         '<line x1="74" y1="58" x2="92" y2="58" stroke="#e0f2fe" stroke-width="1.6"/>'),
        ("3", "蜿蜒流过山间与草地的水道", "#2563eb",
         '<rect x="6" y="14" width="128" height="62" fill="#dcfce7"/>'
         '<path d="M88,14 C72,30 102,42 54,54 C30,60 40,70 28,76 L58,76 C68,66 64,60 84,52 C118,40 94,28 104,14 Z" fill="#38bdf8" stroke="#0284c7" stroke-width="1.5"/>'),
        ("4", "一望无际有椰树沙滩与波浪的咸水", "#0369a1",
         '<rect x="6" y="14" width="128" height="32" fill="#e0f2fe"/>'
         '<rect x="6" y="44" width="128" height="32" fill="#0ea5e9"/>'
         '<path d="M6,44 Q38,40 52,58 L6,58 Z" fill="#fde68a"/>'
         '<line x1="22" y1="46" x2="26" y2="24" stroke="#78350f" stroke-width="3"/>'
         '<path d="M26,24 Q14,20 12,28 M26,24 Q36,18 40,26 M26,24 Q24,14 32,16" fill="none" stroke="#15803d" stroke-width="2.4"/>'
         '<path d="M62,56 Q72,50 82,56 T102,56 T122,56" fill="none" stroke="#e0f2fe" stroke-width="2"/>'),
        ("5", "砖石砌成并有滑轮吊桶的深井", "#475569",
         '<rect x="6" y="54" width="128" height="22" fill="#dcfce7"/>'
         '<rect x="44" y="46" width="52" height="24" rx="4" fill="#cbd5e1" stroke="#334155" stroke-width="1.8"/>'
         '<ellipse cx="70" cy="46" rx="26" ry="6" fill="#38bdf8" stroke="#334155" stroke-width="1.8"/>'
         '<line x1="48" y1="46" x2="48" y2="24" stroke="#78350f" stroke-width="3"/>'
         '<line x1="92" y1="46" x2="92" y2="24" stroke="#78350f" stroke-width="3"/>'
         '<polygon points="38,26 70,12 102,26" fill="#b45309"/>'
         '<line x1="70" y1="26" x2="70" y2="42" stroke="#334155" stroke-width="1.8"/>'),
        ("6", "乌云密布、水滴从天而降", "#6366f1",
         '<rect x="6" y="14" width="128" height="62" fill="#f1f5f9"/>'
         '<path d="M34,36 A12,12 0 0,1 54,26 A15,15 0 0,1 84,26 A12,12 0 0,1 104,36 Z" fill="#94a3b8" stroke="#475569" stroke-width="1.6"/>'
         + "".join(f'<line x1="{36 + i * 13}" y1="44" x2="{31 + i * 13}" y2="62" stroke="#2563eb" stroke-width="2" stroke-linecap="round"/>' for i in range(6))),
    ]
    out = []
    for idx, (num, cap, col, art) in enumerate(scenes):
        r, c = idx // 3, idx % 3
        x, y = 10 + c * 156, 10 + r * 102
        out.append(
            f'<g transform="translate({x},{y})">'
            f'<rect x="0" y="0" width="146" height="94" rx="10" fill="#fff" stroke="{col}" stroke-width="1.6"/>'
            f'{art}'
            f'<circle cx="15" cy="15" r="10" fill="{col}"/>'
            f'<text x="15" y="19" text-anchor="middle" font-size="11" font-weight="900" fill="#fff">{num}</text>'
            f'<text x="73" y="88" text-anchor="middle" font-size="9" font-weight="700" fill="#334155">{cap}</text>'
            f'</g>'
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 478 214" class="wb-svg" style="max-width:520px;" aria-label="六种天然水源图">'
        '<rect x="2" y="2" width="474" height="210" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>'
        + "".join(out)
        + "</svg>"
    )


def _svg_water_flow_4circles():
    """S05 水 B: 河流、高山、山谷、海 四幅圆图。"""
    items = [
        ("河流", "宽阔河道流过山间",
         '<path d="M6,42 L30,16 L54,40 L76,18 L94,42 L94,86 L6,86 Z" fill="#bbf7d0"/>'
         '<path d="M52,32 C38,48 68,58 32,84 L54,84 C78,60 54,48 62,32 Z" fill="#38bdf8"/>'),
        ("高山（已标 1）", "雨水落在最高山峰",
         '<path d="M6,84 L32,34 L54,54 L72,26 L94,84 Z" fill="#86efac" stroke="#166534" stroke-width="1.4"/>'
         '<path d="M28,22 A8,8 0 0,1 44,16 A10,10 0 0,1 66,18 A8,8 0 0,1 74,26 L28,26 Z" fill="#64748b"/>'
         '<line x1="40" y1="28" x2="38" y2="38" stroke="#2563eb" stroke-width="1.8"/>'
         '<line x1="52" y1="28" x2="50" y2="40" stroke="#2563eb" stroke-width="1.8"/>'
         '<line x1="62" y1="28" x2="60" y2="36" stroke="#2563eb" stroke-width="1.8"/>'),
        ("山谷", "溪水沿两山之间流下",
         '<path d="M6,30 L42,46 L6,84 Z" fill="#86efac"/><path d="M94,30 L58,46 L94,84 Z" fill="#86efac"/>'
         '<path d="M46,38 C42,56 58,64 42,84 L58,84 C70,64 56,56 54,38 Z" fill="#38bdf8"/>'),
        ("海", "河水最终汇入最低处大海",
         '<path d="M6,44 L36,24 L64,34 L94,20 L94,54 L6,54 Z" fill="#bbf7d0"/>'
         '<rect x="6" y="52" width="88" height="34" fill="#0ea5e9"/>'
         '<path d="M52,32 C54,42 46,48 42,54 L56,54 C60,46 62,40 60,32 Z" fill="#38bdf8"/>'
         '<path d="M18,68 Q28,64 38,68 T58,68 T78,68" fill="none" stroke="#e0f2fe" stroke-width="2"/>'),
    ]
    out = []
    for i, (title, sub, art) in enumerate(items):
        x = 12 + i * 116
        out.append(
            f'<g transform="translate({x},8)">'
            f'<clipPath id="wfclip{i}"><circle cx="50" cy="48" r="42"/></clipPath>'
            f'<circle cx="50" cy="48" r="44" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>'
            f'<g clip-path="url(#wfclip{i})">{art}</g>'
            f'<text x="50" y="106" text-anchor="middle" font-size="11.5" font-weight="900" fill="#0f172a">{title}</text>'
            f'<text x="50" y="120" text-anchor="middle" font-size="8.8" font-weight="700" fill="#475569">{sub}</text>'
            f'</g>'
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 476 134" class="wb-svg" style="max-width:500px;" aria-label="地球表面水流动顺序图">'
        '<rect x="2" y="2" width="472" height="130" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>'
        + "".join(out)
        + "</svg>"
    )


def _svg_water_cycle_labels(labels_map, title="自然界中水的循环"):
    """Reusable crisp water cycle SVG with custom callout tags (e.g. P/Q/R/S/T)."""
    p_lbl = labels_map.get("cloud", "P")
    q_lbl = labels_map.get("rain", "Q")
    r_lbl = labels_map.get("river", "R")
    s_lbl = labels_map.get("sea", "S")
    t_lbl = labels_map.get("vapor", "T")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 230" class="wb-svg" style="max-width:490px;" aria-label="{title}">'
        '<rect x="2" y="2" width="476" height="226" rx="14" fill="#f0f9ff" stroke="#7dd3fc" stroke-width="1.8"/>'
        # Sun
        '<circle cx="54" cy="44" r="18" fill="#facc15" stroke="#eab308" stroke-width="2"/>'
        '<path d="M54,18 L54,10 M54,70 L54,78 M28,44 L20,44 M80,44 L88,44 M36,26 L30,20 M72,62 L78,68 M72,26 L78,20 M36,62 L30,68" stroke="#f59e0b" stroke-width="2.2" stroke-linecap="round"/>'
        # Left cloud
        '<path d="M108,68 A16,16 0 0,1 136,52 A20,20 0 0,1 174,52 A16,16 0 0,1 196,68 Z" fill="#ffffff" stroke="#64748b" stroke-width="2"/>'
        # Right rain cloud
        '<path d="M300,72 A16,16 0 0,1 328,54 A22,22 0 0,1 372,54 A16,16 0 0,1 400,72 Z" fill="#94a3b8" stroke="#475569" stroke-width="2"/>'
        # Arrow cloud -> rain cloud
        '<path d="M206,58 L286,58" stroke="#0f172a" stroke-width="3" stroke-linecap="round"/>'
        '<polygon points="286,52 298,58 286,64" fill="#0f172a"/>'
        # Evaporation arrows up
        '<path d="M126,154 Q120,132 126,112 Q132,96 126,82" fill="none" stroke="#0284c7" stroke-width="2" stroke-dasharray="4,3"/>'
        '<path d="M156,154 Q150,132 156,112 Q162,96 156,82" fill="none" stroke="#0284c7" stroke-width="2" stroke-dasharray="4,3"/>'
        '<path d="M180,154 Q174,132 180,112 Q186,96 180,82" fill="none" stroke="#0284c7" stroke-width="2" stroke-dasharray="4,3"/>'
        '<path d="M154,132 L154,94" stroke="#0f172a" stroke-width="3"/><polygon points="148,96 154,84 160,96" fill="#0f172a"/>'
        # Rain drops
        + "".join(f'<line x1="{316 + i * 14}" y1="78" x2="{310 + i * 14}" y2="112" stroke="#2563eb" stroke-width="2" stroke-dasharray="5,4"/>' for i in range(6))
        + '<path d="M354,82 L354,114" stroke="#0f172a" stroke-width="3"/><polygon points="348,112 354,124 360,112" fill="#0f172a"/>'
        # Mountains & Land & Sea
        '<path d="M220,164 L298,118 L348,144 L404,104 L468,164 L468,220 L220,220 Z" fill="#bbf7d0" stroke="#15803d" stroke-width="1.6"/>'
        '<rect x="12" y="162" width="234" height="58" rx="6" fill="#38bdf8" stroke="#0284c7" stroke-width="1.6"/>'
        # River flowing from mountains to sea
        '<path d="M388,136 C366,152 374,166 322,174 C282,180 264,174 236,184 L236,198 C272,190 296,194 338,184 C384,174 388,154 398,136 Z" fill="#0ea5e9"/>'
        '<path d="M340,180 L256,188" stroke="#0f172a" stroke-width="3"/><polygon points="258,182 246,189 259,194" fill="#0f172a"/>'
        # Label badges
        f'<rect x="192" y="18" width="54" height="24" rx="8" fill="#fff" stroke="#2563eb" stroke-width="2"/>'
        f'<text x="219" y="34" text-anchor="middle" font-size="12" font-weight="900" fill="#1d4ed8">{p_lbl}</text>'
        f'<rect x="234" y="88" width="54" height="24" rx="8" fill="#fff" stroke="#2563eb" stroke-width="2"/>'
        f'<text x="261" y="104" text-anchor="middle" font-size="12" font-weight="900" fill="#1d4ed8">{q_lbl}</text>'
        f'<rect x="278" y="194" width="58" height="24" rx="8" fill="#fff" stroke="#0d9488" stroke-width="2"/>'
        f'<text x="307" y="210" text-anchor="middle" font-size="12" font-weight="900" fill="#0f766e">{r_lbl}</text>'
        f'<rect x="46" y="180" width="54" height="24" rx="8" fill="#fff" stroke="#0284c7" stroke-width="2"/>'
        f'<text x="73" y="196" text-anchor="middle" font-size="12" font-weight="900" fill="#0369a1">{s_lbl}</text>'
        f'<rect x="20" y="102" width="62" height="24" rx="8" fill="#fff" stroke="#7c3aed" stroke-width="2"/>'
        f'<text x="51" y="118" text-anchor="middle" font-size="12" font-weight="900" fill="#6d28d9">{t_lbl}</text>'
        '</svg>'
    )


def _svg_breathing_scene():
    """S07 空气 A: 生物呼吸图（实线→吸入氧气；虚线⇢排出二氧化碳）。"""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 490 220" class="wb-svg" style="max-width:500px;" aria-label="生物呼吸吸入与排出气体图">'
        '<defs>'
        '<marker id="brSolid" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#059669"/></marker>'
        '<marker id="brDash" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#dc2626"/></marker>'
        '</defs>'
        '<rect x="2" y="2" width="486" height="216" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>'
        '<rect x="14" y="10" width="462" height="24" rx="6" fill="#eff6ff"/>'
        '<text x="245" y="26" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1e3a8a">图例：实线箭头 (→ 绿色) = 吸入气体 ｜ 虚线箭头 (⇢ 红色) = 排出气体</text>'
        # Boy
        '<circle cx="152" cy="76" r="18" fill="#fed7aa" stroke="#334155" stroke-width="1.8"/>'
        '<rect x="136" y="96" width="32" height="44" rx="8" fill="#93c5fd" stroke="#334155" stroke-width="1.8"/>'
        '<text x="152" y="156" text-anchor="middle" font-size="11" font-weight="800" fill="#1e293b">男孩（人类）</text>'
        # 1: Boy inhales (solid ->)
        '<rect x="198" y="42" width="56" height="24" rx="8" fill="#ecfdf5" stroke="#059669" stroke-width="1.8"/>'
        '<text x="226" y="58" text-anchor="middle" font-size="12" font-weight="900" fill="#065f46">① 吸入</text>'
        '<path d="M214,66 Q192,76 174,76" fill="none" stroke="#059669" stroke-width="2.4" marker-end="url(#brSolid)"/>'
        # 2: Boy exhales (dashed -->)
        '<rect x="30" y="64" width="66" height="24" rx="8" fill="#fef2f2" stroke="#dc2626" stroke-width="1.8"/>'
        '<text x="63" y="80" text-anchor="middle" font-size="12" font-weight="900" fill="#991b1b">② 排出</text>'
        '<path d="M134,76 Q116,76 100,76" fill="none" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="5,3" marker-end="url(#brDash)"/>'
        # Goat
        '<ellipse cx="378" cy="100" rx="28" ry="18" fill="#e2e8f0" stroke="#334155" stroke-width="1.8"/>'
        '<circle cx="344" cy="88" r="12" fill="#e2e8f0" stroke="#334155" stroke-width="1.8"/>'
        '<text x="378" y="134" text-anchor="middle" font-size="11" font-weight="800" fill="#1e293b">山羊（动物）</text>'
        # 3: Goat exhales (dashed -->)
        '<rect x="228" y="102" width="68" height="24" rx="8" fill="#fef2f2" stroke="#dc2626" stroke-width="1.8"/>'
        '<text x="262" y="118" text-anchor="middle" font-size="12" font-weight="900" fill="#991b1b">③ 排出</text>'
        '<path d="M332,88 Q304,90 296,102" fill="none" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="5,3" marker-end="url(#brDash)"/>'
        # Pond & Fish
        '<ellipse cx="390" cy="184" rx="76" ry="24" fill="#bae6fd" stroke="#0284c7" stroke-width="1.8"/>'
        '<ellipse cx="392" cy="184" rx="16" ry="9" fill="#f97316" stroke="#9a3412" stroke-width="1.5"/>'
        '<text x="434" y="188" font-size="10.5" font-weight="800" fill="#0369a1">鱼儿</text>'
        # 4: Fish exhales (dashed -->)
        '<rect x="276" y="148" width="68" height="24" rx="8" fill="#fef2f2" stroke="#dc2626" stroke-width="1.8"/>'
        '<text x="310" y="164" text-anchor="middle" font-size="12" font-weight="900" fill="#991b1b">④ 排出</text>'
        '<path d="M376,180 Q358,176 346,164" fill="none" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="5,3" marker-end="url(#brDash)"/>'
        # Sunflower in pot
        '<polygon points="44,174 84,174 78,204 50,204" fill="#b45309"/>'
        '<line x1="64" y1="174" x2="64" y2="132" stroke="#15803d" stroke-width="4"/>'
        '<circle cx="64" cy="126" r="14" fill="#facc15" stroke="#ca8a04" stroke-width="2"/>'
        '<circle cx="64" cy="126" r="6" fill="#78350f"/>'
        '<text x="64" y="216" text-anchor="middle" font-size="10.5" font-weight="800" fill="#166534">植物</text>'
        # 5: Plant inhales (solid ->)
        '<rect x="116" y="184" width="68" height="24" rx="8" fill="#ecfdf5" stroke="#059669" stroke-width="1.8"/>'
        '<text x="150" y="200" text-anchor="middle" font-size="12" font-weight="900" fill="#065f46">⑤ 吸入</text>'
        '<path d="M116,192 Q92,184 74,158" fill="none" stroke="#059669" stroke-width="2.4" marker-end="url(#brSolid)"/>'
        # 6: Plant exhales (dashed -->)
        '<rect x="148" y="156" width="68" height="24" rx="8" fill="#fef2f2" stroke="#dc2626" stroke-width="1.8"/>'
        '<text x="182" y="172" text-anchor="middle" font-size="12" font-weight="900" fill="#991b1b">⑥ 排出</text>'
        '<path d="M76,144 Q112,148 146,164" fill="none" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="5,3" marker-end="url(#brDash)"/>'
        '</svg>'
    )


def _svg_wind_bar_chart_q2():
    """S10 B2: 情况 P/Q/R 与条形统计图 (a) vs (b)。"""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 218" class="wb-svg" style="max-width:490px;" aria-label="风力大小三种情况与条形统计图">'
        '<rect x="2" y="2" width="476" height="214" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>'
        # Top row: P, Q, R
        '<rect x="14" y="12" width="142" height="66" rx="8" fill="#fff" stroke="#64748b"/>'
        '<text x="26" y="28" font-size="12" font-weight="900" fill="#0284c7">P</text>'
        '<text x="85" y="46" text-anchor="middle" font-size="11" font-weight="800" fill="#1e293b">🍃 微风轻拂</text>'
        '<text x="85" y="64" text-anchor="middle" font-size="9.5" fill="#475569">小孩张臂感受微风</text>'
        '<rect x="169" y="12" width="142" height="66" rx="8" fill="#fff" stroke="#dc2626" stroke-width="1.8"/>'
        '<text x="181" y="28" font-size="12" font-weight="900" fill="#dc2626">Q</text>'
        '<text x="240" y="46" text-anchor="middle" font-size="11" font-weight="800" fill="#991b1b">🌪️ 强风/飓风</text>'
        '<text x="240" y="64" text-anchor="middle" font-size="9.5" fill="#475569">吹弯椰树、卷起汽车</text>'
        '<rect x="324" y="12" width="142" height="66" rx="8" fill="#fff" stroke="#0d9488"/>'
        '<text x="336" y="28" font-size="12" font-weight="900" fill="#0d9488">R</text>'
        '<text x="395" y="46" text-anchor="middle" font-size="11" font-weight="800" fill="#1e293b">🪁 放风筝中风</text>'
        '<text x="395" y="64" text-anchor="middle" font-size="9.5" fill="#475569">风力足以托起风筝</text>'
        # Chart (a)
        '<text x="36" y="102" font-size="12" font-weight="900" fill="#1d4ed8">(a) 风力</text>'
        '<line x1="48" y1="108" x2="48" y2="192" stroke="#334155" stroke-width="2"/>'
        '<line x1="48" y1="192" x2="206" y2="192" stroke="#334155" stroke-width="2"/>'
        '<rect x="66" y="172" width="28" height="20" fill="#93c5fd" stroke="#1d4ed8"/>'
        '<rect x="112" y="116" width="28" height="76" fill="#3b82f6" stroke="#1d4ed8"/>'
        '<rect x="158" y="152" width="28" height="40" fill="#60a5fa" stroke="#1d4ed8"/>'
        '<text x="80" y="206" text-anchor="middle" font-size="11" font-weight="800">P</text>'
        '<text x="126" y="206" text-anchor="middle" font-size="11" font-weight="800">Q</text>'
        '<text x="172" y="206" text-anchor="middle" font-size="11" font-weight="800">R</text>'
        # Chart (b)
        '<text x="268" y="102" font-size="12" font-weight="900" fill="#1d4ed8">(b) 风力</text>'
        '<line x1="280" y1="108" x2="280" y2="192" stroke="#334155" stroke-width="2"/>'
        '<line x1="280" y1="192" x2="438" y2="192" stroke="#334155" stroke-width="2"/>'
        '<rect x="298" y="172" width="28" height="20" fill="#93c5fd" stroke="#1d4ed8"/>'
        '<rect x="344" y="152" width="28" height="40" fill="#60a5fa" stroke="#1d4ed8"/>'
        '<rect x="390" y="116" width="28" height="76" fill="#3b82f6" stroke="#1d4ed8"/>'
        '<text x="312" y="206" text-anchor="middle" font-size="11" font-weight="800">P</text>'
        '<text x="358" y="206" text-anchor="middle" font-size="11" font-weight="800">Q</text>'
        '<text x="404" y="206" text-anchor="middle" font-size="11" font-weight="800">R</text>'
        '</svg>'
    )


def _svg_panorama_5sources():
    """S11 第9课 A: 全景自然山水图（1雨 2河流 3泉眼 4湖泊 5海）。"""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 226" class="wb-svg" style="max-width:500px;" aria-label="全景天然水源标号图">'
        '<rect x="2" y="2" width="476" height="222" rx="12" fill="#f0f9ff" stroke="#7dd3fc"/>'
        # Mountains
        '<path d="M10,126 L98,74 L178,108 L268,54 L360,92 L468,66 L468,180 L10,180 Z" fill="#bbf7d0" stroke="#15803d" stroke-width="1.5"/>'
        # Cloud & Rain (1)
        '<path d="M186,44 A14,14 0 0,1 210,30 A18,18 0 0,1 244,32 A14,14 0 0,1 262,44 Z" fill="#cbd5e1" stroke="#475569" stroke-width="1.8"/>'
        + "".join(f'<line x1="{196 + i * 11}" y1="48" x2="{192 + i * 11}" y2="80" stroke="#2563eb" stroke-width="1.8" stroke-dasharray="4,3"/>' for i in range(6))
        # River down mountain (2) -> Spring pool (3) -> Sea (5)
        + '<path d="M236,78 C222,94 246,104 228,124" fill="none" stroke="#0ea5e9" stroke-width="6" stroke-linecap="round"/>'
        '<ellipse cx="228" cy="136" rx="28" ry="11" fill="#38bdf8" stroke="#0369a1" stroke-width="1.8"/>'
        '<path d="M228,136 Q224,122 220,128 M228,136 Q228,118 228,126 M228,136 Q232,122 236,128" fill="none" stroke="#0284c7" stroke-width="2"/>'
        '<path d="M222,146 C206,164 218,176 196,192 L222,192 C236,174 230,162 236,146 Z" fill="#38bdf8"/>'
        # Lake (4) on right
        '<ellipse cx="364" cy="152" rx="54" ry="18" fill="#38bdf8" stroke="#0369a1" stroke-width="1.8"/>'
        # Sea (5) at bottom
        '<path d="M10,174 Q140,186 260,196 T468,204 L468,220 L10,220 Z" fill="#0284c7"/>'
        # Numbered callouts 1-5
        '<rect x="64" y="48" width="76" height="24" rx="8" fill="#fff" stroke="#2563eb" stroke-width="2"/>'
        '<text x="102" y="64" text-anchor="middle" font-size="11.5" font-weight="900" fill="#1d4ed8">1（天空降水）</text>'
        '<line x1="140" y1="60" x2="192" y2="60" stroke="#1d4ed8" stroke-width="1.6"/>'
        '<rect x="292" y="76" width="84" height="24" rx="8" fill="#fff" stroke="#2563eb" stroke-width="2"/>'
        '<text x="334" y="92" text-anchor="middle" font-size="11.5" font-weight="900" fill="#1d4ed8">2（山间流动）</text>'
        '<line x1="292" y1="88" x2="238" y2="96" stroke="#1d4ed8" stroke-width="1.6"/>'
        '<rect x="78" y="106" width="84" height="24" rx="8" fill="#fff" stroke="#0d9488" stroke-width="2"/>'
        '<text x="120" y="122" text-anchor="middle" font-size="11.5" font-weight="900" fill="#0f766e">3（地下涌水）</text>'
        '<line x1="162" y1="118" x2="206" y2="134" stroke="#0f766e" stroke-width="1.6"/>'
        '<rect x="316" y="178" width="96" height="24" rx="8" fill="#fff" stroke="#0d9488" stroke-width="2"/>'
        '<text x="364" y="194" text-anchor="middle" font-size="11.5" font-weight="900" fill="#0f766e">4（陆地围水）</text>'
        '<line x1="364" y1="178" x2="364" y2="162" stroke="#0f766e" stroke-width="1.6"/>'
        '<rect x="74" y="192" width="96" height="24" rx="8" fill="#fff" stroke="#0369a1" stroke-width="2"/>'
        '<text x="122" y="208" text-anchor="middle" font-size="11.5" font-weight="900" fill="#0369a1">5（广阔咸水）</text>'
        '</svg>'
    )


def _svg_river_qrs():
    """S23 评估 9 A5: 河流三部分 Q（最高）、R（中游）、S（最低）。"""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 156" class="wb-svg wb-svg-xs" style="max-width:320px;" aria-label="河流 Q R S 示意图">'
        '<rect x="2" y="2" width="316" height="152" rx="12" fill="#f0fdf4" stroke="#86efac"/>'
        '<path d="M18,22 L120,46 L18,144 Z" fill="#bbf7d0" stroke="#15803d" stroke-width="1.4"/>'
        '<path d="M302,22 L200,46 L302,144 Z" fill="#bbf7d0" stroke="#15803d" stroke-width="1.4"/>'
        '<path d="M154,26 C158,56 138,76 160,104 C174,122 142,136 146,148 L174,148 C178,132 198,120 180,98 C162,74 176,54 166,26 Z" fill="#38bdf8" stroke="#0284c7" stroke-width="1.6"/>'
        '<circle cx="160" cy="36" r="5" fill="#dc2626"/>'
        '<rect x="184" y="22" width="92" height="22" rx="6" fill="#fff" stroke="#dc2626" stroke-width="1.6"/>'
        '<text x="230" y="37" text-anchor="middle" font-size="11" font-weight="900" fill="#dc2626">Q（最高处）</text>'
        '<circle cx="162" cy="80" r="5" fill="#d97706"/>'
        '<rect x="70" y="68" width="60" height="22" rx="6" fill="#fff" stroke="#d97706" stroke-width="1.6"/>'
        '<text x="100" y="83" text-anchor="middle" font-size="11" font-weight="900" fill="#b45309">R（中段）</text>'
        '<circle cx="158" cy="130" r="5" fill="#2563eb"/>'
        '<rect x="64" y="118" width="76" height="22" rx="6" fill="#fff" stroke="#2563eb" stroke-width="1.6"/>'
        '<text x="102" y="133" text-anchor="middle" font-size="11" font-weight="900" fill="#1d4ed8">S（最低处）</text>'
        '</svg>'
    )


def _svg_cycle_xy():
    """S09 全能备考区 A2: 水循环图 1 (云 → X → 海水 → Y → 小水滴 → 云)。"""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 154" class="wb-svg wb-svg-xs" style="max-width:350px;" aria-label="水循环简图1">'
        '<defs><marker id="cyarr" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 Z" fill="#1e293b"/></marker></defs>'
        '<rect x="2" y="2" width="356" height="150" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>'
        '<rect x="145" y="14" width="70" height="28" rx="10" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>'
        '<text x="180" y="33" text-anchor="middle" font-size="13" font-weight="900" fill="#0369a1">云</text>'
        '<rect x="256" y="62" width="66" height="28" rx="10" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>'
        '<text x="289" y="81" text-anchor="middle" font-size="14" font-weight="900" fill="#b45309">X</text>'
        '<rect x="196" y="112" width="76" height="28" rx="10" fill="#dbeafe" stroke="#2563eb" stroke-width="1.8"/>'
        '<text x="234" y="131" text-anchor="middle" font-size="13" font-weight="900" fill="#1d4ed8">海水</text>'
        '<rect x="86" y="112" width="66" height="28" rx="10" fill="#ede9fe" stroke="#7c3aed" stroke-width="2"/>'
        '<text x="119" y="131" text-anchor="middle" font-size="14" font-weight="900" fill="#6d28d9">Y</text>'
        '<rect x="34" y="62" width="76" height="28" rx="10" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>'
        '<text x="72" y="81" text-anchor="middle" font-size="13" font-weight="900" fill="#0369a1">小水滴</text>'
        '<line x1="216" y1="32" x2="262" y2="58" stroke="#1e293b" stroke-width="2" marker-end="url(#cyarr)"/>'
        '<line x1="274" y1="90" x2="254" y2="108" stroke="#1e293b" stroke-width="2" marker-end="url(#cyarr)"/>'
        '<line x1="194" y1="126" x2="156" y2="126" stroke="#1e293b" stroke-width="2" marker-end="url(#cyarr)"/>'
        '<line x1="104" y1="110" x2="84" y2="92" stroke="#1e293b" stroke-width="2" marker-end="url(#cyarr)"/>'
        '<line x1="94" y1="60" x2="142" y2="34" stroke="#1e293b" stroke-width="2" marker-end="url(#cyarr)"/>'
        '</svg>'
    )


def _svg_table_waterfall_flow():
    """S10 B1: 情况 X（桌面打翻水杯）与情况 Y（山间瀑布）。"""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 156" class="wb-svg" style="max-width:470px;" aria-label="水流方向 X 与 Y">'
        '<rect x="2" y="2" width="456" height="152" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>'
        # X: Table with spilled cup
        '<rect x="18" y="16" width="202" height="124" rx="10" fill="#fff" stroke="#2563eb" stroke-width="1.6"/>'
        '<text x="32" y="34" font-size="12" font-weight="900" fill="#1d4ed8">情况 X：桌上打翻水杯</text>'
        '<polygon points="44,64 172,64 190,82 62,82" fill="#fde68a" stroke="#92400e" stroke-width="1.8"/>'
        '<line x1="58" y1="82" x2="58" y2="126" stroke="#92400e" stroke-width="4"/>'
        '<line x1="176" y1="82" x2="176" y2="126" stroke="#92400e" stroke-width="4"/>'
        '<rect x="70" y="54" width="28" height="14" rx="4" fill="#e2e8f0" stroke="#334155" stroke-width="1.6"/>'
        '<path d="M98,64 Q126,68 134,82 L134,116" fill="none" stroke="#0ea5e9" stroke-width="5" stroke-linecap="round"/>'
        '<ellipse cx="134" cy="126" rx="22" ry="6" fill="#38bdf8"/>'
        # Y: Waterfall
        '<rect x="240" y="16" width="202" height="124" rx="10" fill="#fff" stroke="#0d9488" stroke-width="1.6"/>'
        '<text x="254" y="34" font-size="12" font-weight="900" fill="#0f766e">情况 Y：山间瀑布</text>'
        '<path d="M254,126 L284,54 L330,54 L330,126 Z" fill="#86efac" stroke="#166534" stroke-width="1.4"/>'
        '<path d="M366,126 L366,54 L412,54 L430,126 Z" fill="#86efac" stroke="#166534" stroke-width="1.4"/>'
        '<rect x="330" y="54" width="36" height="62" fill="#38bdf8"/>'
        '<ellipse cx="348" cy="122" rx="46" ry="12" fill="#0ea5e9"/>'
        '</svg>'
    )


META = {
    "id": "s2-sc-v4-t9",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "SC",
    "subject_zh": "科学",
    "volume": "V4",
    "topic_num": 9,
    "title_zh": "单元 9：地球（水与空气）",
    "title_en": "Topic 9: Earth (Water & Air)",
    "subtitle": "CW Tuition Centre · S2 SC V4 完整互动练习册（第 1–24 页 · 含水循环与空气概念实验室）",
    "accent": "#2563eb",
    "accent_dark": "#1d4ed8",
    "accent_soft": "#eff6ff",
    "ui_lang": "zh",
    "sol_label": "🔬 科学解析",
    "drive_source_url": "https://drive.google.com/file/d/1UetJq0FURiZzClCaj8e5XlsnGz41DgGg/view",
    "lab_type": "s2_sc_lab",
    "lab_config": {
        "title": "单元 9 地球 · 水与空气思维导图",
        "cards": [
            {
                "group": "9.1 水",
                "icon": "💧",
                "term": "天然水源 (Sumber Air Semula Jadi)",
                "summary": "地球上的天然水源包括雨、河流、湖泊、海、泉眼（以及池塘、水井地下水）。",
                "example": "海水是咸的不能直接饮用；泉眼是地下水涌出地表形成的。",
            },
            {
                "group": "9.1 水",
                "icon": "⛰️",
                "term": "水流的方向",
                "summary": "在自然状态下，水总是从高处流向低处（高山 → 山谷 → 河流 → 大海）。",
                "example": "瀑布从山顶倾泻而下；打翻的水从桌面流向地面。",
            },
            {
                "group": "9.1 水",
                "icon": "☁️",
                "term": "自然界中水的循环",
                "summary": "太阳照射使水受热蒸发成水蒸气上升 → 遇冷凝聚成小水滴 → 聚集成云 → 云变重降落成雨 → 流回河流与大海。",
                "example": "水的循环形成云和雨，持续提供淡水并使环境保持凉爽。",
            },
            {
                "group": "9.1 水",
                "icon": "🚫",
                "term": "水流受阻与水源污染",
                "summary": "把垃圾丢进河里或排入工业污水会导致水流受阻、河水发臭、滋生蚊虫、水中生物死亡及闪电式水灾。",
                "example": "保持水源清洁：不乱丢垃圾入河、先过滤工业污水再排放。",
            },
            {
                "group": "9.2 空气",
                "icon": "🌬️",
                "term": "无处不在的空气",
                "summary": "空气是无色、看不见摸不着但能感受流动的气体混合物（含氧气、二氧化碳等），存在于周围环境、水里和土壤里。",
                "example": "人类、动物和植物都需要呼吸氧气；鱼儿呼吸水里的空气；动物呼出二氧化碳。",
            },
            {
                "group": "9.2 空气",
                "icon": "🪁",
                "term": "风的好处与坏处",
                "summary": "风就是流动的空气。风的好处：发电、使环境凉爽、吹干衣服、推动帆船、帮助植物传播种子、放风筝；强风坏处：摧毁房屋、吹倒树木与农作物、引起大浪。",
                "example": "风车和帆船利用风力操作；烧烤沙爹扇风能使炉火越来越大。",
            },
        ],
        "classify": {
            "title": "科学分类挑战：风的好处 vs 风的坏处",
            "instruction": "先点击上方分类箱，再把下方风带来的影响归入「好处」或「坏处」！",
            "groups": [
                {"id": "g0", "label": "😊 风的好处", "color": "#059669"},
                {"id": "g1", "label": "☹️ 风的坏处", "color": "#dc2626"},
            ],
            "items": [
                {"label": "🌀 推动风车来发电", "group": "g0"},
                {"label": "⛵ 推动帆船前进", "group": "g0"},
                {"label": "👕 吹干晾晒的衣服", "group": "g0"},
                {"label": "🏠 摧毁房屋与掀翻屋顶", "group": "g1"},
                {"label": "🌾 吹倒农作物造成损失", "group": "g1"},
                {"label": "🌳 吹倒大树阻碍交通", "group": "g1"},
            ],
        },
        "experiment": {
            "title": "互动科学实验观察台：地球的水循环与河流保护",
            "prompt": "点击切换不同的自然与环境情景，观察现象与科学结论！",
            "cases": [
                {
                    "label": "☀️ 太阳照射海面与河流",
                    "icon": "🌧️",
                    "status": "ok",
                    "result": "水受热变成水蒸气上升，遇冷凝聚成小水滴聚集成云，云变重形成雨降落并流回江海！",
                    "conclusion": "水的循环不断产生云和雨，让地球保持水源供给与环境凉爽。",
                },
                {
                    "label": "🌊 保持河道清洁与畅通",
                    "icon": "🐟",
                    "status": "ok",
                    "result": "河水顺畅地从高处流向低处，水质清澈无异味，鱼儿在富含空气的水中自由生活。",
                    "conclusion": "不乱丢垃圾与先过滤工业废水，才能保护天然水源与水中生物。",
                },
                {
                    "label": "🗑️ 往河流倾倒垃圾致水流受阻",
                    "icon": "🦟",
                    "status": "err",
                    "result": "河道被垃圾堵塞，积水发出恶臭、滋生蚊虫（孑孓），大雨时还引发闪电式水灾！",
                    "conclusion": "水流受阻会破坏生态环境并危害人类健康，必须定期清理河道垃圾。",
                },
            ],
        },
    },
    "modules": [
        {"id": "m1", "label": "Module 1 · 水与空气基础 & 全能备考（第 1–7 页）", "pages": [1, 2, 3, 4, 5, 6, 7]},
        {"id": "m2", "label": "Module 2 · 第 9 课强化练习（第 8–14 页）", "pages": [8, 9, 10, 11, 12, 13, 14]},
        {"id": "m3", "label": "Module 3 · 课本同步练习一 & 二（第 15–19 页）", "pages": [15, 16, 17, 18, 19]},
        {"id": "m4", "label": "Module 4 · 评估 9（第 20–24 页）", "pages": [20, 21, 22, 23, 24]},
    ],
}

PAGES = [
    # ===================== PAGE 1 (S04 水 A) =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 水（A 写出天然水源的名称）",
        "sections": [
            {
                "code": "A",
                "title": "写出以下天然水源的名称。[9.1.1 TP1]",
                "skill": "辨认地球上的天然水源",
                "stimulus": _svg_water_sources_grid(),
                "questions": [
                    {
                        "id": "s2scv4t9-p1-A1",
                        "num": "1–6",
                        "type": "word_bank",
                        "prompt": "观察上方编号 1 至 6 的天然水源插图，从词库中点选正确名称填入对应空格：",
                        "bank": ["泉眼", "海", "河流", "湖泊", "水井", "雨"],
                        "items": [
                            {"before": "图 1（泉水从地下岩石间涌出）：", "after": "", "answer": "泉眼"},
                            {"before": "图 2（四周被陆地群山环绕的静水）：", "after": "", "answer": "湖泊"},
                            {"before": "图 3（蜿蜒流过山间草地的水道）：", "after": "", "answer": "河流"},
                            {"before": "图 4（一望无际有椰树沙滩与波浪）：", "after": "", "answer": "海"},
                            {"before": "图 5（砖石砌成并有吊桶的深井）：", "after": "", "answer": "水井"},
                            {"before": "图 6（乌云中水滴从天降落）：", "after": "", "answer": "雨"},
                        ],
                        "solution": "1 泉眼、2 湖泊、3 河流、4 海、5 水井、6 雨。这些都是地球上的天然水源。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 2 (S05 水 B & C) =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 水（B 地球表面水流顺序 · C 水流受阻后果）",
        "sections": [
            {
                "code": "B",
                "title": "以 1 至 4，排列地球表面的水流动的顺序。接着，回答问题。[9.1.2 TP2 · 9.1.3 TP3 · KBAT]",
                "skill": "水从高处往低处流",
                "stimulus": _svg_water_flow_4circles(),
                "questions": [
                    {
                        "id": "s2scv4t9-p2-B1",
                        "num": "1",
                        "type": "data_table",
                        "prompt": "在表格中填入数字 <b>1 至 4</b>，表示地球表面水流动的先后顺序（提示：高山已标为 <b>1</b>）：",
                        "headers": ["项目", "河流", "高山", "山谷", "海"],
                        "rows": [
                            {
                                "label": "水流顺序（1–4）",
                                "cells": [
                                    {"answers": ["3"], "numeric": True},
                                    {"fixed": "1"},
                                    {"answers": ["2"], "numeric": True},
                                    {"answers": ["4"], "numeric": True},
                                ],
                            }
                        ],
                        "solution": "水从最高的高山（1）流经山谷（2），汇入河流（3），最后流向最低的海（4）。依次填入：3、1、2、4。",
                    },
                    {
                        "id": "s2scv4t9-p2-B2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "为什么你会这样排列？选出你的原因。",
                        "options": ["水会流动。", "水从高处往低处流。"],
                        "answer": "水从高处往低处流。",
                        "solution": "因为水在自然状态下总是从高处往低处流，所以水流依次经过高山 → 山谷 → 河流 → 海。",
                    },
                ],
            },
            {
                "code": "C",
                "title": "如果水的流动受阻，会有什么后果？连一连。[TP5]",
                "skill": "水流受阻对环境的危害",
                "questions": [
                    {
                        "id": "s2scv4t9-p2-C1",
                        "num": "1–3",
                        "type": "matching",
                        "prompt": "把左侧水流受阻的情景与右侧对应的后果连一连：",
                        "left": [
                            "1. 🗑️ 河道堆满腐烂垃圾与塑料袋，水面散发阵阵异味",
                            "2. 🦟 堵塞的沟渠积水里出现孑孓（蚊子幼虫）",
                            "3. 🐟 受污染与堵塞的河面漂浮着死鱼",
                        ],
                        "right": [
                            "(a) 成为蚊虫滋生与繁殖的温床",
                            "(b) 水源发出臭味",
                            "(c) 水里的动物不能生存",
                        ],
                        "answers": [1, 0, 2],
                        "solution": "1 → (b) 水源发出臭味；2 → (a) 成为蚊虫滋生与繁殖的温床；3 → (c) 水里的动物不能生存。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 3 (S06 水 D & E) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 水（D 水循环示意图 · E 排序水的循环）",
        "sections": [
            {
                "code": "D",
                "title": "填一填。[TP4]",
                "skill": "自然界中水的循环各环节名称",
                "stimulus": _svg_water_cycle_labels({"cloud": "P", "rain": "Q", "river": "R", "sea": "S", "vapor": "T"}),
                "questions": [
                    {
                        "id": "s2scv4t9-p3-D1",
                        "num": "P–T",
                        "type": "word_bank",
                        "prompt": "观察上方水循环图中的标记 P、Q、R、S、T，从词库中选出正确名称：",
                        "bank": ["水蒸气", "海", "云", "雨", "河流"],
                        "items": [
                            {"before": "<b>P</b>（天空中聚集的小水滴）：", "after": "", "answer": "云"},
                            {"before": "<b>Q</b>（乌云变重后从天空降落）：", "after": "", "answer": "雨"},
                            {"before": "<b>R</b>（流经山谷汇向大海的水道）：", "after": "", "answer": "河流"},
                            {"before": "<b>S</b>（广阔的咸水海域）：", "after": "", "answer": "海"},
                            {"before": "<b>T</b>（受热蒸发升上天空的气体）：", "after": "", "answer": "水蒸气"},
                        ],
                        "solution": "P：云；Q：雨；R：河流；S：海；T：水蒸气。",
                    },
                ],
            },
            {
                "code": "E",
                "title": "以 1 至 6，顺序排列水的循环。[9.1.4 TP4]",
                "skill": "水的循环六步完整顺序",
                "questions": [
                    {
                        "id": "s2scv4t9-p3-E1",
                        "num": "1–6",
                        "type": "data_table",
                        "prompt": "在表格右侧填入序号 <b>1 至 6</b>（第 2 行已标为 <b>1</b>）：",
                        "headers": ["水循环过程说明", "顺序（1–6）"],
                        "rows": [
                            {"label": "云朵里的小水滴太多太重了，降落到地面形成雨。", "cells": [{"answers": ["4"], "numeric": True}]},
                            {"label": "太阳的热能使地球表面的水蒸发。", "cells": [{"fixed": "1"}]},
                            {"label": "地球表面的水又流回大海。", "cells": [{"answers": ["6"], "numeric": True}]},
                            {"label": "水蒸气在天空中遇冷，凝聚成小水滴。", "cells": [{"answers": ["2"], "numeric": True}]},
                            {"label": "雨水流过高山，再流入河流。", "cells": [{"answers": ["5"], "numeric": True}]},
                            {"label": "许多的小水滴聚集在一起，就会形成云。", "cells": [{"answers": ["3"], "numeric": True}]},
                        ],
                        "solution": "由上至下依次为：4、1、6、2、5、3。完整流程：1 水蒸发 → 2 凝聚成小水滴 → 3 聚集成云 → 4 降落形成雨 → 5 流入河流 → 6 流回大海。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 4 (S07 空气 A & B) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 空气（A 生物呼吸的气体 · B 空气的性质）",
        "sections": [
            {
                "code": "A",
                "title": "在下图中写出生物呼吸时，所吸入（→）和排出（⇢）的气体。[9.2.1 TP1 · 9.2.2 TP2 · KBAT]",
                "skill": "生物呼吸时吸入氧气、排出二氧化碳",
                "stimulus": _svg_breathing_scene(),
                "questions": [
                    {
                        "id": "s2scv4t9-p4-A1",
                        "num": "1–6",
                        "type": "word_bank",
                        "allow_reuse": True,
                        "prompt": "根据图中的实线箭头（吸入 →）与虚线箭头（排出 ⇢），为 ① 至 ⑥ 选择「氧气」或「二氧化碳」（可重复使用）：",
                        "bank": ["氧气", "二氧化碳"],
                        "items": [
                            {"before": "① 男孩呼吸时<b>吸入（→）</b>的气体：", "after": "", "answer": "氧气"},
                            {"before": "② 男孩呼吸时<b>排出（⇢）</b>的气体：", "after": "", "answer": "二氧化碳"},
                            {"before": "③ 山羊呼吸时<b>排出（⇢）</b>的气体：", "after": "", "answer": "二氧化碳"},
                            {"before": "④ 池塘里鱼儿呼吸时<b>排出（⇢）</b>的气体：", "after": "", "answer": "二氧化碳"},
                            {"before": "⑤ 植物呼吸时<b>吸入（→）</b>的气体：", "after": "", "answer": "氧气"},
                            {"before": "⑥ 植物呼吸时<b>排出（⇢）</b>的气体：", "after": "", "answer": "二氧化碳"},
                        ],
                        "solution": "所有生物（人类、动物、植物）呼吸时都是吸入氧气（①、⑤），呼出/排出二氧化碳（②、③、④、⑥）。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "在正确的答案下画线。[9.2.3 TP3 · TP4]",
                "skill": "空气的组成、性质与存在位置",
                "questions": [
                    {
                        "id": "s2scv4t9-p4-B1",
                        "num": "1",
                        "type": "inline_choice",
                        "prompt": "选出正确的词语完成句子：",
                        "segments": ["空气是 ", {"options": ["白色", "没有颜色"], "answer": "没有颜色"}, " 的。"],
                        "solution": "空气是无色透明的，没有颜色。",
                    },
                    {
                        "id": "s2scv4t9-p4-B2",
                        "num": "2",
                        "type": "inline_choice",
                        "prompt": "选出正确的词语完成句子：",
                        "segments": ["空气流动时会产生 ", {"options": ["风", "水蒸气"], "answer": "风"}, " 。"],
                        "solution": "风就是流动的空气。",
                    },
                    {
                        "id": "s2scv4t9-p4-B3",
                        "num": "3",
                        "type": "inline_choice",
                        "prompt": "选出正确的词语完成句子：",
                        "segments": ["空气中 ", {"options": ["有不同的", "只有一种"], "answer": "有不同的"}, " 气体。"],
                        "solution": "空气是由氧气、二氧化碳等多种不同的气体组成的。",
                    },
                    {
                        "id": "s2scv4t9-p4-B4",
                        "num": "4",
                        "type": "inline_choice",
                        "prompt": "选出正确的词语完成句子：",
                        "segments": ["没有 ", {"options": ["土壤", "空气"], "answer": "空气"}, " ，所有的生物都无法生存。"],
                        "solution": "空气是所有生物必不可少的基本需求。",
                    },
                    {
                        "id": "s2scv4t9-p4-B5",
                        "num": "5",
                        "type": "inline_choice",
                        "prompt": "选出正确的词语完成句子：",
                        "segments": ["鱼儿靠 ", {"options": ["水里", "陆地上"], "answer": "水里"}, " 的空气呼吸。"],
                        "solution": "水里溶解有空气（氧气），鱼儿靠水里的空气呼吸。",
                    },
                    {
                        "id": "s2scv4t9-p4-B6",
                        "num": "6",
                        "type": "inline_choice",
                        "prompt": "选出正确的词语完成句子：",
                        "segments": ["土壤里的生物能生存，因为土壤里有 ", {"options": ["空气", "水"], "answer": "空气"}, " 。"],
                        "solution": "土壤的缝隙中含有空气，供蚯蚓等地下生物呼吸生存（官方答案：空气）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 5 (S08 空气 C, D, E) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 空气（C 风的好处与坏处 · D 连一连 · E 空气动力玩具）",
        "sections": [
            {
                "code": "C",
                "title": "把风带来的好处选 😊，坏处选 ☹️。[9.2.4 TP5]",
                "skill": "分辨风的好处与坏处",
                "questions": [
                    {
                        "id": "s2scv4t9-p5-C1",
                        "num": "1–3",
                        "type": "true_false_group",
                        "prompt": "判断以下三种情景属于风的好处（😊）还是坏处（☹️）：",
                        "labels": ["😊 好处", "☹️ 坏处"],
                        "statements": [
                            {"text": "图 1：🌪️ 狂风把大树吹倒折断", "answer": False},
                            {"text": "图 2：🌀 风吹动风力发电机转动来发电", "answer": True},
                            {"text": "图 3：🪁 小朋友利用风把风筝放飞上天空", "answer": True},
                        ],
                        "solution": "1 ☹️（狂风吹倒树木是坏处）；2 😊（风力发电是好处）；3 😊（放风筝是好处）。",
                    },
                ],
            },
            {
                "code": "D",
                "title": "根据以下情况，风带来了什么好处？选出正确的答案。[9.2.4 TP5]",
                "skill": "风在日常生活与自然中的用处",
                "questions": [
                    {
                        "id": "s2scv4t9-p5-D1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "👕 图 1：微风吹过晾在绳子上的湿衣服和毛巾，风带来了什么好处？",
                        "options": ["(a) 使衣服飞扬", "(b) 使衣服快干"],
                        "answer": "(b) 使衣服快干",
                        "solution": "流动的空气（风）能加快水分蒸发，使晾晒的衣服更快变干，选 (b)。",
                    },
                    {
                        "id": "s2scv4t9-p5-D2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "🌳 图 2：风吹过大树，把轻巧带翅的种子吹向远处，风带来了什么好处？",
                        "options": ["(a) 帮助植物传播种子", "(b) 让果实掉落"],
                        "answer": "(a) 帮助植物传播种子",
                        "solution": "风能把蒲公英、青龙木等植物的种子吹到远方，帮助植物传播种子，选 (a)。",
                    },
                ],
            },
            {
                "code": "E",
                "title": "哪一种玩具利用空气来移动？选出所有正确答案。[9.2.5 TP6]",
                "skill": "利用流动空气（风）原理操作的模型玩具",
                "questions": [
                    {
                        "id": "s2scv4t9-p5-E1",
                        "num": "1–3",
                        "type": "multi_select",
                        "prompt": "观察以下三种玩具，选出所有<b>利用空气（风）来移动</b>的玩具：",
                        "options": [
                            "1. 🚗 发条玩具车（旋转金属发条推动）",
                            "2. 🎡 纸风车（吹风使叶片旋转）",
                            "3. ⛵ 帆船小车（风吹鼓船帆推动前进）",
                        ],
                        "answers": [
                            "2. 🎡 纸风车（吹风使叶片旋转）",
                            "3. ⛵ 帆船小车（风吹鼓船帆推动前进）",
                        ],
                        "solution": "2（纸风车）和 3（帆船小车）都是利用流动的空气（风）推动而移动；1 发条车是利用发条弹力移动。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 6 (S09 全能备考区 A) =====================
    {
        "page": 6,
        "module": "m1",
        "title": "第 6 页 · 全能备考区（A 选择题 1–4）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。",
                "skill": "综合检测：天然水源、水循环、水源保护与水中的空气",
                "questions": [
                    {
                        "id": "s2scv4t9-p6-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "哪些是天然水源？<br><b>P</b> 湖泊　｜　<b>Q</b> 水龙头　｜　<b>R</b> 泉眼　｜　<b>S</b> 水蒸气",
                        "options": ["A P 和 Q", "B Q 和 S", "C R 和 S", "D P 和 R"],
                        "answer": "D P 和 R",
                        "solution": "湖泊（P）和泉眼（R）是天然水源；水龙头是人造供水装置，水蒸气是气态的水。因此选 D。",
                    },
                    {
                        "id": "s2scv4t9-p6-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": f"图 1 显示水的循环。哪项代表 <b>X</b> 和 <b>Y</b>？{_svg_cycle_xy()}",
                        "options": [
                            "A  X：雨，Y：河流",
                            "B  X：水蒸气，Y：雨",
                            "C  X：雨，Y：水蒸气",
                            "D  X：水蒸气，Y：河流",
                        ],
                        "answer": "C  X：雨，Y：水蒸气",
                        "solution": "云变重形成雨（X）落入海水，海水受热蒸发变成水蒸气（Y）遇冷成小水滴再聚集成云。因此选 C。",
                    },
                    {
                        "id": "s2scv4t9-p6-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "哪种情况与污染水源的行为<b>无关</b>？",
                        "options": [
                            "A 使用过量的农药",
                            "B 使用过量的洗衣粉",
                            "C 把垃圾丢入河里",
                            "D 浇花",
                        ],
                        "answer": "D 浇花",
                        "solution": "浇花不会污染水源；使用过量农药、洗衣粉以及往河里丢垃圾都会造成水源污染。因此选 D。",
                    },
                    {
                        "id": "s2scv4t9-p6-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "【KBAT】图 2 显示爸爸从夜市里买回来的金鱼（装在充有水并扎紧袋口的塑料袋中）。为什么金鱼没有死？",
                        "options": [
                            "A 阳光可以透过塑料袋",
                            "B 金鱼不需要空气",
                            "C 水里有食物",
                            "D 水里有空气",
                        ],
                        "answer": "D 水里有空气",
                        "solution": "水里含有溶解的空气（氧气），且塑料袋上方也充有空气，让金鱼能够呼吸生存。因此选 D。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 7 (S10 全能备考区 B) =====================
    {
        "page": 7,
        "module": "m1",
        "title": "第 7 页 · 全能备考区（B 水流动的方向 · 风力条形统计图）",
        "sections": [
            {
                "code": "B",
                "title": "回答问题。",
                "skill": "判断水流方向与解读风力条形统计图",
                "questions": [
                    {
                        "id": "s2scv4t9-p7-B1x",
                        "num": "1(X)",
                        "type": "choice",
                        "prompt": f"观察图 1 的<b>情况 X</b>（桌面打翻水杯），水流动的箭头方向应怎样画？{_svg_table_waterfall_flow()}",
                        "options": [
                            "⬇ 从桌面沿着桌边向下流往地面",
                            "⬆ 从地面向上流回桌面水杯里",
                            "⬅ 只停留在水杯里不会流动",
                        ],
                        "answer": "⬇ 从桌面沿着桌边向下流往地面",
                        "solution": "水从高处（桌面）往低处（地面）流，箭头应沿着桌面边缘向下指向地面。",
                    },
                    {
                        "id": "s2scv4t9-p7-B1y",
                        "num": "1(Y)",
                        "type": "choice",
                        "prompt": "观察图 1 的<b>情况 Y</b>（山间瀑布），水流动的箭头方向应怎样画？",
                        "options": [
                            "⬆ 从山脚溪流往上流回山顶",
                            "⬇ 从山顶高处顺着瀑布向下流往低处河床",
                            "↔ 在空中水平飘浮不落下",
                        ],
                        "answer": "⬇ 从山顶高处顺着瀑布向下流往低处河床",
                        "solution": "瀑布的水从高处的山顶向下流到低处的溪流与河床，箭头垂直/微弧向下。",
                    },
                    {
                        "id": "s2scv4t9-p7-B2",
                        "num": "2",
                        "type": "choice",
                        "prompt": f"【KBAT】图 2 显示三种情况，P、Q 和 R。哪个条形统计图正确地代表图 2 中风力的大小？{_svg_wind_bar_chart_q2()}",
                        "options": [
                            "(a)  Q 最高、R 次之、P 最低",
                            "(b)  R 最高、Q 次之、P 最低",
                        ],
                        "answer": "(a)  Q 最高、R 次之、P 最低",
                        "solution": "情况 Q 是强风把椰树吹弯、把汽车卷起，风力最大；R 放风筝风力中等；P 轻风微拂风力最小。因此选 (a)。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 8 (S11 第 9 课强化 A) =====================
    {
        "page": 8,
        "module": "m2",
        "title": "第 8 页 · 第 9 课强化（A 写出天然水源）",
        "sections": [
            {
                "code": "A",
                "title": "写出天然水源。[列出天然水源]",
                "skill": "在自然景观中识别五大天然水源",
                "stimulus": _svg_panorama_5sources(),
                "questions": [
                    {
                        "id": "s2scv4t9-p8-A1",
                        "num": "1–5",
                        "type": "word_bank",
                        "prompt": "观察全景山水图中的 1 至 5 号位置，从词库中选出对应的天然水源：",
                        "bank": ["海", "泉眼", "雨", "河流", "湖泊"],
                        "items": [
                            {"before": "标号 <b>1</b>（从云层降落到山间的水）：", "after": "", "answer": "雨"},
                            {"before": "标号 <b>2</b>（顺山坡流下的流动水道）：", "after": "", "answer": "河流"},
                            {"before": "标号 <b>3</b>（从地下岩缝涌出的水源）：", "after": "", "answer": "泉眼"},
                            {"before": "标号 <b>4</b>（右侧陆地环绕的平静水体）：", "after": "", "answer": "湖泊"},
                            {"before": "标号 <b>5</b>（底部一望无际的咸水海域）：", "after": "", "answer": "海"},
                        ],
                        "solution": "1 雨、2 河流、3 泉眼、4 湖泊、5 海。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 9 (S12 第 9 课强化 B) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 第 9 课强化（B 根据水流动的方向写出答案）",
        "sections": [
            {
                "code": "B",
                "title": "根据水流动的方向，写出答案。[描述水从高处往低处流动]",
                "skill": "用科学词汇描述自然界水流路径",
                "questions": [
                    {
                        "id": "s2scv4t9-p9-B1",
                        "num": "1–2",
                        "type": "word_bank",
                        "prompt": "从词库中点选正确词语，完成以下两题关于水流方向的说明：",
                        "bank": ["低", "小河", "低处", "大海", "高处"],
                        "items": [
                            {"before": "1. 下雨天，马路上的水往比较 ", "after": " 的路边流入水沟里。", "answer": "低"},
                            {"before": "　 水沟里的水会从 ", "after": " 流向", "answer": "高处"},
                            {"before": "　 → ", "after": " 。", "answer": "低处"},
                            {"before": "2. 山顶的小溪的水流向处于较低的 ", "after": " ，", "answer": "小河"},
                            {"before": "　 再流向 ", "after": " 。", "answer": "大海"},
                        ],
                        "solution": "1. 低、高处、低处；2. 小河、大海。水总是从高处流向低处。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 10 (S13 第 9 课强化 C) =====================
    {
        "page": 10,
        "module": "m2",
        "title": "第 10 页 · 第 9 课强化（C 顺序排列水的循环过程）",
        "sections": [
            {
                "code": "C",
                "title": "把代表答案的英文字母按顺序排列，完成自然界中水的循环过程。",
                "skill": "用代号 P–T 完整排列水循环过程",
                "stimulus": _svg_water_cycle_labels(
                    {"sea": "① 起点", "vapor": "② 高空冷凝", "cloud": "③ 聚集", "rain": "④ 降雨", "river": "⑤ 汇流"},
                    title="水的循环五步流程示意图",
                ),
                "questions": [
                    {
                        "id": "s2scv4t9-p10-C1",
                        "num": "C",
                        "type": "order",
                        "prompt": "按「① 海面受热蒸发 → ② 高空遇冷凝聚 → ③ 聚集成云 → ④ 形成雨水 → ⑤ 流入河流或大海」的顺序，点击排列 P、Q、R、S、T：",
                        "items": [
                            "P：许许多多的小水滴将会聚集成云。",
                            "Q：水蒸气升到高空中，遇冷会凝聚成小水滴。",
                            "R：雨水落到地面上，流入河流或大海。",
                            "S：地面和水源的水受热后成水蒸气，升上天空。",
                            "T：云越聚越重，最后形成雨水。",
                        ],
                        "answer": [
                            "S：地面和水源的水受热后成水蒸气，升上天空。",
                            "Q：水蒸气升到高空中，遇冷会凝聚成小水滴。",
                            "P：许许多多的小水滴将会聚集成云。",
                            "T：云越聚越重，最后形成雨水。",
                            "R：雨水落到地面上，流入河流或大海。",
                        ],
                        "solution": "正确水循环次序为：S → Q → P → T → R。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 11 (S14 第 9 课强化 D & E) =====================
    {
        "page": 11,
        "module": "m2",
        "title": "第 11 页 · 第 9 课强化（D 水流受阻后果 · E 保持水源清洁）",
        "sections": [
            {
                "code": "D",
                "title": "哪些是水流受阻引起的后果？选出所有正确答案。[水流受干扰对环境的影响]",
                "skill": "识别水流受阻与水源污染造成的后果",
                "questions": [
                    {
                        "id": "s2scv4t9-p11-D1",
                        "num": "1–4",
                        "type": "multi_select",
                        "prompt": "观察 4 幅情景，选出所有属于<b>水流受阻引起的后果</b>：",
                        "options": [
                            "1. 🚛 居民提水桶排队向水车（PUSPEL）取水（制水/水供中断）",
                            "2. 🏞️ 公园河畔水质清澈、环境整洁优美",
                            "3. 🗑️ 河道堆满垃圾与漂浮物，散发出恶臭",
                            "4. 🌊 暴雨后排水受阻，马路严重积水导致车辆泡水（闪电式水灾）",
                        ],
                        "answers": [
                            "1. 🚛 居民提水桶排队向水车（PUSPEL）取水（制水/水供中断）",
                            "3. 🗑️ 河道堆满垃圾与漂浮物，散发出恶臭",
                            "4. 🌊 暴雨后排水受阻，马路严重积水导致车辆泡水（闪电式水灾）",
                        ],
                        "solution": "1（水供中断）、3（河水发臭）、4（闪电式水灾）都是水流受阻/受干扰引起的后果；2 是洁净畅通的河流。答案：1、3、4。",
                    },
                ],
            },
            {
                "code": "E",
                "title": "根据以下的情况，连一连保持有关水源清洁的方法。[人类在保持水源清洁中扮演的角色]",
                "skill": "针对不同污染源采取对应治理措施",
                "questions": [
                    {
                        "id": "s2scv4t9-p11-E1",
                        "num": "1–3",
                        "type": "matching",
                        "prompt": "把左侧的水源污染情况与右侧对应的解决方法连一连：",
                        "left": [
                            "1. 🏭 工厂把黑色工业污水直接排入河里",
                            "2. 🧑‍🌾 农夫在河边农田大量喷洒农药",
                            "3. 👦 小孩把整桶垃圾直接倒入河中",
                        ],
                        "right": [
                            "在地上铺塑料避免农药渗入土里",
                            "教育民众，进行大扫除清理垃圾",
                            "先过滤工业污水才排出",
                        ],
                        "answers": [2, 0, 1],
                        "solution": "工厂排放黑水 → 先过滤工业污水才排出；农田喷洒农药 → 在地上铺塑料避免农药渗入土里；把垃圾倒进河里 → 教育民众，进行大扫除清理垃圾。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 12 (S15 第 9 课强化 F) =====================
    {
        "page": 12,
        "module": "m2",
        "title": "第 12 页 · 第 9 课强化（F 空气与风填空）",
        "sections": [
            {
                "code": "F",
                "title": "把正确的答案填写在横线上。[说出生物需要空气来呼吸 · 概述风是流动的空气]",
                "skill": "空气的重要性、气体组成与风的定义",
                "questions": [
                    {
                        "id": "s2scv4t9-p12-F1",
                        "num": "1–3",
                        "type": "word_bank",
                        "prompt": "从词库中选出最恰当的词语填入以下三道说明中：",
                        "bank": ["生存", "二氧化碳", "环境", "感受", "氧气", "空气", "风"],
                        "items": [
                            {"before": "1. 动物、植物和人类需要呼吸空气，才能 ", "after": " 。", "answer": "生存"},
                            {"before": "　 植物进行光合作用时，也需要 ", "after": " 。", "answer": "空气"},
                            {"before": "2. 生物生长的周围各个 ", "after": " 里都有空气。", "answer": "环境"},
                            {"before": "　 空气是由各种气体组成，有 ", "after": " 、", "answer": "二氧化碳"},
                            {"before": "　 ", "after": " 等。", "answer": "氧气"},
                            {"before": "3. 我们看不见和摸不到空气，但能 ", "after": " 到空气在流动。", "answer": "感受"},
                            {"before": "　 ", "after": " 是流动的空气。", "answer": "风"},
                        ],
                        "solution": "1. 生存、空气；2. 环境、二氧化碳、氧气；3. 感受、风。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 13 (S16 第 9 课强化 G & H) =====================
    {
        "page": 13,
        "module": "m2",
        "title": "第 13 页 · 第 9 课强化（G 风的好处 · H 风的坏处）",
        "sections": [
            {
                "code": "G",
                "title": "写出「风」的好处。[i-THINK · 空气对人类生活的影响]",
                "skill": "根据图片写出风带给人类的好处",
                "questions": [
                    {
                        "id": "s2scv4t9-p13-G1",
                        "num": "1–3",
                        "type": "multi_text",
                        "prompt": "观察 i-THINK 圆泡图中的三幅画面，写出风带给人类的好处：",
                        "fields": [
                            {
                                "label": "图 1（一排风车/风力发电机转动）",
                                "answers": ["推动风车来发电", "风力发电", "推动风车发电", "发电"],
                                "accept_keywords": [["风车", "风力", "发"], ["发电", "电"]],
                            },
                            {
                                "label": "图 2（小孩吹着风扇开心地乘凉）",
                                "answers": ["让人感觉凉爽", "使人凉爽", "使人感到凉爽", "让人凉爽", "使环境凉快", "凉爽"],
                                "accept_keywords": [["凉爽", "凉快", "乘凉", "纳凉"]],
                            },
                            {
                                "label": "图 3（帆船张开风帆在海上航行）",
                                "answers": ["推动帆船前进", "使帆船前进", "推动帆船", "推动帆船航行"],
                                "accept_keywords": [["帆船", "船"], ["前进", "航行", "移动", "行驶", "推动"]],
                            },
                        ],
                        "solution": "1. 推动风车来发电；2. 让人感觉凉爽；3. 推动帆船前进。",
                    },
                ],
            },
            {
                "code": "H",
                "title": "「风」有什么坏处？画线连一连。[空气对人类生活的影响]",
                "skill": "辨认狂风造成的灾害",
                "questions": [
                    {
                        "id": "s2scv4t9-p13-H1",
                        "num": "1–3",
                        "type": "matching",
                        "prompt": "把左侧的狂风灾害情景与右侧的坏处说明连一连：",
                        "left": [
                            "1. 🏠 狂风刮倒大树压塌了房屋屋顶",
                            "2. 🚚 大树被吹倒横在马路上，货车与轿车排成长龙动弹不得",
                            "3. 🍌 香蕉园里成片香蕉树被狂风吹得东倒西歪",
                        ],
                        "right": [
                            "破坏农作物",
                            "摧毁房子",
                            "吹倒树木阻碍交通",
                        ],
                        "answers": [1, 2, 0],
                        "solution": "图 1 → 摧毁房子；图 2 → 吹倒树木阻碍交通；图 3 → 破坏农作物。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 14 (S17 第 9 课强化 J) =====================
    {
        "page": 14,
        "module": "m2",
        "title": "第 14 页 · 第 9 课强化（J 综合回答问题）",
        "sections": [
            {
                "code": "J",
                "title": "回答以下问题。[讲述天然水源 · 水的循环 · 概述风是流动的空气]",
                "skill": "综合应用水与空气的核心知识",
                "questions": [
                    {
                        "id": "s2scv4t9-p14-J1",
                        "num": "1",
                        "type": "multi_text",
                        "prompt": "写出两项天然水源（从「海、泉眼、雨、湖泊、河流」中任写两项）：",
                        "fields": [
                            {"label": "天然水源 1", "answers": ["海", "大海", "泉眼", "雨", "雨水", "湖泊", "河流", "河", "水井", "池塘"]},
                            {"label": "天然水源 2", "answers": ["泉眼", "雨", "雨水", "湖泊", "河流", "河", "海", "大海", "水井", "池塘"]},
                        ],
                        "solution": "参考答案（任选两项）：海、泉眼、雨、湖泊、河流。",
                    },
                    {
                        "id": "s2scv4t9-p14-J2",
                        "num": "2",
                        "type": "data_table",
                        "prompt": "以数字 <b>1 至 6</b> 写出水的循环顺序：",
                        "headers": ["水循环阶段描述", "序号（1–6）"],
                        "rows": [
                            {"label": "乌云形成雨水。", "cells": [{"answers": ["5"], "numeric": True}]},
                            {"label": "许多小水滴聚集成云。", "cells": [{"answers": ["3"], "numeric": True}]},
                            {"label": "云逐渐变重，形成乌云。", "cells": [{"answers": ["4"], "numeric": True}]},
                            {"label": "水蒸气凝聚成小水滴。", "cells": [{"answers": ["2"], "numeric": True}]},
                            {"label": "大海的水蒸发成水蒸气，升向天空。", "cells": [{"answers": ["1"], "numeric": True}]},
                            {"label": "雨水降落到地面。", "cells": [{"answers": ["6"], "numeric": True}]},
                        ],
                        "solution": "两行 6 格对应序号依次为：上排 5、3、4；下排 2、1、6。",
                    },
                    {
                        "id": "s2scv4t9-p14-J3a",
                        "num": "3(a)",
                        "type": "choice",
                        "prompt": "🌀 一个小孩用力向手中的风车吹气，风车转动起来。你能<b>看见</b>小孩吹出的气体吗？",
                        "options": ["能", "不能"],
                        "answer": "不能",
                        "solution": "空气是无色透明的，我们用肉眼「不能」看见小孩吹出的气体。",
                    },
                    {
                        "id": "s2scv4t9-p14-J3b",
                        "num": "3(b)",
                        "type": "choice",
                        "prompt": "图中的小孩能够<b>感受到</b>空气的流动吗？",
                        "options": ["能", "不能"],
                        "answer": "能",
                        "solution": "小孩能感受到空气的流动，并观察到风车因吹气而转动，因此选「能」。",
                    },
                    {
                        "id": "s2scv4t9-p14-J3c",
                        "num": "3(c)",
                        "type": "inline_choice",
                        "prompt": "选出正确的答案完成结论：",
                        "segments": [
                            "我们 ",
                            {"options": ["看得见", "看不见"], "answer": "看不见"},
                            " 空气，只能 ",
                            {"options": ["触摸", "感受"], "answer": "感受"},
                            " 空气。",
                        ],
                        "solution": "空气看不见、摸不到，我们「看不见」空气，只能「感受」空气的流动。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 15 (S18 练习一 水 A) =====================
    {
        "page": 15,
        "module": "m3",
        "title": "第 15 页 · 练习一：水（A 写出天然水源名称）",
        "sections": [
            {
                "code": "A",
                "title": "写出以下天然水源的名称。[课本：页 100–109 · SP9.1.1 TP1]",
                "skill": "辨认实景图中的天然水源",
                "questions": [
                    {
                        "id": "s2scv4t9-p15-A1",
                        "num": "1–5",
                        "type": "word_bank",
                        "prompt": "根据以下五幅实景照片的特征，从词库中选出对应的天然水源名称：",
                        "bank": ["海", "湖泊", "河流", "泉眼", "雨"],
                        "items": [
                            {"before": "图 1（电闪雷鸣、天空降下密集水滴）：", "after": "", "answer": "雨"},
                            {"before": "图 2（水天相接、宽广无边的大片咸水）：", "after": "", "answer": "海"},
                            {"before": "图 3（弯曲绵长、流过两岸绿地的长水道）：", "after": "", "answer": "河流"},
                            {"before": "图 4（地下泉水不停向上冒泡涌出水面）：", "after": "", "answer": "泉眼"},
                            {"before": "图 5（被森林陆地环抱、中央有小岛的静水）：", "after": "", "answer": "湖泊"},
                        ],
                        "solution": "1 雨、2 海、3 河流、4 泉眼、5 湖泊。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 16 (S19 练习一 水 B & C) =====================
    {
        "page": 16,
        "module": "m3",
        "title": "第 16 页 · 练习一：水（B 水往哪儿流 · C 水循环过程排序）",
        "sections": [
            {
                "code": "B",
                "title": "观察下图，写出水往哪儿流，然后作出概括。[SP9.1.2 TP2]",
                "skill": "观察水流方向并归纳科学规律",
                "questions": [
                    {
                        "id": "s2scv4t9-p16-B1",
                        "num": "1",
                        "type": "inline_choice",
                        "prompt": "情景 1：桌子上的水洒了出来，沿着桌边往下滴落到地板上。",
                        "segments": [
                            "水从 ",
                            {"options": ["桌面", "地面"], "answer": "桌面"},
                            " 流向 ",
                            {"options": ["桌面", "地面"], "answer": "地面"},
                            " 。",
                        ],
                        "solution": "桌面比地面高，所以水从「桌面」流向「地面」。",
                    },
                    {
                        "id": "s2scv4t9-p16-B2",
                        "num": "2",
                        "type": "inline_choice",
                        "prompt": "情景 2：瀑布顺着陡峭的山壁飞流直下，汇入山脚的水潭。",
                        "segments": [
                            "水从 ",
                            {"options": ["山上", "山脚"], "answer": "山上"},
                            " 流向 ",
                            {"options": ["山上", "山脚"], "answer": "山脚"},
                            " 。",
                        ],
                        "solution": "山上位置比山脚高，所以水从「山上」流向「山脚」。",
                    },
                    {
                        "id": "s2scv4t9-p16-B3",
                        "num": "3",
                        "type": "multi_text",
                        "prompt": "作出概括：完成关于水流方向的科学结论：",
                        "fields": [
                            {"label": "水在自然状态下从 ___ 处", "answers": ["高"], "unit": "处"},
                            {"label": "往 ___ 处流", "answers": ["低"], "unit": "处"},
                        ],
                        "solution": "水在自然状态下从「高」处往「低」处流。",
                    },
                ],
            },
            {
                "code": "C",
                "title": "顺序排列自然界中水的循环过程。[SP9.1.4 TP4]",
                "skill": "按顺序排列水的循环五阶段",
                "questions": [
                    {
                        "id": "s2scv4t9-p16-C1",
                        "num": "C",
                        "type": "order",
                        "prompt": "把代表水循环各阶段的英文字母 <b>P、Q、R、S、T</b> 按从海水受热蒸发开始的正确次序排列：",
                        "items": [
                            "P：雨水流入河流或者大海",
                            "Q：水蒸气受冷凝聚成小水滴",
                            "R：水受热形成水蒸气上升",
                            "S：许多小水滴聚集成云",
                            "T：云形成雨",
                        ],
                        "answer": [
                            "R：水受热形成水蒸气上升",
                            "Q：水蒸气受冷凝聚成小水滴",
                            "S：许多小水滴聚集成云",
                            "T：云形成雨",
                            "P：雨水流入河流或者大海",
                        ],
                        "solution": "正确顺序为：R → Q → S → T → P。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 17 (S20 练习一 水 D) =====================
    {
        "page": 17,
        "module": "m3",
        "title": "第 17 页 · 练习一：水（D 水流受阻与保持水源清洁）",
        "sections": [
            {
                "code": "D",
                "title": "回答以下的问题。[SP9.1.5 TP5 · TP6]",
                "skill": "辨别水流受阻原因、影响及护水行动",
                "questions": [
                    {
                        "id": "s2scv4t9-p17-D1a",
                        "num": "1(a)",
                        "type": "choice",
                        "prompt": "以下哪条河的水流受阻？",
                        "options": [
                            "P 图（河水清澈干净，水流顺畅）",
                            "Q 图（河道布满塑料瓶、空罐和垃圾，水流堵塞）",
                        ],
                        "answer": "Q 图（河道布满塑料瓶、空罐和垃圾，水流堵塞）",
                        "solution": "Q 图中的河道被大量垃圾堵塞，因此水流受阻的是 Q 图。",
                    },
                    {
                        "id": "s2scv4t9-p17-D1b",
                        "num": "1(b)",
                        "type": "choice",
                        "prompt": "人类的哪些行为导致 Q 河的情况发生？",
                        "options": [
                            "人类把垃圾丢进河里。",
                            "人类经常在河边钓鱼。",
                        ],
                        "answer": "人类把垃圾丢进河里。",
                        "solution": "乱把垃圾丢进河里会堵塞河道、污染水质，导致 Q 河水流受阻。",
                    },
                    {
                        "id": "s2scv4t9-p17-D1c",
                        "num": "1(c)",
                        "type": "multi_select",
                        "prompt": "水流受阻可能会带来什么影响？（选出所有正确答案）",
                        "options": [
                            "河水发出臭味",
                            "滋生蚊虫",
                            "河里的生物有很多食物",
                        ],
                        "answers": ["河水发出臭味", "滋生蚊虫"],
                        "solution": "水流受阻会造成垃圾腐烂使「河水发出臭味」，且死水容易「滋生蚊虫」。",
                    },
                    {
                        "id": "s2scv4t9-p17-D2",
                        "num": "2",
                        "type": "multi_select",
                        "prompt": "我们应该如何保持水源的清洁和水流顺畅？（选出所有正确做法）",
                        "options": [
                            "不把垃圾丢进河里",
                            "不把工厂废水排入河里",
                            "不在河边捕鱼",
                            "不在河里游泳",
                        ],
                        "answers": ["不把垃圾丢进河里", "不把工厂废水排入河里"],
                        "solution": "「不把垃圾丢进河里」和「不把工厂废水排入河里」能有效保持水源清洁和水流顺畅。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 18 (S21 练习二 空气 A) =====================
    {
        "page": 18,
        "module": "m3",
        "title": "第 18 页 · 练习二：空气（A 空气概念填空）",
        "sections": [
            {
                "code": "A",
                "title": "把正确的答案填写在空格里。[课本：页 110–113 · SP9.2.1 · SP9.2.2]",
                "skill": "掌握空气、氧气、二氧化碳与风的基本概念",
                "questions": [
                    {
                        "id": "s2scv4t9-p18-A1",
                        "num": "1–7",
                        "type": "word_bank",
                        "prompt": "从上方 8 个云朵词库中点选正确词语，完成 1 至 7 题：",
                        "bank": ["感受", "氧气", "空气", "看见", "风", "水", "二氧化碳", "土壤"],
                        "items": [
                            {"before": "1. 生物需要 ", "after": " 呼吸。", "answer": "空气"},
                            {"before": "2. 空气无处不在，在 ", "after": " 和", "answer": "水"},
                            {"before": "　 ", "after": " 里都有空气的存在。", "answer": "土壤"},
                            {"before": "3. 流动的空气被称为 ", "after": " 。", "answer": "风"},
                            {"before": "4. 空气不能被肉眼所 ", "after": " 。", "answer": "看见"},
                            {"before": "5. 人类能够 ", "after": " 空气的流动。", "answer": "感受"},
                            {"before": "6. 绿色植物会释放出 ", "after": " 。", "answer": "氧气"},
                            {"before": "7. 人类和动物在呼气时释放的气体被称为 ", "after": " 。", "answer": "二氧化碳"},
                        ],
                        "solution": "1 空气；2 水、土壤；3 风；4 看见；5 感受；6 氧气；7 二氧化碳。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 19 (S22 练习二 空气 B) =====================
    {
        "page": 19,
        "module": "m3",
        "title": "第 19 页 · 练习二：空气（B 风对生活的帮助）",
        "sections": [
            {
                "code": "B",
                "title": "风对我们的生活有什么帮助？配对相关的英文字母。[SP9.2.4 TP5]",
                "skill": "识别风在生活中的四大帮助",
                "questions": [
                    {
                        "id": "s2scv4t9-p19-B1",
                        "num": "1–4",
                        "type": "matching",
                        "prompt": "把左侧四幅生活情景图与右侧字母 P、Q、R、S 对应的帮助连一连：",
                        "left": [
                            "1. 🌀 山坡上转动的巨型风力发电风车",
                            "2. 👕 户外阳光微风下晾晒的衣物与袜子",
                            "3. ⛵ 海面上扬帆航行的帆船",
                            "4. 🚲 海边骑脚车迎风吹拂的小女孩",
                        ],
                        "right": [
                            "P：推动帆船前进",
                            "Q：利用风力发电",
                            "R：吹干衣服",
                            "S：让人感觉凉爽",
                        ],
                        "answers": [1, 2, 0, 3],
                        "solution": "1 → Q（利用风力发电）；2 → R（吹干衣服）；3 → P（推动帆船前进）；4 → S（让人感觉凉爽）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 20 (S23 评估 9 A 1–6) =====================
    {
        "page": 20,
        "module": "m4",
        "title": "第 20 页 · 评估 9（A 选择题第 1–6 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。（第 1–6 题）",
                "skill": "天然水源、水流方向与水循环次序",
                "questions": [
                    {
                        "id": "s2scv4t9-p20-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "🌊 图中显示阳光下广阔起伏的水面上有一艘轮船航行，岸边是沙滩。上图天然水源的名称是什么？",
                        "options": ["A 海", "B 泉眼", "C 湖泊", "D 河流"],
                        "answer": "A 海",
                        "solution": "有波浪、海滩且轮船航行的广阔天然水源是「海」（A）。",
                    },
                    {
                        "id": "s2scv4t9-p20-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "【i-THINK】圆圈图显示天然水源的种类：河流、雨、海、湖泊、<b>S</b>。S 是什么？",
                        "options": ["A 盐水", "B 泉眼", "C 椰水", "D 矿泉水"],
                        "answer": "B 泉眼",
                        "solution": "泉眼是天然水源之一；盐水、椰水和瓶装矿泉水都不是地球上的天然水源类型。选 B。",
                    },
                    {
                        "id": "s2scv4t9-p20-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "以下资料与天然水源 <b>M</b> 有关：<br>• 水是咸的<br>• 不能直接饮用<br>天然水源 M 是什么？",
                        "options": ["A 雨", "B 海", "C 湖泊", "D 矿泉水"],
                        "answer": "B 海",
                        "solution": "海水含有大量盐分，是咸的，不能直接饮用。选 B。",
                    },
                    {
                        "id": "s2scv4t9-p20-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "🏞️ 图中显示山间瀑布从高崖倾泻而下，以及溪流从高山流向低谷的现象。哪项正确地说明以上现象？",
                        "options": [
                            "A 水不会流动",
                            "B 水往高处流",
                            "C 水向四处流",
                            "D 水从高处往低处流",
                        ],
                        "answer": "D 水从高处往低处流",
                        "solution": "瀑布和山溪都证明了水从高处往低处流（D）。",
                    },
                    {
                        "id": "s2scv4t9-p20-A5",
                        "num": "5",
                        "type": "choice",
                        "prompt": f"【KBAT 应用】下图显示一条河的三个部分，<b>Q、R 和 S</b>。Q 位于最高处。河水会往哪儿流？{_svg_river_qrs()}",
                        "options": [
                            "A 从 Q 流向 S",
                            "B 从 R 流向 Q",
                            "C 从 S 流向 Q",
                            "D 从 S 流向 R",
                        ],
                        "answer": "A 从 Q 流向 S",
                        "solution": "河水会从高处（Q）流向低处（S），因此选 A。",
                    },
                    {
                        "id": "s2scv4t9-p20-A6",
                        "num": "6",
                        "type": "choice",
                        "prompt": "哪项是水的循环的正确次序？",
                        "options": [
                            "A 水蒸气 → 水 → 雨 → 云",
                            "B 水蒸气 → 水 → 云 → 雨",
                            "C 水 → 水蒸气 → 雨 → 云",
                            "D 水 → 水蒸气 → 云 → 雨",
                        ],
                        "answer": "D 水 → 水蒸气 → 云 → 雨",
                        "solution": "水受热变成水蒸气上升，遇冷成小水滴聚集成云，云变重降落成雨。选 D。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 21 (S24 评估 9 A 7–12) =====================
    {
        "page": 21,
        "module": "m4",
        "title": "第 21 页 · 评估 9（A 选择题第 7–12 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。（第 7–12 题）",
                "skill": "水循环意义、水流受阻后果与空气基础",
                "questions": [
                    {
                        "id": "s2scv4t9-p21-A7",
                        "num": "7",
                        "type": "choice",
                        "prompt": "在自然界中水的循环过程里，太阳的照射会使水受热而形成 <b>Y</b>，上升到空中。Y 是什么？",
                        "options": ["A 雨", "B 泉眼", "C 水蒸气", "D 小水滴"],
                        "answer": "C 水蒸气",
                        "solution": "水受太阳热能照射蒸发后，变成肉眼看不见的水蒸气（C）上升到空中。",
                    },
                    {
                        "id": "s2scv4t9-p21-A8",
                        "num": "8",
                        "type": "choice",
                        "prompt": "☀️☁️🌧️ 下图显示太阳照射湖水、水蒸气上升成云再下雨落回湖中的水循环过程。哪项说明是正确的？",
                        "options": [
                            "A 雨水不会降落到地面",
                            "B 水的循环会形成云和雨",
                            "C 太阳的照射会使湖水变冷",
                            "D 湖水受热后，会形成云，慢慢升到空中",
                        ],
                        "answer": "B 水的循环会形成云和雨",
                        "solution": "水的循环会不断形成云和雨（B）；湖水受热是先变成水蒸气而非直接成云。",
                    },
                    {
                        "id": "s2scv4t9-p21-A9",
                        "num": "9",
                        "type": "choice",
                        "prompt": "🌧️ 自然界中的水不断循环（蒸发 → 成云 → 降雨 → 汇流）。为什么以上现象很重要？",
                        "options": [
                            "A 为人类提供食物",
                            "B 为生物提供空气",
                            "C 增加动物的数量",
                            "D 使环境保持凉爽",
                        ],
                        "answer": "D 使环境保持凉爽",
                        "solution": "水的循环不仅持续供应水源，还能调节气温、使环境保持凉爽（D）。",
                    },
                    {
                        "id": "s2scv4t9-p21-A10",
                        "num": "10",
                        "type": "choice",
                        "prompt": "🌊 图中显示马路严重积水，货车与多辆汽车陷在水中。以下哪项有关上图的说明是正确的？",
                        "options": [
                            "A 水供不足",
                            "B 闪电式水灾",
                            "C 不会危害生命",
                            "D 使用过量农药而造成的",
                        ],
                        "answer": "B 闪电式水灾",
                        "solution": "排水沟与河流受垃圾阻塞导致水流受阻，大雨时极易引发闪电式水灾（B）。",
                    },
                    {
                        "id": "s2scv4t9-p21-A11",
                        "num": "11",
                        "type": "choice",
                        "prompt": "🦟 图中显示一条堆满垃圾的河流，放大镜下可以看到水面滋生了许多孑孓（蚊子幼虫）。哪项是造成以上现象的原因？",
                        "options": [
                            "A 空气污染",
                            "B 水流受阻",
                            "C 水往低处流",
                            "D 水不断地循环",
                        ],
                        "answer": "B 水流受阻",
                        "solution": "垃圾堵塞导致水流受阻形成死水，成为蚊虫滋生繁殖的温床（B）。",
                    },
                    {
                        "id": "s2scv4t9-p21-A12",
                        "num": "12",
                        "type": "choice",
                        "prompt": "以下哪项有关空气的说明是正确的？",
                        "options": [
                            "A 我们看得见空气",
                            "B 土壤里没有空气",
                            "C 风是流动的空气",
                            "D 我们感觉不到空气的流动",
                        ],
                        "answer": "C 风是流动的空气",
                        "solution": "空气看不见、土壤里有空气、我们能感受到空气流动；风是流动的空气（C）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 22 (S25 评估 9 A 13–20) =====================
    {
        "page": 22,
        "module": "m4",
        "title": "第 22 页 · 评估 9（A 选择题第 13–20 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。（第 13–20 题）",
                "skill": "空气成分、风的好处与灾害应用",
                "questions": [
                    {
                        "id": "s2scv4t9-p22-A13",
                        "num": "13",
                        "type": "choice",
                        "prompt": "哪项说明是正确的？",
                        "options": [
                            "A 植物不需要空气",
                            "B 动物会呼出二氧化碳",
                            "C 湖泊和海里是没有空气的",
                            "D 空气里只有氧气和二氧化碳",
                        ],
                        "answer": "B 动物会呼出二氧化碳",
                        "solution": "动物呼吸时吸入氧气、呼出二氧化碳（B）。植物、水里都需要/含有空气，空气中还有氮气等其他气体。",
                    },
                    {
                        "id": "s2scv4t9-p22-A14",
                        "num": "14",
                        "type": "choice",
                        "prompt": "哪项是风的好处？",
                        "options": [
                            "A 狂风吹倒树木和草丛",
                            "B 龙卷风摧毁房屋",
                            "C 小朋友在草地上放风筝",
                            "D 强风掀翻屋顶的锌板",
                        ],
                        "answer": "C 小朋友在草地上放风筝",
                        "solution": "放风筝是利用微风带来的乐趣与好处（C）；A、B、D 都是强风造成的灾害。",
                    },
                    {
                        "id": "s2scv4t9-p22-A15",
                        "num": "15",
                        "type": "choice",
                        "prompt": "哪项利用风的原理来操作？",
                        "options": [
                            "A 机动快艇",
                            "B 独木舟",
                            "C 载客渡轮",
                            "D 帆船",
                        ],
                        "answer": "D 帆船",
                        "solution": "帆船利用风吹鼓风帆来推动船只前进（D）。",
                    },
                    {
                        "id": "s2scv4t9-p22-A16",
                        "num": "16",
                        "type": "choice",
                        "prompt": "哪项是由氧气、二氧化碳等气体组成的？",
                        "options": ["A 雨", "B 泉眼", "C 空气", "D 农作物"],
                        "answer": "C 空气",
                        "solution": "空气是由氧气、二氧化碳等多种气体组成的混合物（C）。",
                    },
                    {
                        "id": "s2scv4t9-p22-A17",
                        "num": "17",
                        "type": "choice",
                        "prompt": "风可帮助人们进行哪项活动？",
                        "options": ["A 发电", "B 跑步", "C 看书", "D 驾车"],
                        "answer": "A 发电",
                        "solution": "风能推动风力发电机转动来发电（A）。",
                    },
                    {
                        "id": "s2scv4t9-p22-A18",
                        "num": "18",
                        "type": "choice",
                        "prompt": "🪭 图中显示男孩对着电风扇纳凉，老奶奶用扇子扇风解热。根据上图，以下哪项说明是正确的？",
                        "options": [
                            "A 风为人们带来灾害",
                            "B 风使人们感觉凉爽",
                            "C 风能吹干人们的衣服",
                            "D 风只会带来坏处，不会带来好处",
                        ],
                        "answer": "B 风使人们感觉凉爽",
                        "solution": "电风扇和扇子产生的风带走体表热量，使人们感觉凉爽（B）。",
                    },
                    {
                        "id": "s2scv4t9-p22-A19",
                        "num": "19",
                        "type": "choice",
                        "prompt": "【KBAT 分析】🔥 图中显示小贩一边烧烤沙爹，一边不停用扇子对着炉火扇风。哪项正确地说明上图的观察结果？",
                        "options": [
                            "A 炉火会熄灭",
                            "B 炉火越来越大",
                            "C 炉火越来越小",
                            "D 扇子会产生水蒸气",
                        ],
                        "answer": "B 炉火越来越大",
                        "solution": "利用扇子产生的风，能为炭火带来充足的氧气，令炉火越来越大，使沙爹更快变熟（B）。",
                    },
                    {
                        "id": "s2scv4t9-p22-A20",
                        "num": "20",
                        "type": "choice",
                        "prompt": "以下资料显示一些现象：<br>• 风吹倒树木<br>• 风破坏屋顶的锌板<br>哪项正确地说明以上的现象？",
                        "options": [
                            "A 风是流动的空气",
                            "B 狂风会带来灾害",
                            "C 风为人类带来的帮助",
                            "D 风对人类的生活没有影响",
                        ],
                        "answer": "B 狂风会带来灾害",
                        "solution": "吹倒树木和破坏屋顶锌板说明了狂风会带来灾害与损失（B）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 23 (S26 评估 9 B 1) =====================
    {
        "page": 23,
        "module": "m4",
        "title": "第 23 页 · 评估 9（B 简答题第 1 题：风与空气）",
        "sections": [
            {
                "code": "B1",
                "title": "回答以下的问题。（第 1 题）",
                "skill": "风的影响、风的原理与空气成分",
                "questions": [
                    {
                        "id": "s2scv4t9-p23-B1a",
                        "num": "1(a)",
                        "type": "matching",
                        "prompt": "下图显示风对人类的生活带来的影响。画线连一连：",
                        "left": [
                            "(i) 🌀 一排风力发电机迎风转动发电",
                            "(ii) 🏚️ 强风掀起屋顶锌板并把路旁大树吹倒",
                        ],
                        "right": [
                            "风造成灾害、破坏和损失",
                            "风为人类带来的帮助",
                        ],
                        "answers": [1, 0],
                        "solution": "(i) 风力发电 → 风为人类带来的帮助；(ii) 掀翻屋顶吹倒树 → 风造成灾害、破坏和损失。",
                    },
                    {
                        "id": "s2scv4t9-p23-B1b",
                        "num": "1(b)",
                        "type": "inline_choice",
                        "prompt": "圈出正确的答案，以完成说明：",
                        "segments": ["风是流动的 ", {"options": ["空气", "水蒸气"], "answer": "空气"}, " 。"],
                        "solution": "风是流动的「空气」。",
                    },
                    {
                        "id": "s2scv4t9-p23-B1c",
                        "num": "1(c)",
                        "type": "choice",
                        "prompt": "以下哪项利用风的原理来操作？",
                        "options": [
                            "X（发条玩具汽车）",
                            "Y（风筝）",
                            "Z（小军鼓与鼓槌）",
                        ],
                        "answer": "Y（风筝）",
                        "solution": "风筝（Y）必须依靠流动的空气（风）托起才能飞上天空。",
                    },
                    {
                        "id": "s2scv4t9-p23-B1d",
                        "num": "1(d)",
                        "type": "multi_select",
                        "prompt": "哪些是空气中的成分？选出所有正确的答案。",
                        "options": ["氧气", "臭气", "二氧化碳"],
                        "answers": ["氧气", "二氧化碳"],
                        "solution": "空气中的主要成分包含「氧气」和「二氧化碳」（不包括臭气）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 24 (S27 评估 9 B 2) =====================
    {
        "page": 24,
        "module": "m4",
        "title": "第 24 页 · 评估 9（B 简答题第 2 题：自然界中水的循环）",
        "sections": [
            {
                "code": "B2",
                "title": "回答以下的问题。（第 2 题）",
                "skill": "水循环图解读与流程归纳",
                "stimulus": _svg_water_cycle_labels(
                    {"cloud": "云", "rain": "雨", "river": "河", "sea": "海", "vapor": "水蒸气"},
                    title="自然界中水的循环过程图",
                ),
                "questions": [
                    {
                        "id": "s2scv4t9-p24-B2a",
                        "num": "2(a)",
                        "type": "multi_select",
                        "prompt": "上图中有哪些天然水源？选出所有正确的答案。",
                        "options": ["河", "海", "湖泊"],
                        "answers": ["河", "海"],
                        "solution": "图中展示了广阔的大海以及从高山流向大海的河流，因此选「河」和「海」。",
                    },
                    {
                        "id": "s2scv4t9-p24-B2b",
                        "num": "2(b)",
                        "type": "inline_choice",
                        "prompt": "选出正确的答案，以完成说明：",
                        "segments": [
                            "(i) 水的循环过程会形成云和 ",
                            {"options": ["风", "雨"], "answer": "雨"},
                            " 。　(ii) 水的循环过程让环境保持 ",
                            {"options": ["炎热", "凉爽"], "answer": "凉爽"},
                            " 。",
                        ],
                        "solution": "(i) 雨；(ii) 凉爽。",
                    },
                    {
                        "id": "s2scv4t9-p24-B2c",
                        "num": "2(c)",
                        "type": "choice",
                        "prompt": "云是怎样形成的？选出正确的答案。",
                        "options": [
                            "空气中的水蒸气受热。",
                            "空气中的小水滴聚集在一起。",
                        ],
                        "answer": "空气中的小水滴聚集在一起。",
                        "solution": "水蒸气升到高空遇冷凝聚成小水滴，许多小水滴聚集在一起就形成了云。",
                    },
                    {
                        "id": "s2scv4t9-p24-B2d",
                        "num": "2(d)",
                        "type": "word_bank",
                        "prompt": "【i-THINK】填写正确的答案，完成水循环流程图（起点为「水」）：",
                        "bank": ["云", "雨", "水蒸气", "小水滴"],
                        "items": [
                            {"before": "水 → ", "after": "", "answer": "水蒸气"},
                            {"before": "→ ", "after": "", "answer": "小水滴"},
                            {"before": "→ ", "after": "", "answer": "云"},
                            {"before": "→ ", "after": "", "answer": "雨"},
                        ],
                        "solution": "完整流程图：水 → 水蒸气 → 小水滴 → 云 → 雨。",
                    },
                ],
            },
        ],
    },
]


def verify():
    """Verify page count, unique question IDs, and answer-key consistency for S2 SC V4 T9."""
    assert META["subject"] == "SC", "Subject MUST be canonical 'SC'"
    assert META["volume"] == "V4"
    assert len(PAGES) == 24, f"Expected 24 pages, got {len(PAGES)}"
    seen = set()
    total_q = 0
    for p in PAGES:
        for s in p["sections"]:
            for q in s["questions"]:
                qid = q["id"]
                assert qid not in seen, f"Duplicate QID: {qid}"
                seen.add(qid)
                total_q += 1
    qmap = {q["id"]: q for p in PAGES for s in p["sections"] for q in s["questions"]}
    # Cross-check key official answers from Assessment S31-S33
    assert [it["answer"] for it in qmap["s2scv4t9-p1-A1"]["items"]] == ["泉眼", "湖泊", "河流", "海", "水井", "雨"]
    assert qmap["s2scv4t9-p2-C1"]["answers"] == [1, 0, 2]
    assert [it["answer"] for it in qmap["s2scv4t9-p3-D1"]["items"]] == ["云", "雨", "河流", "海", "水蒸气"]
    assert [it["answer"] for it in qmap["s2scv4t9-p4-A1"]["items"]] == ["氧气", "二氧化碳", "二氧化碳", "二氧化碳", "氧气", "二氧化碳"]
    assert qmap["s2scv4t9-p6-A1"]["answer"].startswith("D")
    assert qmap["s2scv4t9-p6-A2"]["answer"].startswith("C")
    assert qmap["s2scv4t9-p6-A3"]["answer"].startswith("D")
    assert qmap["s2scv4t9-p6-A4"]["answer"].startswith("D")
    assert [x[0] for x in qmap["s2scv4t9-p10-C1"]["answer"]] == ["S", "Q", "P", "T", "R"]
    assert [x[0] for x in qmap["s2scv4t9-p16-C1"]["answer"]] == ["R", "Q", "S", "T", "P"]
    # Verify Assessment 9 MCQs 1-20
    expected_mcq = {
        1: "A", 2: "B", 3: "B", 4: "D", 5: "A", 6: "D",
        7: "C", 8: "B", 9: "D", 10: "B", 11: "B", 12: "C",
        13: "B", 14: "C", 15: "D", 16: "C", 17: "A", 18: "B", 19: "B", 20: "B",
    }
    for n, letter in expected_mcq.items():
        pg = 20 if n <= 6 else (21 if n <= 12 else 22)
        assert qmap[f"s2scv4t9-p{pg}-A{n}"]["answer"].startswith(letter), f"Mismatch on A{n}"
    assert [it["answer"] for it in qmap["s2scv4t9-p24-B2d"]["items"]] == ["水蒸气", "小水滴", "云", "雨"]
    print(f"[VERIFY OK] {META['id']}: {len(PAGES)} pages, {total_q} questions verified against official keys.")
