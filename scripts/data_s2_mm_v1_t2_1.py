# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 MM V1 Topic 2.1: 1000 以内的加法 (All 13 Workbook Pages)."""
from svg_helpers import svg_abacus, svg_blocks, svg_beads_jars, svg_number_line


def _vadd(*nums):
    """Render a crisp, right-aligned vertical addition card matching the printed workbook."""
    width = max(len(str(n)) for n in nums)
    rows = []
    for idx, n in enumerate(nums):
        s = " ".join(str(n).rjust(width))
        sign = "+ " if idx == len(nums) - 1 else "  "
        rows.append(f"<div style='white-space:pre;'>{sign}{s}</div>")
    return (
        "<div style='display:inline-block;margin:6px 0 2px;padding:8px 16px;"
        "background:#f8fafc;border:1.5px solid #cbd5e1;border-radius:10px;"
        "font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:1.12rem;"
        "font-weight:900;line-height:1.45;letter-spacing:1px;color:#0f172a;'>"
        + "".join(rows)
        + "<div style='border-top:2px solid #0f172a;border-bottom:4px double #0f172a;"
        "height:12px;margin-top:4px;'></div></div>"
    )


def _svg_apple_boxes():
    """图 2: Two crates of apples (240 个 and 385 个) for 测验 2 I8."""
    return """<svg viewBox="0 0 380 112" class="wb-svg" style="max-width:360px;" aria-label="图 2 两个箱子里的苹果">
  <g>
    <polygon points="18,40 42,20 162,20 138,40" fill="#fef2f2" stroke="#991b1b" stroke-width="1.6"/>
    <circle cx="52" cy="30" r="7" fill="#ef4444" stroke="#991b1b" stroke-width="1.2"/>
    <circle cx="70" cy="30" r="7" fill="#ef4444" stroke="#991b1b" stroke-width="1.2"/>
    <circle cx="88" cy="30" r="7" fill="#ef4444" stroke="#991b1b" stroke-width="1.2"/>
    <circle cx="106" cy="30" r="7" fill="#ef4444" stroke="#991b1b" stroke-width="1.2"/>
    <circle cx="124" cy="30" r="7" fill="#ef4444" stroke="#991b1b" stroke-width="1.2"/>
    <rect x="18" y="40" width="120" height="48" rx="3" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
    <polygon points="138,40 162,20 162,68 138,88" fill="#fde68a" stroke="#92400e" stroke-width="1.8"/>
    <rect x="36" y="52" width="84" height="24" rx="5" fill="#ffffff" stroke="#b45309" stroke-width="1.2"/>
    <text x="78" y="69" font-size="14" font-weight="900" fill="#0f172a" text-anchor="middle">240 个</text>
  </g>
  <g transform="translate(190,0)">
    <polygon points="18,40 42,20 162,20 138,40" fill="#fef2f2" stroke="#991b1b" stroke-width="1.6"/>
    <circle cx="52" cy="30" r="7" fill="#ef4444" stroke="#991b1b" stroke-width="1.2"/>
    <circle cx="70" cy="30" r="7" fill="#ef4444" stroke="#991b1b" stroke-width="1.2"/>
    <circle cx="88" cy="30" r="7" fill="#ef4444" stroke="#991b1b" stroke-width="1.2"/>
    <circle cx="106" cy="30" r="7" fill="#ef4444" stroke="#991b1b" stroke-width="1.2"/>
    <circle cx="124" cy="30" r="7" fill="#ef4444" stroke="#991b1b" stroke-width="1.2"/>
    <rect x="18" y="40" width="120" height="48" rx="3" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
    <polygon points="138,40 162,20 162,68 138,88" fill="#fde68a" stroke="#92400e" stroke-width="1.8"/>
    <rect x="36" y="52" width="84" height="24" rx="5" fill="#ffffff" stroke="#b45309" stroke-width="1.2"/>
    <text x="78" y="69" font-size="14" font-weight="900" fill="#0f172a" text-anchor="middle">385 个</text>
  </g>
  <text x="190" y="106" font-size="12" font-weight="800" fill="#475569" text-anchor="middle">图 2</text>
</svg>"""


def _abacus_panel(ox, h_spec, t_spec, o_spec, subtitle=""):
    """
    Draw one 3-rod soroban panel at x-offset `ox` with bead colors and move arrows.
    Each spec is a dict:
      upper: ('off'|'on'|'add'|'sub')
      lower_top: list of bead states pushed to beam (each 'on'|'add')
      lower_bot: list of bead states at bottom (each 'off'|'sub')
      upper_arrow: 'down'|'up'|None
      lower_arrow: 'up'|'down'|None
    """
    rod_w = 34
    w = 112
    top_y = 22
    beam_y = top_y + 28
    bot_y = beam_y + 78
    elems = [
        f'<rect x="{ox}" y="{top_y}" width="{w}" height="{bot_y-top_y}" rx="6" fill="#fdfbf7" stroke="#334155" stroke-width="2"/>',
        f'<rect x="{ox+1}" y="{beam_y-2.5}" width="{w-2}" height="5" fill="#334155"/>',
    ]
    colors = {"off": "#ffffff", "on": "#0f172a", "add": "#059669", "sub": "#e11d48"}
    labels = ["百位", "十位", "个位"]
    for i, spec in enumerate([h_spec, t_spec, o_spec]):
        cx = ox + 22 + i * rod_w
        elems.append(f'<line x1="{cx}" y1="{top_y+2}" x2="{cx}" y2="{bot_y-2}" stroke="#94a3b8" stroke-width="1.8"/>')
        elems.append(f'<text x="{cx}" y="{top_y-5}" font-size="11" font-weight="800" fill="#334155" text-anchor="middle">{labels[i]}</text>')

        u_state = spec["upper"]
        u_active = u_state in ("on", "add")
        uy = beam_y - 9 if u_active else top_y + 10
        elems.append(f'<ellipse cx="{cx}" cy="{uy}" rx="9.5" ry="6" fill="{colors[u_state]}" stroke="#0f172a" stroke-width="1.5"/>')
        if spec.get("upper_arrow") == "down":
            elems.append(f'<path d="M{cx-13},{top_y+5} L{cx-13},{beam_y-6} M{cx-16},{beam_y-10} L{cx-13},{beam_y-5} L{cx-10},{beam_y-10}" stroke="#059669" stroke-width="1.8" fill="none" stroke-linecap="round"/>')

        top_beads = spec["lower_top"]
        bot_beads = spec["lower_bot"]
        for bi, st in enumerate(top_beads):
            ly = beam_y + 10 + bi * 13.5
            elems.append(f'<ellipse cx="{cx}" cy="{ly}" rx="9.5" ry="6" fill="{colors[st]}" stroke="#0f172a" stroke-width="1.5"/>')
        for bi, st in enumerate(bot_beads):
            ly = bot_y - 10 - (len(bot_beads) - 1 - bi) * 13.5
            elems.append(f'<ellipse cx="{cx}" cy="{ly}" rx="9.5" ry="6" fill="{colors[st]}" stroke="#0f172a" stroke-width="1.5"/>')

        if spec.get("lower_arrow") == "up":
            ay1 = beam_y + 10 + len(top_beads) * 13.5 + 8
            ay2 = ay1 - 14
            elems.append(f'<path d="M{cx-13},{ay1} L{cx-13},{ay2} M{cx-16},{ay2+4} L{cx-13},{ay2-1} L{cx-10},{ay2+4}" stroke="#059669" stroke-width="1.8" fill="none" stroke-linecap="round"/>')
        elif spec.get("lower_arrow") == "down":
            ay1 = bot_y - 10 - len(bot_beads) * 13.5 - 6
            ay2 = ay1 + 14
            elems.append(f'<path d="M{cx-13},{ay1} L{cx-13},{ay2} M{cx-16},{ay2-4} L{cx-13},{ay2+1} L{cx-10},{ay2-4}" stroke="#e11d48" stroke-width="1.8" fill="none" stroke-linecap="round"/>')

    if subtitle:
        elems.append(f'<text x="{ox+w/2}" y="{bot_y+16}" font-size="11" font-weight="800" fill="#475569" text-anchor="middle">{subtitle}</text>')
    return "".join(elems)


def _svg_abacus_step_q6():
    """第 2 课 Q6: 3-step soroban diagram showing 315 + 234 = 549."""
    p1 = _abacus_panel(
        6,
        {"upper": "off", "lower_top": ["add", "add", "add"], "lower_bot": ["off"], "lower_arrow": "up"},
        {"upper": "off", "lower_top": ["add"], "lower_bot": ["off", "off", "off"], "lower_arrow": "up"},
        {"upper": "add", "lower_top": [], "lower_bot": ["off", "off", "off", "off"], "upper_arrow": "down"},
        "① 初始数",
    )
    p2 = _abacus_panel(
        146,
        {"upper": "add", "lower_top": [], "lower_bot": ["sub", "sub", "sub", "off"], "upper_arrow": "down", "lower_arrow": "down"},
        {"upper": "off", "lower_top": ["on", "add", "add", "add"], "lower_bot": [], "lower_arrow": "up"},
        {"upper": "on", "lower_top": ["add", "add", "add", "add"], "lower_bot": [], "lower_arrow": "up"},
        "② 加拨（绿加红去）",
    )
    p3 = _abacus_panel(
        286,
        {"upper": "on", "lower_top": [], "lower_bot": ["off", "off", "off", "off"]},
        {"upper": "off", "lower_top": ["on", "on", "on", "on"], "lower_bot": []},
        {"upper": "on", "lower_top": ["on", "on", "on", "on"], "lower_bot": []},
        "③ 结果",
    )
    arr1 = '<path d="M123,78 L139,78 M134,73 L140,78 L134,83" stroke="#0f172a" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
    arr2 = '<path d="M263,78 L279,78 M274,73 L280,78 L274,83" stroke="#0f172a" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
    return f'<svg viewBox="0 0 406 150" class="wb-svg" style="max-width:520px;" aria-label="算珠盘加法步骤图">{p1}{arr1}{p2}{arr2}{p3}</svg>'


def _svg_abacus_step_q9():
    """第 2 课 Q9: 4-step soroban diagram showing 135 + 211 + 83 = 429."""
    p1 = _abacus_panel(
        4,
        {"upper": "off", "lower_top": ["add"], "lower_bot": ["off", "off", "off"], "lower_arrow": "up"},
        {"upper": "off", "lower_top": ["add", "add", "add"], "lower_bot": ["off"], "lower_arrow": "up"},
        {"upper": "add", "lower_top": [], "lower_bot": ["off", "off", "off", "off"], "upper_arrow": "down"},
        "① 初始数",
    )
    p2 = _abacus_panel(
        138,
        {"upper": "off", "lower_top": ["on", "add", "add"], "lower_bot": ["off"], "lower_arrow": "up"},
        {"upper": "off", "lower_top": ["on", "on", "on", "add"], "lower_bot": [], "lower_arrow": "up"},
        {"upper": "on", "lower_top": ["add"], "lower_bot": ["off", "off", "off"], "lower_arrow": "up"},
        "② 第一次加拨",
    )
    p3 = _abacus_panel(
        272,
        {"upper": "off", "lower_top": ["on", "on", "on", "add"], "lower_bot": [], "lower_arrow": "up"},
        {"upper": "off", "lower_top": ["on", "on"], "lower_bot": ["sub", "sub"], "lower_arrow": "down"},
        {"upper": "on", "lower_top": ["on", "add", "add", "add"], "lower_bot": [], "lower_arrow": "up"},
        "③ 第二次加拨",
    )
    p4 = _abacus_panel(
        406,
        {"upper": "off", "lower_top": ["on", "on", "on", "on"], "lower_bot": []},
        {"upper": "off", "lower_top": ["on", "on"], "lower_bot": ["off", "off"]},
        {"upper": "on", "lower_top": ["on", "on", "on", "on"], "lower_bot": []},
        "④ 最终结果",
    )
    arr1 = '<path d="M120,78 L133,78 M129,73 L134,78 L129,83" stroke="#0f172a" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
    arr2 = '<path d="M254,78 L267,78 M263,73 L268,78 L263,83" stroke="#0f172a" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
    arr3 = '<path d="M388,78 L401,78 M397,73 L402,78 L397,83" stroke="#0f172a" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
    return f'<svg viewBox="0 0 524 150" class="wb-svg" style="max-width:640px;" aria-label="三个数目算珠盘加法步骤图">{p1}{arr1}{p2}{arr2}{p3}{arr3}{p4}</svg>'


META = {
    "id": "s2-mm-v1-t2-1",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "MM",
    "subject_zh": "数学",
    "volume": "V1",
    "topic_num": "2.1",
    "title_zh": "单元 2.1：1000 以内的加法",
    "title_en": "Topic 2.1: Addition within 1000",
    "subtitle": "CW Tuition Centre · S2 MM V1 完整互动练习册（含进位竖式实验室 · 全部页面与题目）",
    "accent": "#059669",
    "accent_dark": "#047857",
    "accent_soft": "#ecfdf5",
    "drive_source_url": "https://drive.google.com/file/d/1XjAuso3IcZu2bmF6DFlBo8I7afEiwCQO/view",
    "lab_type": "s2_add_sub",
    "modules": [
        {"id": "m1", "label": "Module 1 · 测验 2（第 1–5 页）", "pages": [1, 2, 3, 4, 5]},
        {"id": "m2", "label": "Module 2 · 练习 2（第 6–9 页）", "pages": [6, 7, 8, 9]},
        {"id": "m3", "label": "Module 3 · 第 2 课（第 10–13 页）", "pages": [10, 11, 12, 13]},
    ],
}

PAGES = [
    # ===================== PAGE 1 (测验 2 · A-B, slide 02) =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 测验 2（A 不进位加法 · B 进位加法）",
        "sections": [
            {
                "code": "A",
                "title": "加一加。（不进位）[6 × 1 分]",
                "skill": "不进位加法竖式",
                "questions": [
                    {"id": "s2t21-p1-A1", "num": "1", "type": "number", "prompt": f"计算以下竖式加法：{_vadd(203, 4)}", "answer": "207", "display": "207", "solution": "个位 3 + 4 = 7，十位 0，百位 2 → 203 + 4 = 207。"},
                    {"id": "s2t21-p1-A2", "num": "2", "type": "number", "prompt": f"计算以下竖式加法：{_vadd(312, 53)}", "answer": "365", "display": "365", "solution": "个位 2 + 3 = 5，十位 1 + 5 = 6，百位 3 → 312 + 53 = 365。"},
                    {"id": "s2t21-p1-A3", "num": "3", "type": "number", "prompt": f"计算以下竖式加法：{_vadd(148, 241)}", "answer": "389", "display": "389", "solution": "个位 8 + 1 = 9，十位 4 + 4 = 8，百位 1 + 2 = 3 → 148 + 241 = 389。"},
                    {"id": "s2t21-p1-A4", "num": "4", "type": "number", "prompt": f"计算以下竖式加法：{_vadd(6, 432)}", "answer": "438", "display": "438", "solution": "个位 6 + 2 = 8，十位 3，百位 4 → 6 + 432 = 438。"},
                    {"id": "s2t21-p1-A5", "num": "5", "type": "number", "prompt": f"计算以下竖式加法：{_vadd(45, 533)}", "answer": "578", "display": "578", "solution": "个位 5 + 3 = 8，十位 4 + 3 = 7，百位 5 → 45 + 533 = 578。"},
                    {"id": "s2t21-p1-A6", "num": "6", "type": "number", "prompt": f"计算以下竖式加法：{_vadd(607, 221)}", "answer": "828", "display": "828", "solution": "个位 7 + 1 = 8，十位 0 + 2 = 2，百位 6 + 2 = 8 → 607 + 221 = 828。"},
                ],
            },
            {
                "code": "B",
                "title": "加加看。（进位）[6 × 1 分]",
                "skill": "进位加法竖式",
                "questions": [
                    {"id": "s2t21-p1-B1", "num": "1", "type": "number", "prompt": f"计算以下进位竖式加法：{_vadd(248, 8)}", "answer": "256", "display": "256", "solution": "个位 8 + 8 = 16（写 6 进 1）；十位 4 + 1 = 5；百位 2 → 256。"},
                    {"id": "s2t21-p1-B2", "num": "2", "type": "number", "prompt": f"计算以下进位竖式加法：{_vadd(643, 39)}", "answer": "682", "display": "682", "solution": "个位 3 + 9 = 12（写 2 进 1）；十位 4 + 3 + 1 = 8；百位 6 → 682。"},
                    {"id": "s2t21-p1-B3", "num": "3", "type": "number", "prompt": f"计算以下进位竖式加法：{_vadd(548, 91)}", "answer": "639", "display": "639", "solution": "个位 8 + 1 = 9；十位 4 + 9 = 13（写 3 进 1）；百位 5 + 1 = 6 → 639。"},
                    {"id": "s2t21-p1-B4", "num": "4", "type": "number", "prompt": f"计算以下进位竖式加法：{_vadd(395, 163)}", "answer": "558", "display": "558", "solution": "个位 5 + 3 = 8；十位 9 + 6 = 15（写 5 进 1）；百位 3 + 1 + 1 = 5 → 558。"},
                    {"id": "s2t21-p1-B5", "num": "5", "type": "number", "prompt": f"计算以下进位竖式加法：{_vadd(493, 189)}", "answer": "682", "display": "682", "solution": "个位 3 + 9 = 12（进 1）；十位 9 + 8 + 1 = 18（进 1）；百位 4 + 1 + 1 = 6 → 682。"},
                    {"id": "s2t21-p1-B6", "num": "6", "type": "number", "prompt": f"计算以下进位竖式加法：{_vadd(598, 309)}", "answer": "907", "display": "907", "solution": "个位 8 + 9 = 17（进 1）；十位 9 + 0 + 1 = 10（写 0 进 1）；百位 5 + 3 + 1 = 9 → 907。"},
                ],
            },
        ],
    },
    # ===================== PAGE 2 (测验 2 · C-D, slide 03) =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 测验 2（C 计算总数 · D 填空格）",
        "sections": [
            {
                "code": "C",
                "title": "计算下列各题的总数。[6 × 2 分]",
                "skill": "两数加法横式与竖式",
                "questions": [
                    {"id": "s2t21-p2-C1", "num": "1", "type": "number", "prompt": f"<b>206 + 32 =</b> <span class='eq-box'>?</span>{_vadd(206, 32)}", "answer": "238", "display": "238", "solution": "206 + 32 = 238。"},
                    {"id": "s2t21-p2-C2", "num": "2", "type": "number", "prompt": f"<b>63 + 125 =</b> <span class='eq-box'>?</span>{_vadd(63, 125)}", "answer": "188", "display": "188", "solution": "63 + 125 = 188（注意数位对齐：6 对齐十位，3 对齐个位）。"},
                    {"id": "s2t21-p2-C3", "num": "3", "type": "number", "prompt": "<b>158 + 89 =</b> <span class='eq-box'>?</span>", "answer": "247", "display": "247", "solution": "个位 8 + 9 = 17（进 1）；十位 5 + 8 + 1 = 14（进 1）；百位 1 + 1 = 2 → 247。"},
                    {"id": "s2t21-p2-C4", "num": "4", "type": "number", "prompt": "<b>512 + 339 =</b> <span class='eq-box'>?</span>", "answer": "851", "display": "851", "solution": "个位 2 + 9 = 11（进 1）；十位 1 + 3 + 1 = 5；百位 5 + 3 = 8 → 851。"},
                    {"id": "s2t21-p2-C5", "num": "5", "type": "number", "prompt": "<b>408 + 273 =</b> <span class='eq-box'>?</span>", "answer": "681", "display": "681", "solution": "个位 8 + 3 = 11（进 1）；十位 0 + 7 + 1 = 8；百位 4 + 2 = 6 → 681。"},
                    {"id": "s2t21-p2-C6", "num": "6", "type": "number", "prompt": "<b>694 + 289 =</b> <span class='eq-box'>?</span>", "answer": "983", "display": "983", "solution": "个位 4 + 9 = 13（进 1）；十位 9 + 8 + 1 = 18（进 1）；百位 6 + 2 + 1 = 9 → 983。"},
                ],
            },
            {
                "code": "D",
                "title": "填入正确的数目。[6 × 2 分]",
                "skill": "求未知加数",
                "questions": [
                    {"id": "s2t21-p2-D1", "num": "1", "type": "number", "prompt": "<b>314 + <span class='eq-box'>?</span> = 396</b>", "answer": "82", "display": "82", "solution": "未知加数 = 396 − 314 = 82。验算：314 + 82 = 396。"},
                    {"id": "s2t21-p2-D2", "num": "2", "type": "number", "prompt": "<b><span class='eq-box'>?</span> + 202 = 695</b>", "answer": "493", "display": "493", "solution": "未知加数 = 695 − 202 = 493。验算：493 + 202 = 695。"},
                    {"id": "s2t21-p2-D3", "num": "3", "type": "number", "prompt": "<b><span class='eq-box'>?</span> + 134 = 492</b>", "answer": "358", "display": "358", "solution": "未知加数 = 492 − 134 = 358。验算：358 + 134 = 492。"},
                    {"id": "s2t21-p2-D4", "num": "4", "type": "number", "prompt": "<b>382 + <span class='eq-box'>?</span> = 919</b>", "answer": "537", "display": "537", "solution": "未知加数 = 919 − 382 = 537。验算：382 + 537 = 919。"},
                    {"id": "s2t21-p2-D5", "num": "5", "type": "number", "prompt": "<b>632 + <span class='eq-box'>?</span> = 909</b>", "answer": "277", "display": "277", "solution": "未知加数 = 909 − 632 = 277。验算：632 + 277 = 909。"},
                    {"id": "s2t21-p2-D6", "num": "6", "type": "number", "prompt": "<b><span class='eq-box'>?</span> + 216 = 832</b>", "answer": "616", "display": "616", "solution": "未知加数 = 832 − 216 = 616。验算：616 + 216 = 832。"},
                ],
            },
        ],
    },
    # ===================== PAGE 3 (测验 2 · E-F, slide 04) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 测验 2（E 三数不进位加法 · F 三数进位加法）",
        "sections": [
            {
                "code": "E",
                "title": "三个数目加法。（不进位）[6 × 2 分]",
                "skill": "三数不进位加法",
                "questions": [
                    {"id": "s2t21-p3-E1", "num": "1", "type": "number", "prompt": f"计算以下三数竖式加法：{_vadd(3, 54, 342)}", "answer": "399", "display": "399", "solution": "个位 3 + 4 + 2 = 9；十位 5 + 4 = 9；百位 3 → 399。"},
                    {"id": "s2t21-p3-E2", "num": "2", "type": "number", "prompt": f"计算以下三数竖式加法：{_vadd(15, 4, 430)}", "answer": "449", "display": "449", "solution": "个位 5 + 4 + 0 = 9；十位 1 + 3 = 4；百位 4 → 449。"},
                    {"id": "s2t21-p3-E3", "num": "3", "type": "number", "prompt": f"计算以下三数竖式加法：{_vadd(342, 36, 1)}", "answer": "379", "display": "379", "solution": "个位 2 + 6 + 1 = 9；十位 4 + 3 = 7；百位 3 → 379。"},
                    {"id": "s2t21-p3-E4", "num": "4", "type": "number", "prompt": f"计算以下三数竖式加法：{_vadd(163, 25, 301)}", "answer": "489", "display": "489", "solution": "个位 3 + 5 + 1 = 9；十位 6 + 2 + 0 = 8；百位 1 + 3 = 4 → 489。"},
                    {"id": "s2t21-p3-E5", "num": "5", "type": "number", "prompt": f"计算以下三数竖式加法：{_vadd(402, 36, 341)}", "answer": "779", "display": "779", "solution": "个位 2 + 6 + 1 = 9；十位 0 + 3 + 4 = 7；百位 4 + 3 = 7 → 779。"},
                    {"id": "s2t21-p3-E6", "num": "6", "type": "number", "prompt": f"计算以下三数竖式加法：{_vadd(213, 323, 422)}", "answer": "958", "display": "958", "solution": "个位 3 + 3 + 2 = 8；十位 1 + 2 + 2 = 5；百位 2 + 3 + 4 = 9 → 958。"},
                ],
            },
            {
                "code": "F",
                "title": "三个数目加法。（进位）[6 × 2 分]",
                "skill": "三数进位加法",
                "questions": [
                    {"id": "s2t21-p3-F1", "num": "1", "type": "number", "prompt": f"计算以下三数进位加法：{_vadd(3, 29, 343)}", "answer": "375", "display": "375", "solution": "个位 3 + 9 + 3 = 15（进 1）；十位 2 + 4 + 1 = 7；百位 3 → 375。"},
                    {"id": "s2t21-p3-F2", "num": "2", "type": "number", "prompt": f"计算以下三数进位加法：{_vadd(32, 18, 437)}", "answer": "487", "display": "487", "solution": "先凑整：32 + 18 = 50，再 50 + 437 = 487。"},
                    {"id": "s2t21-p3-F3", "num": "3", "type": "number", "prompt": f"计算以下三数进位加法：{_vadd(64, 130, 475)}", "answer": "669", "display": "669", "solution": "个位 4 + 0 + 5 = 9；十位 6 + 3 + 7 = 16（进 1）；百位 1 + 4 + 1 = 6 → 669。"},
                    {"id": "s2t21-p3-F4", "num": "4", "type": "number", "prompt": f"计算以下三数进位加法：{_vadd(243, 152, 392)}", "answer": "787", "display": "787", "solution": "个位 3 + 2 + 2 = 7；十位 4 + 5 + 9 = 18（进 1）；百位 2 + 1 + 3 + 1 = 7 → 787。"},
                    {"id": "s2t21-p3-F5", "num": "5", "type": "number", "prompt": f"计算以下三数进位加法：{_vadd(93, 28, 713)}", "answer": "834", "display": "834", "solution": "个位 3 + 8 + 3 = 14（进 1）；十位 9 + 2 + 1 + 1 = 13（进 1）；百位 7 + 1 = 8 → 834。"},
                    {"id": "s2t21-p3-F6", "num": "6", "type": "number", "prompt": f"计算以下三数进位加法：{_vadd(143, 286, 475)}", "answer": "904", "display": "904", "solution": "个位 3 + 6 + 5 = 14（进 1）；十位 4 + 8 + 7 + 1 = 20（写 0 进 2）；百位 1 + 2 + 4 + 2 = 9 → 904。"},
                ],
            },
        ],
    },
    # ===================== PAGE 4 (测验 2 · G-H, slide 05) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 测验 2（G 三数填空格 · H 应用题）",
        "sections": [
            {
                "code": "G",
                "title": "找出空格里的数目。[4 × 2 分]",
                "skill": "三数连加求未知数",
                "questions": [
                    {"id": "s2t21-p4-G1", "num": "1", "type": "number", "prompt": "<b>32 + <span class='eq-box'>?</span> + 126 = 379</b>", "answer": "221", "display": "221", "solution": "先把已知数相加：32 + 126 = 158；再用 379 − 158 = 221。"},
                    {"id": "s2t21-p4-G2", "num": "2", "type": "number", "prompt": "<b><span class='eq-box'>?</span> + 203 + 412 = 898</b>", "answer": "283", "display": "283", "solution": "203 + 412 = 615；空格 = 898 − 615 = 283。"},
                    {"id": "s2t21-p4-G3", "num": "3", "type": "number", "prompt": "<b>148 + 194 + <span class='eq-box'>?</span> = 732</b>", "answer": "390", "display": "390", "solution": "148 + 194 = 342；空格 = 732 − 342 = 390。"},
                    {"id": "s2t21-p4-G4", "num": "4", "type": "number", "prompt": "<b>216 + <span class='eq-box'>?</span> + 602 = 903</b>", "answer": "85", "display": "85", "solution": "216 + 602 = 818；空格 = 903 − 818 = 85。"},
                ],
            },
            {
                "code": "H",
                "title": "解答应用题。[4 × 3 分]",
                "skill": "加法应用题",
                "questions": [
                    {"id": "s2t21-p4-H1", "num": "1", "type": "number", "prompt": "笼子 A 里有 <b>129 只</b>小鸭子，笼子 B 里有 <b>260 只</b>小鸭子。笼子 A 和 B 里共有多少只小鸭子？", "unit": "只小鸭子", "answer": "389", "display": "389 只小鸭子", "solution": "129 + 260 = 389（只）。答：共有 389 只小鸭子。"},
                    {"id": "s2t21-p4-H2", "num": "2", "type": "number", "prompt": "盒子里有 <b>425 枚</b>回形针，桌子只有 <b>178 枚</b>回形针。计算回形针的总数。", "unit": "枚回形针", "answer": "603", "display": "603 枚回形针", "solution": "425 + 178 = 603（枚）。答：有 603 枚回形针。"},
                    {"id": "s2t21-p4-H3", "num": "3", "badge": "两步应用题", "type": "number", "prompt": "上午，有 <b>245 名</b>游客前往动物园参观；下午，前往动物园参观的游客人数比上午的<b>多 45 名</b>。计算在一天里前往动物园参观的游客人数。", "unit": "个游客", "answer": "535", "display": "535 个游客", "solution": "下午人数 = 245 + 45 = 290（名）；一天总人数 = 245 + 290 = 535（名），即 245 + 245 + 45 = 535。"},
                    {
                        "id": "s2t21-p4-H4",
                        "num": "4",
                        "type": "number",
                        "prompt": (
                            "下表显示礼堂里排列的椅子数量。"
                            "<table class='wb-table'><tr><th>颜色</th><th>红色</th><th>蓝色</th><th>青色</th></tr>"
                            "<tr><th>数量</th><td>105</td><td>95</td><td>268</td></tr></table>"
                            "计算在礼堂里排列的椅子总数量。"
                        ),
                        "unit": "张椅子",
                        "answer": "468",
                        "display": "468 张椅子",
                        "solution": "先凑整：105 + 95 = 200；再 200 + 268 = 468（张）。答：有 468 张椅子。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 5 (测验 2 · I 选择题, slide 06) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 测验 2（I 选择题 1–10）",
        "sections": [
            {
                "code": "I",
                "title": "圈出正确的答案。[10 × 2 分]",
                "skill": "综合选择题",
                "questions": [
                    {"id": "s2t21-p5-I1", "num": "1", "type": "choice", "prompt": "<b>25 + 413 =</b>", "options": ["A. 432", "B. 438", "C. 618", "D. 663"], "answer": "B. 438", "solution": "25 + 413 = 438 → 选 B。"},
                    {
                        "id": "s2t21-p5-I2",
                        "num": "2",
                        "type": "choice",
                        "prompt": f"图 1 显示一条数目线。{svg_number_line(5, {0: '435', 1: '440', 2: 'P', 3: 'Q', 4: '455'})}找出 <b>P + Q</b> 的值。",
                        "options": ["A. 445", "B. 450", "C. 859", "D. 895"],
                        "answer": "D. 895",
                        "solution": "每格 +5：435 → 440 → P(445) → Q(450) → 455。P + Q = 445 + 450 = 895 → 选 D。",
                    },
                    {
                        "id": "s2t21-p5-I3",
                        "num": "3",
                        "type": "choice",
                        "prompt": (
                            "<b>214 + 343 =</b><br>下列哪个算珠盘显示出正确的答案？"
                            "<div style='display:grid;grid-template-columns:repeat(2,minmax(130px,1fr));gap:10px;margin:8px 0;'>"
                            f"<div>{svg_abacus(5, 5, 7, cols=4, caption='A')}</div>"
                            f"<div>{svg_abacus(1, 1, 7, cols=4, caption='C')}</div>"
                            f"<div>{svg_abacus(7, 5, 5, cols=4, caption='B')}</div>"
                            f"<div>{svg_abacus(1, 5, 6, cols=4, caption='D')}</div>"
                            "</div>"
                        ),
                        "options": ["A", "B", "C", "D"],
                        "answer": "A",
                        "solution": "214 + 343 = 557。A 算珠盘百位=5、十位=5、个位=7 → 557，选 A。",
                    },
                    {"id": "s2t21-p5-I4", "num": "4", "type": "choice", "prompt": "<b>304 + <span class='eq-box'>?</span> = 595</b><br>在空格里应填入什么数目？", "options": ["A. 291", "B. 299", "C. 889", "D. 899"], "answer": "A. 291", "solution": "595 − 304 = 291 → 选 A。"},
                    {
                        "id": "s2t21-p5-I5",
                        "num": "5",
                        "type": "choice",
                        "prompt": "下列哪项的<b>和数最大</b>？",
                        "options": ["A. 452 + 45 + 215", "B. 309 + 245 + 93", "C. 39 + 274 + 534", "D. 78 + 98 + 699"],
                        "answer": "D. 78 + 98 + 699",
                        "solution": "A = 712；B = 647；C = 847；D = 875。最大的是 875 → 选 D。",
                    },
                    {"id": "s2t21-p5-I6", "num": "6", "type": "choice", "prompt": "计算 <b>48</b>、<b>278</b> 与 <b>309</b> 的和数。", "options": ["A. 365", "B. 635", "C. 797", "D. 995"], "answer": "B. 635", "solution": "48 + 278 = 326；326 + 309 = 635 → 选 B。"},
                    {"id": "s2t21-p5-I7", "num": "7", "type": "choice", "prompt": "<b><span class='eq-box'>P</span> + 63 + 219 = 615</b><br><b>P</b> 代表什么数目？", "options": ["A. 333", "B. 396", "C. 879", "D. 897"], "answer": "A. 333", "solution": "63 + 219 = 282；P = 615 − 282 = 333 → 选 A。"},
                    {
                        "id": "s2t21-p5-I8",
                        "num": "8",
                        "type": "choice",
                        "prompt": f"图 2 显示两个箱子里的苹果的数量。{_svg_apple_boxes()}计算两个箱子里的苹果总数量。",
                        "options": ["A. 145", "B. 361", "C. 409", "D. 625"],
                        "answer": "D. 625",
                        "solution": "240 + 385 = 625（个）→ 选 D。",
                    },
                    {
                        "id": "s2t21-p5-I9",
                        "num": "9",
                        "type": "choice",
                        "prompt": (
                            "表 1 显示林伯伯在三天里所售卖的冰激凌数量。"
                            "<table class='wb-table'><tr><th>星期</th><th>冰激凌数量</th></tr>"
                            "<tr><td>星期一</td><td>108</td></tr>"
                            "<tr><td>星期二</td><td>245</td></tr>"
                            "<tr><td>星期三</td><td>354</td></tr></table>"
                            "计算在三天里所售卖的冰激凌总数量。"
                        ),
                        "options": ["A. 617", "B. 707", "C. 779", "D. 797"],
                        "answer": "B. 707",
                        "solution": "108 + 245 + 354 = 353 + 354 = 707 → 选 B。",
                    },
                    {
                        "id": "s2t21-p5-I10",
                        "num": "10",
                        "type": "choice",
                        "prompt": "<b>P、Q 和 R</b> 袋子里所装的洋娃娃数量分别是 <b>245，305 与 125</b>。P、Q 和 R 袋子里共装了多少个洋娃娃？",
                        "options": ["A. 567", "B. 657", "C. 675", "D. 765"],
                        "answer": "C. 675",
                        "solution": "245 + 305 = 550；550 + 125 = 675 → 选 C。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 6 (练习 2 · A-B, slide 07) =====================
    {
        "page": 6,
        "module": "m2",
        "title": "第 6 页 · 练习 2（A 竖式加法 · B 算珠盘连一连）",
        "sections": [
            {
                "code": "A",
                "title": "加一加。[BAND 3]（例：275 + 35 = 310）",
                "skill": "竖式加法（BAND 3）",
                "questions": [
                    {"id": "s2t21-p6-A1", "num": "1", "badge": "BAND 3", "type": "number", "prompt": f"计算以下竖式加法：{_vadd(415, 50)}", "answer": "465", "display": "465", "solution": "415 + 50 = 465。"},
                    {"id": "s2t21-p6-A2", "num": "2", "badge": "BAND 3", "type": "number", "prompt": f"计算以下竖式加法：{_vadd(626, 300)}", "answer": "926", "display": "926", "solution": "626 + 300 = 926。"},
                    {"id": "s2t21-p6-A3", "num": "3", "badge": "BAND 3", "type": "number", "prompt": f"计算以下竖式加法：{_vadd(513, 270)}", "answer": "783", "display": "783", "solution": "513 + 270 = 783。"},
                ],
            },
            {
                "code": "B",
                "title": "连一连。[BAND 3]（例：算珠盘 759 → 596 + 163）",
                "skill": "算珠盘与加法配对",
                "questions": [
                    {
                        "id": "s2t21-p6-B1",
                        "num": "1",
                        "badge": "BAND 3",
                        "type": "choice",
                        "prompt": f"先读出算珠盘上的数目，再选出和数相等的算式：{svg_abacus(2, 5, 2, cols=3)}",
                        "options": ["280 + 60", "96 + 156", "596 + 163", "217 + 588"],
                        "answer": "96 + 156",
                        "solution": "算珠盘显示 252（百位 2、十位 5、个位 2）；96 + 156 = 252。",
                    },
                    {
                        "id": "s2t21-p6-B2",
                        "num": "2",
                        "badge": "BAND 3",
                        "type": "choice",
                        "prompt": f"先读出算珠盘上的数目，再选出和数相等的算式：{svg_abacus(8, 0, 5, cols=3)}",
                        "options": ["280 + 60", "96 + 156", "596 + 163", "217 + 588"],
                        "answer": "217 + 588",
                        "solution": "算珠盘显示 805（百位 8、十位 0、个位 5）；217 + 588 = 805。",
                    },
                    {
                        "id": "s2t21-p6-B3",
                        "num": "3",
                        "badge": "BAND 3",
                        "type": "choice",
                        "prompt": f"先读出算珠盘上的数目，再选出和数相等的算式：{svg_abacus(3, 4, 0, cols=3)}",
                        "options": ["280 + 60", "96 + 156", "596 + 163", "217 + 588"],
                        "answer": "280 + 60",
                        "solution": "算珠盘显示 340（百位 3、十位 4、个位 0）；280 + 60 = 340。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 7 (练习 2 · C, slide 08) =====================
    {
        "page": 7,
        "module": "m2",
        "title": "第 7 页 · 练习 2（C 三个数目竖式演算）",
        "sections": [
            {
                "code": "C",
                "title": "以竖式演算。[BAND 3]（例：562 + 167 + 29 = 758）",
                "skill": "三数连加进位竖式",
                "questions": [
                    {"id": "s2t21-p7-C1", "num": "1", "badge": "BAND 3", "type": "number", "prompt": "<b>359 + 323 + 318 =</b> <span class='eq-box'>?</span>", "answer": "1000", "display": "1000", "solution": "个位 9 + 3 + 8 = 20（写 0 进 2）；十位 5 + 2 + 1 + 2 = 10（写 0 进 1）；百位 3 + 3 + 3 + 1 = 10 → 1 000。"},
                    {"id": "s2t21-p7-C2", "num": "2", "badge": "BAND 3", "type": "number", "prompt": "<b>56 + 223 + 283 =</b> <span class='eq-box'>?</span>", "answer": "562", "display": "562", "solution": "56 + 223 = 279；279 + 283 = 562。"},
                    {"id": "s2t21-p7-C3", "num": "3", "badge": "BAND 3", "type": "number", "prompt": "<b>475 + 203 + 121 =</b> <span class='eq-box'>?</span>", "answer": "799", "display": "799", "solution": "个位 5 + 3 + 1 = 9；十位 7 + 0 + 2 = 9；百位 4 + 2 + 1 = 7 → 799。"},
                    {"id": "s2t21-p7-C4", "num": "4", "badge": "BAND 3", "type": "number", "prompt": "<b>96 + 654 + 144 =</b> <span class='eq-box'>?</span>", "answer": "894", "display": "894", "solution": "先凑整：96 + 144 = 240；再 240 + 654 = 894。"},
                    {"id": "s2t21-p7-C5", "num": "5", "badge": "BAND 3", "type": "number", "prompt": "<b>115 + 209 + 476 =</b> <span class='eq-box'>?</span>", "answer": "800", "display": "800", "solution": "个位 5 + 9 + 6 = 20（写 0 进 2）；十位 1 + 0 + 7 + 2 = 10（写 0 进 1）；百位 1 + 2 + 4 + 1 = 8 → 800。"},
                ],
            },
        ],
    },
    # ===================== PAGE 8 (练习 2 · D-E-F1, slide 09) =====================
    {
        "page": 8,
        "module": "m2",
        "title": "第 8 页 · 练习 2（D 算式连线 · E 完成算式 · F 应用题 1）",
        "sections": [
            {
                "code": "D",
                "title": "把和数相等的算式连起来。[BAND 3]（例：659 + 251 = 296 + 614 = 910）",
                "skill": "和数相等配对",
                "questions": [
                    {"id": "s2t21-p8-D1", "num": "1", "badge": "BAND 3", "type": "choice", "prompt": "哪一项与 <b>89 + 427</b> 的和数相等？", "options": ["778 + 69", "227 + 289", "332 + 262", "488 + 92"], "answer": "227 + 289", "solution": "89 + 427 = 516；227 + 289 = 516。"},
                    {"id": "s2t21-p8-D2", "num": "2", "badge": "BAND 3", "type": "choice", "prompt": "哪一项与 <b>380 + 200</b> 的和数相等？", "options": ["778 + 69", "227 + 289", "332 + 262", "488 + 92"], "answer": "488 + 92", "solution": "380 + 200 = 580；488 + 92 = 580。"},
                    {"id": "s2t21-p8-D3", "num": "3", "badge": "BAND 3", "type": "choice", "prompt": "哪一项与 <b>229 + 618</b> 的和数相等？", "options": ["778 + 69", "227 + 289", "332 + 262", "488 + 92"], "answer": "778 + 69", "solution": "229 + 618 = 847；778 + 69 = 847。"},
                    {"id": "s2t21-p8-D4", "num": "4", "badge": "BAND 3", "type": "choice", "prompt": "哪一项与 <b>427 + 167</b> 的和数相等？", "options": ["778 + 69", "227 + 289", "332 + 262", "488 + 92"], "answer": "332 + 262", "solution": "427 + 167 = 594；332 + 262 = 594。"},
                ],
            },
            {
                "code": "E",
                "title": "完成算式。[BAND 3]（例：652 + 169 = 821）",
                "skill": "未知加数与连加",
                "questions": [
                    {"id": "s2t21-p8-E1", "num": "1", "badge": "BAND 3", "type": "number", "prompt": "<b><span class='eq-box'>?</span> + 380 = 680</b>", "answer": "300", "display": "300", "solution": "680 − 380 = 300。"},
                    {"id": "s2t21-p8-E2", "num": "2", "badge": "BAND 3", "type": "number", "prompt": "<b>525 + <span class='eq-box'>?</span> = 735</b>", "answer": "210", "display": "210", "solution": "735 − 525 = 210。"},
                    {"id": "s2t21-p8-E3", "num": "3", "badge": "BAND 3", "type": "number", "prompt": "<b>329 + <span class='eq-box'>?</span> = 680</b>", "answer": "351", "display": "351", "solution": "680 − 329 = 351。"},
                    {"id": "s2t21-p8-E4", "num": "4", "badge": "BAND 3", "type": "number", "prompt": "<b><span class='eq-box'>?</span> + 200 + 450 = 850</b>", "answer": "200", "display": "200", "solution": "200 + 450 = 650；850 − 650 = 200。"},
                    {"id": "s2t21-p8-E5", "num": "5", "badge": "BAND 3", "type": "number", "prompt": "<b>69 + <span class='eq-box'>?</span> + 313 = 502</b>", "answer": "120", "display": "120", "solution": "69 + 313 = 382；502 − 382 = 120。"},
                    {"id": "s2t21-p8-E6", "num": "6", "badge": "BAND 3", "type": "number", "prompt": "<b>206 + 152 + <span class='eq-box'>?</span> = 605</b>", "answer": "247", "display": "247", "solution": "206 + 152 = 358；605 − 358 = 247。"},
                    {"id": "s2t21-p8-E7", "num": "7", "badge": "BAND 3", "type": "number", "prompt": "<b>516 + 105 + 229 = <span class='eq-box'>?</span></b>", "answer": "850", "display": "850", "solution": "516 + 105 = 621；621 + 229 = 850。"},
                ],
            },
            {
                "code": "F",
                "title": "解答应用题。[BAND 4]",
                "skill": "加法应用题（BAND 4）",
                "questions": [
                    {"id": "s2t21-p8-F1", "num": "1", "badge": "BAND 4", "type": "number", "prompt": "<b>169 名</b>男性和 <b>219 名</b>女性参加了一项慈善竞走，参赛总人数是多少人？", "unit": "人", "answer": "388", "display": "388 人", "solution": "169 + 219 = 388（人）。"},
                ],
            },
        ],
    },
    # ===================== PAGE 9 (练习 2 · F2-G, slide 10) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 练习 2（F 应用题 2 · G 选择题 1–4）",
        "sections": [
            {
                "code": "F",
                "title": "解答应用题（续）。[BAND 4]",
                "skill": "三数加法应用题",
                "questions": [
                    {"id": "s2t21-p9-F2", "num": "2", "badge": "BAND 4", "type": "number", "prompt": "某饮料店每天卖出 <b>205 杯</b>咖啡、<b>367 杯</b>茶和 <b>98 杯</b>美禄。该店每天共卖出多少杯饮料？", "unit": "杯", "answer": "670", "display": "670 杯", "solution": "205 + 367 + 98 = 572 + 98 = 670（杯）。"},
                ],
            },
            {
                "code": "G",
                "title": "圈出正确的答案。",
                "skill": "应用选择题（BAND 3–4）",
                "questions": [
                    {"id": "s2t21-p9-G1", "num": "1", "badge": "BAND 3", "type": "choice", "prompt": "某菜农卖出 <b>128 条</b>茄子、<b>365 条</b>胡萝卜和 <b>210 个</b>包菜。菜农共卖出多少蔬菜？", "options": ["A. 338", "B. 493", "C. 575", "D. 703"], "answer": "D. 703", "solution": "128 + 365 + 210 = 493 + 210 = 703 → 选 D。"},
                    {"id": "s2t21-p9-G2", "num": "2", "badge": "BAND 4 · 审题陷阱", "type": "choice", "prompt": "一个篮子里装了 <b>76 颗</b>红珠子、<b>168 颗</b>蓝珠子和 <b>375 颗</b>黄珠子。篮子里的<b>蓝珠子和黄珠子</b>共有多少颗？", "options": ["A. 244", "B. 451", "C. 543", "D. 619"], "answer": "C. 543", "solution": "注意只问蓝珠子和黄珠子（不含红珠子 76）：168 + 375 = 543 → 选 C。"},
                    {"id": "s2t21-p9-G3", "num": "3", "badge": "BAND 4", "type": "choice", "prompt": "一家书局卖出 <b>214 支</b>钢笔、<b>411 支</b>铅笔和 <b>375 个</b>橡皮。书局共卖出多少件文具？", "options": ["A. 589", "B. 625", "C. 786", "D. 1 000"], "answer": "D. 1 000", "solution": "214 + 411 = 625；625 + 375 = 1 000 → 选 D。"},
                    {"id": "s2t21-p9-G4", "num": "4", "badge": "BAND 4", "type": "choice", "prompt": "六名教师负责拟订 <b>42 道</b>科学题、<b>171 道</b>数学题和 <b>226 道</b>国文题的考试题目。所有教师共拟了多少道考试题目？", "options": ["A. 439", "B. 397", "C. 268", "D. 213"], "answer": "A. 439", "solution": "注意“六名教师”是多余条件，总题数 = 42 + 171 + 226 = 439 → 选 A。"},
                ],
            },
        ],
    },
    # ===================== PAGE 10 (第 2 课 · Q1-5, slide 11) =====================
    {
        "page": 10,
        "module": "m3",
        "title": "第 10 页 · 第 2 课（第 1–5 题）",
        "sections": [
            {
                "code": "第2课",
                "title": "1 000 以内的加法（第 1–5 题）",
                "skill": "基本加法与图文读数",
                "questions": [
                    {"id": "s2t21-p10-Q1", "num": "1", "type": "number", "prompt": "<b>264</b> 与 <b>9</b> 的总和是多少？", "answer": "273", "display": "273", "solution": "264 + 9 = 273。"},
                    {
                        "id": "s2t21-p10-Q2",
                        "num": "2",
                        "type": "number",
                        "prompt": (
                            "<div style='display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:6px 0;'>"
                            f"<div><div class='sub-note'>第一组</div>{svg_beads_jars(3, 0, 7)}</div>"
                            "<span style='font-size:1.3rem;font-weight:900;color:#059669;'>+</span>"
                            f"<div><div class='sub-note'>第二组</div>{svg_beads_jars(1, 2, 2)}</div>"
                            "</div>这两组珠子合起来共是多少？"
                        ),
                        "answer": "429",
                        "display": "429",
                        "solution": "第一组 = 3 罐 100 + 7 颗 = 307；第二组 = 1 罐 100 + 2 串 10 + 2 颗 = 122。总和 = 307 + 122 = 429。",
                    },
                    {"id": "s2t21-p10-Q3", "num": "3", "type": "number", "prompt": "<b>一百三十六</b>和<b>五十二</b>共是多少？", "answer": "188", "display": "188", "solution": "一百三十六 = 136，五十二 = 52；136 + 52 = 188。"},
                    {"id": "s2t21-p10-Q4", "num": "4", "type": "number", "prompt": "<b>409</b> 与 <b>80</b> 合起来是多少？", "answer": "489", "display": "489", "solution": "409 + 80 = 489。"},
                    {"id": "s2t21-p10-Q5", "num": "5", "type": "number", "prompt": "计算 <b>124</b> 与 <b>132</b> 的总和。", "answer": "256", "display": "256", "solution": "124 + 132 = 256。"},
                ],
            },
        ],
    },
    # ===================== PAGE 11 (第 2 课 · Q6-9, slide 12) =====================
    {
        "page": 11,
        "module": "m3",
        "title": "第 11 页 · 第 2 课（第 6–9 题 · 算珠盘与百格块算式）",
        "sections": [
            {
                "code": "第2课",
                "title": "看图完成加法算式（第 6–9 题）",
                "skill": "看图列加法算式",
                "questions": [
                    {
                        "id": "s2t21-p11-Q6",
                        "num": "6",
                        "type": "multi_number",
                        "prompt": f"看图完成加法算式（<span class='eq-box'>加数 1</span> + <span class='eq-box'>加数 2</span> = <span class='eq-box'>总和</span>）：{_svg_abacus_step_q6()}",
                        "fields": [
                            {"label": "第一个加数", "answer": "315"},
                            {"label": "第二个加数", "answer": "234"},
                            {"label": "总和", "answer": "549"},
                        ],
                        "display": "315 + 234 = 549",
                        "solution": "① 初始算珠盘：百位 3、十位 1、个位 5 → 315；② 加拨：百位下 5 去 3 (+2)、十位上 3 (+3)、个位上 4 (+4) → +234；③ 结果：549。算式：315 + 234 = 549。",
                    },
                    {
                        "id": "s2t21-p11-Q7",
                        "num": "7",
                        "type": "multi_number",
                        "prompt": (
                            "根据下图完成竖式加法算式（<span class='eq-box'>加数 1</span> + <span class='eq-box'>加数 2</span> = <span class='eq-box'>总和</span>）："
                            "<div style='display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:6px 0;'>"
                            f"<div><div class='sub-note'>左图</div>{svg_blocks(2, 0, 8)}</div>"
                            "<span style='font-size:1.1rem;font-weight:900;color:#059669;'>和</span>"
                            f"<div><div class='sub-note'>右图</div>{svg_blocks(1, 9, 4)}</div>"
                            "</div>"
                        ),
                        "fields": [
                            {"label": "第一个加数（左图）", "answer": "208"},
                            {"label": "第二个加数（右图）", "answer": "194"},
                            {"label": "总和", "answer": "402"},
                        ],
                        "display": "208 + 194 = 402",
                        "solution": "左图 = 2 个百 + 8 个一 = 208；右图 = 1 个百 + 9 个十 + 4 个一 = 194；总和 = 208 + 194 = 402。",
                    },
                    {"id": "s2t21-p11-Q8", "num": "8", "type": "number", "prompt": "计算 <b>72</b>、<b>254</b> 与 <b>315</b> 的总和。", "answer": "641", "display": "641", "solution": "72 + 254 = 326；326 + 315 = 641。"},
                    {
                        "id": "s2t21-p11-Q9",
                        "num": "9",
                        "type": "multi_number",
                        "prompt": f"看图完成三个数目的加法算式（<span class='eq-box'>加数 1</span> + <span class='eq-box'>加数 2</span> + <span class='eq-box'>加数 3</span> = <span class='eq-box'>总和</span>）：{_svg_abacus_step_q9()}",
                        "fields": [
                            {"label": "第一个加数", "answer": "135"},
                            {"label": "第二个加数", "answer": "211"},
                            {"label": "第三个加数", "answer": "83"},
                            {"label": "总和", "answer": "429"},
                        ],
                        "display": "135 + 211 + 83 = 429",
                        "solution": "① 初始：135；② 第一次加拨：百位 +2、十位 +1、个位 +1 → +211（得 346）；③ 第二次加拨：十位加 8（进百位 1 去十位 2）、个位 +3 → +83；④ 结果：429。算式：135 + 211 + 83 = 429。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 12 (第 2 课 · Q10-14, slide 13) =====================
    {
        "page": 12,
        "module": "m3",
        "title": "第 12 页 · 第 2 课（第 10–14 题 · 应用题）",
        "sections": [
            {
                "code": "第2课",
                "title": "生活应用题（第 10–14 题）",
                "skill": "生活加法应用题",
                "questions": [
                    {"id": "s2t21-p12-Q10", "num": "10", "type": "number", "prompt": "陈伯伯售出了 <b>73 包</b>香米和 <b>105 包</b>糙米。他共售出多少包米？", "unit": "包米", "answer": "178", "display": "178 包米", "solution": "73 + 105 = 178（包）。答：共售出 178 包米。"},
                    {"id": "s2t21-p12-Q11", "num": "11", "type": "number", "prompt": "橱里有 <b>112 支</b>黑笔和 <b>88 支</b>红笔。橱里共有多少支笔？", "unit": "支笔", "answer": "200", "display": "200 支笔", "solution": "112 + 88 = 200（支）。答：共有 200 支笔。"},
                    {"id": "s2t21-p12-Q12", "num": "12", "type": "number", "prompt": "丽玲收集了 <b>138 枚</b>邮票。哥哥收集的邮票比丽玲<b>多 27 枚</b>。哥哥有多少枚邮票？", "unit": "枚邮票", "answer": "165", "display": "165 枚邮票", "solution": "138 + 27 = 165（枚）。答：有 165 枚邮票。"},
                    {"id": "s2t21-p12-Q13", "num": "13", "type": "number", "prompt": "育平小学有 <b>276 名</b>男学生和 <b>352 名</b>女学生。育平小学共有多少名学生？", "unit": "名学生", "answer": "628", "display": "628 名学生", "solution": "276 + 352 = 628（名）。答：共有 628 名学生。"},
                    {"id": "s2t21-p12-Q14", "num": "14", "badge": "审题关键词", "type": "number", "prompt": "一个货仓里有芦柑和蕉柑<b>各 450 箱</b>。这个货仓里共有多少箱柑？", "unit": "箱柑", "answer": "900", "display": "900 箱柑", "solution": "“各 450 箱”表示芦柑 450 箱、蕉柑也是 450 箱：450 + 450 = 900（箱）。答：共有 900 箱柑。"},
                ],
            },
        ],
    },
    # ===================== PAGE 13 (第 2 课 · Q15-18, slide 14) =====================
    {
        "page": 13,
        "module": "m3",
        "title": "第 13 页 · 第 2 课（第 15–18 题 · 进阶应用题）",
        "sections": [
            {
                "code": "第2课",
                "title": "连加与两步应用题（第 15–18 题）",
                "skill": "连加与两步应用题",
                "questions": [
                    {"id": "s2t21-p13-Q15", "num": "15", "type": "number", "prompt": "妈妈烘制了 <b>240 块</b>凤梨饼、<b>150 块</b>花生饼和 <b>180 块</b>芝麻饼。她共烘制了多少块饼？", "unit": "块饼", "answer": "570", "display": "570 块饼", "solution": "240 + 150 + 180 = 390 + 180 = 570（块）。答：共烘制了 570 块饼。"},
                    {"id": "s2t21-p13-Q16", "num": "16", "type": "number", "prompt": "品香茶餐室的员工在今天早上卖了 <b>85 个</b>豆沙包、<b>130 个</b>鸡肉包和 <b>65 个</b>菜包。品香茶餐室的员工在今天早上共卖了多少个包？", "unit": "个包", "answer": "280", "display": "280 个包", "solution": "先凑整：85 + 65 = 150；150 + 130 = 280（个）。答：共卖了 280 个包。"},
                    {
                        "id": "s2t21-p13-Q17",
                        "num": "17",
                        "badge": "两步应用题",
                        "type": "number",
                        "prompt": (
                            "<table class='wb-table'><tr><th>种类</th><th>数量</th></tr>"
                            "<tr><td>兰花</td><td>156 盆</td></tr>"
                            "<tr><td>菊花</td><td>比兰花多 35 盆</td></tr>"
                            "<tr><td>玫瑰</td><td>比菊花多 8 盆</td></tr></table>"
                            "玫瑰的数量是多少盆？"
                        ),
                        "unit": "盆",
                        "answer": "199",
                        "display": "199 盆",
                        "solution": "菊花 = 156 + 35 = 191（盆）；玫瑰 = 191 + 8 = 199（盆）。答：199 盆。",
                    },
                    {"id": "s2t21-p13-Q18", "num": "18", "badge": "两步应用题", "type": "number", "prompt": "沙利果园在上个月生产了 <b>378 个</b>西瓜。这个月的产量比上个月<b>多了 105 个</b>。沙利果园在<b>这两个月里共</b>生产了多少个西瓜？", "unit": "个西瓜", "answer": "861", "display": "861 个西瓜", "solution": "这个月产量 = 378 + 105 = 483（个）；两个月总产量 = 378 + 483 = 861（个），即 378 + 378 + 105 = 861。答：共生产了 861 个西瓜。"},
                ],
            },
        ],
    },
]


def verify():
    # --- Module 1: 测验 2 (Slides 02-06, Answer Key Slide 15) ---
    # A (不进位)
    assert (203 + 4, 312 + 53, 148 + 241, 6 + 432, 45 + 533, 607 + 221) == (207, 365, 389, 438, 578, 828)
    # B (进位)
    assert (248 + 8, 643 + 39, 548 + 91, 395 + 163, 493 + 189, 598 + 309) == (256, 682, 639, 558, 682, 907)
    # C (计算总数)
    assert (206 + 32, 63 + 125, 158 + 89, 512 + 339, 408 + 273, 694 + 289) == (238, 188, 247, 851, 681, 983)
    # D (填入正确数目)
    assert (396 - 314, 695 - 202, 492 - 134, 919 - 382, 909 - 632, 832 - 216) == (82, 493, 358, 537, 277, 616)
    # E (三个数目不进位)
    assert (3 + 54 + 342, 15 + 4 + 430, 342 + 36 + 1, 163 + 25 + 301, 402 + 36 + 341, 213 + 323 + 422) == (399, 449, 379, 489, 779, 958)
    # F (三个数目进位)
    assert (3 + 29 + 343, 32 + 18 + 437, 64 + 130 + 475, 243 + 152 + 392, 93 + 28 + 713, 143 + 286 + 475) == (375, 487, 669, 787, 834, 904)
    # G (找出空格数目)
    assert (379 - 32 - 126, 898 - 203 - 412, 732 - 148 - 194, 903 - 216 - 602) == (221, 283, 390, 85)
    # H (应用题)
    assert (129 + 260, 425 + 178, 245 + 245 + 45, 105 + 95 + 268) == (389, 603, 535, 468)
    # I (选择题 1-10)
    assert 25 + 413 == 438
    assert 445 + 450 == 895
    assert 214 + 343 == 557
    assert 595 - 304 == 291
    assert max(452 + 45 + 215, 309 + 245 + 93, 39 + 274 + 534, 78 + 98 + 699) == 78 + 98 + 699 == 875
    assert 48 + 278 + 309 == 635
    assert 615 - 63 - 219 == 333
    assert 240 + 385 == 625
    assert 108 + 245 + 354 == 707
    assert 245 + 305 + 125 == 675

    # --- Module 2: 练习 2 (Slides 07-10, Answer Key Slide 15_2) ---
    assert (415 + 50, 626 + 300, 513 + 270) == (465, 926, 783)
    assert (96 + 156, 217 + 588, 280 + 60, 596 + 163) == (252, 805, 340, 759)
    assert (359 + 323 + 318, 56 + 223 + 283, 475 + 203 + 121, 96 + 654 + 144, 115 + 209 + 476) == (1000, 562, 799, 894, 800)
    assert 89 + 427 == 227 + 289 == 516
    assert 380 + 200 == 488 + 92 == 580
    assert 229 + 618 == 778 + 69 == 847
    assert 427 + 167 == 332 + 262 == 594
    assert (680 - 380, 735 - 525, 680 - 329, 850 - 200 - 450, 502 - 69 - 313, 605 - 206 - 152, 516 + 105 + 229) == (300, 210, 351, 200, 120, 247, 850)
    assert (169 + 219, 205 + 367 + 98) == (388, 670)
    assert (128 + 365 + 210, 168 + 375, 214 + 411 + 375, 42 + 171 + 226) == (703, 543, 1000, 439)

    # --- Module 3: 第 2 课 (Slides 11-14, Answer Key Slide 16) ---
    assert (264 + 9, 307 + 122, 136 + 52, 409 + 80, 124 + 132) == (273, 429, 188, 489, 256)
    assert (315 + 234, 208 + 194, 72 + 254 + 315, 135 + 211 + 83) == (549, 402, 641, 429)
    assert (73 + 105, 112 + 88, 138 + 27, 276 + 352, 450 + 450) == (178, 200, 165, 628, 900)
    assert (240 + 150 + 180, 85 + 130 + 65, 156 + 35 + 8, 378 + 378 + 105) == (570, 280, 199, 861)

    # --- Schema & integrity assertions ---
    assert len(PAGES) == 13
    assert [p["page"] for p in PAGES] == list(range(1, 14))
    mod_pages = [pg for m in META["modules"] for pg in m["pages"]]
    assert mod_pages == list(range(1, 14))

    seen_ids = set()
    allowed_types = {
        "number", "text", "choice", "sequence", "order", "multi_number",
        "place_analysis", "value_analysis", "equation_unknown",
        "choice_and_proof", "range_number", "range_set",
    }
    for p in PAGES:
        for s in p["sections"]:
            for q in s["questions"]:
                qid = q["id"]
                assert qid.startswith("s2t21-"), f"Bad prefix: {qid}"
                assert qid not in seen_ids, f"Duplicate id: {qid}"
                seen_ids.add(qid)
                assert q["type"] in allowed_types, f"Unsupported type: {q['type']}"
                if q["type"] == "choice":
                    assert q["answer"] in q["options"], f"Choice answer not in options: {qid}"

    total_q = len(seen_ids)
    assert total_q == 100
    print(f"[OK] S2 MM V1 Topic 2.1 verified: {len(PAGES)} pages, {total_q} interactive questions!")


if __name__ == "__main__":
    verify()
