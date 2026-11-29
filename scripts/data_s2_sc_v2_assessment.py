# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 SC V2 Assessment: V2 评审（复习 2 + 每月评估 2 & 3，共 18 页）."""


def _svg_cards(cards, cols=3, accent="#2563eb"):
    """Draw clean labeled visual reference cards."""
    w_card = 122
    h_card = 80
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
            f'<rect x="{x + 6}" y="{y + 6}" width="26" height="20" rx="6" fill="{accent}"/>'
            f'<text x="{x + 19}" y="{y + 20}" font-size="11.5" font-weight="800" fill="#ffffff" text-anchor="middle">{tag}</text>'
            f'<text x="{x + w_card / 2:.1f}" y="{y + 44}" font-size="22" text-anchor="middle">{icon}</text>'
            f'<text x="{x + w_card / 2:.1f}" y="{y + 68}" font-size="11.5" font-weight="700" fill="#1e293b" text-anchor="middle">{name}</text>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w} {total_h}" '
        f'class="wb-svg" style="max-width:{min(520, total_w)}px;" aria-label="图示参考">{"".join(elems)}</svg>'
    )


def _svg_family_tree_keying():
    """Draw Ke Ying's 3-generation heredity chart for Page 2 B."""
    def _person(x, y, name, skin, hair, eyes):
        bg = "#d6c5b3" if skin == "深" else "#fffbeb"
        return (
            f'<rect x="{x}" y="{y}" width="102" height="54" rx="8" fill="{bg}" stroke="#64748b" stroke-width="1.5"/>'
            f'<text x="{x + 51}" y="{y + 18}" font-size="12" font-weight="900" fill="#0f172a" text-anchor="middle">{name}</text>'
            f'<text x="{x + 51}" y="{y + 33}" font-size="10" font-weight="700" fill="#334155" text-anchor="middle">肤:{skin} · {hair}</text>'
            f'<text x="{x + 51}" y="{y + 47}" font-size="10" font-weight="700" fill="#1d4ed8" text-anchor="middle">{eyes}</text>'
        )

    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 222" class="wb-svg" style="max-width:460px;" aria-label="可莹家族遗传图">'
        # Grandparents
        + _person(10, 6, "祖父", "深", "直发", "大眼睛")
        + _person(122, 6, "祖母", "浅", "直发", "大眼睛")
        + _person(236, 6, "外祖父", "浅", "直发", "大眼睛")
        + _person(348, 6, "外祖母", "浅", "直发", "小眼睛")
        # Connectors gen 1 -> gen 2
        + '<path d="M61,60 L61,72 L173,72 L173,60 M117,72 L117,82 M61,82 L173,82 M61,82 L61,88 M173,82 L173,88" stroke="#475569" stroke-width="1.8" fill="none"/>'
        + '<path d="M287,60 L287,72 L399,72 L399,60 M343,72 L343,82 M287,82 L399,82 M287,82 L287,88 M399,82 L399,88" stroke="#475569" stroke-width="1.8" fill="none"/>'
        # Parents & aunts/uncles
        + _person(10, 88, "姑妈", "浅", "直发", "大眼睛")
        + _person(122, 88, "父亲", "浅", "直发", "大眼睛")
        + _person(236, 88, "母亲", "浅", "卷发", "小眼睛")
        + _person(348, 88, "舅舅", "浅", "直发", "小眼睛")
        # Connectors gen 2 -> gen 3
        + '<path d="M173,142 L173,154 L287,154 L287,142 M230,154 L230,164" stroke="#475569" stroke-width="2" fill="none"/>'
        # Ke Ying
        + _person(179, 164, "可莹", "深", "直发", "小眼睛")
        + '</svg>'
    )


def _svg_lifecycle_4(title, top_lbl, right_lbl, bottom_lbl, left_lbl, accent="#2563eb"):
    """Draw a 4-stage clockwise lifecycle diagram."""
    mid = abs(hash((title, top_lbl, right_lbl))) % 99999
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 220" class="wb-svg" style="max-width:340px;" aria-label="{title}">'
        f'<defs><marker id="a-{mid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M0,1 L9,5 L0,9 Z" fill="{accent}"/></marker></defs>'
        f'<rect x="115" y="92" width="130" height="36" rx="18" fill="#eff6ff" stroke="{accent}" stroke-width="2"/>'
        f'<text x="180" y="115" font-size="13" font-weight="800" fill="#1e3a8a" text-anchor="middle">{title}</text>'
        f'<rect x="120" y="12" width="120" height="44" rx="10" fill="#ffffff" stroke="#334155" stroke-width="2"/>'
        f'<text x="180" y="39" font-size="13" font-weight="800" fill="#0f172a" text-anchor="middle">{top_lbl}</text>'
        f'<rect x="250" y="88" width="102" height="44" rx="10" fill="#ffffff" stroke="#334155" stroke-width="2"/>'
        f'<text x="301" y="115" font-size="13" font-weight="800" fill="#0f172a" text-anchor="middle">{right_lbl}</text>'
        f'<rect x="120" y="164" width="120" height="44" rx="10" fill="#ffffff" stroke="#334155" stroke-width="2"/>'
        f'<text x="180" y="191" font-size="13" font-weight="800" fill="#0f172a" text-anchor="middle">{bottom_lbl}</text>'
        f'<rect x="8" y="88" width="102" height="44" rx="10" fill="#ffffff" stroke="#334155" stroke-width="2"/>'
        f'<text x="59" y="115" font-size="13" font-weight="800" fill="#0f172a" text-anchor="middle">{left_lbl}</text>'
        f'<path d="M242,36 Q296,42 301,82" fill="none" stroke="{accent}" stroke-width="2.4" marker-end="url(#a-{mid})"/>'
        f'<path d="M301,136 Q296,176 244,184" fill="none" stroke="{accent}" stroke-width="2.4" marker-end="url(#a-{mid})"/>'
        f'<path d="M118,184 Q64,176 59,138" fill="none" stroke="{accent}" stroke-width="2.4" marker-end="url(#a-{mid})"/>'
        f'<path d="M59,84 Q64,42 116,36" fill="none" stroke="{accent}" stroke-width="2.4" marker-end="url(#a-{mid})"/>'
        f'</svg>'
    )


def _svg_lili_family():
    """Draw Lili & family traits for Page 7 H1."""
    members = [
        ("丽丽", "深肤色", "卷发", "#d6c5b3"),
        ("爸爸", "浅肤色", "卷发", "#fffbeb"),
        ("妈妈", "深肤色", "直发", "#d6c5b3"),
        ("外公", "深肤色", "直发", "#d6c5b3"),
    ]
    elems = []
    for idx, (name, skin, hair, bg) in enumerate(members):
        x = 8 + idx * 106
        elems.append(
            f'<rect x="{x}" y="8" width="98" height="78" rx="10" fill="{bg}" stroke="#64748b" stroke-width="1.6"/>'
            f'<text x="{x + 49}" y="30" font-size="13.5" font-weight="900" fill="#0f172a" text-anchor="middle">{name}</text>'
            f'<text x="{x + 49}" y="52" font-size="11.5" font-weight="800" fill="#334155" text-anchor="middle">肤色：{skin}</text>'
            f'<text x="{x + 49}" y="72" font-size="11.5" font-weight="800" fill="#1d4ed8" text-anchor="middle">头发：{hair}</text>'
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 432 94" class="wb-svg" '
        'style="max-width:432px;" aria-label="丽丽与家人遗传特征图">' + "".join(elems) + "</svg>"
    )


def _svg_glass_vs_wood_box():
    """Draw glass box P vs wooden box Q experiment for Page 18 F."""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 132" class="wb-svg" style="max-width:380px;" aria-label="玻璃箱 P 与木箱 Q 实验对比图">'
        # P: glass box
        '<rect x="14" y="10" width="166" height="112" rx="10" fill="#eff6ff" stroke="#3b82f6" stroke-width="2" stroke-dasharray="6,3"/>'
        '<text x="97" y="29" font-size="12.5" font-weight="900" fill="#1d4ed8" text-anchor="middle">P · 透明玻璃箱（透光）</text>'
        '<text x="97" y="68" font-size="30" text-anchor="middle">🪴</text>'
        '<text x="97" y="96" font-size="11.5" font-weight="700" fill="#1e293b" text-anchor="middle">湿泥土 · 有阳光</text>'
        '<text x="97" y="114" font-size="11" font-weight="700" fill="#059669" text-anchor="middle">☀️ 光线可穿透</text>'
        # Q: wooden box
        '<rect x="200" y="10" width="166" height="112" rx="10" fill="#fef3c7" stroke="#92400e" stroke-width="2.2"/>'
        '<text x="283" y="29" font-size="12.5" font-weight="900" fill="#92400e" text-anchor="middle">Q · 不透明木箱（遮光）</text>'
        '<text x="283" y="68" font-size="30" text-anchor="middle">🪴</text>'
        '<text x="283" y="96" font-size="11.5" font-weight="700" fill="#1e293b" text-anchor="middle">湿泥土 · 无阳光</text>'
        '<text x="283" y="114" font-size="11" font-weight="700" fill="#dc2626" text-anchor="middle">🚫 阻挡阳光</text>'
        '</svg>'
    )


META = {
    "id": "s2-sc-v2-assessment",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "SC",
    "subject_zh": "科学",
    "volume": "V2",
    "topic_num": 6,
    "ui_lang": "zh",
    "title_zh": "V2 评审：人类、动物与植物综合评估",
    "title_en": "V2 Assessment: Humans, Animals & Plants",
    "subtitle": "CW Tuition Centre · S2 SC V2 完整评审练习册（第 1–18 页 · 复习 2 + 每月评估 2（动物）+ 每月评估 3（植物））",
    "accent": "#2563eb",
    "accent_dark": "#1d4ed8",
    "accent_soft": "#eff6ff",
    "drive_source_url": "https://drive.google.com/file/d/1ELfCrzuR0nIsDcYl3SbYP2exBrXvxier/view",
    "lab_type": "s2_sc_lab",
    "lab_config": {
        "title": "V2 评审总复习 · 人类、动物与植物核心思维导图",
        "cards": [
            {
                "group": "人类成长与遗传",
                "icon": "🧬",
                "term": "人类的成长变化与遗传特征",
                "summary": "人类以产下幼儿（胎生）方式繁殖，成长时体型、身高和体重都会增加；同龄人之间存在成长差异。孩子会遗传父母或祖辈的肤色、头发类型、虹膜颜色等特征。",
                "example": "可莹的深肤色遗传自祖父，直发遗传自父亲，小眼睛遗传自母亲与外祖母。",
            },
            {
                "group": "动物繁殖与护幼",
                "icon": "🐣",
                "term": "卵生 vs 胎生与后代数量",
                "summary": "卵生动物（鸡、鸭、青蛙、甲虫、蝴蝶）产卵；胎生动物（猫、牛、鲸鱼、袋鼠、熊猫）产下幼儿。产卵多的动物通常不照顾卵，靠大量产卵增加幼儿生存机会。",
                "example": "老鼠一次产下大量幼儿，袋鼠每次只产下 1 只幼儿并放在育儿袋中保护；大象群居驱赶敌人。",
            },
            {
                "group": "动物生命周期",
                "icon": "🦋",
                "term": "四阶段生命周期与外形变化",
                "summary": "蝴蝶、蚊子、苍蝇、飞蛾、瓢虫等经历 4 个阶段（卵 → 幼虫 → 蛹 → 成虫），幼儿与妈妈长得不相似；鸡、马来貘、兔子、牛的幼儿则与妈妈相似。",
                "example": "蚊子：卵 → 孑孓 → 蛹 → 蚊子；青蛙：卵 → 蝌蚪 → 青蛙。",
            },
            {
                "group": "植物的重要性",
                "icon": "🌳",
                "term": "植物对人类和动物的价值",
                "summary": "植物提供食物、氧气、庇护所、草药以及制作家具等产品的原材料，维持地球上人类与动物的生存。",
                "example": "大树为猴子和小鸟提供庇护所；草是牛的主要食物；草药可治病。",
            },
            {
                "group": "种子发芽与植物生长",
                "icon": "🌱",
                "term": "发芽需求 vs 植物生长需求",
                "summary": "种子发芽需要水、空气、适中的温度（真空包装、冷冻格、烤炉、食油中均不能发芽）；植物继续生长需要水、空气和阳光，成长过程为：发芽 → 幼苗 → 开花 → 结果。",
                "example": "玻璃箱里的植物能获得阳光继续生长，不透明木箱里的植物缺阳光会枯萎。",
            },
        ],
        "classify": {
            "title": "V2 跨单元综合分类挑战：胎生动物 vs 卵生动物",
            "instruction": "先点击目标分类箱，再点击下方动物卡片完成分类（注意海洋哺乳动物和昆虫哦）！",
            "groups": [
                {"id": "vivip", "label": "🍼 胎生动物（产下幼儿）", "color": "#2563eb"},
                {"id": "ovip", "label": "🥚 卵生动物（产卵）", "color": "#059669"},
            ],
            "items": [
                {"label": "🐋 鲸鱼", "group": "vivip"},
                {"label": "🐼 熊猫", "group": "vivip"},
                {"label": "🦘 袋鼠", "group": "vivip"},
                {"label": "🐾 马来貘", "group": "vivip"},
                {"label": "🦁 狮子", "group": "vivip"},
                {"label": "🪲 甲虫", "group": "ovip"},
                {"label": "🦅 老鹰", "group": "ovip"},
                {"label": "🐸 青蛙", "group": "ovip"},
                {"label": "🦋 蝴蝶", "group": "ovip"},
                {"label": "🐌 蜗牛", "group": "ovip"},
            ],
        },
        "experiment": {
            "title": "V2 评估必考实验速览台",
            "prompt": "点击切换评审高频考点实验，快速掌握实验现象与满分结论！",
            "cases": [
                {
                    "label": "📦 玻璃箱 P vs 木箱 Q",
                    "icon": "☀️",
                    "status": "ok",
                    "result": "2 个星期后，玻璃箱（P）里的植物继续生长；木箱（Q）里的植物枯萎。",
                    "conclusion": "玻璃箱透光让植物获得足够阳光，证明植物需要阳光才能生存。",
                },
                {
                    "label": "🛍️ 真空包装凤仙花种子",
                    "icon": "🫘",
                    "status": "err",
                    "result": "一个星期后，真空包装袋里的凤仙花种子没有发芽。",
                    "conclusion": "真空包装袋内缺少空气和水，种子无法发芽。",
                },
                {
                    "label": "🔥 烤炉 / ❄️ 冷冻格 / 🛢️ 食油",
                    "icon": "🌡️",
                    "status": "warn",
                    "result": "放进烤炉（太热）、冷冻格（太冷且干）或浸在食油（缺空气与水）中的绿豆都不会发芽。",
                    "conclusion": "只有湿棉花或湿泥土在室温敞口条件下，绿豆同时具备水、空气和适中温度才会发芽。",
                },
                {
                    "label": "🐘 动物保护后代的智慧",
                    "icon": "🐘",
                    "status": "ok",
                    "result": "大象聚在一起生活驱赶敌人；大鸟把卵产在高处避免猛兽吞食；蜗牛把卵藏在隐蔽处避免被天敌发现。",
                    "conclusion": "动物通过不同的护卵与护幼策略保护下一代，确保物种延续！",
                },
            ],
        },
    },
    "modules": [
        {"id": "m1", "label": "Module 1 · 复习 2：人类与动物（第 1–8 页）", "pages": [1, 2, 3, 4, 5, 6, 7, 8]},
        {"id": "m2", "label": "Module 2 · 每月评估 2：单元 4 动物（第 9–13 页）", "pages": [9, 10, 11, 12, 13]},
        {"id": "m3", "label": "Module 3 · 每月评估 3：单元 5 植物（第 14–18 页）", "pages": [14, 15, 16, 17, 18]},
    ],
}

PAGES = [
    # ===================== PAGE 1 (S02: 复习 2 A 1-3 人类繁殖与成长) =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 复习 2：人类的繁殖与成长（A 1–3）",
        "sections": [
            {
                "code": "A",
                "title": "把正确的答案圈起来，以完成说明。",
                "skill": "掌握人类繁殖方式、成长变化与个体成长差异",
                "questions": [
                    {
                        "id": "s2sc2as-p1-A1",
                        "num": "1",
                        "type": "inline_choice",
                        "prompt": "🤰 观察怀孕妈妈的图，完成说明：",
                        "segments": [
                            "人类以产下（",
                            {"options": ["卵", "幼儿"], "answer": "幼儿"},
                            "）的方法繁殖。",
                        ],
                        "solution": "人类属于胎生，以产下幼儿的方法繁殖。",
                    },
                    {
                        "id": "s2sc2as-p1-A2a",
                        "num": "2(a)",
                        "type": "inline_choice",
                        "prompt": "👶 → 👧 → 👩 观察从婴儿到幼童再到少女的成长过程：[i-THINK]",
                        "segments": [
                            "人类的体型会随着成长而变（",
                            {"options": ["大", "小"], "answer": "大"},
                            "）。",
                        ],
                        "solution": "随着成长，人类的体型会逐渐变大。",
                    },
                    {
                        "id": "s2sc2as-p1-A2b",
                        "num": "2(b)",
                        "type": "inline_choice",
                        "prompt": "根据同一成长过程图，完成说明：",
                        "segments": [
                            "在成长过程中，人类的体型、身高和体重都会（",
                            {"options": ["增加", "减少"], "answer": "增加"},
                            "）。",
                        ],
                        "solution": "人类成长时，体型、身高和体重都会不断增加。",
                    },
                    {
                        "id": "s2sc2as-p1-A3",
                        "num": "3",
                        "type": "inline_choice",
                        "prompt": "👧👧👧👧 图中四位年龄相同的小女孩高矮胖瘦各不相同：",
                        "segments": [
                            "年龄相同的人的身高和体重会不同，是因为人的成长是（",
                            {"options": ["有", "没有"], "answer": "有"},
                            "）差异的。",
                        ],
                        "solution": "即使年龄相同，每个人的身高和体重也可能不同，因为人的成长是有差异的。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 2 (S03: 复习 2 B 1-4 可莹家族遗传图) =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 复习 2：人类的遗传（B 1–4）",
        "sections": [
            {
                "code": "B",
                "title": "根据下图，把答案圈起来。",
                "skill": "分析三代家族图谱并判断遗传特征来源",
                "stimulus": _svg_family_tree_keying(),
                "questions": [
                    {
                        "id": "s2sc2as-p2-B1",
                        "num": "1",
                        "type": "inline_choice",
                        "prompt": "观察可莹与祖辈、父母的肤色：",
                        "segments": [
                            "可莹的肤色较（",
                            {"options": ["深", "浅"], "answer": "深"},
                            "），遗传自（",
                            {"options": ["祖父", "父亲"], "answer": "祖父"},
                            "）。",
                        ],
                        "solution": "可莹的肤色较深，家族中只有祖父肤色较深，因此遗传自祖父。",
                    },
                    {
                        "id": "s2sc2as-p2-B2",
                        "num": "2",
                        "type": "inline_choice",
                        "prompt": "观察可莹与父母的头发类型：",
                        "segments": [
                            "可莹的头发类型是（",
                            {"options": ["卷发", "直发"], "answer": "直发"},
                            "），遗传自（",
                            {"options": ["母亲", "父亲"], "answer": "父亲"},
                            "）。",
                        ],
                        "solution": "可莹是直发，母亲是卷发而父亲是直发，因此遗传自父亲。",
                    },
                    {
                        "id": "s2sc2as-p2-B3",
                        "num": "3",
                        "type": "inline_choice",
                        "prompt": "观察可莹与外祖母、母亲及舅舅的眼睛大小：",
                        "segments": [
                            "可莹和她的母亲、舅舅及外祖母一样，都有（",
                            {"options": ["大", "小"], "answer": "小"},
                            "）眼睛。因此，这个特征可能遗传自（",
                            {"options": ["舅舅", "外祖母"], "answer": "外祖母"},
                            "）。",
                        ],
                        "solution": "可莹与外祖母、母亲和舅舅一样都是小眼睛，遗传自直系祖辈外祖母（不会遗传自旁系舅舅）。",
                    },
                    {
                        "id": "s2sc2as-p2-B4",
                        "num": "4",
                        "type": "inline_choice",
                        "prompt": "总结人类的遗传规律：",
                        "segments": [
                            "孩子会遗传父母或（",
                            {"options": ["姑妈", "祖辈"], "answer": "祖辈"},
                            "）的某些特征，如头发类型、肤色、（",
                            {"options": ["虹膜", "鞋子"], "answer": "虹膜"},
                            "）的颜色等。",
                        ],
                        "solution": "孩子会遗传父母或祖辈的某些特征，如头发类型、肤色和虹膜的颜色等。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 3 (S04: 复习 2 C 动物分类 · D 后代数量 1-4) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 复习 2：动物的繁殖方法与后代数量（C、D）",
        "sections": [
            {
                "code": "C",
                "title": "根据繁殖方法，把以下动物分类。[i-THINK]",
                "skill": "将动物分为胎生与卵生两组",
                "questions": [
                    {
                        "id": "s2sc2as-p3-C1",
                        "num": "C",
                        "type": "classify",
                        "prompt": "把 <b>猫、鸭、牛、甲虫</b> 按繁殖方法分类到“胎生”和“卵生”树状图中：",
                        "items": ["🐱 猫", "🦆 鸭", "🐄 牛", "🪲 甲虫"],
                        "groups": [
                            {"id": "vivip", "label": "胎生（2 种）", "answers": ["🐱 猫", "🐄 牛"]},
                            {"id": "ovip", "label": "卵生（2 种）", "answers": ["🦆 鸭", "🪲 甲虫"]},
                        ],
                        "solution": "胎生：猫、牛；卵生：鸭、甲虫。",
                    },
                ],
            },
            {
                "code": "D",
                "title": "看图把答案圈起来。[KBAT 分析]",
                "skill": "辨别不同胎生与卵生动物产下后代的数量",
                "questions": [
                    {
                        "id": "s2sc2as-p3-D1",
                        "num": "1",
                        "type": "inline_choice",
                        "prompt": "🐭 <b>老鼠</b>：",
                        "segments": [
                            "每次能产下（",
                            {"options": ["大量", "少量"], "answer": "大量"},
                            "）的幼儿。",
                        ],
                        "solution": "老鼠一次可产下 2 至 22 只幼儿，属于大量。",
                    },
                    {
                        "id": "s2sc2as-p3-D2",
                        "num": "2",
                        "type": "inline_choice",
                        "prompt": "🐦 <b>鸵鸟</b>：",
                        "segments": [
                            "每次能产下（",
                            {"options": ["大量", "少量"], "answer": "少量"},
                            "）的卵。",
                        ],
                        "solution": "鸵鸟每次产下少量卵（如 1 个卵），属于少量。",
                    },
                    {
                        "id": "s2sc2as-p3-D3",
                        "num": "3",
                        "type": "inline_choice",
                        "prompt": "🦘 <b>袋鼠</b>：",
                        "segments": [
                            "每次能产下（",
                            {"options": ["大量", "少量"], "answer": "少量"},
                            "）的幼儿。",
                        ],
                        "solution": "袋鼠一次通常只产下 1 只幼儿，属于少量。",
                    },
                    {
                        "id": "s2sc2as-p3-D4",
                        "num": "4",
                        "type": "inline_choice",
                        "prompt": "🐸 <b>青蛙</b>：",
                        "segments": [
                            "每次能产下（",
                            {"options": ["大量", "少量"], "answer": "大量"},
                            "）的卵。",
                        ],
                        "solution": "青蛙一次可产下 2000 至 20000 个卵，属于大量。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 4 (S05: 复习 2 E 护幼与相似性 · F 蚊子与瓢虫生命周期) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 复习 2：动物护幼、相似性与生命周期（E、F）",
        "sections": [
            {
                "code": "E",
                "title": "看图完成说明，把正确的答案圈起来。",
                "skill": "比较母鸡与蝴蝶在照顾后代和外形相似性上的异同",
                "questions": [
                    {
                        "id": "s2sc2as-p4-E1",
                        "num": "1",
                        "type": "inline_choice",
                        "prompt": "🐔 <b>母鸡</b>：",
                        "segments": [
                            "它（",
                            {"options": ["会", "不会"], "answer": "会"},
                            "）照顾卵和幼儿。<br>它的幼儿长得与妈妈（",
                            {"options": ["相似", "不相似"], "answer": "相似"},
                            "）。",
                        ],
                        "solution": "母鸡会孵卵和照顾小鸡，小鸡长得与妈妈相似。",
                    },
                    {
                        "id": "s2sc2as-p4-E2",
                        "num": "2",
                        "type": "inline_choice",
                        "prompt": "🦋 <b>蝴蝶</b>：",
                        "segments": [
                            "它（",
                            {"options": ["会", "不会"], "answer": "不会"},
                            "）照顾卵和幼儿。<br>它的幼儿长得与妈妈（",
                            {"options": ["相似", "不相似"], "answer": "不相似"},
                            "）。",
                        ],
                        "solution": "蝴蝶不会照顾卵和幼虫，毛虫长得与蝴蝶妈妈不相似。",
                    },
                ],
            },
            {
                "code": "F",
                "title": "排列及填写以下动物的生命周期。[i-THINK]",
                "skill": "掌握蚊子与瓢虫的四阶段生命周期",
                "questions": [
                    {
                        "id": "s2sc2as-p4-F1a",
                        "num": "1(a)",
                        "type": "word_bank",
                        "prompt": (
                            "观察蚊子的四个阶段图（P、Q、R、S），完成字母顺序排列："
                            + _svg_cards([("P", "🥚", "成排蚊卵"), ("Q", "🦐", "逗号形蚊蛹"), ("R", "🪱", "长条形孑孓"), ("S", "🦟", "成虫蚊子")], cols=4)
                        ),
                        "bank": ["Q", "R"],
                        "items": [
                            {"before": "蚊子的生命周期：<b>P</b> → ", "after": " →", "answer": "R"},
                            {"before": " ", "after": " → <b>S</b>", "answer": "Q"},
                        ],
                        "solution": "蚊子生命周期字母顺序：P（卵）→ R（孑孓）→ Q（蛹）→ S（蚊子）。",
                    },
                    {
                        "id": "s2sc2as-p4-F1b",
                        "num": "1(b)",
                        "type": "word_bank",
                        "prompt": "从词库（蛹、孑孓、幼虫）选出蚊子中间两个阶段的名称：",
                        "bank": ["蛹", "孑孓", "幼虫"],
                        "items": [
                            {"before": "卵 → ", "after": " →", "answer": "孑孓"},
                            {"before": " ", "after": " → 蚊子", "answer": "蛹"},
                        ],
                        "solution": "蚊子的生命周期：卵 → 孑孓 → 蛹 → 蚊子。",
                    },
                    {
                        "id": "s2sc2as-p4-F2a",
                        "num": "2(a)",
                        "type": "word_bank",
                        "prompt": (
                            "观察瓢虫的四个阶段图（V、W、X、Y），完成字母顺序排列："
                            + _svg_cards([("V", "🐞", "成虫瓢虫"), ("W", "🥚", "叶上的卵"), ("X", "🫛", "静止的蛹"), ("Y", "🐛", "六足幼虫")], cols=4)
                        ),
                        "bank": ["W", "X", "Y"],
                        "items": [
                            {"before": "瓢虫的生命周期：", "after": " →", "answer": "W"},
                            {"before": " ", "after": " →", "answer": "Y"},
                            {"before": " ", "after": " → <b>V</b>", "answer": "X"},
                        ],
                        "solution": "瓢虫生命周期字母顺序：W（卵）→ Y（幼虫）→ X（蛹）→ V（瓢虫）。",
                    },
                    {
                        "id": "s2sc2as-p4-F2b",
                        "num": "2(b)",
                        "type": "word_bank",
                        "prompt": "从词库（蛹、孑孓、幼虫）选出瓢虫中间两个阶段的名称：",
                        "bank": ["蛹", "孑孓", "幼虫"],
                        "items": [
                            {"before": "卵 → ", "after": " →", "answer": "幼虫"},
                            {"before": " ", "after": " → 瓢虫", "answer": "蛹"},
                        ],
                        "solution": "瓢虫的生命周期：卵 → 幼虫 → 蛹 → 瓢虫。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 5 (S06: 复习 2 G 1-5 选择题) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 复习 2：选择题（G 1–5）",
        "sections": [
            {
                "code": "G",
                "title": "圈出正确的答案。",
                "skill": "复习人类成长、遗传与动物繁殖分类",
                "questions": [
                    {
                        "id": "s2sc2as-p5-G1",
                        "num": "1",
                        "type": "choice",
                        "prompt": (
                            "下图显示人类的成长阶段："
                            + _svg_cards([("P", "👶", "襁褓婴儿"), ("Q", "🧑", "成年男子"), ("R", "👦", "站立少年"), ("S", "🧒", "学步幼童")], cols=4)
                            + "<br>哪项显示人类的成长过程？"
                        ),
                        "options": ["A P → Q → R → S", "B P → R → Q → S", "C P → R → S → Q", "D P → S → R → Q"],
                        "answer": "D P → S → R → Q",
                        "solution": "人类成长顺序为：婴儿（P）→ 幼童（S）→ 少年（R）→ 成年（Q）。答案：D。",
                    },
                    {
                        "id": "s2sc2as-p5-G2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "下图显示丽芬 <b>5 岁</b>（小鞋）和 <b>10 岁</b>（大鞋）时穿的鞋子。哪项是正确的说明？[KBAT 分析]",
                        "options": [
                            "A 丽芬成长时体型变大了",
                            "B 丽芬成长时身高减少了",
                            "C 丽芬成长时脚掌变小了",
                            "D 丽芬成长时体重减少了",
                        ],
                        "answer": "A 丽芬成长时体型变大了",
                        "solution": "成长时体型变大、脚掌长大，因此 10 岁时穿的鞋子比 5 岁时的大。答案：A。",
                    },
                    {
                        "id": "s2sc2as-p5-G3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "下图显示玲玲和父母的样貌：母亲是<b>直发</b>，父亲是<b>卷发</b>，玲玲也是<b>卷发</b>。<br>玲玲的哪个特征遗传自父亲？[KBAT 分析]",
                        "options": ["A 肤色", "B 有耳垂", "C 头发类型", "D 虹膜的颜色"],
                        "answer": "C 头发类型",
                        "solution": "玲玲和父亲一样拥有卷发，说明她的头发类型遗传自父亲。答案：C。",
                    },
                    {
                        "id": "s2sc2as-p5-G4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "下图显示同龄的志文和康康的成长过程：最初两人身高相近，两年后<b>志文长得比康康高</b>。<br>哪项正确说明以上情况？",
                        "options": [
                            "A 志文和康康的身高没有变化",
                            "B 两年后，志文长得比康康矮",
                            "C 年龄相同的人之间没有成长差异",
                            "D 年龄相同的人之间存在成长差异",
                        ],
                        "answer": "D 年龄相同的人之间存在成长差异",
                        "solution": "同龄的志文和康康成长速度不同，证明年龄相同的人之间存在成长差异。答案：D。",
                    },
                    {
                        "id": "s2sc2as-p5-G5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "下图显示以繁殖方法分类的动物：<b>P 组（老虎）</b>、<b>Q 组（鳄鱼）</b>。<br>哪个动物可归入 <b>P 组</b>？[KBAT 分析 i-THINK]",
                        "options": ["A 蚂蚁", "B 蝴蝶", "C 海龟", "D 长颈鹿"],
                        "answer": "D 长颈鹿",
                        "solution": "P 组（老虎）是胎生动物，Q 组（鳄鱼）是卵生动物。选项中只有长颈鹿是胎生动物。答案：D。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 6 (S07: 复习 2 G 6-10 选择题) =====================
    {
        "page": 6,
        "module": "m1",
        "title": "第 6 页 · 复习 2：选择题（G 6–10）",
        "sections": [
            {
                "code": "G",
                "title": "圈出正确的答案。",
                "skill": "复习动物后代数量、四阶段生命周期与幼体相似性",
                "questions": [
                    {
                        "id": "s2sc2as-p6-G6",
                        "num": "6",
                        "type": "choice",
                        "prompt": "🐼 下图显示一种动物（<b>熊猫</b>）。哪项有关这种动物的说明是正确的？",
                        "options": [
                            "A 一次产下大量幼儿的动物",
                            "B 一次产下少量幼儿的动物",
                            "C 一次产下大量卵的动物",
                            "D 一次产下少量卵的动物",
                        ],
                        "answer": "B 一次产下少量幼儿的动物",
                        "solution": "熊猫是胎生哺乳动物，一次通常只产下 1–2 只幼儿（少量幼儿）。答案：B。",
                    },
                    {
                        "id": "s2sc2as-p6-G7",
                        "num": "7",
                        "type": "choice",
                        "prompt": (
                            "下图显示一种动物的生命周期：[i-THINK]"
                            + _svg_lifecycle_4("动物生命周期", "卵团", "Q (长尾水生幼体)", "长腿幼体", "P (成体青蛙)", accent="#059669")
                            + "<br>哪项搭配是正确的？"
                        ),
                        "options": [
                            "A P：青蛙 ｜ Q：蛹",
                            "B P：蝴蝶 ｜ Q：毛虫",
                            "C P：青蛙 ｜ Q：蝌蚪",
                            "D P：青蛙 ｜ Q：孑孓",
                        ],
                        "answer": "C P：青蛙 ｜ Q：蝌蚪",
                        "solution": "图中是青蛙的生命周期，P 是青蛙，Q 是刚从卵孵化出来的蝌蚪。答案：C。",
                    },
                    {
                        "id": "s2sc2as-p6-G8",
                        "num": "8",
                        "type": "choice",
                        "prompt": (
                            "下图显示动物 S（<b>苍蝇</b>）的生命周期：成虫 → 卵 → 幼虫（蛆） → 蛹 → 成虫。<br>"
                            "以上哪种动物的生命周期与动物 S 相似？[KBAT 评价 i-THINK]"
                        ),
                        "options": ["A 蚱蜢", "B 飞蛾", "C 蜻蜓", "D 螳螂"],
                        "answer": "B 飞蛾",
                        "solution": "苍蝇和飞蛾的生命周期都经过四个过程（卵 → 幼虫 → 蛹 → 成虫）；蚱蜢、蜻蜓、螳螂只经过三个过程。答案：B。",
                    },
                    {
                        "id": "s2sc2as-p6-G9",
                        "num": "9",
                        "type": "choice",
                        "prompt": "以下哪个动物的幼儿长得与父母<b>不相似</b>？",
                        "options": ["A 蚱蜢", "B 兔子", "C 蚂蚁", "D 牛"],
                        "answer": "C 蚂蚁",
                        "solution": "蚂蚁的幼虫呈白色无足小虫状，与成虫蚂蚁不相似；蚱蜢、兔子、牛的幼儿均与父母相似。答案：C。",
                    },
                    {
                        "id": "s2sc2as-p6-G10",
                        "num": "10",
                        "type": "choice",
                        "prompt": "🐝 🦋 下图显示一组动物（<b>蜜蜂和蝴蝶</b>）。哪项有关这组动物的说明是正确的？",
                        "options": [
                            "A 胎生动物",
                            "B 产卵的数量少",
                            "C 把卵产在泥土里",
                            "D 幼儿与妈妈长得不相似",
                        ],
                        "answer": "D 幼儿与妈妈长得不相似",
                        "solution": "蜜蜂和蝴蝶都是卵生、产卵多，且幼虫与成虫妈妈长得不相似。答案：D。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 7 (S08: 复习 2 H 1 丽丽和家人遗传) =====================
    {
        "page": 7,
        "module": "m1",
        "title": "第 7 页 · 复习 2：问答（H 1 丽丽的遗传特征）",
        "sections": [
            {
                "code": "H",
                "title": "回答以下的问题。",
                "skill": "识别家族肤色与发质遗传并列举其他可遗传特征",
                "stimulus": "1. 下图显示丽丽和她的家人：" + _svg_lili_family(),
                "questions": [
                    {
                        "id": "s2sc2as-p7-H1ai",
                        "num": "1(a)(i)",
                        "type": "choice",
                        "prompt": "丽丽的肤色是怎样的？在正确答案旁的空格里画“✓”。",
                        "options": ["深", "浅"],
                        "answer": "深",
                        "solution": "从图中可见，丽丽的肤色较深。",
                    },
                    {
                        "id": "s2sc2as-p7-H1aii",
                        "num": "1(a)(ii)",
                        "type": "multi_select",
                        "prompt": "丽丽的肤色可能遗传自谁？圈出正确的答案。（答案可超过一个）",
                        "options": ["爸爸", "妈妈", "外公"],
                        "answers": ["妈妈", "外公"],
                        "solution": "妈妈和外公的肤色都较深，因此丽丽的深肤色可能遗传自妈妈或外公。",
                    },
                    {
                        "id": "s2sc2as-p7-H1bi",
                        "num": "1(b)(i)",
                        "type": "inline_choice",
                        "prompt": "在正确的答案下画横线：",
                        "segments": [
                            "丽丽的头发类型是（",
                            {"options": ["直发", "卷发"], "answer": "卷发"},
                            "）。",
                        ],
                        "solution": "丽丽的头发类型是卷发。",
                    },
                    {
                        "id": "s2sc2as-p7-H1bii",
                        "num": "1(b)(ii)",
                        "type": "text",
                        "prompt": "丽丽的头发类型遗传自谁？",
                        "display": "爸爸",
                        "answers": ["爸爸", "父亲"],
                        "solution": "爸爸是卷发，妈妈和外公都是直发，因此丽丽的卷发遗传自爸爸。",
                    },
                    {
                        "id": "s2sc2as-p7-H1c",
                        "num": "1(c)",
                        "type": "multi_text",
                        "prompt": "除了肤色和头发类型，写出另外<b>两种</b>会遗传给孩子的特征。（例如：虹膜的颜色、身高、疾病、耳垂、酒窝、双眼皮、血型等）",
                        "fields": [
                            {
                                "label": "1. ",
                                "answers": ["虹膜的颜色", "虹膜颜色", "眼睛的颜色", "身高", "疾病", "耳垂", "酒窝", "双眼皮", "单眼皮", "血型", "眼睛的大小", "脸型", "鼻子形状"],
                                "display": "虹膜的颜色",
                            },
                            {
                                "label": "2. ",
                                "answers": ["身高", "虹膜的颜色", "虹膜颜色", "眼睛的颜色", "疾病", "耳垂", "酒窝", "双眼皮", "单眼皮", "血型", "眼睛的大小", "脸型", "鼻子形状"],
                                "display": "身高",
                            },
                        ],
                        "solution": "会遗传给孩子的特征还有：虹膜的颜色、身高、疾病（或耳垂、酒窝、双眼皮、血型等合理答案）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 8 (S09: 复习 2 H 2 蝴蝶生命周期) =====================
    {
        "page": 8,
        "module": "m1",
        "title": "第 8 页 · 复习 2：问答（H 2 蝴蝶的生命周期）",
        "sections": [
            {
                "code": "H",
                "title": "回答以下的问题。",
                "skill": "辨认蝴蝶生命周期各阶段并解释大量产卵的原因",
                "stimulus": (
                    "2. 下图显示蝴蝶的生命周期：[i-THINK]"
                    + _svg_lifecycle_4("蝴蝶的生命周期", "卵", "🦋 蝴蝶", "Q (挂枝的蛹)", "P (叶上毛虫)")
                ),
                "questions": [
                    {
                        "id": "s2sc2as-p8-H2a",
                        "num": "2(a)",
                        "type": "choice",
                        "prompt": "<b>Q</b> 是什么？圈出正确的答案。",
                        "options": ["蛹", "蝌蚪", "孑孓"],
                        "answer": "蛹",
                        "solution": "Q 挂在树枝上静止不动，是蝴蝶的蛹。",
                    },
                    {
                        "id": "s2sc2as-p8-H2b",
                        "num": "2(b)",
                        "type": "text",
                        "prompt": "写出 <b>P</b> 的名称。",
                        "display": "毛虫",
                        "answers": ["毛虫", "毛毛虫", "幼虫"],
                        "solution": "P 是刚从卵孵化出来、正在吃树叶的毛虫（幼虫）。",
                    },
                    {
                        "id": "s2sc2as-p8-H2c",
                        "num": "2(c)",
                        "type": "inline_choice",
                        "prompt": "在正确的答案下画横线：",
                        "segments": [
                            "(i) P 长得与妈妈（",
                            {"options": ["相似", "不相似"], "answer": "不相似"},
                            "）。<br>(ii) 蝴蝶的外形随着（",
                            {"options": ["成长", "环境"], "answer": "成长"},
                            "）而改变。",
                        ],
                        "solution": "(i) 毛虫长得与蝴蝶妈妈不相似；(ii) 蝴蝶的外形随着成长而改变。",
                    },
                    {
                        "id": "s2sc2as-p8-H2d",
                        "num": "2(d)",
                        "type": "text",
                        "prompt": "蝴蝶不会照顾卵，它怎样增加幼儿生存的机会？[KBAT 分析]",
                        "display": "产下大量的卵。",
                        "answers": ["产下大量的卵。", "产下大量的卵", "产大量的卵", "产很多卵", "一次产下大量的卵"],
                        "accept_keywords": [["大量", "很多", "多"], ["卵"]],
                        "solution": "蝴蝶通过产下大量的卵来增加幼儿生存的机会。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 9 (S10: 每月评估 2 试卷一 1-5) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 每月评估 2（试卷一：选择题 1–5）",
        "sections": [
            {
                "code": "试卷一",
                "title": "圈出正确的答案。（30 分）",
                "skill": "评估动物繁殖方式、产卵目的与哺乳动物护幼方式",
                "questions": [
                    {
                        "id": "s2sc2as-p9-Q1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "什么是胎生动物？[4.1.1]",
                        "options": [
                            "A 会照顾幼儿的动物",
                            "B 不会照顾幼儿的动物",
                            "C 吃肉也吃嫩叶的动物",
                            "D 直接产下幼儿的动物",
                        ],
                        "answer": "D 直接产下幼儿的动物",
                        "solution": "直接产下幼儿的动物如兔子、狮子、大象等都是胎生动物。胎生动物并不会产卵。答案：D。",
                    },
                    {
                        "id": "s2sc2as-p9-Q2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "图 1 显示两种动物：<b>🐔 鸡</b> 和 <b>🪲 甲虫</b>。这两种动物有什么共同特征？[4.1.1]",
                        "options": [
                            "A 产下大量的幼儿",
                            "B 产下大量的卵",
                            "C 以胎生方法繁殖下一代",
                            "D 以卵生方法繁殖下一代",
                        ],
                        "answer": "D 以卵生方法繁殖下一代",
                        "solution": "鸡产下少量卵，甲虫产下大量卵，它们的共同特征是都以卵生方法繁殖下一代。答案：D。",
                    },
                    {
                        "id": "s2sc2as-p9-Q3",
                        "num": "3",
                        "type": "choice",
                        "prompt": (
                            "图 2 显示动物繁殖的方法：<b>P 组（老虎、猴子）</b>；<b>Q 组（鸭、小丑鱼）</b>。[4.1.2 i-THINK]<br>"
                            "哪种动物也可归类入 <b>P 组</b>？"
                        ),
                        "options": ["A 壁虎", "B 鲸鱼", "C 蝴蝶", "D 海龟"],
                        "answer": "B 鲸鱼",
                        "solution": "老虎、猴子和鲸鱼都是哺乳动物，以胎生方法繁殖；壁虎、蝴蝶、海龟均为卵生。答案：B。",
                    },
                    {
                        "id": "s2sc2as-p9-Q4",
                        "num": "4",
                        "type": "choice",
                        "prompt": (
                            "下面的资料与 X 动物的特征有关：[4.1.3 KBAT 分析]<br>"
                            "• 不会直接产下幼儿<br>• 产下卵的数量介于 100 颗 – 150 颗<br>"
                            "X 产下大量的卵的目的是什么？"
                        ),
                        "options": [
                            "A 为肉食动物提供食物",
                            "B 增加幼儿生存的机会",
                            "C 为已成年的同类提供食物",
                            "D 确保初生的幼儿获得足够的温暖",
                        ],
                        "answer": "B 增加幼儿生存的机会",
                        "solution": "产下大量卵的动物多数不会照顾卵，卵的数量多有助于增加幼儿生存的机会。答案：B。",
                    },
                    {
                        "id": "s2sc2as-p9-Q5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "图 3 显示一种胎生动物（<b>🐄 牛</b>）。产下幼儿后，它如何确保幼儿能存活下来？[4.1.4 KBAT 分析]",
                        "options": [
                            "A 用乳汁喂养幼儿",
                            "B 教幼儿如何捕捉食物",
                            "C 教幼儿躲进地洞，以免被猛兽吃掉",
                            "D 把幼儿放进嘴里，以免被猛兽吃掉",
                        ],
                        "answer": "A 用乳汁喂养幼儿",
                        "solution": "牛产下小牛后会照顾幼儿，用乳汁喂养幼儿。答案：A。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 10 (S11: 每月评估 2 试卷一 6-10) =====================
    {
        "page": 10,
        "module": "m2",
        "title": "第 10 页 · 每月评估 2（试卷一：选择题 6–10）",
        "sections": [
            {
                "code": "试卷一",
                "title": "圈出正确的答案。",
                "skill": "评估胎生数量差异、青蛙与蝴蝶生命周期及昆虫特征",
                "questions": [
                    {
                        "id": "s2sc2as-p10-Q6",
                        "num": "6",
                        "type": "choice",
                        "prompt": "哪项有关<b>胎生动物</b>的说明是正确的？[4.1.4]",
                        "options": [
                            "A 不会照顾幼儿",
                            "B 产下相同数量的幼儿",
                            "C 从野果中取得果汁以喂食幼儿",
                            "D 有些动物产下的幼儿较多，有些则较少",
                        ],
                        "answer": "D 有些动物产下的幼儿较多，有些则较少",
                        "solution": "不同的胎生动物产下的幼儿数量都不同，如田鼠产下的幼儿较多，猩猩则较少。答案：D。",
                    },
                    {
                        "id": "s2sc2as-p10-Q7",
                        "num": "7",
                        "type": "choice",
                        "prompt": (
                            "图 4 显示青蛙成长的 3 个阶段：<b>P（蝌蚪）</b>、<b>Q（青蛙）</b>、<b>R（卵）</b>。[4.1.5]<br>"
                            "根据青蛙的生命周期，顺序排列上述成长阶段。"
                        ),
                        "options": ["A P、Q、R", "B P、R、Q", "C Q、P、R", "D R、P、Q"],
                        "answer": "D R、P、Q",
                        "solution": "青蛙生命周期顺序为：卵（R）→ 蝌蚪（P）→ 青蛙（Q）。答案：D。",
                    },
                    {
                        "id": "s2sc2as-p10-Q8",
                        "num": "8",
                        "type": "choice",
                        "prompt": "下面的资料与 W 动物有关：<b>卵 → 毛虫 → 蛹 → W</b>。[4.1.5]<br>W 是什么动物？",
                        "options": ["A 蚱蜢", "B 乌龟", "C 蝴蝶", "D 小鸟"],
                        "answer": "C 蝴蝶",
                        "solution": "蝴蝶的生命周期有 4 个阶段：卵 → 毛虫 → 蛹 → 蝴蝶。W 是蝴蝶。答案：C。",
                    },
                    {
                        "id": "s2sc2as-p10-Q9",
                        "num": "9",
                        "type": "choice",
                        "prompt": "哪一种动物的幼儿与妈妈长得<b>相似</b>？[4.1.6]",
                        "options": ["A 甲虫", "B 蚊子", "C 马来貘", "D 萤火虫"],
                        "answer": "C 马来貘",
                        "solution": "马来貘的幼儿与妈妈长得相似；甲虫、蚊子和萤火虫的幼虫长得不像妈妈。答案：C。",
                    },
                    {
                        "id": "s2sc2as-p10-Q10",
                        "num": "10",
                        "type": "choice",
                        "prompt": (
                            "图 5 显示一种生活在水里的动物幼虫（<b>孑孓</b>）。[4.1.6]<br>"
                            "图中幼儿的妈妈有哪些特征？<br>"
                            "P 有翅膀 &nbsp;|&nbsp; Q 有六条腿 &nbsp;|&nbsp; R 有一对角 &nbsp;|&nbsp; S 有羽毛"
                        ),
                        "options": ["A P 和 Q", "B P 和 R", "C Q 和 R", "D Q 和 S"],
                        "answer": "A P 和 Q",
                        "solution": "孑孓是蚊子的幼虫，蚊子是昆虫，具有翅膀（P）和六条腿（Q）。答案：A。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 11 (S12: 每月评估 2 试卷二 A 1-2 · B 10种动物分类) =====================
    {
        "page": 11,
        "module": "m2",
        "title": "第 11 页 · 每月评估 2（试卷二：A、B）",
        "sections": [
            {
                "code": "A",
                "title": "看图回答问题。把答案圈起来。[4.1.1] [8 分]",
                "skill": "辨别老虎与老鹰的繁殖方式与后代形式",
                "questions": [
                    {
                        "id": "s2sc2as-p11-A1",
                        "num": "1",
                        "type": "inline_choice",
                        "prompt": "🐯 图中是母老虎与小老虎：",
                        "segments": [
                            "老虎是 ",
                            {"options": ["胎生", "卵生"], "answer": "胎生"},
                            " 动物。雌性老虎会产下 ",
                            {"options": ["卵", "幼儿"], "answer": "幼儿"},
                            "。",
                        ],
                        "solution": "老虎是胎生动物，雌性老虎会产下幼儿。",
                    },
                    {
                        "id": "s2sc2as-p11-A2",
                        "num": "2",
                        "type": "inline_choice",
                        "prompt": "🦅 图中是老鹰在巢里照顾雏鸟：",
                        "segments": [
                            "老鹰是 ",
                            {"options": ["胎生", "卵生"], "answer": "卵生"},
                            " 动物。雌性老鹰会产下 ",
                            {"options": ["卵", "幼儿"], "answer": "卵"},
                            "。",
                        ],
                        "solution": "老鹰是卵生动物，雌性老鹰会产下卵。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "将以下动物进行分类。[4.1.2] [20 分]",
                "skill": "将自然生态图中的 10 种动物（P–Y）按胎生与卵生分类",
                "questions": [
                    {
                        "id": "s2sc2as-p11-B1",
                        "num": "1–2",
                        "type": "classify",
                        "prompt": (
                            "观察森林与溪流生态图中的 10 种动物（P–Y），把它们分类为<b>胎生动物</b>和<b>卵生动物</b>："
                            + _svg_cards(
                                [
                                    ("P", "🐒", "猴子"), ("Q", "🐸", "青蛙"), ("R", "🐆", "豹"), ("S", "🐘", "大象"), ("T", "🐟", "鱼"),
                                    ("U", "🦐", "虾"), ("V", "🦒", "长颈鹿"), ("W", "🦁", "狮子"), ("X", "🦢", "白鹭"), ("Y", "🪰", "飞虫"),
                                ],
                                cols=5,
                            )
                        ),
                        "items": ["P 猴子", "Q 青蛙", "R 豹", "S 大象", "T 鱼", "U 虾", "V 长颈鹿", "W 狮子", "X 白鹭", "Y 飞虫"],
                        "groups": [
                            {"id": "vivip", "label": "1. 胎生动物（5 种）", "answers": ["P 猴子", "R 豹", "S 大象", "V 长颈鹿", "W 狮子"]},
                            {"id": "ovip", "label": "2. 卵生动物（5 种）", "answers": ["Q 青蛙", "T 鱼", "U 虾", "X 白鹭", "Y 飞虫"]},
                        ],
                        "solution": "1. 胎生动物：P、R、S、V、W（猴子、豹、大象、长颈鹿、狮子）；2. 卵生动物：Q、T、U、X、Y（青蛙、鱼、虾、白鹭、飞虫）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 12 (S13: 每月评估 2 试卷二 C, D, E) =====================
    {
        "page": 12,
        "module": "m2",
        "title": "第 12 页 · 每月评估 2（试卷二：C、D、E）",
        "sections": [
            {
                "code": "C",
                "title": "连一连。[4.1.3] [6 分]",
                "skill": "区分产卵数量较多与较少的动物",
                "questions": [
                    {
                        "id": "s2sc2as-p12-C1",
                        "num": "1–3",
                        "type": "true_false_group",
                        "prompt": "判断下列 3 种卵生动物是“产卵的数量较多”还是“产卵的数量较少”：",
                        "labels": ["产卵的数量较多", "产卵的数量较少"],
                        "statements": [
                            {"text": "<b>1.</b> 🐔 鸡", "answer": False},
                            {"text": "<b>2.</b> 🦗 蚱蜢", "answer": True},
                            {"text": "<b>3.</b> 🐸 青蛙", "answer": True},
                        ],
                        "solution": "1. 鸡：产卵的数量较少；2. 蚱蜢：产卵的数量较多；3. 青蛙：产卵的数量较多。",
                    },
                ],
            },
            {
                "code": "D",
                "title": "对的画 ✓，不对的画 ✗。[4.1.4] [12 分]",
                "skill": "判断胎生动物幼儿数量与护幼描述的正误",
                "questions": [
                    {
                        "id": "s2sc2as-p12-D1",
                        "num": "1–4",
                        "type": "true_false_group",
                        "prompt": "判断下列 4 项有关胎生动物的说明是否正确：",
                        "labels": ["✓ 对", "✗ 不对"],
                        "statements": [
                            {"text": "<b>1.</b> 老鼠一胎可以产下超过 5 只幼儿。", "answer": True},
                            {"text": "<b>2.</b> 袋鼠一般只产下 1 只幼儿，并将它放在育儿袋里保护。", "answer": True},
                            {"text": "<b>3.</b> 大象产下的幼儿一般比猫来的多。", "answer": False},
                            {"text": "<b>4.</b> 所有的胎生动物如兔子和马来貘产下的幼儿数量都是相同的。", "answer": False},
                        ],
                        "solution": "1. ✓；2. ✓；3. ✗（大象每次只产 1 只，比猫少）；4. ✗（兔子产下较多幼儿，马来貘每次通常只产 1 只）。",
                    },
                ],
            },
            {
                "code": "E",
                "title": "在 P 和 Q 圈出正确的答案。[4.1.5] [6 分]",
                "skill": "补全蝴蝶生命周期中的幼虫与成虫阶段",
                "questions": [
                    {
                        "id": "s2sc2as-p12-E1",
                        "num": "P–Q",
                        "type": "inline_choice",
                        "prompt": "观察生命周期序列：<b>叶上的卵 → P → 挂在枝上的蛹 → Q</b>，为 P 和 Q 选出正确的动物形态：",
                        "segments": [
                            "<b>P</b> 阶段是：", {"options": ["毛虫", "蝌蚪"], "answer": "毛虫"}, "<br>",
                            "<b>Q</b> 阶段是：", {"options": ["蟑螂", "蝴蝶"], "answer": "蝴蝶"},
                        ],
                        "solution": "这是蝴蝶的生命周期：卵 → P（毛虫）→ 蛹 → Q（蝴蝶）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 13 (S14: 每月评估 2 试卷二 F 苍蝇生命周期 · G 保护方法与原因) =====================
    {
        "page": 13,
        "module": "m2",
        "title": "第 13 页 · 每月评估 2（试卷二：F、G）",
        "sections": [
            {
                "code": "F",
                "title": "在横线上填写正确的答案。[4.1.6] [6 分]",
                "skill": "分析苍蝇生命周期并举出幼儿与妈妈不相似的动物例子",
                "stimulus": _svg_lifecycle_4("苍蝇的生命周期", "🪰 成虫", "卵", "幼虫（蛆）", "蛹"),
                "questions": [
                    {
                        "id": "s2sc2as-p13-F1",
                        "num": "1",
                        "type": "text",
                        "prompt": "图中动物（苍蝇）的生命周期里有几个成长阶段？",
                        "display": "4 个",
                        "answers": ["4 个", "4个", "4", "四个", "四"],
                        "solution": "苍蝇的生命周期共有 4 个成长阶段（卵、幼虫、蛹、成虫）。",
                    },
                    {
                        "id": "s2sc2as-p13-F2",
                        "num": "2",
                        "type": "text",
                        "prompt": "根据上图，幼儿和妈妈长得相似吗？",
                        "display": "不相似",
                        "answers": ["不相似", "不像", "长得不相似"],
                        "solution": "苍蝇的幼虫（蛆）没有翅膀和脚，与妈妈长得不相似。",
                    },
                    {
                        "id": "s2sc2as-p13-F3",
                        "num": "3",
                        "type": "text",
                        "prompt": "写出长得与妈妈不相似的一种动物。",
                        "display": "蝴蝶 / 青蛙 / 蚊子",
                        "answers": ["蝴蝶", "青蛙", "蚊子", "飞蛾", "瓢虫", "甲虫", "蜜蜂", "萤火虫", "蚂蚁", "苍蝇"],
                        "solution": "例如：蝴蝶、青蛙、蚊子（或其他幼儿与妈妈不相似的动物）。",
                    },
                ],
            },
            {
                "code": "G",
                "title": "根据图中动物的活动，填一填。[4.1.7] [12 分]",
                "skill": "配对大象、高树筑巢鸟类与蜗牛的保护后代方法及原因",
                "questions": [
                    {
                        "id": "s2sc2as-p13-G1",
                        "num": "1–3",
                        "type": "word_bank",
                        "prompt": "从词库中选出正确的<b>保护方法</b>和<b>原因</b>，填入 3 种动物对应的空格中：",
                        "bank": [
                            "把卵藏在隐蔽的地方",
                            "把卵产在高处",
                            "聚在一起生活",
                            "避免猛兽来吞食",
                            "集合同类的力量驱赶敌人",
                            "避免被天敌发现",
                        ],
                        "items": [
                            {"before": "<b>1. 🐘 成群大象围护小象</b> — 保护方法：", "after": "", "answer": "聚在一起生活"},
                            {"before": "<b>1. 🐘 大象</b> — 原因：", "after": "", "answer": "集合同类的力量驱赶敌人"},
                            {"before": "<b>2. 🦅 大鸟在高树枝上筑巢产卵</b> — 保护方法：", "after": "", "answer": "把卵产在高处"},
                            {"before": "<b>2. 🦅 大鸟</b> — 原因：", "after": "", "answer": "避免猛兽来吞食"},
                            {"before": "<b>3. 🐌 蜗牛在石头缝下产卵</b> — 保护方法：", "after": "", "answer": "把卵藏在隐蔽的地方"},
                            {"before": "<b>3. 🐌 蜗牛</b> — 原因：", "after": "", "answer": "避免被天敌发现"},
                        ],
                        "solution": "1. 聚在一起生活 → 集合同类的力量驱赶敌人；2. 把卵产在高处 → 避免猛兽来吞食；3. 把卵藏在隐蔽的地方 → 避免被天敌发现。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 14 (S15: 每月评估 3 试卷一 1-5 植物) =====================
    {
        "page": 14,
        "module": "m3",
        "title": "第 14 页 · 每月评估 3（试卷一：选择题 1–5）",
        "sections": [
            {
                "code": "试卷一",
                "title": "圈出正确的答案。（30 分）",
                "skill": "评估植物重要性、种子发芽条件与幼苗成长观察",
                "questions": [
                    {
                        "id": "s2sc2as-p14-Q1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "大树对猴子有什么重要性？[5.1.1 KBAT 评价]",
                        "options": [
                            "A 提供足够的水",
                            "B 提供足够的光和热",
                            "C 提供嬉戏的好去处",
                            "D 提供躲避危险的庇护所",
                        ],
                        "answer": "D 提供躲避危险的庇护所",
                        "solution": "猴子常年在大树上栖息，大树为猴子提供躲避危险的庇护所和可食用的果子。答案：D。",
                    },
                    {
                        "id": "s2sc2as-p14-Q2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "草是牛的生存所需。为什么？[5.1.1 KBAT 分析]",
                        "options": [
                            "A 草会排出二氧化碳",
                            "B 草是很好的庇护所",
                            "C 草是牛的主要食物",
                            "D 草的叶子里储存了许多氧气",
                        ],
                        "answer": "C 草是牛的主要食物",
                        "solution": "草是牛的主要食物，为牛提供日常活动所需的能量。答案：C。",
                    },
                    {
                        "id": "s2sc2as-p14-Q3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "图 1 显示一颗绿豆发芽了。土壤的什么条件和温度能让绿豆发芽？[5.1.2 KBAT 分析]",
                        "options": [
                            "A 土壤：干燥 ｜ 温度：适中",
                            "B 土壤：干燥 ｜ 温度：很高",
                            "C 土壤：潮湿 ｜ 温度：适中",
                            "D 土壤：潮湿 ｜ 温度：很低",
                        ],
                        "answer": "C 土壤：潮湿 ｜ 温度：适中",
                        "solution": "绿豆需要水（潮湿的土壤）和适中的温度（以及空气）才能发芽。答案：C。",
                    },
                    {
                        "id": "s2sc2as-p14-Q4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "图 2 显示一袋<b>真空包装</b>的<b>凤仙花种子</b>。一个星期后，凤仙花种子没有发芽。为什么？[5.1.2 KBAT 分析]",
                        "options": [
                            "A 包装袋内缺少营养",
                            "B 包装袋内缺少生长空间",
                            "C 包装袋内缺少空气和水",
                            "D 包装袋内缺少土壤和矿物质",
                        ],
                        "answer": "C 包装袋内缺少空气和水",
                        "solution": "真空包装抽走了空气且干燥无水，凤仙花种子缺少空气和水因此不会发芽。答案：C。",
                    },
                    {
                        "id": "s2sc2as-p14-Q5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "立为在住家后院种植了一棵芒果树苗，并每天为它浇水。哪项是一个月后可以观察到的树苗情况？[5.1.3]",
                        "options": [
                            "A 叶子变小",
                            "B 叶子的数量增加",
                            "C 开出了更多的花朵",
                            "D 结出了更多的果实",
                        ],
                        "answer": "B 叶子的数量增加",
                        "solution": "芒果树苗获得足够的水和阳光会逐渐长大，一个月后叶子的数量会增加不少（一个月内还不会开花结果）。答案：B。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 15 (S16: 每月评估 3 试卷一 6-10 植物) =====================
    {
        "page": 15,
        "module": "m3",
        "title": "第 15 页 · 每月评估 3（试卷一：选择题 6–10）",
        "sections": [
            {
                "code": "试卷一",
                "title": "圈出正确的答案。",
                "skill": "评估茎圆周变化、番茄与木瓜成长阶段及植物基本需求",
                "questions": [
                    {
                        "id": "s2sc2as-p15-Q6",
                        "num": "6",
                        "type": "choice",
                        "prompt": "图 3 显示香蕉树的成长情况（由瘦矮小树长成粗壮高大香蕉树）。香蕉有什么变化？[5.1.3]",
                        "options": [
                            "A 茎的圆周减少了",
                            "B 茎的圆周增加了",
                            "C 茎的表面变光滑了",
                            "D 茎的表面长出小幼芽",
                        ],
                        "answer": "B 茎的圆周增加了",
                        "solution": "香蕉树成长过程中，茎部变粗，茎的圆周增加了。答案：B。",
                    },
                    {
                        "id": "s2sc2as-p15-Q7",
                        "num": "7",
                        "type": "choice",
                        "prompt": (
                            "图 4 显示四个番茄树成长的阶段：[5.1.4]"
                            + _svg_cards([("P", "🌿", "长高并长满多叶"), ("Q", "🍅", "结出番茄果实"), ("R", "🪴", "长出 4–5 片叶幼苗"), ("S", "🌱", "刚出芽 2 片小叶")], cols=4, accent="#15803d")
                            + "<br>哪项是成长过程的顺序排列？"
                        ),
                        "options": ["A P、Q、R、S", "B Q、P、R、S", "C R、S、P、Q", "D S、R、P、Q"],
                        "answer": "D S、R、P、Q",
                        "solution": "番茄树成长过程顺序为：S（刚出芽）→ R（小幼苗）→ P（长大成株）→ Q（结果）。答案：D。",
                    },
                    {
                        "id": "s2sc2as-p15-Q8",
                        "num": "8",
                        "type": "choice",
                        "prompt": "下面的资料显示木瓜树的成长过程：<b>种子发芽 → 幼苗 → 成年开花 → Y</b>。[5.1.4]<br>Y 是什么？",
                        "options": ["A 结果", "B 死亡", "C 长出尖刺", "D 叶子变黄"],
                        "answer": "A 结果",
                        "solution": "木瓜树成年后会先开花，接着长出果实（结果）。答案：A。",
                    },
                    {
                        "id": "s2sc2as-p15-Q9",
                        "num": "9",
                        "type": "choice",
                        "prompt": "除了空气和水，植物需要什么才能继续生长？[5.1.5]",
                        "options": ["A 养料", "B 阳光", "C 土壤", "D 果实"],
                        "answer": "B 阳光",
                        "solution": "阳光、空气和水都是绿色植物生长的基本需求。答案：B。",
                    },
                    {
                        "id": "s2sc2as-p15-Q10",
                        "num": "10",
                        "type": "choice",
                        "prompt": "图 5 显示一盆植物放在太阳下，旁边放着水碗，但整盆植物被<b>透明塑料袋紧紧绑口包裹</b>。[5.1.5 KBAT 分析]<br>实验中的植物将会因为什么原因而枯死？",
                        "options": ["A 缺乏水", "B 缺乏空气", "C 缺乏养料", "D 温度过高"],
                        "answer": "B 缺乏空气",
                        "solution": "植物被密封塑料袋包裹，无法吸入周围的新鲜空气而枯死。答案：B。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 16 (S17: 每月评估 3 试卷二 A 连一连 · B 写出两个重要性) =====================
    {
        "page": 16,
        "module": "m3",
        "title": "第 16 页 · 每月评估 3（试卷二：A、B）",
        "sections": [
            {
                "code": "A",
                "title": "植物对人类和动物有哪些重要性？连一连。[5.1.1] [12 分]",
                "skill": "将 6 个生活场景与植物的四大重要性正确配对",
                "questions": [
                    {
                        "id": "s2sc2as-p16-A1",
                        "num": "1–6",
                        "type": "word_bank",
                        "prompt": "为以下 6 幅图选出对应的植物重要性（答案可重复使用）：",
                        "bank": ["提供氧气", "提供食物", "作为草药", "提供庇护所"],
                        "allow_reuse": True,
                        "items": [
                            {"before": "<b>1.</b> 🍲 妈妈用植物根茎熬煮药汤：", "after": "", "answer": "作为草药"},
                            {"before": "<b>2.</b> 🐿️ 松鼠捧着树上采来的坚果啃食：", "after": "", "answer": "提供食物"},
                            {"before": "<b>3.</b> 🌬️ 孩子们在户外树林草地呼吸新鲜空气：", "after": "", "answer": "提供氧气"},
                            {"before": "<b>4.</b> 🐦 小鸟安家在大树的树洞里：", "after": "", "answer": "提供庇护所"},
                            {"before": "<b>5.</b> 🐄 牛和山羊在草地上吃青草：", "after": "", "answer": "提供食物"},
                            {"before": "<b>6.</b> 🌽 男孩烧烤玉米等植物食材：", "after": "", "answer": "提供食物"},
                        ],
                        "solution": "1. 作为草药；2. 提供食物；3. 提供氧气；4. 提供庇护所；5. 提供食物；6. 提供食物。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "写出你认为植物对你的两个重要性。[5.1.1 KBAT 创作] [6 分]",
                "skill": "结合自身生活表达植物对人类的重要性",
                "questions": [
                    {
                        "id": "s2sc2as-p16-B1",
                        "num": "1–2",
                        "type": "guided_writing",
                        "prompt": "请写出植物对你的<b>两个</b>重要性（可点击下方提示词辅助作答）：",
                        "cues": ["提供食物（如蔬菜、稻米、水果）", "提供氧气", "制作家具（如藤椅、木桌）", "净化空气", "美化环境", "作为草药"],
                        "scaffold_prompt": "示例格式：1. 制作家具，如藤椅、木桌。 2. 提供食物，如蔬菜、稻。",
                        "min_chars": 8,
                        "model_answer": "1. 制作家具，如藤椅、木桌。<br>2. 提供食物，如蔬菜、稻 / 净化空气 / 美化环境。（或其他合理的答案）",
                        "solution": "参考答案：1. 制作家具，如藤椅、木桌；2. 提供食物，如蔬菜、稻 / 净化空气 / 美化环境（或其他合理答案）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 17 (S18: 每月评估 3 试卷二 C 绿豆发芽判断 · D 玉蜀黍成长) =====================
    {
        "page": 17,
        "module": "m3",
        "title": "第 17 页 · 每月评估 3（试卷二：C、D）",
        "sections": [
            {
                "code": "C",
                "title": "会发芽的绿豆画 ✓，不会发芽的绿豆画 ✗。[5.1.2] [18 分]",
                "skill": "根据水分、空气和温度条件判断 6 组绿豆是否会发芽",
                "questions": [
                    {
                        "id": "s2sc2as-p17-C1",
                        "num": "1–6",
                        "type": "true_false_group",
                        "prompt": "判断下列 6 种环境中的绿豆会发芽（✓）还是不会发芽（✗）：",
                        "labels": ["✓ 会发芽", "✗ 不会发芽"],
                        "statements": [
                            {"text": "<b>1.</b> 干棉花 + 绿豆（室温敞口）", "answer": False},
                            {"text": "<b>2.</b> 冰箱冷冻格 + 干棉花 + 绿豆", "answer": False},
                            {"text": "<b>3.</b> 湿棉花 + 绿豆（室温敞口）", "answer": True},
                            {"text": "<b>4.</b> 烤炉内 + 湿棉花 + 绿豆", "answer": False},
                            {"text": "<b>5.</b> 浸没在食油里的绿豆", "answer": False},
                            {"text": "<b>6.</b> 湿泥土 + 绿豆（室温敞口）", "answer": True},
                        ],
                        "solution": "1. ✗（缺水）；2. ✗（温度太低且缺水）；3. ✓（有水、空气、适中温度）；4. ✗（烤炉温度太高）；5. ✗（浸在食油里缺水和空气）；6. ✓（湿泥土有水、空气、适中温度）。",
                    },
                ],
            },
            {
                "code": "D",
                "title": "在正确答案的下面画线。[5.1.3] [14 分]",
                "skill": "观察玉蜀黍从种子发芽到长大的形态变化",
                "stimulus": "🌽 图中展示一颗<b>玉蜀黍</b>种子埋入土壤后，依次发芽长根、抽出嫩叶、茎变粗长高，最后长成高大玉蜀黍植株的过程。",
                "questions": [
                    {
                        "id": "s2sc2as-p17-D1",
                        "num": "1–5",
                        "type": "inline_choice",
                        "prompt": "在正确答案下画线，完成 1–5 题：",
                        "segments": [
                            "<b>1.</b> 这是（", {"options": ["稻", "玉蜀黍"], "answer": "玉蜀黍"}, "）的成长过程。<br>",
                            "<b>2.</b> 把种子埋入土壤里，数天后就会（", {"options": ["发芽", "结果"], "answer": "发芽"}, "）。<br>",
                            "<b>3.</b> 随着日子的增加，植物的叶子数量会（", {"options": ["增加", "减少"], "answer": "增加"}, "），高度也会（", {"options": ["增加", "减少"], "answer": "增加"}, "）。<br>",
                            "<b>4.</b> 它的茎也会变得越来越（", {"options": ["细", "粗"], "answer": "粗"}, "）。<br>",
                            "<b>5.</b> 长大后的植物会先（", {"options": ["开花", "结果"], "answer": "开花"}, "），后（", {"options": ["开花", "结果"], "answer": "结果"}, "）。",
                        ],
                        "solution": "1. 玉蜀黍；2. 发芽；3. 增加、增加；4. 粗；5. 开花、结果。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 18 (S19: 每月评估 3 试卷二 E 凤仙花排序 · F 玻璃箱与木箱实验) =====================
    {
        "page": 18,
        "module": "m3",
        "title": "第 18 页 · 每月评估 3（试卷二：E、F）",
        "sections": [
            {
                "code": "E",
                "title": "根据凤仙花的成长过程，顺序排列。[5.1.4] [12 分]",
                "skill": "按顺序排列凤仙花从种子到开花结果的 6 个阶段",
                "questions": [
                    {
                        "id": "s2sc2as-p18-E1",
                        "num": "E",
                        "type": "order",
                        "prompt": (
                            "观察凤仙花 6 个成长阶段（P–U），按从先到后的顺序排列："
                            + _svg_cards(
                                [
                                    ("P", "🌱", "小幼苗长出 4 片叶"),
                                    ("Q", "🌸", "成株开出花朵"),
                                    ("R", "🌿", "幼苗长高多叶"),
                                    ("S", "🫘", "土里一颗种子"),
                                    ("T", "🫛", "开花后结出果实"),
                                    ("U", "🪱", "种子刚发芽出嫩芽"),
                                ],
                                cols=3,
                                accent="#15803d",
                            )
                        ),
                        "items": ["P", "Q", "R", "S", "T", "U"],
                        "answer": ["S", "U", "P", "R", "Q", "T"],
                        "solution": "凤仙花的成长顺序为：S（种子）→ U（发芽）→ P（小幼苗）→ R（长高多叶）→ Q（开花）→ T（结果）。",
                    },
                ],
            },
            {
                "code": "F",
                "title": "在横线上填写正确的答案。[5.1.5] [8 分]",
                "skill": "分析玻璃箱与木箱对照实验，证明植物需要阳光",
                "stimulus": _svg_glass_vs_wood_box(),
                "questions": [
                    {
                        "id": "s2sc2as-p18-F1",
                        "num": "1",
                        "type": "text",
                        "prompt": "2 个星期后，哪棵植物将会继续生长？为什么？",
                        "display": "P，获得足够的阳光。",
                        "answers": [
                            "P，获得足够的阳光。",
                            "P，获得足够的阳光",
                            "P，因为它获得足够的阳光",
                            "P植物，获得足够的阳光",
                            "植物P，因为有阳光",
                        ],
                        "accept_keywords": [["p", "P"], ["阳光", "光"]],
                        "solution": "P（透明玻璃箱里的植物）将会继续生长，因为它能获得足够的阳光。",
                    },
                    {
                        "id": "s2sc2as-p18-F2",
                        "num": "2",
                        "type": "text",
                        "prompt": "这项实验证明了什么？",
                        "display": "植物需要阳光才能生存。",
                        "answers": [
                            "植物需要阳光才能生存。",
                            "植物需要阳光才能生存",
                            "植物需要阳光才能生长。",
                            "植物需要阳光才能生长",
                            "植物需要阳光",
                        ],
                        "accept_keywords": [["阳光"], ["生存", "生长", "成长", "需要"]],
                        "solution": "这项实验证明了植物需要阳光才能生存（或生长）。",
                    },
                    {
                        "id": "s2sc2as-p18-F3",
                        "num": "3(a)–(b)",
                        "type": "multi_text",
                        "prompt": "除了阳光，写出植物另外<b>两个</b>基本需求：",
                        "fields": [
                            {"label": "(a) 气体基本需求：", "answers": ["空气"], "display": "空气"},
                            {"label": "(b) 液体基本需求：", "answers": ["水", "水分"], "display": "水"},
                        ],
                        "solution": "(a) 空气；(b) 水。",
                    },
                ],
            },
        ],
    },
]


def verify():
    """Verify structural integrity and official answer key accuracy for S2 SC V2 Assessment."""
    assert META["subject"] == "SC", "Subject MUST be 'SC'"
    assert META["volume"] == "V2"
    assert META["grade"] == "S2"
    assert META["ui_lang"] == "zh"
    assert len(PAGES) == 18, f"Expected 18 pages, got {len(PAGES)}"
    page_nums = [p["page"] for p in PAGES]
    assert page_nums == list(range(1, 19)), f"Non-contiguous pages: {page_nums}"

    qmap = {}
    for p in PAGES:
        assert p["sections"], f"Page {p['page']} has no sections"
        for s in p["sections"]:
            assert s["questions"], f"Page {p['page']} section {s['code']} has no questions"
            for q in s["questions"]:
                qid = q["id"]
                assert qid not in qmap, f"Duplicate QID: {qid}"
                assert q.get("prompt"), f"Empty prompt in {qid}"
                assert q.get("solution") or q.get("model_answer"), f"Empty solution in {qid}"
                qmap[qid] = q

    # Official answer-key verification assertions across all 3 assessment modules
    assert [it["answer"] for it in qmap["s2sc2as-p4-F1a"]["items"]] == ["R", "Q"]
    assert [it["answer"] for it in qmap["s2sc2as-p4-F2a"]["items"]] == ["W", "Y", "X"]
    assert qmap["s2sc2as-p5-G1"]["answer"].startswith("D")
    assert qmap["s2sc2as-p5-G5"]["answer"].startswith("D")
    assert qmap["s2sc2as-p6-G8"]["answer"].startswith("B")
    assert qmap["s2sc2as-p6-G9"]["answer"].startswith("C")
    assert qmap["s2sc2as-p7-H1ai"]["answer"] == "深"
    assert set(qmap["s2sc2as-p7-H1aii"]["answers"]) == {"妈妈", "外公"}
    assert qmap["s2sc2as-p8-H2a"]["answer"] == "蛹"
    assert qmap["s2sc2as-p9-Q1"]["answer"].startswith("D")
    assert qmap["s2sc2as-p9-Q3"]["answer"].startswith("B")
    assert qmap["s2sc2as-p10-Q7"]["answer"].startswith("D")
    assert qmap["s2sc2as-p10-Q10"]["answer"].startswith("A")
    assert set(qmap["s2sc2as-p11-B1"]["groups"][0]["answers"]) == {"P 猴子", "R 豹", "S 大象", "V 长颈鹿", "W 狮子"}
    assert [st["answer"] for st in qmap["s2sc2as-p12-D1"]["statements"]] == [True, True, False, False]
    assert qmap["s2sc2as-p14-Q1"]["answer"].startswith("D")
    assert qmap["s2sc2as-p14-Q4"]["answer"].startswith("C")
    assert qmap["s2sc2as-p15-Q7"]["answer"].startswith("D")
    assert qmap["s2sc2as-p15-Q10"]["answer"].startswith("B")
    assert [it["answer"] for it in qmap["s2sc2as-p16-A1"]["items"]] == ["作为草药", "提供食物", "提供氧气", "提供庇护所", "提供食物", "提供食物"]
    assert [st["answer"] for st in qmap["s2sc2as-p17-C1"]["statements"]] == [False, False, True, False, False, True]
    assert qmap["s2sc2as-p18-E1"]["answer"] == ["S", "U", "P", "R", "Q", "T"]
    print(f"[OK] data_s2_sc_v2_assessment verified: {len(PAGES)} pages, {len(qmap)} questions.")


if __name__ == "__main__":
    verify()
