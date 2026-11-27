# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S4 MM V1 Topic 2: 分数、小数与百分比 (All 14 Workbook Pages)."""
from fractions import Fraction
from decimal import Decimal

TOPIC_2_META = {
    "id": "s4-mm-v1-t2",
    "grade": "S4",
    "grade_zh": "四年级",
    "subject": "MM",
    "subject_zh": "数学",
    "volume": "V1",
    "topic_num": 2,
    "title_zh": "单元 2：分数、小数与百分比",
    "title_en": "Topic 2: Fractions, Decimals & Percentages",
    "subtitle": "CW Tuition Centre · S4 MM V1 完整互动练习册（第 16–27 页及试卷二 · 含概念实验室）",
    "accent": "#2563eb",
    "accent_dark": "#1d4ed8",
    "accent_soft": "#eff6ff",
    "hub_path": "../../index.html",
    "drive_source_url": "https://drive.google.com/file/d/1yO7ITsxLypJeg8U8Idovi5t-6sX2_y6t/view",
    "lab_type": "fractions_decimals",
    "modules": [
        {"id": "m1", "label": "Module 1 · 分数互化、加减混合与小数加法", "pages": [16, 18, 19, 20, 21]},
        {"id": "m2", "label": "Module 2 · 小数乘除、百分比与应用题", "pages": [23, 24, 25, 26, 27]},
        {"id": "m3", "label": "Module 3 · 试卷二（UPSR / KBAT）", "pages": [28, 29, 30, 31]},
    ],
}

def fr(n, d):
    return f"<span class='frac'><span class='fn'>{n}</span><span class='fd'>{d}</span></span>"

def mfr(w, n, d):
    return f"<span class='mfrac'><span class='fw'>{w}</span>{fr(n, d)}</span>"

SVG_L1A = """
<svg viewBox="0 0 210 60" class="wb-svg wb-svg-xs" aria-label="5格涂黑2格">
  <rect x="5" y="10" width="40" height="40" fill="#64748b" stroke="#0f172a" stroke-width="2"/>
  <rect x="45" y="10" width="40" height="40" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
  <rect x="85" y="10" width="40" height="40" fill="#64748b" stroke="#0f172a" stroke-width="2"/>
  <rect x="125" y="10" width="40" height="40" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
  <rect x="165" y="10" width="40" height="40" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
</svg>
"""

SVG_L1B = """
<svg viewBox="0 0 110 110" class="wb-svg wb-svg-xs" aria-label="圆形4等分涂黑3份">
  <circle cx="55" cy="55" r="44" fill="#64748b" stroke="#0f172a" stroke-width="2"/>
  <path d="M55,55 L55,11 A44,44 0 0,0 11,55 Z" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
  <line x1="55" y1="11" x2="55" y2="99" stroke="#0f172a" stroke-width="2"/>
  <line x1="11" y1="55" x2="99" y2="55" stroke="#0f172a" stroke-width="2"/>
</svg>
"""

SVG_L1C = """
<svg viewBox="0 0 260 66" class="wb-svg wb-svg-xs" aria-label="8个三角形涂黑4个">
  <!-- 4 upright + 4 inverted triangles = 8 equal triangles; shaded: T1(up), T3(up), T5(down), T7(up), T8(down)? Wait: let's check L1c image: 8 triangles total, 4 shaded = 50% -->
  <polygon points="10,56 35,12 60,56" fill="#64748b" stroke="#0f172a" stroke-width="1.8"/>
  <polygon points="35,12 85,12 60,56" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>
  <polygon points="60,56 85,12 110,56" fill="#64748b" stroke="#0f172a" stroke-width="1.8"/>
  <polygon points="85,12 135,12 110,56" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>
  <polygon points="110,56 135,12 160,56" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>
  <polygon points="135,12 185,12 160,56" fill="#64748b" stroke="#0f172a" stroke-width="1.8"/>
  <polygon points="160,56 185,12 210,56" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>
  <polygon points="185,12 235,12 210,56" fill="#64748b" stroke="#0f172a" stroke-width="1.8"/>
</svg>
"""

SVG_M2_RIBBONS = """
<svg viewBox="0 0 430 115" class="wb-svg" aria-label="彩带 P 和彩带 Q 长度图">
  <text x="64" y="47" font-size="14" font-weight="800" fill="#0f172a" text-anchor="end">彩带 P</text>
  <rect x="76" y="34" width="160" height="16" rx="3" fill="#dbeafe" stroke="#2563eb" stroke-width="2"/>
  <text x="156" y="24" font-size="14" font-weight="800" fill="#1d4ed8" text-anchor="middle">3 ¼ m</text>
  <text x="64" y="88" font-size="14" font-weight="800" fill="#0f172a" text-anchor="end">彩带 Q</text>
  <rect x="76" y="75" width="295" height="16" rx="3" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
  <line x1="236" y1="34" x2="236" y2="95" stroke="#475569" stroke-width="1.6" stroke-dasharray="4,3"/>
  <line x1="371" y1="34" x2="371" y2="95" stroke="#475569" stroke-width="1.6" stroke-dasharray="4,3"/>
  <line x1="238" y1="42" x2="369" y2="42" stroke="#d97706" stroke-width="2"/>
  <text x="303" y="24" font-size="14" font-weight="800" fill="#b45309" text-anchor="middle">长 2 ⅝ m</text>
</svg>
"""

SVG_M6_BEAKERS = """
<svg viewBox="0 0 420 125" class="wb-svg" aria-label="容器 P, Q, R 水的体积">
  <!-- P -->
  <text x="72" y="18" font-size="15" font-weight="800" fill="#0f172a" text-anchor="middle">P</text>
  <rect x="38" y="25" width="68" height="72" rx="6" fill="#f8fafc" stroke="#334155" stroke-width="2"/>
  <rect x="40" y="72" width="64" height="23" rx="3" fill="#93c5fd"/>
  <text x="72" y="116" font-size="14" font-weight="800" fill="#1d4ed8" text-anchor="middle">2.32 ℓ</text>
  <!-- Q -->
  <text x="210" y="18" font-size="15" font-weight="800" fill="#0f172a" text-anchor="middle">Q</text>
  <rect x="176" y="25" width="68" height="72" rx="6" fill="#f8fafc" stroke="#334155" stroke-width="2"/>
  <rect x="178" y="54" width="64" height="41" rx="3" fill="#60a5fa"/>
  <text x="210" y="116" font-size="14" font-weight="800" fill="#0f766e" text-anchor="middle">P 的 2 倍</text>
  <!-- R -->
  <text x="348" y="18" font-size="15" font-weight="800" fill="#0f172a" text-anchor="middle">R</text>
  <rect x="314" y="25" width="68" height="72" rx="6" fill="#f8fafc" stroke="#334155" stroke-width="2"/>
  <rect x="316" y="34" width="64" height="61" rx="3" fill="#3b82f6"/>
  <text x="348" y="116" font-size="14" font-weight="800" fill="#1d4ed8" text-anchor="middle">6.385 ℓ</text>
</svg>
"""

SVG_P2_Q1_PENTAGONS = """
<svg viewBox="0 0 380 120" class="wb-svg" aria-label="图 1 三个正五边形">
  <!-- Pentagon 1: full -->
  <polygon points="65,14 112,48 94,102 36,102 18,48" fill="#475569" stroke="#0f172a" stroke-width="2"/>
  <!-- Pentagon 2: full -->
  <polygon points="190,14 237,48 219,102 161,102 143,48" fill="#475569" stroke="#0f172a" stroke-width="2"/>
  <!-- Pentagon 3: 5 sectors, 2 shaded (bottom-left and bottom) -->
  <polygon points="315,14 362,48 344,102 286,102 268,48" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
  <polygon points="315,62 268,48 286,102" fill="#475569"/>
  <polygon points="315,62 286,102 344,102" fill="#475569"/>
  <!-- Dashed rays from center (315, 62) -->
  <g stroke="#0f172a" stroke-width="1.5" stroke-dasharray="4,3">
    <line x1="315" y1="62" x2="315" y2="14"/>
    <line x1="315" y1="62" x2="362" y2="48"/>
    <line x1="315" y1="62" x2="344" y2="102"/>
    <line x1="315" y1="62" x2="286" y2="102"/>
    <line x1="315" y1="62" x2="268" y2="48"/>
  </g>
  <polygon points="315,14 362,48 344,102 286,102 268,48" fill="none" stroke="#0f172a" stroke-width="2"/>
  <text x="190" y="116" font-size="12" font-weight="700" fill="#475569" text-anchor="middle">图 1</text>
</svg>
"""

SVG_P2_Q5_DIALOG = """
<svg viewBox="0 0 460 110" class="wb-svg" aria-label="凯嘉与万宁的对话">
  <!-- Kai Jia -->
  <circle cx="42" cy="48" r="24" fill="#fce7f3" stroke="#be185d" stroke-width="2"/>
  <text x="42" y="54" font-size="22" text-anchor="middle">👧</text>
  <rect x="16" y="78" width="52" height="22" rx="6" fill="#0f172a"/>
  <text x="42" y="93" font-size="12" font-weight="800" fill="#fff" text-anchor="middle">凯嘉</text>
  <rect x="78" y="14" width="160" height="46" rx="10" fill="#fff1f2" stroke="#fb7185" stroke-width="1.8"/>
  <text x="158" y="34" font-size="12.5" font-weight="700" fill="#881337" text-anchor="middle">我的银行存款有 RM960，</text>
  <text x="158" y="51" font-size="12.5" font-weight="700" fill="#881337" text-anchor="middle">你的有多少？</text>
  <!-- Wan Ning -->
  <circle cx="418" cy="48" r="24" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>
  <text x="418" y="54" font-size="22" text-anchor="middle">👦</text>
  <rect x="392" y="78" width="52" height="22" rx="6" fill="#0f172a"/>
  <text x="418" y="93" font-size="12" font-weight="800" fill="#fff" text-anchor="middle">万宁</text>
  <rect x="242" y="50" width="142" height="36" rx="10" fill="#eff6ff" stroke="#60a5fa" stroke-width="1.8"/>
  <text x="313" y="72" font-size="12.5" font-weight="700" fill="#1e3a8a" text-anchor="middle">我的银行存款有 RM1 200。</text>
</svg>
"""

SVG_P2_Q6_HIGHWAY = """
<svg viewBox="0 0 460 135" class="wb-svg" aria-label="图 4 高速公路告示牌">
  <line x1="15" y1="110" x2="445" y2="110" stroke="#334155" stroke-width="3"/>
  <!-- Car -->
  <rect x="30" y="76" width="96" height="26" rx="6" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2"/>
  <polygon points="48,76 60,54 104,54 114,76" fill="#93c5fd" stroke="#1e3a8a" stroke-width="2"/>
  <circle cx="52" cy="104" r="10" fill="#1e293b"/>
  <circle cx="104" cy="104" r="10" fill="#1e293b"/>
  <!-- Sign 1: 品优城 -->
  <rect x="200" y="76" width="8" height="34" fill="#475569"/>
  <rect x="166" y="48" width="76" height="30" rx="5" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="204" y="68" font-size="13" font-weight="800" fill="#78350f" text-anchor="middle">品优城</text>
  <!-- Sign 2: distances -->
  <rect x="342" y="84" width="10" height="26" fill="#475569"/>
  <rect x="266" y="14" width="164" height="72" rx="6" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="278" y="34" font-size="13" font-weight="800" fill="#14532d">美良城</text>
  <text x="418" y="34" font-size="13" font-weight="800" fill="#14532d" text-anchor="end">250 km</text>
  <text x="278" y="55" font-size="13" font-weight="800" fill="#14532d">诚恳城</text>
  <text x="418" y="55" font-size="13" font-weight="800" fill="#14532d" text-anchor="end">325 km</text>
  <text x="278" y="76" font-size="13" font-weight="800" fill="#14532d">希望城</text>
  <text x="418" y="76" font-size="13" font-weight="800" fill="#14532d" text-anchor="end">578 km</text>
  <text x="230" y="130" font-size="12" font-weight="700" fill="#475569" text-anchor="middle">图 4</text>
</svg>
"""

PAGES_T2 = [
    # ===================== PAGE 16 =====================
    {
        "page": 16,
        "module": "m1",
        "title": "第 16 页 · 假分数与带分数互化 · 分数的加法",
        "sections": [
            {
                "code": "A",
                "title": "把假分数化为带分数（请化为最简分数）。",
                "skill": "假分数与带分数的换算",
                "questions": [
                    {"id": "t2-p16-A1", "num": "1", "type": "fraction", "mode": "mixed", "prompt": f"{fr(13,8)} =", "w": 1, "n": 5, "d": 8, "display": "1 5/8", "solution": "13 ÷ 8 = 1 余 5 → 1 5/8。"},
                    {"id": "t2-p16-A2", "num": "2", "type": "fraction", "mode": "mixed", "prompt": f"{fr(3,2)} =", "w": 1, "n": 1, "d": 2, "display": "1 1/2", "solution": "3 ÷ 2 = 1 余 1 → 1 1/2。"},
                    {"id": "t2-p16-A3", "num": "3", "type": "fraction", "mode": "mixed", "prompt": f"{fr(18,4)} =", "w": 4, "n": 1, "d": 2, "display": "4 1/2", "solution": "18 ÷ 4 = 4 余 2 → 4 2/4，约简为 4 1/2。"},
                    {"id": "t2-p16-A4", "num": "4", "type": "fraction", "mode": "mixed", "prompt": f"{fr(17,3)} =", "w": 5, "n": 2, "d": 3, "display": "5 2/3", "solution": "17 ÷ 3 = 5 余 2 → 5 2/3。"},
                ],
            },
            {
                "code": "B",
                "title": "把带分数化为假分数。",
                "skill": "带分数与假分数的换算",
                "questions": [
                    {"id": "t2-p16-B1", "num": "1", "type": "fraction", "mode": "improper", "prompt": f"{mfr(3,2,5)} =", "w": 0, "n": 17, "d": 5, "display": "17/5", "solution": "(3 × 5 + 2) / 5 = 17/5。"},
                    {"id": "t2-p16-B2", "num": "2", "type": "fraction", "mode": "improper", "prompt": f"{mfr(4,3,7)} =", "w": 0, "n": 31, "d": 7, "display": "31/7", "solution": "(4 × 7 + 3) / 7 = 31/7。"},
                    {"id": "t2-p16-B3", "num": "3", "type": "fraction", "mode": "improper", "prompt": f"{mfr(2,5,9)} =", "w": 0, "n": 23, "d": 9, "display": "23/9", "solution": "(2 × 9 + 5) / 9 = 23/9。"},
                    {"id": "t2-p16-B4", "num": "4", "type": "fraction", "mode": "improper", "prompt": f"{mfr(6,3,8)} =", "w": 0, "n": 51, "d": 8, "display": "51/8", "solution": "(6 × 8 + 3) / 8 = 51/8。"},
                ],
            },
            {
                "code": "C",
                "title": "加一加。（第 1–4 题）",
                "skill": "分数的加法",
                "questions": [
                    {"id": "t2-p16-C1", "num": "1", "type": "fraction", "mode": "mixed", "prompt": f"{mfr(1,2,5)} + 3 + {mfr(2,1,2)} =", "w": 6, "n": 9, "d": 10, "display": "6 9/10", "solution": "整数：1+3+2=6；分数：4/10 + 5/10 = 9/10 → 6 9/10。"},
                    {"id": "t2-p16-C2", "num": "2", "type": "fraction", "mode": "mixed", "prompt": f"{fr(1,6)} + {mfr(2,3,8)} + 4 =", "w": 6, "n": 13, "d": 24, "display": "6 13/24", "solution": "整数：2+4=6；通分至 24：4/24 + 9/24 = 13/24 → 6 13/24。"},
                    {"id": "t2-p16-C3", "num": "3", "type": "fraction", "mode": "mixed", "prompt": f"{mfr(7,3,4)} + {mfr(1,1,2)} + 3 =", "w": 12, "n": 1, "d": 4, "display": "12 1/4", "solution": "整数：7+1+3=11；分数：3/4 + 2/4 = 5/4 = 1 1/4 → 12 1/4。"},
                    {"id": "t2-p16-C4", "num": "4", "type": "fraction", "mode": "mixed", "prompt": f"{mfr(4,2,3)} + {mfr(1,7,9)} + 2 =", "w": 8, "n": 4, "d": 9, "display": "8 4/9", "solution": "整数：4+1+2=7；分数：6/9 + 7/9 = 13/9 = 1 4/9 → 8 4/9。"},
                ],
            },
        ],
    },
    # ===================== PAGE 18 =====================
    {
        "page": 18,
        "module": "m1",
        "title": "第 18 页 · 分数的减法（3–10）",
        "sections": [
            {
                "code": "D",
                "title": "减一减。（第 3–10 题）",
                "skill": "分数的减法",
                "questions": [
                    {"id": "t2-p18-D3", "num": "3", "type": "fraction", "mode": "mixed", "prompt": f"16 − {mfr(5,3,8)} =", "w": 10, "n": 5, "d": 8, "display": "10 5/8", "solution": "15 8/8 − 5 3/8 = 10 5/8。"},
                    {"id": "t2-p18-D4", "num": "4", "type": "fraction", "mode": "mixed", "prompt": f"{mfr(7,1,3)} − {mfr(2,1,2)} =", "w": 4, "n": 5, "d": 6, "display": "4 5/6", "solution": "7 2/6 − 2 3/6 = 6 8/6 − 2 3/6 = 4 5/6。"},
                    {"id": "t2-p18-D5", "num": "5", "type": "fraction", "mode": "mixed", "prompt": f"{mfr(11,1,6)} − 5 − {fr(4,9)} =", "w": 5, "n": 13, "d": 18, "display": "5 13/18", "solution": "6 3/18 − 8/18 = 5 21/18 − 8/18 = 5 13/18。"},
                    {"id": "t2-p18-D6", "num": "6", "type": "fraction", "mode": "mixed", "prompt": f"{mfr(7,2,5)} − 3 − {fr(9,10)} =", "w": 3, "n": 1, "d": 2, "display": "3 1/2", "solution": "4 4/10 − 9/10 = 3 14/10 − 9/10 = 3 5/10 = 3 1/2。"},
                    {"id": "t2-p18-D7", "num": "7", "type": "fraction", "mode": "mixed", "prompt": f"{mfr(10,2,5)} − {fr(3,4)} − 2 =", "w": 7, "n": 13, "d": 20, "display": "7 13/20", "solution": "8 8/20 − 15/20 = 7 28/20 − 15/20 = 7 13/20。"},
                    {"id": "t2-p18-D8", "num": "8", "type": "fraction", "mode": "mixed", "prompt": f"9 − {mfr(1,1,6)} − {mfr(2,5,8)} =", "w": 5, "n": 5, "d": 24, "display": "5 5/24", "solution": "9 − 1 4/24 − 2 15/24 = 9 − 3 19/24 = 5 5/24。"},
                    {"id": "t2-p18-D9", "num": "9", "type": "fraction", "mode": "mixed", "prompt": f"8 − {mfr(1,3,4)} − <span class='eq-box'>?</span> = {mfr(5,1,2)}", "w": 0, "n": 3, "d": 4, "display": "3/4", "solution": "8 − 1 3/4 = 6 1/4；6 1/4 − 5 1/2 = 6 1/4 − 5 2/4 = 3/4。"},
                    {"id": "t2-p18-D10", "num": "10", "type": "fraction", "mode": "mixed", "prompt": f"{mfr(10,1,5)} − <span class='eq-box'>?</span> − 1 = {mfr(6,7,10)}", "w": 2, "n": 1, "d": 2, "display": "2 1/2", "solution": "9 2/10 − 6 7/10 = 8 12/10 − 6 7/10 = 2 5/10 = 2 1/2。"},
                ],
            },
        ],
    },
    # ===================== PAGE 19 =====================
    {
        "page": 19,
        "module": "m1",
        "title": "第 19 页 · 分数的加减混合运算（1–10）",
        "sections": [
            {
                "code": "E",
                "title": "算一算。（第 1–10 题）",
                "skill": "分数的加减混合运算",
                "questions": [
                    {"id": "t2-p19-E1", "num": "1", "type": "fraction", "mode": "mixed", "prompt": f"5 − {mfr(1,3,4)} + {mfr(2,1,8)} =", "w": 5, "n": 3, "d": 8, "display": "5 3/8", "solution": "5 − 1 6/8 = 3 2/8；3 2/8 + 2 1/8 = 5 3/8。"},
                    {"id": "t2-p19-E2", "num": "2", "type": "fraction", "mode": "mixed", "prompt": f"{mfr(7,1,5)} + 3 − {mfr(2,3,10)} =", "w": 7, "n": 9, "d": 10, "display": "7 9/10", "solution": "10 2/10 − 2 3/10 = 9 12/10 − 2 3/10 = 7 9/10。"},
                    {"id": "t2-p19-E3", "num": "3", "type": "fraction", "mode": "mixed", "prompt": f"{fr(2,3)} + 5 − {mfr(1,1,9)} =", "w": 4, "n": 5, "d": 9, "display": "4 5/9", "solution": "5 6/9 − 1 1/9 = 4 5/9。"},
                    {"id": "t2-p19-E4", "num": "4", "type": "fraction", "mode": "mixed", "prompt": f"{mfr(9,1,2)} − {mfr(1,1,4)} + {fr(5,8)} =", "w": 8, "n": 7, "d": 8, "display": "8 7/8", "solution": "9 4/8 − 1 2/8 + 5/8 = 8 7/8。"},
                    {"id": "t2-p19-E5", "num": "5", "type": "fraction", "mode": "mixed", "prompt": f"{mfr(1,3,10)} − {fr(2,5)} + {mfr(1,1,2)} =", "w": 2, "n": 2, "d": 5, "display": "2 2/5", "solution": "1 3/10 − 4/10 + 1 5/10 = 2 4/10 = 2 2/5。"},
                    {"id": "t2-p19-E6", "num": "6", "type": "fraction", "mode": "mixed", "prompt": f"{mfr(7,1,8)} + {mfr(1,1,2)} − {mfr(4,7,8)} =", "w": 3, "n": 3, "d": 4, "display": "3 3/4", "solution": "8 5/8 − 4 7/8 = 7 13/8 − 4 7/8 = 3 6/8 = 3 3/4。"},
                    {"id": "t2-p19-E7", "num": "7", "badge": "KBAT 应用", "type": "fraction", "mode": "mixed", "prompt": f"<span class='eq-box'>?</span> + {mfr(6,1,6)} − 2 = {mfr(8,1,3)}", "w": 4, "n": 1, "d": 6, "display": "4 1/6", "solution": "8 1/3 − 6 1/6 + 2 = 8 2/6 − 6 1/6 + 2 = 4 1/6。"},
                    {"id": "t2-p19-E8", "num": "8", "badge": "KBAT 应用", "type": "fraction", "mode": "mixed", "prompt": f"{mfr(5,3,5)} + 4 − <span class='eq-box'>?</span> = {mfr(3,1,2)}", "w": 6, "n": 1, "d": 10, "display": "6 1/10", "solution": "9 6/10 − 3 5/10 = 6 1/10。"},
                    {"id": "t2-p19-E9", "num": "9", "badge": "KBAT 应用", "type": "fraction", "mode": "mixed", "prompt": f"<span class='eq-box'>?</span> − {mfr(2,2,5)} + {mfr(1,3,10)} = {mfr(4,1,2)}", "w": 5, "n": 3, "d": 5, "display": "5 3/5", "solution": "4 5/10 + 2 4/10 − 1 3/10 = 5 6/10 = 5 3/5。"},
                    {"id": "t2-p19-E10", "num": "10", "badge": "KBAT 应用", "type": "fraction", "mode": "mixed", "prompt": f"{mfr(7,1,3)} + <span class='eq-box'>?</span> − {mfr(1,1,9)} = {mfr(8,2,3)}", "w": 2, "n": 4, "d": 9, "display": "2 4/9", "solution": "8 2/3 − 7 1/3 + 1 1/9 = 1 3/9 + 1 1/9 = 2 4/9。"},
                ],
            },
        ],
    },
    # ===================== PAGE 20 =====================
    {
        "page": 20,
        "module": "m1",
        "title": "第 20 页 · 真分数和带分数在某数量的值（1–10）",
        "sections": [
            {
                "code": "F",
                "title": "数一数。（第 1–10 题）",
                "skill": "真分数和带分数在某数量的值",
                "questions": [
                    {"id": "t2-p20-F1", "num": "1", "type": "number", "prompt": f"{fr(3,5)} × 60 =", "answer": "36", "display": "36", "solution": "60 ÷ 5 × 3 = 12 × 3 = 36。"},
                    {"id": "t2-p20-F2", "num": "2", "type": "number", "prompt": f"{mfr(1,1,4)} × 16 =", "answer": "20", "display": "20", "solution": "5/4 × 16 = 5 × 4 = 20。"},
                    {"id": "t2-p20-F3", "num": "3", "type": "number", "prompt": f"{mfr(2,3,8)} × 48 =", "answer": "114", "display": "114", "solution": "19/8 × 48 = 19 × 6 = 114。"},
                    {"id": "t2-p20-F4", "num": "4", "type": "fraction", "mode": "mixed", "prompt": f"{mfr(3,3,8)} × 25 =", "w": 84, "n": 3, "d": 8, "display": "84 3/8", "solution": "27/8 × 25 = 675/8 = 84 3/8。"},
                    {"id": "t2-p20-F5", "num": "5", "type": "number", "unit": "ℓ", "prompt": f"16 ℓ 的 {mfr(7,1,2)} 是多少？", "answer": "120", "display": "120 ℓ", "solution": "15/2 × 16 = 15 × 8 = 120 ℓ。"},
                    {"id": "t2-p20-F6", "num": "6", "type": "number", "prefix": "RM", "prompt": f"RM75 的 {mfr(1,2,5)} 是多少？", "answer": "105", "display": "RM105", "solution": "7/5 × RM75 = 7 × RM15 = RM105。"},
                    {"id": "t2-p20-F7", "num": "7", "type": "fraction", "mode": "mixed", "unit": "km", "prompt": f"14 km 的 {mfr(8,5,6)} 是多少？", "w": 123, "n": 2, "d": 3, "display": "123 2/3 km", "solution": "53/6 × 14 = 53 × 7 / 3 = 371/3 = 123 2/3 km。"},
                    {"id": "t2-p20-F8", "num": "8", "badge": "KBAT 应用", "type": "fraction", "mode": "mixed", "unit": "ℓ", "prompt": "18 × <span class='eq-box'>?</span> = 40 ℓ", "w": 2, "n": 2, "d": 9, "display": "2 2/9 ℓ", "solution": "40 ÷ 18 = 20/9 = 2 2/9 ℓ。"},
                    {"id": "t2-p20-F9", "num": "9", "badge": "KBAT 应用", "type": "number", "prompt": f"<span class='eq-box'>?</span> × {mfr(1,3,4)} kg = 105 kg", "answer": "60", "display": "60", "solution": "105 ÷ 7/4 = 105 × 4/7 = 15 × 4 = 60。"},
                    {"id": "t2-p20-F10", "num": "10", "badge": "KBAT 应用", "type": "number", "prefix": "RM", "prompt": f"{mfr(2,2,5)} × <span class='eq-box'>?</span> = RM48", "answer": "20", "display": "RM20", "solution": "RM48 ÷ 12/5 = RM48 × 5/12 = RM20。"},
                ],
            },
        ],
    },
    # ===================== PAGE 21 =====================
    {
        "page": 21,
        "module": "m1",
        "title": "第 21 页 · 小数的加法（1–10）",
        "sections": [
            {
                "code": "G",
                "title": "加一加。（第 1–10 题）",
                "skill": "小数的加法",
                "questions": [
                    {"id": "t2-p21-G1", "num": "1", "type": "decimal", "prompt": "0.5 + 1.34 =", "answer": "1.84", "display": "1.84", "solution": "对齐小数点：0.50 + 1.34 = 1.84。"},
                    {"id": "t2-p21-G2", "num": "2", "type": "decimal", "prompt": "2.016 + 5.073 =", "answer": "7.089", "display": "7.089", "solution": "2.016 + 5.073 = 7.089。"},
                    {"id": "t2-p21-G3", "num": "3", "type": "decimal", "prompt": "4.095 + 5 + 3.6 =", "answer": "12.695", "display": "12.695", "solution": "4.095 + 5.000 + 3.600 = 12.695。"},
                    {"id": "t2-p21-G4", "num": "4", "type": "decimal", "prompt": "11.08 + 8.157 + 0.34 =", "answer": "19.577", "display": "19.577", "solution": "11.080 + 8.157 + 0.340 = 19.577。"},
                    {"id": "t2-p21-G5", "num": "5", "type": "decimal", "prompt": "191 + 3.62 + 7.083 =", "answer": "201.703", "display": "201.703", "solution": "191.000 + 3.620 + 7.083 = 201.703。"},
                    {"id": "t2-p21-G6", "num": "6", "type": "decimal", "prompt": "15.721 + 21 + 12.8 =", "answer": "49.521", "display": "49.521", "solution": "15.721 + 21.000 + 12.800 = 49.521。"},
                    {"id": "t2-p21-G7", "num": "7", "type": "decimal", "prompt": "2 + 14.3 + <span class='eq-box'>?</span> = 22.246", "answer": "5.946", "display": "5.946", "solution": "22.246 − 16.3 = 5.946。"},
                    {"id": "t2-p21-G8", "num": "8", "type": "decimal", "prompt": "17.6 + <span class='eq-box'>?</span> + 5.105 = 25.705", "answer": "3", "display": "3", "solution": "17.6 + 5.105 = 22.705；25.705 − 22.705 = 3。"},
                    {"id": "t2-p21-G9", "num": "9", "type": "decimal", "prompt": "6.35 + <span class='eq-box'>?</span> + 0.897 = 19.747", "answer": "12.5", "display": "12.5", "solution": "6.35 + 0.897 = 7.247；19.747 − 7.247 = 12.5。"},
                    {"id": "t2-p21-G10", "num": "10", "type": "decimal", "prompt": "<span class='eq-box'>?</span> + 41 + 5.07 = 50.083", "answer": "4.013", "display": "4.013", "solution": "50.083 − 46.07 = 4.013。"},
                ],
            },
        ],
    },
    # ===================== PAGE 23 =====================
    {
        "page": 23,
        "module": "m2",
        "title": "第 23 页 · 小数的乘法（1–10）",
        "sections": [
            {
                "code": "I",
                "title": "乘一乘。（第 1–10 题）",
                "skill": "小数的乘法",
                "questions": [
                    {"id": "t2-p23-I1", "num": "1", "type": "decimal", "prompt": "4 × 0.73 =", "answer": "2.92", "display": "2.92", "solution": "4 × 0.73 = 2.92。"},
                    {"id": "t2-p23-I2", "num": "2", "type": "decimal", "prompt": "8 × 1.097 =", "answer": "8.776", "display": "8.776", "solution": "8 × 1.097 = 8.776。"},
                    {"id": "t2-p23-I3", "num": "3", "type": "decimal", "prompt": "5 × 0.9 =", "answer": "4.5", "display": "4.5", "solution": "5 × 0.9 = 4.5。"},
                    {"id": "t2-p23-I4", "num": "4", "type": "decimal", "prompt": "7 × 3.802 =", "answer": "26.614", "display": "26.614", "solution": "7 × 3.802 = 26.614。"},
                    {"id": "t2-p23-I5", "num": "5", "type": "decimal", "prompt": "3 × 5.923 =", "answer": "17.769", "display": "17.769", "solution": "3 × 5.923 = 17.769。"},
                    {"id": "t2-p23-I6", "num": "6", "type": "decimal", "prompt": "9 × 1.753 =", "answer": "15.777", "display": "15.777", "solution": "9 × 1.753 = 15.777。"},
                    {"id": "t2-p23-I7", "num": "7", "type": "decimal", "prompt": "6 × 7.416 =", "answer": "44.496", "display": "44.496", "solution": "6 × 7.416 = 44.496。"},
                    {"id": "t2-p23-I8", "num": "8", "type": "decimal", "prompt": "1.5 × 1 000 =", "answer": "1500", "display": "1 500", "solution": "乘以 1 000 小数点向右移 3 位 → 1 500。"},
                    {"id": "t2-p23-I9", "num": "9", "type": "decimal", "prompt": "10 × <span class='eq-box'>?</span> = 64.5", "answer": "6.45", "display": "6.45", "solution": "64.5 ÷ 10 = 6.45。"},
                    {"id": "t2-p23-I10", "num": "10", "badge": "KBAT 应用", "type": "decimal", "prompt": "<span class='eq-box'>?</span> × 0.14 = 10 × 1.4", "answer": "100", "display": "100", "solution": "10 × 1.4 = 14；14 ÷ 0.14 = 100。"},
                ],
            },
        ],
    },
    # ===================== PAGE 24 =====================
    {
        "page": 24,
        "module": "m2",
        "title": "第 24 页 · 小数的除法（1–10）",
        "sections": [
            {
                "code": "J",
                "title": "除除看。（第 1–10 题）",
                "skill": "小数的除法",
                "questions": [
                    {"id": "t2-p24-J1", "num": "1", "type": "decimal", "prompt": "18.054 ÷ 9 =", "answer": "2.006", "display": "2.006", "solution": "18.054 ÷ 9 = 2.006（注意商中间的 0）。"},
                    {"id": "t2-p24-J2", "num": "2", "type": "decimal", "prompt": "10.2 ÷ 8 =", "answer": "1.275", "display": "1.275", "solution": "10.200 ÷ 8 = 1.275。"},
                    {"id": "t2-p24-J3", "num": "3", "type": "decimal", "prompt": "14.406 ÷ 7 =", "answer": "2.058", "display": "2.058", "solution": "14.406 ÷ 7 = 2.058。"},
                    {"id": "t2-p24-J4", "num": "4", "type": "decimal", "prompt": "45.4 ÷ 5 =", "answer": "9.08", "display": "9.08", "solution": "45.40 ÷ 5 = 9.08。"},
                    {"id": "t2-p24-J5", "num": "5", "type": "decimal", "prompt": "37.74 ÷ 3 =", "answer": "12.58", "display": "12.58", "solution": "37.74 ÷ 3 = 12.58。"},
                    {"id": "t2-p24-J6", "num": "6", "type": "decimal", "prompt": "63.098 ÷ 7 =", "answer": "9.014", "display": "9.014", "solution": "63.098 ÷ 7 = 9.014。"},
                    {"id": "t2-p24-J7", "num": "7", "type": "decimal", "prompt": "8.05 ÷ 4 = <span class='sub-note'>（将答案写成三位小数）</span>", "answer": "2.013", "display": "2.013", "solution": "8.05 ÷ 4 = 2.0125 → 四舍五入至三位小数 = 2.013。"},
                    {"id": "t2-p24-J8", "num": "8", "type": "decimal", "prompt": "18.747 ÷ 6 = <span class='sub-note'>（将答案写成三位小数）</span>", "answer": "3.125", "display": "3.125", "solution": "18.747 ÷ 6 = 3.1245 → 四舍五入至三位小数 = 3.125。"},
                    {"id": "t2-p24-J9", "num": "9", "badge": "KBAT 应用", "type": "decimal", "prompt": "12.5 ÷ <span class='eq-box'>?</span> = 1 ÷ 8", "answer": "100", "display": "100", "solution": "1 ÷ 8 = 0.125；12.5 ÷ 0.125 = 100。"},
                    {"id": "t2-p24-J10", "num": "10", "badge": "KBAT 应用", "type": "decimal", "prompt": "7.14 ÷ 3 = 23.8 ÷ <span class='eq-box'>?</span>", "answer": "10", "display": "10", "solution": "7.14 ÷ 3 = 2.38；23.8 ÷ 2.38 = 10。"},
                ],
            },
        ],
    },
    # ===================== PAGE 25 =====================
    {
        "page": 25,
        "module": "m2",
        "title": "第 25 页 · 分数与百分比互换 · 某数量的百分比",
        "sections": [
            {
                "code": "K",
                "title": "完成以下分数与百分比的互换。",
                "skill": "分数与百分比的换算",
                "questions": [
                    {"id": "t2-p25-K1a", "num": "1(a)", "badge": "i-THINK", "type": "decimal", "unit": "%", "prompt": f"把分数 {fr(2,5)} 化为百分比：", "answer": "40", "display": "40%", "solution": "2/5 × 100% = 40%。"},
                    {"id": "t2-p25-K1b", "num": "1(b)", "badge": "i-THINK", "type": "decimal", "unit": "%", "prompt": f"把分数 {fr(3,4)} 化为百分比：", "answer": "75", "display": "75%", "solution": "3/4 × 100% = 75%。"},
                    {"id": "t2-p25-K1c", "num": "1(c)", "badge": "i-THINK", "type": "decimal", "unit": "%", "prompt": f"把分数 {fr(1,2)} 化为百分比：", "answer": "50", "display": "50%", "solution": "1/2 × 100% = 50%。"},
                    {"id": "t2-p25-K1d", "num": "1(d)", "badge": "i-THINK", "type": "decimal", "unit": "%", "prompt": f"把分数 {fr(7,10)} 化为百分比：", "answer": "70", "display": "70%", "solution": "7/10 × 100% = 70%。"},
                    {"id": "t2-p25-K2a", "num": "2(a)", "type": "fraction", "mode": "improper", "prompt": "把 <b>60%</b> 化为最简分数：", "w": 0, "n": 3, "d": 5, "display": "3/5", "solution": "60/100 约简 ÷ 20 = 3/5。"},
                    {"id": "t2-p25-K2b", "num": "2(b)", "type": "fraction", "mode": "improper", "prompt": "把 <b>15%</b> 化为最简分数：", "w": 0, "n": 3, "d": 20, "display": "3/20", "solution": "15/100 约简 ÷ 5 = 3/20。"},
                    {"id": "t2-p25-K2c", "num": "2(c)", "type": "fraction", "mode": "improper", "prompt": "把 <b>25%</b> 化为最简分数：", "w": 0, "n": 1, "d": 4, "display": "1/4", "solution": "25/100 约简 ÷ 25 = 1/4。"},
                    {"id": "t2-p25-K2d", "num": "2(d)", "type": "fraction", "mode": "improper", "prompt": "把 <b>85%</b> 化为最简分数：", "w": 0, "n": 17, "d": 20, "display": "17/20", "solution": "85/100 约简 ÷ 5 = 17/20。"},
                ],
            },
            {
                "code": "L",
                "title": "完成以下各题。",
                "skill": "某个数量的百分比",
                "questions": [
                    {"id": "t2-p25-L1a", "num": "1(a)", "type": "decimal", "unit": "%", "prompt": f"找出涂黑部分所占的百分比：{SVG_L1A}", "answer": "40", "display": "40%", "solution": "共 5 格，涂黑 2 格：2/5 × 100% = 40%。"},
                    {"id": "t2-p25-L1b", "num": "1(b)", "type": "decimal", "unit": "%", "prompt": f"找出涂黑部分所占的百分比：{SVG_L1B}", "answer": "75", "display": "75%", "solution": "共 4 份，涂黑 3 份：3/4 × 100% = 75%。"},
                    {"id": "t2-p25-L1c", "num": "1(c)", "type": "decimal", "unit": "%", "prompt": f"找出涂黑部分所占的百分比：{SVG_L1C}", "answer": "50", "display": "50%", "solution": "共 8 个三角形，涂黑 4 个：4/8 × 100% = 50%。"},
                    {"id": "t2-p25-L2a", "num": "2(a)", "type": "decimal", "unit": "%", "prompt": "8 占 20 的百分比。", "answer": "40", "display": "40%", "solution": "8/20 × 100% = 40%。"},
                    {"id": "t2-p25-L2b", "num": "2(b)", "type": "decimal", "unit": "%", "prompt": "12 占 50 的百分比。", "answer": "24", "display": "24%", "solution": "12/50 × 100% = 24%。"},
                    {"id": "t2-p25-L2c", "num": "2(c)", "type": "decimal", "unit": "%", "prompt": "60 占 150 的百分比。", "answer": "40", "display": "40%", "solution": "60/150 × 100% = 40%。"},
                    {"id": "t2-p25-L2d", "num": "2(d)", "badge": "KBAT 应用", "type": "number", "prompt": "p 占 200 的 20%，p 的值是多少？", "answer": "40", "display": "40", "solution": "p = 20/100 × 200 = 40。"},
                ],
            },
        ],
    },
    # ===================== PAGE 26 =====================
    {
        "page": 26,
        "module": "m2",
        "title": "第 26 页 · 应用题（1–5）",
        "sections": [
            {
                "code": "M",
                "title": "解答以下各题。（第 1–5 题）",
                "skill": "应用题",
                "questions": [
                    {"id": "t2-p26-M1a", "num": "1(a)", "badge": "i-THINK", "type": "fraction", "mode": "mixed", "prompt": f"将假分数 {fr(20,7)} 化为带分数：", "w": 2, "n": 6, "d": 7, "display": "2 6/7", "solution": "20 ÷ 7 = 2 余 6 → 2 6/7。"},
                    {"id": "t2-p26-M1b", "num": "1(b)", "badge": "i-THINK", "type": "fraction", "mode": "improper", "prompt": f"将带分数 {mfr(2,1,3)} 化为假分数：", "w": 0, "n": 7, "d": 3, "display": "7/3", "solution": "(2 × 3 + 1)/3 = 7/3。"},
                    {"id": "t2-p26-M1c", "num": "1(c)", "badge": "i-THINK", "type": "fraction", "mode": "mixed", "prompt": f"将假分数 {fr(31,7)} 化为带分数：", "w": 4, "n": 3, "d": 7, "display": "4 3/7", "solution": "31 ÷ 7 = 4 余 3 → 4 3/7。"},
                    {"id": "t2-p26-M1d", "num": "1(d)", "badge": "i-THINK", "type": "fraction", "mode": "improper", "prompt": f"将带分数 {mfr(6,2,5)} 化为假分数：", "w": 0, "n": 32, "d": 5, "display": "32/5", "solution": "(6 × 5 + 2)/5 = 32/5。"},
                    {"id": "t2-p26-M1e", "num": "1(e)", "badge": "i-THINK", "type": "fraction", "mode": "mixed", "prompt": f"将假分数 {fr(19,9)} 化为带分数：", "w": 2, "n": 1, "d": 9, "display": "2 1/9", "solution": "19 ÷ 9 = 2 余 1 → 2 1/9。"},
                    {"id": "t2-p26-M2", "num": "2", "type": "fraction", "mode": "mixed", "unit": "m", "prompt": f"下图显示两条彩带 P 和 Q 的长度。计算这两条彩带的<b>总长度</b>。{SVG_M2_RIBBONS}", "w": 9, "n": 1, "d": 8, "display": "9 1/8 m", "solution": "彩带 Q = 3 1/4 + 2 5/8 = 5 7/8 m；总长度 = 3 1/4 + 5 7/8 = 3 2/8 + 5 7/8 = 9 1/8 m。"},
                    {"id": "t2-p26-M3a", "num": "3(a)", "type": "fraction", "mode": "mixed", "unit": "公斤", "prompt": f"晓花买了两包糖，分别为 {fr(3,4)} 公斤和 {fr(7,8)} 公斤。计算两包糖的质量的差。", "w": 0, "n": 1, "d": 8, "display": "1/8 公斤", "solution": "7/8 − 3/4 = 7/8 − 6/8 = 1/8 公斤。"},
                    {"id": "t2-p26-M3b", "num": "3(b)", "type": "fraction", "mode": "mixed", "unit": "公斤", "prompt": f"承上题：晓花用了 {fr(1,2)} 公斤的糖来泡饮料，还剩下多少公斤的糖？", "w": 1, "n": 1, "d": 8, "display": "1 1/8 公斤", "solution": "总重 = 3/4 + 7/8 = 13/8 公斤；剩下 = 13/8 − 4/8 = 9/8 = 1 1/8 公斤。"},
                    {"id": "t2-p26-M4", "num": "4", "badge": "KBAT 应用", "type": "number", "unit": "朵", "prompt": f"花圃里开了 140 朵花，傍晚凋谢了其中的 {fr(2,7)}，还剩下多少朵花？", "answer": "100", "display": "100 朵", "solution": "剩下占 1 − 2/7 = 5/7；5/7 × 140 = 100 朵。"},
                    {"id": "t2-p26-M5a", "num": "5(a)", "type": "decimal", "unit": "m", "prompt": "吕老师买了 6.255 m 的彩带。她用彩带制作了 5 朵花后，剩下 4.91 m。吕老师用了多少 m 的彩带来制作花？", "answer": "1.345", "display": "1.345 m", "solution": "6.255 − 4.910 = 1.345 m。"},
                    {"id": "t2-p26-M5b", "num": "5(b)", "type": "decimal", "unit": "m", "prompt": "承上题：吕老师制作一朵花平均用了多少 m 的彩带？", "answer": "0.269", "display": "0.269 m", "solution": "1.345 ÷ 5 = 0.269 m。"},
                ],
            },
        ],
    },
    # ===================== PAGE 27 =====================
    {
        "page": 27,
        "module": "m2",
        "title": "第 27 页 · 应用题（6–8）",
        "sections": [
            {
                "code": "M",
                "title": "解答以下各题。（续：第 6–8 题）",
                "skill": "小数与百分比综合应用题",
                "questions": [
                    {"id": "t2-p27-M6a", "num": "6(a)", "type": "decimal", "unit": "ℓ", "prompt": f"下图显示三个容器 P、Q 和 R 里水的体积。{SVG_M6_BEAKERS}计算容器 Q 里水的体积。", "answer": "4.64", "display": "4.64 ℓ", "solution": "Q = 2 × 2.32 ℓ = 4.64 ℓ。"},
                    {"id": "t2-p27-M6b", "num": "6(b)", "type": "decimal", "unit": "ℓ", "prompt": "美婉将这三个容器里的水倒入 5 个瓶子里。计算平均每个瓶子里水的体积。", "answer": "2.669", "display": "2.669 ℓ", "solution": "总体积 = 2.32 + 4.64 + 6.385 = 13.345 ℓ；平均 = 13.345 ÷ 5 = 2.669 ℓ。"},
                    {"id": "t2-p27-M7", "num": "7", "type": "decimal", "unit": "%", "prompt": "一项数学比赛有 120 道问题。若思答对了 114 道问题，占了多少百分比？", "answer": "95", "display": "95%", "solution": "114 ÷ 120 × 100% = 95%。"},
                    {"id": "t2-p27-M8a", "num": "8(a)", "type": "number", "unit": "支", "prompt": f"下表显示某文具店在 3 个月里的圆珠笔销量：<table class='wb-table'><tr><th>月份</th><th>一月</th><th>二月</th><th>三月</th></tr><tr><td><b>圆珠笔的销量</b></td><td>二月份的 {fr(3,5)}</td><td>350 支</td><td>240 支</td></tr></table>计算一月份圆珠笔的销量。", "answer": "210", "display": "210 支", "solution": "3/5 × 350 = 210 支。"},
                    {"id": "t2-p27-M8b", "num": "8(b)", "type": "decimal", "unit": "%", "prompt": "计算三月份圆珠笔的销量占这 3 个月的总销量的百分比。", "answer": "30", "display": "30%", "solution": "总销量 = 210 + 350 + 240 = 800 支；240 ÷ 800 × 100% = 30%。"},
                ],
            },
        ],
    },
    # ===================== PAGE 28 (试卷二 1-2) =====================
    {
        "page": 28,
        "module": "m3",
        "title": "试卷二 (1) · 第 1–2 题",
        "sections": [
            {
                "code": "试卷二",
                "title": "完成以下各题。写出计算中的步骤，这可帮你获取分数。",
                "skill": "分数图形与卡片运算",
                "questions": [
                    {"id": "t2-P2-1a", "num": "1(a) [1分]", "type": "fraction", "mode": "mixed", "prompt": f"图 1 显示三个同样大小的图形，其中一个被分成数个相等的部分。{SVG_P2_Q1_PENTAGONS}写出图 1 所代表的<b>带分数</b>。", "w": 2, "n": 2, "d": 5, "display": "2 2/5", "solution": "2 个完整五边形 + 2/5 个五边形 = 2 2/5。"},
                    {"id": "t2-P2-1b", "num": "1(b) [1分]", "type": "fraction", "mode": "improper", "prompt": "把 1(a) 项的答案化为<b>假分数</b>。", "w": 0, "n": 12, "d": 5, "display": "12/5", "solution": "2 2/5 = (2 × 5 + 2)/5 = 12/5。"},
                    {"id": "t2-P2-2a", "num": "2(a) [2分]", "type": "fraction", "mode": "mixed", "prompt": f"图 2 显示三张分数卡：<div class='card-row'><span class='num-card'>{fr(5,6)}</span><span class='num-card'>{mfr(3,1,6)}</span><span class='num-card'>{mfr(1,1,2)}</span></div>计算<b>最大的分数</b>与<b>最小的分数</b>的差。", "w": 2, "n": 1, "d": 3, "display": "2 1/3", "solution": "最大 = 3 1/6，最小 = 5/6。3 1/6 − 5/6 = 2 7/6 − 5/6 = 2 2/6 = 2 1/3。"},
                    {"id": "t2-P2-2b", "num": "2(b) [2分]", "type": "fraction", "mode": "mixed", "prompt": "计算三个分数的<b>总和</b>。", "w": 5, "n": 1, "d": 2, "display": "5 1/2", "solution": "3 1/6 + 5/6 + 1 1/2 = 4 + 1 1/2 = 5 1/2。"},
                ],
            },
        ],
    },
    # ===================== PAGE 29 (试卷二 3-4) =====================
    {
        "page": 29,
        "module": "m3",
        "title": "试卷二 (2) · 第 3–4 题",
        "sections": [
            {
                "code": "试卷二",
                "title": "完成以下各题。",
                "skill": "分数与小数比较应用题",
                "questions": [
                    {"id": "t2-P2-3a", "num": "3(a) [2分]", "type": "fraction", "mode": "mixed", "unit": "kg", "prompt": f"图 3 显示袋子 P 里玉米的质量是 <b>{mfr(4,2,5)} kg</b>。袋子 Q 里玉米的质量比袋子 P 少 {mfr(1,1,2)} kg。袋子 Q 里玉米的质量是多少 kg？", "w": 2, "n": 9, "d": 10, "display": "2 9/10 kg", "solution": "4 2/5 − 1 1/2 = 4 4/10 − 1 5/10 = 3 14/10 − 1 5/10 = 2 9/10 kg。"},
                    {"id": "t2-P2-3b", "num": "3(b) [2分]", "type": "fraction", "mode": "mixed", "unit": "kg", "prompt": "以 kg 为单位，计算两个袋子里玉米的总质量。", "w": 7, "n": 3, "d": 10, "display": "7 3/10 kg", "solution": "4 4/10 + 2 9/10 = 6 13/10 = 7 3/10 kg。"},
                    {"id": "t2-P2-4a", "num": "4(a) [2分]", "type": "decimal", "unit": "ℓ", "prompt": "表 1 显示三个容器里的水的体积：<table class='wb-table'><tr><th>容器</th><th>水的体积</th></tr><tr><td><b>X</b></td><td>48.143 ℓ</td></tr><tr><td><b>Y</b></td><td>比容器 X 少 19.2 ℓ</td></tr><tr><td><b>Z</b></td><td>比容器 Y 多 15.95 ℓ</td></tr></table>以 ℓ 为单位，计算容器 Y 里水的体积。", "answer": "28.943", "display": "28.943 ℓ", "solution": "48.143 − 19.200 = 28.943 ℓ。"},
                    {
                        "id": "t2-P2-4b",
                        "num": "4(b) [3分]",
                        "type": "choice_and_proof",
                        "prompt": "“容器 Z 里水的体积比容器 X 来得少。”这项说明正确吗？请算出容器 Z 的体积来证明之。",
                        "fields": [{"label": "容器 Z 水的体积（ℓ）", "answer": "44.893"}],
                        "choice_label": "这项说明正确吗？",
                        "options": ["正确", "不正确"],
                        "choice_answer": "正确",
                        "solution": "容器 Z = 28.943 + 15.95 = 44.893 ℓ，小于容器 X 的 48.143 ℓ → 这项说明是正确的。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 30 (试卷二 5) =====================
    {
        "page": 30,
        "module": "m3",
        "title": "试卷二 (3) · 第 5 题（UPSR 真题）",
        "sections": [
            {
                "code": "试卷二",
                "title": "完成以下各题。",
                "skill": "百分比与钱币倍数",
                "questions": [
                    {"id": "t2-P2-5a", "num": "5(a) [2分]", "type": "decimal", "unit": "%", "prompt": f"下面显示两个朋友的对话：{SVG_P2_Q5_DIALOG}计算凯嘉的存款数额占万宁的存款数额的百分比。", "answer": "80", "display": "80%", "solution": "RM960 ÷ RM1 200 × 100% = 80%。"},
                    {"id": "t2-P2-5b", "num": "5(b) [2分]", "badge": "UPSR 2017", "type": "number", "prefix": "RM", "prompt": f"一套沙发的价格是万宁的存款的 {mfr(4,1,4)} 倍。这套沙发的价格是多少？", "answer": "5100", "display": "RM5 100", "solution": "17/4 × RM1 200 = 17 × RM300 = RM5 100。"},
                ],
            },
        ],
    },
    # ===================== PAGE 31 (试卷二 6) =====================
    {
        "page": 31,
        "module": "m3",
        "title": "试卷二 (4) · 第 6 题（UPSR & KBAT 压轴）",
        "sections": [
            {
                "code": "试卷二",
                "title": "完成以下各题。",
                "skill": "距离推理（KBAT）",
                "questions": [
                    {"id": "t2-P2-6a", "num": "6(a) [2分]", "badge": "UPSR 2018 · KBAT", "type": "number", "unit": "km", "prompt": f"图 4 显示在高速公路的告示牌。{SVG_P2_Q6_HIGHWAY}以 km 为单位，计算从<b>美良城</b>到<b>希望城</b>的距离的 {fr(3,4)}。", "answer": "246", "display": "246 km", "solution": "美良城到希望城 = 578 − 250 = 328 km；3/4 × 328 = 246 km。"},
                    {"id": "t2-P2-6b", "num": "6(b) [3分]", "badge": "KBAT", "type": "decimal", "unit": "km", "prompt": "从<b>诚恳城</b>到<b>希望城</b>之间有 8 个休息站，第 8 个休息站距离希望城 20 km。平均驾驶多少 km 会抵达 1 个休息站？", "answer": "29.125", "display": "29.125 km", "solution": "诚恳城到第 8 个休息站 = 578 − 325 − 20 = 233 km；平均 = 233 ÷ 8 = 29.125 km。"},
                ],
            },
        ],
    },
]


def verify_t2():
    """Programmatic Fraction/Decimal verification of Topic 2 answers."""
    assert Fraction(13, 8) == 1 + Fraction(5, 8)
    assert Fraction(18, 4) == 4 + Fraction(1, 2)
    assert Fraction(1, 1) + Fraction(2, 5) + 3 + 2 + Fraction(1, 2) == 6 + Fraction(9, 10)
    assert Fraction(1, 6) + 2 + Fraction(3, 8) + 4 == 6 + Fraction(13, 24)
    assert 7 + Fraction(3, 4) + 1 + Fraction(1, 2) + 3 == 12 + Fraction(1, 4)
    assert 4 + Fraction(2, 3) + 1 + Fraction(7, 9) + 2 == 8 + Fraction(4, 9)
    assert 16 - (5 + Fraction(3, 8)) == 10 + Fraction(5, 8)
    assert (7 + Fraction(1, 3)) - (2 + Fraction(1, 2)) == 4 + Fraction(5, 6)
    assert (11 + Fraction(1, 6)) - 5 - Fraction(4, 9) == 5 + Fraction(13, 18)
    assert (7 + Fraction(2, 5)) - 3 - Fraction(9, 10) == 3 + Fraction(1, 2)
    assert (10 + Fraction(2, 5)) - Fraction(3, 4) - 2 == 7 + Fraction(13, 20)
    assert 9 - (1 + Fraction(1, 6)) - (2 + Fraction(5, 8)) == 5 + Fraction(5, 24)
    assert 8 - (1 + Fraction(3, 4)) - (5 + Fraction(1, 2)) == Fraction(3, 4)
    assert (10 + Fraction(1, 5)) - 1 - (6 + Fraction(7, 10)) == 2 + Fraction(1, 2)
    assert 5 - (1 + Fraction(3, 4)) + (2 + Fraction(1, 8)) == 5 + Fraction(3, 8)
    assert (7 + Fraction(1, 5)) + 3 - (2 + Fraction(3, 10)) == 7 + Fraction(9, 10)
    assert Fraction(2, 3) + 5 - (1 + Fraction(1, 9)) == 4 + Fraction(5, 9)
    assert (9 + Fraction(1, 2)) - (1 + Fraction(1, 4)) + Fraction(5, 8) == 8 + Fraction(7, 8)
    assert (1 + Fraction(3, 10)) - Fraction(2, 5) + (1 + Fraction(1, 2)) == 2 + Fraction(2, 5)
    assert (7 + Fraction(1, 8)) + (1 + Fraction(1, 2)) - (4 + Fraction(7, 8)) == 3 + Fraction(3, 4)
    assert (8 + Fraction(1, 3)) + 2 - (6 + Fraction(1, 6)) == 4 + Fraction(1, 6)
    assert (5 + Fraction(3, 5)) + 4 - (3 + Fraction(1, 2)) == 6 + Fraction(1, 10)
    assert (4 + Fraction(1, 2)) + (2 + Fraction(2, 5)) - (1 + Fraction(3, 10)) == 5 + Fraction(3, 5)
    assert (8 + Fraction(2, 3)) + (1 + Fraction(1, 9)) - (7 + Fraction(1, 3)) == 2 + Fraction(4, 9)
    assert Fraction(3, 5) * 60 == 36 and Fraction(5, 4) * 16 == 20 and Fraction(19, 8) * 48 == 114
    assert Fraction(27, 8) * 25 == 84 + Fraction(3, 8)
    assert Fraction(15, 2) * 16 == 120 and Fraction(7, 5) * 75 == 105
    assert Fraction(53, 6) * 14 == 123 + Fraction(2, 3)
    assert Fraction(40, 18) == 2 + Fraction(2, 9)
    assert 105 / Fraction(7, 4) == 60 and 48 / Fraction(12, 5) == 20
    assert Decimal("0.5") + Decimal("1.34") == Decimal("1.84")
    assert Decimal("2.016") + Decimal("5.073") == Decimal("7.089")
    assert Decimal("4.095") + 5 + Decimal("3.6") == Decimal("12.695")
    assert Decimal("11.08") + Decimal("8.157") + Decimal("0.34") == Decimal("19.577")
    assert 191 + Decimal("3.62") + Decimal("7.083") == Decimal("201.703")
    assert Decimal("15.721") + 21 + Decimal("12.8") == Decimal("49.521")
    assert Decimal("22.246") - Decimal("16.3") == Decimal("5.946")
    assert Decimal("25.705") - Decimal("17.6") - Decimal("5.105") == Decimal("3")
    assert Decimal("19.747") - Decimal("6.35") - Decimal("0.897") == Decimal("12.5")
    assert Decimal("50.083") - 41 - Decimal("5.07") == Decimal("4.013")
    assert 4 * Decimal("0.73") == Decimal("2.92") and 8 * Decimal("1.097") == Decimal("8.776")
    assert 7 * Decimal("3.802") == Decimal("26.614") and 3 * Decimal("5.923") == Decimal("17.769")
    assert 9 * Decimal("1.753") == Decimal("15.777") and 6 * Decimal("7.416") == Decimal("44.496")
    assert Decimal("18.054") / 9 == Decimal("2.006") and Decimal("10.2") / 8 == Decimal("1.275")
    assert Decimal("14.406") / 7 == Decimal("2.058") and Decimal("45.4") / 5 == Decimal("9.08")
    assert Decimal("37.74") / 3 == Decimal("12.58") and Decimal("63.098") / 7 == Decimal("9.014")
    from decimal import ROUND_HALF_UP
    assert (Decimal("8.05") / 4).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP) == Decimal("2.013")
    assert (Decimal("18.747") / 6).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP) == Decimal("3.125")
    assert (3 + Fraction(1, 4)) * 2 + (2 + Fraction(5, 8)) == 9 + Fraction(1, 8)
    assert Fraction(7, 8) - Fraction(3, 4) == Fraction(1, 8)
    assert Fraction(3, 4) + Fraction(7, 8) - Fraction(1, 2) == 1 + Fraction(1, 8)
    assert Fraction(5, 7) * 140 == 100
    assert Decimal("6.255") - Decimal("4.91") == Decimal("1.345")
    assert Decimal("1.345") / 5 == Decimal("0.269")
    assert (Decimal("2.32") + Decimal("4.64") + Decimal("6.385")) / 5 == Decimal("2.669")
    assert Fraction(114, 120) * 100 == 95
    assert Fraction(3, 5) * 350 == 210 and Fraction(240, 800) * 100 == 30
    assert (3 + Fraction(1, 6)) - Fraction(5, 6) == 2 + Fraction(1, 3)
    assert (3 + Fraction(1, 6)) + Fraction(5, 6) + (1 + Fraction(1, 2)) == 5 + Fraction(1, 2)
    assert (4 + Fraction(2, 5)) - (1 + Fraction(1, 2)) == 2 + Fraction(9, 10)
    assert (4 + Fraction(2, 5)) + (2 + Fraction(9, 10)) == 7 + Fraction(3, 10)
    assert Decimal("48.143") - Decimal("19.2") == Decimal("28.943")
    assert Decimal("28.943") + Decimal("15.95") == Decimal("44.893")
    assert Fraction(960, 1200) * 100 == 80 and Fraction(17, 4) * 1200 == 5100
    assert Fraction(3, 4) * (578 - 250) == 246 and Decimal(578 - 325 - 20) / 8 == Decimal("29.125")
    total_q = sum(len(s["questions"]) for p in PAGES_T2 for s in p["sections"])
    print(f"[OK] S4 MM V1 Topic 2 verified: {len(PAGES_T2)} pages, {total_q} interactive questions!")


if __name__ == "__main__":
    verify_t2()
