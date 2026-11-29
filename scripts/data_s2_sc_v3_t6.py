# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 SC V3 Topic 6: 单元 6 光和暗 (Booklet Pages 3–24, Notes p.1–2 in Concept Lab)."""


def _svg_wrap(inner, w=260, h=120, cls="wb-svg wb-svg-sm", label="科学图示", max_w=None):
    st = f' style="max-width:{max_w}px;"' if max_w else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'class="{cls}"{st} aria-label="{label}">{inner}</svg>'
    )


def _svg_torch_setup(obj_type="ball", obj_label="", shadow="clear", torch_dir="right", extra_text=""):
    """Crisp science diagram: torch -> object -> screen with clear/blur/none shadow."""
    elems = ['<rect x="2" y="2" width="336" height="116" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>']
    if torch_dir == "right":
        # Torch on left pointing right
        elems.append('<rect x="18" y="48" width="44" height="22" rx="4" fill="#475569"/>')
        elems.append('<polygon points="62,48 76,40 76,78 62,70" fill="#334155"/>')
        elems.append('<rect x="34" y="44" width="10" height="5" rx="2" fill="#f59e0b"/>')
        elems.append('<polygon points="76,42 268,14 268,104 76,76" fill="#fef08a" fill-opacity="0.45"/>')
        elems.append('<line x1="76" y1="42" x2="268" y2="14" stroke="#eab308" stroke-width="1.4" stroke-dasharray="4,3"/>')
        elems.append('<line x1="76" y1="76" x2="268" y2="104" stroke="#eab308" stroke-width="1.4" stroke-dasharray="4,3"/>')
        # Screen on right
        elems.append('<polygon points="268,14 316,28 316,104 268,90" fill="#ffffff" stroke="#334155" stroke-width="2"/>')
        elems.append('<text x="292" y="114" font-size="11" font-weight="700" fill="#475569" text-anchor="middle">荧幕 / 白墙</text>')
    else:
        elems.append('<rect x="274" y="48" width="44" height="22" rx="4" fill="#475569"/>')
        elems.append('<polygon points="274,48 260,40 260,78 274,70" fill="#334155"/>')
        elems.append('<polygon points="260,42 70,14 70,104 260,76" fill="#fef08a" fill-opacity="0.45"/>')
        elems.append('<polygon points="24,28 70,14 70,90 24,104" fill="#ffffff" stroke="#334155" stroke-width="2"/>')

    # Object in middle (x ~ 165)
    if obj_type == "ball":
        elems.append('<circle cx="168" cy="59" r="20" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2"/>')
        elems.append('<path d="M153,46 Q168,59 153,72 M183,46 Q168,59 183,72" fill="none" stroke="#dbeafe" stroke-width="1.6"/>')
    elif obj_type == "glass":
        elems.append('<polygon points="154,36 184,42 184,82 154,76" fill="#e0f2fe" fill-opacity="0.55" stroke="#0284c7" stroke-width="2"/>')
        elems.append('<line x1="160" y1="44" x2="176" y2="60" stroke="#ffffff" stroke-width="2"/>')
    elif obj_type == "tracing":
        elems.append('<polygon points="154,36 184,42 184,82 154,76" fill="#f1f5f9" fill-opacity="0.82" stroke="#64748b" stroke-width="2" stroke-dasharray="3,2"/>')
        if extra_text:
            elems.append(f'<text x="169" y="63" font-size="11" font-weight="700" fill="#334155" text-anchor="middle">{extra_text}</text>')
    elif obj_type == "card":
        elems.append('<polygon points="154,36 184,42 184,82 154,76" fill="#92400e" stroke="#451a03" stroke-width="2"/>')
    elif obj_type == "pencil":
        elems.append('<rect x="163" y="38" width="10" height="44" fill="#f59e0b" stroke="#78350f" stroke-width="1.5"/>')
        elems.append('<polygon points="163,38 168,26 173,38" fill="#fde68a" stroke="#78350f" stroke-width="1.4"/>')
        elems.append('<polygon points="166,30 168,26 170,30" fill="#1e293b"/>')
    elif obj_type == "cup":
        elems.append('<polygon points="155,40 181,40 177,78 159,78" fill="#e0f2fe" fill-opacity="0.55" stroke="#0284c7" stroke-width="2"/>')
        elems.append('<ellipse cx="168" cy="40" rx="13" ry="3.5" fill="#bae6fd" stroke="#0284c7" stroke-width="1.5"/>')
    elif obj_type == "block_e":
        elems.append('<path d="M154,34 h28 v9 h-18 v9 h14 v9 h-14 v9 h18 v9 h-28 z" fill="#b45309" stroke="#451a03" stroke-width="2"/>')
    elif obj_type == "prism":
        elems.append('<polygon points="168,36 148,76 188,76" fill="#e0f2fe" fill-opacity="0.5" stroke="#0284c7" stroke-width="2"/>')
        elems.append('<line x1="168" y1="36" x2="176" y2="76" stroke="#0284c7" stroke-width="1.3"/>')
    elif obj_type == "glass_on_box":
        elems.append('<rect x="148" y="58" width="42" height="24" fill="#b45309" stroke="#451a03" stroke-width="2"/>')
        elems.append('<circle cx="169" cy="44" r="13" fill="#e0f2fe" fill-opacity="0.55" stroke="#0284c7" stroke-width="2"/>')
        elems.append('<text x="169" y="25" font-size="10" font-weight="700" fill="#0369a1" text-anchor="middle">玻璃球</text>')
        elems.append('<text x="169" y="96" font-size="10" font-weight="700" fill="#78350f" text-anchor="middle">木箱</text>')
    elif obj_type == "none":
        pass

    # Shadow on screen
    if torch_dir == "right":
        if shadow == "clear":
            elems.append('<polygon points="278,34 306,42 306,78 278,70" fill="#0f172a"/>')
        elif shadow == "blur":
            elems.append('<polygon points="278,34 306,42 306,78 278,70" fill="#94a3b8" fill-opacity="0.45"/>')
            if extra_text:
                elems.append(f'<text x="292" y="61" font-size="11" fill="#64748b" text-anchor="middle">{extra_text}</text>')
        elif shadow == "none":
            pass

    if obj_label:
        elems.append(f'<text x="168" y="106" font-size="12" font-weight="800" fill="#1e293b" text-anchor="middle">{obj_label}</text>')
    return _svg_wrap("".join(elems), 340, 120, cls="wb-svg wb-svg-sm", label=f"光照实验：{obj_label or obj_type}", max_w=330)


def _svg_arrangement_option(opt):
    """Draw the 4 arrangements for Page 6 Q3 (torch, wood board, beach ball)."""
    elems = ['<rect x="2" y="2" width="236" height="66" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.3"/>']

    def draw_torch(x, pointing="right"):
        if pointing == "right":
            return (
                f'<rect x="{x}" y="27" width="28" height="14" rx="3" fill="#475569"/>'
                f'<polygon points="{x+28},27 {x+38},21 {x+38},47 {x+28},41" fill="#334155"/>'
                f'<line x1="{x+42}" y1="24" x2="{x+50}" y2="20" stroke="#f59e0b" stroke-width="2"/>'
                f'<line x1="{x+43}" y1="34" x2="{x+52}" y2="34" stroke="#f59e0b" stroke-width="2"/>'
                f'<line x1="{x+42}" y1="44" x2="{x+50}" y2="48" stroke="#f59e0b" stroke-width="2"/>'
            )
        return (
            f'<rect x="{x+14}" y="27" width="28" height="14" rx="3" fill="#475569"/>'
            f'<polygon points="{x+14},27 {x+4},21 {x+4},47 {x+14},41" fill="#334155"/>'
            f'<line x1="{x}" y1="24" x2="{x-8}" y2="20" stroke="#f59e0b" stroke-width="2"/>'
            f'<line x1="{x-1}" y1="34" x2="{x-10}" y2="34" stroke="#f59e0b" stroke-width="2"/>'
            f'<line x1="{x}" y1="44" x2="{x-8}" y2="48" stroke="#f59e0b" stroke-width="2"/>'
        )

    def draw_board(x):
        return f'<polygon points="{x},12 {x+22},18 {x+22},58 {x},52" fill="#d97706" fill-opacity="0.35" stroke="#92400e" stroke-width="2"/>'

    def draw_ball(cx):
        return (
            f'<circle cx="{cx}" cy="35" r="16" fill="#eff6ff" stroke="#1e3a8a" stroke-width="2"/>'
            f'<path d="M{cx-16},35 Q{cx},22 {cx+16},35 M{cx},19 Q{cx-8},35 {cx},51" fill="none" stroke="#2563eb" stroke-width="1.8"/>'
        )

    if opt == "A":
        elems.extend([draw_torch(16, "right"), draw_board(110), draw_ball(192)])
    elif opt == "B":
        elems.extend([draw_ball(46), draw_board(110), draw_torch(180, "left")])
    elif opt == "C":
        elems.extend([draw_board(24), draw_ball(106), draw_torch(168, "right")])
    else:  # D
        elems.extend([draw_board(24), draw_ball(106), draw_torch(182, "left")])
    return _svg_wrap("".join(elems), 240, 70, cls="wb-svg wb-svg-xs", label=f"选项 {opt} 摆放方式", max_w=220)


def _svg_tree_shadow():
    """Page 6 Q4: Tree with shadow pointing toward S (bottom-left); light from Q (top-right)."""
    inner = (
        '<rect x="2" y="2" width="276" height="156" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        '<rect x="14" y="102" width="252" height="44" rx="4" fill="#e2e8f0"/>'
        # Shadow toward S (bottom-left)
        '<polygon points="140,108 150,112 94,142 66,136 88,120" fill="#0f172a"/>'
        # Tree trunk & crown
        '<rect x="136" y="72" width="12" height="38" fill="#78350f"/>'
        '<circle cx="142" cy="54" r="24" fill="#22c55e" stroke="#14532d" stroke-width="2"/>'
        '<circle cx="126" cy="64" r="14" fill="#16a34a"/>'
        '<circle cx="158" cy="64" r="14" fill="#16a34a"/>'
        # Position labels R, Q, S, P
        '<circle cx="62" cy="28" r="14" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>'
        '<text x="62" y="33" font-size="14" font-weight="900" fill="#1d4ed8" text-anchor="middle">R</text>'
        '<circle cx="220" cy="28" r="14" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>'
        '<text x="220" y="33" font-size="14" font-weight="900" fill="#1d4ed8" text-anchor="middle">Q</text>'
        '<circle cx="52" cy="118" r="14" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>'
        '<text x="52" y="123" font-size="14" font-weight="900" fill="#1d4ed8" text-anchor="middle">S</text>'
        '<circle cx="220" cy="118" r="14" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>'
        '<text x="220" y="123" font-size="14" font-weight="900" fill="#1d4ed8" text-anchor="middle">P</text>'
        '<text x="142" y="154" font-size="11" font-weight="700" fill="#475569" text-anchor="middle">图 1：树的影子朝向 S</text>'
    )
    return _svg_wrap(inner, 280, 160, cls="wb-svg wb-svg-sm", label="树的影子与光源方向图", max_w=270)


def _svg_car_night(headlights=True, num_lbl="1"):
    """Page 3 B: Night driving car with or without headlights."""
    beam = (
        '<polygon points="140,68 232,52 232,102 140,80" fill="#fef08a" fill-opacity="0.78"/>'
        if headlights
        else ""
    )
    cap = "夜晚开车头灯" if headlights else "夜晚没开车头灯"
    inner = (
        '<rect x="2" y="2" width="236" height="114" rx="10" fill="#0f172a" stroke="#334155" stroke-width="1.5"/>'
        '<path d="M196,20 a10,10 0 1,0 10,14 a7,7 0 1,1 -10,-14 z" fill="#fde047"/>'
        '<polygon points="2,86 238,86 238,116 2,116" fill="#334155"/>'
        '<line x1="10" y1="100" x2="226" y2="100" stroke="#94a3b8" stroke-width="2" stroke-dasharray="10,8"/>'
        f"{beam}"
        '<rect x="44" y="60" width="96" height="24" rx="6" fill="#ef4444" stroke="#7f1d1d" stroke-width="1.5"/>'
        '<path d="M58,60 L72,42 L114,42 L128,60 Z" fill="#fca5a5" stroke="#7f1d1d" stroke-width="1.5"/>'
        '<circle cx="68" cy="84" r="9" fill="#1e293b" stroke="#cbd5e1" stroke-width="2"/>'
        '<circle cx="120" cy="84" r="9" fill="#1e293b" stroke="#cbd5e1" stroke-width="2"/>'
        f'<circle cx="138" cy="70" r="4" fill="{"#fef08a" if headlights else "#475569"}"/>'
        f'<text x="16" y="24" font-size="13" font-weight="900" fill="#ffffff">图 {num_lbl}：{cap}</text>'
    )
    return _svg_wrap(inner, 240, 118, cls="wb-svg wb-svg-xs", label=f"图 {num_lbl} {cap}", max_w=230)


def _svg_box_experiment():
    """Page 10 D: Observing objects inside a dark box without vs with flashlight."""
    inner = (
        '<rect x="2" y="2" width="356" height="126" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        # Left panel: no flashlight
        '<rect x="14" y="22" width="154" height="94" rx="8" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1.2"/>'
        '<rect x="64" y="48" width="84" height="52" rx="4" fill="#1e293b" stroke="#0f172a" stroke-width="2"/>'
        '<circle cx="64" cy="74" r="6" fill="#0f172a" stroke="#cbd5e1" stroke-width="1.5"/>'
        '<text x="106" y="78" font-size="11" fill="#94a3b8" text-anchor="middle">盒内漆黑</text>'
        '<text x="36" y="78" font-size="18" text-anchor="middle">👀</text>'
        '<text x="91" y="18" font-size="11" font-weight="800" fill="#334155" text-anchor="middle">① 没用手电筒照射</text>'
        # Right panel: with flashlight
        '<rect x="188" y="22" width="154" height="94" rx="8" fill="#fefce8" stroke="#eab308" stroke-width="1.2"/>'
        '<rect x="238" y="48" width="84" height="52" rx="4" fill="#fef9c3" stroke="#ca8a04" stroke-width="2"/>'
        '<rect x="272" y="26" width="16" height="22" rx="3" fill="#475569"/>'
        '<polygon points="274,48 286,48 310,96 250,96" fill="#fde047" fill-opacity="0.5"/>'
        '<text x="280" y="79" font-size="11" font-weight="800" fill="#854d0e" text-anchor="middle">铅笔 尺 橡皮</text>'
        '<text x="210" y="78" font-size="18" text-anchor="middle">👀</text>'
        '<text x="265" y="18" font-size="11" font-weight="800" fill="#854d0e" text-anchor="middle">② 用手电筒照射</text>'
    )
    return _svg_wrap(inner, 360, 130, cls="wb-svg wb-svg-sm", label="纸盒开孔观察实验", max_w=350)


def _svg_camping_night():
    """Page 24 B1: Night camping scene with hanging camp lamp + campfire."""
    inner = (
        '<rect x="2" y="2" width="356" height="146" rx="10" fill="#0f172a" stroke="#334155" stroke-width="1.5"/>'
        '<rect x="2" y="102" width="356" height="46" rx="4" fill="#1e293b"/>'
        # Tent
        '<polygon points="104,104 180,22 256,104" fill="#334155" stroke="#94a3b8" stroke-width="2"/>'
        '<polygon points="144,104 180,42 216,104" fill="#fef9c3" fill-opacity="0.22"/>'
        # Hanging camp lamp inside tent (light source 1)
        '<line x1="180" y1="30" x2="180" y2="48" stroke="#cbd5e1" stroke-width="2"/>'
        '<circle cx="180" cy="56" r="14" fill="#fde047" fill-opacity="0.35"/>'
        '<rect x="174" y="48" width="12" height="16" rx="3" fill="#facc15" stroke="#ca8a04" stroke-width="1.5"/>'
        '<text x="180" y="20" font-size="10" font-weight="800" fill="#fde047" text-anchor="middle">⛺ 帐篷内露营灯</text>'
        # Campfire (light source 2)
        '<circle cx="122" cy="116" r="18" fill="#fb923c" fill-opacity="0.3"/>'
        '<path d="M122,96 C132,108 134,120 122,126 C110,120 112,108 122,96 Z" fill="#f97316"/>'
        '<path d="M122,106 C127,112 128,120 122,124 C116,120 117,112 122,106 Z" fill="#fde047"/>'
        '<line x1="106" y1="126" x2="138" y2="122" stroke="#92400e" stroke-width="4"/>'
        '<line x1="106" y1="122" x2="138" y2="126" stroke="#78350f" stroke-width="4"/>'
        '<text x="122" y="142" font-size="10" font-weight="800" fill="#fdba74" text-anchor="middle">🔥 营地火堆</text>'
        # Guitar & rocks (non-light sources)
        '<text x="242" y="122" font-size="11" font-weight="700" fill="#cbd5e1" text-anchor="middle">🎸 吉他 · 🪨 石头 · 🍲 煮食锅</text>'
    )
    return _svg_wrap(inner, 360, 150, cls="wb-svg wb-svg-sm", label="夜晚露营情景图", max_w=350)


def _svg_shadow_e_option(kind):
    """Page 7 B1(a) shadow options for wooden letter E."""
    elems = ['<rect x="2" y="2" width="96" height="76" rx="6" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>']
    if kind == "clear_E":
        elems.append('<path d="M30,14 h38 v10 h-26 v11 h22 v10 h-22 v11 h26 v10 h-38 z" fill="#0f172a"/>')
    elif kind == "blur_E":
        elems.append('<path d="M30,14 h38 v10 h-26 v11 h22 v10 h-22 v11 h26 v10 h-38 z" fill="#cbd5e1"/>')
    elif kind == "circle":
        elems.append('<circle cx="50" cy="40" r="22" fill="#0f172a"/>')
    else:
        elems.append('<text x="50" y="44" font-size="12" fill="#94a3b8" text-anchor="middle">无影子</text>')
    return _svg_wrap("".join(elems), 100, 80, cls="wb-svg wb-svg-xs", label=f"影子选项 {kind}", max_w=96)


def _svg_p23_q7_option(opt):
    """Page 23 Q7 shadow options (glass ball on wooden box)."""
    elems = ['<rect x="2" y="2" width="84" height="76" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>']
    if opt == "A":
        elems.append('<circle cx="44" cy="22" r="13" fill="#0f172a"/>')
        elems.append('<rect x="22" y="36" width="44" height="30" fill="#0f172a"/>')
    elif opt == "B":
        elems.append('<circle cx="44" cy="40" r="16" fill="#0f172a"/>')
    elif opt == "C":
        elems.append('<rect x="18" y="26" width="52" height="28" fill="#0f172a"/>')
    else:  # D
        elems.append('<rect x="27" y="22" width="34" height="34" fill="#0f172a"/>')
    return _svg_wrap("".join(elems), 88, 80, cls="wb-svg wb-svg-xs", label=f"观察结果选项 {opt}", max_w=84)


META = {
    "id": "s2-sc-v3-t6",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "SC",
    "subject_zh": "科学",
    "volume": "V3",
    "topic_num": 6,
    "title_zh": "单元 6：光和暗",
    "title_en": "Topic 6: Light and Dark",
    "subtitle": "CW Tuition Centre · S2 SC V3 完整互动练习册（第 3–24 页 · 含第 1–2 页光源与影子概念实验室）",
    "accent": "#2563eb",
    "accent_dark": "#1d4ed8",
    "accent_soft": "#eff6ff",
    "ui_lang": "zh",
    "sol_label": "🔬 科学解析与参考答案",
    "drive_source_url": "https://drive.google.com/file/d/1Fc__7tM6-AkzQqj6nBVlC0xWbtezvEF4/view",
    "lab_type": "s2_sc_lab",
    "lab_config": {
        "title": "单元 6 光和暗 · 概念思维导图（整合课本 p.1–2 笔记）",
        "cards": [
            {
                "group": "光源",
                "icon": "☀️",
                "term": "什么是光源？",
                "summary": "会自己发光的物体称为光源。太阳是地球上最主要的光源。",
                "example": "太阳、路灯、烛火、手电筒、火堆、火把、灯泡、煤油灯、炉火。"
            },
            {
                "group": "光源",
                "icon": "🌙",
                "term": "反光物体不是光源",
                "summary": "月亮、镜子、珍珠项链和奖杯本身不会发光，它们只是反射其他光源的光。",
                "example": "夜晚能看见月亮，是因为月亮反射了太阳的光。"
            },
            {
                "group": "光的重要性",
                "icon": "👁️",
                "term": "光让我们看见物体",
                "summary": "光源照射到物体上，物体把光反射到我们的眼睛，我们才能看见四周的物体。",
                "example": "明亮环境下容易阅读、找东西和安全驾驶；黑暗中很难看清物体。"
            },
            {
                "group": "光的重要性",
                "icon": "🌱",
                "term": "光对人类与植物的作用",
                "summary": "植物需要阳光制造食物才能茁壮成长；人类利用太阳电池发电、用灯塔指引航船。",
                "example": "屋顶太阳能板提供电力；灯塔光线为水手航海导航。"
            },
            {
                "group": "影子的形成",
                "icon": "🧱",
                "term": "不透明物体 → 清晰影子",
                "summary": "当光被物体阻挡时，就会在物体后面形成影子。完全不透光的物体形成清晰影子。",
                "example": "木板、铅笔、字典、硬币、皮球、石头、课本。"
            },
            {
                "group": "影子的形成",
                "icon": "🌫️",
                "term": "半透明 vs 透明物体",
                "summary": "半透明物体让一部分光透过，形成模糊影子；透明物体让大部分光透过，形成非常模糊或没有影子。",
                "example": "半透明：描图纸、毛玻璃、纱布；透明：玻璃杯、透明胶片、透明玻璃片。"
            },
        ],
        "classify": {
            "title": "科学分类挑战：影子的清晰度大分类",
            "instruction": "先点击上方分类箱（清晰影子 / 模糊影子 / 非常模糊或没有影子），再点击下方物体卡片归类！",
            "groups": [
                {"id": "clear", "label": "⬛ 清晰的影子（不透光）", "color": "#1e293b"},
                {"id": "blur", "label": "🌫️ 模糊的影子（部分透光）", "color": "#d97706"},
                {"id": "none", "label": "✨ 非常模糊或没有影子（大部透光）", "color": "#0284c7"},
            ],
            "items": [
                {"label": "🪵 木板", "group": "clear"},
                {"label": "🪙 硬币", "group": "clear"},
                {"label": "📘 课本", "group": "clear"},
                {"label": "📄 描图纸", "group": "blur"},
                {"label": "🪟 毛玻璃", "group": "blur"},
                {"label": "🧣 纱布", "group": "blur"},
                {"label": "🥛 透明玻璃杯", "group": "none"},
                {"label": "🎞️ 透明胶片", "group": "none"},
                {"label": "🔮 玻璃球", "group": "none"},
            ],
        },
        "experiment": {
            "title": "互动实验观察台：手电筒照射不同材质的物体",
            "prompt": "点击切换放在手电筒与荧幕之间的物体，观察荧幕上的影子变化与科学结论！",
            "cases": [
                {
                    "label": "🪵 硬纸卡 / 木块（不透光）",
                    "icon": "⬛",
                    "status": "ok",
                    "result": "荧幕上出现与物体形状一致、边缘非常清晰的黑色影子！",
                    "conclusion": "不透明物体完全不能让光透过，阻挡了光线，因此形成清晰的影子。"
                },
                {
                    "label": "📄 描图纸 / 毛玻璃（半透明）",
                    "icon": "🌫️",
                    "status": "warn",
                    "result": "荧幕上出现浅灰色、轮廓模糊的影子。",
                    "conclusion": "半透明物体只能让一部分的光透过，因此形成模糊的影子。"
                },
                {
                    "label": "🪟 透明玻璃片 / 透明胶片（透明）",
                    "icon": "✨",
                    "status": "ok",
                    "result": "荧幕上一片明亮，几乎没有影子（或非常模糊的影子）。",
                    "conclusion": "透明物体能让大部分的光透过，因此形成非常模糊的影子或没有影子。"
                },
                {
                    "label": "🔦 关闭手电筒（无光源）",
                    "icon": "🌑",
                    "status": "err",
                    "result": "四周一片漆黑，荧幕上完全没有影子。",
                    "conclusion": "没有光，就不会形成影子；影子的形成必须有光源和阻挡光线的物体。"
                },
            ],
        },
    },
    "modules": [
        {"id": "m1", "label": "Module 1 · 光源与影子基础 (p.3–7)", "pages": [3, 4, 5, 6, 7]},
        {"id": "m2", "label": "Module 2 · 第 6 课综合练习 (p.8–16)", "pages": [8, 9, 10, 11, 12, 13, 14, 15, 16]},
        {"id": "m3", "label": "Module 3 · 练习一与练习二 (p.17–21)", "pages": [17, 18, 19, 20, 21]},
        {"id": "m4", "label": "Module 4 · 评估 6 单元测试 (p.22–24)", "pages": [22, 23, 24]},
    ],
}


PAGES = [
    # ===================== PAGE 3 (Module 1: 光源 A-B) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 光源（A 辨别会发光的物体 · B 夜晚行车连一连）",
        "sections": [
            {
                "code": "A",
                "title": "哪些物体会发光？选出所有会发光的物体。[6.1.1 TP1]",
                "skill": "辨别光源",
                "questions": [
                    {
                        "id": "s2sc6-p3-A1",
                        "num": "1–6",
                        "type": "multi_select",
                        "prompt": "观察以下 6 种物体，选出所有<b>会自己发光（光源）</b>的物体：",
                        "options": [
                            "1. 🔦 开着的手电筒",
                            "2. 🔋 干电池",
                            "3. ☀️ 太阳",
                            "4. 🪞 汽车后视镜",
                            "5. 🕯️ 点燃的蜡烛",
                            "6. 🏀 篮球",
                        ],
                        "answers": ["1. 🔦 开着的手电筒", "3. ☀️ 太阳", "5. 🕯️ 点燃的蜡烛"],
                        "solution": "会发光的物体（光源）是 <b>1 手电筒、3 太阳、5 蜡烛</b>。干电池、后视镜和篮球本身不会发光。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "根据图中情况，完成配对。[6.1.2 TP3]",
                "skill": "光对人类活动的重要性",
                "stimulus": (
                    '<div style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center;">'
                    f'{_svg_car_night(True, "1")}{_svg_car_night(False, "2")}'
                    "</div>"
                ),
                "questions": [
                    {
                        "id": "s2sc6-p3-B1",
                        "num": "1",
                        "type": "inline_choice",
                        "prompt": "根据<b>图 1（夜晚开着车头灯行驶的汽车）</b>，选出正确的结果：",
                        "segments": [
                            "图 1 夜晚开着车头灯 → ",
                            {"options": ["(a) 看不清楚前方的路", "(b) 能看清楚前方的路"], "answer": "(b) 能看清楚前方的路"},
                            " → ",
                            {"options": ["(i) 安全", "(ii) 危险"], "answer": "(i) 安全"},
                            "。",
                        ],
                        "solution": "1 → (b) 能看清楚前方的路 → (i) 安全。车头灯发出的光让司机看清前方路况，保障驾驶安全。",
                    },
                    {
                        "id": "s2sc6-p3-B2",
                        "num": "2",
                        "type": "inline_choice",
                        "prompt": "根据<b>图 2（夜晚没开车头灯行驶的汽车）</b>，选出正确的结果：",
                        "segments": [
                            "图 2 夜晚没开车头灯 → ",
                            {"options": ["(a) 看不清楚前方的路", "(b) 能看清楚前方的路"], "answer": "(a) 看不清楚前方的路"},
                            " → ",
                            {"options": ["(i) 安全", "(ii) 危险"], "answer": "(ii) 危险"},
                            "。",
                        ],
                        "solution": "2 → (a) 看不清楚前方的路 → (ii) 危险。黑暗中缺乏光源，司机难以看清前方道路。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 4 (Module 1: 影子的形成 A-C) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 影子的形成（A 形成条件 · B 影子清晰度连线 · C 是非判断）",
        "sections": [
            {
                "code": "A",
                "title": "哪个情况下会形成影子？画 ✓。接着，完成句子。[6.1.3 TP2]",
                "skill": "影子形成的条件",
                "questions": [
                    {
                        "id": "s2sc6-p4-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": (
                            "观察以下两个实验情况，哪个情况下会在白墙上形成影子？"
                            '<div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:8px;">'
                            f'<div><div style="text-align:center;font-weight:800;">情况 1（无物体阻挡）</div>{_svg_torch_setup("none", "空无一物", "none")}</div>'
                            f'<div><div style="text-align:center;font-weight:800;">情况 2（铅笔阻挡光线）</div>{_svg_torch_setup("pencil", "铅笔", "clear")}</div>'
                            "</div>"
                        ),
                        "options": ["情况 1（手电筒直接照白墙）", "情况 2（手电筒照射铅笔，后面有白墙）"],
                        "answer": "情况 2（手电筒照射铅笔，后面有白墙）",
                        "solution": "答案：<b>情况 2</b>。因为铅笔阻挡了手电筒的光，所以会在白墙上形成影子。",
                    },
                    {
                        "id": "s2sc6-p4-A2",
                        "num": "2",
                        "type": "inline_choice",
                        "prompt": "根据上述实验，选出正确的词语完成句子：",
                        "segments": [
                            "当光被物体阻挡，就会在物体的",
                            {"options": ["前面", "后面"], "answer": "后面"},
                            "形成",
                            {"options": ["光芒", "影子"], "answer": "影子"},
                            "。",
                        ],
                        "solution": "当光被物体阻挡，就会在物体的<b>后面</b>形成<b>影子</b>。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "当光照向以下物体时，会形成怎样的影子？连一连。[6.1.4 TP4]",
                "skill": "比较不同物体的影子清晰度",
                "questions": [
                    {
                        "id": "s2sc6-p4-B1",
                        "num": "1–3",
                        "type": "matching",
                        "prompt": "把左边的物体与右边对应的影子情况配对起来：",
                        "left": [
                            "1. ⚽ 皮球（不透光）",
                            "2. 🪟 玻璃（透明）",
                            "3. 📄 描图纸（半透明）",
                        ],
                        "right": [
                            "(a) 影子模糊",
                            "(b) 影子清晰",
                            "(c) 没有影子",
                        ],
                        "answers": [1, 2, 0],
                        "solution": "1 皮球 → (b) 影子清晰；2 玻璃 → (c) 没有影子；3 描图纸 → (a) 影子模糊。",
                    },
                ],
            },
            {
                "code": "C",
                "title": "对的画 ✓，错的画 ✗。[6.1.3 TP2 · 6.1.4 TP4]",
                "skill": "影子的形成与清晰度概念判断",
                "questions": [
                    {
                        "id": "s2sc6-p4-C1",
                        "num": "1–3",
                        "type": "true_false_group",
                        "prompt": "判断以下关于影子的说明是否正确：",
                        "labels": ["✓ 对", "✗ 错"],
                        "statements": [
                            {"text": "1. 没有光，就不会形成影子。", "answer": True},
                            {"text": "2. 当光被物体阻挡时，影子会变得模糊。", "answer": False},
                            {"text": "3. 透明塑料片形成的影子非常模糊，因为它无法让大部分的光透过。", "answer": False},
                        ],
                        "solution": "1. ✓（影子的形成必须有光）；2. ✗（光被不透明物体阻挡会形成清晰的影子）；3. ✗（透明塑料片是因能让大部分的光透过，才形成非常模糊或没有影子）。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 5 (Module 1: 手影游戏 D) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 影子的形成（D 双手影子游戏配对与动物联想）",
        "sections": [
            {
                "code": "D",
                "title": "看图玩一玩，看看双手被光源照射后所形成的影子。连一连，然后写出这些影子像什么动物。[6.1.5 TP6]",
                "skill": "手影游戏与应用",
                "questions": [
                    {
                        "id": "s2sc6-p5-D1",
                        "num": "1–5",
                        "type": "matching",
                        "prompt": "把左边的手势（1–5）与右边所形成的黑影（a–e）连一连：",
                        "left": [
                            "手势 1：右手握拳托在左手下方，左手伸出食指与中指作长触角",
                            "手势 2：双手大拇指交扣，其余四指向两侧平展如翅膀",
                            "手势 3：一手在上伸出两指作长耳朵，另一手在下伸出两只前爪",
                            "手势 4：单手大拇指向上翘起作尖耳，其余四指并拢向前伸作长嘴",
                            "手势 5：一手竖起五指散开作枝状角，另一手横伸作长嘴",
                        ],
                        "right": [
                            "(a) 🐇 坐立竖长耳、伸前爪的黑影",
                            "(b) 🐌 圆壳伸出两根触角的黑影",
                            "(c) 🐦 展开双翅飞翔的黑影",
                            "(d) 🦌 头顶分叉大角的动物黑影",
                            "(e) 🐕 竖耳张嘴的动物头部黑影",
                        ],
                        "answers": [1, 2, 0, 4, 3],
                        "solution": "手势配对：1 → (b) 蜗牛；2 → (c) 鸟；3 → (a) 兔子；4 → (e) 狗/狼；5 → (d) 鹿。",
                    },
                    {
                        "id": "s2sc6-p5-D2",
                        "num": "a–e",
                        "type": "multi_text",
                        "prompt": "发挥想象力，写出影子 (a) 至 (e) 分别像什么动物：",
                        "fields": [
                            {"label": "影子 (a)（配对 3）", "answers": ["兔子", "兔", "小兔", "小兔子", "白兔"]},
                            {"label": "影子 (b)（配对 1）", "answers": ["蜗牛"]},
                            {"label": "影子 (c)（配对 2）", "answers": ["鸟", "小鸟", "飞鸟", "鸟儿", "老鹰", "鸽子"]},
                            {"label": "影子 (d)（配对 5）", "answers": ["鹿", "小鹿", "梅花鹿", "驯鹿", "麋鹿"]},
                            {"label": "影子 (e)（配对 4）", "answers": ["狗", "狼", "狗/狼", "小狗", "野狼"]},
                        ],
                        "solution": "官方答案：(a) 兔子、(b) 蜗牛、(c) 鸟、(d) 鹿、(e) 狗 / 狼。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 6 (Module 1: 全能备考区 A 1-4) =====================
    {
        "page": 6,
        "module": "m1",
        "title": "第 6 页 · 全能备考区（A 选择题 1–4）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。",
                "skill": "光源与影子方向综合评估",
                "questions": [
                    {
                        "id": "s2sc6-p6-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "什么是“光源”？",
                        "options": ["A 光的方向", "B 光的强弱", "C 光的种类", "D 光的来源"],
                        "answer": "D 光的来源",
                        "solution": "答案：<b>D 光的来源</b>。能自己发光的物体就是光源。",
                    },
                    {
                        "id": "s2sc6-p6-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "哪种物体<b>不是</b>光源？",
                        "options": ["A ☀️ 太阳", "B 🌙 月亮", "C 🔥 火堆", "D 💡 开着的台灯"],
                        "answer": "B 🌙 月亮",
                        "solution": "答案：<b>B 月亮</b>。月亮本身不会发光，它只是反射太阳的光。",
                    },
                    {
                        "id": "s2sc6-p6-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": (
                            "哪种情况下会在木板上出现皮球的影子？"
                            '<div style="display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin-top:8px;">'
                            f'<div><b>A</b>{_svg_arrangement_option("A")}</div>'
                            f'<div><b>B</b>{_svg_arrangement_option("B")}</div>'
                            f'<div><b>C</b>{_svg_arrangement_option("C")}</div>'
                            f'<div><b>D</b>{_svg_arrangement_option("D")}</div>'
                            "</div>"
                        ),
                        "options": ["A", "B", "C", "D"],
                        "answer": "D",
                        "solution": "答案：<b>D</b>。只有 D 中手电筒的光直接照向皮球，且木板位于皮球后面作为屏幕，才能出现皮球的影子（A、B 木板挡在中间；C 手电筒背对皮球）。",
                    },
                    {
                        "id": "s2sc6-p6-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": f"[KBAT] 图 1 显示一棵树的影子。根据树所形成的影子，当时的光来自哪个方向？{_svg_tree_shadow()}",
                        "options": ["A P", "B Q", "C R", "D S"],
                        "answer": "B Q",
                        "solution": "答案：<b>B Q</b>。影子总是形成在物体背向光源的另一侧。树影朝向左下方 S，因此光来自右上方 Q。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 7 (Module 1: 全能备考区 B 1a-d) =====================
    {
        "page": 7,
        "module": "m1",
        "title": "第 7 页 · 全能备考区（B 实验作答题 1a–1d）",
        "sections": [
            {
                "code": "B",
                "title": "回答问题。",
                "skill": "木块影子实验分析与光源重要性",
                "stimulus": (
                    "<b>1. 图 1 显示一项实验：</b>打开的手电筒正对着字母 <b>E</b> 形状的木块照射，木块后面是一面白色墙壁。"
                    f"{_svg_torch_setup('block_e', '木块 E', 'none')}"
                ),
                "questions": [
                    {
                        "id": "s2sc6-p7-B1a",
                        "num": "1(a)",
                        "type": "choice",
                        "prompt": (
                            "[KBAT] 根据图 1，选出墙上所形成的正确影子图形："
                            '<div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:8px;">'
                            f'<div style="text-align:center;"><b>①</b>{_svg_shadow_e_option("clear_E")}</div>'
                            f'<div style="text-align:center;"><b>②</b>{_svg_shadow_e_option("blur_E")}</div>'
                            f'<div style="text-align:center;"><b>③</b>{_svg_shadow_e_option("circle")}</div>'
                            f'<div style="text-align:center;"><b>④</b>{_svg_shadow_e_option("none")}</div>'
                            "</div>"
                        ),
                        "options": [
                            "① 清晰的黑色「E」字影子",
                            "② 模糊的灰色「E」字影子",
                            "③ 黑色圆形影子",
                            "④ 墙上没有影子",
                        ],
                        "answer": "① 清晰的黑色「E」字影子",
                        "solution": "答案：<b>① 清晰的黑色「E」字影子</b>。木块不透光，墙上会形成与木块形状相同的清晰黑色 E 影子。",
                    },
                    {
                        "id": "s2sc6-p7-B1b",
                        "num": "1(b)",
                        "type": "choice",
                        "prompt": "根据图 1，圈出木块所形成的影子的清晰程度。",
                        "options": ["非常清晰", "有些模糊"],
                        "answer": "非常清晰",
                        "solution": "答案：<b>非常清晰</b>。木块属于不透明物体。",
                    },
                    {
                        "id": "s2sc6-p7-B1c",
                        "num": "1(c)",
                        "type": "choice",
                        "prompt": "根据你在 1(b) 的答案，在正确的原因旁画 ✓。",
                        "options": ["光完全透过木块。", "一部分的光透过木块。", "光被木块阻挡。"],
                        "answer": "光被木块阻挡。",
                        "solution": "答案：<b>光被木块阻挡。</b>（木块不能让光透过，光线被阻挡后形成清晰的影子。）",
                    },
                    {
                        "id": "s2sc6-p7-B1d",
                        "num": "1(d)",
                        "type": "text",
                        "prompt": "写出光源的一个重要性。",
                        "answers": [
                            "让我们看清楚周围的物体",
                            "让我们看清楚周围的物体。",
                            "照明",
                            "照明。",
                            "让我们看见周围的物体",
                            "让我们在黑暗中看见物体",
                        ],
                        "accept_keywords": [["看", "照", "明", "活动", "安全", "食物", "生长", "指引"]],
                        "hint": "提示：例如「让我们看清楚周围的物体」或「照明」。",
                        "solution": "官方答案：<b>让我们看清楚周围的物体。/ 照明。</b>（或任何合理的答案）",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 8 (Module 2: A-B) =====================
    {
        "page": 8,
        "module": "m2",
        "title": "第 8 页 · 第 6 课练习（A 光源圆圈图 · B 主要光源）",
        "sections": [
            {
                "code": "A",
                "title": "看图填一填。[i-THINK · 说出光的来源]",
                "skill": "识别生活中的各种光源",
                "questions": [
                    {
                        "id": "s2sc6-p8-A1",
                        "num": "1–6",
                        "type": "word_bank",
                        "prompt": "把下方代表各种光源的编号与名称，填入圆圈图对应的 6 个位置：",
                        "bank": ["E 手电筒", "F 烛火", "G 路灯", "H 煤油灯", "I 灯泡", "J 炉火"],
                        "items": [
                            {"before": "上方图（💡 玻璃螺口灯）：", "after": "", "answer": "I 灯泡"},
                            {"before": "右上图（🔥 煤气炉燃烧的火圈）：", "after": "", "answer": "J 炉火"},
                            {"before": "右下图（🕯️ 燃烧着的蜡烛）：", "after": "", "answer": "F 烛火"},
                            {"before": "下方图（🛣️ 路边太阳能灯柱）：", "after": "", "answer": "G 路灯"},
                            {"before": "左下图（🔦 手持照明筒）：", "after": "", "answer": "E 手电筒"},
                            {"before": "左上图（🏮 提手玻璃罩煤油灯）：", "after": "", "answer": "H 煤油灯"},
                        ],
                        "solution": "顺时针依次为：上方 <b>I 灯泡</b> → 右上 <b>J 炉火</b> → 右下 <b>F 烛火</b> → 下方 <b>G 路灯</b> → 左下 <b>E 手电筒</b> → 左上 <b>H 煤油灯</b>。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "哪项是光的主要来源？画“✓”。[说出光的来源]",
                "skill": "光的主要来源",
                "questions": [
                    {
                        "id": "s2sc6-p8-B1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "以下哪项是地球上<b>光的主要来源</b>？",
                        "options": ["🌙 月亮", "☀️ 太阳", "⭐ 星星"],
                        "answer": "☀️ 太阳",
                        "solution": "答案：<b>太阳</b>。太阳是地球最主要的光源。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 9 (Module 2: C 1-3) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 第 6 课练习（C 光亮与黑暗环境下进行活动）",
        "sections": [
            {
                "code": "C",
                "title": "哪种情况下较容易进行活动？画“✓”。[比较在光和暗的情况下进行的活动]",
                "skill": "比较光亮与黑暗下的活动",
                "questions": [
                    {
                        "id": "s2sc6-p9-C1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "夜晚在马路边行走，哪种情况较容易看清路面？",
                        "options": ["(a) 漆黑没有路灯的马路", "(b) 有明亮路灯照亮的马路"],
                        "answer": "(b) 有明亮路灯照亮的马路",
                        "solution": "答案：<b>(b)</b>。有路灯照明时较容易看清道路，行走更安全。",
                    },
                    {
                        "id": "s2sc6-p9-C2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "夜晚在房间里寻找滚到床底下的皮球，哪种情况较容易找到？",
                        "options": ["(a) 关灯漆黑的房间", "(b) 开着日光灯的明亮房间"],
                        "answer": "(b) 开着日光灯的明亮房间",
                        "solution": "答案：<b>(b)</b>。开灯后房间明亮，能清楚看见床底下的皮球。",
                    },
                    {
                        "id": "s2sc6-p9-C3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "夜晚在草丛里寻找母鸡，哪种情况较容易找到？",
                        "options": ["(a) 用手电筒照亮草丛寻找", "(b) 在黑暗中摸索寻找"],
                        "answer": "(a) 用手电筒照亮草丛寻找",
                        "solution": "答案：<b>(a)</b>。手电筒发出的光能照亮黑暗中的草丛，容易看见母鸡。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 10 (Module 2: D 1-3) =====================
    {
        "page": 10,
        "module": "m2",
        "title": "第 10 页 · 第 6 课练习（D 纸盒开孔观察实验）",
        "sections": [
            {
                "code": "D",
                "title": "回答下题。[比较在光和暗的情况下进行的活动]",
                "skill": "黑暗纸盒实验与推理",
                "stimulus": (
                    "<b>以下显示可仪进行一项实验的步骤：</b><br>"
                    "(1) 在盒子上钻两个小孔。<br>"
                    "(2) 将铅笔、尺和橡皮放入盒子里。<br>"
                    "(3) 从小孔观察物体，并记录观察结果。<br>"
                    "(4) 用一个手电筒从另一个小孔照射盒子，并重复步骤 3。"
                    f"{_svg_box_experiment()}"
                ),
                "questions": [
                    {
                        "id": "s2sc6-p10-D1",
                        "num": "1",
                        "type": "true_false_group",
                        "prompt": "把看得见的物体画“✓”，看不见的物体画“✗”，以完成观察结果记录：",
                        "labels": ["✓ 看得见", "✗ 看不见"],
                        "statements": [
                            {"text": "没用手电筒照射盒子 — 铅笔", "answer": False},
                            {"text": "没用手电筒照射盒子 — 尺", "answer": False},
                            {"text": "没用手电筒照射盒子 — 橡皮", "answer": False},
                            {"text": "用手电筒照射盒子 — 铅笔", "answer": True},
                            {"text": "用手电筒照射盒子 — 尺", "answer": True},
                            {"text": "用手电筒照射盒子 — 橡皮", "answer": True},
                        ],
                        "solution": "没用手电筒照射盒子时，铅笔、尺、橡皮都看不见（全 ✗）；用手电筒照射后，三件物体都能看见（全 ✓）。",
                    },
                    {
                        "id": "s2sc6-p10-D2",
                        "num": "2",
                        "type": "text",
                        "prompt": "为什么可仪无法看见盒子里的物体？",
                        "answers": ["盒子里黑暗", "盒子里很黑暗", "因为盒子里黑暗", "盒子里没有光", "因为盒子里没有光"],
                        "accept_keywords": [["黑", "暗", "没有光", "没光", "无光"]],
                        "hint": "提示：没有手电筒照射时，盒子里面的光线情况是怎样的？",
                        "solution": "官方答案：<b>盒子里黑暗</b>（盒子里没有光，因此无法看见物体）。",
                    },
                    {
                        "id": "s2sc6-p10-D3",
                        "num": "3",
                        "type": "text",
                        "prompt": "可仪如何才能看见盒子里的物体？<br>用手电筒照射所发出的 ________。",
                        "answers": ["亮光", "光", "光线", "灯光"],
                        "accept_keywords": [["光"]],
                        "hint": "提示：填写 2 个字（手电筒发出的什么？）。",
                        "solution": "官方答案：<b>亮光</b>（用手电筒照射所发出的亮光）。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 11 (Module 2: E 1-6) =====================
    {
        "page": 11,
        "module": "m2",
        "title": "第 11 页 · 第 6 课练习（E 光对人类和植物的重要性选词填空）",
        "sections": [
            {
                "code": "E",
                "title": "选择适当的答案，填写在横线上。[光对人类和植物的重要性]",
                "skill": "光对人类与植物的重要性",
                "questions": [
                    {
                        "id": "s2sc6-p11-E1",
                        "num": "1–6",
                        "type": "word_bank",
                        "prompt": "从词库中选出正确的词语填入各题横线上：",
                        "bank": ["指引", "食物", "茁壮", "电力", "看见", "太阳", "容易", "活动"],
                        "items": [
                            {"before": "1. ☀️ ", "after": " 是主要的光源。", "answer": "太阳"},
                            {"before": "2. 🏙️ 光让人们 ", "after": " 周围的景物。", "answer": "看见"},
                            {"before": "3(a). 🏀 周围明亮，人们 ", "after": " 进行各种……", "answer": "容易"},
                            {"before": "3(b). ……进行各种 ", "after": " 。", "answer": "活动"},
                            {"before": "4(a). 🌱 植物需要阳光制造 ", "after": " ，才能长得……", "answer": "食物"},
                            {"before": "4(b). ……才能长得 ", "after": " 。", "answer": "茁壮"},
                            {"before": "5. 🔋 太阳电池提供 ", "after": " 。", "answer": "电力"},
                            {"before": "6. 🗼 灯塔的光可 ", "after": " 航船靠岸。", "answer": "指引"},
                        ],
                        "solution": "1. 太阳；2. 看见；3. 容易、活动；4. 食物、茁壮；5. 电力；6. 指引。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 12 (Module 2: F 1-12) =====================
    {
        "page": 12,
        "module": "m2",
        "title": "第 12 页 · 第 6 课练习（F 辨别产生清晰影子的物体）",
        "sections": [
            {
                "code": "F",
                "title": "哪些物体会产生清晰的影子？画“✓”。[影子的形成]",
                "skill": "识别产生清晰影子的不透明物体",
                "questions": [
                    {
                        "id": "s2sc6-p12-F1",
                        "num": "1–12",
                        "type": "multi_select",
                        "prompt": "从以下 12 种物体中，选出所有会<b>产生清晰影子（不透明）</b>的物体：",
                        "options": [
                            "1. 📕 字典",
                            "2. 🪟 透明玻璃片",
                            "3. 🧽 橡皮",
                            "4. 🪑 矮木桌",
                            "5. 🎂 生日快乐纸卡",
                            "6. 🪵 木板",
                            "7. 🛍️ 半透明塑料袋",
                            "8. 🪟 透明玻璃窗",
                            "9. 🎞️ 透明胶片",
                            "10. 🧪 玻璃烧杯",
                            "11. 🌫️ 毛玻璃百叶窗",
                            "12. 📘 书本",
                        ],
                        "answers": [
                            "1. 📕 字典",
                            "3. 🧽 橡皮",
                            "4. 🪑 矮木桌",
                            "5. 🎂 生日快乐纸卡",
                            "6. 🪵 木板",
                            "12. 📘 书本",
                        ],
                        "solution": "官方答案：<b>1 字典、3 橡皮、4 矮木桌、5 生日快乐纸卡、6 木板、12 书本</b>。这些都是不能让光透过的不透明物体。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 13 (Module 2: G 1-3) =====================
    {
        "page": 13,
        "module": "m2",
        "title": "第 13 页 · 第 6 课练习（G 写出荧幕上影子的情况）",
        "sections": [
            {
                "code": "G",
                "title": "写出荧幕上影子的情况。[比较和辨别影子的清晰度]",
                "skill": "比较硬纸卡、玻璃片和描绘纸的影子",
                "questions": [
                    {
                        "id": "s2sc6-p13-G1",
                        "num": "1",
                        "type": "text",
                        "prompt": f"观察实验图，完成横线：{_svg_torch_setup('card', '硬纸卡', 'clear')}<br>观察：荧幕上有 ________ 的影子。",
                        "answers": ["清晰", "非常清晰", "很清晰"],
                        "hint": "提示：硬纸卡不透光，填 2 个字（清晰 / 模糊）。",
                        "solution": "官方答案：<b>清晰</b>（荧幕上有清晰的影子）。",
                    },
                    {
                        "id": "s2sc6-p13-G2",
                        "num": "2",
                        "type": "text",
                        "prompt": f"观察实验图，完成横线：{_svg_torch_setup('glass', '玻璃片', 'none')}<br>观察：荧幕上 ________ 影子。",
                        "answers": ["没有", "无", "不产生"],
                        "hint": "提示：玻璃片让大部分光透过，填 2 个字。",
                        "solution": "官方答案：<b>没有</b>（荧幕上没有影子）。",
                    },
                    {
                        "id": "s2sc6-p13-G3",
                        "num": "3",
                        "type": "text",
                        "prompt": f"观察实验图，完成横线：{_svg_torch_setup('tracing', '描绘纸', 'blur', extra_text='light')}<br>观察：荧幕上有 ________ 的影子。",
                        "answers": ["模糊", "有些模糊", "不清晰"],
                        "hint": "提示：描绘纸让一部分光透过，填 2 个字。",
                        "solution": "官方答案：<b>模糊</b>（荧幕上有模糊的影子）。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 14 (Module 2: H & I) =====================
    {
        "page": 14,
        "module": "m2",
        "title": "第 14 页 · 第 6 课练习（H 影子情况连线 · I 根据透光程度作结论）",
        "sections": [
            {
                "code": "H",
                "title": "画线连一连以下物体与其影子的情况。[影子的清晰度]",
                "skill": "辨别物体透光性与影子清晰度",
                "questions": [
                    {
                        "id": "s2sc6-p14-H1",
                        "num": "1–3",
                        "type": "matching",
                        "prompt": "把左边的物体与右边相应的影子情况连起来：",
                        "left": ["🪙 硬币", "📄 描图纸", "🎞️ 透明塑料卡"],
                        "right": ["非常模糊的影子或没有影子", "模糊的影子", "清晰的影子"],
                        "answers": [2, 1, 0],
                        "solution": "硬币 → 清晰的影子；描图纸 → 模糊的影子；透明塑料卡 → 非常模糊的影子或没有影子。",
                    },
                ],
            },
            {
                "code": "I",
                "title": "根据观察结果，作出结论。[影子的清晰度]",
                "skill": "根据透光程度作出科学结论",
                "questions": [
                    {
                        "id": "s2sc6-p14-I1",
                        "num": "1",
                        "type": "text",
                        "prompt": "<b>观察结果：</b>物体 P 完全不能让光透过。<br><b>结论：</b>物体 P 会产生 ________。",
                        "answers": ["清晰的影子", "清晰影子", "非常清晰的影子"],
                        "accept_keywords": [["清晰"], ["影子"]],
                        "solution": "官方答案：<b>清晰的影子</b>。",
                    },
                    {
                        "id": "s2sc6-p14-I2",
                        "num": "2",
                        "type": "text",
                        "prompt": "<b>观察结果：</b>物体 Q 只能让一部分的光透过。<br><b>结论：</b>物体 Q 会产生 ________。",
                        "answers": ["模糊的影子", "模糊影子", "不清晰的影子"],
                        "accept_keywords": [["模糊", "不清晰"], ["影子"]],
                        "solution": "官方答案：<b>模糊的影子</b>。",
                    },
                    {
                        "id": "s2sc6-p14-I3",
                        "num": "3",
                        "type": "multi_text",
                        "prompt": "<b>观察结果：</b>物体 R 让大部分的光透过。<br><b>结论：</b>物体 R 会产生非常 ________ 或 ________。",
                        "fields": [
                            {"label": "第 1 空（非常___）", "answers": ["模糊的影子", "模糊"]},
                            {"label": "第 2 空（或___）", "answers": ["没有影子", "无影子"]},
                        ],
                        "solution": "官方答案：物体 R 会产生非常<b>模糊的影子</b>或<b>没有影子</b>。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 15 (Module 2: J 1-4) =====================
    {
        "page": 15,
        "module": "m2",
        "title": "第 15 页 · 第 6 课练习（J 手影游戏配对）",
        "sections": [
            {
                "code": "J",
                "title": "根据手影游戏，找出形成的影子。把代表答案的英文字母填写在格子里。[影子游戏]",
                "skill": "手势与黑影对应推理",
                "questions": [
                    {
                        "id": "s2sc6-p15-J1",
                        "num": "1–4",
                        "type": "matching",
                        "prompt": "观察 4 种手影游戏的手势（1–4），分别配对荧幕上形成的影子（P–S）：",
                        "left": [
                            "手势 1：左手握住右手腕，右手竖起大拇指与小指",
                            "手势 2：双手交叉大拇指相扣，其余八指向左右张开",
                            "手势 3：双手叠合向前伸出长嘴，两只大拇指向上翘作耳朵",
                            "手势 4：一手在上竖两指作长耳，另一手在前伸出小爪",
                        ],
                        "right": [
                            "P：🦀 八只脚向左右伸展的螃蟹/蜘蛛状黑影",
                            "Q：🐇 竖起长耳朵坐立的兔子黑影",
                            "R：👑 顶部两侧尖角竖起（像小羊/皇冠）的黑影",
                            "S：🐴 竖起双耳的长脸马头黑影",
                        ],
                        "answers": [2, 0, 3, 1],
                        "solution": "官方答案：<b>1 → R</b>；<b>2 → P</b>；<b>3 → S</b>；<b>4 → Q</b>。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 16 (Module 2: K 1-2) =====================
    {
        "page": 16,
        "module": "m2",
        "title": "第 16 页 · 第 6 课练习（K 光源识别与影子实验树状图）",
        "sections": [
            {
                "code": "K",
                "title": "回答以下问题。[光的来源 · 比较和辨别影子的清晰度]",
                "skill": "数据源分析与 i-THINK 树状图分类",
                "questions": [
                    {
                        "id": "s2sc6-p16-K1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "哪项是光源？画“✓”。",
                        "options": ["🔦 手电筒", "🎒 书包", "🪞 手镜"],
                        "answer": "🔦 手电筒",
                        "solution": "答案：<b>手电筒</b>。书包和镜子都不会自己发光。",
                    },
                    {
                        "id": "s2sc6-p16-K2a",
                        "num": "2(a)",
                        "type": "choice",
                        "prompt": (
                            "下表显示一项实验的观察结果："
                            '<table class="wb-table" style="max-width:380px;margin:8px auto;">'
                            "<tr><th>物体</th><th>影子的情况</th></tr>"
                            "<tr><td>课本</td><td>清晰的影子</td></tr>"
                            "<tr><td>玻璃杯</td><td>非常模糊的影子或没有影子</td></tr>"
                            "<tr><td>毛玻璃</td><td>模糊的影子</td></tr>"
                            "</table>"
                            "以下哪种物体能让<b>大部分的光透过</b>？在正确的答案旁画“✓”。"
                        ),
                        "options": ["课本", "玻璃杯", "毛玻璃"],
                        "answer": "玻璃杯",
                        "solution": "答案：<b>玻璃杯</b>。能让大部分光透过的透明物体会形成非常模糊的影子或没有影子。",
                    },
                    {
                        "id": "s2sc6-p16-K2b",
                        "num": "2(b)",
                        "type": "text",
                        "prompt": "为什么课本会产生清晰的影子？",
                        "answers": [
                            "它不能让光透过",
                            "它不能让光透过。",
                            "课本不能让光透过",
                            "课本不能让光透过。",
                            "因为课本不能让光透过",
                            "它完全不能让光透过",
                            "它阻挡了光",
                        ],
                        "accept_keywords": [["不能", "无法", "阻挡", "不透"], ["光"]],
                        "hint": "提示：从课本能不能让光透过回答。",
                        "solution": "官方答案：<b>它不能让光透过。</b>",
                    },
                    {
                        "id": "s2sc6-p16-K2c",
                        "num": "2(c)",
                        "type": "classify",
                        "prompt": "[i-THINK] 根据上述物体产生影子的情况，把物体分类，以完成树状图：",
                        "items": ["玻璃杯", "毛玻璃", "课本"],
                        "groups": [
                            {"id": "g1", "label": "(i) 非常模糊或没有影子", "answers": ["玻璃杯"]},
                            {"id": "g2", "label": "(ii) 模糊", "answers": ["毛玻璃"]},
                            {"id": "g3", "label": "(iii) 清晰", "answers": ["课本"]},
                        ],
                        "solution": "(i) 非常模糊或没有影子：<b>玻璃杯</b>；(ii) 模糊：<b>毛玻璃</b>；(iii) 清晰：<b>课本</b>。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 17 (Module 3: 练习一 A) =====================
    {
        "page": 17,
        "module": "m3",
        "title": "第 17 页 · 练习一：光源（A 辨别光源与完成句子）",
        "sections": [
            {
                "code": "A",
                "title": "把光源画 (✓)，不是光源画 (✗)。然后，完成句子。[SP6.1.1 TP1]",
                "skill": "辨别光源与定义",
                "questions": [
                    {
                        "id": "s2sc6-p17-A1",
                        "num": "1–6",
                        "type": "true_false_group",
                        "prompt": "判断以下 6 个物体是不是光源：",
                        "labels": ["✓ 光源", "✗ 不是光源"],
                        "statements": [
                            {"text": "1. 🎒 书包", "answer": False},
                            {"text": "2. 💡 桌灯（开亮）", "answer": True},
                            {"text": "3. ☀️ 太阳", "answer": True},
                            {"text": "4. 🏐 球", "answer": False},
                            {"text": "5. ⏰ 闹钟", "answer": False},
                            {"text": "6. 🕯️ 蜡烛（点燃）", "answer": True},
                        ],
                        "solution": "1. ✗（书包）；2. ✓（桌灯）；3. ✓（太阳）；4. ✗（球）；5. ✗（闹钟）；6. ✓（蜡烛）。",
                    },
                    {
                        "id": "s2sc6-p17-A7",
                        "num": "7",
                        "type": "text",
                        "prompt": "光使我们 ________ 周围的景物。",
                        "answers": ["看见", "看清楚", "看到"],
                        "solution": "官方答案：<b>看见</b>（光使我们看见周围的景物）。",
                    },
                    {
                        "id": "s2sc6-p17-A8",
                        "num": "8",
                        "type": "text",
                        "prompt": "会发光的物体被称为 ________。",
                        "answers": ["光源"],
                        "solution": "官方答案：<b>光源</b>。",
                    },
                    {
                        "id": "s2sc6-p17-A9",
                        "num": "9",
                        "type": "multi_select",
                        "prompt": "上图中的哪三个物体是光源？（选出 3 项）",
                        "options": ["书包", "桌灯", "太阳", "球", "闹钟", "蜡烛"],
                        "answers": ["桌灯", "太阳", "蜡烛"],
                        "solution": "官方答案：上图中的<b>桌灯、太阳和蜡烛</b>是光源。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 18 (Module 3: 练习一 B) =====================
    {
        "page": 18,
        "module": "m3",
        "title": "第 18 页 · 练习一：光源（B 夜晚手电筒与月亮情景题）",
        "sections": [
            {
                "code": "B",
                "title": "根据以下两个情况，圈出正确的答案。[SP6.1.2 · SP6.1.6 · TP3]",
                "skill": "对比有手电筒与无手电筒的夜晚环境",
                "stimulus": (
                    "<b>情景图说明：</b><br>"
                    "• <b>左图：</b>夜晚天上有月亮，男孩拿着打开的<b>手电筒</b>照亮前方的小路，清楚看见前方的路。<br>"
                    "• <b>右图：</b>夜晚天上同样有月亮，但男孩没有手电筒，在<b>黑暗</b>中摸索前行，看不清周围的物体。"
                ),
                "questions": [
                    {
                        "id": "s2sc6-p18-B1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "我们在怎样的环境里会看不清楚周围的物体？",
                        "options": ["黑暗", "明亮"],
                        "answer": "黑暗",
                        "solution": "答案：<b>黑暗</b>。",
                    },
                    {
                        "id": "s2sc6-p18-B2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "根据上图的两种情况，哪个<b>不属于</b>光源？",
                        "options": ["手电筒", "月亮"],
                        "answer": "月亮",
                        "solution": "答案：<b>月亮</b>。月亮本身不会发光，它只反射太阳的光。",
                    },
                    {
                        "id": "s2sc6-p18-B3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "根据上图的两种情况，哪个<b>是</b>光源？",
                        "options": ["月亮", "手电筒"],
                        "answer": "手电筒",
                        "solution": "答案：<b>手电筒</b>。",
                    },
                    {
                        "id": "s2sc6-p18-B4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "光对人类很重要。有光，人类能够 ________ 周围的物体。",
                        "options": ["听见", "看见"],
                        "answer": "看见",
                        "solution": "答案：<b>看见</b>。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 19 (Module 3: 练习一 C) =====================
    {
        "page": 19,
        "module": "m3",
        "title": "第 19 页 · 练习一：光源（C 光在日常生活中的用途）",
        "sections": [
            {
                "code": "C",
                "title": "根据以下的情况，在正确的答案下画线。[SP6.1.2 TP5]",
                "skill": "光在生活中的实际用途",
                "questions": [
                    {
                        "id": "s2sc6-p19-C1",
                        "num": "1",
                        "type": "inline_choice",
                        "prompt": "🚗 情景 1：汽车行驶在装有灯光的隧道里。",
                        "segments": [
                            "隧道里的光线能让驾驶者（",
                            {"options": ["安全驾驶", "困难驾驶"], "answer": "安全驾驶"},
                            "）。",
                        ],
                        "solution": "答案：<b>安全驾驶</b>。",
                    },
                    {
                        "id": "s2sc6-p19-C2",
                        "num": "2",
                        "type": "inline_choice",
                        "prompt": "📖 情景 2：男孩在夜晚打开桌灯坐在书桌前看书。",
                        "segments": [
                            "使用桌灯让我们能在晚间（",
                            {"options": ["阅读", "睡觉"], "answer": "阅读"},
                            "）。",
                        ],
                        "solution": "答案：<b>阅读</b>。",
                    },
                    {
                        "id": "s2sc6-p19-C3",
                        "num": "3",
                        "type": "inline_choice",
                        "prompt": "🗼 情景 3：海边礁石上的灯塔向海面射出明亮的光束。",
                        "segments": [
                            "灯塔的光线是水手们的（",
                            {"options": ["航海导航", "交通导航"], "answer": "航海导航"},
                            "）。",
                        ],
                        "solution": "答案：<b>航海导航</b>。",
                    },
                    {
                        "id": "s2sc6-p19-C4",
                        "num": "4",
                        "type": "inline_choice",
                        "prompt": "🌳 情景 4：阳光普照的白天公园。",
                        "segments": [
                            "太阳的光线能帮助我们在白天（",
                            {"options": ["进行活动", "休息"], "answer": "进行活动"},
                            "）。",
                        ],
                        "solution": "答案：<b>进行活动</b>。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 20 (Module 3: 练习二 A-B) =====================
    {
        "page": 20,
        "module": "m3",
        "title": "第 20 页 · 练习二：影子的形成（A 形成原理 · B 比较影子清晰度）",
        "sections": [
            {
                "code": "A",
                "title": "影子是怎样形成的？把正确的答案画 (✓)，错的画 (✗)。[SP6.1.3 TP2]",
                "skill": "影子形成原理",
                "questions": [
                    {
                        "id": "s2sc6-p20-A1",
                        "num": "1–2",
                        "type": "true_false_group",
                        "prompt": "判断以下两句关于影子形成原因的说明：",
                        "labels": ["✓ 对", "✗ 错"],
                        "statements": [
                            {"text": "1. 当光线不能穿透物体时就形成影子。", "answer": True},
                            {"text": "2. 当光线穿透物体时就会形成影子。", "answer": False},
                        ],
                        "solution": "1. ✓；2. ✗。当光线被物体阻挡（不能穿透物体）时，才会形成影子。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "根据以下实验里的物体，比较并写出影子的清晰度。[SP6.1.4 TP4]",
                "skill": "比较纸张、玻璃杯子、皮球的影子清晰度",
                "questions": [
                    {
                        "id": "s2sc6-p20-B1",
                        "num": "1–3",
                        "type": "word_bank",
                        "prompt": (
                            "手电筒分别照射以下 3 种物体，从词库中选出各物体的影子清晰度："
                            '<div style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:6px;">'
                            f'{_svg_torch_setup("tracing", "1. 纸张", "none")}'
                            f'{_svg_torch_setup("cup", "2. 玻璃杯子", "none")}'
                            f'{_svg_torch_setup("ball", "3. 皮球", "none")}'
                            "</div>"
                        ),
                        "bank": ["影子清晰", "影子不清晰", "没有影子"],
                        "items": [
                            {"before": "1. 纸张（薄纸让部分光透过）：", "after": "", "answer": "影子不清晰"},
                            {"before": "2. 玻璃杯子（透明让大部分光透过）：", "after": "", "answer": "没有影子"},
                            {"before": "3. 皮球（不透明完全阻挡光）：", "after": "", "answer": "影子清晰"},
                        ],
                        "solution": "官方答案：1. 纸张 → <b>影子不清晰</b>；2. 玻璃杯子 → <b>没有影子</b>；3. 皮球 → <b>影子清晰</b>。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 21 (Module 3: 练习二 C) =====================
    {
        "page": 21,
        "module": "m3",
        "title": "第 21 页 · 练习二：影子的形成（C 制作皮影戏玩偶步骤排序）",
        "sections": [
            {
                "code": "C",
                "title": "顺序排列制作皮影戏玩偶的过程，按先后次序排好步骤 1 至 6。[SP6.1.5 TP6]",
                "skill": "皮影戏玩偶制作流程",
                "questions": [
                    {
                        "id": "s2sc6-p21-C1",
                        "num": "1–6",
                        "type": "order",
                        "prompt": "按制作皮影戏马儿玩偶的正确顺序，从<b>第 1 步</b>排到<b>第 6 步</b>：",
                        "items": [
                            "图 1：用铅笔在纸卡上画出马身与四肢轮廓",
                            "图 2：在白布荧幕后操纵竹签表演皮影戏",
                            "图 3：准备纸卡、铅笔、竹签、扣钉、胶水和剪刀",
                            "图 4：把竹签粘贴在玩偶身体和四肢上",
                            "图 5：用剪刀剪下画好的马身与四肢",
                            "图 6：用扣钉把马的四肢连接到身体上",
                        ],
                        "answer": [
                            "图 3：准备纸卡、铅笔、竹签、扣钉、胶水和剪刀",
                            "图 1：用铅笔在纸卡上画出马身与四肢轮廓",
                            "图 5：用剪刀剪下画好的马身与四肢",
                            "图 6：用扣钉把马的四肢连接到身体上",
                            "图 4：把竹签粘贴在玩偶身体和四肢上",
                            "图 2：在白布荧幕后操纵竹签表演皮影戏",
                        ],
                        "solution": "官方次序：图 3（步骤 1）→ 图 1（步骤 2）→ 图 5（步骤 3）→ 图 6（步骤 4）→ 图 4（步骤 5）→ 图 2（步骤 6）。对应课本填号：1→2、2→6、3→1、4→5、5→3、6→4。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 22 (Module 4: 评估 6 A 1-5) =====================
    {
        "page": 22,
        "module": "m4",
        "title": "第 22 页 · 评估 6（A 选择题 1–5）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。（第 1–5 题）",
                "skill": "单元测试：光源、重要性与透明材料",
                "questions": [
                    {
                        "id": "s2sc6-p22-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "[KBAT 分析] 哪种物体是光源？",
                        "options": ["A 📿 闪亮的珍珠项链", "B 💎 装满珠宝的宝箱", "C 🏆 闪亮的金属奖杯", "D 🕯️ 点燃的蜡烛"],
                        "answer": "D 🕯️ 点燃的蜡烛",
                        "solution": "答案：<b>D 点燃的蜡烛</b>。项链 (A)、珠宝 (B) 和奖杯 (C) 只会反射光线，不会自己发光。",
                    },
                    {
                        "id": "s2sc6-p22-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "哪项让我们能够看清楚周围的情况？",
                        "options": ["A 光", "B 影子", "C 镜子", "D 皮球"],
                        "answer": "A 光",
                        "solution": "答案：<b>A 光</b>。",
                    },
                    {
                        "id": "s2sc6-p22-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "丽玲正趴在黑暗的橱柜底下寻找东西。哪种光源最适合被丽玲使用？",
                        "options": ["A 🧨 点燃的火柴", "B 🔥 户外火堆", "C 🍳 煤气炉", "D 🔦 手电筒"],
                        "answer": "D 🔦 手电筒",
                        "solution": "答案：<b>D 手电筒</b>。手电筒便携、明亮且安全，最适合在橱柜下黑暗处找东西。",
                    },
                    {
                        "id": "s2sc6-p22-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "[KBAT 分析] 夜晚，一群童军在树林里围着明亮的营火围坐在一起聊天活动。这显示光对人类的什么重要性？",
                        "options": [
                            "A 让人们能保持温暖",
                            "B 让人们能将食物煮熟",
                            "C 让人们能在黑暗中歌唱",
                            "D 让人们能在黑暗中看见物体",
                        ],
                        "answer": "D 让人们能在黑暗中看见物体",
                        "solution": "答案：<b>D 让人们能在黑暗中看见物体</b>。光使周围变得明亮，让人们能在黑暗中看见物体（温暖和煮熟属于热能，不是光的作用）。",
                    },
                    {
                        "id": "s2sc6-p22-A5",
                        "num": "5",
                        "type": "choice",
                        "prompt": f"下图显示光照在物体 Q 时的情况（屏幕上没有出现影子）。物体 Q 是什么材料制成的？{_svg_torch_setup('prism', '物体 Q', 'none')}",
                        "options": ["A 木板", "B 描图纸", "C 毛玻璃", "D 透明胶片"],
                        "answer": "D 透明胶片",
                        "solution": "答案：<b>D 透明胶片</b>。屏幕没有影子，说明物体 Q 是能让大部分光透过的透明材料。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 23 (Module 4: 评估 6 A 6-12) =====================
    {
        "page": 23,
        "module": "m4",
        "title": "第 23 页 · 评估 6（A 选择题 6–12）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。（第 6–12 题）",
                "skill": "单元测试：影子清晰度与综合分类",
                "questions": [
                    {
                        "id": "s2sc6-p23-A6",
                        "num": "6",
                        "type": "choice",
                        "prompt": "为什么阳光照在我们身上时会形成影子？",
                        "options": ["A 光被阻挡了", "B 光被透过了", "C 光被分散了", "D 光变模糊了"],
                        "answer": "A 光被阻挡了",
                        "solution": "答案：<b>A 光被阻挡了</b>。人体是不透明的，阻挡了阳光，因此形成影子。",
                    },
                    {
                        "id": "s2sc6-p23-A7",
                        "num": "7",
                        "type": "choice",
                        "prompt": (
                            f"[KBAT 分析] 下图显示一项实验（透明玻璃球放在木箱上，手电筒照射它们）。哪项是屏幕上观察到的影子结果？{_svg_torch_setup('glass_on_box', '', 'none')}"
                            '<div style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:8px;">'
                            f'<div style="text-align:center;"><b>A</b>{_svg_p23_q7_option("A")}</div>'
                            f'<div style="text-align:center;"><b>B</b>{_svg_p23_q7_option("B")}</div>'
                            f'<div style="text-align:center;"><b>C</b>{_svg_p23_q7_option("C")}</div>'
                            f'<div style="text-align:center;"><b>D</b>{_svg_p23_q7_option("D")}</div>'
                            "</div>"
                        ),
                        "options": [
                            "A 上圆下方的组合黑影",
                            "B 只有圆形黑影",
                            "C 只有横长方形黑影",
                            "D 只有正方形黑影",
                        ],
                        "answer": "C 只有横长方形黑影",
                        "solution": "答案：<b>C</b>。玻璃球能让大部分光透过，不会形成影子；木箱不能让光透过，会形成清晰的长方形影子。",
                    },
                    {
                        "id": "s2sc6-p23-A8",
                        "num": "8",
                        "type": "choice",
                        "prompt": "不能让光透过的物体会形成怎样的影子？",
                        "options": ["A 清晰的影子", "B 模糊的影子", "C 闪烁的影子", "D 非常模糊的影子"],
                        "answer": "A 清晰的影子",
                        "solution": "答案：<b>A 清晰的影子</b>。",
                    },
                    {
                        "id": "s2sc6-p23-A9",
                        "num": "9",
                        "type": "choice",
                        "prompt": "🔥 观察正在燃烧的<b>火堆</b>。哪项正确地说明这个物体？",
                        "options": ["A 会发光", "B 不会发光", "C 不会产生影子", "D 能让大部分的光透过"],
                        "answer": "A 会发光",
                        "solution": "答案：<b>A 会发光</b>。燃烧的火堆是一种光源。",
                    },
                    {
                        "id": "s2sc6-p23-A10",
                        "num": "10",
                        "type": "choice",
                        "prompt": (
                            "[KBAT 分析 · i-THINK] 以下是根据物体所形成的影子的清晰度来分类的：<br>"
                            "• <b>Q 组：</b>铅笔、闹钟<br>"
                            "• <b>R 组：</b>毛玻璃、纱布<br>"
                            "以下哪些物体分别属于 Q 和 R？"
                        ),
                        "options": [
                            "A Q：量筒 ｜ R：描图纸",
                            "B Q：描图纸 ｜ R：橡皮",
                            "C Q：纸板 ｜ R：描图纸",
                            "D Q：量筒 ｜ R：橡皮",
                        ],
                        "answer": "C Q：纸板 ｜ R：描图纸",
                        "solution": "答案：<b>C</b>。Q 代表会形成清晰影子的物体（不透明：铅笔、闹钟、纸板）；R 代表会形成模糊影子的物体（半透明：毛玻璃、纱布、描图纸）。",
                    },
                    {
                        "id": "s2sc6-p23-A11",
                        "num": "11",
                        "type": "choice",
                        "prompt": "哪个物体会形成<b>非常模糊的影子</b>？",
                        "options": ["A 🪙 50 仙硬币", "B 🧪 玻璃烧杯", "C 👞 鞋子", "D 🧣 手帕"],
                        "answer": "B 🧪 玻璃烧杯",
                        "solution": "答案：<b>B 玻璃烧杯</b>。玻璃烧杯是透明物体，能让大部分光透过，形成非常模糊的影子或没有影子。",
                    },
                    {
                        "id": "s2sc6-p23-A12",
                        "num": "12",
                        "type": "choice",
                        "prompt": "为什么木板会形成清晰的影子？",
                        "options": [
                            "A 木板不能阻挡光",
                            "B 木板不能让光透过",
                            "C 木板能让一部分的光透过",
                            "D 木板能让大部分的光透过",
                        ],
                        "answer": "B 木板不能让光透过",
                        "solution": "答案：<b>B 木板不能让光透过</b>。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 24 (Module 4: 评估 6 B 1-2) =====================
    {
        "page": 24,
        "module": "m4",
        "title": "第 24 页 · 评估 6（B 夜晚露营与活动光照环境）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下的问题。",
                "skill": "识别情景光源与判断活动所需光照",
                "stimulus": f"<b>1. 下图显示在一个夜晚进行的露营活动：</b>{_svg_camping_night()}",
                "questions": [
                    {
                        "id": "s2sc6-p24-B1a",
                        "num": "1(a)",
                        "type": "multi_select",
                        "prompt": "把图中的<b>光源</b>圈起来（选出图中所有的光源）：",
                        "options": [
                            "⛺ 帐篷里挂着的露营灯",
                            "🔥 营地中央的火堆",
                            "🎸 吉他",
                            "🏕️ 帐篷",
                            "🍲 煮食锅",
                            "🪨 石头",
                        ],
                        "answers": ["⛺ 帐篷里挂着的露营灯", "🔥 营地中央的火堆"],
                        "solution": "官方答案：图中的光源有两处——<b>帐篷里挂着的露营灯</b>和<b>营地中央的火堆</b>。",
                    },
                    {
                        "id": "s2sc6-p24-B1b",
                        "num": "1(b)",
                        "type": "choice",
                        "prompt": "为什么光对我们很重要？在正确的说明旁画“✓”。",
                        "options": ["让我们把食物煮熟。", "让我们看见周围的物体。"],
                        "answer": "让我们看见周围的物体。",
                        "solution": "答案：<b>让我们看见周围的物体。</b>（煮熟食物需要的是热，不是光。）",
                    },
                    {
                        "id": "s2sc6-p24-B2a",
                        "num": "2(a)",
                        "type": "choice",
                        "prompt": "📖 活动 (a)：小女孩坐在书桌前看书。这项活动比较适合在<b>光亮</b>还是<b>黑暗</b>中进行？",
                        "options": ["光亮", "黑暗"],
                        "answer": "光亮",
                        "solution": "答案：<b>光亮</b>。阅读需要充足的光线才能看清文字并保护眼睛。",
                    },
                    {
                        "id": "s2sc6-p24-B2b",
                        "num": "2(b)",
                        "type": "choice",
                        "prompt": "🏮 活动 (b)：小男孩提着点亮的灯笼游行。这项活动比较适合在<b>光亮</b>还是<b>黑暗</b>中进行？",
                        "options": ["光亮", "黑暗"],
                        "answer": "黑暗",
                        "solution": "答案：<b>黑暗</b>。提灯笼适合在夜晚黑暗的环境中进行，更能欣赏灯笼发出的光亮。",
                    },
                ],
            },
        ],
    },
]


def verify():
    """Programmatic verification of S2 SC V3 T6 dataset structure and answer keys."""
    assert META["subject"] == "SC", f"Subject must be SC, got {META['subject']}"
    assert META["volume"] == "V3", f"Volume must be V3, got {META['volume']}"
    assert META["lab_type"] == "s2_sc_lab"
    assert len(PAGES) == 22, f"Expected 22 practice pages (p.3–24), got {len(PAGES)}"
    expected_pages = list(range(3, 25))
    actual_pages = [p["page"] for p in PAGES]
    assert actual_pages == expected_pages, f"Page numbers mismatch: {actual_pages}"

    mod_pages = [pg for m in META["modules"] for pg in m["pages"]]
    assert mod_pages == expected_pages, f"Module pages mismatch: {mod_pages}"

    seen_ids = set()
    total_q = 0
    for p in PAGES:
        assert p["sections"], f"Page {p['page']} has no sections"
        for s in p["sections"]:
            assert s["questions"], f"Page {p['page']} section {s['code']} has no questions"
            for q in s["questions"]:
                qid = q["id"]
                assert qid not in seen_ids, f"Duplicate QID: {qid}"
                seen_ids.add(qid)
                assert q.get("solution"), f"Missing solution on {qid}"
                total_q += 1

    # Spot-check critical answer-key invariants
    qmap = {q["id"]: q for p in PAGES for s in p["sections"] for q in s["questions"]}
    assert qmap["s2sc6-p6-A3"]["answer"] == "D"
    assert qmap["s2sc6-p6-A4"]["answer"] == "B Q"
    assert qmap["s2sc6-p12-F1"]["answers"] == [
        "1. 📕 字典", "3. 🧽 橡皮", "4. 🪑 矮木桌", "5. 🎂 生日快乐纸卡", "6. 🪵 木板", "12. 📘 书本"
    ]
    assert qmap["s2sc6-p14-H1"]["answers"] == [2, 1, 0]
    assert qmap["s2sc6-p15-J1"]["answers"] == [2, 0, 3, 1]
    assert qmap["s2sc6-p20-B1"]["items"][0]["answer"] == "影子不清晰"
    assert qmap["s2sc6-p23-A7"]["answer"] == "C 只有横长方形黑影"
    assert qmap["s2sc6-p23-A10"]["answer"] == "C Q：纸板 ｜ R：描图纸"
    return total_q


if __name__ == "__main__":
    n = verify()
    print(f"[OK] data_s2_sc_v3_t6 verified: {len(PAGES)} pages, {n} questions.")
