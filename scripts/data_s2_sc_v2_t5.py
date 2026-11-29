# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 SC V2 Topic 5: 单元 5 植物 (All 24 Workbook Pages)."""


def _svg_cards(cards, cols=3, accent="#2563eb"):
    """Draw clean labeled diagram cards for experiments or plant stages."""
    w_card = 122
    h_card = 82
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
            f'<text x="{x + w_card / 2:.1f}" y="{y + 45}" font-size="22" text-anchor="middle">{icon}</text>'
            f'<text x="{x + w_card / 2:.1f}" y="{y + 69}" font-size="11.5" font-weight="700" fill="#1e293b" text-anchor="middle">{name}</text>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w} {total_h}" '
        f'class="wb-svg" style="max-width:{min(520, total_w)}px;" aria-label="植物实验图示">{"".join(elems)}</svg>'
    )


def _svg_growth_chart(day_labels, heights, leaf_counts, y_ticks, max_h=20, title="植物生长高度与叶子数量变化图"):
    """Draw a crisp plant-growth height & leaf-count diagram matching S06 & S21."""
    w, h = 440, 210
    base_y = 172
    top_y = 28
    span_y = base_y - top_y
    elems = [
        '<rect x="2" y="2" width="436" height="206" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>',
        '<line x1="56" y1="18" x2="56" y2="174" stroke="#0f172a" stroke-width="2"/>',
        '<line x1="56" y1="172" x2="418" y2="172" stroke="#0f172a" stroke-width="2"/>',
        '<text x="56" y="14" font-size="11" font-weight="800" fill="#1e293b" text-anchor="middle">高度 (cm)</text>',
        '<text x="422" y="176" font-size="11" font-weight="800" fill="#1e293b">天数</text>',
    ]
    for yt in y_ticks:
        yy = base_y - (yt / max_h) * span_y
        elems.append(
            f'<line x1="52" y1="{yy:.1f}" x2="412" y2="{yy:.1f}" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4,4"/>'
            f'<text x="46" y="{yy + 4:.1f}" font-size="11" font-weight="800" fill="#334155" text-anchor="end">{yt}</text>'
        )

    xs = [105, 195, 285, 375]
    for idx, (dl, ht, lc) in enumerate(zip(day_labels, heights, leaf_counts)):
        cx = xs[idx]
        stem_top = base_y - (ht / max_h) * span_y
        # Soil mound
        elems.append(f'<ellipse cx="{cx}" cy="{base_y}" rx="18" ry="3.5" fill="#92400e" opacity="0.35"/>')
        # Stem
        stem_w = 2.5 + idx * 0.9
        elems.append(
            f'<line x1="{cx}" y1="{base_y}" x2="{cx}" y2="{stem_top + 4:.1f}" stroke="#15803d" stroke-width="{stem_w:.1f}" stroke-linecap="round"/>'
        )
        # Draw exact count of leaves alternating left & right along stem
        # If odd count, put 1 leaf at apex + pairs below; if even, put pairs along stem
        remaining = lc
        if remaining % 2 == 1:
            elems.append(
                f'<ellipse cx="{cx}" cy="{stem_top + 2:.1f}" rx="5" ry="9" fill="#4ade80" stroke="#166534" stroke-width="1.2"/>'
            )
            remaining -= 1
        pairs = remaining // 2
        if pairs > 0:
            for pi in range(pairs):
                frac = (pi + 1) / (pairs + 1)
                ly = stem_top + 10 + frac * max(12, (base_y - stem_top - 18))
                l_rx = 7.5 + idx * 1.2
                l_ry = 4.2 + idx * 0.5
                elems.append(
                    f'<ellipse cx="{cx - l_rx - 2:.1f}" cy="{ly:.1f}" rx="{l_rx:.1f}" ry="{l_ry:.1f}" '
                    f'transform="rotate(-22 {cx - l_rx - 2:.1f} {ly:.1f})" fill="#4ade80" stroke="#166534" stroke-width="1.2"/>'
                    f'<ellipse cx="{cx + l_rx + 2:.1f}" cy="{ly:.1f}" rx="{l_rx:.1f}" ry="{l_ry:.1f}" '
                    f'transform="rotate(22 {cx + l_rx + 2:.1f} {ly:.1f})" fill="#4ade80" stroke="#166534" stroke-width="1.2"/>'
                )
        # Badge showing exact leaf count visually & day label
        elems.append(
            f'<text x="{cx}" y="191" font-size="11.5" font-weight="800" fill="#0f172a" text-anchor="middle">{dl}</text>'
            f'<text x="{cx}" y="203" font-size="10" font-weight="700" fill="#15803d" text-anchor="middle">({lc}片叶)</text>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" class="wb-svg" '
        f'style="max-width:440px;" aria-label="{title}">{"".join(elems)}</svg>'
    )


def _svg_stem_circles():
    """Draw the 4 stem-circumference circles P, Q, R, S for T5 Page 5 A5 (R < P < S < Q)."""
    items = [("P", 65, 16), ("Q", 155, 34), ("R", 240, 10), ("S", 325, 24)]
    elems = ['<rect x="2" y="2" width="386" height="106" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>']
    for lbl, cx, rad in items:
        elems.append(
            f'<circle cx="{cx}" cy="46" r="{rad}" fill="#dcfce7" stroke="#15803d" stroke-width="2.2"/>'
            f'<text x="{cx}" y="96" font-size="13" font-weight="800" fill="#0f172a" text-anchor="middle">{lbl}</text>'
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 110" class="wb-svg" '
        'style="max-width:390px;" aria-label="果树不同阶段茎的圆周 P Q R S">' + "".join(elems) + "</svg>"
    )


def _svg_plant_cycle_pqrs():
    """Draw the 4-stage clockwise plant life cycle P -> Q -> R -> S for T5 Page 19 B."""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 226" class="wb-svg" style="max-width:360px;" aria-label="植物的生长周期 P Q R S">'
        '<defs><marker id="arr-pl" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        '<path d="M0,1 L9,5 L0,9 Z" fill="#15803d"/></marker></defs>'
        '<rect x="125" y="95" width="130" height="36" rx="18" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>'
        '<text x="190" y="118" font-size="13.5" font-weight="800" fill="#14532d" text-anchor="middle">植物的生长</text>'
        # P (left)
        '<rect x="8" y="86" width="102" height="52" rx="10" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>'
        '<text x="59" y="108" font-size="13" font-weight="900" fill="#2563eb" text-anchor="middle">P · 🫘</text>'
        '<text x="59" y="128" font-size="11.5" font-weight="700" fill="#0f172a" text-anchor="middle">土里一颗豆</text>'
        # Q (top)
        '<rect x="130" y="10" width="120" height="52" rx="10" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>'
        '<text x="190" y="32" font-size="13" font-weight="900" fill="#2563eb" text-anchor="middle">Q · 🌱</text>'
        '<text x="190" y="52" font-size="11.5" font-weight="700" fill="#0f172a" text-anchor="middle">长出小嫩芽</text>'
        # R (right)
        '<rect x="270" y="86" width="102" height="52" rx="10" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>'
        '<text x="321" y="108" font-size="13" font-weight="900" fill="#2563eb" text-anchor="middle">R · 🌿</text>'
        '<text x="321" y="128" font-size="11.5" font-weight="700" fill="#0f172a" text-anchor="middle">高大绿幼苗</text>'
        # S (bottom)
        '<rect x="130" y="164" width="120" height="52" rx="10" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>'
        '<text x="190" y="186" font-size="13" font-weight="900" fill="#2563eb" text-anchor="middle">S · 🌺🍅</text>'
        '<text x="190" y="206" font-size="11.5" font-weight="700" fill="#0f172a" text-anchor="middle">有花朵和果实</text>'
        # Arrows clockwise: P -> Q -> R -> S -> P
        '<path d="M62,82 Q70,38 124,36" fill="none" stroke="#15803d" stroke-width="2.4" marker-end="url(#arr-pl)"/>'
        '<path d="M254,36 Q312,40 318,80" fill="none" stroke="#15803d" stroke-width="2.4" marker-end="url(#arr-pl)"/>'
        '<path d="M318,142 Q312,184 256,190" fill="none" stroke="#15803d" stroke-width="2.4" marker-end="url(#arr-pl)"/>'
        '<path d="M126,190 Q70,184 62,144" fill="none" stroke="#15803d" stroke-width="2.4" marker-end="url(#arr-pl)"/>'
        '</svg>'
    )


def _svg_pq_month_compare():
    """Draw before & 1-month-after pots P (6->8 leaves) and Q (6->2 wilted leaves) for T5 Page 24 B2."""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 150" class="wb-svg" style="max-width:440px;" aria-label="植物 P 和 Q 实验前与一个月后对比图">'
        '<rect x="2" y="2" width="206" height="146" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        '<rect x="232" y="2" width="206" height="146" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        '<text x="105" y="20" font-size="12.5" font-weight="800" fill="#1e293b" text-anchor="middle">实验前</text>'
        '<text x="335" y="20" font-size="12.5" font-weight="800" fill="#1e293b" text-anchor="middle">一个月后</text>'
        '<text x="219" y="82" font-size="22" font-weight="900" fill="#2563eb" text-anchor="middle">➜</text>'
        # Before P
        '<rect x="22" y="30" width="76" height="106" rx="8" fill="#ffffff" stroke="#94a3b8"/>'
        '<text x="60" y="54" font-size="11" font-weight="800" fill="#2563eb" text-anchor="middle">💧 浇水</text>'
        '<text x="60" y="82" font-size="24" text-anchor="middle">🪴</text>'
        '<text x="60" y="106" font-size="11.5" font-weight="800" fill="#15803d" text-anchor="middle">6 片叶子</text>'
        '<text x="60" y="126" font-size="12" font-weight="900" fill="#0f172a" text-anchor="middle">植物 P</text>'
        # Before Q
        '<rect x="112" y="30" width="76" height="106" rx="8" fill="#ffffff" stroke="#94a3b8"/>'
        '<text x="150" y="54" font-size="11" font-weight="800" fill="#dc2626" text-anchor="middle">🚫 不浇水</text>'
        '<text x="150" y="82" font-size="24" text-anchor="middle">🪴</text>'
        '<text x="150" y="106" font-size="11.5" font-weight="800" fill="#15803d" text-anchor="middle">6 片叶子</text>'
        '<text x="150" y="126" font-size="12" font-weight="900" fill="#0f172a" text-anchor="middle">植物 Q</text>'
        # After P
        '<rect x="252" y="30" width="76" height="106" rx="8" fill="#ecfdf5" stroke="#10b981"/>'
        '<text x="290" y="54" font-size="11" font-weight="800" fill="#059669" text-anchor="middle">茁壮成长</text>'
        '<text x="290" y="82" font-size="24" text-anchor="middle">🌿</text>'
        '<text x="290" y="106" font-size="11.5" font-weight="800" fill="#047857" text-anchor="middle">8 片叶子</text>'
        '<text x="290" y="126" font-size="12" font-weight="900" fill="#0f172a" text-anchor="middle">植物 P</text>'
        # After Q
        '<rect x="342" y="30" width="76" height="106" rx="8" fill="#fef2f2" stroke="#ef4444"/>'
        '<text x="380" y="54" font-size="11" font-weight="800" fill="#dc2626" text-anchor="middle">快要枯萎</text>'
        '<text x="380" y="82" font-size="24" text-anchor="middle">🥀</text>'
        '<text x="380" y="106" font-size="11.5" font-weight="800" fill="#b91c1c" text-anchor="middle">2 片叶子</text>'
        '<text x="380" y="126" font-size="12" font-weight="900" fill="#0f172a" text-anchor="middle">植物 Q</text>'
        '</svg>'
    )


META = {
    "id": "s2-sc-v2-t5",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "SC",
    "subject_zh": "科学",
    "volume": "V2",
    "topic_num": 5,
    "ui_lang": "zh",
    "title_zh": "单元 5：植物",
    "title_en": "Topic 5: Plants",
    "subtitle": "CW Tuition Centre · S2 SC V2 完整互动练习册（第 1–24 页 · 植物的重要性、种子发芽与植物生长的基本需求及变化）",
    "accent": "#2563eb",
    "accent_dark": "#1d4ed8",
    "accent_soft": "#eff6ff",
    "drive_source_url": "https://drive.google.com/file/d/1QX9_x5ltai2pNiLIaj485CSumWC05DII/view",
    "lab_type": "s2_sc_lab",
    "lab_config": {
        "title": "单元 5：植物 · 核心概念思维导图",
        "cards": [
            {
                "group": "植物的重要性",
                "icon": "🌳",
                "term": "植物对人类和动物的重要性",
                "summary": "植物为人类和动物提供食物、氧气、庇护所、天然草药及制作材料（如木材、纸张、竹筏等）。",
                "example": "松鼠和小鸟在树上筑巢（庇护所）；牛羊吃草、人吃蔬果（食物）；植物光合作用排出氧气。",
            },
            {
                "group": "种子发芽",
                "icon": "🫘",
                "term": "种子发芽的三个基本需求",
                "summary": "种子发芽需要：水（水分）、空气、适中的温度。注意：种子发芽时不需要阳光和土壤！",
                "example": "放在室温湿棉花上的绿豆会发芽；放在冰箱冷冻室、干棉花或浸在食油里的种子不会发芽。",
            },
            {
                "group": "植物的生长",
                "icon": "🌱",
                "term": "植物生长的过程与变化",
                "summary": "植物生长过程：种子 → 发芽（先长幼根，再长芽） → 幼苗（长出茎和叶子） → 开花 → 结果。成长时，叶子数量、叶子大小、茎的圆周和植物高度都会增加。",
                "example": "从第 4 天到第 16 天，绿豆幼苗从 5 cm 长高到 20 cm，叶子从 2 片增加到 11 片。",
            },
            {
                "group": "植物生长的需求",
                "icon": "☀️",
                "term": "植物生长的基本需求",
                "summary": "生长中的植物需要水、空气和阳光三种基本需求，缺少任何一项都会枯萎甚至死亡。",
                "example": "放进黑箱子缺阳光、不浇水缺水分、叶片涂油或用塑料袋密封缺空气，幼苗都会枯萎。",
            },
            {
                "group": "茁壮成长",
                "icon": "🪴",
                "term": "养分与施肥",
                "summary": "土壤和肥料里含有植物所需的养分（养料）。定时施肥能让植物长得更茁壮，开花多、结果多、增加产量。",
                "example": "虽然提供了水、空气和阳光，但如果不施肥缺乏养料，植物就会长得不够茁壮。",
            },
        ],
        "classify": {
            "title": "科学分类挑战：种子发芽需求 vs 生长后额外需求",
            "instruction": "先点击目标分类箱，再把下方卡片正确归类！（区分“种子发芽时的基本需求”和“长出绿叶后才需要或帮助茁壮成长的条件”）",
            "groups": [
                {"id": "germ", "label": "🫘 种子发芽的 3 个基本需求", "color": "#2563eb"},
                {"id": "grow", "label": "🌿 幼苗生长/茁壮成长才需要", "color": "#059669"},
            ],
            "items": [
                {"label": "💧 水（水分）", "group": "germ"},
                {"label": "🌬️ 空气", "group": "germ"},
                {"label": "🌡️ 适中的温度", "group": "germ"},
                {"label": "☀️ 阳光（制造食物）", "group": "grow"},
                {"label": "🧪 肥料 / 养料", "group": "grow"},
                {"label": "🪴 土壤（提供养分与支撑）", "group": "grow"},
            ],
        },
        "experiment": {
            "title": "种子发芽与植物生长条件互动实验台",
            "prompt": "点击切换不同实验条件，观察种子或幼苗的变化与科学结论！",
            "cases": [
                {
                    "label": "💧 室温 + 湿棉花（敞口）",
                    "icon": "🌱",
                    "status": "ok",
                    "result": "几天后种子顺利发芽，先长出幼根，再长出嫩芽！",
                    "conclusion": "种子同时获得了水、空气和适中的温度三个基本需求，因此成功发芽。",
                },
                {
                    "label": "❄️ 冰箱冷冻室 / 🔥 热水",
                    "icon": "🫘",
                    "status": "err",
                    "result": "种子没有发芽，保持不变。",
                    "conclusion": "温度太低（冰箱）或温度太高（热水）都不适合种子发芽；种子需要适中的温度。",
                },
                {
                    "label": "🛢️ 叶片涂油 / 🛍️ 塑料袋密封",
                    "icon": "🥀",
                    "status": "warn",
                    "result": "幼苗逐渐枯萎！",
                    "conclusion": "油层或密封塑料袋阻隔了空气，植物缺少空气无法呼吸和制造食物。",
                },
                {
                    "label": "☀️ 阳光 + 💧 水 + 🌬️ 空气 + 🧪 施肥",
                    "icon": "🌺",
                    "status": "ok",
                    "result": "植物长得更茁壮，叶片翠绿，开花多、结果多、产量增加！",
                    "conclusion": "满足水、空气、阳光基本需求并定时施肥提供养分，植物才能最健康地成长。",
                },
            ],
        },
    },
    "modules": [
        {"id": "m1", "label": "Module 1 · 同步练习与备考区（第 1–6 页）", "pages": [1, 2, 3, 4, 5, 6]},
        {"id": "m2", "label": "Module 2 · 巩固强化练习（第 7–15 页）", "pages": [7, 8, 9, 10, 11, 12, 13, 14, 15]},
        {"id": "m3", "label": "Module 3 · 课本同步练习一至三（第 16–20 页）", "pages": [16, 17, 18, 19, 20]},
        {"id": "m4", "label": "Module 4 · 评估 5（第 21–24 页）", "pages": [21, 22, 23, 24]},
    ],
}

PAGES = [
    # ===================== PAGE 1 (S04: 植物对人类和动物的重要性 A 1-8) =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 植物对人类和动物的重要性（A 1–8）",
        "sections": [
            {
                "code": "A",
                "title": "植物对人类和动物有什么重要性？在空格里写上代表答案的英文字母。（答案可重复使用）[5.1.1 TP1]",
                "skill": "辨认植物对人类和动物的六大重要性",
                "stimulus": (
                    "<b>选项代号：</b>"
                    "<b>A</b> 提供庇护所 &nbsp;|&nbsp; <b>B</b> 提供食物 &nbsp;|&nbsp; <b>C</b> 制成药物 &nbsp;|&nbsp; "
                    "<b>D</b> 提供制作材料 &nbsp;|&nbsp; <b>E</b> 提供氧气 &nbsp;|&nbsp; <b>F</b> 天然草药"
                ),
                "questions": [
                    {
                        "id": "s2sc2t5-p1-A1",
                        "num": "1–8",
                        "type": "word_bank",
                        "prompt": "观察下面 8 幅图，选出各图代表的植物重要性代号（A–F，可重复使用）：",
                        "bank": ["A", "B", "C", "D", "E", "F"],
                        "allow_reuse": True,
                        "items": [
                            {"before": "<b>1.</b> 🪵 木头制成的桌子：", "after": "", "answer": "D"},
                            {"before": "<b>2.</b> 🐿️ 松鼠住在树洞里：", "after": "", "answer": "A"},
                            {"before": "<b>3.</b> 🌬️ 人们在树林间大口呼吸新鲜空气：", "after": "", "answer": "E"},
                            {"before": "<b>4.</b> 🎋 竹子扎成的竹筏：", "after": "", "answer": "D"},
                            {"before": "<b>5.</b> 🐐 山羊在草地上吃青草：", "after": "", "answer": "B"},
                            {"before": "<b>6.</b> 🍉 榴莲、香蕉、西瓜、红毛丹等各种水果：", "after": "", "answer": "B"},
                            {"before": "<b>7.</b> 💊 灵芝与瓶装灵芝药丸：", "after": "", "answer": "C"},
                            {"before": "<b>8.</b> 🐱 生病的小猫啃食青草：", "after": "", "answer": "F"},
                        ],
                        "solution": "1. D（提供制作材料）；2. A（提供庇护所）；3. E（提供氧气）；4. D（提供制作材料）；5. B（提供食物）；6. B（提供食物）；7. C（制成药物）；8. F（天然草药）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 2 (S05: B 种子不发芽原因 · C 思维导图) =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 种子发芽的基本需求（B 不发芽原因 · C 思维导图）",
        "sections": [
            {
                "code": "B",
                "title": "为什么这些种子都不能发芽？选出种子不发芽的原因。（答案可超过一个）[5.1.2 TP2]",
                "skill": "分析种子无法发芽所缺少的条件",
                "questions": [
                    {
                        "id": "s2sc2t5-p2-B1",
                        "num": "1",
                        "type": "multi_select",
                        "prompt": "<b>实验 1：</b>盖紧<b>瓶盖</b>的干瓶子里放着<b>种子</b>和一包<b>除氧剂</b>（没有水）。为什么种子不发芽？",
                        "options": ["(a) 温度太高", "(b) 缺少空气", "(c) 温度太低", "(d) 缺少水分"],
                        "answers": ["(b) 缺少空气", "(d) 缺少水分"],
                        "solution": "瓶盖密封且有除氧剂导致缺少空气 (b)，同时瓶内没有水导致缺少水分 (d)。答案：(b)、(d)。",
                    },
                    {
                        "id": "s2sc2t5-p2-B2",
                        "num": "2",
                        "type": "multi_select",
                        "prompt": "<b>实验 2：</b>室温敞口干杯子里放着干<b>种子</b>（没有湿棉花）。为什么种子不发芽？",
                        "options": ["(a) 温度太高", "(b) 缺少空气", "(c) 温度太低", "(d) 缺少水分"],
                        "answers": ["(d) 缺少水分"],
                        "solution": "杯子敞口有空气、室温适中，但没有水，缺少水分。答案：(d)。",
                    },
                    {
                        "id": "s2sc2t5-p2-B3",
                        "num": "3",
                        "type": "multi_select",
                        "prompt": "<b>实验 3：</b>敞口杯子里有<b>湿棉花</b>，但种子是<b>涂上油的种子</b>。为什么种子不发芽？",
                        "options": ["(a) 温度太高", "(b) 缺少空气", "(c) 温度太低", "(d) 缺少水分"],
                        "answers": ["(b) 缺少空气"],
                        "solution": "油层隔绝了空气，使种子无法获得空气。答案：(b)。",
                    },
                    {
                        "id": "s2sc2t5-p2-B4",
                        "num": "4",
                        "type": "multi_select",
                        "prompt": "<b>实验 4：</b>干碟子上的<b>种子</b>被放进冰箱<b>冷冻室</b>里（没有湿棉花）。为什么种子不发芽？",
                        "options": ["(a) 温度太高", "(b) 缺少空气", "(c) 温度太低", "(d) 缺少水分"],
                        "answers": ["(c) 温度太低", "(d) 缺少水分"],
                        "solution": "冷冻室里温度太低 (c)，而且碟子里没有水缺少水分 (d)。答案：(c)、(d)。",
                    },
                    {
                        "id": "s2sc2t5-p2-B5",
                        "num": "5",
                        "type": "multi_select",
                        "prompt": "<b>实验 5：</b>杯子里有<b>湿棉花</b>和<b>种子</b>，并倒入冒热气的<b>热水</b>。为什么种子不发芽？",
                        "options": ["(a) 温度太高", "(b) 缺少空气", "(c) 温度太低", "(d) 缺少水分"],
                        "answers": ["(a) 温度太高"],
                        "solution": "热水的温度太高，会烫伤种子使它无法发芽。答案：(a)。",
                    },
                ],
            },
            {
                "code": "C",
                "title": "完成以下的思维导图。[5.1.2 TP2 i-THINK]",
                "skill": "归纳种子发芽的三个基本需求",
                "questions": [
                    {
                        "id": "s2sc2t5-p2-C1",
                        "num": "C",
                        "type": "word_bank",
                        "prompt": "选出<b>种子发芽的基本需求</b>填入气泡图的 3 个空格中：",
                        "bank": ["空气", "水分", "适中的温度", "阳光", "土壤"],
                        "items": [
                            {"before": "🌬️ 基本需求 1（气体）：", "after": "", "answer": "空气"},
                            {"before": "💧 基本需求 2（液体）：", "after": "", "answer": "水分"},
                            {"before": "🌡️ 基本需求 3（不冷不热）：", "after": "", "answer": "适中的温度"},
                        ],
                        "solution": "种子发芽的三个基本需求是：空气、水分、适中的温度（不需要阳光和土壤）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 3 (S06: 植物的生长 A 表格与结论 · B 排序) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 植物的生长（A 成长记录表 · B 生长过程排序）",
        "sections": [
            {
                "code": "A",
                "title": "仔细观察以下植物，在表格里记录它的成长变化。接着，圈出正确的答案以完成结论。[5.1.3 TP3]",
                "skill": "观察并记录植物高度与叶子数量的变化",
                "stimulus": _svg_growth_chart(["第 4 天", "第 8 天", "第 12 天", "第 16 天"], [5, 10, 15, 20], [2, 4, 7, 11], [5, 10, 15, 20], max_h=20),
                "questions": [
                    {
                        "id": "s2sc2t5-p3-A1",
                        "num": "A1",
                        "type": "data_table",
                        "prompt": "根据上图，填写植物在第 4、8、12、16 天的高度和叶子数量：",
                        "headers": ["天数", "4", "8", "12", "16"],
                        "rows": [
                            {
                                "label": "高度 (cm)",
                                "cells": [
                                    {"answers": ["5"], "display": "5"},
                                    {"answers": ["10"], "display": "10"},
                                    {"answers": ["15"], "display": "15"},
                                    {"answers": ["20"], "display": "20"},
                                ],
                            },
                            {
                                "label": "叶子的数量 (片)",
                                "cells": [
                                    {"answers": ["2"], "display": "2"},
                                    {"answers": ["4"], "display": "4"},
                                    {"answers": ["7"], "display": "7"},
                                    {"answers": ["11"], "display": "11"},
                                ],
                            },
                        ],
                        "solution": "高度 (cm)：5、10、15、20；叶子的数量 (片)：2、4、7、11。",
                    },
                    {
                        "id": "s2sc2t5-p3-A2",
                        "num": "结论",
                        "type": "inline_choice",
                        "prompt": "圈出正确的答案以完成结论：",
                        "segments": [
                            "结论：植物在成长时，其高度和叶子的数量会（",
                            {"options": ["增加", "减少"], "answer": "增加"},
                            "）。",
                        ],
                        "solution": "随着天数增加，植物的高度从 5 cm 增至 20 cm，叶子从 2 片增至 11 片，两者都会增加。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "顺序排列植物的生长过程。[5.1.4 TP4]",
                "skill": "按成长先后顺序排列种子至成年植物",
                "questions": [
                    {
                        "id": "s2sc2t5-p3-B1",
                        "num": "B",
                        "type": "word_bank",
                        "prompt": (
                            "观察下面 5 个生长阶段（P–T），填入 4 个空格以完成顺序排列（其中第 4 步已给出 <b>P</b>）："
                            + _svg_cards(
                                [
                                    ("P", "🌿", "4叶幼苗根茂密"),
                                    ("Q", "🌱", "刚发芽小芽+小根"),
                                    ("R", "🌽", "高大成年多叶植株"),
                                    ("S", "🎍", "嫩茎向上抽出2叶"),
                                    ("T", "🫘", "土里刚开始萌动种子"),
                                ],
                                cols=3,
                                accent="#15803d",
                            )
                        ),
                        "bank": ["T", "Q", "S", "R"],
                        "items": [
                            {"before": "生长过程：第 1 步 ", "after": " →", "answer": "T"},
                            {"before": "第 2 步 ", "after": " →", "answer": "Q"},
                            {"before": "第 3 步 ", "after": " → <b>P</b> →", "answer": "S"},
                            {"before": "第 5 步 ", "after": "", "answer": "R"},
                        ],
                        "solution": "生长过程顺序为：T（种子开始发芽）→ Q（长出幼根和嫩芽）→ S（嫩茎抽长）→ P（幼苗长叶）→ R（成年植株）。填入：T、Q、S、R。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 4 (S07: C 枯萎原因 · D 忠仁的疑问 · E 情况与后果) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 植物生长的基本需求与生态影响（C、D、E）",
        "sections": [
            {
                "code": "C",
                "title": "为什么以下的植物会枯萎？在空格里写出代表其原因的英文字母。[5.1.5 TP5]",
                "skill": "辨别植物枯萎所缺少的基本需求",
                "stimulus": "<b>原因代号：</b><b>P</b> 缺少水 &nbsp;|&nbsp; <b>Q</b> 缺少空气 &nbsp;|&nbsp; <b>R</b> 缺少阳光",
                "questions": [
                    {
                        "id": "s2sc2t5-p4-C1",
                        "num": "1–3",
                        "type": "word_bank",
                        "prompt": "观察 3 组盆栽实验，为每组选出正确的枯萎原因代号（P、Q、R）：",
                        "bank": ["P", "Q", "R"],
                        "items": [
                            {"before": "<b>1.</b> 📦 盆栽被罩在<b>黑盒子</b>里（外面有太阳）→ 枯萎：", "after": "", "answer": "R"},
                            {"before": "<b>2.</b> 🚫 浇水壶被打叉（<b>没有浇水</b>）→ 枯萎：", "after": "", "answer": "P"},
                            {"before": "<b>3.</b> 🛢️ 在植物叶片上滴涂<b>油层</b> → 枯萎：", "after": "", "answer": "Q"},
                        ],
                        "solution": "1. R（黑盒子遮挡阳光，缺少阳光）；2. P（没有浇水，缺少水）；3. Q（叶片涂油阻隔气体进出，缺少空气）。",
                    },
                ],
            },
            {
                "code": "D",
                "title": "根据忠仁的疑问，回答问题。在正确的答案旁画 ✓。[5.1.5 TP5 KBAT]",
                "skill": "区分植物基本需求与施肥养分的作用",
                "stimulus": "🧒 <b>忠仁说：</b>“我为植物提供了所有的基本需求，但是植物还是不够茁壮。为什么会这样呢？”",
                "questions": [
                    {
                        "id": "s2sc2t5-p4-D1",
                        "num": "1",
                        "type": "multi_select",
                        "prompt": "忠仁提供了植物哪些<b>基本需求</b>？（选出全部正确的答案）",
                        "options": ["阳光", "水", "空气", "花盆", "肥料"],
                        "answers": ["阳光", "水", "空气"],
                        "solution": "植物生长的三大基本需求是：阳光、水、空气（花盆和肥料不是基本需求）。",
                    },
                    {
                        "id": "s2sc2t5-p4-D2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "你会建议忠仁什么方法，好让他的植物长得更茁壮？",
                        "options": ["为植物浇更多的水", "为植物施肥"],
                        "answer": "为植物施肥",
                        "solution": "施肥可以为植物提供充足的养分，使植物长得更茁壮。答案：为植物施肥。",
                    },
                ],
            },
            {
                "code": "E",
                "title": "以下情况会带来什么后果？圈出正确的答案。（答案可超过一个）[TP6 KBAT]",
                "skill": "预测环境变化对人类和动物的影响",
                "questions": [
                    {
                        "id": "s2sc2t5-p4-E1",
                        "num": "1",
                        "type": "multi_select",
                        "prompt": "<b>情况 1：砍伐森林</b><br>后果：动物失去（选出全部正确的答案）。",
                        "options": ["食物来源", "空气", "庇护所"],
                        "answers": ["食物来源", "庇护所"],
                        "solution": "砍伐森林使林中的树木消失，动物失去食物来源和庇护所。",
                    },
                    {
                        "id": "s2sc2t5-p4-E2",
                        "num": "2",
                        "type": "multi_select",
                        "prompt": "<b>情况 2：干旱</b><br>后果：人类和动物失去（选出全部正确的答案）。",
                        "options": ["食物来源", "空气"],
                        "answers": ["食物来源"],
                        "solution": "干旱导致农作物和植物缺水枯死，人类和动物失去食物来源。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 5 (S08: 全能备考区 A 1-5) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 全能备考区（A 选择题 1–5）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。",
                "skill": "单元 5 综合选择题练习",
                "questions": [
                    {
                        "id": "s2sc2t5-p5-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "香蕉树对猴子的重要性是什么？",
                        "options": ["A 提供庇护所", "B 提供食物", "C 提供水", "D 提供天然草药"],
                        "answer": "B 提供食物",
                        "solution": "香蕉树结出的香蕉是猴子爱吃的食物，因此为猴子提供食物。答案：B。",
                    },
                    {
                        "id": "s2sc2t5-p5-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": (
                            "哪个杯子里的种子会发芽？"
                            + _svg_cards(
                                [
                                    ("A", "🌱", "敞口+种子+湿棉花"),
                                    ("B", "🔒", "盖子+干种子"),
                                    ("C", "🔥", "食油+热水+种子"),
                                    ("D", "❄️", "冰箱里的种子"),
                                ],
                                cols=2,
                            )
                        ),
                        "options": ["A 敞口杯：种子 + 湿棉花", "B 盖紧盖子：干种子", "C 食油 + 热水 + 种子", "D 放在冰箱里的种子"],
                        "answer": "A 敞口杯：种子 + 湿棉花",
                        "solution": "只有 A 同时具备水分（湿棉花）、空气（敞口）和适中的温度，因此种子会发芽。答案：A。",
                    },
                    {
                        "id": "s2sc2t5-p5-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "哪项<b>不是</b>种子发芽的条件？",
                        "options": ["A 水", "B 空气", "C 土壤", "D 适中的温度"],
                        "answer": "C 土壤",
                        "solution": "种子发芽只需要水、空气和适中的温度，不需要土壤（放在湿棉花上也能发芽）。答案：C。",
                    },
                    {
                        "id": "s2sc2t5-p5-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "哪种情况能够证明植物正在成长？",
                        "options": ["A 叶子变黄", "B 叶子越来越大", "C 叶子的形状改变", "D 叶子变干"],
                        "answer": "B 叶子越来越大",
                        "solution": "植物成长时，叶子的数量和大小、茎的圆周以及高度都会增加。叶子越来越大证明植物正在成长。答案：B。",
                    },
                    {
                        "id": "s2sc2t5-p5-A5",
                        "num": "5",
                        "type": "choice",
                        "prompt": (
                            "图 1 显示一棵果树在不同阶段时，茎的圆周。"
                            + _svg_stem_circles()
                            + "<br>根据果树的生长过程，选出正确的排列。"
                        ),
                        "options": ["A Q → S → P → R", "B R → P → S → Q", "C R → S → P → Q", "D S → Q → P → R"],
                        "answer": "B R → P → S → Q",
                        "solution": "植物生长时茎的圆周逐渐变粗（由小到大）：R（最小）→ P（较小）→ S（较大）→ Q（最大）。答案：B。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 6 (S09: 全能备考区 B 1-2) =====================
    {
        "page": 6,
        "module": "m1",
        "title": "第 6 页 · 全能备考区（B 回答问题 1–2）",
        "sections": [
            {
                "code": "B",
                "title": "回答问题。",
                "skill": "分析发芽对比实验与说明植物的重要性",
                "questions": [
                    {
                        "id": "s2sc2t5-p6-B1a",
                        "num": "1(a)",
                        "type": "choice",
                        "prompt": (
                            "图 1 显示爱丽所进行的一项实验："
                            + _svg_cards([("杯子 P", "💧", "棉花 + 种子 + 滴水"), ("杯子 Q", "🫘", "干棉花 + 种子（不加水）")], cols=2)
                            + "<br>为什么她要进行这项实验？为了想知道种子发芽时……"
                        ),
                        "options": ["是否需要适中的温度。", "是否需要水分。"],
                        "answer": "是否需要水分。",
                        "solution": "杯子 P 和杯子 Q 的唯一不同之处在于 P 加了水而 Q 没有加水，所以实验目的是测试种子发芽是否需要水分。",
                    },
                    {
                        "id": "s2sc2t5-p6-B1b",
                        "num": "1(b)",
                        "type": "choice",
                        "prompt": "哪个杯子里的种子会发芽？圈出正确的答案。",
                        "options": ["杯子 P", "杯子 Q"],
                        "answer": "杯子 P",
                        "solution": "杯子 P 的棉花加水湿润，且有空气与适中温度，因此杯子 P 里的种子会发芽。",
                    },
                    {
                        "id": "s2sc2t5-p6-B2",
                        "num": "2",
                        "type": "text",
                        "prompt": "图 2 显示一只<b>松鼠</b>站在长满果实的<b>大树枝干</b>上，旁边还有一个<b>树洞</b>。<br>根据图 2，写出植物对动物的重要性。",
                        "display": "植物为动物提供食物和庇护所。",
                        "answers": [
                            "植物为动物提供食物和庇护所。",
                            "植物为动物提供食物和庇护所",
                            "提供食物和庇护所",
                            "提供庇护所和食物",
                        ],
                        "accept_keywords": [["食物"], ["庇护所", "栖息地"]],
                        "solution": "图中有果实供松鼠食用，还有树洞供松鼠栖息，说明：植物为动物提供食物和庇护所。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 7 (S10: 巩固 A 1-2) =====================
    {
        "page": 7,
        "module": "m2",
        "title": "第 7 页 · 植物对人类和动物的重要性（A 1–2）",
        "sections": [
            {
                "code": "A",
                "title": "填写正确的答案。",
                "skill": "说明植物提供食物和氧气",
                "questions": [
                    {
                        "id": "s2sc2t5-p7-A1",
                        "num": "1",
                        "type": "text",
                        "prompt": "🥬 图中展示农夫收割蔬菜、男孩吃饭菜水果、松鼠吃果子、牛和山羊吃草。<br>植物会进行光合作用，它为人类和动物提供 ______ 。",
                        "display": "食物",
                        "answers": ["食物"],
                        "solution": "植物通过光合作用制造养分，为人类和动物提供食物。",
                    },
                    {
                        "id": "s2sc2t5-p7-A2",
                        "num": "2",
                        "type": "text",
                        "prompt": "🌬️ 图中展示小朋友和动物们在大树与草地间呼吸新鲜空气。<br>植物在制造食物的过程中，会吸入二氧化碳，排出氧气。因此，植物提供人类和动物所需的 ______ 。",
                        "display": "氧气",
                        "answers": ["氧气"],
                        "solution": "植物光合作用排出氧气，提供人类和动物呼吸所需的氧气。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 8 (S11: 巩固 A 3-4) =====================
    {
        "page": 8,
        "module": "m2",
        "title": "第 8 页 · 植物对人类和动物的重要性（A 3–4）",
        "sections": [
            {
                "code": "A",
                "title": "填写正确的答案。",
                "skill": "说明植物提供庇护所与材料来源",
                "questions": [
                    {
                        "id": "s2sc2t5-p8-A3",
                        "num": "3",
                        "type": "text",
                        "prompt": "🏠 图中展示人类砍伐木材建造房屋，猴子和鸟儿在树上栖息造窝。<br>人类利用植物各部分来建造房屋，而动物则在树上造窝。因此，植物为人类和动物提供 ______ 。",
                        "display": "庇护所",
                        "answers": ["庇护所"],
                        "solution": "植物为人类和动物提供遮风挡雨的庇护所。",
                    },
                    {
                        "id": "s2sc2t5-p8-A4",
                        "num": "4",
                        "type": "text",
                        "prompt": (
                            "🪵 图中展示植物的各部分用途：树干→桥梁、树皮→纸张、树根→叶子/草药、果实→食油/椰浆/牛油等、果壳→扑满/装饰品。<br>"
                            "植物的各部分都有用处。它是一些产品的 ______ 来源。"
                        ),
                        "display": "材料",
                        "answers": ["材料", "原材料", "制作材料"],
                        "solution": "植物各部分可制成桥梁、纸张、食油、工艺品等，是许多产品的材料来源。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 9 (S12: 巩固 B 1-3 种子发芽对比实验) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 种子发芽的基本需求（B 实验判断与结论 1–3）",
        "sections": [
            {
                "code": "B",
                "title": "会发芽的种子画“✓”，不会的画“✗”。然后在横线上写出答案。",
                "skill": "通过三组对照实验验证水、空气与适当温度的作用",
                "questions": [
                    {
                        "id": "s2sc2t5-p9-B1a",
                        "num": "1(判断)",
                        "type": "true_false_group",
                        "prompt": "<b>实验 1（水）：</b>判断哪组种子会发芽（✓）或不会发芽（✗）：",
                        "labels": ["✓ 会发芽", "✗ 不会发芽"],
                        "statements": [
                            {"text": "左图：放在<b>湿棉花</b>上的种子", "answer": True},
                            {"text": "右图：放在<b>干棉花</b>上的种子", "answer": False},
                        ],
                        "solution": "湿棉花上的种子会发芽（✓）；干棉花上的种子不会发芽（✗）。",
                    },
                    {
                        "id": "s2sc2t5-p9-B1b",
                        "num": "1(填空)",
                        "type": "inline_choice",
                        "prompt": "完成实验 1 的结论：",
                        "segments": [
                            "有水，种子",
                            {"options": ["会", "不会"], "answer": "会"},
                            "发芽；没有水，种子",
                            {"options": ["会", "不会"], "answer": "不会"},
                            "发芽。",
                        ],
                        "solution": "有水，种子会发芽；没有水，种子不会发芽。",
                    },
                    {
                        "id": "s2sc2t5-p9-B2a",
                        "num": "2(判断)",
                        "type": "true_false_group",
                        "prompt": "<b>实验 2（空气）：</b>判断哪组种子会发芽（✓）或不会发芽（✗）：",
                        "labels": ["✓ 会发芽", "✗ 不会发芽"],
                        "statements": [
                            {"text": "左图：装在<b>密封塑料袋</b>里的湿棉花与种子", "answer": False},
                            {"text": "右图：放在<b>敞口培养皿</b>里的湿棉花与种子", "answer": True},
                        ],
                        "solution": "密封塑料袋缺少空气，不会发芽（✗）；敞口培养皿有空气也有水，会发芽（✓）。",
                    },
                    {
                        "id": "s2sc2t5-p9-B2b",
                        "num": "2(填空)",
                        "type": "inline_choice",
                        "prompt": "完成实验 2 的结论：",
                        "segments": [
                            "有空气，种子",
                            {"options": ["会", "不会"], "answer": "会"},
                            "发芽；没有空气，种子",
                            {"options": ["会", "不会"], "answer": "不会"},
                            "发芽。",
                        ],
                        "solution": "有空气，种子会发芽；没有空气，种子不会发芽。",
                    },
                    {
                        "id": "s2sc2t5-p9-B3a",
                        "num": "3(判断)",
                        "type": "true_false_group",
                        "prompt": "<b>实验 3（适当的温度）：</b>判断哪组种子会发芽（✓）或不会发芽（✗）：",
                        "labels": ["✓ 会发芽", "✗ 不会发芽"],
                        "statements": [
                            {"text": "左图：放在<b>室温</b>敞口瓶湿棉花里的种子", "answer": True},
                            {"text": "右图：放在<b>冰箱</b>湿棉花里的种子", "answer": False},
                        ],
                        "solution": "室温下的种子会发芽（✓）；放进冰箱的种子因温度太低不会发芽（✗）。",
                    },
                    {
                        "id": "s2sc2t5-p9-B3b",
                        "num": "3(填空)",
                        "type": "inline_choice",
                        "prompt": "完成实验 3 的结论：",
                        "segments": [
                            "有适当的温度，种子",
                            {"options": ["会", "不会"], "answer": "会"},
                            "发芽；没有适当的温度，种子",
                            {"options": ["会", "不会"], "answer": "不会"},
                            "发芽。",
                        ],
                        "solution": "有适当的温度，种子会发芽；没有适当的温度，种子不会发芽。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 10 (S13: 巩固 C 排序与词库填空) =====================
    {
        "page": 10,
        "module": "m2",
        "title": "第 10 页 · 植物的生长变化（C 顺序排列与过程描述）",
        "sections": [
            {
                "code": "C",
                "title": "顺序排列种子发芽至成长的过程，然后，回答下题。",
                "skill": "掌握种子发芽至开花结果的 6 个阶段",
                "questions": [
                    {
                        "id": "s2sc2t5-p10-C1",
                        "num": "C(排序)",
                        "type": "order",
                        "prompt": (
                            "观察下方 6 幅图（P–U），按种子发芽至开花结果的先后顺序排列："
                            + _svg_cards(
                                [
                                    ("P", "🌸", "成年植株开花"),
                                    ("Q", "🌿", "长出茎和4片叶"),
                                    ("R", "🌱", "刚出芽2片小叶"),
                                    ("S", "🫘", "一颗种子"),
                                    ("T", "🍅", "植株结出果实"),
                                    ("U", "🪱", "种子长出幼根和芽"),
                                ],
                                cols=3,
                                accent="#15803d",
                            )
                        ),
                        "items": ["P", "Q", "R", "S", "T", "U"],
                        "answer": ["S", "U", "R", "Q", "P", "T"],
                        "solution": "顺序排列：S（种子）→ U（发芽长出幼根与芽）→ R（小幼苗 2 叶）→ Q（长出茎与多叶）→ P（开花）→ T（结果）。",
                    },
                    {
                        "id": "s2sc2t5-p10-C2",
                        "num": "①–⑦",
                        "type": "word_bank",
                        "prompt": "从词库中选出正确的词语完成植物的成长过程说明：",
                        "bank": ["芽", "种子", "叶子", "果实", "幼根", "茎", "开花"],
                        "items": [
                            {"before": "一颗 ① ", "after": " 发芽时，", "answer": "种子"},
                            {"before": "先长出 ② ", "after": "，", "answer": "幼根"},
                            {"before": "才长出 ③ ", "after": "。", "answer": "芽"},
                            {"before": "接着，长出 ④（支撑植株的主干）", "after": " 和", "answer": "茎"},
                            {"before": "⑤（绿色的叶片）", "after": "，", "answer": "叶子"},
                            {"before": "然后才 ⑥ ", "after": "，", "answer": "开花"},
                            {"before": "结成 ⑦ ", "after": "。", "answer": "果实"},
                        ],
                        "solution": "1. 种子；2. 幼根；3. 芽；4. 茎；5. 叶子；6. 开花；7. 果实。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 11 (S14: 巩固 D 1-2) =====================
    {
        "page": 11,
        "module": "m2",
        "title": "第 11 页 · 植物的生长变化（D 实验观察 1–2）",
        "sections": [
            {
                "code": "D",
                "title": "根据实验，完成以下各题。",
                "skill": "排列盆栽成长顺序并总结叶子、茎与高度的变化",
                "stimulus": "一组学生进行一项实验。他们观察一棵植物的生长过程，并记录其叶子的数量、茎的圆周、叶子的大小或植物的高度。",
                "questions": [
                    {
                        "id": "s2sc2t5-p11-D1",
                        "num": "1",
                        "type": "word_bank",
                        "prompt": (
                            "以数字 <b>1 至 4</b>，顺序排列下方 4 个花盆中植物的成长过程："
                            + _svg_cards(
                                [
                                    ("左上", "🌳", "高大茂密多叶幼苗"),
                                    ("右上", "🌱", "刚长出 3 片小叶"),
                                    ("左下", "🌿", "中等高度 7 片叶"),
                                    ("右下", "🫘", "土面刚埋下种子"),
                                ],
                                cols=2,
                                accent="#15803d",
                            )
                        ),
                        "bank": ["1", "2", "3", "4"],
                        "items": [
                            {"before": "左上图（最高大茂密）：第 ", "after": " 阶段", "answer": "4"},
                            {"before": "右上图（刚冒出 3 片嫩叶）：第 ", "after": " 阶段", "answer": "2"},
                            {"before": "左下图（中等高度 7 片叶）：第 ", "after": " 阶段", "answer": "3"},
                            {"before": "右下图（花盆里刚播下种子）：第 ", "after": " 阶段", "answer": "1"},
                        ],
                        "solution": "按成长先后编序 1–4：右下 = 1，右上 = 2，左下 = 3，左上 = 4（即 2×2 格子为 [[4, 2], [3, 1]]）。",
                    },
                    {
                        "id": "s2sc2t5-p11-D2a",
                        "num": "2(a)",
                        "type": "inline_choice",
                        "prompt": "圈出正确的答案：",
                        "segments": [
                            "种子获得水分、空气和适当的温度，（",
                            {"options": ["会", "不会"], "answer": "会"},
                            "）发芽。",
                        ],
                        "solution": "种子同时具备水分、空气和适当的温度，会发芽。",
                    },
                    {
                        "id": "s2sc2t5-p11-D2b",
                        "num": "2(b)",
                        "type": "inline_choice",
                        "prompt": "圈出正确的答案：",
                        "segments": [
                            "幼苗逐渐成长，叶子的数量会（",
                            {"options": ["保持不变", "减少", "增加"], "answer": "增加"},
                            "），也会变得越（",
                            {"options": ["保持不变", "小", "大"], "answer": "大"},
                            "）。",
                        ],
                        "solution": "幼苗成长时，叶子的数量会增加，叶子也会变得越大。",
                    },
                    {
                        "id": "s2sc2t5-p11-D2c",
                        "num": "2(c)",
                        "type": "inline_choice",
                        "prompt": "圈出正确的答案：",
                        "segments": [
                            "在成长过程中，幼苗的茎的圆周会（",
                            {"options": ["保持不变", "减少", "增加"], "answer": "增加"},
                            "）。",
                        ],
                        "solution": "幼苗成长时，茎越长越粗，茎的圆周会增加。",
                    },
                    {
                        "id": "s2sc2t5-p11-D2d",
                        "num": "2(d)",
                        "type": "inline_choice",
                        "prompt": "圈出正确的答案：",
                        "segments": [
                            "幼苗的高度会随着其成长而（",
                            {"options": ["保持不变", "减少", "增加"], "answer": "增加"},
                            "）。",
                        ],
                        "solution": "幼苗成长时，植株越长越高，高度会增加。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 12 (S15: 巩固 D 3-4 条形统计图与结论) =====================
    {
        "page": 12,
        "module": "m2",
        "title": "第 12 页 · 绘制植物生长条形统计图（D 3–4）",
        "sections": [
            {
                "code": "D",
                "title": "根据下表，绘制条形统计图，并作出结论。",
                "skill": "把植物生长数据转化为条形统计图并归纳结论",
                "questions": [
                    {
                        "id": "s2sc2t5-p12-D3a",
                        "num": "3(a)",
                        "type": "shade_grid",
                        "prompt": (
                            "<b>植物的高度 (cm)：</b>第一个星期 = <b>5 cm</b>，第二个星期 = <b>10 cm</b>，第三个星期 = <b>15 cm</b>。<br>"
                            "请在下方 3×3 竖直条形统计图网格中（每 1 格代表 5 cm，从下往上涂色），点击涂色画出三个星期的高度直条："
                        ),
                        "rows": 3,
                        "cols": 3,
                        "cell_labels": [
                            "第1周 15cm", "第2周 15cm", "第3周 15cm",
                            "第1周 10cm", "第2周 10cm", "第3周 10cm",
                            "第1周 5cm",  "第2周 5cm",  "第3周 5cm",
                        ],
                        "exact_cells": [2, 4, 5, 6, 7, 8],
                        "display": "第1周涂底部1格(5cm)，第2周涂底部2格(5–10cm)，第3周涂满3格(5–15cm)",
                        "solution": "竖直条形统计图（每格 5 cm）：第一个星期涂 1 格（5 cm），第二个星期涂 2 格（10 cm），第三个星期涂 3 格（15 cm）。",
                    },
                    {
                        "id": "s2sc2t5-p12-D3b",
                        "num": "3(b)",
                        "type": "shade_grid",
                        "prompt": (
                            "<b>叶子的数量 (片)：</b>第一个星期 = <b>4 片</b>，第二个星期 = <b>8 片</b>，第三个星期 = <b>12 片</b>。<br>"
                            "请在下方 3×3 水平条形统计图网格中（每 1 格代表 4 片，从左往右涂色），点击涂色画出三个星期的叶子数量横条："
                        ),
                        "rows": 3,
                        "cols": 3,
                        "cell_labels": [
                            "第3周 4片", "第3周 8片", "第3周 12片",
                            "第2周 4片", "第2周 8片", "第2周 12片",
                            "第1周 4片", "第1周 8片", "第1周 12片",
                        ],
                        "exact_cells": [0, 1, 2, 3, 4, 6],
                        "display": "第3周涂满3格(12片)，第2周涂左起2格(8片)，第1周涂左起1格(4片)",
                        "solution": "水平条形统计图（每格 4 片）：第三个星期涂 3 格（12 片），第二个星期涂 2 格（8 片），第一个星期涂 1 格（4 片）。",
                    },
                    {
                        "id": "s2sc2t5-p12-D4",
                        "num": "4",
                        "type": "text",
                        "prompt": "针对上述实验，作出一个结论：<br>在成长过程中，植物叶子的数量、叶子的大小、茎的圆周和高度会 ______ 。",
                        "display": "增加",
                        "answers": ["增加"],
                        "solution": "在成长过程中，植物叶子的数量、叶子的大小、茎的圆周和高度都会增加。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 13 (S16: 巩固 E 1-4 实验观察与原因) =====================
    {
        "page": 13,
        "module": "m2",
        "title": "第 13 页 · 植物生长的基本需求（E 观察与原因 1–4）",
        "sections": [
            {
                "code": "E",
                "title": "根据实验，写出正确的答案。",
                "skill": "记录植物缺乏水、阳光、空气和养料时的现象与原因",
                "questions": [
                    {
                        "id": "s2sc2t5-p13-E1",
                        "num": "1",
                        "type": "multi_text",
                        "prompt": "☀️ <b>实验 1：</b>放在太阳下的盆栽幼苗<b>没有浇水</b>，叶片低垂打蔫。",
                        "fields": [
                            {"label": "观察：幼苗（___）了", "answers": ["枯萎", "枯死"], "display": "枯萎"},
                            {"label": "原因：植物缺乏（___）", "answers": ["水", "水分"], "display": "水"},
                        ],
                        "solution": "观察：幼苗枯萎了；原因：植物缺乏水。",
                    },
                    {
                        "id": "s2sc2t5-p13-E2",
                        "num": "2",
                        "type": "multi_text",
                        "prompt": "📦 <b>实验 2：</b>给放进<b>黑箱子</b>里的盆栽幼苗按时浇水。",
                        "fields": [
                            {"label": "观察：幼苗（___）了", "answers": ["枯萎", "枯死"], "display": "枯萎"},
                            {"label": "原因：植物缺乏（___）", "answers": ["阳光"], "display": "阳光"},
                        ],
                        "solution": "观察：幼苗枯萎了；原因：植物缺乏阳光。",
                    },
                    {
                        "id": "s2sc2t5-p13-E3",
                        "num": "3",
                        "type": "multi_text",
                        "prompt": "🛍️ <b>实验 3：</b>在阳光下用透明袋子把整盆幼苗<b>紧紧套住扎口</b>。",
                        "fields": [
                            {"label": "观察：幼苗（___）了", "answers": ["枯萎", "枯死"], "display": "枯萎"},
                            {"label": "原因：植物缺乏（___）", "answers": ["空气"], "display": "空气"},
                        ],
                        "solution": "观察：幼苗枯萎了；原因：植物缺乏空气。",
                    },
                    {
                        "id": "s2sc2t5-p13-E4",
                        "num": "4",
                        "type": "multi_text",
                        "prompt": "🪴 <b>实验 4：</b>花槽里的幼苗有水、空气和阳光，但<b>没有施肥</b>（肥料罐打叉）。",
                        "fields": [
                            {"label": "观察：植物长得（___）", "answers": ["不茁壮", "不够茁壮", "瘦弱"], "display": "不茁壮"},
                            {"label": "原因：植物缺乏（___）", "answers": ["养料", "养分", "肥料"], "display": "养料"},
                        ],
                        "solution": "观察：植物长得不茁壮；原因：植物缺乏养料。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 14 (S17: 巩固 F 1-3 词库填空) =====================
    {
        "page": 14,
        "module": "m2",
        "title": "第 14 页 · 植物生长的基本需求（F 情况分析 1–3）",
        "sections": [
            {
                "code": "F",
                "title": "根据情况，填写正确的答案。",
                "skill": "运用科学词汇解释旱灾、空气污染与施肥对植物的影响",
                "questions": [
                    {
                        "id": "s2sc2t5-p14-F1",
                        "num": "1–3",
                        "type": "word_bank",
                        "prompt": "从词库中选出正确的词语完成 3 种情况的说明：",
                        "bank": ["养料", "枯死", "空气", "产量", "茁壮", "食物"],
                        "items": [
                            {"before": "<b>1. ☀️ 发生旱灾：</b>发生旱灾，植物缺乏水分会 ", "after": "。", "answer": "枯死"},
                            {"before": "<b>2. 🏭 空气受污染：</b>叶子无法吸收 ", "after": " 就不能", "answer": "空气"},
                            {"before": "制造 ", "after": "，导致人类和动物粮食短缺。", "answer": "食物"},
                            {"before": "<b>3. 🌾 经常施肥：</b>人类施肥，植物获得充足的 ", "after": "，", "answer": "养料"},
                            {"before": "就能长得 ", "after": "，", "answer": "茁壮"},
                            {"before": "增加 ", "after": "。", "answer": "产量"},
                        ],
                        "solution": "1. 枯死；2. 空气、食物；3. 养料、茁壮、产量。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 15 (S18: 巩固 G 1-3 回答问题) =====================
    {
        "page": 15,
        "module": "m2",
        "title": "第 15 页 · 巩固综合问答（G 1–3）",
        "sections": [
            {
                "code": "G",
                "title": "回答以下问题。",
                "skill": "综合应用发芽需求、植物成长条件与成长变化知识",
                "questions": [
                    {
                        "id": "s2sc2t5-p15-G1a",
                        "num": "1(a)",
                        "type": "choice",
                        "prompt": "哪些种子会发芽？在正确的图下画“✓”。",
                        "options": ["左图：室温下放在湿棉花上的种子", "右图：放进冰箱里面的种子"],
                        "answer": "左图：室温下放在湿棉花上的种子",
                        "solution": "左图具备水分、空气和适中的温度，种子会发芽；右图冰箱温度太低，不会发芽。",
                    },
                    {
                        "id": "s2sc2t5-p15-G1b",
                        "num": "1(b)",
                        "type": "multi_text",
                        "prompt": "写出种子发芽的三个基本需求：",
                        "fields": [
                            {"label": "1.（液体）", "answers": ["水", "水分"], "display": "水"},
                            {"label": "2.（气体）", "answers": ["空气"], "display": "空气"},
                            {"label": "3.（冷热条件）", "answers": ["适中的温度", "适当的温度"], "display": "适中的温度"},
                        ],
                        "solution": "种子发芽的三个基本需求：1. 水；2. 空气；3. 适中的温度。",
                    },
                    {
                        "id": "s2sc2t5-p15-G2a",
                        "num": "2(a)",
                        "type": "choice",
                        "prompt": "哪棵植物将会茁壮成长？在正确的图下画“✓”。",
                        "options": ["左图：没有太阳、没有浇水、没有施肥的植物", "右图：有太阳、有浇水、有施肥的植物"],
                        "answer": "右图：有太阳、有浇水、有施肥的植物",
                        "solution": "右图植物同时获得阳光、水、空气和肥料（养料），将会茁壮成长。",
                    },
                    {
                        "id": "s2sc2t5-p15-G2b",
                        "num": "2(b)",
                        "type": "text",
                        "prompt": "针对 2(a) 项的答案，写出原因。[KBAT 分析]",
                        "display": "有空气、水、阳光和养料",
                        "answers": [
                            "有空气、水、阳光和养料",
                            "有水、空气、阳光和养料",
                            "有阳光、水、空气和养料",
                            "获得空气、水、阳光和养分",
                        ],
                        "accept_keywords": [["空气"], ["水"], ["阳光"], ["养料", "养分", "肥料"]],
                        "solution": "右图植物同时拥有空气、水、阳光和养料（肥料），因此能茁壮成长。",
                    },
                    {
                        "id": "s2sc2t5-p15-G3a",
                        "num": "3(a)",
                        "type": "multi_text",
                        "prompt": "在成长过程中，植物会有哪些变化？写出<b>两个</b>答案。（可填写：植物的高度、叶子的数量、叶子的大小、茎的圆周）",
                        "fields": [
                            {
                                "label": "变化 1：",
                                "answers": ["植物的高度", "高度", "叶子的数量", "叶子的大小", "茎的圆周"],
                                "display": "植物的高度",
                            },
                            {
                                "label": "变化 2：",
                                "answers": ["叶子的数量", "植物的高度", "高度", "叶子的大小", "茎的圆周"],
                                "display": "叶子的数量",
                            },
                        ],
                        "solution": "植物在成长过程中的变化包括：植物的高度、叶子的数量、叶子的大小、茎的圆周（任选两项合理答案）。",
                    },
                    {
                        "id": "s2sc2t5-p15-G3b",
                        "num": "3(b)",
                        "type": "text",
                        "prompt": "根据 3(a) 项的答案，上述植物各部分有怎样的变化？",
                        "display": "增加",
                        "answers": ["增加", "会增加", "变大", "变高", "变多"],
                        "solution": "在成长过程中，植物的高度、叶子数量、叶子大小和茎的圆周都会增加。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 16 (S19: 练习一 植物对人类和动物的重要性) =====================
    {
        "page": 16,
        "module": "m3",
        "title": "第 16 页 · 练习一：植物对人类和动物的重要性（课本页 55）",
        "sections": [
            {
                "code": "A",
                "title": "植物对人类和动物有什么重要性？填一填。[SP5.1.1 TP1 i-THINK]",
                "skill": "辨认植物提供食物、庇护所、空气与草药",
                "questions": [
                    {
                        "id": "s2sc2t5-p16-A1",
                        "num": "1–4",
                        "type": "word_bank",
                        "prompt": "从词库中选出正确答案填入 1–4 空格：",
                        "bank": ["庇护所", "草药", "食物", "空气"],
                        "items": [
                            {"before": "<b>1.</b> 🍉 男孩开心地吃着西瓜：", "after": "", "answer": "食物"},
                            {"before": "<b>2.</b> 🐿️ 小松鼠住在高大树木的树洞里：", "after": "", "answer": "庇护所"},
                            {"before": "<b>3.</b> 🤸 女孩在绿树草地旁做早操深呼吸：", "after": "", "answer": "空气"},
                            {"before": "<b>4.</b> 💊 标着“药”字的药瓶和胶囊：", "after": "", "answer": "草药"},
                        ],
                        "solution": "1. 食物；2. 庇护所；3. 空气；4. 草药。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 17 (S20: 练习二 种子发芽的基本需求 A, B) =====================
    {
        "page": 17,
        "module": "m3",
        "title": "第 17 页 · 练习二：种子发芽的基本需求（课本页 56–57）",
        "sections": [
            {
                "code": "A",
                "title": "下图显示一颗刚发芽的种子。种子经历以下的过程需要什么？圈一圈。[SP5.1.2 TP2]",
                "skill": "选出种子发芽必需的三个条件",
                "questions": [
                    {
                        "id": "s2sc2t5-p17-A1",
                        "num": "A",
                        "type": "multi_select",
                        "prompt": "🫘 → 🌱 种子发芽需要哪些基本需求？（选出全部 3 项）",
                        "options": ["空气", "水", "适中的温度", "阳光"],
                        "answers": ["空气", "水", "适中的温度"],
                        "solution": "种子发芽需要空气、水和适中的温度，不需要阳光。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "根据以下实验，回答问题。[SP5.1.2 TP2]",
                "skill": "根据发芽结果推断实验组别",
                "stimulus": (
                    "下图显示志勇和惠民个别在自己的培养皿里种了 6 颗种子：<br>"
                    "• <b>培养皿 A</b>：定时<b>浇水</b><br>"
                    "• <b>培养皿 B</b>：<b>没有浇水</b>（水勺打叉）<br>"
                    "三天后，<b>志勇</b>的种子发芽了，<b>惠民</b>的种子没有发芽。"
                ),
                "questions": [
                    {
                        "id": "s2sc2t5-p17-B1",
                        "num": "1",
                        "type": "inline_choice",
                        "prompt": "推测哪个是志勇的培养皿：",
                        "segments": [
                            {"options": ["A", "B"], "answer": "A"},
                            " 是志勇的培养皿，因为种子发芽需要水分。",
                        ],
                        "solution": "培养皿 A 有浇水，所以 A 是志勇的培养皿。",
                    },
                    {
                        "id": "s2sc2t5-p17-B2",
                        "num": "2",
                        "type": "inline_choice",
                        "prompt": "推测哪个是惠民的培养皿：",
                        "segments": [
                            {"options": ["A", "B"], "answer": "B"},
                            " 是惠民的培养皿，因为没有水分，种子不会发芽。",
                        ],
                        "solution": "培养皿 B 没有浇水，种子不会发芽，所以 B 是惠民的培养皿。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 18 (S21: 练习三 植物的生长 A 1-2) =====================
    {
        "page": 18,
        "module": "m3",
        "title": "第 18 页 · 练习三：植物的生长（A 成长记录表与变化）",
        "sections": [
            {
                "code": "A",
                "title": "根据下图，回答以下问题。[SP5.1.3 TP3 / SP1.1.3 TP4 / SP1.1.4 TP4]",
                "skill": "读取植物 10 天内的叶子数量和高度并总结变化趋势",
                "stimulus": _svg_growth_chart(["第一天", "第四天", "第七天", "第十天"], [3, 6, 12, 20], [2, 4, 6, 10], [3, 6, 12, 20], max_h=20),
                "questions": [
                    {
                        "id": "s2sc2t5-p18-A1",
                        "num": "1",
                        "type": "data_table",
                        "prompt": "完成以下的表格：",
                        "headers": ["测量项目", "第一天", "第四天", "第七天", "第十天"],
                        "rows": [
                            {
                                "label": "叶子的数量",
                                "cells": [
                                    {"answers": ["2"], "display": "2"},
                                    {"answers": ["4"], "display": "4"},
                                    {"answers": ["6"], "display": "6"},
                                    {"answers": ["10"], "display": "10"},
                                ],
                            },
                            {
                                "label": "高度 (cm)",
                                "cells": [
                                    {"answers": ["3"], "display": "3"},
                                    {"answers": ["6"], "display": "6"},
                                    {"answers": ["12"], "display": "12"},
                                    {"answers": ["20"], "display": "20"},
                                ],
                            },
                        ],
                        "solution": "叶子的数量：2、4、6、10；高度 (cm)：3、6、12、20。",
                    },
                    {
                        "id": "s2sc2t5-p18-A2",
                        "num": "2(a)–(d)",
                        "type": "inline_choice",
                        "prompt": "从第一天到第十天，植物经历了什么变化？把正确的答案圈起来：",
                        "segments": [
                            "(a) 叶子的大小：", {"options": ["增加", "保持不变", "减少"], "answer": "增加"}, "<br>",
                            "(b) 叶子的数量：", {"options": ["增加", "保持不变", "减少"], "answer": "增加"}, "<br>",
                            "(c) 茎的圆周：", {"options": ["增加", "保持不变", "减少"], "answer": "增加"}, "<br>",
                            "(d) 植物的高度：", {"options": ["增加", "保持不变", "减少"], "answer": "增加"},
                        ],
                        "solution": "(a) 增加；(b) 增加；(c) 增加；(d) 增加。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 19 (S22: 练习三 B 生命周期 · C 生长受影响) =====================
    {
        "page": 19,
        "module": "m3",
        "title": "第 19 页 · 练习三：植物生长阶段与生态关系（B、C）",
        "sections": [
            {
                "code": "B",
                "title": "观察以下植物的生长情况。在空格里填写相关的英文字母。[SP5.1.4 SP5.1.6 TP4 i-THINK]",
                "skill": "辨认植物生命周期各阶段对应的字母",
                "stimulus": _svg_plant_cycle_pqrs(),
                "questions": [
                    {
                        "id": "s2sc2t5-p19-B1",
                        "num": "1–4",
                        "type": "word_bank",
                        "prompt": "根据上方的植物生长图（P、Q、R、S），为每项说明配对正确的英文字母：",
                        "bank": ["P", "Q", "R", "S"],
                        "items": [
                            {"before": "<b>1.</b> 植物开花结果：", "after": "", "answer": "S"},
                            {"before": "<b>2.</b> 种子：", "after": "", "answer": "P"},
                            {"before": "<b>3.</b> 种子发芽：", "after": "", "answer": "Q"},
                            {"before": "<b>4.</b> 幼苗开始茁壮生长：", "after": "", "answer": "R"},
                        ],
                        "solution": "1. S（植物开花结果）；2. P（种子）；3. Q（种子发芽）；4. R（幼苗开始茁壮生长）。",
                    },
                ],
            },
            {
                "code": "C",
                "title": "如果植物的生长受到影响，人类和动物会怎样？把正确的答案画（✓）。[SP5.1.1 TP6]",
                "skill": "评估植物生长受阻对人类和动物的后果",
                "questions": [
                    {
                        "id": "s2sc2t5-p19-C1",
                        "num": "1–2",
                        "type": "choice",
                        "prompt": "哪项说明是正确的？",
                        "options": [
                            "1. 人类和动物将会失去食物来源。",
                            "2. 人类和动物将不会受到任何的影响。",
                        ],
                        "answer": "1. 人类和动物将会失去食物来源。",
                        "solution": "如果植物生长受到影响，人类和动物将会失去食物来源。第 1 项正确（✓）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 20 (S23: 练习三 D 1-4 预测枯萎与推断) =====================
    {
        "page": 20,
        "module": "m3",
        "title": "第 20 页 · 练习三：植物生长基本需求实验（D 1–4）",
        "sections": [
            {
                "code": "D",
                "title": "根据以下的实验，预测哪棵植物会枯萎，并作出推断。最后作出结论。[SP5.1.5 TP5]",
                "skill": "预测对照实验结果并推断缺乏的基本需求",
                "questions": [
                    {
                        "id": "s2sc2t5-p20-D1",
                        "num": "1",
                        "type": "multi_text",
                        "prompt": "💧 <b>实验 1：</b>两盆植物都在阳光下，给 <b>A 植物</b>浇水，但<b>没有给 B 植物浇水</b>。",
                        "fields": [
                            {"label": "（___）植物会枯萎（填 A 或 B）", "answers": ["B", "B 植物", "B植物"], "display": "B"},
                            {"label": "因为植物缺乏（___）", "answers": ["水分", "水"], "display": "水分"},
                        ],
                        "solution": "B 植物会枯萎，因为植物缺乏水分。",
                    },
                    {
                        "id": "s2sc2t5-p20-D2",
                        "num": "2",
                        "type": "multi_text",
                        "prompt": "🛢️ <b>实验 2：</b>用刷子把润滑油（Minyak Pelincir）涂在 <b>A 植物</b>的叶子上；<b>B 植物</b>不涂油。",
                        "fields": [
                            {"label": "（___）植物会枯萎（填 A 或 B）", "answers": ["A", "A 植物", "A植物"], "display": "A"},
                            {"label": "因为植物缺乏（___）", "answers": ["空气"], "display": "空气"},
                        ],
                        "solution": "A 植物会枯萎，因为油层阻隔气体进出叶片，植物缺乏空气。",
                    },
                    {
                        "id": "s2sc2t5-p20-D3",
                        "num": "3",
                        "type": "multi_text",
                        "prompt": "📦 <b>实验 3：</b><b>A 植物</b>被放进不透光的箱子里，<b>B 植物</b>放在阳光下（两者皆有浇水）。",
                        "fields": [
                            {"label": "（___）植物会枯萎（填 A 或 B）", "answers": ["A", "A 植物", "A植物"], "display": "A"},
                            {"label": "因为植物缺乏（___）", "answers": ["阳光"], "display": "阳光"},
                        ],
                        "solution": "A 植物会枯萎，因为植物缺乏阳光。",
                    },
                    {
                        "id": "s2sc2t5-p20-D4",
                        "num": "4",
                        "type": "word_bank",
                        "prompt": "完成结论：生长中的植物需要哪 4 项条件，才能长得更茁壮？",
                        "bank": ["水分", "空气", "阳光", "养分"],
                        "items": [
                            {"before": "生长中的植物需要 💧 ", "after": "、", "answer": "水分"},
                            {"before": "🌬️ ", "after": "、", "answer": "空气"},
                            {"before": "☀️ ", "after": " 和", "answer": "阳光"},
                            {"before": "🧪 ", "after": "，才能长得更茁壮。", "answer": "养分"},
                        ],
                        "solution": "生长中的植物需要水分、空气、阳光和养分，才能长得更茁壮。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 21 (S24: 评估 5 A 1-6) =====================
    {
        "page": 21,
        "module": "m4",
        "title": "第 21 页 · 评估 5（A 选择题 1–6）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。",
                "skill": "评估 5 客观题（植物重要性、发芽与成长）",
                "questions": [
                    {
                        "id": "s2sc2t5-p21-A1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "哪项显示<b>植物对生物的重要性</b>？",
                        "options": [
                            "A 盆栽植物晒太阳",
                            "B 小鸟站在树枝上吃树上的果实",
                            "C 猫在追捕老鼠",
                            "D 男孩在吃煎鱼",
                        ],
                        "answer": "B 小鸟站在树枝上吃树上的果实",
                        "solution": "只有 B 显示植物为动物（小鸟）提供食物与栖息处。答案：B。",
                    },
                    {
                        "id": "s2sc2t5-p21-A2",
                        "num": "2",
                        "type": "choice",
                        "prompt": "一棵快要枯萎的幼苗放在敞口<b>玻璃管</b>里的<b>干棉花</b>上，外面照着<b>太阳</b>。<br>它缺少了哪种基本需求？",
                        "options": ["A 水", "B 空气", "C 阳光", "D 土壤"],
                        "answer": "A 水",
                        "solution": "玻璃管敞口有空气、外面有阳光，但棉花是干的，所以缺少水。答案：A。",
                    },
                    {
                        "id": "s2sc2t5-p21-A3",
                        "num": "3",
                        "type": "choice",
                        "prompt": "<b>“种子发芽时，不需要 P。”</b><br>哪项是 P？",
                        "options": ["A 水", "B 空气", "C 阳光", "D 适中的温度"],
                        "answer": "C 阳光",
                        "solution": "种子发芽只需要水、空气和适中的温度，不需要阳光。答案：C。",
                    },
                    {
                        "id": "s2sc2t5-p21-A4",
                        "num": "4",
                        "type": "choice",
                        "prompt": (
                            "相同的种子被放在不同的环境里：<b>种子 P</b> 放在敞口碗的<b>湿棉花</b>上；<b>种子 Q</b> 浸没在<b>油</b>里。<br>"
                            "两个星期后，种子 P 和 Q 将会怎样？"
                        ),
                        "options": [
                            "A 种子 P：发芽 ｜ 种子 Q：保持不变",
                            "B 种子 P：保持不变 ｜ 种子 Q：发芽",
                            "C 种子 P：保持不变 ｜ 种子 Q：保持不变",
                            "D 种子 P：发芽 ｜ 种子 Q：发芽",
                        ],
                        "answer": "A 种子 P：发芽 ｜ 种子 Q：保持不变",
                        "solution": "种子 P 有水、空气和适中温度会发芽；种子 Q 浸在油里缺少水和空气，保持不变。答案：A。",
                    },
                    {
                        "id": "s2sc2t5-p21-A5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "下图显示一颗刚发芽、长出嫩叶和根的种子。我们应该怎样照顾它？[KBAT 分析]",
                        "options": [
                            "A 为它浇适量的水",
                            "B 把它的叶子拔掉",
                            "C 在叶子上涂食油",
                            "D 把它放在阴暗的地方",
                        ],
                        "answer": "A 为它浇适量的水",
                        "solution": "生长中的植物需要水、空气和阳光，因此应为它浇适量的水。答案：A。",
                    },
                    {
                        "id": "s2sc2t5-p21-A6",
                        "num": "6",
                        "type": "choice",
                        "prompt": "哪项是植物生长时的变化？",
                        "options": ["A 长高", "B 叶子越来越小", "C 叶子数量减少", "D 茎的圆周变小"],
                        "answer": "A 长高",
                        "solution": "植物生长时会逐渐长高，叶子变大变多，茎的圆周变粗。答案：A。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 22 (S25: 评估 5 A 7-12) =====================
    {
        "page": 22,
        "module": "m4",
        "title": "第 22 页 · 评估 5（A 选择题 7–12）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案。",
                "skill": "评估 5 客观题（基本需求、生命周期、施肥与生态）",
                "questions": [
                    {
                        "id": "s2sc2t5-p22-A7",
                        "num": "7",
                        "type": "choice",
                        "prompt": "哪项是<b>种子发芽</b>的基本需求？",
                        "options": ["A 空气", "B 阳光", "C 养料", "D 庇护所"],
                        "answer": "A 空气",
                        "solution": "种子发芽的基本需求是水、空气和适中的温度。答案：A。",
                    },
                    {
                        "id": "s2sc2t5-p22-A8",
                        "num": "8",
                        "type": "choice",
                        "prompt": (
                            "思维导图显示植物 S 的基本需求是：<b>空气、水、阳光</b>。<br>"
                            "植物 S 处于哪个阶段？[KBAT 分析 i-THINK]"
                        ),
                        "options": [
                            "A 刚掉落在沙滩上的椰子种子",
                            "B 已经发芽、长出嫩叶与根的椰子幼苗",
                            "C 漂浮在海水里的椰子种子",
                            "D 刚从椰子树上掉落的椰子",
                        ],
                        "answer": "B 已经发芽、长出嫩叶与根的椰子幼苗",
                        "solution": "水、空气和阳光是生长中的植物的基本需求。只有 B 项的植物已经发芽，正处于生长的阶段。答案：B。",
                    },
                    {
                        "id": "s2sc2t5-p22-A9",
                        "num": "9",
                        "type": "choice",
                        "prompt": "一盆放在阳光下且按时浇水的植物，被一个<b>透明塑料袋</b>罩住并扎紧，几天后枯萎了。<br>这盆植物缺少哪种基本需求？",
                        "options": ["A 空气", "B 阳光", "C 养料", "D 土壤"],
                        "answer": "A 空气",
                        "solution": "透明塑料袋可透光且有浇水，但阻隔了新鲜空气，导致植物缺空气枯萎。答案：A。",
                    },
                    {
                        "id": "s2sc2t5-p22-A10",
                        "num": "10",
                        "type": "choice",
                        "prompt": "哪项是植物的生长过程？",
                        "options": [
                            "A 幼苗 → 发芽 → 开花 → 结果",
                            "B 幼苗 → 发芽 → 结果 → 开花",
                            "C 发芽 → 幼苗 → 结果 → 开花",
                            "D 发芽 → 幼苗 → 开花 → 结果",
                        ],
                        "answer": "D 发芽 → 幼苗 → 开花 → 结果",
                        "solution": "植物的正确生长过程是：发芽 → 幼苗 → 开花 → 结果。答案：D。",
                    },
                    {
                        "id": "s2sc2t5-p22-A11",
                        "num": "11",
                        "type": "choice",
                        "prompt": "一盆种在壤土花盆里的九重葛，怎样才能使这盆九重葛茁壮生长？[KBAT 分析]",
                        "options": ["A 施肥", "B 减少浇水", "C 换更小的花盆", "D 把植物种在沙土里"],
                        "answer": "A 施肥",
                        "solution": "为植物施肥能使植物获取养料，并茁壮生长。答案：A。",
                    },
                    {
                        "id": "s2sc2t5-p22-A12",
                        "num": "12",
                        "type": "choice",
                        "prompt": "某地区发生严重干旱，土地龟裂，树木干枯。哪项是将会发生的事？[KBAT 分析]",
                        "options": [
                            "A 草食动物会死亡",
                            "B 人类的食物会增加",
                            "C 只吃植物的动物会增加",
                            "D 人类面临粮食过剩的问题",
                        ],
                        "answer": "A 草食动物会死亡",
                        "solution": "干旱导致植物枯死，草食动物失去食物来源将会死亡。答案：A。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 23 (S26: 评估 5 B 1(a)-(e)) =====================
    {
        "page": 23,
        "module": "m4",
        "title": "第 23 页 · 评估 5（B 回答问题 1）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下的问题。",
                "skill": "分析种子发芽对比实验与温度条件",
                "stimulus": (
                    "秀婷先把两颗相同的种子浸泡在水里，然后取出并放在不同的培养皿中（一个星期后）：<br>"
                    "• <b>种子 P（湿棉花）</b>：一个星期后长出嫩芽。<br>"
                    "• <b>种子 Q（干棉花）</b>：一个星期后没有变化。"
                ),
                "questions": [
                    {
                        "id": "s2sc2t5-p23-B1a",
                        "num": "1(a)",
                        "type": "text",
                        "prompt": "哪颗种子在一个星期后发芽了？",
                        "display": "种子 P",
                        "answers": ["种子 P", "种子P", "P"],
                        "solution": "放在湿棉花里的种子 P 在一个星期后发芽了。",
                    },
                    {
                        "id": "s2sc2t5-p23-B1bi",
                        "num": "1(b)(i)",
                        "type": "text",
                        "prompt": "不会发芽的种子缺少了哪个基本需求？[KBAT 分析]",
                        "display": "水",
                        "answers": ["水", "水分"],
                        "solution": "种子 Q 放在干棉花上，缺少了水（水分）。",
                    },
                    {
                        "id": "s2sc2t5-p23-B1bii",
                        "num": "1(b)(ii)",
                        "type": "text",
                        "prompt": "应该怎么做才能使该种子发芽？",
                        "display": "浇水",
                        "answers": ["浇水", "加水", "洒水", "弄湿棉花", "把棉花弄湿", "滴水"],
                        "accept_keywords": [["水", "湿"]],
                        "solution": "给干棉花浇水（加水弄湿棉花），就能使种子 Q 获得水分并顺利发芽。",
                    },
                    {
                        "id": "s2sc2t5-p23-B1c",
                        "num": "1(c)",
                        "type": "inline_choice",
                        "prompt": "根据种子 P 的情况，推测它的周围环境的温度。在正确的答案下画线：",
                        "segments": [
                            "种子 P 处于（",
                            {"options": ["适中", "不适中"], "answer": "适中"},
                            "）的温度。",
                        ],
                        "solution": "种子 P 成功发芽，说明它处于适中的温度。",
                    },
                    {
                        "id": "s2sc2t5-p23-B1d",
                        "num": "1(d)",
                        "type": "multi_text",
                        "prompt": "写出种子发芽的三个基本需求：",
                        "fields": [
                            {"label": "1.（液体）", "answers": ["水", "水分"], "display": "水"},
                            {"label": "2.（气体）", "answers": ["空气"], "display": "空气"},
                            {"label": "3.（冷热条件）", "answers": ["适中的温度", "适当的温度"], "display": "适中的温度"},
                        ],
                        "solution": "1. 水；2. 空气；3. 适中的温度。",
                    },
                    {
                        "id": "s2sc2t5-p23-B1e",
                        "num": "1(e)",
                        "type": "choice",
                        "prompt": "把种子放在冰箱里，种子会发芽吗？画“✓”。",
                        "options": ["会", "不会"],
                        "answer": "不会",
                        "solution": "冰箱里温度太低，没有适中的温度，种子不会发芽。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 24 (S27: 评估 5 B 2(a)-(c)) =====================
    {
        "page": 24,
        "module": "m4",
        "title": "第 24 页 · 评估 5（B 回答问题 2）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下的问题。",
                "skill": "对比植物 P 与 Q 浇水实验结果及施肥应用",
                "stimulus": (
                    "下图显示植物 P 和 Q 在实验前和一个月后的情况。植物 P 和 Q 都被放在同一个空地上，但<b>只替植物 P 浇水</b>。"
                    + _svg_pq_month_compare()
                ),
                "questions": [
                    {
                        "id": "s2sc2t5-p24-B2a",
                        "num": "2(a)",
                        "type": "data_table",
                        "prompt": "根据上图，填写植物在实验前和一个月后的叶子数量（片）：",
                        "headers": ["植物", "实验前（片）", "一个月后（片）"],
                        "rows": [
                            {
                                "label": "P",
                                "cells": [
                                    {"fixed": "6"},
                                    {"answers": ["8"], "display": "8"},
                                ],
                            },
                            {
                                "label": "Q",
                                "cells": [
                                    {"answers": ["6"], "display": "6"},
                                    {"fixed": "2"},
                                ],
                            },
                        ],
                        "solution": "植物 P：实验前 6 片，一个月后 8 片；植物 Q：实验前 6 片，一个月后 2 片。",
                    },
                    {
                        "id": "s2sc2t5-p24-B2b",
                        "num": "2(b)",
                        "type": "inline_choice",
                        "prompt": "在正确的答案下画线，以完成说明：",
                        "segments": [
                            "一个月后，植物（",
                            {"options": ["P", "Q"], "answer": "Q"},
                            "）快要枯萎了。这是因为缺少了（",
                            {"options": ["水", "空气", "阳光"], "answer": "水"},
                            "）。",
                        ],
                        "solution": "植物 Q 没有浇水，一个月后快要枯萎了，因为它缺少了水。",
                    },
                    {
                        "id": "s2sc2t5-p24-B2c",
                        "num": "2(c)",
                        "type": "choice",
                        "prompt": "我们应该怎么做才能使植物 P 长得更茁壮？画“✓”。[KBAT 分析]",
                        "options": ["浇更多的水", "加肥料", "放进盒子里"],
                        "answer": "加肥料",
                        "solution": "植物 P 已有水、空气和阳光，加肥料（施肥）可提供养料使它长得更茁壮。答案：加肥料。",
                    },
                ],
            },
        ],
    },
]


def verify():
    """Verify structural integrity and official answer key accuracy for S2 SC V2 Topic 5."""
    assert META["subject"] == "SC", "Subject MUST be 'SC'"
    assert META["volume"] == "V2"
    assert META["grade"] == "S2"
    assert META["ui_lang"] == "zh"
    assert len(PAGES) == 24, f"Expected 24 pages, got {len(PAGES)}"
    page_nums = [p["page"] for p in PAGES]
    assert page_nums == list(range(1, 25)), f"Non-contiguous pages: {page_nums}"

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
    assert [it["answer"] for it in qmap["s2sc2t5-p1-A1"]["items"]] == ["D", "A", "E", "D", "B", "B", "C", "F"]
    assert set(qmap["s2sc2t5-p2-B1"]["answers"]) == {"(b) 缺少空气", "(d) 缺少水分"}
    assert set(qmap["s2sc2t5-p2-B4"]["answers"]) == {"(c) 温度太低", "(d) 缺少水分"}
    assert [it["answer"] for it in qmap["s2sc2t5-p3-B1"]["items"]] == ["T", "Q", "S", "R"]
    assert [it["answer"] for it in qmap["s2sc2t5-p4-C1"]["items"]] == ["R", "P", "Q"]
    assert set(qmap["s2sc2t5-p4-D1"]["answers"]) == {"阳光", "水", "空气"}
    assert qmap["s2sc2t5-p5-A1"]["answer"].startswith("B")
    assert qmap["s2sc2t5-p5-A5"]["answer"].startswith("B")
    assert qmap["s2sc2t5-p6-B1b"]["answer"] == "杯子 P"
    assert qmap["s2sc2t5-p7-A1"]["display"] == "食物"
    assert qmap["s2sc2t5-p8-A4"]["display"] == "材料"
    assert qmap["s2sc2t5-p10-C1"]["answer"] == ["S", "U", "R", "Q", "P", "T"]
    assert [it["answer"] for it in qmap["s2sc2t5-p10-C2"]["items"]] == ["种子", "幼根", "芽", "茎", "叶子", "开花", "果实"]
    assert [it["answer"] for it in qmap["s2sc2t5-p11-D1"]["items"]] == ["4", "2", "3", "1"]
    assert qmap["s2sc2t5-p12-D3a"]["exact_cells"] == [2, 4, 5, 6, 7, 8]
    assert qmap["s2sc2t5-p12-D3b"]["exact_cells"] == [0, 1, 2, 3, 4, 6]
    assert [it["answer"] for it in qmap["s2sc2t5-p14-F1"]["items"]] == ["枯死", "空气", "食物", "养料", "茁壮", "产量"]
    assert [it["answer"] for it in qmap["s2sc2t5-p16-A1"]["items"]] == ["食物", "庇护所", "空气", "草药"]
    assert set(qmap["s2sc2t5-p17-A1"]["answers"]) == {"空气", "水", "适中的温度"}
    assert [it["answer"] for it in qmap["s2sc2t5-p19-B1"]["items"]] == ["S", "P", "Q", "R"]
    assert qmap["s2sc2t5-p21-A1"]["answer"].startswith("B")
    assert qmap["s2sc2t5-p22-A8"]["answer"].startswith("B")
    assert qmap["s2sc2t5-p22-A10"]["answer"].startswith("D")
    assert qmap["s2sc2t5-p23-B1a"]["display"] == "种子 P"
    assert qmap["s2sc2t5-p23-B1e"]["answer"] == "不会"
    assert qmap["s2sc2t5-p24-B2a"]["rows"][0]["cells"][1]["answers"] == ["8"]
    assert qmap["s2sc2t5-p24-B2a"]["rows"][1]["cells"][0]["answers"] == ["6"]
    assert qmap["s2sc2t5-p24-B2c"]["answer"] == "加肥料"
    print(f"[OK] data_s2_sc_v2_t5 verified: {len(PAGES)} pages, {len(qmap)} questions.")


if __name__ == "__main__":
    verify()
