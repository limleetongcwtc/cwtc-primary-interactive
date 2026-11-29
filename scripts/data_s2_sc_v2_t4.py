# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 SC V2 Topic 4: 单元 4 动物 (All 25 Workbook Pages)."""


def _svg_lifecycle_4(title, top_lbl, right_lbl, bottom_lbl, left_lbl, accent="#2563eb"):
    """Draw a crisp 4-stage clockwise life-cycle diagram (top -> right -> bottom -> left -> top)."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 220" class="wb-svg" style="max-width:340px;" aria-label="{title}">'
        f'<defs><marker id="arr-{abs(hash((title, top_lbl, right_lbl))) % 99999}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M0,1 L9,5 L0,9 Z" fill="{accent}"/></marker></defs>'
        f'<rect x="115" y="92" width="130" height="36" rx="18" fill="#eff6ff" stroke="{accent}" stroke-width="2"/>'
        f'<text x="180" y="115" font-size="13" font-weight="800" fill="#1e3a8a" text-anchor="middle">{title}</text>'
        # Nodes
        f'<rect x="122" y="12" width="116" height="44" rx="10" fill="#ffffff" stroke="#334155" stroke-width="2"/>'
        f'<text x="180" y="39" font-size="13.5" font-weight="800" fill="#0f172a" text-anchor="middle">{top_lbl}</text>'
        f'<rect x="252" y="88" width="98" height="44" rx="10" fill="#ffffff" stroke="#334155" stroke-width="2"/>'
        f'<text x="301" y="115" font-size="13.5" font-weight="800" fill="#0f172a" text-anchor="middle">{right_lbl}</text>'
        f'<rect x="122" y="164" width="116" height="44" rx="10" fill="#ffffff" stroke="#334155" stroke-width="2"/>'
        f'<text x="180" y="191" font-size="13.5" font-weight="800" fill="#0f172a" text-anchor="middle">{bottom_lbl}</text>'
        f'<rect x="10" y="88" width="98" height="44" rx="10" fill="#ffffff" stroke="#334155" stroke-width="2"/>'
        f'<text x="59" y="115" font-size="13.5" font-weight="800" fill="#0f172a" text-anchor="middle">{left_lbl}</text>'
        # Clockwise curved arrows
        f'<path d="M242,36 Q296,42 301,82" fill="none" stroke="{accent}" stroke-width="2.4" marker-end="url(#arr-{abs(hash((title, top_lbl, right_lbl))) % 99999})"/>'
        f'<path d="M301,136 Q296,176 244,184" fill="none" stroke="{accent}" stroke-width="2.4" marker-end="url(#arr-{abs(hash((title, top_lbl, right_lbl))) % 99999})"/>'
        f'<path d="M118,184 Q64,176 59,138" fill="none" stroke="{accent}" stroke-width="2.4" marker-end="url(#arr-{abs(hash((title, top_lbl, right_lbl))) % 99999})"/>'
        f'<path d="M59,84 Q64,42 116,36" fill="none" stroke="{accent}" stroke-width="2.4" marker-end="url(#arr-{abs(hash((title, top_lbl, right_lbl))) % 99999})"/>'
        f'</svg>'
    )


def _svg_animal_cards(cards, cols=3):
    """Draw labeled animal illustration cards for visual reference."""
    w_card = 112
    h_card = 78
    gap = 10
    rows = (len(cards) + cols - 1) // cols
    total_w = cols * w_card + (cols + 1) * gap
    total_h = rows * h_card + (rows + 1) * gap
    elems = []
    for idx, (tag, icon, name) in enumerate(cards):
        r, c = divmod(idx, cols)
        x = gap + c * (w_card + gap)
        y = gap + r * (h_card + gap)
        elems.append(
            f'<rect x="{x}" y="{y}" width="{w_card}" height="{h_card}" rx="10" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.6"/>'
            f'<rect x="{x + 6}" y="{y + 6}" width="24" height="20" rx="6" fill="#2563eb"/>'
            f'<text x="{x + 18}" y="{y + 20}" font-size="11.5" font-weight="800" fill="#ffffff" text-anchor="middle">{tag}</text>'
            f'<text x="{x + w_card / 2:.1f}" y="{y + 44}" font-size="24" text-anchor="middle">{icon}</text>'
            f'<text x="{x + w_card / 2:.1f}" y="{y + 68}" font-size="12" font-weight="700" fill="#1e293b" text-anchor="middle">{name}</text>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w} {total_h}" '
        f'class="wb-svg" style="max-width:{min(480, total_w)}px;" aria-label="动物图示">{"".join(elems)}</svg>'
    )


def _svg_cow_bar_charts():
    """Draw bar charts (a) and (b) for T4 p.6 B1 (cow growth stages P=medium, Q=large adult, R=small calf)."""
    def _one_chart(tag, heights, ox):
        # heights for P, Q, R in px (max 80)
        labels = ["P", "Q", "R"]
        bars = []
        for i, (lbl, h) in enumerate(zip(labels, heights)):
            bx = ox + 36 + i * 38
            by = 112 - h
            bars.append(
                f'<rect x="{bx}" y="{by}" width="24" height="{h}" rx="3" fill="#93c5fd" stroke="#1d4ed8" stroke-width="1.5"/>'
                f'<text x="{bx + 12}" y="128" font-size="12" font-weight="800" fill="#0f172a" text-anchor="middle">{lbl}</text>'
            )
        return (
            f'<text x="{ox + 6}" y="18" font-size="13" font-weight="900" fill="#1e293b">({tag})</text>'
            f'<line x1="{ox + 26}" y1="22" x2="{ox + 26}" y2="112" stroke="#0f172a" stroke-width="2"/>'
            f'<line x1="{ox + 26}" y1="112" x2="{ox + 158}" y2="112" stroke="#0f172a" stroke-width="2"/>'
            f'<text x="{ox + 26}" y="16" font-size="11" font-weight="700" fill="#334155" text-anchor="middle">体型</text>'
            f'<text x="{ox + 160}" y="116" font-size="10.5" font-weight="700" fill="#334155">阶段</text>'
            + "".join(bars)
        )

    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 142" class="wb-svg" style="max-width:390px;" aria-label="牛的成长阶段与体型条形统计图">'
        '<rect x="4" y="4" width="186" height="134" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>'
        '<rect x="200" y="4" width="186" height="134" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>'
        + _one_chart("a", [32, 78, 52], 6)
        + _one_chart("b", [52, 78, 32], 202)
        + "</svg>"
    )


def _svg_repro_tree(title, left_head, right_head, left_rows, right_rows):
    """Draw a 2-column classification tree diagram."""
    l_html = "".join(
        f'<rect x="24" y="{88 + i * 32}" width="132" height="26" rx="6" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.4"/>'
        f'<text x="90" y="{105 + i * 32}" font-size="12.5" font-weight="800" fill="#1e293b" text-anchor="middle">{txt}</text>'
        for i, txt in enumerate(left_rows)
    )
    r_html = "".join(
        f'<rect x="204" y="{88 + i * 32}" width="132" height="26" rx="6" fill="#ecfdf5" stroke="#10b981" stroke-width="1.4"/>'
        f'<text x="270" y="{105 + i * 32}" font-size="12.5" font-weight="800" fill="#1e293b" text-anchor="middle">{txt}</text>'
        for i, txt in enumerate(right_rows)
    )
    h = 96 + max(len(left_rows), len(right_rows)) * 32
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {h}" class="wb-svg" style="max-width:340px;" aria-label="{title}">'
        f'<rect x="110" y="8" width="140" height="28" rx="8" fill="#1e293b"/>'
        f'<text x="180" y="27" font-size="13" font-weight="800" fill="#ffffff" text-anchor="middle">{title}</text>'
        f'<path d="M180,36 L180,48 M90,48 L270,48 M90,48 L90,56 M270,48 L270,56" stroke="#475569" stroke-width="2" fill="none"/>'
        f'<rect x="34" y="56" width="112" height="26" rx="7" fill="#dbeafe" stroke="#2563eb" stroke-width="1.8"/>'
        f'<text x="90" y="74" font-size="13" font-weight="800" fill="#1d4ed8" text-anchor="middle">{left_head}</text>'
        f'<rect x="214" y="56" width="112" height="26" rx="7" fill="#d1fae5" stroke="#059669" stroke-width="1.8"/>'
        f'<text x="270" y="74" font-size="13" font-weight="800" fill="#047857" text-anchor="middle">{right_head}</text>'
        f'{l_html}{r_html}</svg>'
    )


def _svg_four_group_table():
    """Draw the 4-branch animal reproduction table for T4 p.18 练习一 C (A-L)."""
    cols = [
        ("卵生 · 产卵多", "#dbeafe", "#1d4ed8", [("A", "🐢 海龟"), ("B", "🐟 鱼"), ("C", "🐦 小鸟")]),
        ("卵生 · 产卵少", "#e0f2fe", "#0369a1", [("D", "🐧 企鹅"), ("E", "🦋 蝴蝶"), ("F", "🦆 鸭")]),
        ("胎生 · 产较多幼儿", "#dcfce7", "#15803d", [("G", "🐭 老鼠"), ("H", "🦒 长颈鹿"), ("I", "🐱 猫")]),
        ("胎生 · 产较少幼儿", "#fef3c7", "#b45309", [("J", "🐘 大象"), ("K", "🐴 马"), ("L", "🐰 兔子")]),
    ]
    elems = [
        '<rect x="135" y="6" width="190" height="28" rx="8" fill="#1e293b"/>',
        '<text x="230" y="25" font-size="13.5" font-weight="800" fill="#ffffff" text-anchor="middle">动物的繁殖方法</text>',
    ]
    for ci, (head, bg, fg, items) in enumerate(cols):
        x = 8 + ci * 112
        elems.append(
            f'<rect x="{x}" y="44" width="106" height="28" rx="6" fill="{bg}" stroke="{fg}" stroke-width="1.6"/>'
            f'<text x="{x + 53}" y="62" font-size="11" font-weight="800" fill="{fg}" text-anchor="middle">{head}</text>'
        )
        for ri, (letter, lbl) in enumerate(items):
            y = 80 + ri * 40
            elems.append(
                f'<rect x="{x}" y="{y}" width="106" height="34" rx="7" fill="#ffffff" stroke="#94a3b8" stroke-width="1.4"/>'
                f'<rect x="{x + 5}" y="{y + 7}" width="20" height="20" rx="5" fill="#334155"/>'
                f'<text x="{x + 15}" y="{y + 21}" font-size="11" font-weight="800" fill="#ffffff" text-anchor="middle">{letter}</text>'
                f'<text x="{x + 65}" y="{y + 22}" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">{lbl}</text>'
            )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 206" class="wb-svg" style="max-width:460px;" '
        'aria-label="动物繁殖方法四组分类图">' + "".join(elems) + "</svg>"
    )


META = {
    "id": "s2-sc-v2-t4",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "SC",
    "subject_zh": "科学",
    "volume": "V2",
    "topic_num": 4,
    "ui_lang": "zh",
    "title_zh": "单元 4：动物",
    "title_en": "Topic 4: Animals",
    "subtitle": "CW Tuition Centre · S2 SC V2 完整互动练习册（第 1–25 页 · 动物繁殖方法、产卵与幼儿数量、成长生命周期与保护后代）",
    "accent": "#2563eb",
    "accent_dark": "#1d4ed8",
    "accent_soft": "#eff6ff",
    "drive_source_url": "https://drive.google.com/file/d/1YEt2t7ImXPyAn6gOdRlhuGdtN53TioFN/view",
    "lab_type": "s2_sc_lab",
    "lab_config": {
        "title": "单元 4：动物 · 核心概念思维导图",
        "cards": [
            {
                "group": "动物的繁殖方法",
                "icon": "🥚",
                "term": "卵生动物（产卵）",
                "summary": "通过产卵来繁殖后代的动物。按产卵数量可分为产卵少（鸡、企鹅、蛇、鸭嘴兽）与产卵多（海龟、青蛙、蝴蝶、蜗牛）。",
                "example": "海龟和青蛙不会照顾卵，一次产下大量的卵以增加幼儿的生存机会。",
            },
            {
                "group": "动物的繁殖方法",
                "icon": "🍼",
                "term": "胎生动物（产下幼儿）",
                "summary": "直接产下幼儿来繁殖后代的动物。按幼儿数量可分为幼儿少（牛、马、长颈鹿、大象）与幼儿多（老鼠、猫、兔子、狗）。",
                "example": "大象和长颈鹿一次通常只产下 1 只幼儿；老鼠和猫一次可产下多只幼儿。",
            },
            {
                "group": "动物的成长变化",
                "icon": "🦋",
                "term": "生命周期",
                "summary": "动物从卵（或幼儿）到成虫/成年所经历的成长变化过程，称为生命周期。",
                "example": "蝴蝶：卵 → 毛虫 → 蛹 → 蝴蝶；蚊子：卵 → 孑孓 → 蛹 → 蚊子；青蛙：卵 → 蝌蚪 → 青蛙。",
            },
            {
                "group": "动物的成长变化",
                "icon": "🐣",
                "term": "幼儿与妈妈相似 vs 不相似",
                "summary": "有些动物的幼儿长得与妈妈相似，成长时体型变大；有些动物的幼儿与妈妈不相似，外形随成长发生明显变化。",
                "example": "相似：小鸡、小鸭、小猫、小马、小海豚、小兔；不相似：毛虫→蝴蝶、蝌蚪→青蛙、孑孓→蚊子、蛆→苍蝇。",
            },
            {
                "group": "保护卵和幼儿",
                "icon": "🦘",
                "term": "动物如何保护卵和幼儿？",
                "summary": "动物通过孵卵、卵外裹黏液、藏在泥土里、哺乳、藏进育儿袋、衔在嘴里或藏在口里等方式保护后代。",
                "example": "母鸡孵卵、青蛙卵有黏液、猫哺乳、袋鼠育儿袋、鳄鱼把小鳄鱼衔在嘴里带往河边、罗非鱼把幼儿藏在口里。",
            },
        ],
        "classify": {
            "title": "科学分类挑战：卵生动物 vs 胎生动物",
            "instruction": "先点击上方目标分类箱，再点击下方动物卡片进行归类！",
            "groups": [
                {"id": "ovip", "label": "🥚 卵生动物（产卵）", "color": "#2563eb"},
                {"id": "vivip", "label": "🍼 胎生动物（产下幼儿）", "color": "#059669"},
            ],
            "items": [
                {"label": "🐧 企鹅", "group": "ovip"},
                {"label": "🐸 青蛙", "group": "ovip"},
                {"label": "🐢 海龟", "group": "ovip"},
                {"label": "🐍 蛇", "group": "ovip"},
                {"label": "🦆 鸭嘴兽", "group": "ovip"},
                {"label": "🐋 鲸鱼", "group": "vivip"},
                {"label": "🐬 海豚", "group": "vivip"},
                {"label": "🦒 长颈鹿", "group": "vivip"},
                {"label": "🦘 袋鼠", "group": "vivip"},
                {"label": "🐭 老鼠", "group": "vivip"},
            ],
        },
        "experiment": {
            "title": "动物生命周期与护幼方式互动观察台",
            "prompt": "点击切换不同动物，观察它的繁殖方式、成长变化与保护后代的奥秘！",
            "cases": [
                {
                    "label": "🦋 蝴蝶（四阶段）",
                    "icon": "🦋",
                    "status": "ok",
                    "result": "卵 → 毛虫（幼虫） → 蛹 → 蝴蝶（成虫）",
                    "conclusion": "蝴蝶是卵生动物，产卵数量多；毛虫与妈妈长得不相似，外形随成长改变。",
                },
                {
                    "label": "🐸 青蛙（黏液护卵）",
                    "icon": "🐸",
                    "status": "ok",
                    "result": "卵（有一层黏液包裹） → 蝌蚪 → 长腿蝌蚪 → 青蛙",
                    "conclusion": "青蛙产下大量的卵，卵外黏液可保护卵不易被天敌吃掉；蝌蚪与青蛙长得不相似。",
                },
                {
                    "label": "🦟 蚊子（水中幼虫）",
                    "icon": "🦟",
                    "status": "warn",
                    "result": "卵 → 孑孓（幼虫） → 蛹 → 蚊子（成虫）",
                    "conclusion": "蚊子在水中产下大量的卵以增加生存机会；孑孓长得像小虫，与成虫蚊子不相似。",
                },
                {
                    "label": "🐊 鳄鱼 & 🦘 袋鼠",
                    "icon": "🦘",
                    "status": "ok",
                    "result": "鳄鱼把刚孵化的小鳄鱼衔在嘴里带往河边；袋鼠把幼儿藏在育儿袋里照顾。",
                    "conclusion": "不同动物有各自独特的照顾与保护幼儿方式，确保物种延续下去！",
                },
            ],
        },
    },
    "modules": [
        {"id": "m1", "label": "Module 1 · 同步练习与备考区（第 1–6 页）", "pages": [1, 2, 3, 4, 5, 6]},
        {"id": "m2", "label": "Module 2 · 巩固强化练习（第 7–15 页）", "pages": [7, 8, 9, 10, 11, 12, 13, 14, 15]},
        {"id": "m3", "label": "Module 3 · 课本同步练习一至二（第 16–20 页）", "pages": [16, 17, 18, 19, 20]},
        {"id": "m4", "label": "Module 4 · 评估 4（第 21–25 页）", "pages": [21, 22, 23, 24, 25]},
    ],
}

PAGES = [
    # ===================== PAGE 1 (S05: 动物是如何繁殖的？ A, B) =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 动物是如何繁殖的？（A 胎生或卵生 · B 分类图）",
        "sections": [
            {
                "code": "A",
                "title": "根据图中动物的繁殖方法，写上“胎生”或“卵生”。[4.1.1 TP1]",
                "skill": "辨别胎生与卵生动物",
                "questions": [
                    {
                        "id": "s2sc2t4-p1-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "🦎 <b>壁虎</b>的繁殖方法是什么？",
                        "options": ["卵生", "胎生"],
                        "answer": "卵生",
                        "solution": "壁虎通过产卵繁殖后代，属于卵生动物。",
                    },
                    {
                        "id": "s2sc2t4-p1-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "🐄 <b>牛</b>的繁殖方法是什么？",
                        "options": ["卵生", "胎生"],
                        "answer": "胎生",
                        "solution": "牛直接产下小牛（幼儿），属于胎生动物。",
                    },
                    {
                        "id": "s2sc2t4-p1-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "🐦 <b>鸵鸟</b>的繁殖方法是什么？",
                        "options": ["卵生", "胎生"],
                        "answer": "卵生",
                        "solution": "鸵鸟属于鸟类，通过产卵繁殖后代，是卵生动物。",
                    },
                    {
                        "id": "s2sc2t4-p1-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "🐍 <b>蛇</b>的繁殖方法是什么？",
                        "options": ["卵生", "胎生"],
                        "answer": "卵生",
                        "solution": "蛇通过产卵繁殖后代，属于卵生动物。",
                    },
                    {
                        "id": "s2sc2t4-p1-A5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "🐯 <b>老虎</b>的繁殖方法是什么？",
                        "options": ["卵生", "胎生"],
                        "answer": "胎生",
                        "solution": "老虎直接产下幼虎（幼儿），属于胎生动物。",
                    },
                    {
                        "id": "s2sc2t4-p1-A6",
                        "num": "6",
                        "type": "choice",
                        "prompt": "🐭 <b>老鼠</b>的繁殖方法是什么？",
                        "options": ["卵生", "胎生"],
                        "answer": "胎生",
                        "solution": "老鼠直接产下幼鼠（幼儿），属于胎生动物。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "根据动物的繁殖方法，完成以下的分类图。[4.1.2 TP2 i-THINK]",
                "skill": "按繁殖方法分类动物",
                "questions": [
                    {
                        "id": "s2sc2t4-p1-B1",
                        "num": "1–2",
                        "type": "classify",
                        "prompt": "把 <b>鸭、猫、狗、鱼</b> 分别归类到“卵生”和“胎生”组别中：",
                        "items": ["鸭", "猫", "狗", "鱼"],
                        "groups": [
                            {"id": "ovip", "label": "1. 卵生", "answers": ["鸭", "鱼"]},
                            {"id": "vivip", "label": "2. 胎生", "answers": ["猫", "狗"]},
                        ],
                        "solution": "1. 卵生：鸭、鱼；2. 胎生：猫、狗。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 2 (S06: C 产卵数量 · D 产下幼儿数量) =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 比较产卵数量与产下幼儿数量（C、D）",
        "sections": [
            {
                "code": "C",
                "title": "比较以下动物产卵的数量，在空格里写上“多”或“少”。[4.1.3 TP3]",
                "skill": "比较卵生动物产卵数量",
                "questions": [
                    {
                        "id": "s2sc2t4-p2-C1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "🐠 <b>鱼</b>：产卵量较 ___",
                        "options": ["多", "少"],
                        "answer": "多",
                        "solution": "鱼一次会产下大量的卵，产卵量较多。",
                    },
                    {
                        "id": "s2sc2t4-p2-C2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "🐔 <b>鸡</b>：产卵量较 ___",
                        "options": ["多", "少"],
                        "answer": "少",
                        "solution": "鸡一次只产下少量的卵，产卵量较少。",
                    },
                    {
                        "id": "s2sc2t4-p2-C3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "🐸 <b>青蛙</b>：产卵量较 ___",
                        "options": ["多", "少"],
                        "answer": "多",
                        "solution": "青蛙一次可产下成千上万个卵，产卵量较多。",
                    },
                    {
                        "id": "s2sc2t4-p2-C4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "🐢 <b>海龟</b>：产卵量较 ___",
                        "options": ["多", "少"],
                        "answer": "多",
                        "solution": "海龟一次在沙滩上产下几十至上百个卵，产卵量较多。",
                    },
                    {
                        "id": "s2sc2t4-p2-C5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "🦅 <b>老鹰</b>：产卵量较 ___",
                        "options": ["多", "少"],
                        "answer": "少",
                        "solution": "老鹰会孵卵并照顾幼儿，每次产卵量较少。",
                    },
                    {
                        "id": "s2sc2t4-p2-C6",
                        "num": "6",
                        "type": "choice",
                        "prompt": "🐧 <b>企鹅</b>：产卵量较 ___",
                        "options": ["多", "少"],
                        "answer": "少",
                        "solution": "企鹅一次通常只产 1–2 个卵，产卵量较少。",
                    },
                ],
            },
            {
                "code": "D",
                "title": "比较以下动物产下幼儿的数量，在相关的空格里画 ✓。[4.1.4 TP3]",
                "skill": "比较胎生动物产下幼儿数量",
                "questions": [
                    {
                        "id": "s2sc2t4-p2-D1",
                        "num": "1–4",
                        "type": "true_false_group",
                        "prompt": "判断下列 4 种胎生动物每次产下的幼儿数量是“产下较多的幼儿”还是“产下较少的幼儿”：",
                        "labels": ["产下较多的幼儿", "产下较少的幼儿"],
                        "statements": [
                            {"text": "<b>1.</b> 🐭 老鼠", "answer": True},
                            {"text": "<b>2.</b> 🐶 狗", "answer": True},
                            {"text": "<b>3.</b> 🐬 海豚", "answer": False},
                            {"text": "<b>4.</b> 🦏 犀牛", "answer": False},
                        ],
                        "solution": "1. 老鼠（产下较多的幼儿）；2. 狗（产下较多的幼儿）；3. 海豚（产下较少的幼儿）；4. 犀牛（产下较少的幼儿）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 3 (S07: 动物的成长变化 A, B) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 动物的成长变化（A 顺序排列 · B 成长阶段名称）",
        "sections": [
            {
                "code": "A",
                "title": "顺序排列以下动物的成长过程。[4.1.5 TP4]",
                "skill": "排列动物成长过程",
                "questions": [
                    {
                        "id": "s2sc2t4-p3-A1",
                        "num": "1",
                        "type": "order",
                        "prompt": (
                            "观察仓鼠三个不同时期的体型，按从幼小到成年的顺序排列："
                            + _svg_animal_cards([("P", "🐹", "中等小鼠"), ("Q", "🐹", "成年大仓鼠"), ("R", "🐭", "刚出生幼鼠")], cols=3)
                        ),
                        "items": ["P", "Q", "R"],
                        "answer": ["R", "P", "Q"],
                        "solution": "仓鼠成长时体型逐渐变大：R（最小幼鼠）→ P（中等小鼠）→ Q（成年仓鼠）。",
                    },
                    {
                        "id": "s2sc2t4-p3-A2",
                        "num": "2",
                        "type": "order",
                        "prompt": (
                            "观察鸭子三个不同时期的体型，按从幼小到成年的顺序排列："
                            + _svg_animal_cards([("X", "🐤", "刚孵出雏鸭"), ("Y", "🦆", "成年大鸭"), ("Z", "🦆", "成长中小鸭")], cols=3)
                        ),
                        "items": ["X", "Y", "Z"],
                        "answer": ["X", "Z", "Y"],
                        "solution": "鸭子成长时体型变大、羽毛丰满：X（雏鸭）→ Z（小鸭）→ Y（成年鸭）。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "写出以下动物成长阶段的名称。（答案可重复使用）[4.1.5 TP4]",
                "skill": "辨认蝴蝶与青蛙的成长阶段",
                "questions": [
                    {
                        "id": "s2sc2t4-p3-B1",
                        "num": "P–T",
                        "type": "word_bank",
                        "prompt": (
                            "观察蝴蝶和青蛙的生命周期图，从词库选出 P、Q、R、S、T 的正确名称（可重复使用）："
                            + _svg_lifecycle_4("蝴蝶生命周期", "R (叶上的卵)", "Q (毛虫)", "P (挂在枝上的蛹)", "🦋 蝴蝶")
                            + _svg_lifecycle_4("青蛙生命周期", "S (水中卵团)", "T (小蝌蚪)", "长腿蝌蚪", "🐸 青蛙", accent="#059669")
                        ),
                        "bank": ["幼虫", "卵", "蛹", "蝌蚪"],
                        "allow_reuse": True,
                        "items": [
                            {"before": "<b>P</b>（蝴蝶的第三阶段，挂在枝上静止不动）：", "after": "", "answer": "蛹"},
                            {"before": "<b>Q</b>（蝴蝶的第二阶段，正在吃树叶）：", "after": "", "answer": "幼虫"},
                            {"before": "<b>R</b>（蝴蝶的第一阶段，产在叶子上）：", "after": "", "answer": "卵"},
                            {"before": "<b>S</b>（青蛙的第一阶段，产在水中）：", "after": "", "answer": "卵"},
                            {"before": "<b>T</b>（青蛙的第二阶段，有长尾巴在水中游）：", "after": "", "answer": "蝌蚪"},
                        ],
                        "solution": "P：蛹；Q：幼虫；R：卵；S：卵；T：蝌蚪。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 4 (S08: C 连一连与圈出答案) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 寻找动物幼儿（C 连一连与相似性判断）",
        "sections": [
            {
                "code": "C",
                "title": "连一连，找出动物的幼儿，然后圈出正确的答案。[4.1.6 TP5]",
                "skill": "配对动物与其幼儿并判断相似性",
                "questions": [
                    {
                        "id": "s2sc2t4-p4-C1",
                        "num": "1–4",
                        "type": "matching",
                        "prompt": "把上排动物（1–4）与其正确的幼儿（a–d）连一连：",
                        "left": ["1. 🐕 狗", "2. 🐘 大象", "3. 🐯 老虎", "4. 🐄 牛"],
                        "right": ["(a) 🐯 小虎", "(b) 🐄 小牛", "(c) 🐶 小狗", "(d) 🐘 小象"],
                        "answers": [2, 3, 0, 1],
                        "solution": "1. 狗 → (c) 小狗；2. 大象 → (d) 小象；3. 老虎 → (a) 小虎；4. 牛 → (b) 小牛。",
                    },
                    {
                        "id": "s2sc2t4-p4-C5",
                        "num": "5",
                        "type": "inline_choice",
                        "prompt": "圈出正确的答案：",
                        "segments": [
                            "这些动物（狗、大象、老虎、牛）的幼儿长得与妈妈",
                            {"options": ["相似", "不相似"], "answer": "相似"},
                            "。",
                        ],
                        "solution": "狗、大象、老虎和牛的幼儿长得都与妈妈相似。",
                    },
                    {
                        "id": "s2sc2t4-p4-C6",
                        "num": "6–9",
                        "type": "matching",
                        "prompt": "把动物（6–9）与其正确的幼儿或幼虫（e–h）连一连：",
                        "left": ["6. 🪰 苍蝇", "7. 🦋 蝴蝶", "8. 🦟 蚊子", "9. 🐸 青蛙"],
                        "right": ["(e) 🐛 毛虫（叶上）", "(f) 🪱 孑孓（水中）", "(g) 🐟 蝌蚪", "(h) 🪱 蛆（无足虫）"],
                        "answers": [3, 0, 1, 2],
                        "solution": "6. 苍蝇 → (h) 蛆；7. 蝴蝶 → (e) 毛虫；8. 蚊子 → (f) 孑孓；9. 青蛙 → (g) 蝌蚪。",
                    },
                    {
                        "id": "s2sc2t4-p4-C10",
                        "num": "10",
                        "type": "inline_choice",
                        "prompt": "圈出正确的答案：",
                        "segments": [
                            "这些动物（苍蝇、蝴蝶、蚊子、青蛙）的幼儿或幼虫长得与妈妈",
                            {"options": ["相似", "不相似"], "answer": "不相似"},
                            "。",
                        ],
                        "solution": "苍蝇、蝴蝶、蚊子和青蛙的幼儿或幼虫长得与妈妈不相似。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 5 (S09: 全能备考区 A 1-5) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 全能备考区（A 选择题 1–5）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。",
                "skill": "动物繁殖与生命周期综合选择题",
                "questions": [
                    {
                        "id": "s2sc2t4-p5-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "哪种动物以产卵的方式繁殖后代？",
                        "options": ["A 老鼠", "B 猴子", "C 鸟", "D 马"],
                        "answer": "C 鸟",
                        "solution": "鸟是卵生动物，通过产卵繁殖后代；老鼠、猴子和马都是胎生动物。答案：C。",
                    },
                    {
                        "id": "s2sc2t4-p5-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": (
                            "图 1 显示三种动物：<b>P（海龟）</b>、<b>Q（青蛙）</b>、<b>R（鸡）</b>。"
                            + _svg_animal_cards([("P", "🐢", "海龟"), ("Q", "🐸", "青蛙"), ("R", "🐔", "鸡")], cols=3)
                            + "<br>从产卵量<b>最少至最多</b>，选出正确的排列。"
                        ),
                        "options": ["A P → R → Q", "B Q → P → R", "C R → P → Q", "D R → Q → P"],
                        "answer": "C R → P → Q",
                        "solution": "鸡（R）一次产卵最少，海龟（P）次之（数十至上百个），青蛙（Q）一次可产数千个卵最多。顺序为 R → P → Q。答案：C。",
                    },
                    {
                        "id": "s2sc2t4-p5-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": (
                            "图 2 显示蝴蝶的生命过程：蝴蝶 → 卵 → <b>W</b> → 蛹 → 蝴蝶。"
                            + _svg_lifecycle_4("图 2 · 蝴蝶生命过程", "卵", "W", "蛹", "🦋 蝴蝶")
                            + "<br>哪个是蝴蝶在 <b>W</b> 阶段时的样子？"
                        ),
                        "options": ["A 蝌蚪", "B 叶上的毛虫（蝴蝶幼虫）", "C 蛆（苍蝇幼虫）", "D 孑孓（蚊子幼虫）"],
                        "answer": "B 叶上的毛虫（蝴蝶幼虫）",
                        "solution": "蝴蝶生命周期顺序为：卵 → 毛虫（幼虫） → 蛹 → 蝴蝶，W 是毛虫。答案：B。",
                    },
                    {
                        "id": "s2sc2t4-p5-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "什么是“卵生动物”？",
                        "options": ["A 会照顾卵的动物", "B 一次产下很多卵的动物", "C 会产卵的动物", "D 吃其他动物的卵的动物"],
                        "answer": "C 会产卵的动物",
                        "solution": "卵生动物是指以产卵方式繁殖后代（会产卵）的动物。答案：C。",
                    },
                    {
                        "id": "s2sc2t4-p5-A5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "哪项有关<b>海豚</b>的说明是正确的？",
                        "options": ["A 幼儿与它长得相似", "B 它把卵产在海洋里", "C 它在陆地产下幼儿", "D 它不会照顾幼儿"],
                        "answer": "A 幼儿与它长得相似",
                        "solution": "海豚是生活在海洋里的胎生哺乳动物，会照顾幼儿，且幼儿与妈妈长得相似。答案：A。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 6 (S10: 全能备考区 B 1-2) =====================
    {
        "page": 6,
        "module": "m1",
        "title": "第 6 页 · 全能备考区（B 回答问题 1–2）",
        "sections": [
            {
                "code": "B",
                "title": "回答问题。",
                "skill": "动物成长体型图表与护幼行为分析",
                "questions": [
                    {
                        "id": "s2sc2t4-p6-B1",
                        "num": "1",
                        "type": "choice",
                        "prompt": (
                            "图 1 显示牛的三个成长阶段：<b>P（中等小牛）</b>、<b>Q（成年大牛）</b>、<b>R（最小幼牛）</b>。"
                            + _svg_animal_cards([("P", "🐄", "中等小牛"), ("Q", "🐂", "成年大牛"), ("R", "🐮", "最小幼牛")], cols=3)
                            + _svg_cow_bar_charts()
                            + "<br>哪个条形统计图正确地代表牛的成长阶段与其体型的变化？"
                        ),
                        "options": ["(a) P 最小，Q 最大，R 中等", "(b) R 最小，P 中等，Q 最大"],
                        "answer": "(b) R 最小，P 中等，Q 最大",
                        "solution": "图 1 中体型大小顺序为 Q（最大） > P（中等） > R（最小），与条形统计图 (b) 相符。",
                    },
                    {
                        "id": "s2sc2t4-p6-B2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "<b>鳄鱼会把刚孵化的小鳄鱼衔在嘴里，然后送往河里。</b><br>为什么鳄鱼要这样做？选出正确的答案。",
                        "options": ["(a) 这是鳄鱼照顾和保护幼儿的方式。", "(b) 为了把幼儿吃掉。"],
                        "answer": "(a) 这是鳄鱼照顾和保护幼儿的方式。",
                        "solution": "母鳄鱼把刚孵化的小鳄鱼轻轻衔在嘴里送往河里，是为了照顾和保护幼儿免受天敌伤害。答案：(a)。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 7 (S11: 巩固 A 13种动物分类) =====================
    {
        "page": 7,
        "module": "m2",
        "title": "第 7 页 · 动物的繁殖方法（A 草原生态图分类）",
        "sections": [
            {
                "code": "A",
                "title": "这些动物的繁殖方法是什么？填写正确的答案。",
                "skill": "将生态图中的 13 种动物按胎生/卵生分类",
                "questions": [
                    {
                        "id": "s2sc2t4-p7-A1",
                        "num": "A",
                        "type": "classify",
                        "prompt": "观察草原与池塘图中的 13 种动物，将它们正确归类为<b>胎生动物</b>和<b>卵生动物</b>：",
                        "items": ["老虎", "狮子", "长颈鹿", "大象", "猴子", "兔子", "燕子", "蝴蝶", "鳄鱼", "蜻蜓", "蚯蚓", "青蛙", "鱼"],
                        "groups": [
                            {"id": "vivip", "label": "胎生动物（6 种）", "answers": ["老虎", "狮子", "长颈鹿", "大象", "猴子", "兔子"]},
                            {"id": "ovip", "label": "卵生动物（7 种）", "answers": ["燕子", "蝴蝶", "鳄鱼", "蜻蜓", "蚯蚓", "青蛙", "鱼"]},
                        ],
                        "solution": "胎生动物：老虎、狮子、长颈鹿、大象、猴子、兔子；卵生动物：燕子、蝴蝶、鳄鱼、蜻蜓、蚯蚓、青蛙、鱼。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 8 (S12: 巩固 B 圆圈图分类) =====================
    {
        "page": 8,
        "module": "m2",
        "title": "第 8 页 · 动物的繁殖方法（B 圆圈图分类）",
        "sections": [
            {
                "code": "B",
                "title": "根据动物的繁殖方法分类。[i-THINK]",
                "skill": "辨别水生与陆生动物的繁殖方式",
                "questions": [
                    {
                        "id": "s2sc2t4-p8-B1",
                        "num": "B",
                        "type": "classify",
                        "prompt": "将图中 8 种动物分别归入<b>胎生</b>和<b>卵生</b>圆圈图：",
                        "items": ["斑马", "鲸鱼", "鸭", "金鱼", "河马", "海龟", "蚊子", "松鼠"],
                        "groups": [
                            {"id": "vivip", "label": "胎生（4 种）", "answers": ["斑马", "鲸鱼", "河马", "松鼠"]},
                            {"id": "ovip", "label": "卵生（4 种）", "answers": ["鸭", "金鱼", "海龟", "蚊子"]},
                        ],
                        "solution": "胎生：斑马、鲸鱼、河马、松鼠（注意鲸鱼是海洋哺乳动物，属于胎生）；卵生：鸭、金鱼、海龟、蚊子。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 9 (S13: 巩固 C 胎生动物幼儿数量) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 胎生动物（C 按幼儿数量分类树状图）",
        "sections": [
            {
                "code": "C",
                "title": "根据动物产下幼儿的数量，把代表答案的英文字母填写在树状图里。[i-THINK]",
                "skill": "分类胎生动物产下幼儿的多与少",
                "questions": [
                    {
                        "id": "s2sc2t4-p9-C1",
                        "num": "C",
                        "type": "classify",
                        "prompt": (
                            "观察下列 8 种胎生动物（D–K），按每次产下幼儿的数量分类："
                            + _svg_animal_cards(
                                [("D", "🦒", "长颈鹿"), ("E", "🐶", "狗"), ("F", "🐭", "老鼠"), ("G", "🐰", "兔子"),
                                 ("H", "🐄", "牛"), ("I", "🐬", "海豚"), ("J", "🦏", "犀牛"), ("K", "🐱", "猫")],
                                cols=4,
                            )
                        ),
                        "items": ["D 长颈鹿", "E 狗", "F 老鼠", "G 兔子", "H 牛", "I 海豚", "J 犀牛", "K 猫"],
                        "groups": [
                            {"id": "few", "label": "幼儿数量少（4 种）", "answers": ["D 长颈鹿", "H 牛", "I 海豚", "J 犀牛"]},
                            {"id": "many", "label": "幼儿数量多（4 种）", "answers": ["E 狗", "F 老鼠", "G 兔子", "K 猫"]},
                        ],
                        "solution": "幼儿数量少：D（长颈鹿）、H（牛）、I（海豚）、J（犀牛）；幼儿数量多：E（狗）、F（老鼠）、G（兔子）、K（猫）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 10 (S14: 巩固 D 卵生动物产卵数量 S/T) =====================
    {
        "page": 10,
        "module": "m2",
        "title": "第 10 页 · 卵生动物（D 产卵少 S 与产卵多 T）",
        "sections": [
            {
                "code": "D",
                "title": "“S”代表产卵少的动物，“T”代表产卵多的动物。把代表答案的英文字母填写在格子里。",
                "skill": "辨别 12 种卵生动物的产卵数量",
                "questions": [
                    {
                        "id": "s2sc2t4-p10-D1",
                        "num": "1–6",
                        "type": "true_false_group",
                        "prompt": "选择 <b>S（产卵少）</b> 或 <b>T（产卵多）</b>（第 1–6 题）：",
                        "labels": ["S（产卵少）", "T（产卵多）"],
                        "statements": [
                            {"text": "<b>1.</b> 🪰 苍蝇", "answer": False},
                            {"text": "<b>2.</b> 🐦 鸵鸟", "answer": True},
                            {"text": "<b>3.</b> 🦋 蝴蝶", "answer": False},
                            {"text": "<b>4.</b> 🐧 企鹅", "answer": True},
                            {"text": "<b>5.</b> 🐜 蚂蚁", "answer": False},
                            {"text": "<b>6.</b> 🦅 老鹰", "answer": True},
                        ],
                        "solution": "1. T（苍蝇产卵多）；2. S（鸵鸟产卵少）；3. T（蝴蝶产卵多）；4. S（企鹅产卵少）；5. T（蚂蚁产卵多）；6. S（老鹰产卵少）。",
                    },
                    {
                        "id": "s2sc2t4-p10-D2",
                        "num": "7–12",
                        "type": "true_false_group",
                        "prompt": "选择 <b>S（产卵少）</b> 或 <b>T（产卵多）</b>（第 7–12 题）：",
                        "labels": ["S（产卵少）", "T（产卵多）"],
                        "statements": [
                            {"text": "<b>7.</b> 🐢 海龟", "answer": False},
                            {"text": "<b>8.</b> 🐸 青蛙", "answer": False},
                            {"text": "<b>9.</b> 🦃 火鸡", "answer": True},
                            {"text": "<b>10.</b> 🐦 麻雀", "answer": True},
                            {"text": "<b>11.</b> 🐔 鸡", "answer": True},
                            {"text": "<b>12.</b> 🦐 虾", "answer": False},
                        ],
                        "solution": "7. T（海龟）；8. T（青蛙）；9. S（火鸡）；10. S（麻雀）；11. S（鸡）；12. T（虾）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 11 (S15: 巩固 E 1-2 生命周期) =====================
    {
        "page": 11,
        "module": "m2",
        "title": "第 11 页 · 动物的成长阶段（E 1–2 青蛙与蚊子生命周期）",
        "sections": [
            {
                "code": "E",
                "title": "把动物生命周期的各阶段填写在格子里。",
                "skill": "排列青蛙和蚊子的四阶段生命周期",
                "questions": [
                    {
                        "id": "s2sc2t4-p11-E1",
                        "num": "1",
                        "type": "order",
                        "prompt": (
                            "观察青蛙的 4 个阶段，从<b>上方（成蛙）</b>开始按<b>顺时针方向</b>排列青蛙的生命周期："
                            + _svg_animal_cards([("P", "🐸", "青蛙"), ("Q", "🐟", "蝌蚪"), ("R", "🫧", "卵"), ("S", "🦎", "长腿蝌蚪")], cols=4)
                            + _svg_lifecycle_4("青蛙的生命周期", "① 上方", "② 右方", "③ 下方", "④ 左方", accent="#059669")
                        ),
                        "items": ["P", "Q", "R", "S"],
                        "answer": ["P", "R", "Q", "S"],
                        "solution": "顺时针顺序（从上方成蛙开始）：P（青蛙）→ R（卵）→ Q（蝌蚪）→ S（长腿蝌蚪）→ P。",
                    },
                    {
                        "id": "s2sc2t4-p11-E2",
                        "num": "2",
                        "type": "order",
                        "prompt": (
                            "观察蚊子（孑孓）的 4 个阶段，从<b>上方（成虫）</b>开始按<b>顺时针方向</b>排列生命周期："
                            + _svg_animal_cards([("J", "🦐", "蛹"), ("K", "🪱", "孑孓"), ("L", "🦟", "蚊子"), ("M", "🥚", "卵")], cols=4)
                            + _svg_lifecycle_4("孑孓的生命周期", "① 上方", "② 右方", "③ 下方", "④ 左方")
                        ),
                        "items": ["J", "K", "L", "M"],
                        "answer": ["L", "M", "K", "J"],
                        "solution": "顺时针顺序（从上方成虫开始）：L（蚊子）→ M（卵）→ K（孑孓）→ J（蛹）→ L。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 12 (S16: 巩固 E 3 & F 1-3) =====================
    {
        "page": 12,
        "module": "m2",
        "title": "第 12 页 · 动物的成长阶段（E 3 蝴蝶周期 · F 箭头顺序）",
        "sections": [
            {
                "code": "E",
                "title": "把动物生命周期的各阶段填写在格子里。（续）",
                "skill": "排列蝴蝶的四阶段生命周期",
                "questions": [
                    {
                        "id": "s2sc2t4-p12-E3",
                        "num": "3",
                        "type": "order",
                        "prompt": (
                            "观察蝴蝶的 4 个阶段，从<b>上方（蝴蝶）</b>开始按<b>顺时针方向</b>排列蝴蝶的生命周期："
                            + _svg_animal_cards([("P", "🍃", "卵"), ("Q", "🦋", "蝴蝶"), ("R", "🐛", "蛹"), ("S", "🐛", "毛虫")], cols=4)
                            + _svg_lifecycle_4("蝴蝶的生命周期", "① 上方", "② 右方", "③ 下方", "④ 左方", accent="#7c3aed")
                        ),
                        "items": ["P", "Q", "R", "S"],
                        "answer": ["Q", "P", "S", "R"],
                        "solution": "顺时针顺序（从上方成虫开始）：Q（蝴蝶）→ P（卵）→ S（毛虫）→ R（蛹）→ Q。",
                    },
                ],
            },
            {
                "code": "F",
                "title": "用 → 显示动物生命周期的各阶段。",
                "skill": "理解牛、绵羊与鸡的成长方向",
                "questions": [
                    {
                        "id": "s2sc2t4-p12-F1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "🐮 小牛 与 🐄 成年母牛：成长箭头应该指向哪边？",
                        "options": ["小牛 → 母牛（向右）", "母牛 → 小牛（向左）"],
                        "answer": "小牛 → 母牛（向右）",
                        "solution": "小牛逐渐长大成为成年母牛：小牛 → 母牛。",
                    },
                    {
                        "id": "s2sc2t4-p12-F2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "🐑 小羊 与 🐏 成年绵羊：成长箭头应该指向哪边？",
                        "options": ["小羊 → 绵羊（向右）", "绵羊 → 小羊（向左）"],
                        "answer": "小羊 → 绵羊（向右）",
                        "solution": "小羊逐渐长大成为成年绵羊：小羊 → 绵羊。",
                    },
                    {
                        "id": "s2sc2t4-p12-F3",
                        "num": "3",
                        "type": "order",
                        "prompt": "按顺序排列<b>母鸡</b>的生命周期（从母鸡产卵开始循环）：",
                        "items": ["🐣 小鸡", "🐔 母鸡", "🥚 卵（鸡蛋）"],
                        "answer": ["🐔 母鸡", "🥚 卵（鸡蛋）", "🐣 小鸡"],
                        "solution": "鸡的生命周期循环为：母鸡 → 卵（鸡蛋） → 小鸡 → 母鸡。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 13 (S17: 巩固 G 配对与P/Q) =====================
    {
        "page": 13,
        "module": "m2",
        "title": "第 13 页 · 动物的成长变化（G 配对幼儿与相似/不相似）",
        "sections": [
            {
                "code": "G",
                "title": "将动物与其幼儿配一配，然后把代表答案的英文字母（P 相似 / Q 不相似）填写在圆圈里。",
                "skill": "配对动物幼儿并分辨相似与不相似",
                "questions": [
                    {
                        "id": "s2sc2t4-p13-G1",
                        "num": "上排配对",
                        "type": "matching",
                        "prompt": "第一组：把上排 3 种动物与其幼儿配对：",
                        "left": ["🐸 青蛙", "🐢 海龟", "🪰 苍蝇"],
                        "right": ["🪱 蛆", "🐟 蝌蚪", "🐢 小海龟"],
                        "answers": [1, 2, 0],
                        "solution": "青蛙 → 蝌蚪；海龟 → 小海龟；苍蝇 → 蛆。",
                    },
                    {
                        "id": "s2sc2t4-p13-G2",
                        "num": "上排 P/Q",
                        "type": "true_false_group",
                        "prompt": "第一组幼儿下方圆圈应填 <b>P（与妈妈长得相似）</b> 还是 <b>Q（与妈妈长得不相似）</b>？",
                        "labels": ["P（相似）", "Q（不相似）"],
                        "statements": [
                            {"text": "左：🪱 蛆（苍蝇幼儿）", "answer": False},
                            {"text": "中：🐟 蝌蚪（青蛙幼儿）", "answer": False},
                            {"text": "右：🐢 小海龟（海龟幼儿）", "answer": True},
                        ],
                        "solution": "从左至右：Q（蛆与苍蝇不相似）、Q（蝌蚪与青蛙不相似）、P（小海龟与海龟相似）。",
                    },
                    {
                        "id": "s2sc2t4-p13-G3",
                        "num": "下排配对",
                        "type": "matching",
                        "prompt": "第二组：把下排 3 种动物与其幼儿配对：",
                        "left": ["🦋 蝴蝶", "🦌 鹿", "🦟 蚊子"],
                        "right": ["🦌 小鹿", "🪱 孑孓", "🐛 毛虫"],
                        "answers": [2, 0, 1],
                        "solution": "蝴蝶 → 毛虫；鹿 → 小鹿；蚊子 → 孑孓。",
                    },
                    {
                        "id": "s2sc2t4-p13-G4",
                        "num": "下排 P/Q",
                        "type": "true_false_group",
                        "prompt": "第二组幼儿下方圆圈应填 <b>P（与妈妈长得相似）</b> 还是 <b>Q（与妈妈长得不相似）</b>？",
                        "labels": ["P（相似）", "Q（不相似）"],
                        "statements": [
                            {"text": "左：🦌 小鹿（鹿幼儿）", "answer": True},
                            {"text": "中：🪱 孑孓（蚊子幼儿）", "answer": False},
                            {"text": "右：🐛 毛虫（蝴蝶幼儿）", "answer": False},
                        ],
                        "solution": "从左至右：P（小鹿与鹿相似）、Q（孑孓与蚊子不相似）、Q（毛虫与蝴蝶不相似）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 14 (S18: 巩固 H 保护卵和照顾幼儿) =====================
    {
        "page": 14,
        "module": "m2",
        "title": "第 14 页 · 动物保护卵和照顾幼儿的方法（H）",
        "sections": [
            {
                "code": "H",
                "title": "把代表答案的英文字母填写在格子里以显示动物保护卵和照顾幼儿的方法。",
                "skill": "辨认动物保护卵和照顾幼儿的方式",
                "stimulus": (
                    "<div style='display:grid;grid-template-columns:repeat(3,1fr);gap:6px;font-weight:700;font-size:0.88rem;'>"
                    "<span><b>P</b> 孵卵</span><span><b>Q</b> 藏在育儿袋里</span><span><b>R</b> 把幼儿衔在嘴里</span>"
                    "<span><b>S</b> 把卵产在泥土里</span><span><b>T</b> 一层粘液包裹着</span><span><b>U</b> 用乳汁哺育幼儿</span>"
                    "</div>"
                ),
                "questions": [
                    {
                        "id": "s2sc2t4-p14-H1",
                        "num": "1–6",
                        "type": "word_bank",
                        "prompt": "根据图片所示，为每种动物选出正确的英文字母（P–U）：",
                        "bank": ["P", "Q", "R", "S", "T", "U"],
                        "items": [
                            {"before": "<b>1.</b> 🐸 青蛙产在池塘里的卵团：", "after": "", "answer": "T"},
                            {"before": "<b>2.</b> 🦅 老鹰坐在树巢里的卵上：", "after": "", "answer": "P"},
                            {"before": "<b>3.</b> 🐱 母猫正在喂小猫喝奶：", "after": "", "answer": "U"},
                            {"before": "<b>4.</b> 🐊 母鳄鱼张嘴护送小鳄鱼：", "after": "", "answer": "R"},
                            {"before": "<b>5.</b> 🦗 蚱蜢把腹部伸进土壤产卵：", "after": "", "answer": "S"},
                            {"before": "<b>6.</b> 🦘 袋鼠腹前的袋子里装着小袋鼠：", "after": "", "answer": "Q"},
                        ],
                        "solution": "1. T（一层粘液包裹着）；2. P（孵卵）；3. U（用乳汁哺育幼儿）；4. R（把幼儿衔在嘴里）；5. S（把卵产在泥土里）；6. Q（藏在育儿袋里）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 15 (S19: 巩固 I 回答问题 1-2) =====================
    {
        "page": 15,
        "module": "m2",
        "title": "第 15 页 · 动物繁殖与成长综合问答（I 1–2）",
        "sections": [
            {
                "code": "I",
                "title": "回答以下问题。",
                "skill": "卵生分类、产卵数量与苍蝇生命周期",
                "questions": [
                    {
                        "id": "s2sc2t4-p15-I1a",
                        "num": "1(a)",
                        "type": "multi_select",
                        "prompt": (
                            "下图显示三种动物：<b>鼠鹿、鸡、螃蟹</b>。"
                            + _svg_animal_cards([("1", "🦌", "鼠鹿"), ("2", "🐔", "鸡"), ("3", "🦀", "螃蟹")], cols=3)
                            + "<br>哪些是<b>卵生动物</b>？（选出所有正确答案）"
                        ),
                        "options": ["鼠鹿", "鸡", "螃蟹"],
                        "answers": ["鸡", "螃蟹"],
                        "solution": "鸡和螃蟹都是卵生动物；鼠鹿是胎生动物。答案：鸡、螃蟹。",
                    },
                    {
                        "id": "s2sc2t4-p15-I1b",
                        "num": "1(b)",
                        "type": "classify",
                        "prompt": "根据 1(a) 项的答案（鸡、螃蟹），分类其产卵数量：[i-THINK]",
                        "items": ["鸡", "螃蟹"],
                        "groups": [
                            {"id": "many", "label": "产卵数量多", "answers": ["螃蟹"]},
                            {"id": "few", "label": "产卵数量少", "answers": ["鸡"]},
                        ],
                        "solution": "产卵数量多：螃蟹；产卵数量少：鸡。",
                    },
                    {
                        "id": "s2sc2t4-p15-I2",
                        "num": "2",
                        "type": "order",
                        "prompt": (
                            "下图显示一种动物（苍蝇）的成长变化，排列以上动物的生命周期："
                            + _svg_animal_cards([("P", "🪱", "蛆（幼虫）"), ("Q", "🪰", "苍蝇（成虫）"), ("R", "🥚", "卵"), ("S", "🫘", "蛹")], cols=4)
                        ),
                        "items": ["P", "Q", "R", "S"],
                        "answer": ["R", "P", "S", "Q"],
                        "solution": "苍蝇的生命周期：R（卵） → P（蛆/幼虫） → S（蛹） → Q（苍蝇/成虫）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 16 (S20: 练习一 A 1-4) =====================
    {
        "page": 16,
        "module": "m3",
        "title": "第 16 页 · 练习一：动物是如何繁殖的？（A）",
        "sections": [
            {
                "code": "A",
                "title": "哪些是卵生动物？哪些是胎生动物？在空格里画（✓）。[SP4.1.1 TP1]",
                "skill": "区分卵生动物与胎生动物",
                "questions": [
                    {
                        "id": "s2sc2t4-p16-A1",
                        "num": "1–4",
                        "type": "true_false_group",
                        "prompt": "选出下列 4 种动物属于<b>胎生动物</b>还是<b>卵生动物</b>：",
                        "labels": ["胎生动物", "卵生动物"],
                        "statements": [
                            {"text": "<b>1.</b> 🐄 母牛与小牛", "answer": True},
                            {"text": "<b>2.</b> 🐍 蛇", "answer": False},
                            {"text": "<b>3.</b> 🐦 鸟巢里的鸟妈妈与雏鸟", "answer": False},
                            {"text": "<b>4.</b> 🐱 母猫与小猫", "answer": True},
                        ],
                        "solution": "1. 胎生动物（牛）；2. 卵生动物（蛇）；3. 卵生动物（鸟）；4. 胎生动物（猫）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 17 (S21: 练习一 B 分类) =====================
    {
        "page": 17,
        "module": "m3",
        "title": "第 17 页 · 练习一：动物是如何繁殖的？（B 分类）",
        "sections": [
            {
                "code": "B",
                "title": "根据繁殖方法，将以下的动物分类。[SP1.1.2 TP3 | SP4.1.2 TP2 i-THINK]",
                "skill": "按繁殖方法将 6 种动物分类",
                "questions": [
                    {
                        "id": "s2sc2t4-p17-B1",
                        "num": "B",
                        "type": "classify",
                        "prompt": "将 <b>青蛙、母鸡、老鼠、苍蝇、鲸鱼、海豹</b> 分类为卵生动物与胎生动物：",
                        "items": ["青蛙", "母鸡", "老鼠", "苍蝇", "鲸鱼", "海豹"],
                        "groups": [
                            {"id": "ovip", "label": "卵生动物（3 种）", "answers": ["母鸡", "苍蝇", "青蛙"]},
                            {"id": "vivip", "label": "胎生动物（3 种）", "answers": ["老鼠", "海豹", "鲸鱼"]},
                        ],
                        "solution": "卵生动物：母鸡、苍蝇、青蛙；胎生动物：老鼠、海豹、鲸鱼。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 18 (S22: 练习一 C 找错与填空) =====================
    {
        "page": 18,
        "module": "m3",
        "title": "第 18 页 · 练习一：动物繁殖四组分类纠错（C）",
        "sections": [
            {
                "code": "C",
                "title": "以下哪种动物被归类在不正确的组别里？圈一圈，然后回答以下的问题。[SP4.1.3 SP4.1.4 TP3 TP4 i-THINK]",
                "skill": "识别错误分类并归纳产卵/产幼儿规律",
                "stimulus": _svg_four_group_table(),
                "questions": [
                    {
                        "id": "s2sc2t4-p18-C0",
                        "num": "纠错",
                        "type": "multi_select",
                        "prompt": "观察上方四组分类图，选出 <b>4 种被归类在不正确组别里的动物</b>：",
                        "options": [
                            "A 海龟", "B 鱼", "C 小鸟", "D 企鹅", "E 蝴蝶", "F 鸭",
                            "G 老鼠", "H 长颈鹿", "I 猫", "J 大象", "K 马", "L 兔子",
                        ],
                        "answers": ["C 小鸟", "E 蝴蝶", "H 长颈鹿", "L 兔子"],
                        "solution": "被放错组别的 4 种动物是：C 小鸟（应属产卵少）、E 蝴蝶（应属产卵多）、H 长颈鹿（应属产较少幼儿）、L 兔子（应属产较多幼儿）。",
                    },
                    {
                        "id": "s2sc2t4-p18-C1",
                        "num": "1",
                        "type": "multi_select",
                        "prompt": "哪 <b>3 种动物（填字母）</b> 不会照顾幼儿，所以会一次产下大量的卵以增加幼儿的生存机会？",
                        "options": ["A 海龟", "B 鱼", "C 小鸟", "D 企鹅", "E 蝴蝶", "F 鸭"],
                        "answers": ["A 海龟", "B 鱼", "E 蝴蝶"],
                        "solution": "A（海龟）、B（鱼）和 E（蝴蝶）不会照顾幼儿，所以一次产下大量的卵。答案：A、B、E。",
                    },
                    {
                        "id": "s2sc2t4-p18-C2",
                        "num": "2",
                        "type": "multi_select",
                        "prompt": "哪 <b>3 种动物（填字母）</b> 会照顾幼儿，它们一次只产下一只幼儿？",
                        "options": ["G 老鼠", "H 长颈鹿", "I 猫", "J 大象", "K 马", "L 兔子"],
                        "answers": ["H 长颈鹿", "J 大象", "K 马"],
                        "solution": "H（长颈鹿）、J（大象）和 K（马）会照顾幼儿，一次通常只产下 1 只幼儿。答案：H、J、K。",
                    },
                    {
                        "id": "s2sc2t4-p18-C3",
                        "num": "3",
                        "type": "multi_select",
                        "prompt": "虽然哪 <b>3 种动物（填字母）</b> 会照顾幼儿，但是它们一次产下的幼儿数量较多？",
                        "options": ["G 老鼠", "H 长颈鹿", "I 猫", "J 大象", "K 马", "L 兔子"],
                        "answers": ["G 老鼠", "I 猫", "L 兔子"],
                        "solution": "I（猫）、G（老鼠）和 L（兔子）会照顾幼儿，但每次产下的幼儿数量较多。答案：I、G、L。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 19 (S23: 练习二 A 蝴蝶生命周期 · B 蚱蜢产卵) =====================
    {
        "page": 19,
        "module": "m3",
        "title": "第 19 页 · 练习二：动物的成长变化（A 蝴蝶周期 · B 蚱蜢护卵）",
        "sections": [
            {
                "code": "A",
                "title": "写出蝴蝶的生命周期在各阶段的名称。[SP4.1.5 SP4.1.7 TP4 i-THINK]",
                "skill": "辨识蝴蝶成长变化的四个阶段",
                "questions": [
                    {
                        "id": "s2sc2t4-p19-A1",
                        "num": "1–4",
                        "type": "word_bank",
                        "prompt": (
                            "观察蝴蝶成长变化图，从词库填入 1–4 各阶段的名称："
                            + _svg_lifecycle_4("蝴蝶的成长变化", "2. 白色椭圆卵", "3. 爬行的毛虫", "4. 垂挂的蛹", "1. 展开翅膀的成虫", accent="#2563eb")
                        ),
                        "bank": ["蝴蝶", "蛹", "卵", "毛虫"],
                        "items": [
                            {"before": "<b>1.</b> 左方（成虫）：", "after": "", "answer": "蝴蝶"},
                            {"before": "<b>2.</b> 上方（叶上的卵）：", "after": "", "answer": "卵"},
                            {"before": "<b>3.</b> 右方（幼虫）：", "after": "", "answer": "毛虫"},
                            {"before": "<b>4.</b> 下方（蛹）：", "after": "", "answer": "蛹"},
                        ],
                        "solution": "1. 蝴蝶；2. 卵；3. 毛虫；4. 蛹。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "下图显示蚱蜢产卵的方法。根据图片回答问题。[SP4.1.7 TP6]",
                "skill": "推理动物保护卵的目的",
                "questions": [
                    {
                        "id": "s2sc2t4-p19-B1",
                        "num": "B",
                        "type": "text",
                        "prompt": "🦗 图中蚱蜢把腹部伸入泥土中产卵。<br><b>蚱蜢把卵产在泥土里的目的是什么？</b>",
                        "display": "为了不容易被天敌发现它的卵",
                        "accept_keywords": [["天敌", "敌人", "吃", "伤害", "保护", "隐藏", "藏"], ["发现", "吃", "伤害", "保护", "卵", "安全"]],
                        "hint": "提示：想想把卵藏在泥土里可以避免什么？（关键词：天敌、发现、保护卵）",
                        "solution": "为了不容易被天敌发现它的卵（以保护卵免受天敌吃掉或伤害）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 20 (S24: 练习二 C 连一连 · D 分类) =====================
    {
        "page": 20,
        "module": "m3",
        "title": "第 20 页 · 练习二：动物幼儿配对与分类（C、D）",
        "sections": [
            {
                "code": "C",
                "title": "认一认。把动物与其幼儿画线连一连。[SP4.1.6 TP5]",
                "skill": "配对动物与其幼儿",
                "questions": [
                    {
                        "id": "s2sc2t4-p20-C1",
                        "num": "1–4",
                        "type": "matching",
                        "prompt": "把左侧的动物（1–4）与右侧对应的幼儿（P–S）连一连：",
                        "left": ["1. 🐭 老鼠", "2. 🦟 蚊子", "3. 🐸 青蛙", "4. 🦧 人猿（红毛猩猩）"],
                        "right": ["P. 🪱 孑孓", "Q. 🐟 蝌蚪", "R. 🦧 小人猿", "S. 🐭 小老鼠"],
                        "answers": [3, 0, 1, 2],
                        "solution": "1. 老鼠 → S（小老鼠）；2. 蚊子 → P（孑孓）；3. 青蛙 → Q（蝌蚪）；4. 人猿 → R（小人猿）。",
                    },
                ],
            },
            {
                "code": "D",
                "title": "把以上的幼儿分类。在空格里填写代表幼儿的英文字母。[i-THINK]",
                "skill": "将幼儿按与妈妈是否相似分类",
                "questions": [
                    {
                        "id": "s2sc2t4-p20-D1",
                        "num": "1–2",
                        "type": "classify",
                        "prompt": "将 C 项中的 4 种幼儿（P、Q、R、S）按与妈妈长得相似或不相似分类：",
                        "items": ["P（孑孓）", "Q（蝌蚪）", "R（小人猿）", "S（小老鼠）"],
                        "groups": [
                            {"id": "sim", "label": "1. 幼儿与妈妈长得相似", "answers": ["R（小人猿）", "S（小老鼠）"]},
                            {"id": "diff", "label": "2. 幼儿与妈妈长得不相似", "answers": ["P（孑孓）", "Q（蝌蚪）"]},
                        ],
                        "solution": "1. 幼儿与妈妈长得相似：R、S；2. 幼儿与妈妈长得不相似：P、Q。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 21 (S25: 评估 4 A 1-4) =====================
    {
        "page": 21,
        "module": "m4",
        "title": "第 21 页 · 评估 4（A 选择题 1–4）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。（第 1–4 题）",
                "skill": "动物繁殖与成长单元评估",
                "questions": [
                    {
                        "id": "s2sc2t4-p21-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "🐢 下图显示一种动物（<b>海龟</b>）。哪项有关上图动物的说明是正确的？",
                        "options": ["A 胎生动物", "B 会照顾幼儿", "C 一次只产下一个卵", "D 一次产下大量的卵"],
                        "answer": "D 一次产下大量的卵",
                        "solution": "海龟是卵生动物，不会照顾幼儿，一次会产下大量的卵。答案：D。",
                    },
                    {
                        "id": "s2sc2t4-p21-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": (
                            "下图显示两种卵生动物：<b>P（鸡）</b>和 <b>Q（鳄鱼）</b>。[KBAT 分析]"
                            + _svg_animal_cards([("P", "🐔", "鸡"), ("Q", "🐊", "鳄鱼")], cols=2)
                            + "<br>哪项说明是正确的？"
                        ),
                        "options": ["A P 一次产下的卵较多", "B Q 一次产下的卵较多", "C P 和 Q 产卵的数量一样", "D P 和 Q 一次只产下一个卵"],
                        "answer": "B Q 一次产下的卵较多",
                        "solution": "鸡（P）一次产下 1 个卵，鳄鱼（Q）一次产下 40 至 60 个卵，所以 Q 一次产下的卵较多。答案：B。",
                    },
                    {
                        "id": "s2sc2t4-p21-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": (
                            "下图显示根据繁殖方法来分类的动物。[i-THINK]"
                            + _svg_repro_tree("动物", "卵生", "胎生", ["W", "鸭子"], ["X", "兔子"])
                            + "<br><b>W 和 X 各别是什么？</b>"
                        ),
                        "options": ["A W：甲虫 ｜ X：麻雀", "B W：老鹰 ｜ X：蚂蚁", "C W：老虎 ｜ X：犀牛", "D W：企鹅 ｜ X：斑马"],
                        "answer": "D W：企鹅 ｜ X：斑马",
                        "solution": "W 须是卵生动物（企鹅），X 须是胎生动物（斑马）。答案：D。",
                    },
                    {
                        "id": "s2sc2t4-p21-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "🐛 下图显示动物 S 的幼儿（<b>毛虫</b>）。<b>动物 S 是什么？</b>",
                        "options": ["A 🦋 蝴蝶", "B 🦟 蚊子", "C 🪰 苍蝇", "D 🪳 蟑螂"],
                        "answer": "A 🦋 蝴蝶",
                        "solution": "毛虫是蝴蝶的幼虫，因此动物 S 是蝴蝶。答案：A。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 22 (S26: 评估 4 A 5-10) =====================
    {
        "page": 22,
        "module": "m4",
        "title": "第 22 页 · 评估 4（A 选择题 5–10）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。（第 5–10 题）",
                "skill": "动物成长变化与护幼方式评估",
                "questions": [
                    {
                        "id": "s2sc2t4-p22-A5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "🐣 下图显示一种动物的幼儿（<b>小鸡</b>）。它成长后会有什么变化？",
                        "options": ["A 体型变大", "B 体重减少", "C 体重保持不变", "D 外形不断地改变"],
                        "answer": "A 体型变大",
                        "solution": "小鸡长得与妈妈相似，成长后体型会变大、体重会增加。答案：A。",
                    },
                    {
                        "id": "s2sc2t4-p22-A6",
                        "num": "6",
                        "type": "choice",
                        "prompt": (
                            "下图显示一种动物（苍蝇）的生命周期："
                            + _svg_lifecycle_4("生命周期", "P (成虫苍蝇)", "卵", "蛆 (幼虫)", "Q (椭圆形蛹)")
                            + "<br><b>阶段 P 和 Q 是什么？</b>"
                        ),
                        "options": ["A P：蛹 ｜ Q：蛆", "B P：蛆 ｜ Q：毛虫", "C P：蚊子 ｜ Q：蛹", "D P：苍蝇 ｜ Q：蛹"],
                        "answer": "D P：苍蝇 ｜ Q：蛹",
                        "solution": "图中是苍蝇的生命周期，P 是成虫苍蝇，Q 是蛹。答案：D。",
                    },
                    {
                        "id": "s2sc2t4-p22-A7",
                        "num": "7",
                        "type": "choice",
                        "prompt": "🐱 <b>猫</b> 和 🐬 <b>海豚</b>：[KBAT 分析]<br>哪项有关这两种动物的说明是正确的？",
                        "options": ["A 不会照顾幼儿", "B 直接产下幼儿", "C 一次产下一个卵", "D 幼儿长得不像妈妈"],
                        "answer": "B 直接产下幼儿",
                        "solution": "猫和海豚都是胎生动物，会直接产下幼儿，且幼儿长得像妈妈。答案：B。",
                    },
                    {
                        "id": "s2sc2t4-p22-A8",
                        "num": "8",
                        "type": "choice",
                        "prompt": "哪种动物的幼儿与父母长得<b>不相似</b>？",
                        "options": ["A 🦗 蚱蜢", "B 🦓 斑马", "C 🐞 瓢虫", "D 🐐 山羊"],
                        "answer": "C 🐞 瓢虫",
                        "solution": "瓢虫经历完全变态（卵→幼虫→蛹→瓢虫），幼虫与父母长得不相似；蚱蜢、斑马、山羊的幼儿都与父母相似。答案：C。",
                    },
                    {
                        "id": "s2sc2t4-p22-A9",
                        "num": "9",
                        "type": "choice",
                        "prompt": "🦘 下图显示一种动物 M（<b>袋鼠</b>）。动物 M 用什么方法来照顾后代？",
                        "options": ["A 孵卵", "B 把卵产在泥土里", "C 把幼儿藏在嘴里", "D 把幼儿藏在育儿袋"],
                        "answer": "D 把幼儿藏在育儿袋",
                        "solution": "袋鼠会把幼儿藏在育儿袋里照顾和保护。答案：D。",
                    },
                    {
                        "id": "s2sc2t4-p22-A10",
                        "num": "10",
                        "type": "choice",
                        "prompt": "哪种动物的卵被<b>黏液</b>包裹着？",
                        "options": ["A 🦆 鸭", "B 🐔 鸡", "C 🐧 企鹅", "D 🐸 青蛙"],
                        "answer": "D 🐸 青蛙",
                        "solution": "青蛙产下的卵外有一层黏液包裹着，可保护卵。答案：D。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 23 (S27: 评估 4 B 1 蚊子生命周期) =====================
    {
        "page": 23,
        "module": "m4",
        "title": "第 23 页 · 评估 4（B 1 蚊子的生命周期）",
        "sections": [
            {
                "code": "B1",
                "title": "回答以下的问题。1. 下图显示蚊子的生命周期。P 是蚊子的幼虫。",
                "skill": "蚊子生命周期与大量产卵原因",
                "stimulus": _svg_lifecycle_4("蚊子的生命周期", "🦟 蚊子", "蛹 (右下方)", "P (蚊子的幼虫)", "卵 (左上方)"),
                "questions": [
                    {
                        "id": "s2sc2t4-p23-B1a",
                        "num": "1(a)",
                        "type": "choice",
                        "prompt": "圈出 <b>P</b> 的名称。",
                        "options": ["蛹", "蝌蚪", "孑孓"],
                        "answer": "孑孓",
                        "solution": "蚊子的幼虫称为孑孓。",
                    },
                    {
                        "id": "s2sc2t4-p23-B1b",
                        "num": "1(b)",
                        "type": "inline_choice",
                        "prompt": "在正确的答案下画线：",
                        "segments": [
                            "P 的外形特征会随着（",
                            {"options": ["环境", "成长"], "answer": "成长"},
                            "）而改变。",
                        ],
                        "solution": "孑孓的外形特征会随着成长而改变，逐渐变成蛹和蚊子。",
                    },
                    {
                        "id": "s2sc2t4-p23-B1ci",
                        "num": "1(c)(i)",
                        "type": "choice",
                        "prompt": "蚊子一次产下大量的卵。为什么蚊子必须产下大量的卵？",
                        "options": ["为其他生物提供食物。", "增加幼儿的生存机会。"],
                        "answer": "增加幼儿的生存机会。",
                        "solution": "蚊子不会照顾卵和幼儿，产下大量的卵可以增加幼儿的生存机会。",
                    },
                    {
                        "id": "s2sc2t4-p23-B1cii",
                        "num": "1(c)(ii)",
                        "type": "multi_text",
                        "prompt": "写出<b>两个</b>会产下大量的卵的动物例子：[KBAT 应用]",
                        "fields": [
                            {
                                "label": "例子 1",
                                "display": "蜜蜂",
                                "answers": ["蜜蜂", "海龟", "青蛙", "鱼", "金鱼", "蝴蝶", "苍蝇", "蚂蚁", "蜗牛", "鳄鱼", "螃蟹", "虾", "蜻蜓", "蚱蜢", "乌龟", "蚊子", "蟑螂"],
                            },
                            {
                                "label": "例子 2",
                                "display": "海龟",
                                "answers": ["海龟", "蜜蜂", "青蛙", "鱼", "金鱼", "蝴蝶", "苍蝇", "蚂蚁", "蜗牛", "鳄鱼", "螃蟹", "虾", "蜻蜓", "蚱蜢", "乌龟", "蚊子", "蟑螂"],
                            },
                        ],
                        "solution": "参考答案：蜜蜂、海龟（也接受青蛙、鱼、蝴蝶、苍蝇、鳄鱼、蚂蚁、蜗牛、螃蟹、虾等合理答案）。",
                    },
                    {
                        "id": "s2sc2t4-p23-B1d",
                        "num": "1(d)",
                        "type": "multi_text",
                        "prompt": "在空格里填写正确的答案，以显示蚊子经历的成长过程：[i-THINK]<br><b>[ ① ] → 幼虫 → [ ② ] → 成虫</b>",
                        "fields": [
                            {"label": "第 1 阶段（①）", "answers": ["卵"]},
                            {"label": "第 3 阶段（②）", "answers": ["蛹"]},
                        ],
                        "solution": "蚊子经历的成长过程：卵 → 幼虫 → 蛹 → 成虫。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 24 (S28: 评估 4 B 2 蝴蝶生命周期) =====================
    {
        "page": 24,
        "module": "m4",
        "title": "第 24 页 · 评估 4（B 2 蝴蝶的生命周期）",
        "sections": [
            {
                "code": "B2",
                "title": "2. 下图显示蝴蝶的生命周期。R 和 S 各别代表不同的成长阶段。",
                "skill": "分析蝴蝶生命周期与同类动物比较",
                "stimulus": _svg_lifecycle_4("蝴蝶的生命周期", "卵", "R (叶上的毛虫)", "S (枝上的蛹)", "🦋 蝴蝶", accent="#7c3aed"),
                "questions": [
                    {
                        "id": "s2sc2t4-p24-B2a",
                        "num": "2(a)",
                        "type": "multi_select",
                        "prompt": "哪些有关 <b>R</b> 的说明是正确的？（选出所有正确答案）",
                        "options": ["R 代表毛虫。", "R 是蝴蝶的幼儿。", "R 长得与妈妈相似。"],
                        "answers": ["R 代表毛虫。", "R 是蝴蝶的幼儿。"],
                        "solution": "R 代表毛虫，是蝴蝶的幼儿（幼虫），但长得与妈妈不相似。",
                    },
                    {
                        "id": "s2sc2t4-p24-B2b",
                        "num": "2(b)",
                        "type": "choice",
                        "prompt": "<b>S</b> 是什么？圈出正确的答案。",
                        "options": ["蚕", "蛹", "孑孓"],
                        "answer": "蛹",
                        "solution": "S 是毛虫化成的蛹。",
                    },
                    {
                        "id": "s2sc2t4-p24-B2c",
                        "num": "2(c)",
                        "type": "inline_choice",
                        "prompt": "在正确的答案下画线：",
                        "segments": [
                            "蝴蝶幼儿的外形（",
                            {"options": ["会", "不会"], "answer": "会"},
                            "）随着成长而改变。",
                        ],
                        "solution": "蝴蝶幼儿（毛虫）的外形会随着成长而改变，最后变成蝴蝶。",
                    },
                    {
                        "id": "s2sc2t4-p24-B2d",
                        "num": "2(d)",
                        "type": "choice",
                        "prompt": "哪种动物的生命周期与蝴蝶相似？（经历卵 → 幼虫 → 蛹 → 成虫四个阶段）",
                        "options": ["M（🐣 小鸡）", "N（🐞 瓢虫）"],
                        "answer": "N（🐞 瓢虫）",
                        "solution": "瓢虫（N）与蝴蝶一样，生命周期经历四个阶段且幼虫与成虫不相似；小鸡（M）与母鸡相似。答案：N。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 25 (S29: 评估 4 B 3 动物 W/X/Y) =====================
    {
        "page": 25,
        "module": "m4",
        "title": "第 25 页 · 评估 4（B 3 动物 W、X、Y 综合题）",
        "sections": [
            {
                "code": "B3",
                "title": "3. 下图显示三种动物：动物 W（鸡）、动物 X（袋鼠）、动物 Y（小丑鱼）。",
                "skill": "综合应用繁殖方式、产卵量与护幼知识",
                "stimulus": _svg_animal_cards([("W", "🐔", "动物 W（鸡）"), ("X", "🦘", "动物 X（袋鼠）"), ("Y", "🐠", "动物 Y（鱼）")], cols=3),
                "questions": [
                    {
                        "id": "s2sc2t4-p25-B3a",
                        "num": "3(a)",
                        "type": "text",
                        "prompt": "根据上图，哪种动物是<b>胎生</b>的？",
                        "display": "动物 X",
                        "answers": ["动物 X", "动物X", "X", "袋鼠"],
                        "solution": "动物 X（袋鼠）是胎生动物；鸡（W）和鱼（Y）都是卵生动物。",
                    },
                    {
                        "id": "s2sc2t4-p25-B3bi",
                        "num": "3(b)(i)",
                        "type": "text",
                        "prompt": "比较上图中的卵生动物（W 和 Y），哪种动物<b>产卵的数量较少</b>？",
                        "display": "动物 W",
                        "answers": ["动物 W", "动物W", "W", "鸡"],
                        "solution": "动物 W（鸡）产卵的数量比鱼（Y）少。",
                    },
                    {
                        "id": "s2sc2t4-p25-B3bii",
                        "num": "3(b)(ii)",
                        "type": "choice",
                        "prompt": "该动物（鸡）每次产下多少个卵？圈出正确的答案。",
                        "options": ["1 个", "10 个", "100 个"],
                        "answer": "1 个",
                        "solution": "母鸡每次产下 1 个卵。",
                    },
                    {
                        "id": "s2sc2t4-p25-B3c",
                        "num": "3(c)",
                        "type": "inline_choice",
                        "prompt": "完成以下说明，在正确的答案下画线：",
                        "segments": [
                            "动物（",
                            {"options": ["W", "X", "Y"], "answer": "X"},
                            "）把幼儿藏在育儿袋里。",
                        ],
                        "solution": "袋鼠（动物 X）把幼儿藏在育儿袋里照顾。",
                    },
                    {
                        "id": "s2sc2t4-p25-B3d",
                        "num": "3(d)",
                        "type": "choice",
                        "prompt": "根据以下的资料，选出正确的动物：<br><em>“我一次只可产下一个卵。我会孵卵及照顾幼儿。我是谁？”</em>",
                        "options": ["鳄鱼", "蜗牛", "企鹅"],
                        "answer": "企鹅",
                        "solution": "企鹅一次只产下 1 个卵，并且会孵卵及照顾幼儿。鳄鱼和蜗牛产卵较多且不孵卵。答案：企鹅。",
                    },
                ],
            },
        ],
    },
]


def verify():
    """Verify structural integrity and official answer key accuracy for S2 SC V2 Topic 4."""
    assert META["subject"] == "SC", "Subject MUST be 'SC'"
    assert META["volume"] == "V2"
    assert len(PAGES) == 25, f"Expected 25 pages, got {len(PAGES)}"
    page_nums = [p["page"] for p in PAGES]
    assert page_nums == list(range(1, 26)), f"Non-contiguous pages: {page_nums}"

    qmap = {}
    for p in PAGES:
        assert p["sections"], f"Page {p['page']} has no sections"
        for s in p["sections"]:
            assert s["questions"], f"Page {p['page']} section {s['code']} has no questions"
            for q in s["questions"]:
                qid = q["id"]
                assert qid not in qmap, f"Duplicate QID: {qid}"
                assert q.get("prompt"), f"Empty prompt in {qid}"
                assert q.get("solution"), f"Empty solution in {qid}"
                qmap[qid] = q

    # Official answer-key verification assertions across all 4 modules
    assert qmap["s2sc2t4-p1-A1"]["answer"] == "卵生"
    assert qmap["s2sc2t4-p1-A2"]["answer"] == "胎生"
    assert qmap["s2sc2t4-p2-C4"]["answer"] == "多"
    assert qmap["s2sc2t4-p3-A1"]["answer"] == ["R", "P", "Q"]
    assert qmap["s2sc2t4-p3-A2"]["answer"] == ["X", "Z", "Y"]
    assert [it["answer"] for it in qmap["s2sc2t4-p3-B1"]["items"]] == ["蛹", "幼虫", "卵", "卵", "蝌蚪"]
    assert qmap["s2sc2t4-p5-A2"]["answer"] == "C R → P → Q"
    assert qmap["s2sc2t4-p6-B1"]["answer"].startswith("(b)")
    assert qmap["s2sc2t4-p11-E1"]["answer"] == ["P", "R", "Q", "S"]
    assert qmap["s2sc2t4-p11-E2"]["answer"] == ["L", "M", "K", "J"]
    assert qmap["s2sc2t4-p12-E3"]["answer"] == ["Q", "P", "S", "R"]
    assert [it["answer"] for it in qmap["s2sc2t4-p14-H1"]["items"]] == ["T", "P", "U", "R", "S", "Q"]
    assert qmap["s2sc2t4-p15-I2"]["answer"] == ["R", "P", "S", "Q"]
    assert set(qmap["s2sc2t4-p18-C0"]["answers"]) == {"C 小鸟", "E 蝴蝶", "H 长颈鹿", "L 兔子"}
    assert set(qmap["s2sc2t4-p18-C1"]["answers"]) == {"A 海龟", "B 鱼", "E 蝴蝶"}
    assert set(qmap["s2sc2t4-p18-C2"]["answers"]) == {"H 长颈鹿", "J 大象", "K 马"}
    assert set(qmap["s2sc2t4-p18-C3"]["answers"]) == {"G 老鼠", "I 猫", "L 兔子"}
    assert qmap["s2sc2t4-p21-A1"]["answer"].startswith("D")
    assert qmap["s2sc2t4-p22-A8"]["answer"].startswith("C")
    assert qmap["s2sc2t4-p23-B1a"]["answer"] == "孑孓"
    assert qmap["s2sc2t4-p24-B2d"]["answer"].startswith("N")
    assert qmap["s2sc2t4-p25-B3d"]["answer"] == "企鹅"
    print(f"[OK] data_s2_sc_v2_t4 verified: {len(PAGES)} pages, {len(qmap)} questions.")


if __name__ == "__main__":
    verify()
