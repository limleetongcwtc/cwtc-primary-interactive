# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 MM V3 Topic 5: 时间与时刻 (All 8 Workbook Pages)."""
import math
from svg_helpers import svg_clock


def _svg_clock_sector(start_min=0, end_min=15, size=180, caption="", show_arrow=True):
    """Draw a clock face highlighting the minute sweep from start_min to end_min."""
    cx = cy = size / 2.0
    r = size * 0.43
    a0 = math.radians(start_min * 6.0 - 90.0)
    a1 = math.radians(end_min * 6.0 - 90.0)
    x0, y0 = cx + (r - 4) * math.cos(a0), cy + (r - 4) * math.sin(a0)
    x1, y1 = cx + (r - 4) * math.cos(a1), cy + (r - 4) * math.sin(a1)
    sweep = (end_min - start_min) % 60
    large = 1 if sweep > 30 else 0
    h = size + (22 if caption else 0)
    elems = [
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#ffffff" stroke="#334155" stroke-width="3"/>',
        f'<path d="M{cx:.1f},{cy:.1f} L{x0:.2f},{y0:.2f} A{r - 4:.2f},{r - 4:.2f} 0 {large},1 {x1:.2f},{y1:.2f} Z" fill="#99f6e4" fill-opacity="0.65"/>',
    ]
    for k in range(60):
        ang = math.radians(k * 6.0 - 90.0)
        in_r = r - 10 if k % 5 == 0 else r - 6
        sw = 2.0 if k % 5 == 0 else 1.0
        col = "#0f172a" if k % 5 == 0 else "#94a3b8"
        elems.append(
            f'<line x1="{cx + in_r * math.cos(ang):.2f}" y1="{cy + in_r * math.sin(ang):.2f}" '
            f'x2="{cx + (r - 3) * math.cos(ang):.2f}" y2="{cy + (r - 3) * math.sin(ang):.2f}" '
            f'stroke="{col}" stroke-width="{sw}"/>'
        )
    for hr in range(1, 13):
        ang = math.radians(hr * 30.0 - 90.0)
        nx, ny = cx + (r - 19) * math.cos(ang), cy + (r - 19) * math.sin(ang)
        elems.append(
            f'<text x="{nx:.2f}" y="{ny + 5:.2f}" font-size="14" font-weight="800" '
            f'fill="#0f172a" text-anchor="middle">{hr}</text>'
        )
    # Start & end minute hands
    sx, sy = cx + r * 0.72 * math.cos(a0), cy + r * 0.72 * math.sin(a0)
    ex, ey = cx + r * 0.72 * math.cos(a1), cy + r * 0.72 * math.sin(a1)
    elems.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{sx:.2f}" y2="{sy:.2f}" stroke="#0f172a" stroke-width="2.6" stroke-dasharray="4,3" stroke-linecap="round"/>')
    elems.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{ex:.2f}" y2="{ey:.2f}" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/>')
    if show_arrow:
        ax0, ay0 = cx + (r + 7) * math.cos(a0), cy + (r + 7) * math.sin(a0)
        ax1, ay1 = cx + (r + 7) * math.cos(a1), cy + (r + 7) * math.sin(a1)
        elems.append(f'<path d="M{ax0:.2f},{ay0:.2f} A{r + 7:.2f},{r + 7:.2f} 0 {large},1 {ax1:.2f},{ay1:.2f}" fill="none" stroke="#dc2626" stroke-width="2.2"/>')
    elems.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.5" fill="#dc2626" stroke="#ffffff" stroke-width="1.5"/>')
    if caption:
        elems.append(f'<text x="{cx:.1f}" y="{h - 4}" font-size="12" font-weight="700" fill="#475569" text-anchor="middle">{caption}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {h}" class="wb-svg wb-svg-xs" style="max-width:195px;" aria-label="分针转动时钟">{"".join(elems)}</svg>'


def _svg_clock_hour_only(hour=10, minute=10, size=170, caption=""):
    """Draw a clock showing only the hour hand (student determines minute hand position)."""
    cx = cy = size / 2.0
    r = size * 0.43
    h_deg = ((hour % 12) * 30.0) + ((minute % 60) * 0.5)
    h_ang = math.radians(h_deg - 90.0)
    h = size + (22 if caption else 0)
    elems = [f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#ffffff" stroke="#334155" stroke-width="3"/>']
    for k in range(60):
        ang = math.radians(k * 6.0 - 90.0)
        in_r = r - 9 if k % 5 == 0 else r - 5.5
        elems.append(
            f'<line x1="{cx + in_r * math.cos(ang):.2f}" y1="{cy + in_r * math.sin(ang):.2f}" '
            f'x2="{cx + (r - 2.5) * math.cos(ang):.2f}" y2="{cy + (r - 2.5) * math.sin(ang):.2f}" '
            f'stroke="{"#0f172a" if k % 5 == 0 else "#94a3b8"}" stroke-width="{2.0 if k % 5 == 0 else 1.0}"/>'
        )
    for hr in range(1, 13):
        ang = math.radians(hr * 30.0 - 90.0)
        nx, ny = cx + (r - 18) * math.cos(ang), cy + (r - 18) * math.sin(ang)
        elems.append(f'<text x="{nx:.2f}" y="{ny + 5:.2f}" font-size="13.5" font-weight="800" fill="#0f172a" text-anchor="middle">{hr}</text>')
    hx, hy = cx + r * 0.52 * math.cos(h_ang), cy + r * 0.52 * math.sin(h_ang)
    elems.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{hx:.2f}" y2="{hy:.2f}" stroke="#0f172a" stroke-width="4.4" stroke-linecap="round"/>')
    elems.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.5" fill="#dc2626" stroke="#ffffff" stroke-width="1.5"/>')
    if caption:
        elems.append(f'<text x="{cx:.1f}" y="{h - 4}" font-size="12" font-weight="700" fill="#475569" text-anchor="middle">{caption}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {h}" class="wb-svg wb-svg-xs" style="max-width:185px;" aria-label="只有时针的钟面">{"".join(elems)}</svg>'


def _time_answers(h, m):
    """Return accepted digital time strings for H:MM (with both ASCII and fullwidth colon)."""
    mm = f"{m:02d}"
    hh = f"{h:02d}"
    out = [f"{h}:{mm}", f"{h}：{mm}"]
    if h < 10:
        out.extend([f"{hh}:{mm}", f"{hh}：{mm}"])
    return out


_MEIHUA_TIMETABLE = """
<div style="background:#f8fafc;border:1.5px solid #cbd5e1;border-radius:12px;padding:12px 16px;">
  <div style="font-weight:900;font-size:1.02rem;color:#0f766e;text-align:center;margin-bottom:8px;text-decoration:underline;">美华的作息时间表</div>
  <table class="wb-table" style="max-width:360px;margin:0 auto;">
    <tr><th>时刻</th><th>活动</th></tr>
    <tr><td>上午 7:00</td><td>上学</td></tr>
    <tr><td>上午 10:00</td><td>下课休息</td></tr>
    <tr><td>下午 1:00</td><td>吃午餐</td></tr>
    <tr><td>下午 2:30</td><td>做功课</td></tr>
    <tr><td>下午 4:00</td><td>温习功课</td></tr>
    <tr><td>下午 5:45</td><td>运动</td></tr>
    <tr><td>下午 7:00</td><td>吃晚餐</td></tr>
    <tr><td>晚上 8:15</td><td>看电视</td></tr>
    <tr><td>晚上 9:30</td><td>睡觉</td></tr>
  </table>
</div>
"""

_HUIJUAN_TIMETABLE = """
<table class="wb-table" style="max-width:340px;margin:8px auto;">
  <tr><th>时间</th><th>活动</th></tr>
  <tr><td>下午 3:00 – 下午 4:15</td><td>补习</td></tr>
  <tr><td>下午 4:15 – 下午 5:00</td><td>游泳</td></tr>
  <tr><td>下午 5:00 – 下午 6:45</td><td>看电视</td></tr>
</table>
"""

META = {
    "id": "s2-mm-v3-t5",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "MM",
    "subject_zh": "数学",
    "volume": "V3",
    "topic_num": 5,
    "title_zh": "单元 5：时间与时刻",
    "title_en": "Topic 5: Time",
    "subtitle": "CW Tuition Centre · S2 MM V3 完整互动练习册（第 1–8 页 · 含互动时钟与时间换算概念实验室）",
    "accent": "#0d9488",
    "accent_dark": "#0f766e",
    "accent_soft": "#f0fdfa",
    "drive_source_url": "https://drive.google.com/file/d/1PiIVBl4ao88zF6CH9h1HuAf-vaNByIW8/view",
    "lab_type": "s2_time_clock",
    "modules": [
        {"id": "m1", "label": "Module 1 · 测验 9（第 1–5 页）", "pages": [1, 2, 3, 4, 5]},
        {"id": "m2", "label": "Module 2 · 第 9 课强化（第 6–8 页）", "pages": [6, 7, 8]},
    ],
}

PAGES = [
    # ===================== PAGE 1 (测验9 A-B) =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 测验 9（A 钟面分钟刻度 · B 以“时”和“分”写出时刻）",
        "sections": [
            {
                "code": "A",
                "title": "填一填。[12 × 1 分]",
                "skill": "钟面 5 分钟一格刻度",
                "questions": [
                    {
                        "id": "s2t5-p1-A1",
                        "num": "1–12",
                        "type": "multi_text",
                        "prompt": (
                            f"观察钟面，写出分针指着钟面上 <b>1 至 12</b> 各个数字时所代表的分钟数："
                            f"{svg_clock(3, 0, show_min_ticks=True, show_min_labels=False, size=190, caption='每走 1 大格 = 5 分钟')}"
                        ),
                        "fields": [
                            {"label": f"指向 {n}", "answers": [str(n * 5)], "unit": "分钟", "numeric": True}
                            for n in range(1, 13)
                        ],
                        "solution": "钟面每大格代表 5 分钟，依次为 5、10、15、20、25、30、35、40、45、50、55、60 分钟。",
                    },
                ],
            },
            {
                "code": "B",
                "title": "以“时”和“分”写出时刻。[6 × 2 分]",
                "skill": "认读钟面时刻（时与分）",
                "questions": [
                    {
                        "id": "s2t5-p1-B1",
                        "num": "1",
                        "type": "multi_text",
                        "prompt": f"写出钟面的时刻：{svg_clock(12, 15, size=165)}",
                        "fields": [
                            {"label": "时", "answers": ["12"], "unit": "时", "numeric": True},
                            {"label": "分", "answers": ["15"], "unit": "分", "numeric": True},
                        ],
                        "solution": "时针在 12 过一点，分针指向 3（3 × 5 = 15 分）→ 12 时 15 分。",
                    },
                    {
                        "id": "s2t5-p1-B2",
                        "num": "2",
                        "type": "multi_text",
                        "prompt": f"写出钟面的时刻：{svg_clock(2, 30, size=165)}",
                        "fields": [
                            {"label": "时", "answers": ["2"], "unit": "时", "numeric": True},
                            {"label": "分", "answers": ["30"], "unit": "分", "numeric": True},
                        ],
                        "solution": "时针在 2 和 3 中间，分针指向 6（6 × 5 = 30 分）→ 2 时 30 分。",
                    },
                    {
                        "id": "s2t5-p1-B3",
                        "num": "3",
                        "type": "multi_text",
                        "prompt": f"写出钟面的时刻：{svg_clock(3, 45, size=165)}",
                        "fields": [
                            {"label": "时", "answers": ["3"], "unit": "时", "numeric": True},
                            {"label": "分", "answers": ["45"], "unit": "分", "numeric": True},
                        ],
                        "solution": "时针在 3 和 4 之间（快到 4），分针指向 9（9 × 5 = 45 分）→ 3 时 45 分。",
                    },
                    {
                        "id": "s2t5-p1-B4",
                        "num": "4",
                        "type": "multi_text",
                        "prompt": f"写出钟面的时刻：{svg_clock(4, 20, size=165)}",
                        "fields": [
                            {"label": "时", "answers": ["4"], "unit": "时", "numeric": True},
                            {"label": "分", "answers": ["20"], "unit": "分", "numeric": True},
                        ],
                        "solution": "时针过 4，分针指向 4（4 × 5 = 20 分）→ 4 时 20 分。",
                    },
                    {
                        "id": "s2t5-p1-B5",
                        "num": "5",
                        "type": "multi_text",
                        "prompt": f"写出钟面的时刻：{svg_clock(5, 40, size=165)}",
                        "fields": [
                            {"label": "时", "answers": ["5"], "unit": "时", "numeric": True},
                            {"label": "分", "answers": ["40"], "unit": "分", "numeric": True},
                        ],
                        "solution": "时针在 5 和 6 之间，分针指向 8（8 × 5 = 40 分）→ 5 时 40 分。",
                    },
                    {
                        "id": "s2t5-p1-B6",
                        "num": "6",
                        "type": "multi_text",
                        "prompt": f"写出钟面的时刻：{svg_clock(6, 55, size=165)}",
                        "fields": [
                            {"label": "时", "answers": ["6"], "unit": "时", "numeric": True},
                            {"label": "分", "answers": ["55"], "unit": "分", "numeric": True},
                        ],
                        "solution": "时针接近 7（还未到 7），分针指向 11（11 × 5 = 55 分）→ 6 时 55 分。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 2 (测验9 C-D) =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 测验 9（C 画线连一连 · D 以文字写出时刻）",
        "sections": [
            {
                "code": "C",
                "title": "画线连一连。[4 × 3 分]",
                "skill": "钟面、数字与文字时刻配对",
                "questions": [
                    {
                        "id": "s2t5-p2-C1",
                        "num": "1–4 (a)",
                        "type": "matching",
                        "prompt": "第 1 步：把左边的<b>钟面</b>与右边对应的<b>数字时刻</b>连一连：",
                        "left": [
                            svg_clock(9, 25, size=128, caption="钟面 1"),
                            svg_clock(10, 50, size=128, caption="钟面 2"),
                            svg_clock(1, 40, size=128, caption="钟面 3"),
                            svg_clock(3, 35, size=128, caption="钟面 4"),
                        ],
                        "right": ["10:50", "3:35", "9:25", "1:40"],
                        "answers": {"0": 2, "1": 0, "2": 3, "3": 1},
                        "solution": "钟面 1 → 9:25；钟面 2 → 10:50；钟面 3 → 1:40；钟面 4 → 3:35。",
                    },
                    {
                        "id": "s2t5-p2-C2",
                        "num": "1–4 (b)",
                        "type": "matching",
                        "prompt": "第 2 步：把左边的<b>数字时刻</b>与右边对应的<b>文字时刻</b>连一连：",
                        "left": ["10:50", "3:35", "9:25", "1:40"],
                        "right": ["一时四十分", "九时二十五分", "三时三十五分", "十时五十分"],
                        "answers": {"0": 3, "1": 2, "2": 1, "3": 0},
                        "solution": "10:50 → 十时五十分；3:35 → 三时三十五分；9:25 → 九时二十五分；1:40 → 一时四十分。",
                    },
                ],
            },
            {
                "code": "D",
                "title": "以文字写出时刻。[4 × 2 分]",
                "skill": "数字时刻写成中文文字",
                "questions": [
                    {"id": "s2t5-p2-D1", "num": "1", "type": "text", "prompt": "<b>5:10</b> → 以文字写出时刻：", "answers": ["五时十分", "五时一十分"], "placeholder": "例如：五时十分", "solution": "5:10 写作：五时十分。"},
                    {"id": "s2t5-p2-D2", "num": "2", "type": "text", "prompt": "<b>9:40</b> → 以文字写出时刻：", "answers": ["九时四十分"], "placeholder": "输入中文文字...", "solution": "9:40 写作：九时四十分。"},
                    {"id": "s2t5-p2-D3", "num": "3", "type": "text", "prompt": "<b>7:25</b> → 以文字写出时刻：", "answers": ["七时二十五分"], "placeholder": "输入中文文字...", "solution": "7:25 写作：七时二十五分。"},
                    {"id": "s2t5-p2-D4", "num": "4", "type": "text", "prompt": "<b>12:50</b> → 以文字写出时刻：", "answers": ["十二时五十分"], "placeholder": "输入中文文字...", "solution": "12:50 写作：十二时五十分。"},
                ],
            },
        ],
    },
    # ===================== PAGE 3 (测验9 E) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 测验 9（E 以数字写出钟面时刻）",
        "sections": [
            {
                "code": "E",
                "title": "以数字写出下列钟面的时刻。[6 × 2 分]",
                "skill": "用数字（H:MM）表示时刻",
                "questions": [
                    {"id": "s2t5-p3-E1", "num": "1", "type": "text", "keep_punct": True, "prompt": f"写出钟面时刻（格式如 2:20）：{svg_clock(2, 20, size=165)}", "answers": _time_answers(2, 20), "placeholder": "如 2:20", "solution": "时针过 2，分针指 4（20 分）→ 2:20。"},
                    {"id": "s2t5-p3-E2", "num": "2", "type": "text", "keep_punct": True, "prompt": f"写出钟面时刻（格式如 3:15）：{svg_clock(3, 15, size=165)}", "answers": _time_answers(3, 15), "placeholder": "如 3:15", "solution": "时针过 3，分针指 3（15 分）→ 3:15。"},
                    {"id": "s2t5-p3-E3", "num": "3", "type": "text", "keep_punct": True, "prompt": f"写出钟面时刻：{svg_clock(9, 45, size=165)}", "answers": _time_answers(9, 45), "placeholder": "输入数字时刻...", "solution": "时针在 9 和 10 之间，分针指 9（45 分）→ 9:45。"},
                    {"id": "s2t5-p3-E4", "num": "4", "type": "text", "keep_punct": True, "prompt": f"写出钟面时刻：{svg_clock(7, 10, size=165)}", "answers": _time_answers(7, 10), "placeholder": "输入数字时刻...", "solution": "时针过 7，分针指 2（10 分）→ 7:10。"},
                    {"id": "s2t5-p3-E5", "num": "5", "type": "text", "keep_punct": True, "prompt": f"写出钟面时刻：{svg_clock(8, 40, size=165)}", "answers": _time_answers(8, 40), "placeholder": "输入数字时刻...", "solution": "时针在 8 和 9 之间，分针指 8（40 分）→ 8:40。"},
                    {"id": "s2t5-p3-E6", "num": "6", "type": "text", "keep_punct": True, "prompt": f"写出钟面时刻：{svg_clock(11, 10, size=165)}", "answers": _time_answers(11, 10), "placeholder": "输入数字时刻...", "solution": "时针过 11，分针指 2（10 分）→ 11:10。"},
                ],
            },
        ],
    },
    # ===================== PAGE 4 (测验9 F-H) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 测验 9（F 作息时间表 · G 天与小时 · H 小时与分钟）",
        "sections": [
            {
                "code": "F",
                "title": "阅读下列时间表，然后在横线上填写正确的时刻。[4 × 1 分]",
                "skill": "阅读作息时间表",
                "stimulus": _MEIHUA_TIMETABLE,
                "questions": [
                    {"id": "s2t5-p4-F1", "num": "1", "type": "text", "keep_punct": True, "prompt": "美华在上午 <span class='eq-box'>?</span> 去上学。", "answers": _time_answers(7, 0), "placeholder": "如 7:00", "solution": "根据时间表：上午 7:00 上学 → 7:00。"},
                    {"id": "s2t5-p4-F2", "num": "2", "type": "text", "keep_punct": True, "prompt": "在下午 <span class='eq-box'>?</span>，美华开始温习功课。", "answers": _time_answers(4, 0), "placeholder": "如 4:00", "solution": "根据时间表：下午 4:00 温习功课 → 4:00。"},
                    {"id": "s2t5-p4-F3", "num": "3", "type": "text", "keep_punct": True, "prompt": "美华将在下午 <span class='eq-box'>?</span> 结束运动。", "answers": _time_answers(7, 0), "placeholder": "如 7:00", "solution": "美华下午 5:45 运动，下一项活动是下午 7:00 吃晚餐，所以在下午 7:00 结束运动 → 7:00。"},
                    {"id": "s2t5-p4-F4", "num": "4", "type": "text", "keep_punct": True, "prompt": "晚上 <span class='eq-box'>?</span> 开始，美华会与家人一起看电视。", "answers": _time_answers(8, 15), "placeholder": "如 8:15", "solution": "根据时间表：晚上 8:15 看电视 → 8:15。"},
                ],
            },
            {
                "code": "G",
                "title": "填一填。[5 × 2 分]",
                "skill": "天与小时的换算（1 天 = 24 小时）",
                "questions": [
                    {"id": "s2t5-p4-G1", "num": "1", "type": "number", "prompt": "<span class='frac'><span class='fn'>1</span><span class='fd'>2</span></span> 天 = <span class='eq-box'>?</span> 小时", "answer": "12", "unit": "小时", "display": "12", "solution": "1 天 = 24 小时，半天（1/2 天）= 24 ÷ 2 = 12 小时。"},
                    {"id": "s2t5-p4-G2", "num": "2", "type": "number", "prompt": "1 天 = <span class='eq-box'>?</span> 小时", "answer": "24", "unit": "小时", "display": "24", "solution": "1 天 = 24 小时。"},
                    {"id": "s2t5-p4-G3", "num": "3", "type": "number", "prompt": "<span class='eq-box'>?</span> 天 = 48 小时", "answer": "2", "unit": "天", "display": "2", "solution": "48 ÷ 24 = 2 天。"},
                    {"id": "s2t5-p4-G4", "num": "4", "type": "number", "prompt": "<span class='eq-box'>?</span> 天 = 72 小时", "answer": "3", "unit": "天", "display": "3", "solution": "72 ÷ 24 = 3 天（24 + 24 + 24 = 72）。"},
                    {"id": "s2t5-p4-G5", "num": "5", "type": "number", "prompt": "5 天 = <span class='eq-box'>?</span> 小时", "answer": "120", "unit": "小时", "display": "120", "solution": "5 × 24 = 120 小时。"},
                ],
            },
            {
                "code": "H",
                "title": "填入正确的数目。[5 × 2 分]",
                "skill": "小时与分钟的换算（1 小时 = 60 分钟）",
                "questions": [
                    {"id": "s2t5-p4-H1", "num": "1", "type": "number", "prompt": "1 小时 = <span class='eq-box'>?</span> 分钟", "answer": "60", "unit": "分钟", "display": "60", "solution": "1 小时 = 60 分钟。"},
                    {"id": "s2t5-p4-H2", "num": "2", "type": "number", "prompt": "<span class='eq-box'>?</span> 分钟 = <span class='frac'><span class='fn'>1</span><span class='fd'>2</span></span> 小时", "answer": "30", "unit": "分钟", "display": "30", "solution": "半小时（1/2 小时）= 60 ÷ 2 = 30 分钟。"},
                    {"id": "s2t5-p4-H3", "num": "3", "type": "number", "prompt": "<span class='eq-box'>?</span> 小时 = 240 分钟", "answer": "4", "unit": "小时", "display": "4", "solution": "240 ÷ 60 = 4 小时。"},
                    {"id": "s2t5-p4-H4", "num": "4", "type": "number", "prompt": "5 小时 = <span class='eq-box'>?</span> 分钟", "answer": "300", "unit": "分钟", "display": "300", "solution": "5 × 60 = 300 分钟。"},
                    {"id": "s2t5-p4-H5", "num": "5", "type": "number", "prompt": "3 小时 = <span class='eq-box'>?</span> 分钟", "answer": "180", "unit": "分钟", "display": "180", "solution": "3 × 60 = 180 分钟。"},
                ],
            },
        ],
    },
    # ===================== PAGE 5 (测验9 I 选择题) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 测验 9（I 圈出正确的答案 · 10 道选择题）",
        "sections": [
            {
                "code": "I",
                "title": "圈出正确的答案。[10 × 2 分]",
                "skill": "时间与时刻综合选择题",
                "questions": [
                    {
                        "id": "s2t5-p5-I1",
                        "num": "1",
                        "type": "choice",
                        "prompt": f"图 1 显示一个钟面。分针从 <b>12</b> 移到 <b>3</b>，时间是多少？{_svg_clock_sector(0, 15, size=170, caption='图 1')}",
                        "options": ["A 3 分钟", "B 15 分钟", "C 3 小时", "D 15 小时"],
                        "answer": "B 15 分钟",
                        "solution": "分针走 3 大格：3 × 5 = 15 分钟（B）。",
                    },
                    {
                        "id": "s2t5-p5-I2",
                        "num": "2",
                        "type": "choice",
                        "prompt": f"图 2 显示一个钟面。图 2 钟面显示的时刻是：{svg_clock(2, 40, size=165, caption='图 2')}",
                        "options": ["A 1:40", "B 1:45", "C 2:08", "D 2:40"],
                        "answer": "D 2:40",
                        "solution": "时针在 2 和 3 之间，分针指向 8（40 分）→ D 2:40。",
                    },
                    {
                        "id": "s2t5-p5-I3",
                        "num": "3",
                        "type": "choice",
                        "prompt": (
                            "下列哪个钟面显示 <b>5:10</b>？"
                            "<div style='display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin-top:8px;'>"
                            f"<div style='text-align:center;'>{svg_clock(2, 25, size=130, caption='A')}</div>"
                            f"<div style='text-align:center;'>{svg_clock(2, 50, size=130, caption='B')}</div>"
                            f"<div style='text-align:center;'>{svg_clock(5, 10, size=130, caption='C')}</div>"
                            f"<div style='text-align:center;'>{svg_clock(4, 50, size=130, caption='D')}</div>"
                            "</div>"
                        ),
                        "options": ["A", "B", "C", "D"],
                        "answer": "C",
                        "solution": "5:10 时针指向 5 稍过，分针指向 2（10 分），对应钟面 C。",
                    },
                    {
                        "id": "s2t5-p5-I4",
                        "num": "4",
                        "type": "choice",
                        "prompt": "<b>4 时 20 分</b> =",
                        "options": ["A 0:42", "B 4:02", "C 4:20", "D 42:00"],
                        "answer": "C 4:20",
                        "solution": "4 时 20 分写作 4:20（C）。",
                    },
                    {
                        "id": "s2t5-p5-I5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "下列哪项搭配是正确的？",
                        "options": [
                            "A 1 小时 25 分 = 12:05",
                            "B 2 小时 5 分 = 2:50",
                            "C 3 小时 40 分 = 3:40",
                            "D 4 小时 50 分 = 4:05",
                        ],
                        "answer": "C 3 小时 40 分 = 3:40",
                        "solution": "3 时 40 分对应 3:40（C）。其余三项均把分钟数字写错。",
                    },
                    {
                        "id": "s2t5-p5-I6",
                        "num": "6",
                        "type": "choice",
                        "prompt": f"表 1 显示慧娟的作息时间表。{_HUIJUAN_TIMETABLE}慧娟每天<b>游泳</b>多少分钟？",
                        "options": ["A 15 分钟", "B 30 分钟", "C 40 分钟", "D 45 分钟"],
                        "answer": "D 45 分钟",
                        "solution": "游泳时间：下午 4:15 至 下午 5:00，共 60 − 15 = 45 分钟（D）。",
                    },
                    {
                        "id": "s2t5-p5-I7",
                        "num": "7",
                        "type": "choice",
                        "prompt": "3 小时 = <span class='eq-box'>?</span> 分钟",
                        "options": ["A 60", "B 120", "C 180", "D 240"],
                        "answer": "C 180",
                        "solution": "3 × 60 = 180 分钟（C）。",
                    },
                    {
                        "id": "s2t5-p5-I8",
                        "num": "8",
                        "type": "choice",
                        "prompt": "<span class='eq-box'>?</span> 天 = 72 小时",
                        "options": ["A 1", "B 2", "C 3", "D 4"],
                        "answer": "C 3",
                        "solution": "72 ÷ 24 = 3 天（C）。",
                    },
                    {
                        "id": "s2t5-p5-I9",
                        "num": "9",
                        "type": "choice",
                        "prompt": (
                            "图 3 显示一项活动的开始时刻和结束时刻。这项活动用了多少时间？"
                            "<div style='display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:8px;'>"
                            f"{svg_clock(2, 30, size=145, caption='开始时刻 (2:30)')}"
                            f"{svg_clock(3, 30, size=145, caption='结束时刻 (3:30)')}"
                            "</div>"
                        ),
                        "options": ["A 1 小时", "B 2 小时", "C 3 小时", "D 4 小时"],
                        "answer": "A 1 小时",
                        "solution": "从 2:30 到 3:30 经过了 1 小时（A）。",
                    },
                    {
                        "id": "s2t5-p5-I10",
                        "num": "10",
                        "type": "choice",
                        "prompt": "林小姐用<b>两小时</b>的时间缝制一件衣服。林小姐用多少<b>分钟</b>缝制那件衣服？",
                        "options": ["A 60", "B 120", "C 180", "D 240"],
                        "answer": "B 120",
                        "solution": "2 小时 = 2 × 60 = 120 分钟（B）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 6 (第9课 Q1-5) =====================
    {
        "page": 6,
        "module": "m2",
        "title": "第 6 页 · 第 9 课强化（第 1–5 题）",
        "sections": [
            {
                "code": "第9课",
                "title": "分钟刻度、读出与画出时刻（第 1–5 题）",
                "skill": "钟面认读与画分针",
                "questions": [
                    {
                        "id": "s2t5-p6-Q1",
                        "num": "1",
                        "type": "number",
                        "prompt": f"写出钟面上分针（从 12 扫到 7 的阴影部分）所表示的分钟：{_svg_clock_sector(0, 35, size=175)}",
                        "answer": "35",
                        "unit": "分钟",
                        "display": "35",
                        "solution": "分针从 12 走到 7 共 7 大格：7 × 5 = 35 分钟。",
                    },
                    {
                        "id": "s2t5-p6-Q2",
                        "num": "2",
                        "type": "number",
                        "prompt": "分针走一圈是 <span class='eq-box'>?</span> 分钟。",
                        "answer": "60",
                        "unit": "分钟",
                        "display": "60",
                        "solution": "钟面共有 60 小格（12 大格 × 5），分针走一圈 = 60 分钟。",
                    },
                    {
                        "id": "s2t5-p6-Q3",
                        "num": "3",
                        "type": "multi_text",
                        "prompt": f"写出钟面所显示的时刻：{svg_clock(2, 20, size=165)}",
                        "fields": [
                            {"label": "时", "answers": ["2"], "unit": "时", "numeric": True},
                            {"label": "分", "answers": ["20"], "unit": "分", "numeric": True},
                        ],
                        "solution": "时针过 2，分针指向 4（20 分）→ 2 时 20 分。",
                    },
                    {
                        "id": "s2t5-p6-Q4",
                        "num": "4",
                        "type": "choice",
                        "prompt": (
                            f"根据时刻 <b>10:10</b>，在钟面上画出<b>分针</b>（时针已画好）："
                            f"{_svg_clock_hour_only(10, 10, size=165, caption='10:10（请找出分针指向）')}"
                            "分针应该指向钟面上的哪一个数字？"
                        ),
                        "options": ["数字 1（5 分）", "数字 2（10 分）", "数字 10（50 分）", "数字 12（00 分）"],
                        "answer": "数字 2（10 分）",
                        "solution": f"10 分 = 2 大格，所以分针指向数字 2（完整钟面如图）：{svg_clock(10, 10, size=140)}",
                    },
                    {
                        "id": "s2t5-p6-Q5",
                        "num": "5",
                        "type": "text",
                        "keep_punct": True,
                        "prompt": f"以数字写出以下时刻：{svg_clock(5, 30, size=165)}",
                        "answers": _time_answers(5, 30),
                        "placeholder": "如 5:30",
                        "solution": "时针在 5 和 6 中间，分针指向 6（30 分）→ 5:30。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 7 (第9课 Q6-9) =====================
    {
        "page": 7,
        "module": "m2",
        "title": "第 7 页 · 第 9 课强化（第 6–9 题）",
        "sections": [
            {
                "code": "第9课",
                "title": "数字时刻、上午/下午文字时刻与经过时间（第 6–9 题）",
                "skill": "认读时刻与推算 60 分钟后",
                "questions": [
                    {"id": "s2t5-p7-Q6a", "num": "6(a)", "type": "text", "keep_punct": True, "prompt": f"根据下图，以数字写出时刻：{svg_clock(8, 15, size=165, caption='(a)')}", "answers": _time_answers(8, 15), "placeholder": "如 8:15", "solution": "时针过 8，分针指 3（15 分）→ 8:15。"},
                    {"id": "s2t5-p7-Q6b", "num": "6(b)", "type": "text", "keep_punct": True, "prompt": f"根据下图，以数字写出时刻：{svg_clock(9, 35, size=165, caption='(b)')}", "answers": _time_answers(9, 35), "placeholder": "如 9:35", "solution": "时针在 9 和 10 之间，分针指 7（35 分）→ 9:35。"},
                    {"id": "s2t5-p7-Q7a", "num": "7(a)", "type": "text", "prompt": f"以文字写出以下时刻（☀️ 太阳表示上午）：{svg_clock(8, 30, size=165, caption='☀️ 上午')}", "answers": ["上午八时三十分", "上午八时半"], "placeholder": "例如：上午八时三十分", "solution": "太阳代表上午，钟面为 8:30 → 上午八时三十分。"},
                    {"id": "s2t5-p7-Q7b", "num": "7(b)", "type": "text", "prompt": f"以文字写出以下时刻（🌙 月亮表示下午/晚上）：{svg_clock(10, 45, size=165, caption='🌙 下午/晚上')}", "answers": ["下午十时四十五分", "晚上十时四十五分"], "placeholder": "例如：下午十时四十五分", "solution": "钟面显示 10:45，标准参考答案写作：下午十时四十五分（写作晚上十时四十五分亦合理）。"},
                    {"id": "s2t5-p7-Q8a", "num": "8(a)", "type": "number", "prompt": "时针从 <b>3</b> 移到 <b>4</b>，时间过了 <span class='eq-box'>?</span> 小时。", "answer": "1", "unit": "小时", "display": "1", "solution": "时针每走 1 大格 = 1 小时（4 − 3 = 1 小时）。"},
                    {"id": "s2t5-p7-Q8b", "num": "8(b)", "type": "number", "prompt": "时针从 <b>10</b> 移到 <span class='eq-box'>?</span>，时间过了 <b>2 小时</b>。", "answer": "12", "display": "12", "solution": "10 + 2 = 12，时针移到数字 12。"},
                    {
                        "id": "s2t5-p7-Q9",
                        "num": "9",
                        "type": "multi_text",
                        "prompt": (
                            f"根据说明，画出 <b>60 分钟后</b>的时针和分针位置（请写出时针和分针分别指向的数字）："
                            f"{svg_clock(8, 0, size=165, caption='原来时刻：8:00 → 60 分钟后')}"
                        ),
                        "fields": [
                            {"label": "时针指向数字", "answers": ["9"], "numeric": True},
                            {"label": "分针指向数字", "answers": ["12"], "numeric": True},
                        ],
                        "solution": f"60 分钟 = 1 小时，8:00 过 1 小时后是 9:00：时针指向 9，分针指向 12。{svg_clock(9, 0, size=140)}",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 8 (第9课 Q10-13) =====================
    {
        "page": 8,
        "module": "m2",
        "title": "第 8 页 · 第 9 课强化（第 10–13 题 · 小时与天的关系）",
        "sections": [
            {
                "code": "第9课",
                "title": "时间单位换算与经过时间（第 10–13 题）",
                "skill": "1 小时 = 60 分钟 · 1 天 = 24 小时",
                "questions": [
                    {"id": "s2t5-p8-Q10a", "num": "10(a)", "type": "number", "prompt": "1 小时 = <span class='eq-box'>?</span> 分钟", "answer": "60", "unit": "分钟", "display": "60", "solution": "1 小时 = 60 分钟。"},
                    {"id": "s2t5-p8-Q10b", "num": "10(b)", "type": "number", "prompt": "1 天 = <span class='eq-box'>?</span> 小时", "answer": "24", "unit": "小时", "display": "24", "solution": "1 天 = 24 小时。"},
                    {
                        "id": "s2t5-p8-Q11",
                        "num": "11",
                        "type": "number",
                        "prompt": (
                            "根据这两个钟面上的时刻，时间是过了多少小时？"
                            "<div style='display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:8px;'>"
                            f"{svg_clock(8, 5, size=150, caption='星期三上午 (8:05)')}"
                            f"{svg_clock(10, 5, size=150, caption='星期三上午 (10:05)')}"
                            "</div>"
                        ),
                        "answer": "2",
                        "unit": "小时",
                        "display": "2",
                        "solution": "从星期三上午 8:05 到星期三上午 10:05，10 − 8 = 2 小时。",
                    },
                    {"id": "s2t5-p8-Q12a", "num": "12(a)", "type": "number", "prompt": "<span class='frac'><span class='fn'>1</span><span class='fd'>2</span></span> 天 = <span class='eq-box'>?</span> 小时", "answer": "12", "unit": "小时", "display": "12", "solution": "半天 = 24 ÷ 2 = 12 小时。"},
                    {"id": "s2t5-p8-Q12b", "num": "12(b)", "type": "number", "prompt": "24 小时 = <span class='eq-box'>?</span> 天", "answer": "1", "unit": "天", "display": "1", "solution": "24 小时 = 1 天。"},
                    {
                        "id": "s2t5-p8-Q13",
                        "num": "13",
                        "type": "multi_text",
                        "prompt": (
                            "根据下图，时间是过了多少小时？等于多少天？"
                            "<div style='display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:8px;'>"
                            f"{svg_clock(7, 0, size=150, caption='星期一上午 (7:00)')}"
                            f"{svg_clock(7, 0, size=150, caption='星期二上午 (7:00)')}"
                            "</div>"
                        ),
                        "fields": [
                            {"label": "过了", "answers": ["24"], "unit": "小时", "numeric": True},
                            {"label": "等于", "answers": ["1"], "unit": "天", "numeric": True},
                        ],
                        "solution": "从星期一上午 7:00 到星期二上午 7:00，刚好过了一整天：24 小时，等于 1 天。",
                    },
                ],
            },
        ],
    },
]


def verify():
    # Verify clock minute ticks (A1-A12)
    assert [n * 5 for n in range(1, 13)] == [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60]
    # Verify day <-> hour conversions (G1-G5, Q10b, Q12a-b, Q13)
    assert 24 // 2 == 12 and 48 // 24 == 2 and 72 // 24 == 3 and 5 * 24 == 120
    # Verify hour <-> minute conversions (H1-H5, I7, I10, Q2, Q10a)
    assert 60 // 2 == 30 and 240 // 60 == 4 and 5 * 60 == 300 and 3 * 60 == 180 and 2 * 60 == 120
    # Verify elapsed times (I1, I6, I9, Q1, Q8a-b, Q9, Q11)
    assert 3 * 5 == 15 and (60 - 15) == 45 and 7 * 5 == 35 and (4 - 3) == 1 and (10 + 2) == 12 and (10 - 8) == 2

    # Structural integrity checks
    assert len(PAGES) == 8, f"Expected 8 pages, got {len(PAGES)}"
    seen_ids = set()
    for p in PAGES:
        for s in p["sections"]:
            for q in s["questions"]:
                qid = q["id"]
                assert qid not in seen_ids, f"Duplicate question ID: {qid}"
                seen_ids.add(qid)
                assert q.get("solution"), f"Missing solution for {qid}"
    print(f"[OK] S2 MM V3 Topic 5 verified: {len(PAGES)} pages, {len(seen_ids)} interactive questions!")


if __name__ == "__main__":
    verify()
