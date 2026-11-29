# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 SC V4 Assessment: V4 年终综合评审与评估 (All 30 Workbook Pages).

Source: S2 SCI V4.Assessment.pptx (S01–S30 workbook pages; S33–S35 official answer keys).
Modules:
  - m1 (p.1–8, S01–S08): 总评审（A–L，涵盖全年 10 个单元）
  - m2 (p.9–16, S09–S16): 评估 2（A 20 题 + B 9 大题）
  - m3 (p.17–22, S17–S22): 年终评审 · 试卷一（40 题选择题）
  - m4 (p.23–30, S23–S30): 年终评审 · 试卷二（8 大题作答题）
"""


def _svg_wrap(inner, w=340, h=140, cls="wb-svg wb-svg-sm", label="科学图示", max_w=None):
    st = f' style="max-width:{max_w}px;"' if max_w else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'class="{cls}"{st} aria-label="{label}">{inner}</svg>'
    )


def _svg_bar_charts_b():
    """S01 B (KBAT): 3 bar charts (Weight 27/38/27, Height wrong 125/90/125, Height right 125/90/110)."""
    def one(ox, title, y_lbl, vals):
        g = [
            f'<rect x="{ox}" y="6" width="146" height="126" rx="8" fill="#fff" stroke="#cbd5e1" stroke-width="1.4"/>',
            f'<text x="{ox + 73}" y="22" text-anchor="middle" font-size="10.5" font-weight="900" fill="#1e3a8a">{title}</text>',
            f'<text x="{ox + 10}" y="38" font-size="9.5" font-weight="800" fill="#475569">{y_lbl}</text>',
            f'<line x1="{ox + 22}" y1="42" x2="{ox + 22}" y2="108" stroke="#334155" stroke-width="1.6"/>',
            f'<line x1="{ox + 22}" y1="108" x2="{ox + 136}" y2="108" stroke="#334155" stroke-width="1.6"/>',
        ]
        names = ["文川", "康来", "巴都"]
        for i, v in enumerate(vals):
            bx = ox + 32 + i * 34
            by = 108 - v
            g.append(f'<rect x="{bx}" y="{by}" width="22" height="{v}" fill="#93c5fd" stroke="#1d4ed8" stroke-width="1.2"/>')
            g.append(f'<text x="{bx + 11}" y="122" text-anchor="middle" font-size="9" font-weight="700" fill="#334155">{names[i]}</text>')
        return "".join(g)

    inner = (
        '<rect x="2" y="2" width="468" height="136" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>'
        + one(10, "图 1（体重）", "体重", [38, 56, 38])
        + one(163, "图 2（身高）", "身高", [56, 36, 56])
        + one(316, "图 3（身高）", "身高", [56, 36, 48])
    )
    return _svg_wrap(inner, 472, 140, cls="wb-svg", label="三幅学生体重与身高条形统计图", max_w=490)


def _svg_circuit_labeled():
    """S05 I: Simple circuit with 1=干电池, 2=开关, 3=灯泡."""
    inner = (
        '<rect x="2" y="2" width="336" height="146" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        # Battery at top (1)
        '<rect x="134" y="34" width="72" height="22" rx="4" fill="#fef08a" stroke="#b45309" stroke-width="2"/>'
        '<rect x="206" y="40" width="7" height="10" rx="1" fill="#b45309"/>'
        '<text x="170" y="49" text-anchor="middle" font-size="10.5" font-weight="900" fill="#854d0e">干电池 (1)</text>'
        # Switch bottom-left (2)
        '<rect x="66" y="96" width="60" height="14" rx="3" fill="#cbd5e1" stroke="#334155" stroke-width="1.6"/>'
        '<line x1="78" y1="96" x2="116" y2="82" stroke="#1e293b" stroke-width="3.2" stroke-linecap="round"/>'
        '<text x="96" y="128" text-anchor="middle" font-size="10.5" font-weight="900" fill="#1d4ed8">开关 (2)</text>'
        # Bulb bottom-right (3)
        '<circle cx="240" cy="88" r="15" fill="#fef9c3" stroke="#ca8a04" stroke-width="2"/>'
        '<rect x="231" y="102" width="18" height="10" rx="2" fill="#64748b"/>'
        '<text x="240" y="128" text-anchor="middle" font-size="10.5" font-weight="900" fill="#059669">灯泡 (3)</text>'
        # Wires
        '<path d="M134,45 Q76,48 78,96 M116,102 L231,106 M249,106 Q280,68 213,45" fill="none" stroke="#334155" stroke-width="2.2"/>'
    )
    return _svg_wrap(inner, 340, 150, cls="wb-svg wb-svg-sm", label="简单电路元件编号图 1 2 3", max_w=335)


def _svg_cylinder_displacement():
    """S09 A1: Measuring cylinder 15 cm³ -> 23 cm³ with stone."""
    inner = (
        '<rect x="2" y="2" width="276" height="142" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        # Left cylinder (15 cm3)
        '<rect x="44" y="22" width="44" height="100" fill="#fff" stroke="#334155" stroke-width="2"/>'
        '<rect x="46" y="72" width="40" height="48" fill="#bae6fd"/>'
        '<line x1="88" y1="72" x2="100" y2="72" stroke="#0284c7" stroke-width="1.6"/>'
        '<text x="104" y="76" font-size="11.5" font-weight="900" fill="#0369a1">15 cm³</text>'
        '<text x="66" y="136" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">放石头前</text>'
        # Right cylinder (23 cm3)
        '<rect x="166" y="22" width="44" height="100" fill="#fff" stroke="#334155" stroke-width="2"/>'
        '<rect x="168" y="46" width="40" height="74" fill="#bae6fd"/>'
        '<ellipse cx="188" cy="108" rx="12" ry="8" fill="#475569" stroke="#1e293b" stroke-width="1.4"/>'
        '<line x1="188" y1="20" x2="188" y2="100" stroke="#64748b" stroke-width="1.2" stroke-dasharray="3,2"/>'
        '<line x1="210" y1="46" x2="222" y2="46" stroke="#dc2626" stroke-width="1.6"/>'
        '<text x="226" y="50" font-size="11.5" font-weight="900" fill="#dc2626">23 cm³</text>'
        '<text x="188" y="136" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">放入石头后</text>'
    )
    return _svg_wrap(inner, 280, 146, cls="wb-svg wb-svg-xs", label="量筒排水法测石头体积：15 cm³ 升至 23 cm³", max_w=275)


def _svg_pencil_ruler_13cm():
    """S13 B1: Pencil aligned from 0 cm to 13 cm on a 14 cm ruler."""
    ticks = []
    for i in range(15):
        x = 24 + i * 24
        ticks.append(f'<line x1="{x}" y1="62" x2="{x}" y2="78" stroke="#1e293b" stroke-width="1.6"/>')
        ticks.append(f'<text x="{x}" y="94" text-anchor="middle" font-size="10" font-weight="800" fill="#1e293b">{i}</text>')
        if i < 14:
            ticks.append(f'<line x1="{x + 12}" y1="62" x2="{x + 12}" y2="71" stroke="#64748b" stroke-width="1"/>')
    inner = (
        '<rect x="2" y="2" width="386" height="108" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        # Pencil from x=24 (0cm) to x=24+13*24=336 (13cm)
        '<rect x="24" y="34" width="16" height="18" rx="2" fill="#fca5a5" stroke="#991b1b" stroke-width="1.4"/>'
        '<rect x="40" y="34" width="272" height="18" fill="#fbbf24" stroke="#92400e" stroke-width="1.5"/>'
        '<polygon points="312,34 336,43 312,52" fill="#fde68a" stroke="#92400e" stroke-width="1.4"/>'
        '<polygon points="329,40.5 336,43 329,45.5" fill="#1e293b"/>'
        # Vertical alignment guides at 0 and 13
        '<line x1="24" y1="22" x2="24" y2="62" stroke="#2563eb" stroke-width="1.3" stroke-dasharray="3,2"/>'
        '<line x1="336" y1="22" x2="336" y2="62" stroke="#dc2626" stroke-width="1.3" stroke-dasharray="3,2"/>'
        # Ruler
        '<rect x="16" y="62" width="356" height="38" rx="3" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>'
        '<text x="36" y="94" font-size="8.5" font-weight="700" fill="#475569">cm</text>'
        + "".join(ticks)
    )
    return _svg_wrap(inner, 390, 112, cls="wb-svg", label="直尺测量铅笔长度（0 cm 至 13 cm）", max_w=400)


def _svg_pyramid_shadow():
    """S07 L5 (KBAT): Square pyramid casting a square shadow from light direction A (top)."""
    inner = (
        '<rect x="2" y="2" width="336" height="136" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        # Pyramid on left
        '<polygon points="78,24 44,96 92,108 112,86" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.8"/>'
        '<line x1="78" y1="24" x2="92" y2="108" stroke="#0369a1" stroke-width="1.6"/>'
        '<line x1="44" y1="96" x2="112" y2="86" stroke="#0369a1" stroke-width="1.2" stroke-dasharray="3,2"/>'
        '<text x="78" y="126" text-anchor="middle" font-size="10.5" font-weight="800" fill="#334155">正方锥体</text>'
        # Arrow -> black square shadow
        '<path d="M126,68 L156,68" stroke="#334155" stroke-width="3"/>'
        '<polygon points="156,62 168,68 156,74" fill="#334155"/>'
        '<rect x="178" y="44" width="46" height="46" fill="#0f172a"/>'
        '<text x="201" y="108" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0f172a">正方形影子</text>'
        # Directions A (top), B (left), C (right), D (bottom-front)
        '<text x="284" y="24" text-anchor="middle" font-size="11" font-weight="900" fill="#dc2626">A ↓（正上方）</text>'
        '<polygon points="284,42 260,88 308,88" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>'
        '<text x="242" y="72" text-anchor="middle" font-size="10.5" font-weight="900" fill="#334155">B →</text>'
        '<text x="322" y="72" text-anchor="middle" font-size="10.5" font-weight="900" fill="#334155">← C</text>'
        '<text x="284" y="114" text-anchor="middle" font-size="10.5" font-weight="900" fill="#334155">↑ D（斜前方）</text>'
    )
    return _svg_wrap(inner, 340, 140, cls="wb-svg wb-svg-sm", label="正方锥体与正方形影子的光照方向 A B C D", max_w=340)


def _svg_water_cycle_pq():
    """S21 Q35: Water cycle diagram 水 -> 水蒸气 -> 小水滴 -> P -> Q -> 水."""
    inner = (
        '<rect x="2" y="2" width="336" height="136" rx="12" fill="#f0f9ff" stroke="#7dd3fc" stroke-width="1.5"/>'
        '<ellipse cx="170" cy="28" rx="34" ry="15" fill="#fff" stroke="#0284c7" stroke-width="1.8"/>'
        '<text x="170" y="32" text-anchor="middle" font-size="11.5" font-weight="900" fill="#0369a1">小水滴</text>'
        '<ellipse cx="76" cy="64" rx="34" ry="15" fill="#fff" stroke="#0284c7" stroke-width="1.8"/>'
        '<text x="76" y="68" text-anchor="middle" font-size="11.5" font-weight="900" fill="#0369a1">水蒸气</text>'
        '<ellipse cx="264" cy="64" rx="30" ry="15" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>'
        '<text x="264" y="69" text-anchor="middle" font-size="13" font-weight="900" fill="#b45309">P</text>'
        '<ellipse cx="114" cy="110" rx="30" ry="15" fill="#bae6fd" stroke="#0284c7" stroke-width="1.8"/>'
        '<text x="114" y="114" text-anchor="middle" font-size="12" font-weight="900" fill="#0c4a6e">水</text>'
        '<ellipse cx="228" cy="110" rx="30" ry="15" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>'
        '<text x="228" y="115" text-anchor="middle" font-size="13" font-weight="900" fill="#b45309">Q</text>'
        # Arrows clockwise
        '<path d="M96,98 L82,81 M102,52 L138,34 M202,34 L238,52 M254,80 L240,96 M196,110 L146,110" fill="none" stroke="#1e3a8a" stroke-width="2"/>'
        '<text x="170" y="76" text-anchor="middle" font-size="10.5" font-weight="800" fill="#475569">顺时针循环 →</text>'
    )
    return _svg_wrap(inner, 340, 140, cls="wb-svg wb-svg-sm", label="自然界水的循环图 P 和 Q", max_w=335)


def _svg_girls_heights():
    """S23 Paper 2 Q1: Four Standard 2 girls P(122cm), Q(134cm), R(139cm), S(126cm)."""
    girls = [("女生 P", 122, 62), ("女生 Q", 134, 80), ("女生 R", 139, 90), ("女生 S", 126, 68)]
    elems = ['<rect x="2" y="2" width="356" height="142" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>']
    for i, (name, cm, bh) in enumerate(girls):
        cx = 50 + i * 86
        top = 116 - bh
        col = "#2563eb" if name == "女生 R" else "#60a5fa"
        elems.append(f'<circle cx="{cx}" cy="{top + 11}" r="10" fill="#fde68a" stroke="#92400e" stroke-width="1.5"/>')
        elems.append(f'<rect x="{cx - 12}" y="{top + 22}" width="24" height="{bh - 22}" rx="6" fill="{col}" fill-opacity="0.75" stroke="#1e3a8a" stroke-width="1.4"/>')
        elems.append(f'<text x="{cx}" y="{top - 4}" text-anchor="middle" font-size="10.5" font-weight="900" fill="#dc2626">{cm} cm</text>')
        elems.append(f'<text x="{cx}" y="134" text-anchor="middle" font-size="11" font-weight="800" fill="#1e293b">{name}</text>')
    return _svg_wrap("".join(elems), 360, 146, cls="wb-svg", label="四名二年级女生身高图 P Q R S", max_w=370)


def _svg_plants_pq_table():
    """S25 Paper 2 Q3: Plant P on table (sunlight+water -> 6 leaves), Plant Q under table (water only -> 2 leaves)."""
    inner = (
        '<rect x="2" y="2" width="356" height="150" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        '<circle cx="40" cy="28" r="13" fill="#facc15" stroke="#eab308" stroke-width="2"/>'
        # Table
        '<rect x="34" y="84" width="112" height="8" fill="#b45309"/>'
        '<rect x="42" y="92" width="7" height="44" fill="#92400e"/><rect x="131" y="92" width="7" height="44" fill="#92400e"/>'
        # Before: P=4 leaves, Q=4 leaves
        '<rect x="64" y="68" width="22" height="16" fill="#d97706"/>'
        '<line x1="75" y1="68" x2="75" y2="48" stroke="#15803d" stroke-width="2"/>'
        '<text x="95" y="62" font-size="10.5" font-weight="900" fill="#166534">P（4片）</text>'
        '<rect x="94" y="120" width="22" height="16" fill="#d97706"/>'
        '<line x1="105" y1="120" x2="105" y2="102" stroke="#15803d" stroke-width="2"/>'
        '<text x="122" y="118" font-size="10.5" font-weight="900" fill="#475569">Q（4片）</text>'
        # Arrow
        '<path d="M156,82 L196,82" stroke="#2563eb" stroke-width="2.6"/>'
        '<polygon points="196,76 206,82 196,88" fill="#2563eb"/>'
        '<text x="180" y="72" text-anchor="middle" font-size="9.5" font-weight="800" fill="#1d4ed8">两星期后</text>'
        # After table
        '<circle cx="222" cy="28" r="13" fill="#facc15" stroke="#eab308" stroke-width="2"/>'
        '<rect x="218" y="84" width="118" height="8" fill="#b45309"/>'
        '<rect x="226" y="92" width="7" height="44" fill="#92400e"/><rect x="321" y="92" width="7" height="44" fill="#92400e"/>'
        # After P: 6 leaves (3 pairs)
        '<rect x="246" y="68" width="22" height="16" fill="#d97706"/>'
        '<line x1="257" y1="68" x2="257" y2="34" stroke="#15803d" stroke-width="2.2"/>'
        '<ellipse cx="250" cy="60" rx="6" ry="3" fill="#22c55e"/><ellipse cx="264" cy="60" rx="6" ry="3" fill="#22c55e"/>'
        '<ellipse cx="250" cy="50" rx="6" ry="3" fill="#22c55e"/><ellipse cx="264" cy="50" rx="6" ry="3" fill="#22c55e"/>'
        '<ellipse cx="250" cy="40" rx="6" ry="3" fill="#22c55e"/><ellipse cx="264" cy="40" rx="6" ry="3" fill="#22c55e"/>'
        '<text x="278" y="54" font-size="10.5" font-weight="900" fill="#166534">P（6片叶）</text>'
        # After Q: 2 leaves (wilted)
        '<rect x="274" y="120" width="22" height="16" fill="#d97706"/>'
        '<line x1="285" y1="120" x2="285" y2="108" stroke="#a16207" stroke-width="2"/>'
        '<ellipse cx="279" cy="112" rx="5" ry="2.5" fill="#ca8a04"/><ellipse cx="291" cy="112" rx="5" ry="2.5" fill="#ca8a04"/>'
        '<text x="304" y="118" font-size="10.5" font-weight="900" fill="#92400e">Q（2片）</text>'
    )
    return _svg_wrap(inner, 360, 154, cls="wb-svg", label="植物 P（桌上阳光充足）与 Q（桌下无阳光）两星期后对比图", max_w=380)


def _svg_river_mountain():
    """S30 Paper 2 Q8: River flowing from mountain top (high) down to low ground."""
    inner = (
        '<rect x="2" y="2" width="326" height="136" rx="12" fill="#f0fdf4" stroke="#86efac" stroke-width="1.5"/>'
        '<polygon points="48,116 146,18 242,116" fill="#bbf7d0" stroke="#15803d" stroke-width="1.8"/>'
        '<polygon points="154,116 232,42 308,116" fill="#dcfce7" stroke="#15803d" stroke-width="1.6"/>'
        # River path
        '<path d="M148,24 C172,44 128,56 154,76 C176,92 126,108 106,126 L138,126 C158,108 202,92 174,74 C150,56 184,42 154,24 Z" fill="#38bdf8" stroke="#0284c7" stroke-width="1.6"/>'
        '<text x="146" y="15" text-anchor="middle" font-size="10.5" font-weight="900" fill="#166534">高处（山顶）</text>'
        '<text x="74" y="128" text-anchor="middle" font-size="10.5" font-weight="900" fill="#0369a1">低处（下游）</text>'
    )
    return _svg_wrap(inner, 330, 140, cls="wb-svg wb-svg-sm", label="山间河流天然水源图示", max_w=330)


META = {
    "id": "s2-sc-v4-assessment",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "SC",
    "subject_zh": "科学",
    "volume": "V4",
    "topic_num": 11,
    "title_zh": "V4 综合评审与年终评估",
    "title_en": "Volume 4 Assessments (总评审 · 评估 2 · 年终评审试卷一与二)",
    "subtitle": "CW Tuition Centre · S2 SC V4 完整互动评审册（第 1–30 页 · 含全年 10 单元核心总复习实验室）",
    "accent": "#2563eb",
    "accent_dark": "#1d4ed8",
    "accent_soft": "#eff6ff",
    "ui_lang": "zh",
    "sol_label": "🔬 科学解析与参考答案",
    "drive_source_url": "https://drive.google.com/file/d/1qXYyp06K6nsbdxBErTU74I7OZ8fBsoMK/view",
    "lab_type": "s2_sc_lab",
    "lab_config": {
        "title": "二年级科学 · 全年 10 大单元年终总复习实验室",
        "cards": [
            {
                "group": "科学技能与规则",
                "icon": "🔬",
                "term": "单元 1–2：科学程序技能与科学室规则",
                "summary": "四大基础技能：观察、分类、测量和应用数目、沟通（绘图、书写、口述、信息与通信技术）。科学室规则：需获老师允许才进入、不可尝任何科学物质、发生意外立刻报告老师。",
                "example": "用量筒排水法测石头体积：23 cm³ − 15 cm³ = 8 cm³。",
            },
            {
                "group": "生命科学",
                "icon": "🧒",
                "term": "单元 3–4：人类成长遗传与动物繁殖",
                "summary": "人类成长时体型、身高和体重增加，同龄人有成长差异；遗传特征来自父母/祖辈（如头发类型、虹膜颜色、肤色）。动物分为卵生（鳄鱼、蚂蚁、乌龟、鸡、蝴蝶、海龟）和胎生（羊、兔、猴、牛、鲸、熊猫）。",
                "example": "变态发育动物（青蛙、蝴蝶、蚊子、苍蝇）幼儿与妈妈不相似，成长时外形不断改变。",
            },
            {
                "group": "生命科学",
                "icon": "🌱",
                "term": "单元 5：植物的发芽与成长",
                "summary": "种子发芽三大基本需求：水、空气、适中的温度（不需要阳光）。植物生长三大基本需求：水、空气、阳光。植物成长时叶子数量增加、面积变大、茎变粗长高。",
                "example": "盖黑箱缺阳光、涂润滑油/罩密封塑料袋缺空气、不浇水缺水都会导致植物枯萎。",
            },
            {
                "group": "物理科学",
                "icon": "🔦",
                "term": "单元 6–7：光和暗 · 电",
                "summary": "光被不透明物体阻挡形成清晰影子；半透明（描图纸）形成模糊影子；透明（玻璃）几乎不形成影子。月球本身不是光源，反射太阳光。完整电路由干电池（提供电流）、开关（接通/截断电路）、灯泡（发出光亮）与电线组成；金属是电导体，塑料/木/橡皮是电的绝缘体。",
                "example": "铁钉、铁尺、铁钥匙、铁棒可替代开关让灯泡发亮。",
            },
            {
                "group": "材料科学",
                "icon": "🧪",
                "term": "单元 8：混合物",
                "summary": "六大分离法：用手、用筛子（大小不同）、用磁铁（磁性与非磁性）、漂浮法（轻浮重沉）、用滤纸（不溶固体与液体）、蒸发（分离已溶解的盐或糖）。加快溶解三因素：热水（高温）、搅拌、细小颗粒。",
                "example": "盐、糖、蜂蜜、炼乳会溶解；沙、面粉、茶叶、胡椒粉、叶子、铁钉不会溶解。",
            },
            {
                "group": "地球与工艺",
                "icon": "🌍",
                "term": "单元 9–10：地球与工艺",
                "summary": "天然水源：雨、河、湖、海、泉眼。水从高处往低处流；水流受阻会引发闪电式水灾与滋生蚊虫。水的循环：水→水蒸气→小水滴→云→雨→水。流动的空气是风。模型组件装配顺序：选模型→阅读图片说明手册挑组件→装配→相反次序拆卸→分类放回原装盒。",
                "example": "模型组件（创意模型箱）内含图片说明手册和各种组件。",
            },
        ],
        "classify": {
            "title": "年终综合分类挑战：物理 & 生物核心概念配对",
            "instruction": "先点击目标分类箱，再点击下方卡片归类！",
            "groups": [
                {"id": "cond", "label": "⚡ 电导体 / 有磁性（金属）", "color": "#2563eb"},
                {"id": "insul", "label": "🪵 电的绝缘体（非金属）", "color": "#059669"},
            ],
            "items": [
                {"label": "🔑 铁钥匙", "group": "cond"},
                {"label": "🔩 铁钉", "group": "cond"},
                {"label": "📏 铁尺", "group": "cond"},
                {"label": "📎 回形针", "group": "cond"},
                {"label": "🪵 木棒 / 木梳子", "group": "insul"},
                {"label": "🩹 橡皮", "group": "insul"},
                {"label": "🪢 绳子", "group": "insul"},
                {"label": "🥄 塑料汤匙", "group": "insul"},
            ],
        },
        "experiment": {
            "title": "互动复习实验台：植物发芽 vs 植物生长需求对比",
            "prompt": "点击切换 3 个典型考试实验情境，快速区分「种子发芽」与「幼苗生长」的必考陷阱！",
            "cases": [
                {
                    "label": "🌰 种子放在暗柜（有湿棉花 + 空气 + 室温）",
                    "icon": "🌱",
                    "status": "ok",
                    "result": "种子顺利发芽长出小根小芽！",
                    "conclusion": "种子发芽只需要水、空气和适中的温度，不需要阳光！",
                },
                {
                    "label": "🪴 幼苗放在桌下暗处（每天浇水，有空气，缺阳光）",
                    "icon": "🥀",
                    "status": "warn",
                    "result": "两星期后叶片枯黄脱落（4片减至2片）！",
                    "conclusion": "生长中的植物必须获得阳光、水和空气三种基本需求。",
                },
                {
                    "label": "🛢️ 植物表面涂润滑油 / 套紧密封塑料袋",
                    "icon": "🍂",
                    "status": "err",
                    "result": "几天后植物枯萎死亡！",
                    "conclusion": "润滑油或密封塑料袋阻隔了空气，植物因缺乏空气而枯萎。",
                },
            ],
        },
    },
    "modules": [
        {"id": "m1", "label": "总评审", "range": "第 1–8 页", "title": "总评审（A–L 全年综合）"},
        {"id": "m2", "label": "评估 2", "range": "第 9–16 页", "title": "评估 2（选择题与作答题）"},
        {"id": "m3", "label": "评审试卷一", "range": "第 17–22 页", "title": "年终评审 · 试卷一（40 题）"},
        {"id": "m4", "label": "评审试卷二", "range": "第 23–30 页", "title": "年终评审 · 试卷二（8 大题）"},
    ],
}


PAGES = [
    # ===================== PAGE 1 (S01: 总评审 A, B) =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 总评审（A 科学程序技能 & B 条形统计图）",
        "sections": [
            {
                "code": "A",
                "title": "写出以下学生所使用的科学程序技能。（6%）",
                "skill": "辨识沟通、分类与观察三种科学程序技能",
                "stimulus": "<b>参考词库：</b>观察 ｜ 沟通 ｜ 分类",
                "questions": [
                    {
                        "id": "s2scv4a-p1-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "图 1：女学生指着黑板上的狮子图片，手里拿着报告向大家讲解介绍。她使用的是哪项技能？",
                        "options": ["观察", "沟通", "分类"],
                        "answer": "沟通",
                        "solution": "官方答案：沟通。向他人讲解、展示图片和口述报告属于「沟通」。",
                    },
                    {
                        "id": "s2scv4a-p1-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "图 2：男学生把书本按类别（ANIMALS、PLANTS、LANGUAGES）整齐放上不同的书架。他使用的是哪项技能？",
                        "options": ["观察", "沟通", "分类"],
                        "answer": "分类",
                        "solution": "官方答案：分类。按照相同特征将图书分门别类摆放属于「分类」。",
                    },
                    {
                        "id": "s2scv4a-p1-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "图 3：女学生举起杯子凑近鼻子嗅闻并仔细查看杯中液体。她使用的是哪项技能？",
                        "options": ["观察", "沟通", "分类"],
                        "answer": "观察",
                        "solution": "官方答案：观察。运用感官（视觉、嗅觉等）收集物体的特征资料属于「观察」。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "根据以下资料，选出能代表学生体重与身高的条形统计图。（4% · KBAT）",
                "skill": "将数据表格对应到正确的条形统计图",
                "stimulus": (
                    "<table class='wb-table'><tr><th>学生</th><th>文川</th><th>康来</th><th>巴都</th></tr>"
                    "<tr><td><b>体重</b></td><td>27 公斤</td><td>38 公斤</td><td>27 公斤</td></tr>"
                    "<tr><td><b>身高</b></td><td>125 厘米</td><td>90 厘米</td><td>110 厘米</td></tr></table>"
                    + _svg_bar_charts_b()
                ),
                "questions": [
                    {
                        "id": "s2scv4a-p1-B1",
                        "num": "B [KBAT]",
                        "type": "multi_select",
                        "prompt": "选出所有能正确代表上表体重或身高的条形统计图（共 2 幅）：",
                        "options": [
                            "图 1（体重：文川与巴都一样高，康来最高）",
                            "图 2（身高：文川与巴都一样高，康来最矮）",
                            "图 3（身高：文川最高、巴都第二、康来最矮）",
                        ],
                        "answers": [
                            "图 1（体重：文川与巴都一样高，康来最高）",
                            "图 3（身高：文川最高、巴都第二、康来最矮）",
                        ],
                        "solution": "官方答案：图 1（✓）和图 3（✓）。体重：文川 27 kg = 巴都 27 kg < 康来 38 kg（图 1 正确）；身高：文川 125 cm > 巴都 110 cm > 康来 90 cm（图 3 正确，图 2 误把巴都画得与文川同高）。",
                    }
                ],
            },
        ],
    },
    # ===================== PAGE 2 (S02: 总评审 C, D) =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 总评审（C 动物繁殖 & D 向日葵生长过程）",
        "sections": [
            {
                "code": "C",
                "title": "根据以下动物的繁殖方法，选出「胎生」或「卵生」。（12%）",
                "skill": "区分常见动物的卵生与胎生繁殖方式",
                "questions": [
                    {
                        "id": "s2scv4a-p2-C1",
                        "num": "1–6",
                        "type": "true_false_group",
                        "prompt": "判断下列 6 种动物的繁殖方式：",
                        "labels": ["卵生", "胎生"],
                        "statements": [
                            {"text": "1. 🐊 鳄鱼", "answer": True},
                            {"text": "2. 🐐 山羊", "answer": False},
                            {"text": "3. 🐜 蚂蚁", "answer": True},
                            {"text": "4. 🐢 乌龟", "answer": True},
                            {"text": "5. 🐇 兔子", "answer": False},
                            {"text": "6. 🐒 猴子", "answer": False},
                        ],
                        "solution": "官方答案：1 卵生（鳄鱼）、2 胎生（山羊）、3 卵生（蚂蚁）、4 卵生（乌龟）、5 胎生（兔子）、6 胎生（猴子）。",
                    }
                ],
            },
            {
                "code": "D",
                "title": "从种子开始，以 a 至 e，顺序排列向日葵的生长过程。（10%）",
                "skill": "排列植物的生命周期顺序",
                "questions": [
                    {
                        "id": "s2scv4a-p2-D1",
                        "num": "1–5",
                        "type": "order",
                        "prompt": "按向日葵从种子到开花的生长先后顺序点击排列（a → b → c → d → e）：",
                        "items": [
                            "图 1（破土冒出嫩芽并长出根部）",
                            "图 2（种子裂开长出幼根）",
                            "图 3（长大并开出向日葵花朵）",
                            "图 4（长出多片绿叶的幼苗）",
                            "图 5（向日葵种子）",
                        ],
                        "answer": [
                            "图 5（向日葵种子）",
                            "图 2（种子裂开长出幼根）",
                            "图 1（破土冒出嫩芽并长出根部）",
                            "图 4（长出多片绿叶的幼苗）",
                            "图 3（长大并开出向日葵花朵）",
                        ],
                        "solution": "官方答案：图 5 (a) → 图 2 (b) → 图 1 (c) → 图 4 (d) → 图 3 (e)。",
                    }
                ],
            },
        ],
    },
    # ===================== PAGE 3 (S03: 总评审 E, F) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 总评审（E 种子发芽需求 & F 植物生长实验）",
        "sections": [
            {
                "code": "E",
                "title": "圈出种子发芽的基本需求。（6%）",
                "skill": "掌握种子发芽的三大必要条件",
                "questions": [
                    {
                        "id": "s2scv4a-p3-E1",
                        "num": "E",
                        "type": "multi_select",
                        "prompt": "从以下 6 项中选出<b>种子发芽</b>的 3 个基本需求：",
                        "options": ["适中的温度", "阳光", "水分", "花盆", "空气", "土壤"],
                        "answers": ["适中的温度", "水分", "空气"],
                        "solution": "官方答案：适中的温度、水分、空气。（种子发芽不需要阳光、花盆或土壤。）",
                    }
                ],
            },
            {
                "code": "F",
                "title": "回答问题。（9%）",
                "skill": "分析植物缺水实验原因并预测黑暗环境的结果（KBAT）",
                "stimulus": "<b>实验情境：</b>思玲把两盆相同的植物 X 和 Y 放置在室外阳光下，并<b>每天只为植物 Y 浇水</b>（不给 X 浇水）。一个星期后，植物 X 枯萎倒下，植物 Y 长得更高更茂盛。",
                "questions": [
                    {
                        "id": "s2scv4a-p3-F1a",
                        "num": "1(a) [KBAT]",
                        "type": "text",
                        "prompt": "根据一个星期后两盆植物的生存情况，写出植物 X 枯萎的原因：",
                        "answers": ["植物X缺乏水分", "缺乏水分", "没有水", "缺少水分"],
                        "accept_keywords": [["缺", "没"], ["水"]],
                        "hint": "思考：思玲每天只给植物 Y 浇水，植物 X 缺少了什么基本需求？",
                        "solution": "官方答案：植物 X 缺乏水分。",
                    },
                    {
                        "id": "s2scv4a-p3-F1b",
                        "num": "1(b) [KBAT]",
                        "type": "text",
                        "prompt": "写出植物 Y 茁壮成长的原因：",
                        "answers": ["植物Y获得充足的水分", "植物Y获得基本需求", "获得充足的水分", "有足够的水"],
                        "accept_keywords": [["水", "基本需求"], ["充足", "足够", "获得", "有"]],
                        "solution": "官方答案：植物 Y 获得充足的水分 / 基本需求。",
                    },
                    {
                        "id": "s2scv4a-p3-F2a",
                        "num": "2(a) [KBAT]",
                        "type": "text",
                        "prompt": "如果思玲把这两盆植物都放置在<b>黑暗的房间</b>里，并每天只为植物 Y 浇水。预测两个星期后<b>植物 X</b> 的生存情况：",
                        "answers": ["枯萎", "植物X会枯萎", "枯死", "会枯萎"],
                        "accept_keywords": [["枯萎", "枯死", "死"]],
                        "solution": "官方答案：枯萎。（既缺阳光又缺水。）",
                    },
                    {
                        "id": "s2scv4a-p3-F2b",
                        "num": "2(b) [KBAT]",
                        "type": "text",
                        "prompt": "预测两个星期后<b>植物 Y</b> 的生存情况：",
                        "answers": ["枯萎", "植物Y会枯萎", "枯死", "会枯萎"],
                        "accept_keywords": [["枯萎", "枯死", "死"]],
                        "solution": "官方答案：枯萎。（虽然每天浇水，但在黑暗房间里缺少阳光，植物同样会枯萎。）",
                    },
                    {
                        "id": "s2scv4a-p3-F3",
                        "num": "3",
                        "type": "text",
                        "prompt": "写出生长中的植物所需的三个基本需求：",
                        "answers": ["水、空气和阳光", "水，空气，阳光", "水分、空气和阳光", "阳光、水和空气"],
                        "accept_keywords": [["水"], ["空气"], ["阳光"]],
                        "solution": "官方答案：水、空气和阳光。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 4 (S04: 总评审 G, H) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 总评审（G 光源分类 & H 书本影子）",
        "sections": [
            {
                "code": "G",
                "title": "回答问题。（8% · KBAT）",
                "skill": "根据是否发光分类光源与非光源",
                "stimulus": (
                    "<p>伟伦观察了六种物体，根据物体是否会发光的特性分成两组：</p>"
                    "<table class='wb-table'><tr><th>组 X（会发光）</th><th>组 Y（不会发光）</th></tr>"
                    "<tr><td>🕯️ 点燃的蜡烛、💡 台灯、🔦 手电筒</td><td>☕ 杯子、📖 书本、✏️ 铅笔</td></tr></table>"
                ),
                "questions": [
                    {
                        "id": "s2scv4a-p4-G1",
                        "num": "1",
                        "type": "text",
                        "prompt": "写出另一个可以归类在<b>组 Y</b>（不会发光）的物品：",
                        "answers": ["衣服", "桌子", "椅子", "橡皮", "尺", "书包", "球", "鞋子", "石头", "剪刀"],
                        "accept_keywords": [["衣", "桌", "椅", "橡皮", "尺", "包", "球", "鞋", "石", "碗", "笔", "纸", "帽", "剪", "镜", "勺", "盘"]],
                        "hint": "写出任何一种自身不会发光的日常物品（如：衣服、桌子、橡皮、尺等）。",
                        "solution": "官方答案：衣服（或任何合理的不会发光的物品）。",
                    },
                    {
                        "id": "s2scv4a-p4-G2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "太阳应该被归类在哪一组？",
                        "options": ["组 X", "组 Y"],
                        "answer": "组 X",
                        "solution": "官方答案：组 X。",
                    },
                    {
                        "id": "s2scv4a-p4-G3",
                        "num": "3",
                        "type": "text",
                        "prompt": "根据你在 (2) 的答案，写出一个原因：",
                        "answers": ["太阳会发光", "太阳会发出光", "因为太阳会发光"],
                        "accept_keywords": [["太阳", "它"], ["发光", "发出光"]],
                        "solution": "官方答案：太阳会发光。",
                    },
                    {
                        "id": "s2scv4a-p4-G4",
                        "num": "4",
                        "type": "text",
                        "prompt": "根据组 X 物体的特性，这些物体可称作什么？",
                        "answers": ["光源"],
                        "solution": "官方答案：光源。",
                    },
                ],
            },
            {
                "code": "H",
                "title": "哪个最有可能是书本所形成的影子？画钩 (✓)。（3% · KBAT）",
                "skill": "辨识不透明物体形成清晰影子",
                "questions": [
                    {
                        "id": "s2scv4a-p4-H1",
                        "num": "H [KBAT]",
                        "type": "choice",
                        "prompt": "书本是不透明物体，下方两张影子图中哪一张最有可能是书本形成的影子？",
                        "options": [
                            "左图（边缘锐利、乌黑清晰的影子）",
                            "右图（淡灰色、边缘模糊的影子）",
                        ],
                        "answer": "左图（边缘锐利、乌黑清晰的影子）",
                        "solution": "官方答案：左图（✓）。书本是不透明物体，不能让光透过，因此会形成「清晰」的影子。",
                    }
                ],
            },
        ],
    },
    # ===================== PAGE 5 (S05: 总评审 I, J, K) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 总评审（I 电路元件、J 分离混合物、K 水循环）",
        "sections": [
            {
                "code": "I",
                "title": "写出以下电路元件的功能。（6%）",
                "skill": "掌握干电池、开关与灯泡的功能",
                "stimulus": _svg_circuit_labeled(),
                "questions": [
                    {
                        "id": "s2scv4a-p5-I1",
                        "num": "1–3",
                        "type": "word_bank",
                        "prompt": "从词库中选出电路图中 1、2、3 号元件的功能：",
                        "bank": ["发出光亮", "接通或截断电路", "提供电流"],
                        "items": [
                            {"before": "1. 干电池：", "after": "", "answer": "提供电流"},
                            {"before": "2. 开关：", "after": "", "answer": "接通或截断电路"},
                            {"before": "3. 灯泡：", "after": "", "answer": "发出光亮"},
                        ],
                        "solution": "官方答案：1 提供电流；2 接通或截断电路；3 发出光亮。",
                    }
                ],
            },
            {
                "code": "J",
                "title": "写出以下各种分离混合物的方法。（6%）",
                "skill": "看图辨识蒸发、用滤纸与漂浮法",
                "questions": [
                    {
                        "id": "s2scv4a-p5-J1",
                        "num": "1–3",
                        "type": "word_bank",
                        "prompt": "根据三幅实验图示，从词库中选出对应的分离方法：",
                        "bank": ["用磁铁", "漂浮法", "蒸发", "用滤纸"],
                        "items": [
                            {"before": "图 1（太阳晒干盐水留下盐）：", "after": "", "answer": "蒸发"},
                            {"before": "图 2（把液体倒入装有滤纸的漏斗与锥形瓶）：", "after": "", "answer": "用滤纸"},
                            {"before": "图 3（加水使树叶浮在水面、石子沉在杯底）：", "after": "", "answer": "漂浮法"},
                        ],
                        "solution": "官方答案：1 蒸发；2 用滤纸；3 漂浮法。",
                    }
                ],
            },
            {
                "code": "K",
                "title": "哪些是「水的循环」的重要性？画钩 (✓)。（6% · KBAT）",
                "skill": "理解自然界水的循环对气候与生物的重要性",
                "questions": [
                    {
                        "id": "s2scv4a-p5-K1",
                        "num": "K [KBAT]",
                        "type": "multi_select",
                        "prompt": "选出所有正确的「水的循环」的重要性（共 3 项）：",
                        "options": [
                            "1. 让气候变得凉爽。",
                            "2. 确保地球上的水不会干涸。",
                            "3. 确保人们不会污染水源。",
                            "4. 为生物提供水源，让生物能够继续生存。",
                        ],
                        "answers": [
                            "1. 让气候变得凉爽。",
                            "2. 确保地球上的水不会干涸。",
                            "4. 为生物提供水源，让生物能够继续生存。",
                        ],
                        "solution": "官方答案：1, 2, 4。水的循环能调节气温让气候凉爽、确保地球水源循环不干涸、持续为生物提供生存所需的水源（但无法阻止人类污染水源）。",
                    }
                ],
            },
        ],
    },
    # ===================== PAGE 6 (S06: 总评审 L 1–4) =====================
    {
        "page": 6,
        "module": "m1",
        "title": "第 6 页 · 总评审（L 选择题 第 1–4 题）",
        "sections": [
            {
                "code": "L",
                "title": "圈出正确的答案。（24% · 第 1–4 题）",
                "skill": "科学室规则、动物繁殖与植物向光性",
                "questions": [
                    {
                        "id": "s2scv4a-p6-L1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "图 1 显示一名学生指着一杯科学物质说：「这应该是盐水，让我尝一尝。」你会给这个学生什么忠告？",
                        "options": [
                            "A  必须戴上手套",
                            "B  必须使用玻璃棒",
                            "C  应该先闻该物质的气味",
                            "D  不可尝任何科学物质",
                        ],
                        "answer": "D  不可尝任何科学物质",
                        "solution": "官方答案：D。在科学室里严禁品尝任何科学物质，以免中毒或受伤。",
                    },
                    {
                        "id": "s2scv4a-p6-L2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "图 2 显示一只母鸡。哪一种动物的繁殖方法和这个动物相同？",
                        "options": ["A  蝴蝶", "B  牛", "C  羊", "D  鲸"],
                        "answer": "A  蝴蝶",
                        "solution": "官方答案：A。母鸡是卵生动物，蝴蝶也是卵生动物；牛、羊和鲸都是胎生动物。",
                    },
                    {
                        "id": "s2scv4a-p6-L3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "哪种动物所产下的卵最多？",
                        "options": ["A  海龟", "B  企鹅", "C  鸽子", "D  蚊子"],
                        "answer": "D  蚊子",
                        "solution": "官方答案：D。蚊子一次可产下数百粒卵（且繁殖频繁），比海龟、企鹅和鸽子产卵更多。",
                    },
                    {
                        "id": "s2scv4a-p6-L4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "图 3 显示一棵放在箱子里的植物朝右侧的小洞口方向弯曲生长（箱外有太阳）。为什么植物会朝洞口的方向生长？",
                        "options": [
                            "A  为了吸收空气",
                            "B  为了吸收水分",
                            "C  为了吸收阳光",
                            "D  箱子里温度太低",
                        ],
                        "answer": "C  为了吸收阳光",
                        "solution": "官方答案：C。植物的嫩芽会向有阳光的洞口生长，以获取阳光制造食物。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 7 (S07: 总评审 L 5–8) =====================
    {
        "page": 7,
        "module": "m1",
        "title": "第 7 页 · 总评审（L 选择题 第 5–8 题）",
        "sections": [
            {
                "code": "L",
                "title": "圈出正确的答案。（第 5–8 题）",
                "skill": "影子方向、光源、电路故障与筛子功能",
                "questions": [
                    {
                        "id": "s2scv4a-p7-L5",
                        "num": "5 [KBAT]",
                        "type": "choice",
                        "prompt": f"图 4 显示一个正方锥体产生了<b>正方形</b>的影子。哪项是光源照射该物体的方向？{_svg_pyramid_shadow()}",
                        "options": ["A（正上方）", "B（左侧）", "C（右侧）", "D（斜前方）"],
                        "answer": "A（正上方）",
                        "solution": "官方答案：A。从正上方（A）照射正方锥体时，其底面是正方形，因此在下方投射出正方形影子（侧面照射会得到三角形影子）。",
                    },
                    {
                        "id": "s2scv4a-p7-L6",
                        "num": "6",
                        "type": "choice",
                        "prompt": "月球夜晚发出的光是来自哪个光源？",
                        "options": ["A  地球", "B  太阳", "C  星星", "D  月球自己便是光源"],
                        "answer": "B  太阳",
                        "solution": "官方答案：B。月球本身不会发光，夜晚看到的月光是月球反射太阳的光。",
                    },
                    {
                        "id": "s2scv4a-p7-L7",
                        "num": "7",
                        "type": "choice",
                        "prompt": "图 5 显示一个电路（开关拉起呈断开状态）。为什么灯泡不会亮？",
                        "options": [
                            "A  干电池的数量太少",
                            "B  灯泡坏了",
                            "C  电线弯曲",
                            "D  电路没有接通",
                        ],
                        "answer": "D  电路没有接通",
                        "solution": "官方答案：D。图中的开关没有按下，电路处于断开状态（没有接通），电流无法通过。",
                    },
                    {
                        "id": "s2scv4a-p7-L8",
                        "num": "8 [KBAT]",
                        "type": "choice",
                        "prompt": "图 6 显示一个筛子。这个工具的功能是什么？",
                        "options": [
                            "A  吸住磁性物质",
                            "B  收集蒸发后的盐粒",
                            "C  让细小的物质通过",
                            "D  分开面粉和爽身粉",
                        ],
                        "answer": "C  让细小的物质通过",
                        "solution": "官方答案：C。筛子上的细小网孔能让细小的物质通过，留下体积较大的物体。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 8 (S08: 总评审 L 9–12) =====================
    {
        "page": 8,
        "module": "m1",
        "title": "第 8 页 · 总评审（L 选择题 第 9–12 题）",
        "sections": [
            {
                "code": "L",
                "title": "圈出正确的答案。（第 9–12 题）",
                "skill": "加快溶解、水的循环、空气存在与模型装配步骤",
                "questions": [
                    {
                        "id": "s2scv4a-p8-L9",
                        "num": "9",
                        "type": "choice",
                        "prompt": "哪个方法能让咖啡里的白糖更快溶解？",
                        "options": [
                            "A  加入冰块",
                            "B  用较粗的白糖",
                            "C  倒掉一些咖啡",
                            "D  快速搅拌",
                        ],
                        "answer": "D  快速搅拌",
                        "solution": "官方答案：D。快速搅拌能加快白糖在水里的溶解速度。",
                    },
                    {
                        "id": "s2scv4a-p8-L10",
                        "num": "10",
                        "type": "choice",
                        "prompt": "图 7 显示水受热升空成云、降水落回大地再流入海的自然现象。这个过程叫作什么？",
                        "options": [
                            "A  水的循环",
                            "B  空气的循环",
                            "C  天然水源",
                            "D  云和雨的循环",
                        ],
                        "answer": "A  水的循环",
                        "solution": "官方答案：A。自然界中水蒸发、凝结成云、降雨流回海洋的周而复始过程叫做「水的循环」。",
                    },
                    {
                        "id": "s2scv4a-p8-L11",
                        "num": "11",
                        "type": "choice",
                        "prompt": "哪项有关空气的说明是正确的？",
                        "options": [
                            "A  空气里只有氧气和二氧化碳",
                            "B  植物没有空气也能生存",
                            "C  土壤里没有空气",
                            "D  鱼儿靠水里的空气维持生命",
                        ],
                        "answer": "D  鱼儿靠水里的空气维持生命",
                        "solution": "官方答案：D。空气无处不在（水里和土壤里都有空气），鱼儿依靠溶解在水里的空气呼吸维生。",
                    },
                    {
                        "id": "s2scv4a-p8-L12",
                        "num": "12",
                        "type": "choice",
                        "prompt": "下面是组装模型的几个步骤：<br>P：从说明手册中选出所要组装的模型。<br>Q：把拆开的组件放回盒子里。<br>R：拿出组装模型所需要的组件。<br>S：进行装配。<br>T：拆卸模型。<br>哪项显示正确的步骤？",
                        "options": [
                            "A  P → R → S → T → Q",
                            "B  P → S → R → T → Q",
                            "C  R → P → S → T → Q",
                            "D  R → S → T → Q → P",
                        ],
                        "answer": "A  P → R → S → T → Q",
                        "solution": "官方答案：A（P → R → S → T → Q）。先选模型，再挑组件、装配，完成后拆卸并把组件放回盒子里。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 9 (S09: 评估 2 A 1–4) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 评估 2（A 选择题 第 1–4 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。（评估 2 · 40% · 第 1–4 题）",
                "skill": "体积测量、沟通方式、科学室规则与人类成长",
                "questions": [
                    {
                        "id": "s2scv4a-p9-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": f"石头的体积是多少？{_svg_cylinder_displacement()}",
                        "options": ["A  15 cm³", "B  23 cm³", "C  8 cm³"],
                        "answer": "C  8 cm³",
                        "solution": "官方答案：C。石头的体积 = 23 cm³ − 15 cm³ = 8 cm³。",
                    },
                    {
                        "id": "s2scv4a-p9-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "下图显示一个记录植物第 1 至第 4 星期叶子数量与高度的<b>数据表格</b>。这是哪种沟通方法？",
                        "options": ["A  绘图", "B  书写", "C  口述"],
                        "answer": "B  书写",
                        "solution": "官方答案：B。用文字与数字表格记录和呈现资料属于「书写」沟通方法。",
                    },
                    {
                        "id": "s2scv4a-p9-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "为什么嘉欣进入科学室后先将风扇（及窗户）打开？",
                        "options": [
                            "A  避免在科学室时觉得热",
                            "B  让科学室变得更光亮",
                            "C  让科学室里的空气流通",
                        ],
                        "answer": "C  让科学室里的空气流通",
                        "solution": "官方答案：C。进入科学室先打开窗户和风扇，是为了让科学室里的空气流通。",
                    },
                    {
                        "id": "s2scv4a-p9-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "俊杰发现他去年购买的校鞋已经不合脚了。这是因为他的 ________ 变大了。",
                        "options": ["A  身高", "B  体型", "C  体重"],
                        "answer": "B  体型",
                        "solution": "官方答案：B。脚掌变大、衣物鞋子变小不合穿，是因为成长过程中「体型」变大了。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 10 (S10: 评估 2 A 5–9) =====================
    {
        "page": 10,
        "module": "m2",
        "title": "第 10 页 · 评估 2（A 选择题 第 5–9 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。（第 5–9 题）",
                "skill": "人类遗传特征、动物繁殖分类与植物生长过程",
                "questions": [
                    {
                        "id": "s2scv4a-p10-A5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "下图显示古娜和她的父母（三人均是明显的卷发）。古娜遗传了她父母的哪个特征？",
                        "options": ["A  虹膜的颜色", "B  头发的类型", "C  能否卷起舌头"],
                        "answer": "B  头发的类型",
                        "solution": "官方答案：B。图中可见古娜和父母一样拥有卷发，属于遗传了「头发的类型」。",
                    },
                    {
                        "id": "s2scv4a-p10-A6",
                        "num": "6",
                        "type": "choice",
                        "prompt": "下图显示拥有相同特征的三种动物：<b>青蛙、蝴蝶、蜗牛</b>（皆为卵生动物）。哪种动物可以和以上的动物归为同一组？",
                        "options": ["A  海龟", "B  猴子", "C  马"],
                        "answer": "A  海龟",
                        "solution": "官方答案：A。青蛙、蝴蝶、蜗牛和海龟都是卵生动物；猴子和马是胎生动物。",
                    },
                    {
                        "id": "s2scv4a-p10-A7",
                        "num": "7",
                        "type": "choice",
                        "prompt": "下图显示两种动物：<b>鲸鱼和牛</b>。它们拥有什么共同点？",
                        "options": [
                            "A  生活在陆地上",
                            "B  产下幼儿",
                            "C  产下的卵的数量较多",
                        ],
                        "answer": "B  产下幼儿",
                        "solution": "官方答案：B。鲸鱼和牛都是胎生动物，共同点是「产下幼儿」。",
                    },
                    {
                        "id": "s2scv4a-p10-A8",
                        "num": "8",
                        "type": "choice",
                        "prompt": "以下哪项是植物对人类的重要性？",
                        "options": ["A  光的来源", "B  食物的来源", "C  水的来源"],
                        "answer": "B  食物的来源",
                        "solution": "官方答案：B。植物为人类和动物提供食物的来源（蔬果、谷物等）。",
                    },
                    {
                        "id": "s2scv4a-p10-A9",
                        "num": "9",
                        "type": "choice",
                        "prompt": "顺序排列植物生长的过程：<br>P — 植物会开花然后结出果实。<br>Q — 植物的幼苗会逐渐长成大树。<br>R — 种子发芽成幼苗。",
                        "options": ["A  Q, R, P", "B  R, P, Q", "C  R, Q, P"],
                        "answer": "C  R, Q, P",
                        "solution": "官方答案：C（R → Q → P）。种子先发芽成幼苗，再长成大树，最后开花结果。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 11 (S11: 评估 2 A 10–14) =====================
    {
        "page": 11,
        "module": "m2",
        "title": "第 11 页 · 评估 2（A 选择题 第 10–14 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。（第 10–14 题）",
                "skill": "植物需求、透明玻璃影子、光源与电导体/绝缘体",
                "questions": [
                    {
                        "id": "s2scv4a-p11-A10",
                        "num": "10",
                        "type": "choice",
                        "prompt": "图 10 显示一盆在阳光下、却被<b>密封透明袋罩住</b>的植物。为什么它会在几天后枯萎？",
                        "options": [
                            "A  没有获得足够的阳光",
                            "B  没有获得足够的养料",
                            "C  没有获得足够的空气",
                        ],
                        "answer": "C  没有获得足够的空气",
                        "solution": "官方答案：C。透明密封袋虽透光，但阻隔了新鲜空气进入，植物因缺乏空气而枯萎。",
                    },
                    {
                        "id": "s2scv4a-p11-A11",
                        "num": "11",
                        "type": "choice",
                        "prompt": "下图显示被放置在空地太阳下的一个<b>透明玻璃罐</b>。你观察到什么？",
                        "options": [
                            "A  玻璃罐所产生的影子的形状和玻璃罐子一样。",
                            "B  玻璃罐的影子是模糊的",
                            "C  玻璃罐在太阳下没有形成影子",
                        ],
                        "answer": "C  玻璃罐在太阳下没有形成影子",
                        "solution": "官方答案：C。透明玻璃能让大部分光线透过，因此在太阳下几乎没有形成影子。",
                    },
                    {
                        "id": "s2scv4a-p11-A12",
                        "num": "12",
                        "type": "choice",
                        "prompt": "以下哪项关于「电的绝缘体」的说明是正确的？",
                        "options": [
                            "A  会使灯泡发亮的物体",
                            "B  可以代替开关的物体",
                            "C  不能让电流通过的物体",
                        ],
                        "answer": "C  不能让电流通过的物体",
                        "solution": "官方答案：C。电的绝缘体是指「不能让电流通过的物体」。",
                    },
                    {
                        "id": "s2scv4a-p11-A13",
                        "num": "13",
                        "type": "choice",
                        "prompt": "以下哪个工具可以帮助我们在黑暗的房间里较容易看见四周的物体？",
                        "options": ["A  眼镜", "B  望远镜", "C  手电筒"],
                        "answer": "C  手电筒",
                        "solution": "官方答案：C。手电筒是光源，能发出光照亮黑暗的房间。",
                    },
                    {
                        "id": "s2scv4a-p11-A14",
                        "num": "14",
                        "type": "choice",
                        "prompt": "以下哪个物体可以让电路中的灯泡发亮？",
                        "options": ["A  铁钥匙", "B  绳子", "C  木梳子"],
                        "answer": "A  铁钥匙",
                        "solution": "官方答案：A。铁钥匙是金属制成的电导体，能让电流通过使灯泡发亮。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 12 (S12: 评估 2 A 15–20) =====================
    {
        "page": 12,
        "module": "m2",
        "title": "第 12 页 · 评估 2（A 选择题 第 15–20 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。（第 15–20 题）",
                "skill": "混合物、溶解速度、水源保护、风与模型组件",
                "questions": [
                    {
                        "id": "s2scv4a-p12-A15",
                        "num": "15",
                        "type": "choice",
                        "prompt": "以下哪项混合物能用磁铁来分离？",
                        "options": ["A  石头和沙子", "B  木块和沙子", "C  针和沙子"],
                        "answer": "C  针和沙子",
                        "solution": "官方答案：C。针有磁性，沙子没有磁性，可用磁铁分离。",
                    },
                    {
                        "id": "s2scv4a-p12-A16",
                        "num": "16",
                        "type": "choice",
                        "prompt": "以下哪个杯子里的糖溶解得<b>较慢</b>？",
                        "options": [
                            "A  冒热气的热水杯",
                            "B  室温水杯",
                            "C  装满冰块的冰水杯",
                        ],
                        "answer": "C  装满冰块的冰水杯",
                        "solution": "官方答案：C。水温越低，糖溶解得越慢，因此冰水杯里的糖溶解最慢。",
                    },
                    {
                        "id": "s2scv4a-p12-A17",
                        "num": "17",
                        "type": "choice",
                        "prompt": "把垃圾丢入水源会带来以下哪项影响？",
                        "options": [
                            "A  水流变得顺畅",
                            "B  水源受到污染",
                            "C  水生生物更健康",
                        ],
                        "answer": "B  水源受到污染",
                        "solution": "官方答案：B。乱丢垃圾会导致水源受到污染，危害水生生物与人类健康。",
                    },
                    {
                        "id": "s2scv4a-p12-A18",
                        "num": "18",
                        "type": "choice",
                        "prompt": "下图显示一艘<b>帆船</b>。以下哪项可以用来移动上述的交通工具？",
                        "options": ["A  水", "B  汽油", "C  流动的空气"],
                        "answer": "C  流动的空气",
                        "solution": "官方答案：C。帆船依靠风（流动的空气）吹动船帆前进。",
                    },
                    {
                        "id": "s2scv4a-p12-A19",
                        "num": "19",
                        "type": "choice",
                        "prompt": "以下哪个是「模型组件」（整套创意模型箱）？",
                        "options": [
                            "A  图片说明手册（小册子）",
                            "B  创意模型箱（含整套零件与手册的盒子）",
                            "C  散装零散部件盘",
                        ],
                        "answer": "B  创意模型箱（含整套零件与手册的盒子）",
                        "solution": "官方答案：B。按课本规范，整盒「创意模型箱」称为「模型组件」，里面的小册子是「图片说明手册」，单个零件叫「组件」。",
                    },
                    {
                        "id": "s2scv4a-p12-A20",
                        "num": "20",
                        "type": "choice",
                        "prompt": "装配模型时须阅读 ________ 以挑选所需的组件。",
                        "options": ["A  图片说明手册", "B  组件", "C  模型"],
                        "answer": "A  图片说明手册",
                        "solution": "官方答案：A。装配前必须先阅读「图片说明手册」来确认并挑选所需组件。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 13 (S13: 评估 2 B 1, 2, 3a–b) =====================
    {
        "page": 13,
        "module": "m2",
        "title": "第 13 页 · 评估 2（B 第 1–3 题上）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下各题。（评估 2 · 60% · 第 1–3 题）",
                "skill": "长度测量、科学室规则与同龄人成长差异",
                "questions": [
                    {
                        "id": "s2scv4a-p13-B1a",
                        "num": "1(a)",
                        "type": "number",
                        "prompt": f"图中铅笔的长度是多少 cm？{_svg_pencil_ruler_13cm()}",
                        "answer": "13",
                        "unit": "cm",
                        "solution": "官方答案：13 cm。铅笔末端对齐 0 cm，笔尖对齐 13 cm 刻度。",
                    },
                    {
                        "id": "s2scv4a-p13-B1b",
                        "num": "1(b)",
                        "type": "text",
                        "prompt": "该学生应用的科学程序技能是 ________。",
                        "answers": ["测量和应用数目", "测量与运用数目"],
                        "solution": "官方答案：测量和应用数目。",
                    },
                    {
                        "id": "s2scv4a-p13-B1c",
                        "num": "1(c)",
                        "type": "text",
                        "prompt": "除了直尺外，还有什么工具可用来测量长度？",
                        "answers": ["卷尺", "米尺", "卷尺/米尺", "皮尺", "软尺"],
                        "accept_keywords": [["卷尺", "米尺", "皮尺", "软尺", "量衣尺"]],
                        "solution": "官方答案：卷尺 / 米尺（接受任何合理的长度测量工具）。",
                    },
                    {
                        "id": "s2scv4a-p13-B2",
                        "num": "2 (a)–(e)",
                        "type": "inline_choice",
                        "prompt": "在正确的答案下画线（选出 5 条科学室规则的正确词语）：",
                        "segments": [
                            "(a) 学生 ", {"options": ["需要", "不需要"], "answer": "需要"}, " 获得老师的允许才可进入科学室。<br>",
                            "(b) 在进行实验前 ", {"options": ["必须", "不需"], "answer": "必须"}, " 仔细聆听老师的指示。<br>",
                            "(c) 学生 ", {"options": ["可以", "不可以"], "answer": "不可以"}, " 擅自拿走科学室的东西。<br>",
                            "(d) 我们应该 ", {"options": ["清理", "弄乱"], "answer": "清理"}, " 科学室才离开。<br>",
                            "(e) 如果在科学室里发生意外，我们应该 ", {"options": ["隐瞒", "报告"], "answer": "报告"}, " 老师。",
                        ],
                        "solution": "官方答案：(a) 需要；(b) 必须；(c) 不可以；(d) 清理；(e) 报告。",
                    },
                    {
                        "id": "s2scv4a-p13-B3a",
                        "num": "3(a)",
                        "type": "choice",
                        "prompt": "二年级红班的两名同龄学生国雄（手掌较小）和正康（手掌较大），谁的手掌比较大？",
                        "options": ["国雄", "正康"],
                        "answer": "正康",
                        "solution": "官方答案：正康。",
                    },
                    {
                        "id": "s2scv4a-p13-B3b",
                        "num": "3(b)",
                        "type": "text",
                        "prompt": "为什么他们的年龄相同，但是手掌的大小却不一样？",
                        "answers": ["因为年龄相同的人之间存在成长差异", "人类有成长差异", "每个人的成长有差异"],
                        "accept_keywords": [["成长", "个体", "发育"], ["差异", "不同", "不一样"]],
                        "hint": "提示：同龄人之间存在「成长差异」。",
                        "solution": "官方答案：因为年龄相同的人之间存在成长差异。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 14 (S14: 评估 2 B 3c–d, 4) =====================
    {
        "page": 14,
        "module": "m2",
        "title": "第 14 页 · 评估 2（B 第 3 题下 & 第 4 题）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下各题。（第 3(c)–(d) 题与第 4 题）",
                "skill": "人类成长变化、遗传概念与圆柱体影子形状",
                "questions": [
                    {
                        "id": "s2scv4a-p14-B3c",
                        "num": "3(c)",
                        "type": "text",
                        "prompt": "人类在成长的过程中还会经历哪些变化？（写出两项，如体重和身高）",
                        "answers": ["体重和身高", "身高和体重", "体重、身高", "身高、体重和体型"],
                        "accept_keywords": [["体重", "身高", "体型"]],
                        "solution": "官方答案：体重和身高（体型也会增加）。",
                    },
                    {
                        "id": "s2scv4a-p14-B3d",
                        "num": "3(d)",
                        "type": "choice",
                        "prompt": "国雄和正康（同班同学）都有黑色的直发和较浅的肤色。这说明国雄的这些特征遗传自正康吗？画「✓」。",
                        "options": ["是", "不是"],
                        "answer": "不是",
                        "solution": "官方答案：不是。孩子的特征只能遗传自亲生父母或祖辈，不会遗传自同学。",
                    },
                    {
                        "id": "s2scv4a-p14-B4a",
                        "num": "4(a)",
                        "type": "multi_select",
                        "prompt": "X 物体是一个<b>圆柱体</b>，被置放在靠近光源的地方。从顶部或侧面照射时，X 物体会形成以下哪两种影子？（官方答案：i 或 iii，请把两种可能形成的影子都选出）",
                        "options": [
                            "(i) 圆形影子",
                            "(ii) 菱形影子",
                            "(iii) 长方形影子",
                        ],
                        "answers": [
                            "(i) 圆形影子",
                            "(iii) 长方形影子",
                        ],
                        "solution": "官方答案：(i) 或 (iii)。从顶部/底部照射圆柱体形成圆形影子 (i)；从侧面照射圆柱体形成长方形影子 (iii)。",
                    },
                    {
                        "id": "s2scv4a-p14-B4b",
                        "num": "4(b)",
                        "type": "text",
                        "prompt": "K 物体在光源的照射下没有形成影子。K 物体可能是什么？",
                        "answers": ["透明的玻璃物体", "透明玻璃", "玻璃片", "透明玻璃片", "透明塑料片", "玻璃"],
                        "accept_keywords": [["玻璃", "透明"]],
                        "solution": "官方答案：透明的玻璃物体（接受任何合理的透明物体，如透明塑料片、玻璃片）。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 15 (S15: 评估 2 B 5, 6, 7) =====================
    {
        "page": 15,
        "module": "m2",
        "title": "第 15 页 · 评估 2（B 第 5、6、7 题）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下各题。（电路、混合物分离与水的循环排序）",
                "skill": "电导体解释、分离混合物方法与水循环 5 步骤",
                "stimulus": "<b>第 5 题图示：</b>一个完整电路由干电池、灯泡、电线与连接在电路中的物体 P 组成。",
                "questions": [
                    {
                        "id": "s2scv4a-p15-B5a",
                        "num": "5(a)",
                        "type": "choice",
                        "prompt": "以下哪个物体可以代替 P 物体使灯泡发亮？画「✓」。",
                        "options": ["铁钉", "橡皮"],
                        "answer": "铁钉",
                        "solution": "官方答案：铁钉。",
                    },
                    {
                        "id": "s2scv4a-p15-B5b",
                        "num": "5(b)",
                        "type": "text",
                        "prompt": "针对你在第 5 题 (a) 项中的答案，写出你的原因：",
                        "answers": ["因为铁钉是电导体，它能让电路中的电流通过，使灯泡发亮", "铁钉是电导体，能让电流通过"],
                        "accept_keywords": [["电导体", "导电", "电流通过"]],
                        "solution": "官方答案：因为铁钉是电导体，它能让电路中的电流通过，使灯泡发亮。",
                    },
                    {
                        "id": "s2scv4a-p15-B5c",
                        "num": "5(c)",
                        "type": "text",
                        "prompt": "P 物体被连接后灯泡还是不会发亮。写出一个可能导致灯泡不会发亮的原因：",
                        "answers": ["灯泡坏了", "干电池的电量耗尽", "电线没有完整连接", "灯丝烧坏", "干电池没电"],
                        "accept_keywords": [["灯泡", "干电池", "电池", "电线", "灯丝", "没电", "坏", "断", "松"]],
                        "solution": "官方答案：灯泡坏了 / 干电池的电量耗尽 / 电线没有完整连接 / 灯丝烧坏。",
                    },
                    {
                        "id": "s2scv4a-p15-B6",
                        "num": "6 (a)–(c)",
                        "type": "multi_text",
                        "prompt": "写出分离以下三组混合物的方法：",
                        "fields": [
                            {"label": "(a) R 物体的体积比 S 物体的体积大：", "answers": ["用筛子", "用手分离", "用手", "用筛子/用手分离", "筛子"], "display": "用筛子 / 用手分离"},
                            {"label": "(b) T 物体是由金属制成的；U 物体是由塑料制成的：", "answers": ["用磁铁", "使用磁铁", "磁铁"], "display": "用磁铁"},
                            {"label": "(c) W 物体是会溶解的物质；X 物体是不会溶解的物质：", "answers": ["用滤纸", "使用滤纸", "滤纸", "过滤法"], "display": "用滤纸"},
                        ],
                        "solution": "官方答案：(a) 用筛子 / 用手分离；(b) 用磁铁；(c) 用滤纸。",
                    },
                    {
                        "id": "s2scv4a-p15-B7",
                        "num": "7 (a)–(e)",
                        "type": "order",
                        "prompt": "顺序排列自然界水的循环过程（从第 1 步到第 5 步）：",
                        "items": [
                            "(a) 当云变重时，便会落下形成雨。",
                            "(b) 雨水重新流入大海。",
                            "(c) 水受热形成水蒸气。",
                            "(d) 水蒸气在空中受冷凝结成小水滴。",
                            "(e) 许多小水滴聚集成云。",
                        ],
                        "answer": [
                            "(c) 水受热形成水蒸气。",
                            "(d) 水蒸气在空中受冷凝结成小水滴。",
                            "(e) 许多小水滴聚集成云。",
                            "(a) 当云变重时，便会落下形成雨。",
                            "(b) 雨水重新流入大海。",
                        ],
                        "solution": "官方答案：(c) 1 → (d) 2 → (e) 3 → (a) 4 → (b) 5。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 16 (S16: 评估 2 B 8, 9) =====================
    {
        "page": 16,
        "module": "m2",
        "title": "第 16 页 · 评估 2（B 第 8、9 题）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下各题。（流动空气的利弊 & 模型组件名称）",
                "skill": "辨别风带来的好处与坏处及模型器材名称",
                "questions": [
                    {
                        "id": "s2scv4a-p16-B8",
                        "num": "8 (a)–(c)",
                        "type": "true_false_group",
                        "prompt": "在流动的空气（风）所带来的好处选「✓」，坏处选「✗」：",
                        "labels": ["✓ 好处", "✗ 坏处"],
                        "statements": [
                            {"text": "(a) 晾在晒衣绳上的湿衣服被风吹干", "answer": True},
                            {"text": "(b) 狂风大浪将海边椰树连根吹倒", "answer": False},
                            {"text": "(c) 帆船借助风力在海面航行", "answer": True},
                        ],
                        "solution": "官方答案：(a) ✓（帮助吹干衣物）；(b) ✗（强风造成破坏）；(c) ✓（推动帆船航行）。",
                    },
                    {
                        "id": "s2scv4a-p16-B9",
                        "num": "9 (a)–(b)",
                        "type": "multi_text",
                        "prompt": "写出以下两个物体的科学名称：",
                        "fields": [
                            {"label": "(a) 整盒「创意模型箱」：", "answers": ["模型组件"], "display": "模型组件"},
                            {"label": "(b) 教导如何装配模型的「创意模型箱说明小册子」：", "answers": ["图片说明手册"], "display": "图片说明手册"},
                        ],
                        "solution": "官方答案：(a) 模型组件；(b) 图片说明手册。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 17 (S17: 试卷一 1–4) =====================
    {
        "page": 17,
        "module": "m3",
        "title": "第 17 页 · 评审试卷一（第 1–4 题）",
        "sections": [
            {
                "code": "试卷一",
                "title": "这份试卷共有 40 题，全部题目必须作答。（1 小时 · 40 分 · 第 1–4 题）",
                "skill": "科学程序技能、处理标本与科学室规则",
                "questions": [
                    {
                        "id": "s2scv4a-p17-Q1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "哪个工具适合用来测量一棵幼苗的高度？",
                        "options": ["A  直尺", "B  烧杯", "C  电子秤", "D  秒表"],
                        "answer": "A  直尺",
                        "solution": "官方答案：A。直尺用于测量长度或高度；烧杯测液体体积、秤测质量、秒表测时间。",
                    },
                    {
                        "id": "s2scv4a-p17-Q2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "图 1 显示应用科学程序技能 P 的方法（左图：绘图记录蜗牛；右图：使用电脑呈现信息与通信技术）。以下哪项也是应用了科学程序技能 P？",
                        "options": ["A  分类", "B  书写", "C  观察", "D  触摸"],
                        "answer": "B  书写",
                        "solution": "官方答案：B。左图是「绘图」，右图是「信息与通信技术」，这些都是科学程序技能 P（沟通）的方法，「书写」同样属于沟通。",
                    },
                    {
                        "id": "s2scv4a-p17-Q3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "哪项显示正确及小心地处理标本？",
                        "options": [
                            "A  用手揪着小兔子的耳朵提起",
                            "B  徒手抓虫塞进容器",
                            "C  把蜗牛放进完全密闭无孔的罐子",
                            "D  把小动物轻轻放入带透气孔的透明观察罐并双手托稳",
                        ],
                        "answer": "D  把小动物轻轻放入带透气孔的透明观察罐并双手托稳",
                        "solution": "官方答案：D。活体标本需轻柔处理，放在有透气小孔的观察容器里确保空气流通。",
                    },
                    {
                        "id": "s2scv4a-p17-Q4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "哪名学生有遵守科学室规则？",
                        "options": [
                            "A  在科学室里打闹推挤",
                            "B  在实验桌旁偷喝瓶子里的液体",
                            "C  在科学室里发生器皿破损立刻举手报告老师",
                            "D  把固体废物与垃圾直接塞进水槽堵塞排水口",
                        ],
                        "answer": "C  在科学室里发生器皿破损立刻举手报告老师",
                        "solution": "官方答案：C。在科学室里不可嬉戏、不可饮食、不可将固体废物丢入水槽；发生意外应立即报告老师。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 18 (S18: 试卷一 5–14) =====================
    {
        "page": 18,
        "module": "m3",
        "title": "第 18 页 · 评审试卷一（第 5–14 题）",
        "sections": [
            {
                "code": "试卷一",
                "title": "评审试卷一（第 5–14 题）",
                "skill": "人类成长遗传、动物繁殖发育与种子发芽",
                "questions": [
                    {
                        "id": "s2scv4a-p18-Q5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "哪项在人类成长时会改变？",
                        "options": ["A  脸型", "B  体型", "C  头发类型", "D  虹膜的颜色"],
                        "answer": "B  体型",
                        "solution": "官方答案：B。随着年龄成长，人类的体型、身高和体重都会增加；头发类型和虹膜颜色属于遗传特征不会改变。",
                    },
                    {
                        "id": "s2scv4a-p18-Q6",
                        "num": "6",
                        "type": "choice",
                        "prompt": "我们的身体特征可遗传自谁？",
                        "options": ["A  姑姑", "B  父亲", "C  伯父", "D  姨妈"],
                        "answer": "B  父亲",
                        "solution": "官方答案：B。身体特征遗传自亲生父母或祖辈（爷爷奶奶、外公外婆），不会遗传自姑姑、伯父或姨妈。",
                    },
                    {
                        "id": "s2scv4a-p18-Q7",
                        "num": "7",
                        "type": "choice",
                        "prompt": "哪项是会遗传的特征？",
                        "options": ["A  手指的数量", "B  爱吃的食物", "C  虹膜的颜色", "D  喜欢进行的活动"],
                        "answer": "C  虹膜的颜色",
                        "solution": "官方答案：C。虹膜的颜色、肤色和头发类型都会遗传；饮食和活动喜好不会遗传。",
                    },
                    {
                        "id": "s2scv4a-p18-Q8",
                        "num": "8",
                        "type": "choice",
                        "prompt": "哪种是胎生动物？",
                        "options": ["A  企鹅", "B  鳄鱼", "C  蚂蚁", "D  熊猫"],
                        "answer": "D  熊猫",
                        "solution": "官方答案：D。熊猫是胎生哺乳动物；企鹅、鳄鱼和蚂蚁都是卵生动物。",
                    },
                    {
                        "id": "s2scv4a-p18-Q9",
                        "num": "9",
                        "type": "choice",
                        "prompt": "哪些动物一次产下大量幼儿？",
                        "options": ["A  牛和海豚", "B  猫和老鼠", "C  大象和老虎", "D  袋鼠和企鹅"],
                        "answer": "B  猫和老鼠",
                        "solution": "官方答案：B。猫和老鼠一次产下多只幼儿；牛、海豚、大象、袋鼠通常一次只产下 1 只幼儿。",
                    },
                    {
                        "id": "s2scv4a-p18-Q10",
                        "num": "10",
                        "type": "choice",
                        "prompt": "哪个是苍蝇的幼儿？",
                        "options": ["A  蛹", "B  蛆", "C  毛虫", "D  孑孓"],
                        "answer": "B  蛆",
                        "solution": "官方答案：B。苍蝇的幼虫叫「蛆」；毛虫是蝴蝶幼虫，孑孓是蚊子幼虫。",
                    },
                    {
                        "id": "s2scv4a-p18-Q11",
                        "num": "11",
                        "type": "choice",
                        "prompt": "哪种动物的幼儿与妈妈<b>不相似</b>？",
                        "options": ["A  狮子", "B  瓢虫", "C  蚱蜢", "D  马来貘"],
                        "answer": "B  瓢虫",
                        "solution": "官方答案：B。瓢虫经历完全变态发育，幼虫外形与成虫（妈妈）完全不同。",
                    },
                    {
                        "id": "s2scv4a-p18-Q12",
                        "num": "12",
                        "type": "choice",
                        "prompt": "图 2 显示三种动物：<b>青蛙、蝴蝶、苍蝇</b>。哪项有关这些动物的说明是正确的？",
                        "options": [
                            "A  会照顾幼儿",
                            "B  产卵的数量少",
                            "C  幼儿与妈妈长得相似",
                            "D  成长时外形会不断改变",
                        ],
                        "answer": "D  成长时外形会不断改变",
                        "solution": "官方答案：D。青蛙、蝴蝶和苍蝇在成长过程中外形都会经历显著变化（变态发育）。",
                    },
                    {
                        "id": "s2scv4a-p18-Q13",
                        "num": "13",
                        "type": "choice",
                        "prompt": "蝴蝶怎样保护它的卵？",
                        "options": [
                            "A  孵卵",
                            "B  产下少量的卵",
                            "C  卵被黏液包裹着",
                            "D  把卵藏在叶子背面",
                        ],
                        "answer": "D  把卵藏在叶子背面",
                        "solution": "官方答案：D。蝴蝶把卵产在叶子背面以躲避天敌，而且幼虫孵出后马上能吃叶子。",
                    },
                    {
                        "id": "s2scv4a-p18-Q14",
                        "num": "14",
                        "type": "choice",
                        "prompt": "图 3 显示一粒种子正在经历<b>发芽</b>的过程。在该过程中，植物需要什么？",
                        "options": [
                            "A  水和阳光",
                            "B  水、阳光和空气",
                            "C  水、空气和适中的温度",
                            "D  水、阳光、空气和适中的温度",
                        ],
                        "answer": "C  水、空气和适中的温度",
                        "solution": "官方答案：C。种子发芽的过程只需要水、空气和适中的温度（不需要阳光）。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 19 (S19: 试卷一 15–23) =====================
    {
        "page": 19,
        "module": "m3",
        "title": "第 19 页 · 评审试卷一（第 15–23 题）",
        "sections": [
            {
                "code": "试卷一",
                "title": "评审试卷一（第 15–23 题）",
                "skill": "植物生长、光和暗、影子清晰度与干电池功用",
                "questions": [
                    {
                        "id": "s2scv4a-p19-Q15",
                        "num": "15",
                        "type": "choice",
                        "prompt": "图 4 显示一棵放在太阳下、土壤表面倒满<b>润滑油</b>而枯萎的植物。哪项说明是正确的？",
                        "options": [
                            "A  植物缺少水",
                            "B  植物缺少空气",
                            "C  植物缺少养料",
                            "D  植物茁壮生长",
                        ],
                        "answer": "B  植物缺少空气",
                        "solution": "官方答案：B。润滑油覆盖隔绝了空气进入，植物因缺少空气而枯萎。",
                    },
                    {
                        "id": "s2scv4a-p19-Q16",
                        "num": "16",
                        "type": "choice",
                        "prompt": "哪盆植物能继续生长？",
                        "options": [
                            "A  放在阳光下、有空气且定期浇水",
                            "B  套上密封塑料袋",
                            "C  盖上不透光的黑箱子",
                            "D  放在阳光下但不浇水",
                        ],
                        "answer": "A  放在阳光下、有空气且定期浇水",
                        "solution": "官方答案：A。只有 A 同时满足水、空气和阳光三个基本需求。",
                    },
                    {
                        "id": "s2scv4a-p19-Q17",
                        "num": "17",
                        "type": "choice",
                        "prompt": "生长中的植物有什么变化？",
                        "options": [
                            "A  越来越矮",
                            "B  叶子面积越来越大",
                            "C  叶子的数量会减少",
                            "D  茎的圆周会越来越小",
                        ],
                        "answer": "B  叶子面积越来越大",
                        "solution": "官方答案：B。植物生长时，高度增加、叶子数量增多、叶子面积变大、茎的圆周变大。",
                    },
                    {
                        "id": "s2scv4a-p19-Q18",
                        "num": "18",
                        "type": "choice",
                        "prompt": "哪项是种子发芽的基本需求？",
                        "options": ["A  水", "B  阳光", "C  土壤", "D  养料"],
                        "answer": "A  水",
                        "solution": "官方答案：A。种子发芽需要水、空气和适中的温度。",
                    },
                    {
                        "id": "s2scv4a-p19-Q19",
                        "num": "19",
                        "type": "choice",
                        "prompt": "哪项活动适合在黑暗中进行？",
                        "options": ["A  写字", "B  睡觉", "C  看书", "D  找东西"],
                        "answer": "B  睡觉",
                        "solution": "官方答案：B。睡觉适合在黑暗环境中进行；写字、看书和找东西都需要光亮。",
                    },
                    {
                        "id": "s2scv4a-p19-Q20",
                        "num": "20",
                        "type": "choice",
                        "prompt": "哪项是光源？",
                        "options": ["A  月亮", "B  湖水", "C  镜子", "D  太阳"],
                        "answer": "D  太阳",
                        "solution": "官方答案：D。太阳自身会发光，是地球最主要的天然光源。",
                    },
                    {
                        "id": "s2scv4a-p19-Q21",
                        "num": "21",
                        "type": "choice",
                        "prompt": "图 5 显示在一个夜晚，利达的家停电了，室内一片漆黑。在这种情况下，利达可借助什么物体发出的光来看清楚周围？",
                        "options": ["A  月亮", "B  镜子", "C  手表", "D  手电筒"],
                        "answer": "D  手电筒",
                        "solution": "官方答案：D。停电时可以打开手电筒提供光亮看清周围。",
                    },
                    {
                        "id": "s2scv4a-p19-Q22",
                        "num": "22",
                        "type": "choice",
                        "prompt": "哪个物体会形成<b>模糊</b>的影子？",
                        "options": ["A  木尺", "B  玻璃片", "C  自行车", "D  描图纸"],
                        "answer": "D  描图纸",
                        "solution": "官方答案：D。描图纸是半透明物体，只让一部分光透过，因此形成模糊的影子。",
                    },
                    {
                        "id": "s2scv4a-p19-Q23",
                        "num": "23",
                        "type": "choice",
                        "prompt": "电路中的干电池有什么作用？",
                        "options": ["A  提供电流", "B  发出光亮", "C  接通电路", "D  截断电路"],
                        "answer": "A  提供电流",
                        "solution": "官方答案：A。干电池是电源，作用是「提供电流」。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 20 (S20: 试卷一 24–29) =====================
    {
        "page": 20,
        "module": "m3",
        "title": "第 20 页 · 评审试卷一（第 24–29 题）",
        "sections": [
            {
                "code": "试卷一",
                "title": "评审试卷一（第 24–29 题）",
                "skill": "电路元件与故障、电导体/绝缘体及混合物分离",
                "questions": [
                    {
                        "id": "s2scv4a-p20-Q24",
                        "num": "24",
                        "type": "choice",
                        "prompt": "图 6 显示一个有两节干电池（正负极连接正确）、开关已按下的电路，但灯泡不亮（且干电池完好、连接灯泡与开关之间的电线出现断损）。哪项是灯泡不会发光的原因？",
                        "options": [
                            "A  电线损坏",
                            "B  没有干电池",
                            "C  开关没有被按下",
                            "D  干电池的电力不足",
                        ],
                        "answer": "A  电线损坏",
                        "solution": "官方答案：A。图 6 中有两节干电池且开关已按下，电路不亮的原因是「电线损坏」。",
                    },
                    {
                        "id": "s2scv4a-p20-Q25",
                        "num": "25",
                        "type": "choice",
                        "prompt": "什么是「电的绝缘体」？",
                        "options": [
                            "A  能让电流通过的物体",
                            "B  不能让电流通过的物体",
                            "C  会形成模糊影子的物体",
                            "D  会形成清晰影子的物体",
                        ],
                        "answer": "B  不能让电流通过的物体",
                        "solution": "官方答案：B。电的绝缘体是不能让电流通过的物体。",
                    },
                    {
                        "id": "s2scv4a-p20-Q26",
                        "num": "26",
                        "type": "choice",
                        "prompt": "图 7 显示一个留有两个鳄鱼夹开口的不完整电路。哪种物体连接在图 7 的电路后可以使灯泡发亮？",
                        "options": ["A  木棒", "B  铁尺", "C  玻璃片", "D  塑料汤匙"],
                        "answer": "B  铁尺",
                        "solution": "官方答案：B。铁尺是金属电导体，能接通电路使灯泡发亮。",
                    },
                    {
                        "id": "s2scv4a-p20-Q27",
                        "num": "27",
                        "type": "choice",
                        "prompt": "哪个方法能把<b>塑料瓶盖和回形针</b>的混合物分离？",
                        "options": ["A  用磁铁", "B  用滤纸", "C  用筛子", "D  放在太阳下"],
                        "answer": "A  用磁铁",
                        "solution": "官方答案：A。回形针有磁性，塑料瓶盖无磁性，用磁铁即可分离。",
                    },
                    {
                        "id": "s2scv4a-p20-Q28",
                        "num": "28",
                        "type": "choice",
                        "prompt": "图 8 显示一杯水和糖的混合物。哪个方法能把糖从水里完全分离出来？",
                        "options": ["A  用手", "B  蒸发", "C  用磁铁", "D  用筛子"],
                        "answer": "B  蒸发",
                        "solution": "官方答案：B。糖会溶解在水里，需通过「蒸发」让水分蒸发，把糖粒分离出来。",
                    },
                    {
                        "id": "s2scv4a-p20-Q29",
                        "num": "29",
                        "type": "choice",
                        "prompt": "图 9 显示一堆<b>茶叶和石头</b>的混合物。哪个方法能够最快地分离图 9 的混合物？",
                        "options": ["A  用筛子", "B  用磁铁", "C  用手捡起", "D  放进水里"],
                        "answer": "D  放进水里",
                        "solution": "官方答案：D。放进水里利用漂浮法：轻的茶叶会浮在水面，重的石头沉在水底，分离最快。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 21 (S21: 试卷一 30–35) =====================
    {
        "page": 21,
        "module": "m3",
        "title": "第 21 页 · 评审试卷一（第 30–35 题）",
        "sections": [
            {
                "code": "试卷一",
                "title": "评审试卷一（第 30–35 题）",
                "skill": "溶解、水流方向实验与自然界水的循环",
                "questions": [
                    {
                        "id": "s2scv4a-p21-Q30",
                        "num": "30",
                        "type": "choice",
                        "prompt": "哪种物质会溶解在水里？",
                        "options": ["A  铝粉", "B  糖粉", "C  木炭粉", "D  胡椒粉"],
                        "answer": "B  糖粉",
                        "solution": "官方答案：B。糖粉会溶解在水里；铝粉、木炭粉和胡椒粉都不会溶解。",
                    },
                    {
                        "id": "s2scv4a-p21-Q31",
                        "num": "31",
                        "type": "choice",
                        "prompt": "图 10 显示温水杯里有一块冰糖。怎样能使冰糖更快地溶解？",
                        "options": [
                            "A  搅拌温水",
                            "B  换更大的杯子",
                            "C  把一些温水倒掉",
                            "D  把温水换成冷水",
                        ],
                        "answer": "A  搅拌温水",
                        "solution": "官方答案：A。搅拌能加速冰糖溶解。",
                    },
                    {
                        "id": "s2scv4a-p21-Q32",
                        "num": "32",
                        "type": "choice",
                        "prompt": "图 11 显示三种物体：<b>叶子、铁钉、回形针</b>。哪项说明与这些物体有关？",
                        "options": [
                            "A  可用滤纸分离",
                            "B  可用筛子分离",
                            "C  会溶解在水里",
                            "D  不会溶解在水里",
                        ],
                        "answer": "D  不会溶解在水里",
                        "solution": "官方答案：D。叶子、铁钉和回形针都不会溶解在水里。",
                    },
                    {
                        "id": "s2scv4a-p21-Q33",
                        "num": "33",
                        "type": "choice",
                        "prompt": "哪项是天然水源？",
                        "options": ["A  海", "B  氧气", "C  蒸馏水", "D  二氧化碳"],
                        "answer": "A  海",
                        "solution": "官方答案：A。海是天然水源（天然水源包括雨、河、湖、海、泉眼）。",
                    },
                    {
                        "id": "s2scv4a-p21-Q34",
                        "num": "34",
                        "type": "choice",
                        "prompt": "图 12 显示一项实验：把水倒入水平悬挂的剖开塑料瓶中，然后用手指把塑料瓶的一端往上推。这项实验证明了什么？",
                        "options": [
                            "A  水往低处流",
                            "B  水会不停地循环",
                            "C  水流受阻会滋生蚊虫",
                            "D  我们应保持水源的清洁",
                        ],
                        "answer": "A  水往低处流",
                        "solution": "官方答案：A。把塑料瓶的一端往上推使瓶子倾斜，水就会从高的一端流向低的一端，证明「水往低处流」。",
                    },
                    {
                        "id": "s2scv4a-p21-Q35",
                        "num": "35",
                        "type": "choice",
                        "prompt": f"图 13 显示自然界中水的循环。P 和 Q 各别代表什么？{_svg_water_cycle_pq()}",
                        "options": [
                            "A  P：雨 ｜ Q：云",
                            "B  P：云 ｜ Q：雨",
                            "C  P：雨 ｜ Q：海",
                            "D  P：风 ｜ Q：云",
                        ],
                        "answer": "B  P：云 ｜ Q：雨",
                        "solution": "官方答案：B。水 → 水蒸气 → 小水滴 → P（云）→ Q（雨）→ 水。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 22 (S22: 试卷一 36–40) =====================
    {
        "page": 22,
        "module": "m3",
        "title": "第 22 页 · 评审试卷一（第 36–40 题）",
        "sections": [
            {
                "code": "试卷一",
                "title": "评审试卷一（第 36–40 题）",
                "skill": "水循环意义、水流受阻、风的应用与模型组件",
                "questions": [
                    {
                        "id": "s2scv4a-p22-Q36",
                        "num": "36",
                        "type": "choice",
                        "prompt": "图 14 显示自然界水的循环现象。这种现象为地球上生物提供了基本需求 P。P 是什么？",
                        "options": ["A  水", "B  空气", "C  阳光", "D  食物"],
                        "answer": "A  水",
                        "solution": "官方答案：A。水的循环持续为地球上的生物提供水源（水）。",
                    },
                    {
                        "id": "s2scv4a-p22-Q37",
                        "num": "37",
                        "type": "choice",
                        "prompt": "图 15 显示河道被垃圾堵塞、河水泛滥淹没两岸的现象。哪项正确说明以上现象？",
                        "options": [
                            "A  水的循环",
                            "B  水往高处流",
                            "C  水流受阻的后果",
                            "D  云和雨的形成过程",
                        ],
                        "answer": "C  水流受阻的后果",
                        "solution": "官方答案：C。河道被垃圾堵塞造成水流受阻，导致河水溢出发生水灾。",
                    },
                    {
                        "id": "s2scv4a-p22-Q38",
                        "num": "38",
                        "type": "choice",
                        "prompt": "哪个物品必须应用「风的原理」来操作？",
                        "options": ["A  蜡烛", "B  台灯", "C  时钟", "D  风车"],
                        "answer": "D  风车",
                        "solution": "官方答案：D。风车需要依靠风（流动的空气）吹动叶片才能旋转。",
                    },
                    {
                        "id": "s2scv4a-p22-Q39",
                        "num": "39",
                        "type": "choice",
                        "prompt": "图 16 显示已拆卸的模型组件。这些组件应储存在哪里？",
                        "options": ["A  抽屉", "B  塑料袋", "C  铅笔盒", "D  原装盒"],
                        "answer": "D  原装盒",
                        "solution": "官方答案：D。拆卸后应把组件分类整齐地放回「原装盒」中储存，避免散失。",
                    },
                    {
                        "id": "s2scv4a-p22-Q40",
                        "num": "40",
                        "type": "choice",
                        "prompt": "图 17 显示一个由长臂、支架和中央圆轴连接组装成的跷跷板/投石机模型。这个模型枢轴连接处需要哪种组件？",
                        "options": [
                            "A  弧形顶盖积木块",
                            "B  长方形多孔外框",
                            "C  大平板多孔底板",
                            "D  圆形转轴连接毂（齿轮轴套）",
                        ],
                        "answer": "D  圆形转轴连接毂（齿轮轴套）",
                        "solution": "官方答案：D。观察图 17 模型的中央活动支架处，使用了圆形转轴连接毂（D）来固定摆臂。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 23 (S23: 试卷二 Q1) =====================
    {
        "page": 23,
        "module": "m4",
        "title": "第 23 页 · 评审试卷二（第 1 题：人类成长差异）",
        "sections": [
            {
                "code": "试卷二 · 1",
                "title": "图 1 显示四名二年级女生的身高。（4 分）",
                "skill": "比较同龄人身高与体型，得出成长有差异的结论",
                "stimulus": _svg_girls_heights(),
                "questions": [
                    {
                        "id": "s2scv4a-p23-Q1a",
                        "num": "1(a)",
                        "type": "choice",
                        "prompt": "图 1 中哪名女生最高？[1 分]",
                        "options": ["女生 P", "女生 Q", "女生 R", "女生 S"],
                        "answer": "女生 R",
                        "solution": "官方答案：女生 R（身高 139 cm，为四人中最高）。",
                    },
                    {
                        "id": "s2scv4a-p23-Q1b",
                        "num": "1(b)",
                        "type": "multi_select",
                        "prompt": "以下哪些有关这四名女生的说明是正确的？画「✓」。[2 分]",
                        "options": ["身高不同", "性别不同", "体型不同"],
                        "answers": ["身高不同", "体型不同"],
                        "solution": "官方答案：身高不同、体型不同。（四人都是女生，所以性别相同。）",
                    },
                    {
                        "id": "s2scv4a-p23-Q1c",
                        "num": "1(c)",
                        "type": "inline_choice",
                        "prompt": "根据上图，可作出什么结论？把正确的答案圈起来。[1 分]",
                        "segments": [
                            "人类的成长 ",
                            {"options": ["有", "没有"], "answer": "有"},
                            " 差异。",
                        ],
                        "solution": "官方答案：有。（人类的成长「有」差异。）",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 24 (S24: 试卷二 Q2) =====================
    {
        "page": 24,
        "module": "m4",
        "title": "第 24 页 · 评审试卷二（第 2 题：动物产卵与护卵）",
        "sections": [
            {
                "code": "试卷二 · 2",
                "title": "图 2 显示产卵数量不同的动物。（4 分）",
                "skill": "比较动物产卵数量及保护卵的方式与意义",
                "stimulus": "<b>图 2 动物：</b>动物 P（🐔 母鸡）｜ 动物 Q（🐧 企鹅）｜ 动物 R（🐢 海龟）",
                "questions": [
                    {
                        "id": "s2scv4a-p24-Q2a",
                        "num": "2(a)",
                        "type": "choice",
                        "prompt": "哪种动物产卵的数量最多？[1 分]",
                        "options": ["动物 P（母鸡）", "动物 Q（企鹅）", "动物 R（海龟）"],
                        "answer": "动物 R（海龟）",
                        "solution": "官方答案：动物 R。海龟一次产下大量卵（约上百粒），数量远多于母鸡和企鹅。",
                    },
                    {
                        "id": "s2scv4a-p24-Q2b",
                        "num": "2(b)",
                        "type": "choice",
                        "prompt": "哪种动物不会保护卵，也不会照顾幼儿？[1 分]",
                        "options": ["动物 P（母鸡）", "动物 Q（企鹅）", "动物 R（海龟）"],
                        "answer": "动物 R（海龟）",
                        "solution": "官方答案：动物 R。海龟产卵并用沙掩埋后便游回大海，不会守着卵也不会照顾幼龟。",
                    },
                    {
                        "id": "s2scv4a-p24-Q2c",
                        "num": "2(c)",
                        "type": "choice",
                        "prompt": "动物 P（母鸡）怎样保护卵？圈出正确的答案。[1 分]",
                        "options": ["孵卵", "把卵藏起来", "产下大量的卵"],
                        "answer": "孵卵",
                        "solution": "官方答案：孵卵。母鸡用身体温暖并守护鸡蛋直到小鸡孵出。",
                    },
                    {
                        "id": "s2scv4a-p24-Q2d",
                        "num": "2(d)",
                        "type": "multi_select",
                        "prompt": "为什么动物必须保护卵？在正确的答案旁画「✓」。[1 分]",
                        "options": [
                            "避免绝种。",
                            "避免被天敌侵害。",
                            "确保卵更快被孵化成幼儿。",
                        ],
                        "answers": [
                            "避免绝种。",
                            "避免被天敌侵害。",
                        ],
                        "solution": "官方答案：避免绝种；避免被天敌侵害。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 25 (S25: 试卷二 Q3) =====================
    {
        "page": 25,
        "module": "m4",
        "title": "第 25 页 · 评审试卷二（第 3 题：植物生长实验）",
        "sections": [
            {
                "code": "试卷二 · 3",
                "title": "俊华把两盆相同种类的植物 P 和 Q 放在不同的地方，每天都有浇水。（5 分）",
                "skill": "记录叶子数量变化并判断植物缺少的基本需求",
                "stimulus": f"<b>图 3：</b>植物 P 放在有阳光照射的桌面上，植物 Q 放在阴暗的桌子底下。{_svg_plants_pq_table()}",
                "questions": [
                    {
                        "id": "s2scv4a-p25-Q3a",
                        "num": "3(a)",
                        "type": "data_table",
                        "prompt": "完成下表，以显示植物在实验前和两个星期后叶子的数量（填「6片」或「6」，「2片」或「2」）：[2 分]",
                        "headers": ["植物", "实验前", "两个星期后"],
                        "rows": [
                            {
                                "label": "P",
                                "cells": [
                                    {"fixed": "4 片"},
                                    {"answers": ["6片", "6 片", "6"], "display": "6 片"},
                                ],
                            },
                            {
                                "label": "Q",
                                "cells": [
                                    {"fixed": "4 片"},
                                    {"answers": ["2片", "2 片", "2"], "display": "2 片"},
                                ],
                            },
                        ],
                        "solution": "官方答案：(i) 6 片；(ii) 2 片。",
                    },
                    {
                        "id": "s2scv4a-p25-Q3bi",
                        "num": "3(b)(i)",
                        "type": "choice",
                        "prompt": "哪盆植物缺少足够的基本需求？[1 分]",
                        "options": ["植物 P", "植物 Q"],
                        "answer": "植物 Q",
                        "solution": "官方答案：植物 Q。",
                    },
                    {
                        "id": "s2scv4a-p25-Q3bii",
                        "num": "3(b)(ii)",
                        "type": "text",
                        "prompt": "该植物缺少哪种基本需求？[1 分]",
                        "answers": ["阳光"],
                        "solution": "官方答案：阳光。植物 Q 被放在桌子底下照不到阳光。",
                    },
                    {
                        "id": "s2scv4a-p25-Q3c",
                        "num": "3(c)",
                        "type": "inline_choice",
                        "prompt": "在正确的答案下画线：[1 分]",
                        "segments": [
                            "植物的叶子数量会随着生长而 ",
                            {"options": ["增加", "减少"], "answer": "增加"},
                            "。",
                        ],
                        "solution": "官方答案：增加。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 26 (S26: 试卷二 Q4) =====================
    {
        "page": 26,
        "module": "m4",
        "title": "第 26 页 · 评审试卷二（第 4 题：光和暗）",
        "sections": [
            {
                "code": "试卷二 · 4",
                "title": "图 4 显示丽丽在不同情况下从书架上找到书所需的时间。（5 分）",
                "skill": "比较光亮与黑暗环境找书的效率并辨识光源",
                "stimulus": (
                    "<table class='wb-table'><tr><th>情况 P（天花板亮着灯泡 💡）</th><th>情况 Q（室内一片漆黑 🌑）</th></tr>"
                    "<tr><td>所需的时间：<b>30 秒</b></td><td>所需的时间：<b>10 分钟</b></td></tr></table>"
                ),
                "questions": [
                    {
                        "id": "s2scv4a-p26-Q4ai",
                        "num": "4(a)(i)",
                        "type": "choice",
                        "prompt": "在哪个情况下，丽丽较快从书架上找到书？画「✓」。[1 分]",
                        "options": ["情况 P", "情况 Q"],
                        "answer": "情况 P",
                        "solution": "官方答案：情况 P（只需 30 秒，远快于情况 Q 的 10 分钟）。",
                    },
                    {
                        "id": "s2scv4a-p26-Q4aii",
                        "num": "4(a)(ii)",
                        "type": "inline_choice",
                        "prompt": "根据你在 4(a)(i) 的答案，为什么丽丽能较快从书架上找到书？把正确的答案圈起来。[1 分]",
                        "segments": [
                            "丽丽 ",
                            {"options": ["可以", "不可以"], "answer": "可以"},
                            " 清楚看见周围的一切。",
                        ],
                        "solution": "官方答案：可以。",
                    },
                    {
                        "id": "s2scv4a-p26-Q4bi",
                        "num": "4(b)(i)",
                        "type": "choice",
                        "prompt": "哪个情况中有光源？[1 分]",
                        "options": ["情况 P", "情况 Q"],
                        "answer": "情况 P",
                        "solution": "官方答案：情况 P。",
                    },
                    {
                        "id": "s2scv4a-p26-Q4bii",
                        "num": "4(b)(ii)",
                        "type": "text",
                        "prompt": "写出图 4 情况 P 中光源的名称：[1 分]",
                        "answers": ["灯泡", "电灯", "灯"],
                        "solution": "官方答案：灯泡。",
                    },
                    {
                        "id": "s2scv4a-p26-Q4c",
                        "num": "4(c)",
                        "type": "text",
                        "prompt": "丽丽还可以用哪种光源来找到书架上的书？写出一个答案。[1 分]",
                        "answers": ["手电筒", "台灯", "蜡烛", "手机电筒", "油灯", "太阳"],
                        "accept_keywords": [["手电筒", "电筒", "台灯", "蜡烛", "灯", "太阳"]],
                        "solution": "官方答案：手电筒（接受其他合理的光源，如台灯、蜡烛等）。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 27 (S27: 试卷二 Q5) =====================
    {
        "page": 27,
        "module": "m4",
        "title": "第 27 页 · 评审试卷二（第 5 题：影子的形成与清晰度）",
        "sections": [
            {
                "code": "试卷二 · 5",
                "title": "图 5 显示一本书被放在亮着的手电筒和屏幕之间，以观察所形成的影子的清晰度。（5 分）",
                "skill": "影子形成原理及不透明物体与透明物体的透光比较",
                "questions": [
                    {
                        "id": "s2scv4a-p27-Q5a",
                        "num": "5(a)",
                        "type": "text",
                        "prompt": "影子是怎样形成的？完成说明：当光被物体 ________ 时，就会形成影子。[1 分]",
                        "answers": ["阻挡", "挡住"],
                        "solution": "官方答案：阻挡。（当光被物体「阻挡」时，就会形成影子。）",
                    },
                    {
                        "id": "s2scv4a-p27-Q5bi",
                        "num": "5(b)(i)",
                        "type": "choice",
                        "prompt": "哪项是书本形成的影子的清晰度？圈出正确的答案。[1 分]",
                        "options": ["模糊", "清晰", "非常模糊"],
                        "answer": "清晰",
                        "solution": "官方答案：清晰。",
                    },
                    {
                        "id": "s2scv4a-p27-Q5bii",
                        "num": "5(b)(ii)",
                        "type": "choice",
                        "prompt": "为什么书本会形成影子？在正确的答案旁画「✓」。[1 分]",
                        "options": [
                            "书本不能让光透过。",
                            "书本能让大部分的光透过。",
                        ],
                        "answer": "书本不能让光透过。",
                        "solution": "官方答案：书本不能让光透过。",
                    },
                    {
                        "id": "s2scv4a-p27-Q5ci",
                        "num": "5(c)(i)",
                        "type": "choice",
                        "prompt": "如果用<b>透明玻璃片</b>代替书本，能得到相同的观察结果吗？[1 分]",
                        "options": ["能", "不能"],
                        "answer": "不能",
                        "solution": "官方答案：不能。透明玻璃片不会形成清晰的影子。",
                    },
                    {
                        "id": "s2scv4a-p27-Q5cii",
                        "num": "5(c)(ii)",
                        "type": "inline_choice",
                        "prompt": "把正确的答案圈起来：[1 分]",
                        "segments": [
                            "透明玻璃片 ",
                            {"options": ["能", "不能"], "answer": "能"},
                            " 让大部分的光透过。",
                        ],
                        "solution": "官方答案：能。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 28 (S28: 试卷二 Q6) =====================
    {
        "page": 28,
        "module": "m4",
        "title": "第 28 页 · 评审试卷二（第 6 题：完整电路与电导体）",
        "sections": [
            {
                "code": "试卷二 · 6",
                "title": "图 6 显示电路中的开关被按下后，灯泡会发亮。（5 分）",
                "skill": "辨识干电池名称与功用、完整电路条件及电导体替代开关",
                "stimulus": "<b>图 6：</b>电路由两节元件 P（干电池）、一个按下的开关、发亮的灯泡和电线串联组成。",
                "questions": [
                    {
                        "id": "s2scv4a-p28-Q6ai",
                        "num": "6(a)(i)",
                        "type": "text",
                        "prompt": "写出元件 P 的名称：[1 分]",
                        "answers": ["干电池", "电池"],
                        "solution": "官方答案：干电池。",
                    },
                    {
                        "id": "s2scv4a-p28-Q6aii",
                        "num": "6(a)(ii)",
                        "type": "choice",
                        "prompt": "哪项是元件 P 的功用？圈出正确的答案。[1 分]",
                        "options": ["提供电流", "接通电路", "截断电路"],
                        "answer": "提供电流",
                        "solution": "官方答案：提供电流。",
                    },
                    {
                        "id": "s2scv4a-p28-Q6b",
                        "num": "6(b)",
                        "type": "inline_choice",
                        "prompt": "在正确的答案下画线：[1 分]",
                        "segments": [
                            "当电路 ",
                            {"options": ["完整", "不完整"], "answer": "完整"},
                            " 时，灯泡会发亮。",
                        ],
                        "solution": "官方答案：完整。",
                    },
                    {
                        "id": "s2scv4a-p28-Q6ci",
                        "num": "6(c)(i)",
                        "type": "choice",
                        "prompt": "以下哪个物体能代替开关？画「✓」。[1 分]",
                        "options": ["木棒", "铁棒"],
                        "answer": "铁棒",
                        "solution": "官方答案：铁棒。",
                    },
                    {
                        "id": "s2scv4a-p28-Q6cii",
                        "num": "6(c)(ii)",
                        "type": "inline_choice",
                        "prompt": "根据你在 6(c)(i) 的答案，为什么它能代替开关？在正确的答案下画线。[1 分]",
                        "segments": [
                            "它是 ",
                            {"options": ["电导体", "电的绝缘体"], "answer": "电导体"},
                            "。",
                        ],
                        "solution": "官方答案：电导体。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 29 (S29: 试卷二 Q7) =====================
    {
        "page": 29,
        "module": "m4",
        "title": "第 29 页 · 评审试卷二（第 7 题：分离混合物）",
        "sections": [
            {
                "code": "试卷二 · 7",
                "title": "图 7 显示使用筛子分离黄豆和面粉的混合物。（6 分）",
                "skill": "过筛观察、筛选适合用筛子分离的混合物与蒸发法",
                "questions": [
                    {
                        "id": "s2scv4a-p29-Q7ai",
                        "num": "7(a)(i)",
                        "type": "choice",
                        "prompt": "使用筛子分离黄豆和面粉，哪项是正确的观察结果？[1 分]",
                        "options": [
                            "P（黄豆留在筛子上，面粉落进下面的碗里）",
                            "Q（面粉留在筛子上，黄豆落进下面的碗里）",
                        ],
                        "answer": "P（黄豆留在筛子上，面粉落进下面的碗里）",
                        "solution": "官方答案：P。面粉颗粒细小会通过筛孔落进碗里，较大的黄豆留在筛子上。",
                    },
                    {
                        "id": "s2scv4a-p29-Q7aii",
                        "num": "7(a)(ii)",
                        "type": "inline_choice",
                        "prompt": "圈出正确的答案，以完成说明：[2 分]",
                        "segments": [
                            "筛子上的小孔能让体积较 ",
                            {"options": ["大", "小"], "answer": "小"},
                            " 的 ",
                            {"options": ["黄豆", "面粉"], "answer": "面粉"},
                            " 通过。",
                        ],
                        "solution": "官方答案：小，面粉。",
                    },
                    {
                        "id": "s2scv4a-p29-Q7b",
                        "num": "7(b)",
                        "type": "multi_select",
                        "prompt": "以下哪<b>两堆</b>混合物能被筛子分离？画「✓」。[2 分]",
                        "options": [
                            "X（糖和盐）",
                            "Y（石头和沙）",
                            "Z（米和胡椒粉）",
                        ],
                        "answers": [
                            "Y（石头和沙）",
                            "Z（米和胡椒粉）",
                        ],
                        "solution": "官方答案：Y、Z。石头比沙大、米比胡椒粉大，皆可用筛子分离；糖和盐颗粒大小接近，不能用筛子分离。",
                    },
                    {
                        "id": "s2scv4a-p29-Q7c",
                        "num": "7(c)",
                        "type": "inline_choice",
                        "prompt": "为什么把一碗盐水加热，能把盐分离出来？圈出正确的答案。[1 分]",
                        "segments": [
                            "水会 ",
                            {"options": ["溶解", "蒸发"], "answer": "蒸发"},
                            "，留下盐的颗粒。",
                        ],
                        "solution": "官方答案：蒸发。",
                    },
                ],
            }
        ],
    },
    # ===================== PAGE 30 (S30: 试卷二 Q8) =====================
    {
        "page": 30,
        "module": "m4",
        "title": "第 30 页 · 评审试卷二（第 8 题：天然水源与水流）",
        "sections": [
            {
                "code": "试卷二 · 8",
                "title": "图 8 显示一种天然水源。（6 分）",
                "skill": "辨识河流、水流方向与水流受阻的后果",
                "stimulus": _svg_river_mountain(),
                "questions": [
                    {
                        "id": "s2scv4a-p30-Q8a",
                        "num": "8(a)",
                        "type": "choice",
                        "prompt": "圈出图 8 中这种天然水源的名称：[1 分]",
                        "options": ["湖泊", "泉眼", "河流"],
                        "answer": "河流",
                        "solution": "官方答案：河流。",
                    },
                    {
                        "id": "s2scv4a-p30-Q8b",
                        "num": "8(b)",
                        "type": "choice",
                        "prompt": "在图 8 中画出箭头以显示水流动的方向时，箭头应该指向哪个方向？[1 分]",
                        "options": [
                            "从山顶（高处）顺着河道向下流往低处（↓ ↙）",
                            "从山脚（低处）逆着河道向上流往山顶（↑ ↗）",
                        ],
                        "answer": "从山顶（高处）顺着河道向下流往低处（↓ ↙）",
                        "solution": "官方答案：沿河道从高处（山顶）指向低处（下游）。",
                    },
                    {
                        "id": "s2scv4a-p30-Q8c",
                        "num": "8(c)",
                        "type": "multi_text",
                        "prompt": "在横线上填写「高处」和「低处」，完成以下句子：[2 分]",
                        "fields": [
                            {"label": "水从 ______：", "answers": ["高处"], "display": "高处"},
                            {"label": "往 ______ 流：", "answers": ["低处"], "display": "低处"},
                        ],
                        "solution": "官方答案：高处，低处。（水从「高处」往「低处」流。）",
                    },
                    {
                        "id": "s2scv4a-p30-Q8d",
                        "num": "8(d)",
                        "type": "multi_select",
                        "prompt": "下图显示河道被石头与垃圾堵塞造成水流受阻的现象。哪些是水流受阻带来的影响？画「✓」。[2 分]",
                        "options": ["火灾", "滋生蚊虫", "闪电式水灾", "形成大波浪"],
                        "answers": ["滋生蚊虫", "闪电式水灾"],
                        "solution": "官方答案：滋生蚊虫、闪电式水灾。水流受阻会形成积水滋生蚊虫，大雨时易引发闪电式水灾。",
                    },
                ],
            }
        ],
    },
]


def verify():
    """Verify page count, unique QIDs, canonical metadata, and official answer-key parity for S2 SC V4 Assessment."""
    assert META["subject"] == "SC", "Subject MUST be canonical 'SC'"
    assert META["volume"] == "V4"
    assert META["grade"] == "S2"
    assert META["ui_lang"] == "zh"
    assert META["lab_type"] == "s2_sc_lab"
    assert len(PAGES) == 30, f"Expected 30 workbook pages (p.1–30), got {len(PAGES)}"
    assert [p["page"] for p in PAGES] == list(range(1, 31)), "Page numbers must be 1..30"
    seen = set()
    total_q = 0
    for p in PAGES:
        for s in p["sections"]:
            for q in s["questions"]:
                qid = q["id"]
                assert qid not in seen, f"Duplicate QID: {qid}"
                seen.add(qid)
                total_q += 1
    assert total_q == 143, f"Expected 143 questions, got {total_q}"
    qmap = {q["id"]: q for p in PAGES for s in p["sections"] for q in s["questions"]}
    # Cross-check official answer keys (S33, S34, S35)
    assert qmap["s2scv4a-p1-A1"]["answer"] == "沟通"
    assert qmap["s2scv4a-p1-A2"]["answer"] == "分类"
    assert qmap["s2scv4a-p1-A3"]["answer"] == "观察"
    assert len(qmap["s2scv4a-p1-B1"]["answers"]) == 2
    assert [st["answer"] for st in qmap["s2scv4a-p2-C1"]["statements"]] == [True, False, True, True, False, False]
    assert qmap["s2scv4a-p3-E1"]["answers"] == ["适中的温度", "水分", "空气"]
    assert len(qmap["s2scv4a-p5-K1"]["answers"]) == 3
    # 总评审 L 1–12: D A D C A B D C D A D A
    exp_L = ["D", "A", "D", "C", "A", "B", "D", "C", "D", "A", "D", "A"]
    for i, ch in enumerate(exp_L, 1):
        pg = 6 if i <= 4 else (7 if i <= 8 else 8)
        assert qmap[f"s2scv4a-p{pg}-L{i}"]["answer"].startswith(ch), f"L{i} mismatch"
    # 评估 2 A 1–20: C B C B B A B B C C C C C A C C B C B A
    exp_A2 = ["C", "B", "C", "B", "B", "A", "B", "B", "C", "C", "C", "C", "C", "A", "C", "C", "B", "C", "B", "A"]
    for i, ch in enumerate(exp_A2, 1):
        pg = 9 if i <= 4 else (10 if i <= 9 else (11 if i <= 14 else 12))
        assert qmap[f"s2scv4a-p{pg}-A{i}"]["answer"].startswith(ch), f"评估2 A{i} mismatch"
    assert qmap["s2scv4a-p13-B1a"]["answer"] == "13"
    # 试卷一 Q1–40 official keys (S34/image42 + S35)
    exp_P1 = [
        "A", "B", "D", "C", "B", "B", "C", "D", "B", "B",
        "B", "D", "D", "C", "B", "A", "B", "A", "B", "D",
        "D", "D", "A", "A", "B", "B", "A", "B", "D", "B",
        "A", "D", "A", "A", "B", "A", "C", "D", "D", "D",
    ]
    pg_ranges = [(17, 1, 4), (18, 5, 14), (19, 15, 23), (20, 24, 29), (21, 30, 35), (22, 36, 40)]
    for pg, lo, hi in pg_ranges:
        for i in range(lo, hi + 1):
            assert qmap[f"s2scv4a-p{pg}-Q{i}"]["answer"].startswith(exp_P1[i - 1]), f"试卷一 Q{i} mismatch"
    # 试卷二 Q1–8 spot-checks
    assert qmap["s2scv4a-p23-Q1a"]["answer"] == "女生 R"
    assert qmap["s2scv4a-p24-Q2a"]["answer"].startswith("动物 R")
    assert qmap["s2scv4a-p25-Q3a"]["rows"][0]["cells"][1]["answers"][0] == "6片"
    assert qmap["s2scv4a-p25-Q3a"]["rows"][1]["cells"][1]["answers"][0] == "2片"
    assert qmap["s2scv4a-p26-Q4ai"]["answer"] == "情况 P"
    assert qmap["s2scv4a-p27-Q5a"]["answers"][0] == "阻挡"
    assert qmap["s2scv4a-p28-Q6ai"]["answers"][0] == "干电池"
    assert qmap["s2scv4a-p29-Q7ai"]["answer"].startswith("P")
    assert qmap["s2scv4a-p30-Q8a"]["answer"] == "河流"
    print(f"[VERIFY OK] {META['id']}: {len(PAGES)} pages, {total_q} questions verified against official keys.")
