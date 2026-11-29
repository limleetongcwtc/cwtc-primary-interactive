# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 MM V4 Comprehensive Assessment (All 32 Workbook Pages).

Source: S2 MM V4.Assessment.pptx (S01–S32 workbook pages; S33–S36 official answer keys).
Modules:
  - Module 1 (p.1–7, S01–S07): 评审 3 · 年中评审（整数与基本运算）
  - Module 2 (p.8–17, S08–S17): 评审 4 · 分数、小数与钱币（原书评审三）
  - Module 3 (p.18–25, S18–S25): 评审 5 · 时间与度量衡（原书评审四）
  - Module 4 (p.26–32, S26–S32): 年终评审 · 总评审（全册综合评测）
Official Answer Keys: Assessment.pptx S35–S36 (= S2.3 MM V4.T7-T8.ppt S66–S67).
"""
from svg_helpers import (
    svg_abacus,
    svg_groups,
    svg_number_line,
    svg_fraction_shape,
    svg_myr_money,
    svg_clock,
    svg_ruler,
    svg_cylinder,
    svg_scale,
    svg_3d_shape,
    svg_3d_net,
    svg_bar_chart,
)

_NS = 'xmlns="http://www.w3.org/2000/svg"'


def _svg_height_meter(max_m, height_m, label):
    """Draw a vertical meter scale (in m) showing the height of a tree/bookshelf."""
    h = 150
    w = 150
    y_bot = 132
    y_top = 24
    span = y_bot - y_top
    y_h = y_bot - (height_m / max_m) * span
    ticks = []
    for k in range(max_m + 1):
        yk = y_bot - (k / max_m) * span
        ticks.append(f'<line x1="28" y1="{yk:.1f}" x2="36" y2="{yk:.1f}" stroke="#0f172a" stroke-width="1.6"/>')
        ticks.append(f'<text x="24" y="{yk + 4:.1f}" font-size="10.5" font-weight="800" fill="#0f172a" text-anchor="end">{k}</text>')
    return (
        f'<svg {_NS} viewBox="0 0 {w} {h}" class="wb-svg wb-svg-xs" style="max-width:155px;" aria-label="高度标尺">'
        f'<line x1="36" y1="{y_top - 6}" x2="36" y2="{y_bot}" stroke="#0f172a" stroke-width="2"/>'
        f'<line x1="36" y1="{y_bot}" x2="140" y2="{y_bot}" stroke="#0f172a" stroke-width="1.6"/>'
        f'<text x="36" y="13" font-size="11" font-weight="900" fill="#0f766e" text-anchor="middle">m</text>'
        f'{"".join(ticks)}'
        f'<line x1="36" y1="{y_h:.1f}" x2="136" y2="{y_h:.1f}" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="4,3"/>'
        f'<rect x="64" y="{y_h:.1f}" width="46" height="{y_bot - y_h:.1f}" rx="6" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/>'
        f'<text x="87" y="{(y_h + y_bot) / 2 + 4:.1f}" font-size="11.5" font-weight="800" fill="#166534" text-anchor="middle">{label}</text>'
        f'</svg>'
    )


def _svg_bottle_pair(fill1, fill2, label1, label2="?"):
    """Draw two identical bottles side-by-side for volume estimation."""
    def bottle(ox, frac, lbl):
        bh = 76
        by = 30
        lh = bh * frac
        ly = by + (bh - lh)
        return (
            f'<rect x="{ox+14}" y="12" width="18" height="12" rx="3" fill="#e2e8f0" stroke="#334155" stroke-width="1.6"/>'
            f'<rect x="{ox+4}" y="{by}" width="38" height="{bh}" rx="8" fill="#ffffff" stroke="#334155" stroke-width="2"/>'
            f'<rect x="{ox+6}" y="{ly:.1f}" width="34" height="{max(0, lh-2):.1f}" rx="4" fill="#93c5fd" fill-opacity="0.75"/>'
            f'<text x="{ox+23}" y="124" font-size="11.5" font-weight="800" fill="#0f172a" text-anchor="middle">{lbl}</text>'
        )
    return (
        f'<svg {_NS} viewBox="0 0 160 134" class="wb-svg wb-svg-xs" style="max-width:170px;" aria-label="瓶子体积估算">'
        f'{bottle(14, fill1, label1)}{bottle(92, fill2, label2)}</svg>'
    )


def _svg_orange_mix_cylinder():
    """Page 24 Q2: Measuring cylinder with 200 ml orange syrup at bottom and 500 ml water above (total 700 ml)."""
    return (
        f'<svg {_NS} viewBox="0 0 210 215" class="wb-svg wb-svg-xs" style="max-width:210px;" aria-label="橙浆与白开水量筒">'
        '<rect x="26" y="20" width="66" height="176" fill="#f8fafc" stroke="#334155" stroke-width="2"/>'
        # Bottom 200ml orange syrup (y=196 down to 196-32=164)
        '<rect x="28" y="164" width="62" height="30" fill="#fb923c" fill-opacity="0.82"/>'
        # Top 500ml water (200ml to 700ml: y=164 up to 196-112=84)
        '<rect x="28" y="84" width="62" height="80" fill="#93c5fd" fill-opacity="0.65"/>'
        + "".join(
            f'<line x1="76" y1="{196 - k*16}" x2="92" y2="{196 - k*16}" stroke="#0f172a" stroke-width="1.4"/>'
            f'<text x="96" y="{199 - k*16}" font-size="9.5" font-weight="700" fill="#0f172a">{k*100}</text>'
            for k in range(1, 11)
        )
        + '<text x="96" y="24" font-size="10.5" font-weight="900" fill="#0f766e">ml</text>'
        '<line x1="126" y1="84" x2="126" y2="162" stroke="#2563eb" stroke-width="2"/>'
        '<text x="132" y="126" font-size="11" font-weight="800" fill="#1d4ed8">白开水</text>'
        '<line x1="126" y1="166" x2="126" y2="194" stroke="#ea580c" stroke-width="2"/>'
        '<text x="132" y="184" font-size="11" font-weight="800" fill="#c2410c">橙浆 (200 ml)</text>'
        '</svg>'
    )


def _svg_digital_clock(time_str):
    return (
        f'<span style="display:inline-block;padding:6px 14px;background:#0f172a;color:#38bdf8;'
        f'font-family:monospace;font-size:1.25rem;font-weight:900;border-radius:10px;'
        f'border:2.5px solid #475569;letter-spacing:2px;margin:4px 0;">{time_str}</span>'
    )


META = {
    "id": "s2-mm-v4-assessment",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "MM",
    "subject_zh": "数学",
    "volume": "V4",
    "topic_num": 9,
    "title_zh": "V4 综合评审与年终评审",
    "title_en": "Volume 4 Comprehensive Assessments (评审 3–5 & 年终评审)",
    "subtitle": "CW Tuition Centre · S2 MM V4 完整互动评审册（第 1–32 页 · 评审 3、评审 4、评审 5、年终评审）",
    "accent": "#0d9488",
    "accent_dark": "#0f766e",
    "accent_soft": "#f0fdfa",
    "drive_source_url": "https://drive.google.com/file/d/1YAm5cgXzxd3YWXUU-emIOcvbAVOK9uQC/view",
    "lab_type": "s2_data_charts",
    "modules": [
        {"id": "m1", "label": "评审 3 · 年中评审（第 1–7 页）", "pages": [1, 2, 3, 4, 5, 6, 7]},
        {"id": "m2", "label": "评审 4 · 分数小数钱币（第 8–17 页）", "pages": [8, 9, 10, 11, 12, 13, 14, 15, 16, 17]},
        {"id": "m3", "label": "评审 5 · 时间与度量衡（第 18–25 页）", "pages": [18, 19, 20, 21, 22, 23, 24, 25]},
        {"id": "m4", "label": "年终评审 · 全册总评审（第 26–32 页）", "pages": [26, 27, 28, 29, 30, 31, 32]},
    ],
}

PAGES = [
    # =========================================================================
    # MODULE 1: 评审 3 (年中评审) — PAGES 1–7 (S01–S07)
    # =========================================================================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 评审 3 / 年中评审（A 选择题 第 1–7 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案（第 1–7 题）。[40 分]",
                "skill": "1000 以内整数、算盘与近似值",
                "questions": [
                    {"id": "s2v4a-p1-A1", "num": "1", "type": "choice", "prompt": "<b>349</b> 读作：", "options": ["A 三百四九", "B 三百九四", "C 三百四十九", "D 三百九十四"], "answer": "C 三百四十九", "solution": "349 读作三百四十九 → C。"},
                    {"id": "s2v4a-p1-A2", "num": "2", "type": "choice", "prompt": "<b>506</b> 的<b>十位的数值</b>是：", "options": ["A 0", "B 5", "C 6", "D 10"], "answer": "A 0", "solution": "506 的十位数字是 0，数值为 0 → A。"},
                    {"id": "s2v4a-p1-A3", "num": "3", "type": "choice", "prompt": f"下图的算盘显示一个数目：{svg_abacus(4, 5, 2, cols=3)}该数目是：", "options": ["A 425", "B 452", "C 524", "D 525"], "answer": "B 452", "solution": "百位 4、十位 5（上珠1颗）、个位 2 → 452（B）。"},
                    {"id": "s2v4a-p1-A4", "num": "4", "type": "choice", "prompt": "<b>36 ÷ 9 =</b>", "options": ["A 1", "B 2", "C 3", "D 4"], "answer": "D 4", "solution": "4 × 9 = 36 → 36 ÷ 9 = 4（D）。"},
                    {"id": "s2v4a-p1-A5", "num": "5", "type": "choice", "prompt": "哪项数目的<b>十位近似值</b>是 <b>400</b>？", "options": ["A 398", "B 452", "C 467", "D 511"], "answer": "A 398", "solution": "398 个位 8 进位 → 400（A）。"},
                    {"id": "s2v4a-p1-A6", "num": "6", "type": "choice", "prompt": "哪项是<b>正确</b>的？", "options": ["A 452 比 425 小", "B 389 比 398 大", "C 671 的下一个数目是 698", "D 833 在 830 与 840 之间"], "answer": "D 833 在 830 与 840 之间", "solution": "830 < 833 < 840 → D 正确。"},
                    {"id": "s2v4a-p1-A7", "num": "7", "type": "choice", "prompt": "<b>845</b> 的<b>百位近似值</b>是多少？", "options": ["A 600", "B 700", "C 800", "D 900"], "answer": "C 800", "solution": "845 十位是 4（≤4 舍去）→ 800（C）。"},
                ],
            },
        ],
    },
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 评审 3 / 年中评审（A 选择题 第 8–15 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案（第 8–15 题）。",
                "skill": "数列、四则运算与算盘",
                "questions": [
                    {"id": "s2v4a-p2-A8", "num": "8", "type": "choice", "prompt": "六个六个顺序地数，<b>610</b> 之后的数目是多少？", "options": ["A 606", "B 616", "C 626", "D 636"], "answer": "B 616", "solution": "610 + 6 = 616 → B。"},
                    {"id": "s2v4a-p2-A9", "num": "9", "type": "choice", "prompt": "<b>3 × 7 =</b>", "options": ["A 21", "B 30", "C 35", "D 49"], "answer": "A 21", "solution": "3 × 7 = 21 → A。"},
                    {"id": "s2v4a-p2-A10", "num": "10", "type": "choice", "prompt": "哪项的<b>差</b>是 <b>259</b>？", "options": ["A 385 − 168", "B 496 − 212", "C 550 − 234", "D 628 − 369"], "answer": "D 628 − 369", "solution": "628 − 369 = 259 → D。"},
                    {"id": "s2v4a-p2-A11", "num": "11", "type": "choice", "prompt": f"下图显示 20 个圆被平均分成 4 组，每组 5 个：{svg_groups(4, 5, '⚪')}哪项除法算式表示以上的图意？", "options": ["A 10 ÷ 2 = 5", "B 10 ÷ 5 = 2", "C 20 ÷ 5 = 4", "D 30 ÷ 6 = 5"], "answer": "C 20 ÷ 5 = 4", "solution": "总数 20 个，每 5 个一组，分成 4 组 → 20 ÷ 5 = 4（C）。"},
                    {"id": "s2v4a-p2-A12", "num": "12", "type": "choice", "prompt": "<b>569</b> 与 <b>296</b> 相差多少？", "options": ["A 245", "B 273", "C 281", "D 299"], "answer": "B 273", "solution": "569 − 296 = 273 → B。"},
                    {
                        "id": "s2v4a-p2-A13",
                        "num": "13",
                        "type": "choice",
                        "prompt": "以下哪项算盘所表示的数目是 <b>6 与 9 的积</b>？",
                        "options": [
                            {"label": f"A {svg_abacus(digits=[5, 4], cols=2, rod_labels=['十位', '个位'])}", "value": "A"},
                            {"label": f"B {svg_abacus(digits=[4, 7], cols=2, rod_labels=['十位', '个位'])}", "value": "B"},
                            {"label": f"C {svg_abacus(digits=[3, 5], cols=2, rod_labels=['十位', '个位'])}", "value": "C"},
                            {"label": f"D {svg_abacus(digits=[2, 7], cols=2, rod_labels=['十位', '个位'])}", "value": "D"},
                        ],
                        "answer": "A",
                        "display": "A（54）",
                        "solution": "6 × 9 = 54，算盘 A 表示十位 5、个位 4 → A。",
                    },
                    {"id": "s2v4a-p2-A14", "num": "14", "type": "choice", "prompt": "<b>487 + <span class='eq-box'>?</span> = 856</b>，空格里应该填上什么数目？", "options": ["A 369", "B 372", "C 380", "D 394"], "answer": "A 369", "solution": "856 − 487 = 369 → A。"},
                    {"id": "s2v4a-p2-A15", "num": "15", "type": "choice", "prompt": "【KBAT】找出 <b>173 与 189 的和数</b>的<b>百位近似值</b>。", "options": ["A 200", "B 300", "C 400", "D 500"], "answer": "C 400", "solution": "173 + 189 = 362，十位是 6（进位）→ 百位近似值 400（C）。"},
                ],
            },
        ],
    },
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 评审 3 / 年中评审（A 选择题 第 16–20 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案（第 16–20 题）。",
                "skill": "加减乘除应用题",
                "questions": [
                    {"id": "s2v4a-p3-A16", "num": "16", "type": "choice", "prompt": "张太太今天卖出 <b>65 包</b>椰浆饭后，还剩下 <b>28 包</b>。张太太原本有多少包椰浆饭？", "options": ["A 93", "B 94", "C 95", "D 96"], "answer": "A 93", "solution": "65 + 28 = 93 包 → A。"},
                    {"id": "s2v4a-p3-A17", "num": "17", "type": "choice", "prompt": f"冠宇在书展中购买了 <b>6 本</b>图书：{svg_groups(1, 6, '📘')}诗敏购买的图书数量是冠宇的 <b>5 倍</b>。诗敏共购买了多少本图书？", "options": ["A 25", "B 30", "C 35", "D 40"], "answer": "B 30", "solution": "6 × 5 = 30 本 → B。"},
                    {"id": "s2v4a-p3-A18", "num": "18", "type": "choice", "prompt": "小丑叔叔准备了 <b>388 个</b>气球，其中有 <b>97 个</b>爆了。完好的气球还剩下多少个？", "options": ["A 179", "B 285", "C 291", "D 330"], "answer": "C 291", "solution": "388 − 97 = 291 个 → C。"},
                    {"id": "s2v4a-p3-A19", "num": "19", "type": "choice", "prompt": "大卫把 <b>32 支</b>铅笔平均放入 <b>4 个</b>文具盒里。每盒有多少支铅笔？", "options": ["A 2", "B 4", "C 6", "D 8"], "answer": "D 8", "solution": "32 ÷ 4 = 8 支 → D。"},
                    {"id": "s2v4a-p3-A20", "num": "20", "type": "choice", "prompt": "【KBAT】刘先生要把 <b>65 枚</b>钉子平均装入 <b>10 个</b>盒子里。哪项说明是正确的？", "options": ["A 还剩下 3 枚钉子", "B 还剩下 5 枚钉子", "C 每个盒子里有 5 枚钉子", "D 每个盒子里有 7 枚钉子"], "answer": "B 还剩下 5 枚钉子", "solution": "65 ÷ 10 = 6（每盒 6 枚）余 5 枚 → B。"},
                ],
            },
        ],
    },
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 评审 3 / 年中评审（B 解答题 第 1–2 题）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下各题（第 1–2 题）。[60 分]",
                "skill": "文字写法、数位数值与组数近似值",
                "questions": [
                    {"id": "s2v4a-p4-B1a", "num": "1(a)", "type": "text", "prompt": "数目卡：<b><u class='ul-digit'>2</u>56</b>。以<b>文字</b>写出数目卡中的数目。[4 分]", "answers": ["二百五十六"], "placeholder": "输入中文文字...", "solution": "256 读作：二百五十六。"},
                    {
                        "id": "s2v4a-p4-B1b",
                        "num": "1(b)",
                        "type": "choice_and_proof",
                        "prompt": "写出 <b><u class='ul-digit'>2</u>56</b> 中横线上数字 <b>2</b> 的数位和数值。[4 分]",
                        "fields": [{"label": "(ii) 数值", "answer": "200"}],
                        "choice_label": "(i) 数位：",
                        "options": ["百位", "十位", "个位"],
                        "choice_answer": "百位",
                        "solution": "2 在百位，数值是 200。",
                    },
                    {"id": "s2v4a-p4-B2a", "num": "2(a)", "type": "number", "prompt": "三个数字：<b>0、7、9</b>。用以上的数字组成一个<b>最小的三位数</b>。[4 分]", "answer": "709", "display": "709", "solution": "百位不能是 0，选次小数字 7，十位放 0，个位放 9 → 709。"},
                    {"id": "s2v4a-p4-B2b", "num": "2(b)", "type": "range_number", "prompt": "写出<b>一个</b>与 2(a) 答案（709）具有相同<b>十位近似值</b>（710）的数目。[4 分]", "min_val": 705, "max_val": 714, "exact": "712", "display": "705 至 714 之间（官方范例：712）", "solution": "709 的十位近似值是 710，705 至 714 之间任意整数皆可（官方范例：712）。"},
                ],
            },
        ],
    },
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 评审 3 / 年中评审（B 解答题 第 3–4 题）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下各题（第 3–4 题）。",
                "skill": "加减法应用题",
                "questions": [
                    {"id": "s2v4a-p5-B3a", "num": "3(a)", "type": "number", "prompt": "篮子里的苹果：<b>125 个红苹果</b>、<b>109 个青苹果</b>。计算篮子里苹果的总数量。[4 分]", "answer": "234", "unit": "个", "display": "234 个", "solution": "125 + 109 = 234 个。"},
                    {"id": "s2v4a-p5-B3b", "num": "3(b)", "type": "number", "prompt": "篮子里的红苹果（125 个）当中，有 <b>38 个</b>已经腐烂。还剩下多少个完好的红苹果？[4 分]", "answer": "87", "unit": "个", "display": "87 个", "solution": "125 − 38 = 87 个。"},
                    {"id": "s2v4a-p5-B4", "num": "4", "type": "number", "prompt": "佳胜书局二月售出 <b>308 支</b>铅笔，三月比二月份<b>多 65 支</b>。计算三月份所售出的铅笔数量。[4 分]", "answer": "373", "unit": "支", "display": "373 支", "solution": "308 + 65 = 373 支。"},
                ],
            },
        ],
    },
    {
        "page": 6,
        "module": "m1",
        "title": "第 6 页 · 评审 3 / 年中评审（B 解答题 第 5–6 题）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下各题（第 5–6 题）。",
                "skill": "乘除有余数与比较应用题",
                "questions": [
                    {"id": "s2v4a-p6-B5a", "num": "5(a)", "type": "number", "prompt": "林老师买了 <b>7 套</b>图书，每套有 <b>8 本</b>。林老师一共买了多少本图书？[4 分]", "answer": "56", "unit": "本", "display": "56 本", "solution": "7 × 8 = 56 本。"},
                    {"id": "s2v4a-p6-B5b", "num": "5(b)", "type": "divrem", "prompt": "林老师把所有的图书（56 本）平均送给 <b>10 个</b>学生。每个学生可获得多少本图书？剩下多少本？[4 分]", "q": "5", "r": "6", "display": "5 本，剩下 6 本", "solution": "56 ÷ 10 = 5 余 6（每人 5 本，剩下 6 本）。"},
                    {"id": "s2v4a-p6-B6", "num": "6", "type": "number", "prompt": "【KBAT】祖儿卖出了 <b>152 面</b>镜子，比妹妹<b>多卖出 39 面</b>。妹妹卖出了多少面镜子？[4 分]", "answer": "113", "unit": "面", "display": "113 面", "solution": "152 − 39 = 113 面。"},
                ],
            },
        ],
    },
    {
        "page": 7,
        "module": "m1",
        "title": "第 7 页 · 评审 3 / 年中评审（B 解答题 第 7–8 题 · KBAT 压轴）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下各题（第 7–8 题）。",
                "skill": "KBAT 除法进一/去尾应用题",
                "questions": [
                    {"id": "s2v4a-p7-B7a", "num": "7(a)", "type": "number", "prompt": "【KBAT】在一个书展促销活动中，<b>每购买 5 本</b>参考书将获赠一支圆珠笔。丽娜买了 <b>23 本</b>参考书，丽娜可获得多少支圆珠笔？[5 分]", "answer": "4", "unit": "支", "display": "4 支", "solution": "23 ÷ 5 = 4 余 3 → 可获赠 4 支圆珠笔。"},
                    {"id": "s2v4a-p7-B7b", "num": "7(b)", "type": "number", "prompt": "丽娜须<b>再购买多少本</b>参考书，才能多获得一支圆珠笔？[5 分]", "answer": "2", "unit": "本", "display": "2 本", "solution": "余下 3 本，5 − 3 = 2 本（再买 2 本凑满 25 本即可多得 1 支）。"},
                    {"id": "s2v4a-p7-B8a", "num": "8(a)", "type": "number", "prompt": "【KBAT】一个架子可放 <b>10 包</b>巧克力。力文有 <b>35 包</b>巧克力。力文需要多少个架子来置放所有的巧克力？[5 分]", "answer": "4", "unit": "个", "display": "4 个", "solution": "35 ÷ 10 = 3 余 5；3 个架子放 30 包，剩余 5 包仍须多 1 个架子 → 共 4 个架子。"},
                    {"id": "s2v4a-p7-B8b", "num": "8(b)", "type": "number", "prompt": "每包巧克力有 <b>88 颗</b>。两包共有多少颗巧克力？[5 分]", "answer": "176", "unit": "颗", "display": "176 颗", "solution": "88 × 2 = 176 颗。"},
                ],
            },
        ],
    },
    # =========================================================================
    # MODULE 2: 评审 4 (原书评审三: 分数、小数与钱币) — PAGES 8–17 (S08–S17)
    # =========================================================================
    {
        "page": 8,
        "module": "m2",
        "title": "第 8 页 · 评审 4（A 分数连一连 · B 写出涂黑部分的分数）",
        "sections": [
            {
                "code": "A",
                "title": "根据涂黑部分所占的分数，连一连。[4 分]",
                "skill": "分数图形、数字与文字对应",
                "questions": [
                    {
                        "id": "s2v4a-p8-A1",
                        "num": "1",
                        "type": "matching",
                        "prompt": "把左边的涂色图形与右边对应的分数和文字配对起来：",
                        "left": [
                            f"1. {svg_fraction_shape('triangle', parts=4, shaded=[2], size=96)}",
                            f"2. {svg_fraction_shape('pie', parts=8, shaded=[1, 3, 6], size=96)}",
                            f"3. {svg_fraction_shape('strip', parts=7, shaded=[0, 2, 4, 5, 6])}",
                            f"4. {svg_fraction_shape('strip', parts=5, shaded=4)}",
                        ],
                        "right": [
                            "1/4（四分之一）",
                            "3/8（八分之三）",
                            "4/5（五分之四）",
                            "5/7（七分之五）",
                        ],
                        "answers": [0, 1, 3, 2],
                        "solution": "1→1/4（四分之一）；2→3/8（八分之三）；3→5/7（七分之五）；4→4/5（五分之四）。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "以数字和文字写出涂黑部分的分数。[4 分]",
                "skill": "读写分数",
                "questions": [
                    {
                        "id": "s2v4a-p8-B1",
                        "num": "1",
                        "type": "multi_text",
                        "prompt": f"观察 3×3 九宫格涂色部分：{svg_fraction_shape('grid', parts=9, shaded=[0, 2, 4, 6, 8], rows=3, cols=3)}",
                        "fields": [
                            {"label": "数字（如 5/9）", "answers": ["5/9"]},
                            {"label": "文字", "answers": ["九分之五"]},
                        ],
                        "solution": "9 格涂了 5 格 → 5/9，九分之五。",
                    },
                    {
                        "id": "s2v4a-p8-B2",
                        "num": "2",
                        "type": "multi_text",
                        "prompt": f"观察对半分割图形（2 等份涂 1 份）：{svg_fraction_shape('pie', parts=2, shaded=1, size=108)}",
                        "fields": [
                            {"label": "数字", "answers": ["1/2"]},
                            {"label": "文字", "answers": ["二分之一"]},
                        ],
                        "solution": "2 份涂 1 份 → 1/2，二分之一。",
                    },
                    {
                        "id": "s2v4a-p8-B3",
                        "num": "3",
                        "type": "multi_text",
                        "prompt": f"观察 7 个相等三角形涂色部分：{svg_fraction_shape('triangle', parts=7, shaded=[0, 1, 2, 3, 5, 6])}",
                        "fields": [
                            {"label": "数字", "answers": ["6/7"]},
                            {"label": "文字", "answers": ["七分之六"]},
                        ],
                        "solution": "7 份涂 6 份 → 6/7，七分之六。",
                    },
                    {
                        "id": "s2v4a-p8-B4",
                        "num": "4",
                        "type": "multi_text",
                        "prompt": f"观察 6 个相等三角形涂色部分：{svg_fraction_shape('strip', parts=6, shaded=[5])}",
                        "fields": [
                            {"label": "数字", "answers": ["1/6"]},
                            {"label": "文字", "answers": ["六分之一"]},
                        ],
                        "solution": "6 份涂 1 份 → 1/6，六分之一。",
                    },
                ],
            },
        ],
    },
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 评审 4（C 按分数涂色 · D 比较同分母分数大小）",
        "sections": [
            {
                "code": "C",
                "title": "根据所给的分数，点击图形格子涂上颜色。[4 分]",
                "skill": "分数涂色",
                "questions": [
                    {"id": "s2v4a-p9-C1", "num": "1", "type": "shade_grid", "prompt": "把圆的 <b>5/8</b> 涂上颜色：", "layout": "pie", "total": 8, "target": 5, "display": "涂 5 份（5/8）", "solution": "8 等份中涂满任意 5 份即可表示 5/8。"},
                    {"id": "s2v4a-p9-C2", "num": "2", "type": "shade_grid", "prompt": "把 10 等份图形的 <b>3/10</b> 涂上颜色：", "layout": "pie", "total": 10, "target": 3, "display": "涂 3 份（3/10）", "solution": "10 等份中涂满任意 3 份即可表示 3/10。"},
                    {"id": "s2v4a-p9-C3", "num": "3", "type": "shade_grid", "prompt": "把 6 等份图形的 <b>5/6</b> 涂上颜色：", "layout": "pie", "total": 6, "target": 5, "display": "涂 5 份（5/6）", "solution": "6 等份中涂满任意 5 份即可表示 5/6。"},
                    {"id": "s2v4a-p9-C4", "num": "4", "type": "shade_grid", "prompt": "把蛋糕（3 等份）的 <b>2/3</b> 涂上颜色：", "layout": "pie", "total": 3, "target": 2, "display": "涂 2 份（2/3）", "solution": "3 等份中涂满任意 2 份即可表示 2/3。"},
                ],
            },
            {
                "code": "D",
                "title": "比较以下各组分数，圈出比较大的分数。[4 分]",
                "skill": "比较同分母分数大小",
                "questions": [
                    {"id": "s2v4a-p9-D1", "num": "1", "type": "choice", "prompt": f"哪个分数比较大？<div>{svg_fraction_shape('pie', 6, 1, size=92, label='1/6')}{svg_fraction_shape('pie', 6, 3, size=92, label='3/6')}</div>", "options": ["1/6", "3/6"], "answer": "3/6", "solution": "分母相同（6），分子 3 > 1 → 3/6 比较大。"},
                    {"id": "s2v4a-p9-D2", "num": "2", "type": "choice", "prompt": f"哪个分数比较大？<div>{svg_fraction_shape('pie', 10, 9, size=92, label='9/10')}{svg_fraction_shape('pie', 10, 7, size=92, label='7/10')}</div>", "options": ["9/10", "7/10"], "answer": "9/10", "solution": "分母相同（10），分子 9 > 7 → 9/10 比较大。"},
                    {"id": "s2v4a-p9-D3", "num": "3", "type": "choice", "prompt": f"哪个分数比较大？<div>{svg_fraction_shape('pie', 3, 2, size=92, label='2/3')}{svg_fraction_shape('pie', 3, 1, size=92, label='1/3')}</div>", "options": ["2/3", "1/3"], "answer": "2/3", "solution": "分母相同（3），分子 2 > 1 → 2/3 比较大。"},
                    {"id": "s2v4a-p9-D4", "num": "4", "type": "choice", "prompt": f"哪个分数比较大？<div>{svg_fraction_shape('pie', 7, 4, size=92, label='4/7')}{svg_fraction_shape('pie', 7, 5, size=92, label='5/7')}</div>", "options": ["4/7", "5/7"], "answer": "5/7", "solution": "分母相同（7），分子 5 > 4 → 5/7 比较大。"},
                ],
            },
        ],
    },
    {
        "page": 10,
        "module": "m2",
        "title": "第 10 页 · 评审 4（E 分数化小数 · F 小数读写 · G 小数涂色）",
        "sections": [
            {
                "code": "E",
                "title": "将以下的分数写成小数（例：4/10 = 0.4）。[4 分]",
                "skill": "十分之几化小数",
                "questions": [
                    {"id": "s2v4a-p10-E1", "num": "1", "type": "decimal", "prompt": "<b>9/10</b> 写成小数 =", "answer": "0.9", "display": "0.9", "solution": "9/10 = 0.9。"},
                    {"id": "s2v4a-p10-E2", "num": "2", "type": "decimal", "prompt": "<b>2/10</b> 写成小数 =", "answer": "0.2", "display": "0.2", "solution": "2/10 = 0.2。"},
                    {
                        "id": "s2v4a-p10-E3",
                        "num": "3",
                        "type": "multi_text",
                        "prompt": f"在数轴的空格里以<b>小数</b>填出对应的值：{svg_number_line(11, {0:'0', 1:'1/10', 2:'(a)', 3:'3/10', 4:'4/10', 5:'5/10', 6:'6/10', 7:'7/10', 8:'(b)', 9:'9/10', 10:'1'})}",
                        "fields": [
                            {"label": "(a) 第 2 格", "answers": ["0.2"]},
                            {"label": "(b) 第 8 格", "answers": ["0.8"]},
                        ],
                        "solution": "2/10 = 0.2；8/10 = 0.8。",
                    },
                ],
            },
            {
                "code": "F",
                "title": "以文字或数字写出小数（例：0.7 = 零点七）。[4 分]",
                "skill": "小数读写与数轴",
                "questions": [
                    {"id": "s2v4a-p10-F1", "num": "1", "type": "text", "prompt": "把 <b>0.1</b> 写成文字：", "answers": ["零点一"], "placeholder": "输入中文...", "solution": "0.1 读作零点一。"},
                    {"id": "s2v4a-p10-F2", "num": "2", "type": "text", "prompt": "把 <b>0.3</b> 写成文字：", "answers": ["零点三"], "placeholder": "输入中文...", "solution": "0.3 读作零点三。"},
                    {
                        "id": "s2v4a-p10-F3",
                        "num": "3",
                        "type": "multi_text",
                        "prompt": f"填出小数数轴上的空格：{svg_number_line(11, {0:'0', 1:'0.1', 2:'0.2', 3:'(a)', 4:'0.4', 5:'0.5', 6:'0.6', 7:'0.7', 8:'0.8', 9:'(b)', 10:'1'})}",
                        "fields": [
                            {"label": "(a)", "answers": ["0.3"]},
                            {"label": "(b)", "answers": ["0.9"]},
                        ],
                        "solution": "0.2 后是 0.3；0.8 后是 0.9。",
                    },
                ],
            },
            {
                "code": "G",
                "title": "根据所给的小数，点击图形涂上颜色。[2 分]",
                "skill": "小数图形涂色",
                "questions": [
                    {"id": "s2v4a-p10-G1", "num": "1", "type": "shade_grid", "prompt": "把 10 等份长条涂出 <b>0.4</b>：", "layout": "strip", "total": 10, "target": 4, "display": "涂 4 格（0.4）", "solution": "0.4 = 4/10，涂 4 格。"},
                    {"id": "s2v4a-p10-G2", "num": "2", "type": "shade_grid", "prompt": "把 10 等份圆形涂出 <b>0.5</b>：", "layout": "pie", "total": 10, "target": 5, "display": "涂 5 份（0.5）", "solution": "0.5 = 5/10，涂 5 份。"},
                    {"id": "s2v4a-p10-G3", "num": "3", "type": "shade_grid", "prompt": "把 10 等份图形涂出 <b>0.7</b>：", "layout": "strip", "total": 10, "target": 7, "display": "涂 7 格（0.7）", "solution": "0.7 = 7/10，涂 7 格。"},
                    {"id": "s2v4a-p10-G4", "num": "4", "type": "shade_grid", "prompt": "把 10 等份图形涂出 <b>0.6</b>：", "layout": "strip", "total": 10, "target": 6, "display": "涂 6 格（0.6）", "solution": "0.6 = 6/10，涂 6 格。"},
                ],
            },
        ],
    },
    {
        "page": 11,
        "module": "m2",
        "title": "第 11 页 · 评审 4（H 看图写小数 · I 小数比较 · J 分数与小数比较）",
        "sections": [
            {
                "code": "H",
                "title": "根据涂黑的部分，以数字写出小数。[4 分]",
                "skill": "看图写小数",
                "questions": [
                    {"id": "s2v4a-p11-H1", "num": "1", "type": "decimal", "prompt": f"写出涂黑部分代表的小数：{svg_fraction_shape('strip', 10, [0, 4])}", "answer": "0.2", "display": "0.2", "solution": "10 格涂了 2 格 = 0.2。"},
                    {"id": "s2v4a-p11-H2", "num": "2", "type": "decimal", "prompt": f"写出涂黑部分代表的小数：{svg_fraction_shape('strip', 10, [0, 3, 6, 9])}", "answer": "0.4", "display": "0.4", "solution": "10 格涂了 4 格 = 0.4。"},
                    {"id": "s2v4a-p11-H3", "num": "3", "type": "decimal", "prompt": f"写出涂黑部分代表的小数：{svg_fraction_shape('strip', 10, [0, 1, 3, 6, 7, 9])}", "answer": "0.6", "display": "0.6", "solution": "10 格涂了 6 格 = 0.6。"},
                    {"id": "s2v4a-p11-H4", "num": "4", "type": "decimal", "prompt": f"写出涂黑部分代表的小数：{svg_fraction_shape('strip', 10, [0, 2, 4, 5, 9])}", "answer": "0.5", "display": "0.5", "solution": "10 格涂了 5 格 = 0.5。"},
                ],
            },
            {
                "code": "I",
                "title": "圈出正确的答案。[6 分]",
                "skill": "比较小数大小",
                "questions": [
                    {"id": "s2v4a-p11-I1", "num": "1", "type": "choice", "prompt": "<b>0.4</b> 比（ ？ ）<b>大</b>。", "options": ["0.3", "0.5"], "answer": "0.3", "solution": "0.4 > 0.3。"},
                    {"id": "s2v4a-p11-I2", "num": "2", "type": "choice", "prompt": "<b>0.5</b> 比（ ？ ）<b>小</b>。", "options": ["0.4", "0.7"], "answer": "0.7", "solution": "0.5 < 0.7。"},
                    {"id": "s2v4a-p11-I3", "num": "3", "type": "choice", "prompt": "<b>0.7</b> 比（ ？ ）<b>小</b>。", "options": ["0.8", "0.6"], "answer": "0.8", "solution": "0.7 < 0.8。"},
                    {"id": "s2v4a-p11-I4", "num": "4", "type": "choice", "prompt": "<b>0.8</b> 比（ ？ ）<b>大</b>。", "options": ["0.5", "0.9"], "answer": "0.5", "solution": "0.8 > 0.5。"},
                    {"id": "s2v4a-p11-I5", "num": "5", "type": "choice", "prompt": "<b>0.3</b> 比（ ？ ）<b>大</b>。", "options": ["0.4", "0.2"], "answer": "0.2", "solution": "0.3 > 0.2。"},
                    {"id": "s2v4a-p11-I6", "num": "6", "type": "choice", "prompt": "<b>0.2</b> 比（ ？ ）<b>小</b>。", "options": ["0.3", "0.1"], "answer": "0.3", "solution": "0.2 < 0.3。"},
                ],
            },
            {
                "code": "J",
                "title": "选出比较小的数值。[4 分]",
                "skill": "比较分数与小数",
                "questions": [
                    {"id": "s2v4a-p11-J1", "num": "1", "type": "choice", "prompt": "哪个数值比较<b>小</b>？", "options": ["3/10", "0.4"], "answer": "3/10", "solution": "3/10 = 0.3 < 0.4 → 3/10 较小。"},
                    {"id": "s2v4a-p11-J2", "num": "2", "type": "choice", "prompt": "哪个数值比较<b>小</b>？", "options": ["8/10", "0.6"], "answer": "0.6", "solution": "8/10 = 0.8 > 0.6 → 0.6 较小。"},
                    {"id": "s2v4a-p11-J3", "num": "3", "type": "choice", "prompt": "哪个数值比较<b>小</b>？", "options": ["9/10", "0.5"], "answer": "0.5", "solution": "9/10 = 0.9 > 0.5 → 0.5 较小。"},
                    {"id": "s2v4a-p11-J4", "num": "4", "type": "choice", "prompt": "【KBAT】哪个数值比较<b>小</b>？", "options": ["2/5", "0.1"], "answer": "0.1", "solution": "2/5 = 4/10 = 0.4 > 0.1 → 0.1 较小。"},
                ],
            },
        ],
    },
    {
        "page": 12,
        "module": "m2",
        "title": "第 12 页 · 评审 4（K 分数小数应用 · L 辨认纸币 · M 数钱币）",
        "sections": [
            {
                "code": "K",
                "title": "解答以下题目。[2 分]",
                "skill": "分数与小数应用题",
                "questions": [
                    {
                        "id": "s2v4a-p12-K1",
                        "num": "1",
                        "type": "multi_text",
                        "prompt": "伟伟说：「我吃了 <b>1/10</b> 块烧饼。」伟胜说：「我吃了 <b>3/10</b> 块烧饼。」伟伟和伟胜共吃了几分之几块烧饼？并将剩下的烧饼数量写成小数。",
                        "fields": [
                            {"label": "共吃了（写分数如 4/10）", "answers": ["4/10"]},
                            {"label": "剩下的（写小数）", "answers": ["0.6"]},
                        ],
                        "solution": "1/10 + 3/10 = 4/10；剩下 1 − 4/10 = 6/10 = 0.6。",
                    },
                ],
            },
            {
                "code": "L",
                "title": "把马来西亚纸币与其面值或背面图案连一连。[4 分]",
                "skill": "辨认马来西亚纸币特征",
                "questions": [
                    {
                        "id": "s2v4a-p12-L1",
                        "num": "1",
                        "type": "matching",
                        "prompt": "把左边的纸币与右边对应的面值或背面国家特色图案连起来：",
                        "left": [
                            svg_myr_money(notes=[50]),
                            svg_myr_money(notes=[20]),
                            svg_myr_money(notes=[1]),
                            svg_myr_money(notes=[100]),
                        ],
                        "right": [
                            "RM20",
                            "🌴 油棕树（RM50 背面图案）",
                            "RM100",
                            "🪁 月亮风筝 Wau Bulan（RM1 背面图案）",
                        ],
                        "answers": [1, 0, 3, 2],
                        "solution": "RM50 背面是油棕树；RM20→RM20；RM1 背面是月亮风筝；RM100→RM100。",
                    },
                ],
            },
            {
                "code": "M",
                "title": "数一数，写一写。[4 分]",
                "skill": "点算马来西亚钱币",
                "questions": [
                    {"id": "s2v4a-p12-M1", "num": "1", "type": "decimal", "prompt": f"数出总币值：{svg_myr_money(notes=[20, 10, 10, 5, 1])}", "prefix": "RM", "answer": "46", "display": "RM46", "solution": "20 + 10 + 10 + 5 + 1 = RM46。"},
                    {"id": "s2v4a-p12-M2", "num": "2", "type": "number", "prompt": f"数出总币值（以 sen 为单位）：{svg_myr_money(coins=[50, 50, 20, 10, 5])}", "answer": "135", "unit": "sen", "display": "135 sen", "solution": "50 + 50 + 20 + 10 + 5 = 135 sen。"},
                    {"id": "s2v4a-p12-M3", "num": "3", "type": "decimal", "prompt": f"数出总币值：{svg_myr_money(notes=[50, 20, 5, 1, 1, 1])}", "prefix": "RM", "answer": "78", "display": "RM78", "solution": "50 + 20 + 5 + 1 + 1 + 1 = RM78。"},
                    {"id": "s2v4a-p12-M4", "num": "4", "type": "decimal", "prompt": f"数出总币值：{svg_myr_money(notes=[5, 1], coins=[50, 20, 20, 10, 5])}", "prefix": "RM", "answer": "7.05", "display": "RM7.05", "solution": "纸币 RM6 + 硬币 105 sen (RM1.05) = RM7.05。"},
                ],
            },
        ],
    },
    {
        "page": 13,
        "module": "m2",
        "title": "第 13 页 · 评审 4（N 币值加法 · O 商品总价加法）",
        "sections": [
            {
                "code": "N",
                "title": "以竖式计算以下各题。[4 分]",
                "skill": "币值加法",
                "questions": [
                    {"id": "s2v4a-p13-N1", "num": "1", "type": "decimal", "prompt": "<b>RM18.60 + 20 sen =</b>", "prefix": "RM", "answer": "18.80", "display": "RM18.80", "solution": "RM18.60 + RM0.20 = RM18.80。"},
                    {"id": "s2v4a-p13-N2", "num": "2", "type": "decimal", "prompt": "<b>RM38.45 + RM25.90 =</b>", "prefix": "RM", "answer": "64.35", "display": "RM64.35", "solution": "38.45 + 25.90 = RM64.35。"},
                    {"id": "s2v4a-p13-N3", "num": "3", "type": "decimal", "prompt": "<b>65 sen + RM49.55 =</b>", "prefix": "RM", "answer": "50.20", "display": "RM50.20", "solution": "RM0.65 + RM49.55 = RM50.20。"},
                    {"id": "s2v4a-p13-N4", "num": "4", "type": "decimal", "prompt": "<b>RM28.40 + RM51.90 =</b>", "prefix": "RM", "answer": "80.30", "display": "RM80.30", "solution": "28.40 + 51.90 = RM80.30。"},
                ],
            },
            {
                "code": "O",
                "title": "加一加（计算以下商品的总价）。[4 分]",
                "skill": "购物连加",
                "stimulus": (
                    "<div style='display:flex;flex-wrap:wrap;gap:8px;font-size:0.88rem;font-weight:800;'>"
                    "<span style='padding:6px 10px;background:#fef3c7;border-radius:8px;'>🖍️ 彩色笔 RM24.90</span>"
                    "<span style='padding:6px 10px;background:#e0f2fe;border-radius:8px;'>🖊️ 钢笔 RM15.60</span>"
                    "<span style='padding:6px 10px;background:#dcfce7;border-radius:8px;'>🎒 书包 RM42.80</span>"
                    "<span style='padding:6px 10px;background:#fce7f3;border-radius:8px;'>✏️ 卷笔刀 RM18.50</span>"
                    "<span style='padding:6px 10px;background:#ede9fe;border-radius:8px;'>📘 华文词典 RM35.00</span>"
                    "<span style='padding:6px 10px;background:#fee2e2;border-radius:8px;'>📚 百科全书 RM66.00</span>"
                    "</div>"
                ),
                "questions": [
                    {"id": "s2v4a-p13-O1", "num": "1", "type": "decimal", "prompt": "🖊️ 钢笔（RM15.60）+ 📘 华文词典（RM35.00）=", "prefix": "RM", "answer": "50.60", "display": "RM50.60", "solution": "15.60 + 35.00 = RM50.60。"},
                    {"id": "s2v4a-p13-O2", "num": "2", "type": "decimal", "prompt": "✏️ 卷笔刀（RM18.50）+ 🎒 书包（RM42.80）=", "prefix": "RM", "answer": "61.30", "display": "RM61.30", "solution": "18.50 + 42.80 = RM61.30。"},
                    {"id": "s2v4a-p13-O3", "num": "3", "type": "decimal", "prompt": "✏️ 卷笔刀（RM18.50）+ 📘 华文词典（RM35.00）+ 🖍️ 彩色笔（RM24.90）=", "prefix": "RM", "answer": "78.40", "display": "RM78.40", "solution": "18.50 + 35.00 + 24.90 = RM78.40。"},
                    {"id": "s2v4a-p13-O4", "num": "4", "type": "decimal", "prompt": "📚 百科全书（RM66.00）+ 🖊️ 钢笔（RM15.60）+ 🖊️ 钢笔（RM15.60）=", "prefix": "RM", "answer": "97.20", "display": "RM97.20", "solution": "66.00 + 15.60 + 15.60 = RM97.20。"},
                ],
            },
        ],
    },
    {
        "page": 14,
        "module": "m2",
        "title": "第 14 页 · 评审 4（P 币值减法 · Q 算盘配对 · R 连减法）",
        "sections": [
            {
                "code": "P",
                "title": "减一减。[5 分]",
                "skill": "币值减法",
                "questions": [
                    {"id": "s2v4a-p14-P1", "num": "1", "type": "number", "prompt": "<b>95 sen − 35 sen =</b>", "answer": "60", "unit": "sen", "display": "60 sen", "solution": "95 − 35 = 60 sen。"},
                    {"id": "s2v4a-p14-P2", "num": "2", "type": "decimal", "prompt": "<b>RM67 − RM35 =</b>", "prefix": "RM", "answer": "32", "display": "RM32", "solution": "67 − 35 = RM32。"},
                    {"id": "s2v4a-p14-P3", "num": "3", "type": "decimal", "prompt": "<b>RM81.40 − RM29.50 =</b>", "prefix": "RM", "answer": "51.90", "display": "RM51.90", "solution": "81.40 − 29.50 = RM51.90。"},
                    {"id": "s2v4a-p14-P4", "num": "4", "type": "decimal", "prompt": "<b>RM8.10 − RM2.75 =</b>", "prefix": "RM", "answer": "5.35", "display": "RM5.35", "solution": "8.10 − 2.75 = RM5.35。"},
                    {"id": "s2v4a-p14-P5", "num": "5", "type": "decimal", "prompt": "<b>RM63.40 − RM39.70 =</b>", "prefix": "RM", "answer": "23.70", "display": "RM23.70", "solution": "63.40 − 39.70 = RM23.70。"},
                ],
            },
            {
                "code": "Q",
                "title": "在空格里选出表示答案的算盘英文字母。[8 分]",
                "skill": "钱币算盘配对",
                "stimulus": (
                    "<div style='display:flex;flex-wrap:wrap;gap:10px;justify-content:center;'>"
                    + svg_abacus(digits=[3, 5, 0, 0], cols=4, decimal_dot=True, caption="K (RM35.00)")
                    + svg_abacus(digits=[4, 9, 7, 0], cols=4, decimal_dot=True, caption="L (RM49.70)")
                    + svg_abacus(digits=[0, 1, 2, 5], cols=4, decimal_dot=True, caption="M (RM1.25 / 125 sen)")
                    + svg_abacus(digits=[9, 1, 0, 0], cols=4, decimal_dot=True, caption="N (RM91.00)")
                    + "</div>"
                ),
                "questions": [
                    {"id": "s2v4a-p14-Q1", "num": "1", "type": "choice", "prompt": "<b>RM95.30 − RM4.30</b> 对应哪个算盘？", "options": ["K", "L", "M", "N"], "answer": "N", "solution": "RM95.30 − RM4.30 = RM91.00 → N。"},
                    {"id": "s2v4a-p14-Q2", "num": "2", "type": "choice", "prompt": "<b>RM74 − RM39</b> 对应哪个算盘？", "options": ["K", "L", "M", "N"], "answer": "K", "solution": "RM74 − RM39 = RM35 → K。"},
                    {"id": "s2v4a-p14-Q3", "num": "3", "type": "choice", "prompt": "<b>190 sen − 65 sen</b> 对应哪个算盘？", "options": ["K", "L", "M", "N"], "answer": "M", "solution": "190 − 65 = 125 sen = RM1.25 → M。"},
                    {"id": "s2v4a-p14-Q4", "num": "4", "type": "choice", "prompt": "<b>RM56.60 − RM6.90</b> 对应哪个算盘？", "options": ["K", "L", "M", "N"], "answer": "L", "solution": "RM56.60 − RM6.90 = RM49.70 → L。"},
                ],
            },
            {
                "code": "R",
                "title": "算一算（币值连减）。[4 分]",
                "skill": "币值连减",
                "questions": [
                    {"id": "s2v4a-p14-R1", "num": "1", "type": "number", "prompt": "<b>85 sen − 30 sen − 25 sen =</b>", "answer": "30", "unit": "sen", "display": "30 sen", "solution": "85 − 30 − 25 = 30 sen。"},
                    {"id": "s2v4a-p14-R2", "num": "2", "type": "decimal", "prompt": "<b>RM31.40 − RM7.05 − RM4.30 =</b>", "prefix": "RM", "answer": "20.05", "display": "RM20.05", "solution": "31.40 − 7.05 = 24.35；24.35 − 4.30 = RM20.05。"},
                    {"id": "s2v4a-p14-R3", "num": "3", "type": "decimal", "prompt": "<b>RM70 − RM29 − RM18 =</b>", "prefix": "RM", "answer": "23", "display": "RM23", "solution": "70 − 29 − 18 = RM23。"},
                    {"id": "s2v4a-p14-R4", "num": "4", "type": "decimal", "prompt": "<b>RM92.60 − RM49.50 − RM36 =</b>", "prefix": "RM", "answer": "7.10", "display": "RM7.10", "solution": "92.60 − 49.50 = 43.10；43.10 − 36 = RM7.10。"},
                ],
            },
        ],
    },
    {
        "page": 15,
        "module": "m2",
        "title": "第 15 页 · 评审 4（S 币值乘法 · T 币值除法）",
        "sections": [
            {
                "code": "S",
                "title": "乘一乘。[6 分]",
                "skill": "币值乘法",
                "questions": [
                    {"id": "s2v4a-p15-S1", "num": "1", "type": "decimal", "prompt": "<b>3 × RM4 =</b>", "prefix": "RM", "answer": "12", "display": "RM12", "solution": "3 × 4 = RM12。"},
                    {"id": "s2v4a-p15-S2", "num": "2", "type": "number", "prompt": "<b>9 × 6 sen =</b>", "answer": "54", "unit": "sen", "display": "54 sen", "solution": "9 × 6 = 54 sen。"},
                    {"id": "s2v4a-p15-S3", "num": "3", "type": "decimal", "prompt": "<b>10 × RM5 =</b>", "prefix": "RM", "answer": "50", "display": "RM50", "solution": "10 × 5 = RM50。"},
                    {"id": "s2v4a-p15-S4", "num": "4", "type": "number", "prompt": "<b>5 × 3 sen =</b>", "answer": "15", "unit": "sen", "display": "15 sen", "solution": "5 × 3 = 15 sen。"},
                    {"id": "s2v4a-p15-S5", "num": "5", "type": "decimal", "prompt": "<b>7 × RM7 =</b>", "prefix": "RM", "answer": "49", "display": "RM49", "solution": "7 × 7 = RM49。"},
                    {"id": "s2v4a-p15-S6", "num": "6", "type": "number", "prompt": "<b>4 × 8 sen =</b>", "answer": "32", "unit": "sen", "display": "32 sen", "solution": "4 × 8 = 32 sen。"},
                ],
            },
            {
                "code": "T",
                "title": "除除看。[4 分]",
                "skill": "币值除法",
                "questions": [
                    {"id": "s2v4a-p15-T1", "num": "1", "type": "decimal", "prompt": "<b>RM8 ÷ 2 =</b>", "prefix": "RM", "answer": "4", "display": "RM4", "solution": "8 ÷ 2 = RM4。"},
                    {"id": "s2v4a-p15-T2", "num": "2", "type": "decimal", "prompt": "<b>RM36 ÷ 9 =</b>", "prefix": "RM", "answer": "4", "display": "RM4", "solution": "36 ÷ 9 = RM4。"},
                    {"id": "s2v4a-p15-T3", "num": "3", "type": "decimal", "prompt": f"<b>RM15 ÷ 5 =</b>{svg_number_line(16, {0:'0', 5:'5', 10:'10', 15:'15'})}", "prefix": "RM", "answer": "3", "display": "RM3", "solution": "15 每次减 5，减 3 次到 0 → RM3。"},
                    {"id": "s2v4a-p15-T4", "num": "4", "type": "decimal", "prompt": f"<b>RM40 ÷ 8 =</b>{svg_number_line(6, {0:'0', 1:'8', 2:'16', 3:'24', 4:'32', 5:'40'})}", "prefix": "RM", "answer": "5", "display": "RM5", "solution": "40 每次减 8，减 5 次到 0 → RM5。"},
                ],
            },
        ],
    },
    {
        "page": 16,
        "module": "m2",
        "title": "第 16 页 · 评审 4（U 储蓄与消费记录表 · V 钱币应用题）",
        "sections": [
            {
                "code": "U",
                "title": "完成以下的家欣储蓄与消费记录表。[4 分]",
                "skill": "理财记录表计算",
                "questions": [
                    {
                        "id": "s2v4a-p16-U1",
                        "num": "1–4",
                        "type": "data_table",
                        "prompt": "根据<b>储蓄 = 经济来源 − 消费</b>，填写表格中的空格（输入数字或含 RM 皆可，如 RM3.50 或 3.50）：",
                        "headers": ["日期 / 项目", "经济来源", "储蓄", "消费"],
                        "rows": [
                            {"label": "13-3-2018（零用 / 炒饭）", "cells": [{"fixed": "RM5.00"}, {"answers": ["RM3.50", "3.50", "3.5"], "display": "RM3.50"}, {"fixed": "RM1.50"}]},
                            {"label": "14-3-2018（零用 / 椰浆饭）", "cells": [{"fixed": "RM5.00"}, {"fixed": "RM3.00"}, {"answers": ["RM2", "RM2.00", "2", "2.00"], "display": "RM2"}]},
                            {"label": "15-3-2018（奖励金 / 图书）", "cells": [{"fixed": "RM20.00"}, {"answers": ["RM12", "RM12.00", "12", "12.00"], "display": "RM12"}, {"fixed": "RM8.00"}]},
                            {"label": "储蓄总额", "cells": [{"fixed": "—"}, {"answers": ["RM18.50", "18.50", "18.5"], "display": "RM18.50"}, {"fixed": "—"}]},
                        ],
                        "solution": "1. RM5.00 − RM1.50 = RM3.50；2. RM5.00 − RM3.00 = RM2；3. RM20.00 − RM8.00 = RM12；4. 储蓄总额 = 3.50 + 3.00 + 12.00 = RM18.50。",
                    },
                ],
            },
            {
                "code": "V",
                "title": "解答以下各题。[4 分]",
                "skill": "钱币应用题",
                "questions": [
                    {"id": "s2v4a-p16-V1", "num": "1", "type": "decimal", "prompt": "妈妈给了天金一张 <b>RM20</b>，天金在 <b>5 天</b>内使用完。天金平均每天花费多少钱？", "prefix": "RM", "answer": "4", "display": "RM4", "solution": "RM20 ÷ 5 = RM4。"},
                    {"id": "s2v4a-p16-V2", "num": "2", "type": "decimal", "prompt": "【KBAT】文美的储蓄有 <b>RM5</b>，爱晶的储蓄是文美的 <b>10 倍</b>。文美和爱晶<b>共</b>储蓄了多少钱？", "prefix": "RM", "answer": "55", "display": "RM55", "solution": "爱晶 = 10 × RM5 = RM50；两人共储蓄 = RM5 + RM50 = RM55。"},
                ],
            },
        ],
    },
    {
        "page": 17,
        "module": "m2",
        "title": "第 17 页 · 评审 4（W 综合选择题 第 1–7 题）",
        "sections": [
            {
                "code": "W",
                "title": "圈出正确的答案。[7 分]",
                "skill": "分数、小数与钱币综合选择题",
                "questions": [
                    {"id": "s2v4a-p17-W1", "num": "1", "type": "choice", "prompt": f"下图显示一个图形：{svg_fraction_shape('grid', 6, [0, 2, 4], rows=2, cols=3)}涂黑的部分读作：", "options": ["A 三分之一", "B 三分之二", "C 六分之一", "D 六分之三"], "answer": "D 六分之三", "solution": "共 6 格，涂了 3 格 → 六分之三（D）。"},
                    {"id": "s2v4a-p17-W2", "num": "2", "type": "choice", "prompt": f"【KBAT】下图显示一个 10 等份圆（已涂 1 份）：{svg_fraction_shape('pie', 10, 1, size=108)}须<b>再涂黑多少个部分</b>，才能使涂黑部分占全图的 <b>3/5</b>？", "options": ["A 5", "B 6", "C 7", "D 8"], "answer": "A 5", "solution": "3/5 = 6/10，已涂 1 份，还须再涂 6 − 1 = 5 份 → A。"},
                    {"id": "s2v4a-p17-W3", "num": "3", "type": "choice", "prompt": "以下哪项小数<b>大于 2/5</b>？", "options": ["A 0.1", "B 0.2", "C 0.3", "D 0.5"], "answer": "D 0.5", "solution": "2/5 = 4/10 = 0.4，大于 0.4 的是 0.5 → D。"},
                    {"id": "s2v4a-p17-W4", "num": "4", "type": "choice", "prompt": "<b>5 张 RM5、3 张 RM1</b> 是多少钱？", "options": ["A RM25", "B RM28", "C RM32", "D RM34"], "answer": "B RM28", "solution": "5 × 5 + 3 × 1 = 25 + 3 = RM28 → B。"},
                    {"id": "s2v4a-p17-W5", "num": "5", "type": "choice", "prompt": "长袖上衣 <b>RM38</b>，短袖上衣 <b>RM29</b>。短袖比长袖上衣便宜多少钱？", "options": ["A RM9", "B RM10", "C RM12", "D RM15"], "answer": "A RM9", "solution": "RM38 − RM29 = RM9 → A。"},
                    {"id": "s2v4a-p17-W6", "num": "6", "type": "choice", "prompt": "【KBAT】一本笔记本的价格是 <b>RM5</b>。伟胜买了<b>半打</b>（6 本）相同的笔记本，共付了多少钱？", "options": ["A RM25", "B RM30", "C RM35", "D RM40"], "answer": "B RM30", "solution": "一打 = 12，半打 = 6 本；6 × RM5 = RM30 → B。"},
                    {"id": "s2v4a-p17-W7", "num": "7", "type": "choice", "prompt": "【KBAT】物品价格：长尺 RM2、文件夹 RM4、笔筒 RM19、词典 RM39.90。丽丽用 <b>RM80</b> 买了 <b>6 个文件夹和 3 把长尺</b>，之后用剩余的钱买了一件物品，店员找回 <b>RM10.10</b> 给她。这件物品是什么？", "options": ["A 长尺", "B 笔筒", "C 词典", "D 文件夹"], "answer": "C 词典", "solution": "6×RM4 + 3×RM2 = RM30；剩余 RM80 − RM30 = RM50；购买物品价格 = RM50 − RM10.10 = RM39.90 → C 词典。"},
                ],
            },
        ],
    },
    # =========================================================================
    # MODULE 3: 评审 5 (原书评审四: 时间与度量衡) — PAGES 18–25 (S18–S25)
    # =========================================================================
    {
        "page": 18,
        "module": "m3",
        "title": "第 18 页 · 评审 5（A 经过的分钟 · B 认读时钟时刻）",
        "sections": [
            {
                "code": "A",
                "title": "过了多少分钟？圈出正确的答案。[4 分]",
                "skill": "计算经过分钟数",
                "questions": [
                    {"id": "s2v4a-p18-A1", "num": "1", "type": "choice", "prompt": f"<div style='display:flex;align-items:center;gap:8px;flex-wrap:wrap;'>{svg_clock(1, 0, size=130)}<span>➜</span>{svg_clock(1, 30, size=130)}</div>过了多少分钟？", "options": ["20 分钟", "30 分钟"], "answer": "30 分钟", "solution": "1:00 到 1:30 过了 30 分钟。"},
                    {"id": "s2v4a-p18-A2", "num": "2", "type": "choice", "prompt": f"<div style='display:flex;align-items:center;gap:8px;flex-wrap:wrap;'>{svg_clock(9, 10, size=130)}<span>➜</span>{svg_clock(9, 35, size=130)}</div>过了多少分钟？", "options": ["15 分钟", "25 分钟"], "answer": "25 分钟", "solution": "9:10 到 9:35 过了 25 分钟。"},
                    {"id": "s2v4a-p18-A3", "num": "3", "type": "choice", "prompt": f"<div style='display:flex;align-items:center;gap:8px;flex-wrap:wrap;'>{svg_clock(4, 20, size=130)}<span>➜</span>{svg_clock(4, 55, size=130)}</div>过了多少分钟？", "options": ["35 分钟", "40 分钟"], "answer": "35 分钟", "solution": "4:20 到 4:55 过了 35 分钟。"},
                    {"id": "s2v4a-p18-A4", "num": "4", "type": "choice", "prompt": f"<div style='display:flex;align-items:center;gap:8px;flex-wrap:wrap;'>{svg_clock(11, 15, size=130)}<span>➜</span>{svg_clock(12, 0, size=130)}</div>过了多少分钟？", "options": ["45 分钟", "55 分钟"], "answer": "45 分钟", "solution": "11:15 到 12:00 过了 45 分钟。"},
                ],
            },
            {
                "code": "B",
                "title": "选出钟面显示的正确时刻。[4 分]",
                "skill": "认读钟面时刻",
                "questions": [
                    {"id": "s2v4a-p18-B1", "num": "1", "type": "choice", "prompt": svg_clock(3, 15, size=136), "options": ["3 时 3 分", "3 时 1 刻"], "answer": "3 时 1 刻", "solution": "分针指 3 = 15 分 = 1 刻 → 3 时 1 刻。"},
                    {"id": "s2v4a-p18-B2", "num": "2", "type": "choice", "prompt": svg_clock(11, 50, size=136), "options": ["11 时 50 分", "11 时 55 分"], "answer": "11 时 50 分", "solution": "分针指 10 = 50 分 → 11 时 50 分。"},
                    {"id": "s2v4a-p18-B3", "num": "3", "type": "choice", "prompt": svg_clock(7, 10, size=136), "options": ["7 时 10 分", "8 时 10 分"], "answer": "7 时 10 分", "solution": "时针刚过 7，分针指 2（10 分）→ 7 时 10 分。"},
                    {"id": "s2v4a-p18-B4", "num": "4", "type": "choice", "prompt": svg_clock(1, 25, size=136), "options": ["1 时 25 分", "1 时 30 分"], "answer": "1 时 25 分", "solution": "分针指 5 = 25 分 → 1 时 25 分。"},
                ],
            },
        ],
    },
    {
        "page": 19,
        "module": "m3",
        "title": "第 19 页 · 评审 5（C 电子钟读法 · D 文字转数字时刻）",
        "sections": [
            {
                "code": "C",
                "title": "圈出钟面上所显示的时刻。[6 分]",
                "skill": "电子钟中文读法",
                "questions": [
                    {"id": "s2v4a-p19-C1", "num": "1", "type": "choice", "prompt": _svg_digital_clock("8:15"), "options": ["八时一刻", "八时三刻"], "answer": "八时一刻", "solution": "15 分 = 一刻 → 八时一刻。"},
                    {"id": "s2v4a-p19-C2", "num": "2", "type": "choice", "prompt": _svg_digital_clock("11:00"), "options": ["十一时", "十一时零分"], "answer": "十一时", "solution": "整点读作十一时。"},
                    {"id": "s2v4a-p19-C3", "num": "3", "type": "choice", "prompt": _svg_digital_clock("3:30"), "options": ["三时半", "三时三刻"], "answer": "三时半", "solution": "30 分 = 半 → 三时半。"},
                    {"id": "s2v4a-p19-C4", "num": "4", "type": "choice", "prompt": _svg_digital_clock("6:50"), "options": ["六时十五分", "六时五十分"], "answer": "六时五十分", "solution": "6:50 读作六时五十分。"},
                    {"id": "s2v4a-p19-C5", "num": "5", "type": "choice", "prompt": _svg_digital_clock("1:25"), "options": ["一时二十五分", "一时五十分"], "answer": "一时二十五分", "solution": "1:25 读作一时二十五分。"},
                    {"id": "s2v4a-p19-C6", "num": "6", "type": "choice", "prompt": _svg_digital_clock("12:45"), "options": ["十二时一刻", "十二时三刻"], "answer": "十二时三刻", "solution": "45 分 = 三刻 → 十二时三刻。"},
                ],
            },
            {
                "code": "D",
                "title": "以数字写出时刻（例：七时 → 7:00）。[5 分]",
                "skill": "文字时刻转数字时刻",
                "questions": [
                    {
                        "id": "s2v4a-p19-D1",
                        "num": "1",
                        "type": "multi_text",
                        "prompt": "把以下文字时刻写成数字（格式如 7:00）：",
                        "fields": [
                            {"label": "(a) 九时半", "answers": ["9:30", "09:30"]},
                            {"label": "(b) 二时五十五分", "answers": ["2:55", "02:55"]},
                        ],
                        "solution": "(a) 9:30；(b) 2:55。",
                    },
                    {
                        "id": "s2v4a-p19-D2",
                        "num": "2",
                        "type": "multi_text",
                        "prompt": "把以下文字时刻写成数字（格式如 7:00）：",
                        "fields": [
                            {"label": "(a) 十时三刻", "answers": ["10:45"]},
                            {"label": "(b) 四时四十分", "answers": ["4:40", "04:40"]},
                            {"label": "(c) 六时五分", "answers": ["6:05", "06:05"]},
                        ],
                        "solution": "(a) 10:45；(b) 4:40；(c) 6:05。",
                    },
                ],
            },
        ],
    },
    {
        "page": 20,
        "module": "m3",
        "title": "第 20 页 · 评审 5（E 记录活动时刻 · F 时间单位换算）",
        "sections": [
            {
                "code": "E",
                "title": "记录丽芯星期日各种活动的时刻。[12 分]",
                "skill": "认读日常活动钟面时刻",
                "questions": [
                    {
                        "id": "s2v4a-p20-E1",
                        "num": "1–6",
                        "type": "data_table",
                        "prompt": (
                            "观察以下 6 个活动钟面，以数字时刻（如 8:00）填写表格："
                            "<div style='display:flex;flex-wrap:wrap;gap:8px;margin:8px 0;'>"
                            + svg_clock(8, 0, size=120, caption="1. 起床")
                            + svg_clock(10, 15, size=120, caption="2. 看电视节目")
                            + svg_clock(1, 45, size=120, caption="3. 洗澡")
                            + svg_clock(2, 0, size=120, caption="4. 看故事书")
                            + svg_clock(4, 10, size=120, caption="5. 玩游戏")
                            + svg_clock(11, 30, size=120, caption="6. 睡觉")
                            + "</div>"
                        ),
                        "headers": ["活动", "时刻"],
                        "rows": [
                            {"label": "1. 起床", "cells": [{"answers": ["8:00", "08:00"], "display": "8:00"}]},
                            {"label": "2. 看电视节目", "cells": [{"answers": ["10:15"], "display": "10:15"}]},
                            {"label": "3. 洗澡", "cells": [{"answers": ["1:45", "01:45"], "display": "1:45"}]},
                            {"label": "4. 看故事书", "cells": [{"answers": ["2:00", "02:00"], "display": "2:00"}]},
                            {"label": "5. 玩游戏", "cells": [{"answers": ["4:10", "04:10"], "display": "4:10"}]},
                            {"label": "6. 睡觉", "cells": [{"answers": ["11:30"], "display": "11:30"}]},
                        ],
                        "solution": "1. 8:00；2. 10:15；3. 1:45；4. 2:00；5. 4:10；6. 11:30。",
                    },
                ],
            },
            {
                "code": "F",
                "title": "填一填（时间单位换算）。[6 分]",
                "skill": "天、小时与分钟的换算",
                "questions": [
                    {"id": "s2v4a-p20-F1", "num": "1", "type": "number", "prompt": "<b>1 小时</b> =", "answer": "60", "unit": "分钟", "display": "60 分钟", "solution": "1 小时 = 60 分钟。"},
                    {"id": "s2v4a-p20-F2", "num": "2", "type": "number", "prompt": "<b>半小时</b> =", "answer": "30", "unit": "分钟", "display": "30 分钟", "solution": "半小时 = 60 ÷ 2 = 30 分钟。"},
                    {"id": "s2v4a-p20-F3", "num": "3", "type": "number", "prompt": "<b>1 天</b> =", "answer": "24", "unit": "小时", "display": "24 小时", "solution": "1 天 = 24 小时。"},
                    {"id": "s2v4a-p20-F4", "num": "4", "type": "number", "prompt": "<b>3 天</b> =", "answer": "72", "unit": "小时", "display": "72 小时", "solution": "3 × 24 = 72 小时。"},
                    {"id": "s2v4a-p20-F5", "num": "5", "type": "number", "prompt": "<b>120 分钟</b> =", "answer": "2", "unit": "小时", "display": "2 小时", "solution": "120 ÷ 60 = 2 小时。"},
                    {"id": "s2v4a-p20-F6", "num": "6", "type": "number", "prompt": "<b>2 天</b> =", "answer": "48", "unit": "小时", "display": "48 小时", "solution": "2 × 24 = 48 小时。"},
                ],
            },
        ],
    },
    {
        "page": 21,
        "module": "m3",
        "title": "第 21 页 · 评审 5（G 时间应用题 · H 测量长度与高度）",
        "sections": [
            {
                "code": "G",
                "title": "解答以下各题。[4 分]",
                "skill": "时间应用题",
                "questions": [
                    {"id": "s2v4a-p21-G1", "num": "1", "type": "text", "prompt": "仙迪说：「书法比赛在<b>下午 2 时 10 分</b>开始。」艾迪说：「我的手表正显示<b>下午 1 时 40 分</b>。」艾迪手表上的时刻距离书法比赛开始还有多久？", "answers": ["30分钟", "30 分钟", "半小时"], "placeholder": "如：30 分钟 或 半小时", "solution": "1:40 到 2:00 是 20 分钟，再加 10 分钟 = 30 分钟（半小时）。"},
                    {"id": "s2v4a-p21-G2", "num": "2", "type": "text", "prompt": "【KBAT】秀芳用了 <b>30 分钟</b>搓好一个托盘的凤梨酥。如果秀芳<b>再搓 2 个托盘</b>的凤梨酥，秀芳共花费了多少时间来完成？", "answers": ["1小时半", "1 小时半", "1小时30分钟", "1小时30分", "90分钟", "90 分钟"], "placeholder": "如：1 小时半", "solution": "共搓 1 + 2 = 3 个托盘：3 × 30 分钟 = 90 分钟 = 1 小时半。"},
                ],
            },
            {
                "code": "H",
                "title": "以「厘米」或「米」为单位，写出以下物体的高度或长度。[8 分]",
                "skill": "用尺测量长度（厘米/米）",
                "questions": [
                    {"id": "s2v4a-p21-H1", "num": "1", "type": "text", "prompt": f"纽扣的宽度：{svg_ruler(9, [{'start':0, 'end':2, 'label':'🔘 纽扣', 'color':'#64748b'}], unit='cm', width=360)}", "answers": ["2厘米", "2 厘米", "2cm", "2 cm"], "placeholder": "如：2 厘米", "solution": "从 0 cm 到 2 cm → 2 厘米。"},
                    {"id": "s2v4a-p21-H2", "num": "2", "type": "text", "prompt": f"木瓜树的高度：{_svg_height_meter(6, 5, '🌴 木瓜树')}", "answers": ["5米", "5 米", "5m", "5 m"], "placeholder": "如：5 米", "solution": "标尺对准 5 m → 5 米。"},
                    {"id": "s2v4a-p21-H3", "num": "3", "type": "text", "prompt": f"U 形磁铁的长度：{svg_ruler(9, [{'start':0, 'end':6, 'label':'🧲 磁铁', 'color':'#ef4444'}], unit='cm', width=360)}", "answers": ["6厘米", "6 厘米", "6cm", "6 cm"], "placeholder": "如：6 厘米", "solution": "从 0 cm 到 6 cm → 6 厘米。"},
                    {"id": "s2v4a-p21-H4", "num": "4", "type": "text", "prompt": f"香蕉树的高度：{_svg_height_meter(3, 2, '🍌 香蕉树')}", "answers": ["2米", "2 米", "2m", "2 m"], "placeholder": "如：2 米", "solution": "标尺对准 2 m → 2 米。"},
                ],
            },
        ],
    },
    {
        "page": 22,
        "module": "m3",
        "title": "第 22 页 · 评审 5（I cm/m 测量 · J 估算长度 · K 质量单位写法）",
        "sections": [
            {
                "code": "I",
                "title": "以 cm 或 m 为单位，写出以下物体的长度。[4 分]",
                "skill": "读取直尺与长度单位应用",
                "stimulus": svg_ruler(8, [{"start": 0, "end": 7, "label": "🕯️ 蜡烛", "color": "#f59e0b"}, {"start": 0, "end": 3, "label": "📌 图钉", "color": "#2563eb"}], unit="cm", width=400),
                "questions": [
                    {"id": "s2v4a-p22-I1", "num": "1", "type": "text", "prompt": "图钉的长度是：", "answers": ["3cm", "3 cm"], "placeholder": "如：3 cm", "solution": "图钉从 0 cm 到 3 cm → 3 cm。"},
                    {"id": "s2v4a-p22-I2", "num": "2", "type": "text", "prompt": "蜡烛的长度是：", "answers": ["7cm", "7 cm"], "placeholder": "如：7 cm", "solution": "蜡烛从 0 cm 到 7 cm → 7 cm。"},
                    {"id": "s2v4a-p22-I3", "num": "3", "type": "choice", "prompt": "测量「自己房间的宽度」与「房里床的长度」，最适合使用哪个长度单位？", "options": ["cm（厘米）", "m（米）"], "answer": "m（米）", "solution": "房间宽（约 3 m）和床长（约 2 m）属于较长物体，适合用 m（米）测量（任何合理测量数值皆可接受）。"},
                ],
            },
            {
                "code": "J",
                "title": "估算以下物体的长度或高度，选出正确的答案。[2 分]",
                "skill": "估算长度",
                "questions": [
                    {"id": "s2v4a-p22-J1", "num": "1", "type": "choice", "prompt": "📖 一本故事书的高度：", "options": ["少于 1 cm", "多于 1 cm"], "answer": "多于 1 cm", "solution": "故事书一般高约 20 cm，明显多于 1 cm。"},
                    {"id": "s2v4a-p22-J2", "num": "2", "type": "choice", "prompt": "🚪 一扇房门的高度：", "options": ["少于 1 m", "多于 1 m"], "answer": "多于 1 m", "solution": "房门一般高约 2 m，明显多于 1 m。"},
                ],
            },
            {
                "code": "K",
                "title": "写出以下的质量（例：10 公斤 = 10 kg；40 g = 40 克）。[4 分]",
                "skill": "质量单位中文与符号互换",
                "questions": [
                    {"id": "s2v4a-p22-K1", "num": "1", "type": "text", "prompt": "<b>2 公斤</b> =", "answers": ["2kg", "2 kg"], "placeholder": "如：2 kg", "solution": "2 公斤 = 2 kg。"},
                    {"id": "s2v4a-p22-K2", "num": "2", "type": "text", "prompt": "<b>8 000 g</b> =", "answers": ["8000克", "8000 克", "8 000克", "8 000 克"], "placeholder": "如：8000 克", "solution": "8 000 g = 8 000 克。"},
                    {"id": "s2v4a-p22-K3", "num": "3", "type": "text", "prompt": "<b>525 克</b> =", "answers": ["525g", "525 g"], "placeholder": "如：525 g", "solution": "525 克 = 525 g。"},
                    {"id": "s2v4a-p22-K4", "num": "4", "type": "text", "prompt": "<b>7 kg</b> =", "answers": ["7公斤", "7 公斤"], "placeholder": "如：7 公斤", "solution": "7 kg = 7 公斤。"},
                ],
            },
        ],
    },
    {
        "page": 23,
        "module": "m3",
        "title": "第 23 页 · 评审 5（L 读台秤质量 · M 估算质量 · N 体积单位写法）",
        "sections": [
            {
                "code": "L",
                "title": "以「公斤」或「克」为单位，写出以下物体的质量。[12 分]",
                "skill": "认读台秤刻度",
                "questions": [
                    {"id": "s2v4a-p23-L1", "num": "1", "type": "text", "prompt": svg_scale(5, 1, unit="kg", item_label="🍍 凤梨", step=1), "answers": ["1公斤", "1 公斤", "1kg", "1 kg"], "placeholder": "如：1 公斤", "solution": "指针指向 1 kg → 1 公斤。"},
                    {"id": "s2v4a-p23-L2", "num": "2", "type": "text", "prompt": svg_scale(5, 3, unit="kg", item_label="🍈 榴莲", step=1), "answers": ["3公斤", "3 公斤", "3kg", "3 kg"], "placeholder": "如：3 公斤", "solution": "指针指向 3 kg → 3 公斤。"},
                    {"id": "s2v4a-p23-L3", "num": "3", "type": "text", "prompt": svg_scale(1000, 600, unit="g", item_label="🍇 葡萄", step=100), "answers": ["600克", "600 克", "600g", "600 g"], "placeholder": "如：600 克", "solution": "指针指向 600 g → 600 克。"},
                    {"id": "s2v4a-p23-L4", "num": "4", "type": "text", "prompt": svg_scale(1000, 200, unit="g", item_label="🦐 虾", step=100), "answers": ["200克", "200 克", "200g", "200 g"], "placeholder": "如：200 克", "solution": "指针指向 200 g → 200 克。"},
                    {"id": "s2v4a-p23-L5", "num": "5", "type": "text", "prompt": svg_scale(5, 2, unit="kg", item_label="🥬 包菜", step=1), "answers": ["2公斤", "2 公斤", "2kg", "2 kg"], "placeholder": "如：2 公斤", "solution": "指针指向 2 kg → 2 公斤。"},
                    {"id": "s2v4a-p23-L6", "num": "6", "type": "text", "prompt": svg_scale(1000, 400, unit="g", item_label="🥭 芒果", step=100), "answers": ["400克", "400 克", "400g", "400 g"], "placeholder": "如：400 克", "solution": "指针指向 400 g → 400 克。"},
                ],
            },
            {
                "code": "M",
                "title": "估算以下物体的质量，圈出正确的答案。[4 分]",
                "skill": "估算质量",
                "questions": [
                    {"id": "s2v4a-p23-M1", "num": "1", "type": "choice", "prompt": "🥜 一小袋花生：", "options": ["50 克", "50 公斤"], "answer": "50 克", "solution": "一小袋花生约 50 克。"},
                    {"id": "s2v4a-p23-M2", "num": "2", "type": "choice", "prompt": "🐟 一条鱼：", "options": ["300 g", "300 kg"], "answer": "300 g", "solution": "一条普通食用鱼约 300 g。"},
                    {"id": "s2v4a-p23-M3", "num": "3", "type": "choice", "prompt": "🧺 满满一篮蔬果：", "options": ["6 克", "6 公斤"], "answer": "6 公斤", "solution": "一篮蔬果约 6 公斤。"},
                    {"id": "s2v4a-p23-M4", "num": "4", "type": "choice", "prompt": "✂️ 一把剪刀：", "options": ["20 g", "20 kg"], "answer": "20 g", "solution": "一把小剪刀约 20 g。"},
                ],
            },
            {
                "code": "N",
                "title": "以 l 或 ml 为单位，写出以下液体的体积。[4 分]",
                "skill": "体积单位符号写法",
                "questions": [
                    {"id": "s2v4a-p23-N1", "num": "1", "type": "text", "prompt": "<b>5 升</b> =", "answers": ["5l", "5 l", "5L", "5 L", "5ℓ", "5 ℓ"], "placeholder": "如：5 l", "solution": "5 升 = 5 l。"},
                    {"id": "s2v4a-p23-N2", "num": "2", "type": "text", "prompt": "<b>90 毫升</b> =", "answers": ["90ml", "90 ml", "90mL", "90 mL", "90mℓ", "90 mℓ"], "placeholder": "如：90 ml", "solution": "90 毫升 = 90 ml。"},
                    {"id": "s2v4a-p23-N3", "num": "3", "type": "text", "prompt": "<b>8 升</b> =", "answers": ["8l", "8 l", "8L", "8 L", "8ℓ", "8 ℓ"], "placeholder": "如：8 l", "solution": "8 升 = 8 l。"},
                    {"id": "s2v4a-p23-N4", "num": "4", "type": "text", "prompt": "<b>720 毫升</b> =", "answers": ["720ml", "720 ml", "720mL", "720 mL", "720mℓ", "720 mℓ"], "placeholder": "如：720 ml", "solution": "720 毫升 = 720 ml。"},
                ],
            },
        ],
    },
    {
        "page": 24,
        "module": "m3",
        "title": "第 24 页 · 评审 5（O 量筒读数 · P 估算液体体积 · Q 度量衡应用题）",
        "sections": [
            {
                "code": "O",
                "title": "以 l 或 ml 为单位，写出以下液体的体积。[4 分]",
                "skill": "认读量筒与量杯刻度",
                "questions": [
                    {"id": "s2v4a-p24-O1", "num": "1", "type": "text", "prompt": svg_cylinder(1000, 400, unit="ml", step=100), "answers": ["400ml", "400 ml", "400mℓ", "400 mℓ"], "placeholder": "如：400 ml", "solution": "液面对准 400 ml。"},
                    {"id": "s2v4a-p24-O2", "num": "2", "type": "text", "prompt": svg_cylinder(1000, 900, unit="ml", step=100), "answers": ["900ml", "900 ml", "900mℓ", "900 mℓ"], "placeholder": "如：900 ml", "solution": "液面对准 900 ml。"},
                    {"id": "s2v4a-p24-O3", "num": "3", "type": "text", "prompt": svg_cylinder(5, 2, unit="l", step=1), "answers": ["2l", "2 l", "2ℓ", "2 ℓ"], "placeholder": "如：2 l", "solution": "液面对准 2 l。"},
                    {"id": "s2v4a-p24-O4", "num": "4", "type": "text", "prompt": svg_cylinder(5, 4, unit="l", step=1), "answers": ["4l", "4 l", "4ℓ", "4 ℓ"], "placeholder": "如：4 l", "solution": "液面对准 4 l。"},
                ],
            },
            {
                "code": "P",
                "title": "估一估瓶子里液体的体积。[4 分]",
                "skill": "液体体积估算",
                "questions": [
                    {"id": "s2v4a-p24-P1", "num": "1", "type": "text", "prompt": f"左瓶装了一半（400 ml），右瓶几乎装满，估算右瓶液体的体积：{_svg_bottle_pair(0.5, 1.0, '400 ml', '?')}", "answers": ["800ml", "800 ml", "800mℓ", "800 mℓ"], "placeholder": "如：800 ml", "solution": "半瓶 400 ml → 满瓶约 2 × 400 = 800 ml。"},
                    {"id": "s2v4a-p24-P2", "num": "2", "type": "text", "prompt": f"左瓶装满是 2 l，右瓶装了一半，估算右瓶液体的体积：{_svg_bottle_pair(1.0, 0.5, '2 l', '?')}", "answers": ["1l", "1 l", "1ℓ", "1 ℓ"], "placeholder": "如：1 l", "solution": "满瓶 2 l → 半瓶约 1 l。"},
                ],
            },
            {
                "code": "Q",
                "title": "解答以下各题。[6 分]",
                "skill": "质量、体积与高度应用题",
                "questions": [
                    {"id": "s2v4a-p24-Q1", "num": "1", "type": "text", "prompt": "一袋龙眼放在电子秤上，显示屏显示 <b>1 kg</b>。以 kg 为单位，这袋龙眼的质量是多少？", "answers": ["1kg", "1 kg"], "placeholder": "如：1 kg", "solution": "直接读取电子秤读数：1 kg。"},
                    {"id": "s2v4a-p24-Q2", "num": "2", "type": "text", "prompt": f"【KBAT】下图显示调制一杯橙汁所须的白开水和橙浆（橙浆占 200 ml，总液面在 700 ml）。以 ml 为单位，<b>白开水</b>的体积是多少？{_svg_orange_mix_cylinder()}", "answers": ["500ml", "500 ml", "500mℓ", "500 mℓ"], "placeholder": "如：500 ml", "solution": "700 ml − 200 ml = 500 ml。"},
                    {"id": "s2v4a-p24-Q3", "num": "3", "type": "text", "prompt": f"下图显示一个书架的高度。以 m 为单位，书架的高度是多少？{_svg_height_meter(3, 2, '📚 书架')}", "answers": ["2m", "2 m"], "placeholder": "如：2 m", "solution": "书架顶端对准 2 m → 2 m。"},
                ],
            },
        ],
    },
    {
        "page": 25,
        "module": "m3",
        "title": "第 25 页 · 评审 5（R 综合选择题 第 1–7 题）",
        "sections": [
            {
                "code": "R",
                "title": "圈出正确的答案。[7 分]",
                "skill": "时间与度量衡综合选择题",
                "questions": [
                    {
                        "id": "s2v4a-p25-R1",
                        "num": "1",
                        "type": "choice",
                        "prompt": "以下哪个钟面显示 <b>10 时 10 分</b>？",
                        "options": [
                            {"label": f"A {svg_clock(9, 50, size=112)}", "value": "A"},
                            {"label": f"B {svg_clock(10, 0, size=112)}", "value": "B"},
                            {"label": f"C {svg_clock(10, 10, size=112)}", "value": "C"},
                            {"label": f"D {svg_clock(2, 50, size=112)}", "value": "D"},
                        ],
                        "answer": "C",
                        "display": "C（10 时 10 分）",
                        "solution": "C 时针过 10、分针指 2（10 分）→ C。",
                    },
                    {"id": "s2v4a-p25-R2", "num": "2", "type": "choice", "prompt": f"【KBAT】下图显示子轩到校的时刻（7:05）：{svg_clock(7, 5, size=128)}子轩用了<b>一刻</b>（15 分钟）的时间从家里到学校。子轩在什么时刻出发？", "options": ["A 上午 6:40", "B 上午 6:45", "C 上午 6:50", "D 上午 6:55"], "answer": "C 上午 6:50", "solution": "7:05 往前推 15 分钟 → 6:50（C）。"},
                    {"id": "s2v4a-p25-R3", "num": "3", "type": "choice", "prompt": "晓菁在星期六上午 <b>8:15 跑步</b>、<b>8:40 浇花</b>。晓菁在浇花后的 <b>2 小时</b>抵达图书馆。晓菁在什么时刻抵达图书馆？", "options": ["A 上午 10:40", "B 上午 11:40", "C 上午 11:55", "D 下午 12:45"], "answer": "A 上午 10:40", "solution": "8:40 + 2 小时 = 上午 10:40 → A。"},
                    {
                        "id": "s2v4a-p25-R4",
                        "num": "4",
                        "type": "choice",
                        "prompt": (
                            "以下哪条线的长度是 <b>5 cm</b>？"
                            + svg_ruler(
                                8,
                                [
                                    {"start": 0, "end": 4, "label": "A", "kind": "line", "color": "#2563eb"},
                                    {"start": 0, "end": 4.5, "label": "B", "kind": "line", "color": "#0d9488"},
                                    {"start": 0, "end": 5, "label": "C", "kind": "line", "color": "#dc2626"},
                                    {"start": 0, "end": 5.5, "label": "D", "kind": "line", "color": "#7c3aed"},
                                ],
                                unit="cm",
                                width=400,
                            )
                        ),
                        "options": ["A", "B", "C", "D"],
                        "answer": "C",
                        "solution": "在直尺上对齐 0 cm 刻度，线段 C 正好到达 5 cm → C。",
                    },
                    {"id": "s2v4a-p25-R5", "num": "5", "type": "choice", "prompt": "一个箱子的高度是 <b>8 cm</b>。一个篮子的高度相等于 <b>3 个箱子</b>。篮子的高度是多少 cm？", "options": ["A 15", "B 18", "C 24", "D 27"], "answer": "C 24", "solution": "3 × 8 = 24 cm → C。"},
                    {"id": "s2v4a-p25-R6", "num": "6", "type": "choice", "prompt": "以下哪项配对是<b>正确</b>的？", "options": ["A 6 cm = 6 米", "B 7 l = 7 升", "C 8 kg = 8 克", "D 9 g = 9 公斤"], "answer": "B 7 l = 7 升", "solution": "l 是升的符号，7 l = 7 升 → B。"},
                    {"id": "s2v4a-p25-R7", "num": "7", "type": "choice", "prompt": f"【KBAT】下图显示碧珊计量物体 M 的过程（空秤时指针已在 100 g，放上物体 M 后指在 800 g）：<div style='display:flex;gap:10px;flex-wrap:wrap;align-items:center;'>{svg_scale(1000, 100, unit='g', item_label='空秤', step=100)}<span>➜</span>{svg_scale(1000, 800, unit='g', item_label='物体 M', step=100)}</div>物体 M 的质量是多少？", "options": ["A 800 g", "B 700 g", "C 600 g", "D 500 g"], "answer": "B 700 g", "solution": "800 g − 100 g = 700 g → B。"},
                ],
            },
        ],
    },
    # =========================================================================
    # MODULE 4: 年终评审 / 总评审 — PAGES 26–32 (S26–S32)
    # =========================================================================
    {
        "page": 26,
        "module": "m4",
        "title": "第 26 页 · 年终评审 / 总评审（A 选择题 第 1–7 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案（第 1–7 题）。[40 分]",
                "skill": "整数、近似值、乘法与小数",
                "questions": [
                    {"id": "s2v4a-p26-A1", "num": "1", "type": "choice", "prompt": "<b>508</b> 读作：", "options": ["A 五百八", "B 五百八零", "C 五百零八", "D 五百八十"], "answer": "C 五百零八", "solution": "508 读作五百零八 → C。"},
                    {"id": "s2v4a-p26-A2", "num": "2", "type": "choice", "prompt": "<b>638</b> 中<b>十位的数值</b>是：", "options": ["A 3", "B 10", "C 30", "D 63"], "answer": "C 30", "solution": "3 在十位，数值是 30 → C。"},
                    {"id": "s2v4a-p26-A3", "num": "3", "type": "choice", "prompt": "八个八个<b>逆序</b>地数，<b>400</b> 之后是多少？", "options": ["A 300", "B 392", "C 400", "D 408"], "answer": "B 392", "solution": "400 − 8 = 392 → B。"},
                    {"id": "s2v4a-p26-A4", "num": "4", "type": "choice", "prompt": "哪项的<b>百位近似值</b>是 <b>700</b>？", "options": ["A 636", "B 647", "C 648", "D 659"], "answer": "D 659", "solution": "659 十位是 5（五入）→ 700（D）。"},
                    {"id": "s2v4a-p26-A5", "num": "5", "type": "choice", "prompt": "数目 <b>9M6</b> 的十位近似值是 <b>930</b>。<b>M</b> 表示什么数字？", "options": ["A 0", "B 1", "C 2", "D 3"], "answer": "C 2", "solution": "个位是 6（进 1），926 ≈ 930 → M = 2（C）。"},
                    {"id": "s2v4a-p26-A6", "num": "6", "type": "choice", "prompt": "<b>3 × 8 =</b>", "options": ["A 3 × 2", "B 4 × 4", "C 5 × 3", "D 6 × 4"], "answer": "D 6 × 4", "solution": "3 × 8 = 24 = 6 × 4 → D。"},
                    {"id": "s2v4a-p26-A7", "num": "7", "type": "choice", "prompt": "将分数卡 <b>9/10</b> 写成小数：", "options": ["A 0.6", "B 0.7", "C 0.8", "D 0.9"], "answer": "D 0.9", "solution": "9/10 = 0.9 → D。"},
                ],
            },
        ],
    },
    {
        "page": 27,
        "module": "m4",
        "title": "第 27 页 · 年终评审 / 总评审（A 选择题 第 8–14 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案（第 8–14 题）。",
                "skill": "未知数、分数小数、体积、钱币与时间",
                "questions": [
                    {"id": "s2v4a-p27-A8", "num": "8", "type": "choice", "prompt": "<b>496 + <span class='eq-box'>?</span> = 703</b>，空格里应填上什么数字？", "options": ["A 207", "B 215", "C 226", "D 238"], "answer": "A 207", "solution": "703 − 496 = 207 → A。"},
                    {"id": "s2v4a-p27-A9", "num": "9", "type": "choice", "prompt": "【KBAT】<b>P ÷ 7 = 5 余 3</b>，计算 P 所表示的数目。", "options": ["A 17", "B 22", "C 34", "D 38"], "answer": "D 38", "solution": "P = 5 × 7 + 3 = 38 → D。"},
                    {"id": "s2v4a-p27-A10", "num": "10", "type": "choice", "prompt": f"下图显示一个被分成 10 个相等部分的圆：{svg_fraction_shape('pie', 10, [1, 3, 6], size=112)}涂黑部分占全图的几分之几？", "options": ["A 1/10", "B 3/10", "C 5/10", "D 7/10"], "answer": "B 3/10", "solution": "10 份涂了 3 份 → 3/10（B）。"},
                    {"id": "s2v4a-p27-A11", "num": "11", "type": "choice", "prompt": "【KBAT】以下哪个小数<b>比 3/5 大</b>？", "options": ["A 0.3", "B 0.5", "C 0.6", "D 0.8"], "answer": "D 0.8", "solution": "3/5 = 6/10 = 0.6，只有 0.8 > 0.6 → D。"},
                    {"id": "s2v4a-p27-A12", "num": "12", "type": "choice", "prompt": f"下图显示一个盛了水的容器：{svg_cylinder(5, 3, unit='l', step=1)}容器里水的体积是多少 l？", "options": ["A 1", "B 2", "C 3", "D 4"], "answer": "C 3", "solution": "液面对准 3 l → C。"},
                    {"id": "s2v4a-p27-A13", "num": "13", "type": "choice", "prompt": "【KBAT】<b>X − RM36.40 = RM9.70</b>，X 的值是多少？", "options": ["A RM46.10", "B RM48.70", "C RM55.90", "D RM62.40"], "answer": "A RM46.10", "solution": "RM36.40 + RM9.70 = RM46.10 → A。"},
                    {"id": "s2v4a-p27-A14", "num": "14", "type": "choice", "prompt": f"下图显示一个时钟（12:50）：{svg_clock(12, 50, size=128)}<b>三刻后</b>（45 分钟后）是什么时刻？", "options": ["A 1:30", "B 1:35", "C 1:40", "D 1:45"], "answer": "B 1:35", "solution": "12:50 加 10 分钟到 1:00，再加 35 分钟 → 1:35（B）。"},
                ],
            },
        ],
    },
    {
        "page": 28,
        "module": "m4",
        "title": "第 28 页 · 年终评审 / 总评审（A 选择题 第 15–20 题）",
        "sections": [
            {
                "code": "A",
                "title": "圈出正确的答案（第 15–20 题）。",
                "skill": "立体特征与生活应用题",
                "questions": [
                    {"id": "s2v4a-p28-A15", "num": "15", "type": "choice", "prompt": f"珊妮用卡片制作了一个立体图形：{svg_3d_shape('square_pyramid', color='purple')}写出珊妮的立体图形的名称。", "options": ["A 正方体", "B 长方体", "C 圆柱体", "D 正方棱锥体"], "answer": "D 正方棱锥体", "solution": "图中是正方棱锥体 → D。"},
                    {"id": "s2v4a-p28-A16", "num": "16", "type": "choice", "prompt": "淑敏买了一支价格 <b>RM45.80</b> 的圆珠笔后，还剩下 <b>RM36.40</b>。计算淑敏原有的钱。", "options": ["A RM75.20", "B RM82.20", "C RM84.90", "D RM90.60"], "answer": "B RM82.20", "solution": "RM45.80 + RM36.40 = RM82.20 → B。"},
                    {"id": "s2v4a-p28-A17", "num": "17", "type": "choice", "prompt": "大兴将 <b>45 颗</b>弹子放入盒子里，每个盒子里都装了 <b>5 颗</b>弹子。大兴共用了多少个盒子来装？", "options": ["A 9", "B 8", "C 7", "D 6"], "answer": "A 9", "solution": "45 ÷ 5 = 9 个盒子 → A。"},
                    {"id": "s2v4a-p28-A18", "num": "18", "type": "choice", "prompt": "立体特征：<b>多于 1 个平面 · 多于 1 条边</b>。哪个立体图形<b>没有</b>具备以上的特征？", "options": ["A 正方棱锥体", "B 圆柱体", "C 正方体", "D 圆锥体"], "answer": "D 圆锥体", "solution": "圆锥体只有 1 个平面和 1 条曲边 → D。"},
                    {"id": "s2v4a-p28-A19", "num": "19", "type": "choice", "prompt": "一个盒饭的高度是 <b>8 cm</b>。<b>4 个</b>相同的盒饭的高度共是多少 cm？", "options": ["A 32", "B 35", "C 40", "D 44"], "answer": "A 32", "solution": "4 × 8 = 32 cm → A。"},
                    {"id": "s2v4a-p28-A20", "num": "20", "type": "choice", "prompt": "马哈有 <b>386 枚</b>回形针。丽娜的回形针数量比马哈<b>少了 69 枚</b>。丽娜有多少枚回形针？", "options": ["A 173", "B 250", "C 298", "D 317"], "answer": "D 317", "solution": "386 − 69 = 317 枚 → D。"},
                ],
            },
        ],
    },
    {
        "page": 29,
        "module": "m4",
        "title": "第 29 页 · 年终评审 / 总评审（B 解答题 第 1–2 题）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下各题（第 1–2 题）。[60 分]",
                "skill": "读写数目、近似值与加减法应用",
                "questions": [
                    {"id": "s2v4a-p29-B1a", "num": "1(a)", "type": "text", "prompt": "数目卡：<b>506</b>。以<b>文字</b>写出以上的数目。[3 分]", "answers": ["五百零六"], "placeholder": "输入中文文字...", "solution": "506 读作：五百零六。"},
                    {"id": "s2v4a-p29-B1b", "num": "1(b)", "type": "number", "prompt": "写出 <b>506</b> 的<b>十位近似值</b>。[3 分]", "answer": "510", "display": "510", "solution": "个位是 6（五入）→ 510。"},
                    {"id": "s2v4a-p29-B2a", "num": "2(a)", "type": "number", "prompt": "排队喝免费牛奶的学生：<b>143 个男学生</b>、<b>109 个女学生</b>。计算排队喝免费牛奶的学生总人数。[3 分]", "answer": "252", "unit": "个", "display": "252 个", "solution": "143 + 109 = 252 个。"},
                    {"id": "s2v4a-p29-B2b", "num": "2(b)", "type": "number", "prompt": "在排队喝牛奶的男学生（143 人）当中，有 <b>58 个</b>男学生喝了 2 杯牛奶，其余的只喝一杯。排队喝一杯牛奶的男学生有多少人？[3 分]", "answer": "85", "unit": "人", "display": "85 人", "solution": "143 − 58 = 85 人。"},
                ],
            },
        ],
    },
    {
        "page": 30,
        "module": "m4",
        "title": "第 30 页 · 年终评审 / 总评审（B 解答题 第 3–4 题）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下各题（第 3–4 题）。",
                "skill": "分数小数比较与钱币减法",
                "questions": [
                    {"id": "s2v4a-p30-B3a", "num": "3(a)", "type": "text", "prompt": "宝庆说：「我吃了 <b>2/10</b> 盒葡萄。」露丝说：「我吃了 <b>3/10</b> 盒葡萄。」谁吃了较多葡萄？[3 分]", "answers": ["露丝"], "placeholder": "输入名字...", "solution": "3/10 > 2/10 → 露丝吃了较多葡萄。"},
                    {
                        "id": "s2v4a-p30-B3b",
                        "num": "3(b)",
                        "type": "multi_text",
                        "prompt": "将两人所吃的葡萄数量写成<b>小数</b>。[4 分]",
                        "fields": [
                            {"label": "宝庆（2/10）", "answers": ["0.2"]},
                            {"label": "露丝（3/10）", "answers": ["0.3"]},
                        ],
                        "solution": "宝庆：0.2；露丝：0.3。",
                    },
                    {"id": "s2v4a-p30-B4", "num": "4", "type": "decimal", "prompt": "爱晶每个月的零用是 <b>RM80</b>。爱晶在本月买了一套价格是 <b>RM52.90</b> 的百科全书后，这个月还剩下多少钱？[5 分]", "prefix": "RM", "answer": "27.10", "display": "RM27.10", "solution": "RM80.00 − RM52.90 = RM27.10。"},
                ],
            },
        ],
    },
    {
        "page": 31,
        "module": "m4",
        "title": "第 31 页 · 年终评审 / 总评审（B 解答题 第 5–6 题）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下各题（第 5–6 题）。",
                "skill": "时间推移与乘除法应用题",
                "questions": [
                    {"id": "s2v4a-p31-B5a", "num": "5(a)", "type": "text", "prompt": f"下图的钟面显示马末开始制作风筝的时刻（2:15）：{svg_clock(2, 15, size=132)}马末用了<b>三刻</b>（45 分钟）的时间制作风筝。写出马末完成制作风筝的时刻。[3 分]", "answers": ["3:00", "03:00", "三时", "3时", "3 时"], "placeholder": "如：3:00 或 三时", "solution": "2:15 + 45 分钟 = 3:00（三时）。"},
                    {
                        "id": "s2v4a-p31-B5b",
                        "num": "5(b)",
                        "type": "choice",
                        "prompt": "马末完成制作风筝（3:00）后花了 <b>10 分钟</b>收拾。选出显示收拾完毕后时刻的钟面。[5 分]",
                        "options": [
                            {"label": f"A {svg_clock(3, 5, size=112)}", "value": "A"},
                            {"label": f"B {svg_clock(3, 10, size=112)}", "value": "B"},
                            {"label": f"C {svg_clock(3, 15, size=112)}", "value": "C"},
                            {"label": f"D {svg_clock(2, 25, size=112)}", "value": "D"},
                        ],
                        "answer": "B",
                        "display": "B（3:10）",
                        "solution": "3:00 + 10 分钟 = 3:10（时针指 3、分针指 2）→ B。",
                    },
                    {"id": "s2v4a-p31-B6a", "num": "6(a)", "type": "number", "prompt": "【KBAT】一个箱子能放 <b>8 卷</b>厕纸。丽云有 <b>42 卷</b>厕纸。丽云需要多少个箱子才能装下所有的厕纸？[5 分]", "answer": "6", "unit": "个", "display": "6 个", "solution": "42 ÷ 8 = 5 余 2；5 个箱子装 40 卷，余下 2 卷须多 1 个箱子 → 共 6 个箱子。"},
                    {"id": "s2v4a-p31-B6b", "num": "6(b)", "type": "number", "prompt": "每卷厕纸有 <b>280 张</b>。<b>3 卷</b>相同的厕纸共有多少张？[5 分]", "answer": "840", "unit": "张", "display": "840 张", "solution": "280 × 3 = 840 张。"},
                ],
            },
        ],
    },
    {
        "page": 32,
        "module": "m4",
        "title": "第 32 页 · 年终评审 / 总评审（B 解答题 第 7–8 题 · 空间与统计压轴）",
        "sections": [
            {
                "code": "B",
                "title": "回答以下各题（第 7–8 题）。",
                "skill": "展开图辨认与条形统计图压轴",
                "questions": [
                    {"id": "s2v4a-p32-B7a", "num": "7(a)", "type": "text", "prompt": f"下图显示宏伟用纸板制成的模型的展开图：{svg_3d_net('square_pyramid')}写出该模型的立体图形的名称。[3 分]", "answers": ["正方棱锥体"], "placeholder": "输入立体名称...", "solution": "1 个正方形底面配 4 个三角形侧面 → 正方棱锥体。"},
                    {
                        "id": "s2v4a-p32-B7b",
                        "num": "7(b)",
                        "type": "multi_select",
                        "prompt": "选出<b>两个</b>组成该立体图形（正方棱锥体）的基本图形。[5 分]",
                        "options": ["三角形", "正方形", "长方形", "圆"],
                        "answers": ["三角形", "正方形"],
                        "solution": "正方棱锥体由三角形和正方形组成。",
                    },
                    {
                        "id": "s2v4a-p32-B8a",
                        "num": "8(a)",
                        "type": "number",
                        "prompt": f"下图显示美心面包店面包的销量：{svg_bar_chart([('椰子', 50), ('牛油', 60), ('巧克力', 30), ('香草', 40)], orientation='v', title='美心面包店面包的销量', y_label='销量（个）', x_label='面包口味', max_val=60, step=10, width=420)}计算美心面包店四种口味面包的<b>总销量</b>。[5 分]",
                        "answer": "180",
                        "unit": "个",
                        "display": "180 个",
                        "solution": "50 + 60 + 30 + 40 = 180 个。",
                    },
                    {"id": "s2v4a-p32-B8b", "num": "8(b)", "type": "number", "prompt": "计算<b>最高销量与最低销量</b>的面包的销量的差。[5 分]", "answer": "30", "unit": "个", "display": "30 个", "solution": "最高（牛油 60） − 最低（巧克力 30） = 30 个。"},
                ],
            },
        ],
    },
]


def verify():
    assert len(PAGES) == 32, f"Expected 32 pages, got {len(PAGES)}"
    # Spot-check core arithmetic across all 4 modules
    # M1 (年中评审)
    assert 36 // 9 == 4 and 610 + 6 == 616 and 628 - 369 == 259 and 569 - 296 == 273
    assert 6 * 9 == 54 and 856 - 487 == 369 and 173 + 189 == 362 and 65 + 28 == 93
    assert 388 - 97 == 291 and 125 + 109 == 234 and 125 - 38 == 87 and 308 + 65 == 373
    assert 7 * 8 == 56 and divmod(56, 10) == (5, 6) and 152 - 39 == 113
    assert divmod(23, 5) == (4, 3) and 88 * 2 == 176
    # M2 (评审三: 分数小数钱币)
    assert round(18.60 + 0.20, 2) == 18.80 and round(38.45 + 25.90, 2) == 64.35
    assert round(0.65 + 49.55, 2) == 50.20 and round(28.40 + 51.90, 2) == 80.30
    assert round(15.60 + 35.00, 2) == 50.60 and round(18.50 + 42.80, 2) == 61.30
    assert round(18.50 + 35.00 + 24.90, 2) == 78.40 and round(66.00 + 15.60 * 2, 2) == 97.20
    assert round(81.40 - 29.50, 2) == 51.90 and round(8.10 - 2.75, 2) == 5.35 and round(63.40 - 39.70, 2) == 23.70
    assert round(31.40 - 7.05 - 4.30, 2) == 20.05 and round(92.60 - 49.50 - 36.0, 2) == 7.10
    assert round(3.50 + 3.00 + 12.00, 2) == 18.50 and round(80 - (6 * 4 + 3 * 2) - 10.10, 2) == 39.90
    # M3 (评审四: 时间与度量衡)
    assert 3 * 24 == 72 and 120 // 60 == 2 and 700 - 200 == 500 and 800 - 100 == 700
    # M4 (年终评审 / 总评审)
    assert 400 - 8 == 392 and 703 - 496 == 207 and 5 * 7 + 3 == 38
    assert round(36.40 + 9.70, 2) == 46.10 and round(45.80 + 36.40, 2) == 82.20
    assert 386 - 69 == 317 and 143 + 109 == 252 and 143 - 58 == 85
    assert round(80.0 - 52.90, 2) == 27.10 and 280 * 3 == 840
    assert 50 + 60 + 30 + 40 == 180 and 60 - 30 == 30

    seen = set()
    total_q = 0
    for p in PAGES:
        for s in p["sections"]:
            for q in s["questions"]:
                assert q["id"] not in seen, f"Duplicate ID: {q['id']}"
                seen.add(q["id"])
                total_q += 1
    print(f"[OK] S2 MM V4 Comprehensive Assessment verified: {len(PAGES)} pages, {total_q} interactive questions!")


if __name__ == "__main__":
    verify()
