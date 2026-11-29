# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 SC V3 Topic 7: 单元 7 电 (Booklet Pages 3–25, Notes p.1–2 in Concept Lab)."""


def _svg_wrap(inner, w=280, h=130, cls="wb-svg wb-svg-sm", label="电路图示", max_w=None):
    st = f' style="max-width:{max_w}px;"' if max_w else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'class="{cls}"{st} aria-label="{label}">{inner}</svg>'
    )


def _svg_circuit(
    lit=True,
    switch_closed=True,
    has_battery=True,
    two_batteries=False,
    battery_reversed=False,
    broken_wire=False,
    missing_wire_right=False,
    missing_wire_battery=False,
    broken_filament=False,
    replace_switch_label=None,
    load_type="bulb",
    labels=None,
    caption="",
):
    """Draw a crisp S2 Science circuit diagram with configurable faults/components."""
    h = 152 if caption else 134
    elems = [f'<rect x="2" y="2" width="316" height="{h - 4}" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>']

    # Battery holder top center (x=108..212, y=14..42)
    elems.append('<rect x="108" y="16" width="104" height="28" rx="4" fill="#e2e8f0" stroke="#475569" stroke-width="1.8"/>')
    if has_battery:
        if two_batteries:
            # Left battery
            elems.append('<rect x="114" y="20" width="43" height="20" rx="3" fill="#fef08a" stroke="#b45309" stroke-width="1.5"/>')
            elems.append('<text x="124" y="34" font-size="11" font-weight="900" fill="#1e293b">−</text>')
            elems.append('<text x="145" y="34" font-size="11" font-weight="900" fill="#dc2626">+</text>')
            # Right battery
            elems.append('<rect x="163" y="20" width="43" height="20" rx="3" fill="#fef08a" stroke="#b45309" stroke-width="1.5"/>')
            if battery_reversed:
                elems.append('<text x="172" y="34" font-size="11" font-weight="900" fill="#dc2626">+</text>')
                elems.append('<text x="195" y="34" font-size="11" font-weight="900" fill="#1e293b">−</text>')
            else:
                elems.append('<text x="172" y="34" font-size="11" font-weight="900" fill="#1e293b">−</text>')
                elems.append('<text x="194" y="34" font-size="11" font-weight="900" fill="#dc2626">+</text>')
        else:
            elems.append('<rect x="122" y="20" width="76" height="20" rx="3" fill="#fef08a" stroke="#b45309" stroke-width="1.5"/>')
            elems.append('<rect x="117" y="25" width="5" height="10" rx="1" fill="#b45309"/>')
            elems.append('<text x="132" y="34" font-size="12" font-weight="900" fill="#dc2626">+</text>')
            elems.append('<text x="184" y="34" font-size="12" font-weight="900" fill="#1e293b">−</text>')
    else:
        elems.append('<text x="160" y="34" font-size="11" font-weight="800" fill="#94a3b8" text-anchor="middle">空电池匣</text>')

    # Left wire: battery left (108,30) -> load left (66,102)
    elems.append('<path d="M108,30 C46,30 34,76 66,102" fill="none" stroke="#1e293b" stroke-width="2.4"/>')

    # Right wire: battery right (212,30) -> switch right (254,102)
    if missing_wire_battery:
        elems.append('<path d="M234,34 C272,44 282,78 254,102" fill="none" stroke="#dc2626" stroke-width="2.4" stroke-dasharray="4,2"/>')
        elems.append('<text x="234" y="26" font-size="10" font-weight="800" fill="#dc2626">未接上</text>')
    else:
        elems.append('<path d="M212,30 C274,30 286,76 254,102" fill="none" stroke="#1e293b" stroke-width="2.4"/>')

    # Bottom wire: load right (106,102) -> switch left (196,102)
    if broken_wire:
        elems.append('<line x1="106" y1="102" x2="140" y2="102" stroke="#1e293b" stroke-width="2.4"/>')
        elems.append('<line x1="162" y1="102" x2="196" y2="102" stroke="#1e293b" stroke-width="2.4"/>')
        elems.append('<text x="151" y="118" font-size="10" font-weight="800" fill="#dc2626" text-anchor="middle">电线断裂</text>')
    elif missing_wire_right:
        elems.append('<text x="151" y="106" font-size="10" font-weight="800" fill="#dc2626" text-anchor="middle">（此处未连接电线）</text>')
    else:
        elems.append('<line x1="106" y1="102" x2="196" y2="102" stroke="#1e293b" stroke-width="2.4"/>')

    # Load at (86, 94)
    if load_type == "bulb":
        if lit:
            elems.append('<circle cx="86" cy="76" r="21" fill="#fef08a" fill-opacity="0.72"/>')
            for dx, dy in [(-24, -8), (24, -8), (0, -25), (-18, -20), (18, -20)]:
                elems.append(f'<line x1="{86 + dx * 0.72:.1f}" y1="{76 + dy * 0.72:.1f}" x2="{86 + dx:.1f}" y2="{76 + dy:.1f}" stroke="#eab308" stroke-width="2.2"/>')
        elems.append('<circle cx="86" cy="76" r="13" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>')
        if broken_filament:
            elems.append('<path d="M81,84 L81,74 L84,72 M88,72 L91,74 L91,84" fill="none" stroke="#dc2626" stroke-width="1.6"/>')
            elems.append('<text x="86" y="56" font-size="10" font-weight="800" fill="#dc2626" text-anchor="middle">灯丝断裂</text>')
        else:
            elems.append('<path d="M81,84 L81,74 Q86,69 91,74 L91,84" fill="none" stroke="#b45309" stroke-width="1.6"/>')
        elems.append('<rect x="78" y="88" width="16" height="9" rx="2" fill="#94a3b8" stroke="#334155" stroke-width="1.4"/>')
        elems.append('<rect x="66" y="97" width="40" height="10" rx="2" fill="#cbd5e1" stroke="#334155" stroke-width="1.5"/>')
    elif load_type == "buzzer":
        elems.append('<ellipse cx="86" cy="96" rx="20" ry="12" fill="#334155" stroke="#0f172a" stroke-width="1.8"/>')
        elems.append('<circle cx="86" cy="93" r="4" fill="#e2e8f0"/>')
        elems.append('<text x="86" y="76" font-size="11" font-weight="800" fill="#1d4ed8" text-anchor="middle">🔔 蜂鸣器</text>')
    elif load_type == "fan":
        elems.append('<circle cx="86" cy="76" r="16" fill="#dbeafe" stroke="#2563eb" stroke-width="1.8"/>')
        elems.append('<text x="86" y="81" font-size="16" text-anchor="middle">🌀</text>')
        elems.append('<rect x="76" y="92" width="20" height="14" rx="2" fill="#64748b"/>')
        elems.append('<text x="86" y="56" font-size="10" font-weight="800" fill="#1d4ed8" text-anchor="middle">迷你风扇</text>')

    # Switch / Object slot at (196..254, 102)
    if replace_switch_label:
        elems.append('<rect x="196" y="91" width="58" height="22" rx="6" fill="#eff6ff" stroke="#2563eb" stroke-width="1.8"/>')
        elems.append(f'<text x="225" y="106" font-size="11" font-weight="800" fill="#1e3a8a" text-anchor="middle">{replace_switch_label}</text>')
    else:
        elems.append('<rect x="196" y="98" width="58" height="10" rx="2" fill="#cbd5e1" stroke="#334155" stroke-width="1.4"/>')
        elems.append('<circle cx="206" cy="98" r="3.5" fill="#475569"/>')
        elems.append('<circle cx="244" cy="98" r="3.5" fill="#475569"/>')
        if switch_closed:
            elems.append('<line x1="206" y1="95" x2="246" y2="95" stroke="#0f172a" stroke-width="3.2" stroke-linecap="round"/>')
        else:
            elems.append('<line x1="206" y1="95" x2="244" y2="75" stroke="#dc2626" stroke-width="3.2" stroke-linecap="round"/>')

    # Optional component labels
    if labels:
        if "top" in labels:
            elems.append(f'<text x="160" y="13" font-size="11" font-weight="900" fill="#1d4ed8" text-anchor="middle">{labels["top"]}</text>')
        if "left" in labels:
            elems.append(f'<text x="42" y="84" font-size="11" font-weight="900" fill="#1d4ed8" text-anchor="middle">{labels["left"]}</text>')
        if "right" in labels:
            elems.append(f'<text x="225" y="84" font-size="11" font-weight="900" fill="#1d4ed8" text-anchor="middle">{labels["right"]}</text>')

    if caption:
        elems.append(f'<text x="160" y="{h - 7}" font-size="11.5" font-weight="800" fill="#334155" text-anchor="middle">{caption}</text>')

    return _svg_wrap("".join(elems), 320, h, cls="wb-svg wb-svg-sm", label=caption or "电路图", max_w=310)


def _svg_kettle():
    """Page 7 Q3: Electric kettle with P (plastic handle), Q (rubber cord sheath), R (metal plug prongs)."""
    inner = (
        '<rect x="2" y="2" width="276" height="126" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        # Kettle body
        '<path d="M52,32 L110,32 L116,104 L46,104 Z" fill="#e2e8f0" stroke="#334155" stroke-width="2"/>'
        '<polygon points="44,44 52,36 52,58" fill="#cbd5e1" stroke="#334155" stroke-width="1.8"/>'
        '<rect x="58" y="24" width="46" height="8" rx="3" fill="#475569"/>'
        # Plastic handle P
        '<path d="M111,42 C136,42 136,88 114,88" fill="none" stroke="#1e293b" stroke-width="8" stroke-linecap="round"/>'
        '<line x1="132" y1="54" x2="168" y2="38" stroke="#2563eb" stroke-width="1.5"/>'
        '<text x="174" y="42" font-size="12" font-weight="900" fill="#1d4ed8">P（塑料把手）</text>'
        # Insulated cord Q
        '<path d="M116,96 C158,116 208,112 204,88" fill="none" stroke="#334155" stroke-width="4"/>'
        '<line x1="176" y1="108" x2="206" y2="108" stroke="#2563eb" stroke-width="1.5"/>'
        '<text x="210" y="112" font-size="11" font-weight="900" fill="#1d4ed8">Q（胶皮）</text>'
        # Plug & metal pins R
        '<rect x="192" y="68" width="24" height="20" rx="3" fill="#1e293b"/>'
        '<rect x="197" y="54" width="4" height="14" fill="#f59e0b" stroke="#92400e" stroke-width="1"/>'
        '<rect x="207" y="54" width="4" height="14" fill="#f59e0b" stroke="#92400e" stroke-width="1"/>'
        '<line x1="212" y1="60" x2="226" y2="60" stroke="#dc2626" stroke-width="1.5"/>'
        '<text x="229" y="64" font-size="11" font-weight="900" fill="#dc2626">R（金属脚）</text>'
    )
    return _svg_wrap(inner, 280, 130, cls="wb-svg wb-svg-sm", label="电水壶 P Q R 部位图", max_w=275)


def _svg_buzzer_wire_game():
    """Page 16 J: Copper wire loop & iron ring buzzer game."""
    inner = (
        '<rect x="2" y="2" width="336" height="136" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        '<rect x="30" y="104" width="280" height="18" rx="4" fill="#cbd5e1" stroke="#475569" stroke-width="1.5"/>'
        # Two wooden posts
        '<rect x="58" y="28" width="14" height="76" fill="#d97706" stroke="#78350f" stroke-width="1.5"/>'
        '<rect x="268" y="28" width="14" height="76" fill="#d97706" stroke="#78350f" stroke-width="1.5"/>'
        # Wavy copper wire
        '<path d="M72,42 C100,14 118,86 146,50 C174,14 192,86 220,50 C240,26 254,48 268,42" fill="none" stroke="#b45309" stroke-width="3.2"/>'
        # Iron ring wand
        '<circle cx="110" cy="54" r="9" fill="none" stroke="#334155" stroke-width="2.6"/>'
        '<line x1="78" y1="78" x2="103" y2="60" stroke="#1e293b" stroke-width="5" stroke-linecap="round"/>'
        '<text x="168" y="20" font-size="11" font-weight="800" fill="#92400e" text-anchor="middle">铜线（弯曲金属轨）</text>'
        '<text x="92" y="96" font-size="10.5" font-weight="800" fill="#1e293b" text-anchor="middle">铁环手柄</text>'
        # Battery & buzzer on base
        '<rect x="130" y="96" width="46" height="16" rx="3" fill="#fef08a" stroke="#b45309" stroke-width="1.5"/>'
        '<text x="153" y="108" font-size="9.5" font-weight="800" fill="#854d0e" text-anchor="middle">干电池</text>'
        '<circle cx="222" cy="104" r="10" fill="#334155"/>'
        '<text x="222" y="132" font-size="10.5" font-weight="800" fill="#1d4ed8" text-anchor="middle">🔔 蜂鸣器</text>'
        '<path d="M78,78 C54,96 76,122 130,106 M176,106 L212,106 M232,106 C288,112 298,66 282,42" fill="none" stroke="#334155" stroke-width="1.8"/>'
    )
    return _svg_wrap(inner, 340, 140, cls="wb-svg wb-svg-sm", label="铁环通过铜线蜂鸣器装置图", max_w=330)


def _svg_scissors():
    """Page 23 Q12: Scissors with plastic handles and iron blades."""
    inner = (
        '<rect x="2" y="2" width="256" height="106" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        # Blades (iron)
        '<polygon points="116,52 214,34 128,62" fill="#94a3b8" stroke="#334155" stroke-width="1.8"/>'
        '<polygon points="116,56 214,74 128,46" fill="#cbd5e1" stroke="#334155" stroke-width="1.8"/>'
        '<circle cx="122" cy="54" r="3.5" fill="#1e293b"/>'
        # Handles (plastic)
        '<ellipse cx="76" cy="36" rx="22" ry="13" fill="none" stroke="#2563eb" stroke-width="6"/>'
        '<ellipse cx="76" cy="72" rx="22" ry="13" fill="none" stroke="#2563eb" stroke-width="6"/>'
        '<line x1="96" y1="42" x2="118" y2="52" stroke="#2563eb" stroke-width="5"/>'
        '<line x1="96" y1="66" x2="118" y2="56" stroke="#2563eb" stroke-width="5"/>'
        '<text x="58" y="18" font-size="11.5" font-weight="900" fill="#1d4ed8">塑料（握把）</text>'
        '<text x="196" y="22" font-size="11.5" font-weight="900" fill="#334155" text-anchor="middle">铁（刀刃）</text>'
    )
    return _svg_wrap(inner, 260, 110, cls="wb-svg wb-svg-xs", label="剪刀材料标示图", max_w=250)


META = {
    "id": "s2-sc-v3-t7",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "SC",
    "subject_zh": "科学",
    "volume": "V3",
    "topic_num": 7,
    "title_zh": "单元 7：电",
    "title_en": "Topic 7: Electricity",
    "subtitle": "CW Tuition Centre · S2 SC V3 完整互动练习册（第 3–25 页 · 含第 1–2 页完整电路与导体概念实验室）",
    "accent": "#2563eb",
    "accent_dark": "#1d4ed8",
    "accent_soft": "#eff6ff",
    "ui_lang": "zh",
    "sol_label": "🔬 科学解析与参考答案",
    "drive_source_url": "https://drive.google.com/file/d/13O8Ft7cq5onQSPq3I8baD2gKlYzTnUAX/view",
    "lab_type": "s2_sc_lab",
    "lab_config": {
        "title": "单元 7 电 · 概念思维导图（整合课本 p.1–2 笔记）",
        "cards": [
            {
                "group": "电路元件",
                "icon": "🔋",
                "term": "干电池（提供电流）",
                "summary": "干电池是电路中的电源，负责提供电流。使用两节干电池时必须正极（+）接负极（−）。",
                "example": "手电筒电池、遥控器电池；装在干电池匣里。"
            },
            {
                "group": "电路元件",
                "icon": "💡",
                "term": "灯泡（发出光亮）",
                "summary": "灯泡安装在灯泡座上，电流通过完整电路时灯泡发光，也可用作检验电路是否完整。",
                "example": "除了灯泡，蜂鸣器（发声）或迷你风扇（转动）也能检验电路是否完整。"
            },
            {
                "group": "电路元件",
                "icon": "🔌",
                "term": "开关与电线",
                "summary": "开关用来接通或截断电路；电线用来连接所有电路元件并让电流通过。",
                "example": "按下开关 → 接通电路；拉起开关 → 截断电路。"
            },
            {
                "group": "灯泡不亮的原因",
                "icon": "⚠️",
                "term": "7 大常见电路故障",
                "summary": "开关没按下、干电池电量耗尽、干电池装置错误、灯丝烧毁/断裂、电线断裂、电线没完整连接、灯泡没正确装在灯泡座上。",
                "example": "检查两节干电池是否正极对正极（+ 对 +）装反了！"
            },
            {
                "group": "电导体",
                "icon": "⚡",
                "term": "什么是电导体？",
                "summary": "能让电流通过、使灯泡发亮的物体叫做电导体。大多数金属、铅笔芯、盐水、醋和橙汁都是电导体。",
                "example": "铁钉、铁片、硬币、回形针、图钉、针、刀片、铅笔芯、铜线、金戒指、钢尺、盐水。"
            },
            {
                "group": "电的绝缘体",
                "icon": "🛡️",
                "term": "什么是电的绝缘体？",
                "summary": "不能让电流通过、灯泡不会发亮的物体叫做电的绝缘体，常用作电线外皮和电器把手来防触电。",
                "example": "橡皮、火柴、树枝、棉花棒、塑料梳子、塑料吸管、木片、木尺、木筷、玻璃片、纸张、绒线、橡皮筋。"
            },
        ],
        "classify": {
            "title": "科学分类挑战：电导体 vs 电的绝缘体",
            "instruction": "先点击上方目标分类箱，再点击下方物体卡片进行归类（检验它们能否代替开关让灯泡发亮）！",
            "groups": [
                {"id": "cond", "label": "⚡ 电导体（灯泡发亮）", "color": "#2563eb"},
                {"id": "insu", "label": "🛡️ 电的绝缘体（灯泡不亮）", "color": "#d97706"},
            ],
            "items": [
                {"label": "🔩 铁钉", "group": "cond"},
                {"label": "📎 回形针", "group": "cond"},
                {"label": "✏️ 铅笔芯", "group": "cond"},
                {"label": "🪙 50 仙硬币", "group": "cond"},
                {"label": "🧂 盐水", "group": "cond"},
                {"label": "🧽 橡皮", "group": "insu"},
                {"label": "🥤 塑料吸管", "group": "insu"},
                {"label": "🪵 木尺", "group": "insu"},
                {"label": "🧶 绒线", "group": "insu"},
                {"label": "🪟 玻璃片", "group": "insu"},
            ],
        },
        "experiment": {
            "title": "互动电路排障观察台：灯泡为什么不发亮？",
            "prompt": "点击切换不同的电路状态，观察灯泡是否发亮与科学原因！",
            "cases": [
                {
                    "label": "✅ 完整闭合电路（开关闭合）",
                    "icon": "💡",
                    "status": "ok",
                    "result": "灯泡明亮发光！",
                    "conclusion": "电流顺利通过干电池、电线、闭合开关与灯泡，形成了完整电路。"
                },
                {
                    "label": "🔓 开关没有被按下",
                    "icon": "🌑",
                    "status": "warn",
                    "result": "灯泡不会发亮。",
                    "conclusion": "开关拉起时截断了电路，电流无法流通。"
                },
                {
                    "label": "🔋 两节干电池正极对正极（+ 对 +）",
                    "icon": "❌",
                    "status": "err",
                    "result": "灯泡不会发亮！",
                    "conclusion": "干电池装置错误，必须重新调整两极方向（正极接负极）才能让电流流通。"
                },
                {
                    "label": "⚡ 用回形针代替开关",
                    "icon": "💡",
                    "status": "ok",
                    "result": "灯泡发亮！",
                    "conclusion": "回形针是金属制成的电导体，能让电流通过。"
                },
                {
                    "label": "🛡️ 用橡皮 / 塑料吸管代替开关",
                    "icon": "🌑",
                    "status": "err",
                    "result": "灯泡不会发亮。",
                    "conclusion": "橡皮和塑料吸管是电的绝缘体，不能让电流通过。"
                },
            ],
        },
    },
    "modules": [
        {"id": "m1", "label": "Module 1 · 完整电路与导体基础 (p.3–8)", "pages": [3, 4, 5, 6, 7, 8]},
        {"id": "m2", "label": "Module 2 · 第 7 课综合练习 (p.9–17)", "pages": [9, 10, 11, 12, 13, 14, 15, 16, 17]},
        {"id": "m3", "label": "Module 3 · 练习一与练习二 (p.18–21)", "pages": [18, 19, 20, 21]},
        {"id": "m4", "label": "Module 4 · 评估 7 单元测试 (p.22–25)", "pages": [22, 23, 24, 25]},
    ],
}


PAGES = [
    # ===================== PAGE 3 (Module 1: 完整电路 A-B) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 完整电路（A 电路元件名称 · B 电路元件功用连线）",
        "sections": [
            {
                "code": "A",
                "title": "写出以下电路元件的名称。[7.1.1 TP1]",
                "skill": "识别电路元件名称",
                "questions": [
                    {
                        "id": "s2sc7-p3-A1",
                        "num": "1–4",
                        "type": "word_bank",
                        "prompt": "从词库中选出对应 4 个电路元件图示的名称：",
                        "bank": ["干电池", "灯泡", "电线", "开关"],
                        "items": [
                            {"before": "1. 💡 玻璃球内带灯丝与螺旋底座的元件：", "after": "", "answer": "灯泡"},
                            {"before": "2. 🔋 标有正极（+）和负极（−）的圆柱电源：", "after": "", "answer": "干电池"},
                            {"before": "3. 🔘 底座上带有可按下闸刀手柄的元件：", "after": "", "answer": "开关"},
                            {"before": "4. 〰️ 两端露出金属铜丝的细长导线：", "after": "", "answer": "电线"},
                        ],
                        "solution": "1. <b>灯泡</b>；2. <b>干电池</b>；3. <b>开关</b>；4. <b>电线</b>。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "以下电路元件有什么功用？连一连。[7.1.2 TP2]",
                "skill": "电路元件的功能",
                "questions": [
                    {
                        "id": "s2sc7-p3-B1",
                        "num": "1–3",
                        "type": "matching",
                        "prompt": "把左边的电路元件与右边正确的功用连起来：",
                        "left": ["1. 💡 灯泡", "2. 🔋 干电池", "3. 🔘 开关"],
                        "right": ["(a) 提供电流", "(b) 接通或截断电路", "(c) 发出光亮"],
                        "answers": [2, 0, 1],
                        "solution": "1 灯泡 → (c) 发出光亮；2 干电池 → (a) 提供电流；3 开关 → (b) 接通或截断电路。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 4 (Module 1: 完整电路 C 1-4) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 完整电路（C 观察 P–S 电路与组装完整电路）",
        "sections": [
            {
                "code": "C",
                "title": "观察以下电路，完成几道题。[7.1.3 TP3]",
                "skill": "判断完整电路并分析故障原因",
                "stimulus": (
                    '<div style="display:grid;grid-template-columns:repeat(2,1fr);gap:8px;">'
                    f'{_svg_circuit(lit=False, switch_closed=True, missing_wire_battery=True, caption="电路 P：开关按下，右侧电线未接上干电池")}'
                    f'{_svg_circuit(lit=False, switch_closed=False, caption="电路 Q：电线接好，但开关没有被按下")}'
                    f'{_svg_circuit(lit=True, switch_closed=True, caption="电路 R：元件接好，开关按下，灯泡发亮")}'
                    f'{_svg_circuit(lit=True, replace_switch_label="鳄鱼夹相接", caption="电路 S：鳄鱼夹互相夹紧接通，灯泡发亮")}'
                    "</div>"
                ),
                "questions": [
                    {
                        "id": "s2sc7-p4-C1",
                        "num": "1",
                        "type": "multi_select",
                        "prompt": "哪个是<b>完整电路</b>？（选出所有完整电路）",
                        "options": ["电路 P", "电路 Q", "电路 R", "电路 S"],
                        "answers": ["电路 R", "电路 S"],
                        "solution": "官方答案：<b>R, S</b>。电路 R 与 S 中电流都能顺利流通，使灯泡发亮。",
                    },
                    {
                        "id": "s2sc7-p4-C2",
                        "num": "2",
                        "type": "text",
                        "prompt": "你怎么知道电路是否完整？完成句子。<br>如果电路是完整的，灯泡就会 ________。",
                        "answers": ["发亮", "发光", "亮起来", "亮"],
                        "solution": "官方答案：<b>发亮</b>（如果电路是完整的，灯泡就会发亮）。",
                    },
                    {
                        "id": "s2sc7-p4-C3",
                        "num": "3",
                        "type": "multi_text",
                        "prompt": "在电路 P 至 S 中，有两个电路的灯泡是不会发亮的。写出这两个电路（P 或 Q）灯泡不会发亮的原因：",
                        "fields": [
                            {
                                "label": "电路 P 不发亮的原因",
                                "answers": ["电线没有连接干电池", "电线没有连接干电池。", "电线没连接干电池", "电线没有完整连接"],
                                "accept_keywords": [["电线"], ["没有", "没", "未"], ["连接", "接"]],
                            },
                            {
                                "label": "电路 Q 不发亮的原因",
                                "answers": ["开关没有被按下", "开关没有被按下。", "开关没被按下", "开关没有按下", "开关拉起了"],
                                "accept_keywords": [["开关"], ["没有", "没", "未", "拉起"]],
                            },
                        ],
                        "solution": "官方答案：<b>P</b> → 电线没有连接干电池；<b>Q</b> → 开关没有被按下。",
                    },
                    {
                        "id": "s2sc7-p4-C4",
                        "num": "4",
                        "type": "choice",
                        "prompt": (
                            "图中干电池负极已用一根电线连接到灯泡座的一端。要组装成一个<b>完整的电路</b>，还需要用两根电线怎样连接其余元件？"
                            f"{_svg_circuit(lit=False, switch_closed=True, missing_wire_right=True, caption='待组装：干电池正极、开关两端、灯泡另一端')}"
                        ),
                        "options": [
                            "① 干电池正极 → 开关一端；开关另一端 → 灯泡座另一端",
                            "② 干电池正极 → 干电池负极；开关两端不接电线",
                            "③ 灯泡两端直接用一根电线连在一起，不接干电池",
                            "④ 只把开关一端接到干电池正极，开关另一端悬空",
                        ],
                        "answer": "① 干电池正极 → 开关一端；开关另一端 → 灯泡座另一端",
                        "solution": "答案：<b>①</b>。把干电池正极连到开关一端，再把开关另一端连到灯泡座另一端，组成首尾相连的闭合回路。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 5 (Module 1: 灯泡亮了吗？ A-B) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 灯泡亮了吗？（A 鳄鱼夹导电实验 · B 归纳实验结论）",
        "sections": [
            {
                "code": "A",
                "title": "如图所示组装电路，用表格中的物体逐一连接部分 X 和 Y，记录灯泡是否发亮。[7.1.5]",
                "skill": "测试 6 种物体的导电性",
                "stimulus": _svg_circuit(lit=False, replace_switch_label="X — 待测物 — Y", caption="测试电路：将物体接在鳄鱼夹 X 和 Y 之间"),
                "questions": [
                    {
                        "id": "s2sc7-p5-A1",
                        "num": "1–6",
                        "type": "true_false_group",
                        "prompt": "判断把以下 6 种物体连接在 X 和 Y 之间时，灯泡会不会发亮：",
                        "labels": ["💡 会发亮", "🌑 不会发亮"],
                        "statements": [
                            {"text": "1. 📌 图钉（金属）", "answer": True},
                            {"text": "2. 🥢 火柴（木制）", "answer": False},
                            {"text": "3. 🪡 针（金属）", "answer": True},
                            {"text": "4. 🌿 树枝（木质）", "answer": False},
                            {"text": "5. 🧽 橡皮（橡胶）", "answer": False},
                            {"text": "6. 📎 回形针（金属）", "answer": True},
                        ],
                        "solution": "官方答案：1 图钉（会发亮）、2 火柴（不会发亮）、3 针（会发亮）、4 树枝（不会发亮）、5 橡皮（不会发亮）、6 回形针（会发亮）。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "根据 A 项的实验结果，完成以下句子。[7.1.6 TP5]",
                "skill": "归纳能导电与不能导电的物体",
                "questions": [
                    {
                        "id": "s2sc7-p5-B1",
                        "num": "1",
                        "type": "multi_select",
                        "prompt": "哪 3 种物体<b>不能让灯泡发亮</b>，因为这些物体无法让电流通过？（选出 3 项）",
                        "options": ["图钉", "火柴", "针", "树枝", "橡皮", "回形针"],
                        "answers": ["火柴", "树枝", "橡皮"],
                        "solution": "官方答案：<b>火柴、树枝和橡皮</b>不能让灯泡发亮，因为它们无法让电流通过。",
                    },
                    {
                        "id": "s2sc7-p5-B2a",
                        "num": "2(a)",
                        "type": "multi_select",
                        "prompt": "哪 3 种物体<b>能让灯泡发亮</b>？（选出 3 项）",
                        "options": ["图钉", "火柴", "针", "树枝", "橡皮", "回形针"],
                        "answers": ["图钉", "针", "回形针"],
                        "solution": "官方答案：<b>图钉、针和回形针</b>能让灯泡发亮。",
                    },
                    {
                        "id": "s2sc7-p5-B2b",
                        "num": "2(b)",
                        "type": "text",
                        "prompt": "完成句子：图钉、针和回形针能让灯泡发亮，因为这些物体能让 ________ 通过。",
                        "answers": ["电流", "电"],
                        "solution": "官方答案：<b>电流</b>（因为这些物体能让电流通过）。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 6 (Module 1: 灯泡亮了吗？ C-E) =====================
    {
        "page": 6,
        "module": "m1",
        "title": "第 6 页 · 灯泡亮了吗？（C 电导体与绝缘体 · D 填空 · E 蜂鸣器实验）",
        "sections": [
            {
                "code": "C",
                "title": "观察下图，辨别“电导体”与“电的绝缘体”。[7.1.6 TP5]",
                "skill": "区分常见物品（含液体与铅笔芯）的导电性",
                "questions": [
                    {
                        "id": "s2sc7-p6-C1",
                        "num": "1–6",
                        "type": "true_false_group",
                        "prompt": "判断以下 6 种物体是「电导体」还是「电的绝缘体」：",
                        "labels": ["⚡ 电导体", "🛡️ 电的绝缘体"],
                        "statements": [
                            {"text": "1. 🍶 醋", "answer": True},
                            {"text": "2. 🥛 玻璃杯", "answer": False},
                            {"text": "3. 🍊 橙汁", "answer": True},
                            {"text": "4. 🥢 木筷", "answer": False},
                            {"text": "5. ✏️ 铅笔芯（石墨）", "answer": True},
                            {"text": "6. 📄 纸", "answer": False},
                        ],
                        "solution": "官方答案：电导体 → <b>1 醋、3 橙汁、5 铅笔芯</b>；电的绝缘体 → <b>2 玻璃杯、4 木筷、6 纸</b>。",
                    },
                ],
            },
            {
                "code": "D",
                "title": "看图填一填。[7.1.6 TP5]",
                "skill": "电导体与电的绝缘体定义",
                "questions": [
                    {
                        "id": "s2sc7-p6-D1",
                        "num": "1–2",
                        "type": "multi_text",
                        "prompt": "根据电路图完成以下定义：",
                        "fields": [
                            {"label": "1. 能够使电路中的灯泡发亮的物体叫做", "answers": ["电导体", "导体"]},
                            {"label": "2. 不能够使电路中的灯泡发亮的物体叫做", "answers": ["电的绝缘体", "绝缘体"]},
                        ],
                        "solution": "官方答案：1. <b>电导体</b>；2. <b>电的绝缘体</b>。",
                    },
                ],
            },
            {
                "code": "E",
                "title": "如图所示组装以下电路。进行实验，圈出正确的答案。[TP6]",
                "skill": "以蜂鸣器检验完整电路",
                "questions": [
                    {
                        "id": "s2sc7-p6-E1",
                        "num": "1",
                        "type": "inline_choice",
                        "prompt": f"观察蜂鸣器电路，选出正确的词语完成句子：{_svg_circuit(lit=True, switch_closed=True, load_type='buzzer', caption='干电池 + 开关 + 蜂鸣器电路')}",
                        "segments": [
                            "当我们将开关按下，蜂鸣器就会（",
                            {"options": ["响", "发光"], "answer": "响"},
                            "）。这证明电流（",
                            {"options": ["能", "不能"], "answer": "能"},
                            "）顺利通过各个元件，形成一个（",
                            {"options": ["完整", "不完整"], "answer": "完整"},
                            "）的电路。",
                        ],
                        "solution": "官方答案：<b>响、能、完整</b>。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 7 (Module 1: 全能备考区 A 1-4) =====================
    {
        "page": 7,
        "module": "m1",
        "title": "第 7 页 · 全能备考区（A 选择题 1–4）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。",
                "skill": "电路元件、电导体与迷你风扇综合测试",
                "questions": [
                    {
                        "id": "s2sc7-p7-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": f"图 1 显示一个电路设置（电池匣里是空的）。根据图 1，要形成一个完整的电路，还需要加上哪一种电路元件？{_svg_circuit(lit=False, has_battery=False, switch_closed=True, caption='图 1：空电池匣 + 灯泡 + 开关 + 电线')}",
                        "options": ["A 电线", "B 开关", "C 干电池", "D 灯泡"],
                        "answer": "C 干电池",
                        "solution": "答案：<b>C 干电池</b>。图中已有电线、灯泡和开关，但干电池匣里缺少提供电流的干电池。",
                    },
                    {
                        "id": "s2sc7-p7-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "图 2 显示一个电路元件（💡 装在灯泡座上的灯泡）。这个元件在电路中的主要功能是什么？",
                        "options": ["A 提供电流", "B 传送电流", "C 接通电流", "D 确定电路是否完整"],
                        "answer": "D 确定电路是否完整",
                        "solution": "答案：<b>D 确定电路是否完整</b>（电路完整时灯泡会发亮）。",
                    },
                    {
                        "id": "s2sc7-p7-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": f"图 3 显示一个电器（电水壶）。哪个部分是“电导体”？{_svg_kettle()}",
                        "options": ["A P", "B Q", "C Q 和 R", "D R"],
                        "answer": "D R",
                        "solution": "答案：<b>D R</b>。R 是插头的金属脚，属于电导体；P（塑料把手）和 Q（电线橡胶外皮）都是电的绝缘体，用以保护使用者不触电。",
                    },
                    {
                        "id": "s2sc7-p7-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": f"图 4 显示一个电路设置（干电池、闭合开关和迷你风扇）。电路中迷你风扇的转动说明了什么？{_svg_circuit(lit=True, switch_closed=True, load_type='fan', caption='图 4：迷你风扇电路')}",
                        "options": [
                            "A 迷你风扇能提供电流",
                            "B 电流能通过所有元件",
                            "C 电流已中断",
                            "D 干电池能接通电流",
                        ],
                        "answer": "B 电流能通过所有元件",
                        "solution": "答案：<b>B 电流能通过所有元件</b>（形成完整电路，使迷你风扇转动）。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 8 (Module 1: 全能备考区 B 1a-c) =====================
    {
        "page": 8,
        "module": "m1",
        "title": "第 8 页 · 全能备考区（B 电导体与绝缘体分类作答题）",
        "sections": [
            {
                "code": "B",
                "title": "回答问题。",
                "skill": "概念配对、举例分类与替代元件推理",
                "questions": [
                    {
                        "id": "s2sc7-p8-B1a",
                        "num": "1(a)",
                        "type": "choice",
                        "prompt": "下面是一种物体的资料：<b>「不能让电流通过的物体。」</b><br>选择正确的名称和这段资料连线：",
                        "options": ["(i) 电路元件", "(ii) 电的绝缘体", "(iii) 电导体"],
                        "answer": "(ii) 电的绝缘体",
                        "solution": "官方答案：<b>(ii) 电的绝缘体</b>。",
                    },
                    {
                        "id": "s2sc7-p8-B1b",
                        "num": "1(b)",
                        "type": "multi_text",
                        "prompt": (
                            "图 1 显示物体的特征与列举的物体：<br>"
                            "• <b>能导电：</b>回形针、(i) ________<br>"
                            "• <b>不能导电：</b>木材、(ii) ________<br>"
                            "各写出一个合理的例子完成图 1："
                        ),
                        "fields": [
                            {
                                "label": "(i) 能导电（电导体例子）",
                                "answers": ["铁钉", "硬币", "铁片", "图钉", "针", "刀片", "铅笔芯", "铜线", "钢尺", "铁钥匙", "盐水", "金戒指", "铁丝"],
                                "accept_keywords": [["铁", "铜", "铝", "钢", "金", "银", "钉", "针", "币", "刀", "铅笔芯", "盐水", "醋", "橙汁", "金属", "钥匙"]],
                            },
                            {
                                "label": "(ii) 不能导电（电的绝缘体例子）",
                                "answers": ["塑料瓶", "橡皮", "塑料尺", "塑料吸管", "玻璃", "玻璃杯", "纸", "布", "毛巾", "手帕", "木尺", "橡皮筋", "棉花棒", "火柴"],
                                "accept_keywords": [["塑", "橡", "玻", "纸", "布", "木", "棉", "线", "皮", "树", "火柴", "牙签", "手帕", "瓶"]],
                            },
                        ],
                        "solution": "官方参考答案：(i) <b>铁钉</b>（或任何电导体如硬币、铁片、铅笔芯等）；(ii) <b>塑料瓶</b>（或任何绝缘体如橡皮、玻璃、纸等）。",
                    },
                    {
                        "id": "s2sc7-p8-B1c",
                        "num": "1(c)",
                        "type": "text",
                        "prompt": "美玲想要测试一个电路是否完整，但是她找不到灯泡。美玲可以怎样做？",
                        "answers": [
                            "用蜂鸣器或马达来取代灯泡",
                            "用蜂鸣器或马达来取代灯泡。",
                            "用蜂鸣器取代灯泡",
                            "用马达取代灯泡",
                            "用迷你风扇取代灯泡",
                            "用蜂鸣器代替灯泡",
                        ],
                        "accept_keywords": [["蜂鸣器", "马达", "风扇", "电铃"]],
                        "hint": "提示：除了灯泡，还有什么元件通电后会发出声音或转动？",
                        "solution": "官方答案：<b>用蜂鸣器或马达来取代灯泡。</b>（或任何合理的答案，如迷你风扇）",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 9 (Module 2: 第 7 课 A-B) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 第 7 课练习（A 标示电路元件 · B 干电池匣与灯泡座）",
        "sections": [
            {
                "code": "A",
                "title": "写出电路元件的名称。[确认电路中的元件]",
                "skill": "识别电路图中的 X、Y、Z 元件",
                "questions": [
                    {
                        "id": "s2sc7-p9-A1",
                        "num": "X–Z",
                        "type": "multi_text",
                        "prompt": f"观察电路图，写出元件 X、Y 和 Z 的名称：{_svg_circuit(lit=True, switch_closed=True, labels={'top': 'X', 'left': 'Y', 'right': 'Z'})}",
                        "fields": [
                            {"label": "X（上方电源）", "answers": ["干电池", "电池"]},
                            {"label": "Y（左下方发光元件）", "answers": ["灯泡"]},
                            {"label": "Z（右下方控电元件）", "answers": ["开关"]},
                        ],
                        "solution": "官方答案：X = <b>干电池</b>，Y = <b>灯泡</b>，Z = <b>开关</b>。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "写出以下物体的名称。[确认电路中的元件]",
                "skill": "识别干电池匣与灯泡座",
                "questions": [
                    {
                        "id": "s2sc7-p9-B1",
                        "num": "1–2",
                        "type": "multi_text",
                        "prompt": "观察课本图示，写出箭头所指安装座 K 和 L 的名称：",
                        "fields": [
                            {"label": "1. K（用来装入干电池的盒子）", "answers": ["干电池匣", "电池匣", "干电池盒", "电池盒"]},
                            {"label": "2. L（用来旋入并固定灯泡的底座）", "answers": ["灯泡座", "灯座"]},
                        ],
                        "solution": "官方答案：1. K = <b>干电池匣</b>；2. L = <b>灯泡座</b>。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 10 (Module 2: 第 7 课 C-D) =====================
    {
        "page": 10,
        "module": "m2",
        "title": "第 10 页 · 第 7 课练习（C 辨别完整电路 · D 元件功能连线）",
        "sections": [
            {
                "code": "C",
                "title": "哪项是完整的电路？画“✓”。[装置一个完整的电路]",
                "skill": "区分闭合完整电路与断开电路",
                "questions": [
                    {
                        "id": "s2sc7-p10-C1",
                        "num": "1",
                        "type": "choice",
                        "prompt": (
                            "比较左右两个电路，哪项是<b>完整的电路</b>？"
                            '<div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:8px;">'
                            f'{_svg_circuit(lit=True, switch_closed=True, caption="左图：开关闭合，灯泡发亮")}'
                            f'{_svg_circuit(lit=False, switch_closed=False, two_batteries=True, caption="右图：开关拉起，灯泡不亮")}'
                            "</div>"
                        ),
                        "options": ["左图（开关闭合，灯泡发亮）", "右图（开关拉起，灯泡不亮）"],
                        "answer": "左图（开关闭合，灯泡发亮）",
                        "solution": "官方答案：<b>左图</b>。左图开关闭合形成完整回路，电流流通使灯泡发亮。",
                    },
                ],
            },
            {
                "code": "D",
                "title": "根据各元件的功能，画线连一连。[完整电路中元件的功能]",
                "skill": "配对电路元件与其功能",
                "questions": [
                    {
                        "id": "s2sc7-p10-D1",
                        "num": "1–3",
                        "type": "matching",
                        "prompt": "把左边的电路元件与右边对应的功能连起来：",
                        "left": ["1. 🔘 开关", "2. 💡 灯泡", "3. 🔋 干电池"],
                        "right": ["发出光亮", "提供电流", "接通或截断电路"],
                        "answers": [2, 0, 1],
                        "solution": "1 开关 → 接通或截断电路；2 灯泡 → 发出光亮；3 干电池 → 提供电流。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 11 (Module 2: 第 7 课 E) =====================
    {
        "page": 11,
        "module": "m2",
        "title": "第 11 页 · 第 7 课练习（E 判断 5 个电路的灯泡会不会发亮）",
        "sections": [
            {
                "code": "E",
                "title": "把以下电路中会发亮的灯泡画“✓”，不会发亮的画“✗”。[灯泡在电路中不能发亮的原因]",
                "skill": "诊断 5 种电路状态",
                "stimulus": (
                    '<div style="display:grid;grid-template-columns:repeat(2,1fr);gap:8px;">'
                    f'{_svg_circuit(lit=False, switch_closed=True, caption="电路 1：1 节电池 + 闭合开关 + 完整电线")}'
                    f'{_svg_circuit(lit=False, switch_closed=True, two_batteries=True, battery_reversed=True, caption="电路 2：两节干电池正极对正极 (+ 对 +)")}'
                    f'{_svg_circuit(lit=False, switch_closed=False, two_batteries=True, broken_wire=True, caption="电路 3：开关未按下且下方电线断裂")}'
                    f'{_svg_circuit(lit=False, switch_closed=True, broken_filament=True, caption="电路 4：放大图显示灯泡灯丝断裂")}'
                    f'{_svg_circuit(lit=False, switch_closed=True, missing_wire_right=True, caption="电路 5：灯泡座右侧电线没有接上")}'
                    "</div>"
                ),
                "questions": [
                    {
                        "id": "s2sc7-p11-E1",
                        "num": "1–5",
                        "type": "true_false_group",
                        "prompt": "逐一判断电路 1 至 5 中的灯泡会不会发亮：",
                        "labels": ["✓ 会发亮", "✗ 不会发亮"],
                        "statements": [
                            {"text": "电路 1：所有元件正确连接，开关已按下", "answer": True},
                            {"text": "电路 2：两节干电池正极相对（+ 对 +）装置错误", "answer": False},
                            {"text": "电路 3：开关没按下且下方电线断裂", "answer": False},
                            {"text": "电路 4：灯泡内部灯丝已断裂", "answer": False},
                            {"text": "电路 5：电线没有完整连接在灯泡座上", "answer": False},
                        ],
                        "solution": "官方答案：<b>1. ✓；2. ✗；3. ✗；4. ✗；5. ✗</b>。只有电路 1 是完整且无故障的电路。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 12 (Module 2: 第 7 课 F 1-4) =====================
    {
        "page": 12,
        "module": "m2",
        "title": "第 12 页 · 第 7 课练习（F 写出电路 Q 灯泡不会发亮的原因）",
        "sections": [
            {
                "code": "F",
                "title": "对比正常的电路 P，写出电路 Q 中的灯泡不会发亮的原因。[灯泡在电路中不能发亮的原因]",
                "skill": "对照 P 与 Q 写出具体电路故障",
                "questions": [
                    {
                        "id": "s2sc7-p12-F1",
                        "num": "1",
                        "type": "text",
                        "prompt": f"图 1 中电路 Q 的开关向上拉起，灯泡不亮：{_svg_circuit(lit=False, switch_closed=False, two_batteries=True, caption='图 1 电路 Q')}<br>原因：开关 ________ 按下。",
                        "answers": ["没有", "没", "没有被", "未"],
                        "solution": "官方答案：<b>没有</b>（开关没有按下）。",
                    },
                    {
                        "id": "s2sc7-p12-F2",
                        "num": "2",
                        "type": "text",
                        "prompt": f"图 2 中电路 Q 两节干电池正极相对（+ 对 +），灯泡不亮：{_svg_circuit(lit=False, switch_closed=True, two_batteries=True, battery_reversed=True, caption='图 2 电路 Q')}<br>原因：干电池装置 ________。",
                        "answers": ["错误", "不正确", "反了"],
                        "solution": "官方答案：<b>错误</b>（干电池装置错误）。",
                    },
                    {
                        "id": "s2sc7-p12-F3",
                        "num": "3",
                        "type": "text",
                        "prompt": f"图 3 中电路 Q 的灯泡座右侧电线脱开未接，灯泡不亮：{_svg_circuit(lit=False, switch_closed=True, two_batteries=True, missing_wire_right=True, caption='图 3 电路 Q')}<br>原因：电线 ________ 完整连接。",
                        "answers": ["没有", "没", "未"],
                        "solution": "官方答案：<b>没有</b>（电线没有完整连接）。",
                    },
                    {
                        "id": "s2sc7-p12-F4",
                        "num": "4",
                        "type": "text",
                        "prompt": f"图 4 中电路 Q 放大图显示灯泡里面的细丝断了，灯泡不亮：{_svg_circuit(lit=False, switch_closed=True, broken_filament=True, caption='图 4 电路 Q')}<br>原因：________ 断裂。",
                        "answers": ["灯丝", "灯泡的灯丝"],
                        "solution": "官方答案：<b>灯丝</b>（灯丝断裂）。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 13 (Module 2: 第 7 课 G1) =====================
    {
        "page": 13,
        "module": "m2",
        "title": "第 13 页 · 第 7 课练习（G1 代替开关的导电实验）",
        "sections": [
            {
                "code": "G",
                "title": "根据实验，回答问题。[概括能让灯泡发亮的物体]",
                "skill": "用不同物体代替开关测试灯泡是否发亮",
                "stimulus": "一组学生进行一项实验，他们将 6 种不同的物体（a 塑料吸管、b 刀片、c 回形针、d 木尺、e 绒线、f 铁钉）代替开关连接在电路里，然后观察灯泡是否发亮。",
                "questions": [
                    {
                        "id": "s2sc7-p13-G1",
                        "num": "1",
                        "type": "multi_select",
                        "prompt": "哪些电路中的灯泡会发亮？画“✓”（选出所有正确的物体）：",
                        "options": [
                            "(a) 🥤 塑料吸管",
                            "(b) 🪒 刀片",
                            "(c) 📎 回形针",
                            "(d) 📏 木尺",
                            "(e) 🧶 绒线",
                            "(f) 🔩 铁钉",
                        ],
                        "answers": ["(b) 🪒 刀片", "(c) 📎 回形针", "(f) 🔩 铁钉"],
                        "solution": "官方答案：<b>b 刀片、c 回形针、f 铁钉</b>。这三个都是金属制成的电导体，能让电流通过。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 14 (Module 2: 第 7 课 G2-G4) =====================
    {
        "page": 14,
        "module": "m2",
        "title": "第 14 页 · 第 7 课练习（G2–G4 记录表、树状图分类与结论）",
        "sections": [
            {
                "code": "G",
                "title": "继续根据第 13 页的实验结果，完成第 2 至 4 题。",
                "skill": "整理实验数据、树状图分类与科学结论",
                "questions": [
                    {
                        "id": "s2sc7-p14-G2",
                        "num": "2",
                        "type": "true_false_group",
                        "prompt": "根据第 1 题的答案，完成观察结果表（选择「灯泡会发亮」或「灯泡不会发亮」）：",
                        "labels": ["💡 灯泡会发亮", "🌑 灯泡不会发亮"],
                        "statements": [
                            {"text": "塑料吸管", "answer": False},
                            {"text": "刀片", "answer": True},
                            {"text": "回形针", "answer": True},
                            {"text": "木尺", "answer": False},
                            {"text": "绒线", "answer": False},
                            {"text": "铁钉", "answer": True},
                        ],
                        "solution": "灯泡会发亮：<b>刀片、回形针、铁钉</b>；灯泡不会发亮：<b>塑料吸管、木尺、绒线</b>。",
                    },
                    {
                        "id": "s2sc7-p14-G3",
                        "num": "3",
                        "type": "classify",
                        "prompt": "[i-THINK] 根据第 2 题的答案，把 6 种物体归类完成树状图：",
                        "items": ["塑料吸管", "刀片", "回形针", "木尺", "绒线", "铁钉"],
                        "groups": [
                            {"id": "lit", "label": "(a) 能使灯泡发亮的物体", "answers": ["刀片", "回形针", "铁钉"]},
                            {"id": "unlit", "label": "(b) 不能使灯泡发亮的物体", "answers": ["塑料吸管", "木尺", "绒线"]},
                        ],
                        "solution": "(a) 能使灯泡发亮的物体：<b>刀片、回形针、铁钉</b>；(b) 不能使灯泡发亮的物体：<b>塑料吸管、木尺、绒线</b>。",
                    },
                    {
                        "id": "s2sc7-p14-G4",
                        "num": "4",
                        "type": "multi_text",
                        "prompt": "根据实验，填写正确的答案：",
                        "fields": [
                            {"label": "(a) ____ 能让电流通过，使灯泡发亮。", "answers": ["电导体", "导体"]},
                            {"label": "(b) ____ 不能让电流通过，灯泡不会发亮。", "answers": ["电的绝缘体", "绝缘体"]},
                        ],
                        "solution": "官方答案：(a) <b>电导体</b>；(b) <b>电的绝缘体</b>。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 15 (Module 2: 第 7 课 H) =====================
    {
        "page": 15,
        "module": "m2",
        "title": "第 15 页 · 第 7 课练习（H 12 种物品导体与绝缘体圆圈图分类）",
        "sections": [
            {
                "code": "H",
                "title": "将物体归类为电导体和电的绝缘体，完成圆圈图。[i-THINK · 电导体和电的绝缘体]",
                "skill": "12 种常见物体导电性大分类",
                "questions": [
                    {
                        "id": "s2sc7-p15-H1",
                        "num": "G–T",
                        "type": "classify",
                        "prompt": "把以下 12 种物体（G 至 T）分别拖放到「电导体」或「电的绝缘体」分类框中：",
                        "items": [
                            "G 铁丝", "H 盐水", "J 皮带", "K 瓶子",
                            "L 牙签", "M 菜刀", "N 大头针", "P 绒布",
                            "Q 手帕", "R 铁片", "S 塑料吸管", "T 钢尺",
                        ],
                        "groups": [
                            {
                                "id": "cond",
                                "label": "⚡ 电导体",
                                "answers": ["G 铁丝", "H 盐水", "M 菜刀", "N 大头针", "R 铁片", "T 钢尺"],
                            },
                            {
                                "id": "insu",
                                "label": "🛡️ 电的绝缘体",
                                "answers": ["J 皮带", "K 瓶子", "L 牙签", "P 绒布", "Q 手帕", "S 塑料吸管"],
                            },
                        ],
                        "solution": "官方答案：电导体 → <b>G 铁丝、H 盐水、M 菜刀、N 大头针、R 铁片、T 钢尺</b>；电的绝缘体 → <b>J 皮带、K 瓶子、L 牙签、P 绒布、Q 手帕、S 塑料吸管</b>。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 16 (Module 2: 第 7 课 I & J) =====================
    {
        "page": 16,
        "module": "m2",
        "title": "第 16 页 · 第 7 课练习（I 资料连线 · J 铁环过铜线蜂鸣器装置）",
        "sections": [
            {
                "code": "I",
                "title": "根据资料，画线连一连。[电导体和电的绝缘体]",
                "skill": "配对导体与绝缘体的定义",
                "questions": [
                    {
                        "id": "s2sc7-p16-I1",
                        "num": "1–2",
                        "type": "matching",
                        "prompt": "把左边的资料与右边正确的物体名称连起来：",
                        "left": [
                            "不能让电流通过，不能使灯泡发亮的物体",
                            "能让电流通过，能使灯泡发亮的物体",
                        ],
                        "right": ["电导体", "电的绝缘体"],
                        "answers": [1, 0],
                        "solution": "不能让电流通过 → <b>电的绝缘体</b>；能让电流通过 → <b>电导体</b>。",
                    },
                ],
            },
            {
                "code": "J",
                "title": "根据以下的活动，圈出正确的答案。[以灯泡以外的物件装置一个可操作的电路]",
                "skill": "理解铁环铜线蜂鸣器电路原理",
                "questions": [
                    {
                        "id": "s2sc7-p16-J1",
                        "num": "1",
                        "type": "inline_choice",
                        "prompt": (
                            f"一组学生将蜂鸣器安装在以下装置中，然后将铁环慢慢地通过铜线：{_svg_buzzer_wire_game()}"
                            "选出正确的词语完成说明："
                        ),
                        "segments": [
                            "他们发现，当铁环不小心触碰到铜线时，蜂鸣器就（",
                            {"options": ["会", "不会"], "answer": "会"},
                            "）发出声响。这是因为当铁环和铜线触碰时，电路就能被（",
                            {"options": ["切断", "接通"], "answer": "接通"},
                            "）而形成（",
                            {"options": ["完整", "不完整"], "answer": "完整"},
                            "）电路。电流（",
                            {"options": ["能", "不能"], "answer": "能"},
                            "）通过，所以蜂鸣器就（",
                            {"options": ["会", "不会"], "answer": "会"},
                            "）鸣响了。",
                        ],
                        "solution": "官方答案：<b>会、接通、完整、能、会</b>。铁环和铜线都是电导体，两者触碰时相当于闭合开关，接通完整电路。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 17 (Module 2: 第 7 课 K 1-2) =====================
    {
        "page": 17,
        "module": "m2",
        "title": "第 17 页 · 第 7 课练习（K 干电池反接分析与导体树状图）",
        "sections": [
            {
                "code": "K",
                "title": "回答以下问题。[灯泡在电路中不能发亮的原因 · 电导体和电的绝缘体]",
                "skill": "分析反接干电池与导体树状图",
                "questions": [
                    {
                        "id": "s2sc7-p17-K1a",
                        "num": "1(a)",
                        "type": "choice",
                        "prompt": f"下图显示棉芬所装置的电路（注意两节干电池的 + 和 − 极方向）：{_svg_circuit(lit=False, switch_closed=True, two_batteries=True, battery_reversed=True, caption='棉芬的电路：左电池(− +) 对 右电池(+ −)')}<br>电路中的灯泡会发亮吗？在正确的答案旁画“✓”。",
                        "options": ["会", "不会"],
                        "answer": "不会",
                        "solution": "官方答案：<b>不会</b>。",
                    },
                    {
                        "id": "s2sc7-p17-K1b",
                        "num": "1(b)",
                        "type": "text",
                        "prompt": "根据 1(a) 项的答案，写出原因。",
                        "answers": [
                            "干电池的装置错误",
                            "干电池装置错误",
                            "干电池的装置错误。",
                            "干电池装反了",
                            "干电池正负极装反了",
                        ],
                        "accept_keywords": [["干电池", "电池"], ["错", "反"]],
                        "hint": "提示：观察两节干电池的「+」号是不是顶在一起了？",
                        "solution": "官方答案：<b>干电池的装置错误</b>（两节干电池的正极相对）。",
                    },
                    {
                        "id": "s2sc7-p17-K2a",
                        "num": "2(a)",
                        "type": "classify",
                        "prompt": "[i-THINK] 将以下四种物体（P 塑料吸管、Q 铁钥匙、R 金戒指、S 塑料管）分类完成树状图：",
                        "items": ["P 塑料吸管", "Q 铁钥匙", "R 金戒指", "S 塑料管"],
                        "groups": [
                            {"id": "cond", "label": "电导体", "answers": ["Q 铁钥匙", "R 金戒指"]},
                            {"id": "insu", "label": "电的绝缘体", "answers": ["P 塑料吸管", "S 塑料管"]},
                        ],
                        "solution": "官方答案：电导体 → <b>Q（铁钥匙）、R（金戒指）</b>；电的绝缘体 → <b>P（塑料吸管）、S（塑料管）</b>。",
                    },
                    {
                        "id": "s2sc7-p17-K2b",
                        "num": "2(b)",
                        "type": "text",
                        "prompt": "什么是电导体？",
                        "answers": [
                            "能让电流通过的物体",
                            "能让电流通过的物体。",
                            "能够让电流通过的物体",
                            "能让电通过的物体",
                        ],
                        "accept_keywords": [["电流", "电"], ["通过"]],
                        "solution": "官方答案：<b>能让电流通过的物体</b>。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 18 (Module 3: 练习一 A-B) =====================
    {
        "page": 18,
        "module": "m3",
        "title": "第 18 页 · 练习一：完整电路（A 元件填空 · B 功用连线）",
        "sections": [
            {
                "code": "A",
                "title": "一个完整电路由哪些元件组成？填一填。[SP7.1.1 TP1]",
                "skill": "辨识完整电路元件",
                "questions": [
                    {
                        "id": "s2sc7-p18-A1",
                        "num": "1–3",
                        "type": "word_bank",
                        "prompt": f"根据电路图中的编号 1、2、3，从词库填入对应元件名称：{_svg_circuit(lit=True, switch_closed=False, labels={'left': '1', 'right': '2', 'top': '3'})}",
                        "bank": ["灯泡", "干电池", "开关"],
                        "items": [
                            {"before": "1（玻璃球发光元件）：", "after": "", "answer": "灯泡"},
                            {"before": "2（闸刀控电元件）：", "after": "", "answer": "开关"},
                            {"before": "3（圆柱电源元件）：", "after": "", "answer": "干电池"},
                        ],
                        "solution": "官方答案：1. <b>灯泡</b>；2. <b>开关</b>；3. <b>干电池</b>。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "以下的电路元件有什么功用呢？画线连一连。[SP7.1.2 TP2]",
                "skill": "电路元件功用配对",
                "questions": [
                    {
                        "id": "s2sc7-p18-B1",
                        "num": "1–3",
                        "type": "matching",
                        "prompt": "把左边的电路元件与右边的功用连起来：",
                        "left": ["1. 💡 灯泡", "2. 🔘 开关", "3. 🔋 干电池"],
                        "right": ["接通或截断电路", "提供电流", "发出亮光"],
                        "answers": [2, 0, 1],
                        "solution": "1 灯泡 → 发出亮光；2 开关 → 接通或截断电路；3 干电池 → 提供电流。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 19 (Module 3: 练习一 C-D) =====================
    {
        "page": 19,
        "module": "m3",
        "title": "第 19 页 · 练习一：完整电路（C 绘制完整电路 · D 圈出正确答案）",
        "sections": [
            {
                "code": "C",
                "title": "利用干电池、灯泡、电线和开关来装置一个完整的电路。[SP7.1.3 TP3]",
                "skill": "辨识正确绘制的完整电路图",
                "questions": [
                    {
                        "id": "s2sc7-p19-C1",
                        "num": "1",
                        "type": "choice",
                        "prompt": (
                            "选出正确展示「干电池、灯泡、闭合开关和电线组成完整电路且灯泡发亮」的电路图："
                            '<div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:8px;">'
                            f'{_svg_circuit(lit=True, switch_closed=True, caption="图 ①：完整闭合电路，灯泡发亮")}'
                            f'{_svg_circuit(lit=False, switch_closed=False, caption="图 ②：开关打开，电路中断")}'
                            f'{_svg_circuit(lit=False, has_battery=False, switch_closed=True, caption="图 ③：没有干电池")}'
                            "</div>"
                        ),
                        "options": [
                            "图 ①（干电池、灯泡、闭合开关与电线首尾相连，灯泡发亮）",
                            "图 ②（开关拉起未闭合，灯泡不亮）",
                            "图 ③（电池匣为空，没有电源）",
                        ],
                        "answer": "图 ①（干电池、灯泡、闭合开关与电线首尾相连，灯泡发亮）",
                        "solution": "答案：<b>图 ①</b>。完整的电路需要干电池、电线、闭合开关与灯泡构成封闭回路，电流流通使灯泡发亮。",
                    },
                ],
            },
            {
                "code": "D",
                "title": "圈出正确的答案。[SP7.1.4 TP4]",
                "skill": "电路规律判断",
                "questions": [
                    {
                        "id": "s2sc7-p19-D1",
                        "num": "1",
                        "type": "inline_choice",
                        "prompt": "选出正确的答案完成句子：",
                        "segments": [
                            "当开关没被按下时，灯泡 ",
                            {"options": ["会发亮", "不会发亮"], "answer": "不会发亮"},
                            "。",
                        ],
                        "solution": "官方答案：<b>不会发亮</b>。",
                    },
                    {
                        "id": "s2sc7-p19-D2",
                        "num": "2",
                        "type": "inline_choice",
                        "prompt": "选出正确的答案完成句子：",
                        "segments": [
                            "一个完整的电路 ",
                            {"options": ["能", "不能"], "answer": "能"},
                            " 使电流流通。",
                        ],
                        "solution": "官方答案：<b>能</b>。",
                    },
                    {
                        "id": "s2sc7-p19-D3",
                        "num": "3",
                        "type": "inline_choice",
                        "prompt": "选出正确的答案完成句子：",
                        "segments": [
                            "电线能够 ",
                            {"options": ["接通", "中断"], "answer": "接通"},
                            " 完整电路里的每一个元件。",
                        ],
                        "solution": "官方答案：<b>接通</b>。",
                    },
                    {
                        "id": "s2sc7-p19-D4",
                        "num": "4",
                        "type": "inline_choice",
                        "prompt": "选出正确的答案完成句子：",
                        "segments": [
                            "如果电路中没有干电池，灯泡 ",
                            {"options": ["会发亮", "不会发亮"], "answer": "不会发亮"},
                            "。",
                        ],
                        "solution": "官方答案：<b>不会发亮</b>。",
                    },
                    {
                        "id": "s2sc7-p19-D5",
                        "num": "5",
                        "type": "inline_choice",
                        "prompt": "选出正确的答案完成句子：",
                        "segments": [
                            "在电路中利用两个干电池，灯泡的亮度将会 ",
                            {"options": ["更明亮", "更暗淡"], "answer": "更明亮"},
                            "。",
                        ],
                        "solution": "官方答案：<b>更明亮</b>（两个串联干电池提供更强的电流）。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 20 (Module 3: 练习二 A) =====================
    {
        "page": 20,
        "module": "m3",
        "title": "第 20 页 · 练习二：灯泡亮了吗？（A 替代开关实验与定义）",
        "sections": [
            {
                "code": "A",
                "title": "用以下物体代替完整电路里的开关，观察并记录灯泡是否发亮。然后回答问题。[SP7.1.5 · SP7.1.6 · TP5]",
                "skill": "记录 6 种物体的导电结果并辨别定义",
                "questions": [
                    {
                        "id": "s2sc7-p20-A1",
                        "num": "观察表",
                        "type": "true_false_group",
                        "prompt": "记录把以下 6 种物体代替开关接入电路后，灯泡会发亮还是不会发亮：",
                        "labels": ["💡 会发亮", "🌑 不会发亮"],
                        "statements": [
                            {"text": "🔩 铁钉（示例已标 ✓）", "answer": True},
                            {"text": "🥤 吸管", "answer": False},
                            {"text": "📎 回形针", "answer": True},
                            {"text": "📄 纸张", "answer": False},
                            {"text": "🧽 橡皮", "answer": False},
                            {"text": "🪙 硬币（20 仙）", "answer": True},
                        ],
                        "solution": "官方答案：会发亮 → <b>铁钉、回形针、硬币</b>；不会发亮 → <b>吸管、纸张、橡皮</b>。",
                    },
                    {
                        "id": "s2sc7-p20-A2",
                        "num": "1",
                        "type": "choice",
                        "prompt": "在电路中<b>能够</b>使灯泡发亮的物体被称为：",
                        "options": ["电导体", "电的绝缘体"],
                        "answer": "电导体",
                        "solution": "官方答案：<b>电导体</b>。",
                    },
                    {
                        "id": "s2sc7-p20-A3",
                        "num": "2",
                        "type": "choice",
                        "prompt": "在电路中<b>不能够</b>使灯泡发亮的物体被称为：",
                        "options": ["电导体", "电的绝缘体"],
                        "answer": "电的绝缘体",
                        "solution": "官方答案：<b>电的绝缘体</b>。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 21 (Module 3: 练习二 B 迷你电风扇) =====================
    {
        "page": 21,
        "module": "m3",
        "title": "第 21 页 · 练习二：制作迷你电风扇（SP7.1.7 TP6）",
        "sections": [
            {
                "code": "B",
                "title": "搜集材料动手制作迷你电风扇，然后回答以下问题。[SP7.1.7 TP6]",
                "skill": "迷你电风扇电路与导电体测试",
                "stimulus": (
                    "<b>装置说明：</b>迷你电风扇已安装好扇叶、马达、底座、<b>空的干电池匣（尚未装入干电池）</b>和两根鳄鱼夹电线 X、Y。"
                    f"{_svg_circuit(lit=False, has_battery=False, load_type='fan', replace_switch_label='X — Y', caption='第 1 题图示：电池匣尚未装入干电池')}"
                ),
                "questions": [
                    {
                        "id": "s2sc7-p21-B1",
                        "num": "1",
                        "type": "inline_choice",
                        "prompt": "观察上图（干电池匣内还没有装入干电池）：如果把 X 和 Y 直接连接，风扇会转动吗？为什么？",
                        "segments": [
                            "风扇",
                            {"options": ["会", "不会"], "answer": "不会"},
                            "转动，因为这是一个 [",
                            {"options": ["完整", "不完整"], "answer": "不完整"},
                            "] 的电路。",
                        ],
                        "solution": "官方答案：<b>不会，不完整。</b>因为干电池匣里还没有装入干电池（缺乏电源），所以是不完整的电路，风扇不会转动。",
                    },
                    {
                        "id": "s2sc7-p21-B2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "伟明在迷你风扇装入干电池，然后在 X 和 Y 之间装置以下物体。哪个物体会使风扇转动？",
                        "options": ["📎 订书钉（金属）", "🎗️ 橡皮筋（橡胶）"],
                        "answer": "📎 订书钉（金属）",
                        "solution": "官方答案：<b>订书钉</b>。订书钉是金属电导体，能让电流通过。",
                    },
                    {
                        "id": "s2sc7-p21-B3",
                        "num": "3",
                        "type": "inline_choice",
                        "prompt": "选出正确的答案完成句子：",
                        "segments": [
                            "订书钉是 [",
                            {"options": ["电导体", "电的绝缘体"], "answer": "电导体"},
                            "]，橡皮筋是 [",
                            {"options": ["电导体", "电的绝缘体"], "answer": "电的绝缘体"},
                            "]。",
                        ],
                        "solution": "官方答案：订书钉是<b>电导体</b>；橡皮筋是<b>电的绝缘体</b>。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 22 (Module 4: 评估 7 A 1-6) =====================
    {
        "page": 22,
        "module": "m4",
        "title": "第 22 页 · 评估 7（A 选择题 1–6）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。（第 1–6 题）",
                "skill": "单元测试：完整电路与元件功用",
                "questions": [
                    {
                        "id": "s2sc7-p22-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "完整电路须有哪些电路元件？",
                        "options": [
                            "A 开关、电线和灯泡",
                            "B 电线、灯泡和灯泡座",
                            "C 灯泡、干电池和电线",
                            "D 干电池、灯泡和开关",
                        ],
                        "answer": "C 灯泡、干电池和电线",
                        "solution": "答案：<b>C 灯泡、干电池和电线</b>（A、B 缺少电源干电池；D 缺少连接用的电线）。",
                    },
                    {
                        "id": "s2sc7-p22-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": (
                            "观察四个电路，哪个是<b>完整电路</b>？"
                            '<div style="display:grid;grid-template-columns:repeat(2,1fr);gap:6px;margin-top:8px;">'
                            f'{_svg_circuit(lit=False, switch_closed=False, caption="A：开关未按下")}'
                            f'{_svg_circuit(lit=False, switch_closed=True, two_batteries=True, broken_filament=True, caption="B：灯丝断裂")}'
                            f'{_svg_circuit(lit=False, switch_closed=True, missing_wire_battery=True, caption="C：电线未完整接妥")}'
                            f'{_svg_circuit(lit=True, switch_closed=True, caption="D：元件完整连接且开关按下")}'
                            "</div>"
                        ),
                        "options": ["A", "B", "C", "D"],
                        "answer": "D",
                        "solution": "答案：<b>D</b>。D 电路中各元件完好、电线完整连接且开关闭合。",
                    },
                    {
                        "id": "s2sc7-p22-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "电路中的开关有什么功用？",
                        "options": ["A 提供电流", "B 发出光亮", "C 连接电路元件", "D 接通或截断电路"],
                        "answer": "D 接通或截断电路",
                        "solution": "答案：<b>D 接通或截断电路</b>。",
                    },
                    {
                        "id": "s2sc7-p22-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "以下哪个是会发出光亮的电路元件？",
                        "options": ["A 💡 灯泡", "B 🔘 开关", "C 🔋 干电池", "D 〰️ 电线"],
                        "answer": "A 💡 灯泡",
                        "solution": "答案：<b>A 灯泡</b>。",
                    },
                    {
                        "id": "s2sc7-p22-A5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "哪项能提供电流？",
                        "options": ["A 开关", "B 灯泡", "C 干电池", "D 电导体"],
                        "answer": "C 干电池",
                        "solution": "答案：<b>C 干电池</b>。",
                    },
                    {
                        "id": "s2sc7-p22-A6",
                        "num": "6",
                        "type": "choice",
                        "prompt": f"下图显示一个电路（开关已按下、1 节干电池与灯泡都已正确装好，但灯泡不亮）。哪项可能是灯泡不会发亮的原因？{_svg_circuit(lit=False, switch_closed=True, caption='各元件已正确连接，开关已按下')}",
                        "options": [
                            "A 开关没被按下",
                            "B 干电池装置错误",
                            "C 干电池的电量耗尽",
                            "D 灯泡没被正确地装置在灯泡座上",
                        ],
                        "answer": "C 干电池的电量耗尽",
                        "solution": "答案：<b>C 干电池的电量耗尽</b>。从图可见开关已按下、仅 1 节电池装法正确、灯泡也已旋紧在灯泡座上，故最可能是电量耗尽。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 23 (Module 4: 评估 7 A 7-12) =====================
    {
        "page": 23,
        "module": "m4",
        "title": "第 23 页 · 评估 7（A 选择题 7–12）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。（第 7–12 题）",
                "skill": "单元测试：故障排查、蜂鸣器与电导体应用",
                "questions": [
                    {
                        "id": "s2sc7-p23-A7",
                        "num": "7",
                        "type": "choice",
                        "prompt": f"[KBAT 分析] 下图中的灯泡不会发亮（两节干电池正极相对）。应该怎样调整这个电路，以使灯泡发亮？{_svg_circuit(lit=False, switch_closed=True, two_batteries=True, battery_reversed=True, caption='两节干电池 + 对 + 装反')}",
                        "options": [
                            "A 拉上开关",
                            "B 更换新的干电池",
                            "C 增加多一个开关",
                            "D 重新装置干电池两极的方向",
                        ],
                        "answer": "D 重新装置干电池两极的方向",
                        "solution": "答案：<b>D 重新装置干电池两极的方向</b>。电路中的干电池装置错误（正极对正极），重新调整两极方向就能使灯泡发亮。",
                    },
                    {
                        "id": "s2sc7-p23-A8",
                        "num": "8",
                        "type": "choice",
                        "prompt": "下图显示一个完整电路。如果把开关拆下，哪个物体能代替开关让灯泡继续发亮？",
                        "options": ["A 📎 回形针", "B 📦 火柴盒", "C 🧴 塑料水瓶", "D 🍃 树叶"],
                        "answer": "A 📎 回形针",
                        "solution": "答案：<b>A 回形针</b>。回形针是电导体，能代替开关接通电路。",
                    },
                    {
                        "id": "s2sc7-p23-A9",
                        "num": "9",
                        "type": "choice",
                        "prompt": f"下图显示干电池、电线和蜂鸣器。当我们完整地连接电路后，会得到怎样的观察结果？{_svg_circuit(lit=True, switch_closed=True, two_batteries=True, load_type='buzzer')}",
                        "options": ["A 电线变色", "B 蜂鸣器发光", "C 电线变得更长", "D 蜂鸣器发出声音"],
                        "answer": "D 蜂鸣器发出声音",
                        "solution": "答案：<b>D 蜂鸣器发出声音</b>。",
                    },
                    {
                        "id": "s2sc7-p23-A10",
                        "num": "10",
                        "type": "choice",
                        "prompt": (
                            "[KBAT 分析 · i-THINK] 以下材料是根据能否让电流通过来分类的：<br>"
                            "• <b>P 组：</b>铁<br>• <b>Q 组：</b>玻璃<br>"
                            "哪些材料分别属于 P 和 Q？"
                        ),
                        "options": [
                            "A P：铜 ｜ Q：塑料",
                            "B P：银 ｜ Q：金",
                            "C P：塑料 ｜ Q：木材",
                            "D P：木材 ｜ Q：铜",
                        ],
                        "answer": "A P：铜 ｜ Q：塑料",
                        "solution": "答案：<b>A</b>。P 代表电导体（铁、铜），Q 代表电的绝缘体（玻璃、塑料）。",
                    },
                    {
                        "id": "s2sc7-p23-A11",
                        "num": "11",
                        "type": "choice",
                        "prompt": "什么是电导体？",
                        "options": [
                            "A 能提供电流的物体",
                            "B 能截断电路的物体",
                            "C 能让电流通过的物体",
                            "D 不能让电流通过的物体",
                        ],
                        "answer": "C 能让电流通过的物体",
                        "solution": "答案：<b>C 能让电流通过的物体</b>。",
                    },
                    {
                        "id": "s2sc7-p23-A12",
                        "num": "12",
                        "type": "choice",
                        "prompt": f"下图显示一把剪刀（握把为塑料，刀刃为铁）。根据塑料和铁的性质，哪项搭配是正确的？{_svg_scissors()}",
                        "options": [
                            "A 塑料：电导体 ｜ 铁：电导体",
                            "B 塑料：电的绝缘体 ｜ 铁：电导体",
                            "C 塑料：电导体 ｜ 铁：电的绝缘体",
                            "D 塑料：电的绝缘体 ｜ 铁：电的绝缘体",
                        ],
                        "answer": "B 塑料：电的绝缘体 ｜ 铁：电导体",
                        "solution": "答案：<b>B</b>。塑料不能导电（电的绝缘体），铁能导电（电导体）。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 24 (Module 4: 评估 7 B1) =====================
    {
        "page": 24,
        "module": "m4",
        "title": "第 24 页 · 评估 7（B1 不完整电路分析与补全）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下的问题。（第 1 题）",
                "skill": "识别元件 P、Q 及修补缺少电线的电路",
                "stimulus": (
                    "<b>1. 下图显示一个电路里的灯泡不会发亮：</b>"
                    f"{_svg_circuit(lit=False, switch_closed=True, missing_wire_right=True, labels={'top': '元件 Q（干电池）', 'right': '元件 P（开关）'}, caption='灯泡和元件 P 之间缺少一根电线')}"
                ),
                "questions": [
                    {
                        "id": "s2sc7-p24-B1a",
                        "num": "1(a)",
                        "type": "multi_text",
                        "prompt": "[i-THINK] 写出元件 P 和元件 Q 的名称：",
                        "fields": [
                            {"label": "元件 P（右边闸刀）", "answers": ["开关"]},
                            {"label": "元件 Q（底部电源）", "answers": ["干电池", "电池"]},
                        ],
                        "solution": "官方答案：元件 P = <b>开关</b>；元件 Q = <b>干电池</b>。",
                    },
                    {
                        "id": "s2sc7-p24-B1b",
                        "num": "1(b)",
                        "type": "inline_choice",
                        "prompt": "在正确的答案下画线：",
                        "segments": [
                            "灯泡不会发亮是因为电路（",
                            {"options": ["完整", "不完整"], "answer": "不完整"},
                            "），电流（",
                            {"options": ["能", "不能"], "answer": "不能"},
                            "）通过灯泡。",
                        ],
                        "solution": "官方答案：<b>不完整、不能</b>。",
                    },
                    {
                        "id": "s2sc7-p24-B1c",
                        "num": "1(c)",
                        "type": "choice",
                        "prompt": "元件 P（开关）的功能是什么？在正确的说明旁画“✓”。",
                        "options": ["连接电路中的元件。", "接通或截断电路。"],
                        "answer": "接通或截断电路。",
                        "solution": "官方答案：<b>接通或截断电路。</b>",
                    },
                    {
                        "id": "s2sc7-p24-B1d",
                        "num": "1(d)",
                        "type": "choice",
                        "prompt": "[KBAT 应用] 应该在上图中画出什么缺少的元件、连接在哪里，才能让灯泡发亮？",
                        "options": [
                            "用一根电线把灯泡座的空接线端连接到开关（元件 P）的空接线端",
                            "把干电池（元件 Q）拆下来换成橡皮",
                            "把开关（元件 P）拉起断开",
                            "多加一个不接电线的灯泡",
                        ],
                        "answer": "用一根电线把灯泡座的空接线端连接到开关（元件 P）的空接线端",
                        "solution": "官方答案：画上一根<b>电线</b>，把灯泡与开关（元件 P）连接起来，形成闭合完整电路。",
                    },
                ],
            },
        ],
    },

    # ===================== PAGE 25 (Module 4: 评估 7 B2) =====================
    {
        "page": 25,
        "module": "m4",
        "title": "第 25 页 · 评估 7（B2 鳄鱼夹测试电路综合题）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下的问题。（第 2 题）",
                "skill": "鳄鱼夹导电测试、替代导体与树状图分类",
                "stimulus": (
                    "<b>2. 下图显示使用元件 P、电线、灯泡和鳄鱼夹组成的电路。</b>鳄鱼夹分别衔接上<b>铁钉、木尺、橡皮和回形针</b>，并从中观察哪个物体能让灯泡发亮。"
                    f"{_svg_circuit(lit=True, two_batteries=True, replace_switch_label='鳄鱼夹—铁钉', labels={'top': '元件 P'})}"
                ),
                "questions": [
                    {
                        "id": "s2sc7-p25-B2a",
                        "num": "2(a)",
                        "type": "multi_text",
                        "prompt": "写出元件 P 的名称和功用：",
                        "fields": [
                            {"label": "(i) 名称", "answers": ["干电池", "电池"]},
                            {"label": "(ii) 功用：____ 电流", "answers": ["提供"]},
                        ],
                        "solution": "官方答案：(i) <b>干电池</b>；(ii) <b>提供</b>（提供电流）。",
                    },
                    {
                        "id": "s2sc7-p25-B2bi",
                        "num": "2(b)(i)",
                        "type": "text",
                        "prompt": "根据上图，写出一个观察结果。<br>当鳄鱼夹衔接上铁钉时，电路里的灯泡 ________。",
                        "answers": ["会发亮", "发亮", "亮了", "会发光", "发光"],
                        "solution": "官方答案：<b>会发亮</b>。",
                    },
                    {
                        "id": "s2sc7-p25-B2bii",
                        "num": "2(b)(ii)",
                        "type": "inline_choice",
                        "prompt": "哪种物体能代替电路中的铁钉？选出正确物体并完成原因：",
                        "segments": [
                            "能代替铁钉的物体是：",
                            {"options": ["刀片", "树枝"], "answer": "刀片"},
                            "。原因：",
                            {"options": ["刀片", "树枝"], "answer": "刀片"},
                            " 能让 ",
                            {"options": ["电流", "光线"], "answer": "电流"},
                            " 通过，使灯泡发亮。",
                        ],
                        "solution": "官方答案：<b>刀片</b>；原因：<b>刀片</b>能让<b>电流</b>通过，使灯泡发亮。",
                    },
                    {
                        "id": "s2sc7-p25-B2c",
                        "num": "2(c)",
                        "type": "classify",
                        "prompt": "[i-THINK] 根据导电能力，把铁钉、木尺、橡皮和回形针分类：",
                        "items": ["铁钉", "木尺", "橡皮", "回形针"],
                        "groups": [
                            {"id": "cond", "label": "电导体", "answers": ["铁钉", "回形针"]},
                            {"id": "insu", "label": "电的绝缘体", "answers": ["木尺", "橡皮"]},
                        ],
                        "solution": "官方答案：电导体 → <b>铁钉、回形针</b>；电的绝缘体 → <b>木尺、橡皮</b>。",
                    },
                ],
            },
        ],
    },
]


def verify():
    """Programmatic verification of S2 SC V3 T7 dataset structure and answer keys."""
    assert META["subject"] == "SC", f"Subject must be SC, got {META['subject']}"
    assert META["volume"] == "V3", f"Volume must be V3, got {META['volume']}"
    assert META["lab_type"] == "s2_sc_lab"
    assert len(PAGES) == 23, f"Expected 23 practice pages (p.3–25), got {len(PAGES)}"
    expected_pages = list(range(3, 26))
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

    # Spot-check critical verified answer-key invariants
    qmap = {q["id"]: q for p in PAGES for s in p["sections"] for q in s["questions"]}
    assert qmap["s2sc7-p4-C1"]["answers"] == ["电路 R", "电路 S"]
    assert qmap["s2sc7-p7-A1"]["answer"] == "C 干电池"
    assert qmap["s2sc7-p7-A3"]["answer"] == "D R"
    assert qmap["s2sc7-p13-G1"]["answers"] == ["(b) 🪒 刀片", "(c) 📎 回形针", "(f) 🔩 铁钉"]
    assert qmap["s2sc7-p21-B1"]["segments"][1]["answer"] == "不会"
    assert qmap["s2sc7-p22-A1"]["answer"] == "C 灯泡、干电池和电线"
    assert qmap["s2sc7-p22-A6"]["answer"] == "C 干电池的电量耗尽"
    assert qmap["s2sc7-p23-A7"]["answer"] == "D 重新装置干电池两极的方向"
    assert qmap["s2sc7-p23-A12"]["answer"] == "B 塑料：电的绝缘体 ｜ 铁：电导体"
    return total_q


if __name__ == "__main__":
    n = verify()
    print(f"[OK] data_s2_sc_v3_t7 verified: {len(PAGES)} pages, {n} questions.")
