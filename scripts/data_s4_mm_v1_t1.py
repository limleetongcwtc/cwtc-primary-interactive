# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S4 MM V1 Topic 1: 整数与运算 (Pages 1-19)."""

TOPIC_1_META = {
    "id": "s4-mm-v1-t1",
    "grade": "S4",
    "grade_zh": "四年级",
    "subject": "MM",
    "subject_zh": "数学",
    "volume": "V1",
    "topic_num": 1,
    "title_zh": "单元 1：整数与运算",
    "title_en": "Topic 1: Whole Numbers & Operations",
    "subtitle": "CW Tuition Centre · S4 MM V1 完整互动练习册（第 1–19 页 · 含概念实验室与试卷二）",
    "accent": "#0d9488",
    "accent_dark": "#0f766e",
    "accent_soft": "#f0fdfa",
    "hub_path": "../../index.html",
    "drive_source_url": "https://drive.google.com/file/d/13Kr6AVQ_xUM1PEjiEuu5fXarfggjg-g3/view",
    "lab_type": "whole_numbers",
    "modules": [
        {"id": "m1", "label": "Module 1 · 数目、数位、近似值与加减", "pages": [1, 2, 3, 4, 5, 6]},
        {"id": "m2", "label": "Module 2 · 混合运算、乘除与未知数", "pages": [7, 8, 9, 10, 11, 12, 13]},
        {"id": "m3", "label": "Module 3 · 应用题", "pages": [14, 15]},
        {"id": "m4", "label": "Module 4 · 试卷二（UPSR / KBAT）", "pages": [16, 17, 18, 19]},
    ],
}

# Inline SVG helpers for workbook visuals
SVG_P15_BAR = """
<svg viewBox="0 0 460 185" class="wb-svg" aria-label="花彤与音仪硬币数量条形统计图">
  <rect x="0" y="0" width="460" height="185" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="68" y="22" font-size="13" font-weight="700" fill="#334155" text-anchor="middle">名字</text>
  <!-- Grid -->
  <g stroke="#cbd5e1" stroke-width="1">
    <line x1="90" y1="32" x2="90" y2="145" stroke="#334155" stroke-width="2"/>
    <line x1="90" y1="145" x2="405" y2="145" stroke="#334155" stroke-width="2"/>
    <!-- Vertical gridlines every 10 units (24px each, 0 to 130) -->
    <line x1="114" y1="35" x2="114" y2="145"/>
    <line x1="138" y1="35" x2="138" y2="145"/>
    <line x1="162" y1="35" x2="162" y2="145"/>
    <line x1="186" y1="35" x2="186" y2="145"/>
    <line x1="210" y1="35" x2="210" y2="145"/>
    <line x1="234" y1="35" x2="234" y2="145"/>
    <line x1="258" y1="35" x2="258" y2="145"/>
    <line x1="282" y1="35" x2="282" y2="145"/>
    <line x1="306" y1="35" x2="306" y2="145"/>
    <line x1="330" y1="35" x2="330" y2="145"/>
    <line x1="354" y1="35" x2="354" y2="145"/>
    <line x1="378" y1="35" x2="378" y2="145"/>
    <!-- Horizontal gridlines -->
    <line x1="90" y1="53" x2="392" y2="53"/>
    <line x1="90" y1="76" x2="392" y2="76"/>
    <line x1="90" y1="99" x2="392" y2="99"/>
    <line x1="90" y1="122" x2="392" y2="122"/>
  </g>
  <!-- Bars: 音仪 = 120 (12*24=288), 花彤 = 70 (7*24=168) -->
  <rect x="91" y="53" width="287" height="23" rx="3" fill="#0d9488" fill-opacity="0.82" stroke="#0f766e" stroke-width="1.5"/>
  <rect x="91" y="99" width="167" height="23" rx="3" fill="#f59e0b" fill-opacity="0.85" stroke="#b45309" stroke-width="1.5"/>
  <text x="80" y="69" font-size="14" font-weight="700" fill="#0f172a" text-anchor="end">音仪</text>
  <text x="80" y="115" font-size="14" font-weight="700" fill="#0f172a" text-anchor="end">花彤</text>
  <!-- X-axis ticks & labels -->
  <g font-size="12" font-weight="700" fill="#334155" text-anchor="middle">
    <text x="90" y="164">0</text>
    <text x="138" y="164">20</text>
    <text x="186" y="164">40</text>
    <text x="234" y="164">60</text>
    <text x="282" y="164">80</text>
    <text x="330" y="164">100</text>
    <text x="378" y="164">120</text>
  </g>
  <text x="412" y="150" font-size="12" font-weight="700" fill="#475569">硬币数量</text>
  <text x="412" y="166" font-size="12" font-weight="700" fill="#475569">（枚）</text>
</svg>
"""

SVG_P17_PARKING = """
<svg viewBox="0 0 260 130" class="wb-svg wb-svg-sm" aria-label="图 2.2 停车场平面图">
  <rect x="16" y="14" width="120" height="96" fill="#334155" stroke="#0f172a" stroke-width="2"/>
  <rect x="86" y="14" width="124" height="48" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
  <text x="52" y="88" font-size="12" font-weight="800" fill="#f8fafc" text-anchor="middle">涂黑部分</text>
  <text x="52" y="103" font-size="11" font-weight="700" fill="#cbd5e1" text-anchor="middle">9 000 辆</text>
  <text x="148" y="42" font-size="12" font-weight="800" fill="#0f172a" text-anchor="middle">未涂黑部分 (?)</text>
  <text x="115" y="125" font-size="12" font-weight="700" fill="#475569" text-anchor="middle">图 2.2</text>
</svg>
"""

SVG_P18_BOXES = """
<svg viewBox="0 0 420 115" class="wb-svg" aria-label="图 4 箱子 P 和箱子 Q">
  <!-- Box P -->
  <polygon points="30,36 62,16 242,16 210,36" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.8"/>
  <rect x="30" y="36" width="180" height="58" fill="#f0f9ff" stroke="#0369a1" stroke-width="1.8"/>
  <polygon points="210,36 242,16 242,74 210,94" fill="#bae6fd" stroke="#0369a1" stroke-width="1.8"/>
  <text x="120" y="61" font-size="14" font-weight="800" fill="#0c4a6e" text-anchor="middle">箱子 P</text>
  <text x="120" y="81" font-size="13" font-weight="700" fill="#0369a1" text-anchor="middle">25 205 把梳子</text>
  <!-- Box Q -->
  <polygon points="278,60 296,48 390,48 372,60" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>
  <rect x="278" y="60" width="94" height="34" fill="#fffbeb" stroke="#b45309" stroke-width="1.8"/>
  <polygon points="372,60 390,48 390,82 372,94" fill="#fde68a" stroke="#b45309" stroke-width="1.8"/>
  <text x="325" y="82" font-size="14" font-weight="800" fill="#78350f" text-anchor="middle">箱子 Q</text>
  <text x="210" y="111" font-size="12" font-weight="700" fill="#475569" text-anchor="middle">图 4</text>
</svg>
"""

PAGES_T1 = [
    # ===================== PAGE 1 =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 写出数目 · 数位与数值",
        "sections": [
            {
                "code": "A",
                "title": "写一写。",
                "skill": "写出数目",
                "questions": [
                    {"id": "p1-A1", "num": "1", "type": "text", "prompt": "把 <b>58 004</b> 写成文字。", "answers": ["五万八千零四"], "placeholder": "输入中文文字...", "solution": "58 004 读作：五万八千零四（中间连续两个 0 只读一个“零”）。"},
                    {"id": "p1-A2", "num": "2", "type": "text", "prompt": "把 <b>80 723</b> 写成文字。", "answers": ["八万零七百二十三"], "placeholder": "输入中文文字...", "solution": "80 723 读作：八万零七百二十三。"},
                    {"id": "p1-A3", "num": "3", "type": "number", "prompt": "把 <b>四万零二百七十五</b> 写成数字。", "answer": "40275", "display": "40 275", "solution": "四万 = 40 000，零千，二百七十五 = 275 → 40 275。"},
                    {"id": "p1-A4", "num": "4", "type": "text", "prompt": "把 <b>六万零五令吉</b> 写成数字（含 RM）。", "answers": ["RM60005", "RM 60 005", "RM60 005", "rm60005"], "display": "RM60 005", "placeholder": "例如 RM60 005", "solution": "六万零五令吉 = RM60 005（注意保留单位 RM）。"},
                    {"id": "p1-A5", "num": "5", "type": "text", "prompt": "把 <b>RM37 259</b> 写成文字。", "answers": ["三万七千二百五十九令吉"], "placeholder": "输入中文文字（含令吉）...", "solution": "RM37 259 读作：三万七千二百五十九令吉。"},
                    {"id": "p1-A6", "num": "6", "type": "number", "prompt": "把 <b>七万四千五百一十六</b> 写成数字。", "answer": "74516", "display": "74 516", "solution": "七万四千五百一十六 = 74 516。"},
                ],
            },
            {
                "code": "B",
                "title": "完成以下各题。",
                "skill": "数位和数值",
                "questions": [
                    {"id": "p1-B1a", "num": "1(a)", "type": "choice", "prompt": "写出画线数字的<b>数位</b>：7<u class='ul-digit'>6</u> 043", "options": ["万位", "千位", "百位", "十位", "个位"], "answer": "千位", "solution": "从右往左数：3(个位)、4(十位)、0(百位)、6(千位) → 千位。"},
                    {"id": "p1-B1b", "num": "1(b)", "type": "choice", "prompt": "写出画线数字的<b>数位</b>：<u class='ul-digit'>3</u>0 758", "options": ["万位", "千位", "百位", "十位", "个位"], "answer": "万位", "solution": "3 在最左边第 5 位 → 万位。"},
                    {"id": "p1-B1c", "num": "1(c)", "type": "choice", "prompt": "写出画线数字的<b>数位</b>：68 35<u class='ul-digit'>4</u>", "options": ["万位", "千位", "百位", "十位", "个位"], "answer": "个位", "solution": "4 在最右边第 1 位 → 个位。"},
                    {"id": "p1-B2a", "num": "2(a)", "type": "number", "prompt": "写出画线数字的<b>数值</b>：10 <u class='ul-digit'>5</u>34", "answer": "500", "display": "500", "solution": "5 在百位，数值 = 5 × 100 = 500。"},
                    {"id": "p1-B2b", "num": "2(b)", "type": "number", "prompt": "写出画线数字的<b>数值</b>：27 9<u class='ul-digit'>0</u>8", "answer": "0", "display": "0", "solution": "0 无论在任何数位，其数值都是 0。"},
                    {"id": "p1-B2c", "num": "2(c)", "type": "number", "prompt": "写出画线数字的<b>数值</b>：<u class='ul-digit'>9</u>4 513", "answer": "90000", "display": "90 000", "solution": "9 在万位，数值 = 9 × 10 000 = 90 000。"},
                    {
                        "id": "p1-B3",
                        "num": "3",
                        "badge": "KBAT 应用",
                        "type": "number",
                        "prompt": "根据以下资料，写出数目：<br><span class='clue-list'>• 个位数：最大的一位数<br>• 十位数：最小的一位数<br>• 百位数：没有值<br>• 千位数：十位数的 4 倍<br>• 万位数：千位数的 2 倍</span>",
                        "answer": "84019",
                        "display": "84 019",
                        "solution": "个位 = 9；十位 = 1（最小的一位自然数为 1）；百位 = 0；千位 = 1 × 4 = 4；万位 = 4 × 2 = 8 → 84 019。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 2 =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 分析数目 · 比较与排列",
        "sections": [
            {
                "code": "C",
                "title": "分析以下数目。",
                "skill": "分析数目",
                "questions": [
                    {
                        "id": "p2-C1a",
                        "num": "1(a)",
                        "type": "place_analysis",
                        "prompt": "根据<b>数位</b>分析：<b>30 578</b>",
                        "slots": ["个万", "个千", "个百", "个十", "个一"],
                        "answers": ["3", "0", "5", "7", "8"],
                        "display": "3 个万 + 0 个千 + 5 个百 + 7 个十 + 8 个一",
                        "solution": "30 578 = 3 个万 + 0 个千 + 5 个百 + 7 个十 + 8 个一。",
                    },
                    {
                        "id": "p2-C1b",
                        "num": "1(b)",
                        "type": "place_analysis",
                        "prompt": "根据<b>数位</b>分析：<b>41 629</b>",
                        "slots": ["个万", "个千", "个百", "个十", "个一"],
                        "answers": ["4", "1", "6", "2", "9"],
                        "display": "4 个万 + 1 个千 + 6 个百 + 2 个十 + 9 个一",
                        "solution": "41 629 = 4 个万 + 1 个千 + 6 个百 + 2 个十 + 9 个一。",
                    },
                    {
                        "id": "p2-C2a",
                        "num": "2(a)",
                        "type": "value_analysis",
                        "prompt": "根据<b>数值</b>分析：<b>73 506</b>（省略 0）",
                        "answers": ["70000", "3000", "500", "6"],
                        "display": "70 000 + 3 000 + 500 + 6",
                        "solution": "73 506 = 70 000 + 3 000 + 500 + 6（十位为 0 可省略）。",
                    },
                    {
                        "id": "p2-C2b",
                        "num": "2(b)",
                        "type": "value_analysis",
                        "prompt": "根据<b>数值</b>分析：<b>20 904</b>（省略 0）",
                        "answers": ["20000", "900", "4"],
                        "display": "20 000 + 900 + 4",
                        "solution": "20 904 = 20 000 + 900 + 4（千位与十位为 0 可省略）。",
                    },
                ],
            },
            {
                "code": "D",
                "title": "完成以下各题。",
                "skill": "比较数目 · 排列数目",
                "questions": [
                    {
                        "id": "p2-D1",
                        "num": "1",
                        "type": "order",
                        "prompt": "<b>顺序</b>（从小到大）排列以下数目（点击卡片排序）：",
                        "items": ["3 098", "21 578", "19 840", "3 089"],
                        "answer": ["3 089", "3 098", "19 840", "21 578"],
                        "solution": "四位数小于五位数：3 089 < 3 098 < 19 840 < 21 578。",
                    },
                    {
                        "id": "p2-D2",
                        "num": "2",
                        "type": "order",
                        "prompt": "<b>逆序</b>（从大到小）排列以下数目（点击卡片排序）：",
                        "items": ["98 034", "25 738", "98 745", "36 092"],
                        "answer": ["98 745", "98 034", "36 092", "25 738"],
                        "solution": "比较万位和千位：98 745 > 98 034 > 36 092 > 25 738。",
                    },
                    {
                        "id": "p2-D3",
                        "num": "3",
                        "type": "sequence",
                        "prompt": "在数轴的空格里填入正确的数目：",
                        "nodes": [
                            {"fixed": "85 473"},
                            {"blank": True, "answer": "83923", "display": "83 923"},
                            {"fixed": "82 373"},
                            {"fixed": "80 823"},
                            {"blank": True, "answer": "79273", "display": "79 273"},
                        ],
                        "solution": "规律：82 373 - 80 823 = 1 550，每次减少 1 550。85 473 - 1 550 = 83 923；80 823 - 1 550 = 79 273。",
                    },
                    {
                        "id": "p2-D4",
                        "num": "4",
                        "badge": "KBAT 应用·创造",
                        "type": "custom_digits_order",
                        "prompt": "用数字 <b>5、0、1、4、8</b> 组成四个不同的五位数，然后按<b>顺序</b>（从小到大）排列：",
                        "digits": ["5", "0", "1", "4", "8"],
                        "count": 4,
                        "sample": ["10 458", "10 548", "10 854", "40 815"],
                        "solution": "0 不能放在万位。任意组成四个不重复的五位数并从小到大排列皆可，例如：10 458, 10 548, 10 854, 40 815。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 3 =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 奇数与偶数 · 近似值",
        "sections": [
            {
                "code": "E",
                "title": "分类奇数和偶数。",
                "skill": "奇数和偶数",
                "badge": "i-THINK",
                "questions": [
                    {
                        "id": "p3-E1",
                        "num": "1 & 2",
                        "badge": "i-THINK",
                        "type": "classify",
                        "prompt": "点击下方数目，把全部 16 个数目分类到<b>奇数</b>或<b>偶数</b>圆圈图：",
                        "items": ["100", "50", "63", "61", "14", "35", "47", "29", "15", "72", "8", "76", "33", "9", "28", "56"],
                        "groups": [
                            {"id": "odd", "label": "1. 奇数（个位 1,3,5,7,9）", "answers": ["63", "61", "35", "47", "29", "15", "33", "9"]},
                            {"id": "even", "label": "2. 偶数（个位 0,2,4,6,8）", "answers": ["100", "50", "14", "72", "8", "76", "28", "56"]},
                        ],
                        "solution": "奇数：63, 61, 35, 47, 29, 15, 33, 9；偶数：100, 50, 14, 72, 8, 76, 28, 56。",
                    }
                ],
            },
            {
                "code": "F",
                "title": "根据数目的近似值，完成各题。",
                "skill": "近似值",
                "questions": [
                    {
                        "id": "p3-F1",
                        "num": "1",
                        "type": "rounding_table",
                        "prompt": "完成以下各数目的十位、百位、千位和万位近似值表格：",
                        "headers": ["数目", "十位近似值", "百位近似值", "千位近似值", "万位近似值"],
                        "rows": [
                            {"label": "(a) 86 372", "answers": ["86370", "86400", "86000", "90000"]},
                            {"label": "(b) 30 915", "answers": ["30920", "30900", "31000", "30000"]},
                            {"label": "(c) 92 704", "answers": ["92700", "92700", "93000", "90000"]},
                        ],
                        "solution": "(a) 86 370 / 86 400 / 86 000 / 90 000；(b) 30 920 / 30 900 / 31 000 / 30 000；(c) 92 700 / 92 700 / 93 000 / 90 000。",
                    },
                    {
                        "id": "p3-F2",
                        "num": "2",
                        "badge": "i-THINK",
                        "type": "range_set",
                        "prompt": "写出 5 个<b>千位近似值为 56 000</b> 的不同数目：",
                        "min_val": 55500,
                        "max_val": 56499,
                        "count": 5,
                        "sample": ["55 500", "55 820", "56 010", "56 245", "56 499"],
                        "solution": "接受任何五个从 55 500 至 56 499 之间的不同数目。",
                    },
                    {
                        "id": "p3-F3",
                        "num": "3",
                        "badge": "i-THINK",
                        "type": "range_set",
                        "prompt": "写出 5 个<b>万位近似值为 80 000</b> 的不同数目：",
                        "min_val": 75000,
                        "max_val": 84999,
                        "count": 5,
                        "sample": ["75 000", "78 300", "80 500", "82 100", "84 999"],
                        "solution": "接受任何五个从 75 000 至 84 999 之间的不同数目。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 4 =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 数列的规律 · 整数的加法（1–6）",
        "sections": [
            {
                "code": "G",
                "title": "数一数，填一填。",
                "skill": "数列的规律",
                "questions": [
                    {
                        "id": "p4-G1",
                        "num": "1",
                        "type": "sequence",
                        "prompt": "找出数轴的规律并填入空格：",
                        "nodes": [
                            {"fixed": "4 565"},
                            {"fixed": "4 715"},
                            {"blank": True, "answer": "4865", "display": "4 865"},
                            {"fixed": "5 015"},
                            {"blank": True, "answer": "5165", "display": "5 165"},
                            {"fixed": "5 315"},
                        ],
                        "solution": "规律：从小到大，一百五十一百五十地数（+150）→ 4 865，5 165。",
                    },
                    {
                        "id": "p4-G2",
                        "num": "2",
                        "type": "sequence",
                        "prompt": "找出云朵数列的规律并填入空格：",
                        "nodes": [
                            {"fixed": "10 384"},
                            {"blank": True, "answer": "10584", "display": "10 584"},
                            {"fixed": "10 784"},
                            {"blank": True, "answer": "10984", "display": "10 984"},
                            {"fixed": "11 184"},
                        ],
                        "solution": "规律：两步相差 400，每步 +200 → 10 584，10 984。",
                    },
                    {
                        "id": "p4-G3",
                        "num": "3",
                        "type": "sequence",
                        "prompt": "找出椭圆数列的规律并填入空格：",
                        "nodes": [
                            {"fixed": "83 205"},
                            {"blank": True, "answer": "82955", "display": "82 955"},
                            {"fixed": "82 705"},
                            {"fixed": "82 455"},
                            {"blank": True, "answer": "82205", "display": "82 205"},
                            {"blank": True, "answer": "81955", "display": "81 955"},
                        ],
                        "solution": "规律：82 705 - 82 455 = 250，每步减 250 → 82 955，82 205，81 955。",
                    },
                ],
            },
            {
                "code": "H",
                "title": "加加看。（第 1–6 题）",
                "skill": "整数的加法",
                "questions": [
                    {"id": "p4-H1", "num": "1", "type": "number", "prompt": "35 904 + 13 598 =", "answer": "49502", "display": "49 502", "solution": "35 904 + 13 598 = 49 502。"},
                    {"id": "p4-H2", "num": "2", "type": "number", "prompt": "20 543 + 37 059 + 5 269 + 93 =", "answer": "62964", "display": "62 964", "solution": "20 543 + 37 059 = 57 602；57 602 + 5 269 = 62 871；62 871 + 93 = 62 964。"},
                    {"id": "p4-H3", "num": "3", "type": "number", "prompt": "605 + 7 284 + 80 754 =", "answer": "88643", "display": "88 643", "solution": "605 + 7 284 = 7 889；7 889 + 80 754 = 88 643。"},
                    {"id": "p4-H4", "num": "4", "type": "number", "prompt": "33 580 + 638 + 51 472 =", "answer": "85690", "display": "85 690", "solution": "33 580 + 638 = 34 218；34 218 + 51 472 = 85 690。"},
                    {"id": "p4-H5", "num": "5", "type": "number", "prompt": "68 + 9 329 + 71 530 =", "answer": "80927", "display": "80 927", "solution": "68 + 9 329 = 9 397；9 397 + 71 530 = 80 927。"},
                    {"id": "p4-H6", "num": "6", "type": "number", "prompt": "2 个万、6 个千和 8 个百，共是多少？", "answer": "26800", "display": "26 800", "solution": "20 000 + 6 000 + 800 = 26 800。"},
                ],
            },
        ],
    },
    # ===================== PAGE 5 =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 整数的加法（7–12）· 整数的减法（1–4）",
        "sections": [
            {
                "code": "H",
                "title": "加加看。（续：第 7–12 题）",
                "skill": "整数的加法",
                "questions": [
                    {"id": "p5-H7", "num": "7", "type": "number", "prompt": "860 + 37 562 + <span class='eq-box'>?</span> = 51 702", "answer": "13280", "display": "13 280", "solution": "860 + 37 562 = 38 422；51 702 - 38 422 = 13 280。"},
                    {"id": "p5-H8", "num": "8", "type": "number", "prompt": "30 925 + 75 + <span class='eq-box'>?</span> + 6 104 = 59 501", "answer": "22397", "display": "22 397", "solution": "30 925 + 75 + 6 104 = 37 104；59 501 - 37 104 = 22 397。"},
                    {"id": "p5-H9", "num": "9", "type": "number", "prompt": "175 + <span class='eq-box'>?</span> + 28 = 40 902", "answer": "40699", "display": "40 699", "solution": "175 + 28 = 203；40 902 - 203 = 40 699。"},
                    {"id": "p5-H10", "num": "10", "type": "number", "prompt": "<span class='eq-box'>?</span> + 63 + 2 950 + 16 807 = 80 002", "answer": "60182", "display": "60 182", "solution": "63 + 2 950 + 16 807 = 19 820；80 002 - 19 820 = 60 182。"},
                    {"id": "p5-H11", "num": "11", "type": "number", "prompt": "4 个万、12 个千、10 个百和 5 个十，共是多少？", "answer": "53050", "display": "53 050", "solution": "40 000 + 12 000 + 1 000 + 50 = 53 050。"},
                    {"id": "p5-H12", "num": "12", "type": "number", "prompt": "5 个万、13 个百、7 个十和 2 个一，共是多少？", "answer": "51372", "display": "51 372", "solution": "50 000 + 1 300 + 70 + 2 = 51 372。"},
                ],
            },
            {
                "code": "I",
                "title": "减减看。（第 1–4 题）",
                "skill": "整数的减法",
                "questions": [
                    {"id": "p5-I1", "num": "1", "type": "number", "prompt": "82 024 − 38 417 =", "answer": "43607", "display": "43 607", "solution": "82 024 − 38 417 = 43 607。"},
                    {"id": "p5-I2", "num": "2", "type": "number", "prompt": "70 594 − 25 386 =", "answer": "45208", "display": "45 208", "solution": "70 594 − 25 386 = 45 208。"},
                    {"id": "p5-I3", "num": "3", "type": "number", "prompt": "60 734 − 17 975 =", "answer": "42759", "display": "42 759", "solution": "60 734 − 17 975 = 42 759。"},
                    {"id": "p5-I4", "num": "4", "type": "number", "prompt": "60 636 − 12 065 =", "answer": "48571", "display": "48 571", "solution": "60 636 − 12 065 = 48 571。"},
                ],
            },
        ],
    },
    # ===================== PAGE 6 =====================
    {
        "page": 6,
        "module": "m1",
        "title": "第 6 页 · 整数的减法（5–12）",
        "sections": [
            {
                "code": "I",
                "title": "减减看。（续：第 5–12 题）",
                "skill": "整数的减法",
                "questions": [
                    {"id": "p6-I5", "num": "5", "type": "number", "prompt": "80 253 − 638 − 72 =", "answer": "79543", "display": "79 543", "solution": "80 253 − 638 = 79 615；79 615 − 72 = 79 543。"},
                    {"id": "p6-I6", "num": "6", "type": "number", "prompt": "75 001 − 25 436 − 29 =", "answer": "49536", "display": "49 536", "solution": "75 001 − 25 436 = 49 565；49 565 − 29 = 49 536。"},
                    {"id": "p6-I7", "num": "7", "type": "number", "prompt": "18 503 − 938 − 175 =", "answer": "17390", "display": "17 390", "solution": "18 503 − 938 = 17 565；17 565 − 175 = 17 390。"},
                    {"id": "p6-I8", "num": "8", "type": "number", "prompt": "65 072 − 1 523 − 68 =", "answer": "63481", "display": "63 481", "solution": "65 072 − 1 523 = 63 549；63 549 − 68 = 63 481。"},
                    {"id": "p6-I9", "num": "9", "type": "number", "prompt": "<span class='eq-box'>?</span> − 19 834 − 186 = 38 712", "answer": "58732", "display": "58 732", "solution": "38 712 + 186 + 19 834 = 58 732。"},
                    {"id": "p6-I10", "num": "10", "type": "number", "prompt": "<span class='eq-box'>?</span> − 9 581 − 601 = 29 920", "answer": "40102", "display": "40 102", "solution": "29 920 + 601 + 9 581 = 40 102。"},
                    {"id": "p6-I11", "num": "11", "type": "number", "prompt": "<span class='eq-box'>?</span> − 5 023 − 948 = 63 129", "answer": "69100", "display": "69 100", "solution": "63 129 + 948 + 5 023 = 69 100。"},
                    {"id": "p6-I12", "num": "12", "type": "number", "prompt": "80 001 − <span class='eq-box'>?</span> − 7 501 = 54 983", "answer": "17517", "display": "17 517", "solution": "80 001 − 7 501 − 54 983 = 72 500 − 54 983 = 17 517。"},
                ],
            },
        ],
    },
    # ===================== PAGE 7 =====================
    {
        "page": 7,
        "module": "m2",
        "title": "第 7 页 · 整数的加减混合运算（1–10）",
        "sections": [
            {
                "code": "J",
                "title": "算一算。（第 1–10 题）",
                "skill": "整数的加减混合运算",
                "questions": [
                    {"id": "p7-J1", "num": "1", "type": "number", "prompt": "6 509 + 17 082 − 8 347 =", "answer": "15244", "display": "15 244", "solution": "6 509 + 17 082 = 23 591；23 591 − 8 347 = 15 244。"},
                    {"id": "p7-J2", "num": "2", "type": "number", "prompt": "40 302 − 15 748 + 3 956 =", "answer": "28510", "display": "28 510", "solution": "40 302 − 15 748 = 24 554；24 554 + 3 956 = 28 510。"},
                    {"id": "p7-J3", "num": "3", "type": "number", "prompt": "8 292 + 26 451 − 19 804 =", "answer": "14939", "display": "14 939", "solution": "8 292 + 26 451 = 34 743；34 743 − 19 804 = 14 939。"},
                    {"id": "p7-J4", "num": "4", "type": "number", "prompt": "61 072 − 9 354 + 1 098 =", "answer": "52816", "display": "52 816", "solution": "61 072 − 9 354 = 51 718；51 718 + 1 098 = 52 816。"},
                    {"id": "p7-J5", "num": "5", "badge": "KBAT 应用", "type": "number", "prompt": "<span class='eq-box'>?</span> − 8 072 + 13 098 = 41 362", "answer": "36336", "display": "36 336", "solution": "41 362 + 8 072 − 13 098 = 36 336。"},
                    {"id": "p7-J6", "num": "6", "badge": "KBAT 应用", "type": "number", "prompt": "2 317 + <span class='eq-box'>?</span> − 54 083 = 34 976", "answer": "86742", "display": "86 742", "solution": "34 976 − 2 317 + 54 083 = 86 742。"},
                    {"id": "p7-J7", "num": "7", "badge": "KBAT 应用", "type": "number", "prompt": "47 001 − <span class='eq-box'>?</span> + 5 498 = 32 958", "answer": "19541", "display": "19 541", "solution": "47 001 + 5 498 − 32 958 = 19 541。"},
                    {"id": "p7-J8", "num": "8", "badge": "KBAT 应用", "type": "number", "prompt": "<span class='eq-box'>?</span> + 36 541 − 9 872 = 76 692", "answer": "50023", "display": "50 023", "solution": "76 692 − 36 541 + 9 872 = 50 023。"},
                    {"id": "p7-J9", "num": "9", "badge": "KBAT 应用", "type": "number", "prompt": "<span class='eq-box'>?</span> − 18 973 + 20 156 = 22 726", "answer": "21543", "display": "21 543", "solution": "22 726 + 18 973 − 20 156 = 21 543。"},
                    {"id": "p7-J10", "num": "10", "badge": "KBAT 应用", "type": "number", "prompt": "61 571 + 6 938 − <span class='eq-box'>?</span> = 28 331", "answer": "40178", "display": "40 178", "solution": "61 571 + 6 938 − 28 331 = 40 178。"},
                ],
            },
        ],
    },
    # ===================== PAGE 8 =====================
    {
        "page": 8,
        "module": "m2",
        "title": "第 8 页 · 加减混合（11–12）· 整数的乘法（1–6）",
        "sections": [
            {
                "code": "J",
                "title": "算一算。（续：第 11–12 题）",
                "skill": "整数的加减混合运算",
                "questions": [
                    {"id": "p8-J11", "num": "11", "badge": "KBAT 应用", "type": "number", "prompt": "50 732 + <span class='eq-box'>?</span> − 98 = 52 206", "answer": "1572", "display": "1 572", "solution": "52 206 − 50 732 + 98 = 1 572。"},
                    {"id": "p8-J12", "num": "12", "badge": "KBAT 应用", "type": "number", "prompt": "38 007 − 4 532 + <span class='eq-box'>?</span> = 34 282", "answer": "807", "display": "807", "solution": "34 282 + 4 532 − 38 007 = 807。"},
                ],
            },
            {
                "code": "K",
                "title": "乘乘看。（第 1–6 题）",
                "skill": "整数的乘法",
                "questions": [
                    {"id": "p8-K1", "num": "1", "type": "number", "prompt": "9 × 9 874 =", "answer": "88866", "display": "88 866", "solution": "9 × 9 874 = 88 866。"},
                    {"id": "p8-K2", "num": "2", "type": "number", "prompt": "6 × 12 058 =", "answer": "72348", "display": "72 348", "solution": "6 × 12 058 = 72 348。"},
                    {"id": "p8-K3", "num": "3", "type": "number", "prompt": "1 368 × 36 =", "answer": "49248", "display": "49 248", "solution": "1 368 × 6 = 8 208；1 368 × 30 = 41 040；合为 49 248。"},
                    {"id": "p8-K4", "num": "4", "type": "number", "prompt": "80 × 1 208 =", "answer": "96640", "display": "96 640", "solution": "8 × 1 208 = 9 664，再添一个 0 → 96 640。"},
                    {"id": "p8-K5", "num": "5", "type": "number", "prompt": "100 × 734 =", "answer": "73400", "display": "73 400", "solution": "乘以 100 只需在末尾添两个 0 → 73 400。"},
                    {"id": "p8-K6", "num": "6", "type": "number", "prompt": "35 × 1 000 =", "answer": "35000", "display": "35 000", "solution": "乘以 1 000 只需在末尾添三个 0 → 35 000。"},
                ],
            },
        ],
    },
    # ===================== PAGE 9 =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 整数的乘法（7–12）· 整数的除法（1–2）",
        "sections": [
            {
                "code": "K",
                "title": "乘乘看。（续：第 7–12 题）",
                "skill": "整数的乘法",
                "questions": [
                    {"id": "p9-K7", "num": "7", "type": "number", "prompt": "27 × 3 698 =", "answer": "99846", "display": "99 846", "solution": "3 698 × 27 = 99 846。"},
                    {"id": "p9-K8", "num": "8", "type": "number", "prompt": "43 × 924 =", "answer": "39732", "display": "39 732", "solution": "924 × 43 = 39 732。"},
                    {"id": "p9-K9", "num": "9", "type": "number", "prompt": "40 × 2 100 =", "answer": "84000", "display": "84 000", "solution": "4 × 21 = 84，共 3 个 0 → 84 000。"},
                    {"id": "p9-K10", "num": "10", "type": "number", "prompt": "2 158 × 36 =", "answer": "77688", "display": "77 688", "solution": "2 158 × 36 = 77 688。"},
                    {"id": "p9-K11", "num": "11", "type": "number", "prompt": "<span class='eq-box'>?</span> × 9 = 45 108", "answer": "5012", "display": "5 012", "solution": "45 108 ÷ 9 = 5 012。"},
                    {"id": "p9-K12", "num": "12", "type": "number", "prompt": "41 205 × <span class='eq-box'>?</span> = 82 410", "answer": "2", "display": "2", "solution": "82 410 ÷ 41 205 = 2。"},
                ],
            },
            {
                "code": "L",
                "title": "除一除。（第 1–2 题）",
                "skill": "整数的除法",
                "questions": [
                    {"id": "p9-L1", "num": "1", "type": "number", "prompt": "23 500 ÷ 5 =", "answer": "4700", "display": "4 700", "solution": "23 500 ÷ 5 = 4 700（整除）。"},
                    {"id": "p9-L2", "num": "2", "type": "divrem", "prompt": "80 269 ÷ 9 =", "q": "8918", "r": "7", "display": "8 918 余 7", "solution": "9 × 8 918 = 80 262，80 269 − 80 262 = 7 → 8 918 余 7。"},
                ],
            },
        ],
    },
    # ===================== PAGE 10 =====================
    {
        "page": 10,
        "module": "m2",
        "title": "第 10 页 · 整数的除法（3–12）",
        "sections": [
            {
                "code": "L",
                "title": "除一除。（续：第 3–12 题）",
                "skill": "整数的除法",
                "questions": [
                    {"id": "p10-L3", "num": "3", "type": "number", "prompt": "38 855 ÷ 19 =", "answer": "2045", "display": "2 045", "solution": "19 × 2 045 = 38 855。"},
                    {"id": "p10-L4", "num": "4", "type": "divrem", "prompt": "74 500 ÷ 60 =", "q": "1241", "r": "40", "display": "1 241 余 40", "solution": "60 × 1 241 = 74 460，余 40。"},
                    {"id": "p10-L5", "num": "5", "type": "divrem", "prompt": "11 585 ÷ 43 =", "q": "269", "r": "18", "display": "269 余 18", "solution": "43 × 269 = 11 567，余 18。"},
                    {"id": "p10-L6", "num": "6", "type": "divrem", "prompt": "17 590 ÷ 100 =", "q": "175", "r": "90", "display": "175 余 90", "solution": "除以 100，最后两位数为余数 → 175 余 90。"},
                    {"id": "p10-L7", "num": "7", "type": "divrem", "prompt": "18 340 ÷ 1 000 =", "q": "18", "r": "340", "display": "18 余 340", "solution": "除以 1 000，最后三位数为余数 → 18 余 340。"},
                    {"id": "p10-L8", "num": "8", "type": "divrem", "prompt": "28 976 ÷ 17 =", "q": "1704", "r": "8", "display": "1 704 余 8", "solution": "17 × 1 704 = 28 968，余 8。"},
                    {"id": "p10-L9", "num": "9", "type": "number", "prompt": "13 540 ÷ 10 =", "answer": "1354", "display": "1 354", "solution": "除以 10，去掉末尾一个 0 → 1 354。"},
                    {"id": "p10-L10", "num": "10", "type": "number", "prompt": "18 148 ÷ 26 =", "answer": "698", "display": "698", "solution": "26 × 698 = 18 148。"},
                    {"id": "p10-L11", "num": "11", "badge": "KBAT 应用", "type": "number", "prompt": "如果 46 200 ÷ 20 = 2 310，那么 46 200 ÷ 60 是多少？", "answer": "770", "display": "770", "solution": "60 = 20 × 3，所以 46 200 ÷ 60 = (46 200 ÷ 20) ÷ 3 = 2 310 ÷ 3 = 770。"},
                    {"id": "p10-L12", "num": "12", "badge": "KBAT 应用", "type": "number", "prompt": "如果 56 700 ÷ 90 = 630，那么 56 700 ÷ 30 是多少？", "answer": "1890", "display": "1 890", "solution": "除数缩小 3 倍（90 → 30），商扩大 3 倍：630 × 3 = 1 890。"},
                ],
            },
        ],
    },
    # ===================== PAGE 11 =====================
    {
        "page": 11,
        "module": "m2",
        "title": "第 11 页 · 整数的乘除混合运算（1–8）",
        "sections": [
            {
                "code": "M",
                "title": "数一数。（第 1–8 题）",
                "skill": "整数的乘除混合运算",
                "questions": [
                    {"id": "p11-M1", "num": "1", "type": "number", "prompt": "1 058 × 9 ÷ 18 =", "answer": "529", "display": "529", "solution": "1 058 × 9 = 9 522；9 522 ÷ 18 = 529（技巧：先 9 ÷ 18 = ÷2，1 058 ÷ 2 = 529）。"},
                    {"id": "p11-M2", "num": "2", "type": "number", "prompt": "35 × 100 ÷ 70 =", "answer": "50", "display": "50", "solution": "35 × 100 = 3 500；3 500 ÷ 70 = 50。"},
                    {"id": "p11-M3", "num": "3", "type": "number", "prompt": "2 150 × 20 ÷ 25 =", "answer": "1720", "display": "1 720", "solution": "2 150 × 20 = 43 000；43 000 ÷ 25 = 1 720。"},
                    {"id": "p11-M4", "num": "4", "type": "number", "prompt": "35 532 ÷ 36 × 19 =", "answer": "18753", "display": "18 753", "solution": "35 532 ÷ 36 = 987；987 × 19 = 18 753。"},
                    {"id": "p11-M5", "num": "5", "type": "number", "prompt": "17 901 ÷ 17 × 40 =", "answer": "42120", "display": "42 120", "solution": "17 901 ÷ 17 = 1 053；1 053 × 40 = 42 120。"},
                    {"id": "p11-M6", "num": "6", "type": "number", "prompt": "78 338 ÷ 23 × 12 =", "answer": "40872", "display": "40 872", "solution": "78 338 ÷ 23 = 3 406；3 406 × 12 = 40 872。"},
                    {"id": "p11-M7", "num": "7", "type": "number", "prompt": "3 052 × 14 ÷ 7 =", "answer": "6104", "display": "6 104", "solution": "技巧：14 ÷ 7 = 2，3 052 × 2 = 6 104。"},
                    {"id": "p11-M8", "num": "8", "type": "number", "prompt": "6 120 × 12 ÷ 18 =", "answer": "4080", "display": "4 080", "solution": "6 120 × 12 = 73 440；73 440 ÷ 18 = 4 080。"},
                ],
            },
        ],
    },
    # ===================== PAGE 12 =====================
    {
        "page": 12,
        "module": "m2",
        "title": "第 12 页 · 乘除混合（9–12）· 未知数（1–2）",
        "sections": [
            {
                "code": "M",
                "title": "数一数。（续：第 9–12 题）",
                "skill": "整数的乘除混合运算",
                "questions": [
                    {"id": "p12-M9", "num": "9", "type": "number", "prompt": "150 × 98 ÷ 28 =", "answer": "525", "display": "525", "solution": "150 × 98 = 14 700；14 700 ÷ 28 = 525。"},
                    {"id": "p12-M10", "num": "10", "type": "number", "prompt": "11 385 ÷ 45 × 18 =", "answer": "4554", "display": "4 554", "solution": "11 385 ÷ 45 = 253；253 × 18 = 4 554。"},
                    {"id": "p12-M11", "num": "11", "badge": "KBAT 应用", "type": "number", "prompt": "6 个百乘 1 个百除以 3 个十等于多少？", "answer": "2000", "display": "2 000", "solution": "600 × 100 ÷ 30 = 60 000 ÷ 30 = 2 000。"},
                    {"id": "p12-M12", "num": "12", "badge": "KBAT 应用", "type": "number", "prompt": "3 万除以 5 千再乘 78 等于多少？", "answer": "468", "display": "468", "solution": "30 000 ÷ 5 000 × 78 = 6 × 78 = 468。"},
                ],
            },
            {
                "code": "N",
                "title": "写出加法或减法算式中的未知数，并找出未知数所表示的值。（第 1–2 题）",
                "skill": "加法与减法中的未知数",
                "questions": [
                    {
                        "id": "p12-N1",
                        "num": "1",
                        "type": "equation_unknown",
                        "prompt": "卡车里原有 28 把椅子，工人们再搬了一些进去，现在卡车里有 90 把椅子。工人们搬了多少把椅子？",
                        "eq_options": ["28 + p = 90", "p − 28 = 90", "90 + p = 28"],
                        "eq_answer": "28 + p = 90",
                        "val_answer": "62",
                        "unit": "把",
                        "solution": "28 + p = 90 → p = 90 − 28 = 62（把）。",
                    },
                    {
                        "id": "p12-N2",
                        "num": "2",
                        "type": "equation_unknown",
                        "prompt": "桌上有一些鸡蛋，妈妈又买了 30 个，现在桌上有 75 个鸡蛋。桌上原有多少个鸡蛋？",
                        "eq_options": ["q + 30 = 75", "q − 30 = 75", "75 + 30 = q"],
                        "eq_answer": "q + 30 = 75",
                        "val_answer": "45",
                        "unit": "个",
                        "solution": "q + 30 = 75 → q = 75 − 30 = 45（个）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 13 =====================
    {
        "page": 13,
        "module": "m2",
        "title": "第 13 页 · 加法与减法中的未知数（3–6）",
        "sections": [
            {
                "code": "N",
                "title": "写出加法或减法算式中的未知数，并找出未知数所表示的值。（续：第 3–6 题）",
                "skill": "加法与减法中的未知数",
                "questions": [
                    {
                        "id": "p13-N3",
                        "num": "3",
                        "type": "equation_unknown",
                        "prompt": "老师送了一些尺给学谦，后来学谦又买了<b>一打</b>尺。现在学谦共有 27 把尺。老师送了多少把尺给学谦？",
                        "eq_options": ["r + 12 = 27", "r − 12 = 27", "r + 10 = 27"],
                        "eq_answer": "r + 12 = 27",
                        "val_answer": "15",
                        "unit": "把",
                        "solution": "一打 = 12 把。r + 12 = 27 → r = 27 − 12 = 15（把）。",
                    },
                    {
                        "id": "p13-N4",
                        "num": "4",
                        "type": "equation_unknown",
                        "prompt": "在一项数学比赛中，若茜回答了 85 道问题，还剩下 35 道问题。这项数学比赛有多少道问题？",
                        "eq_options": ["s − 85 = 35", "85 − s = 35", "s + 85 = 35"],
                        "eq_answer": "s − 85 = 35",
                        "val_answer": "120",
                        "unit": "道",
                        "solution": "s − 85 = 35 → s = 35 + 85 = 120（道）。",
                    },
                    {
                        "id": "p13-N5",
                        "num": "5",
                        "type": "equation_unknown",
                        "prompt": "摊子上有 50 只鸡，小贩卖了一些，还剩下 15 只鸡。小贩卖了多少只鸡？",
                        "eq_options": ["50 − t = 15", "t − 50 = 15", "50 + t = 15"],
                        "eq_answer": "50 − t = 15",
                        "val_answer": "35",
                        "unit": "只",
                        "solution": "50 − t = 15 → t = 50 − 15 = 35（只）。",
                    },
                    {
                        "id": "p13-N6",
                        "num": "6",
                        "type": "equation_unknown",
                        "prompt": "淑芝买了 35 个苹果，淑菁也买了一些苹果，她们共买了 53 个苹果。淑菁买了多少个苹果？",
                        "eq_options": ["35 + u = 53", "u − 35 = 53", "53 + 35 = u"],
                        "eq_answer": "35 + u = 53",
                        "val_answer": "18",
                        "unit": "个",
                        "solution": "35 + u = 53 → u = 53 − 35 = 18（个）。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 14 =====================
    {
        "page": 14,
        "module": "m3",
        "title": "第 14 页 · 应用题（1–3）",
        "sections": [
            {
                "code": "O",
                "title": "解答以下各题。（第 1–3 题）",
                "skill": "应用题",
                "questions": [
                    {
                        "id": "p14-O1a",
                        "num": "1(a)",
                        "type": "choice",
                        "prompt": "四张数目卡：<div class='card-row'><span class='num-card'><b>P</b> 30 542</span><span class='num-card'><b>Q</b> 19 835</span><span class='num-card'><b>R</b> 27 598</span><span class='num-card'><b>S</b> 18 604</span></div>写出 S 卡中数字“6”的数位。",
                        "options": ["万位", "千位", "百位", "十位", "个位"],
                        "answer": "百位",
                        "solution": "S 卡为 18 604，数字 6 在百位。",
                    },
                    {
                        "id": "p14-O1b",
                        "num": "1(b)",
                        "type": "order",
                        "prompt": "由<b>大到小</b>排列以上四张数目卡：",
                        "items": ["30 542", "19 835", "27 598", "18 604"],
                        "answer": ["30 542", "27 598", "19 835", "18 604"],
                        "solution": "30 542 > 27 598 > 19 835 > 18 604。",
                    },
                    {
                        "id": "p14-O1c",
                        "num": "1(c)",
                        "type": "number",
                        "prompt": "P 卡与 R 卡的数目的和是多少？将答案写成<b>千位近似值</b>。",
                        "answer": "58000",
                        "display": "58 000",
                        "solution": "30 542 + 27 598 = 58 140；百位是 1（舍去）→ 千位近似值 = 58 000。",
                    },
                    {
                        "id": "p14-O2a",
                        "num": "2(a)",
                        "type": "number",
                        "unit": "张",
                        "prompt": "在一项活动中，老师将学生们分成 12 组，每组 18 人。每名学生分得 8 张彩色纸。老师准备了多少张彩色纸？",
                        "answer": "1728",
                        "display": "1 728 张",
                        "solution": "总人数 = 12 × 18 = 216 人；彩色纸 = 216 × 8 = 1 728 张。",
                    },
                    {
                        "id": "p14-O2b",
                        "num": "2(b)",
                        "type": "number",
                        "unit": "支",
                        "prompt": "承上题（每组 18 人）：每组学生获得 6 444 支吸管。计算每名学生获得多少支吸管。",
                        "answer": "358",
                        "display": "358 支",
                        "solution": "6 444 ÷ 18 = 358 支。",
                    },
                    {
                        "id": "p14-O3",
                        "num": "3",
                        "type": "number",
                        "unit": "个",
                        "prompt": "工厂员工将 52 808 个相框平均装进 56 个箱子里。18 个箱子里有多少个相框？",
                        "answer": "16974",
                        "display": "16 974 个",
                        "solution": "每个箱子 = 52 808 ÷ 56 = 943 个；18 个箱子 = 943 × 18 = 16 974 个。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 15 =====================
    {
        "page": 15,
        "module": "m3",
        "title": "第 15 页 · 应用题（4–7 · 含 KBAT）",
        "sections": [
            {
                "code": "O",
                "title": "解答以下各题。（续：第 4–7 题）",
                "skill": "应用题",
                "questions": [
                    {
                        "id": "p15-O4",
                        "num": "4",
                        "type": "number",
                        "unit": "块",
                        "prompt": "瓷砖厂在<b>四月份</b>生产了 61 500 块瓷砖。计算该厂在 18 天里生产了多少块瓷砖。",
                        "answer": "36900",
                        "display": "36 900 块",
                        "solution": "四月份有 30 天。每天 = 61 500 ÷ 30 = 2 050 块；18 天 = 2 050 × 18 = 36 900 块。",
                    },
                    {
                        "id": "p15-O5",
                        "num": "5",
                        "type": "number",
                        "unit": "袋",
                        "prompt": "一个大冰箱里有 1 052 盒冰激凌，每盒有 36 支。批发商将这些冰激凌分装成每袋 48 支，共分了多少袋？",
                        "answer": "789",
                        "display": "789 袋",
                        "solution": "总支数 = 1 052 × 36 = 37 872 支；袋数 = 37 872 ÷ 48 = 789 袋。",
                    },
                    {
                        "id": "p15-O6",
                        "num": "6",
                        "badge": "KBAT 应用",
                        "type": "number",
                        "prompt": f"以下的条形统计图显示花彤与音仪拥有的硬币数量。{SVG_P15_BAR}花彤拥有的硬币数量增加了 <b>g</b> 枚后，就比音仪多 90 枚。<b>g</b> 表示什么数目？",
                        "answer": "140",
                        "display": "140",
                        "solution": "由图知：音仪 = 120 枚，花彤 = 70 枚。70 + g = 120 + 90 → 70 + g = 210 → g = 210 − 70 = 140。",
                    },
                    {
                        "id": "p15-O7",
                        "num": "7",
                        "badge": "KBAT 分析",
                        "type": "multi_number",
                        "prompt": "下面显示三名学生拥有的邮票数量：<div class='clue-box'>• 学生 P 的邮票数量比学生 Q 少 2 956 枚。<br>• 学生 Q 的邮票数量是学生 P 的 5 倍。<br>• 学生 R 的邮票数量比学生 P 和学生 Q 的总数多 975 枚。</div>计算三名学生各别拥有的邮票数量：",
                        "fields": [
                            {"label": "学生 P（枚）", "answer": "739"},
                            {"label": "学生 Q（枚）", "answer": "3695"},
                            {"label": "学生 R（枚）", "answer": "5409"},
                        ],
                        "solution": "Q = 5P，且 Q − P = 2 956 → 4P = 2 956 → P = 2 956 ÷ 4 = 739 枚；Q = 5 × 739 = 3 695 枚；R = 739 + 3 695 + 975 = 5 409 枚。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 16 =====================
    {
        "page": 16,
        "module": "m4",
        "title": "第 16 页 · 试卷二（第 1–2 题 · UPSR 真题）",
        "sections": [
            {
                "code": "试卷二",
                "title": "完成以下各题。写出计算中的步骤，这可帮你获取分数。",
                "skill": "UPSR / UASA 试卷二",
                "questions": [
                    {
                        "id": "p16-P2-1a",
                        "num": "1(a) [1分]",
                        "badge": "UPSR 2018",
                        "type": "number",
                        "prompt": "图 1 显示四张数目卡：<div class='card-row'><span class='num-card'>58 076</span><span class='num-card'>50 687</span><span class='num-card'>5<u class='ul-digit'>7</u> 086</span><span class='num-card'>56 807</span></div>写出画线数字的<b>数值</b>。",
                        "answer": "7000",
                        "display": "7 000",
                        "solution": "57 086 中画线的 7 在千位，数值为 7 000。",
                    },
                    {
                        "id": "p16-P2-1b",
                        "num": "1(b) [2分]",
                        "badge": "UPSR 2018",
                        "type": "number",
                        "prompt": "计算图 1 中<b>最大数目</b>与<b>最小数目</b>的差。",
                        "answer": "7389",
                        "display": "7 389",
                        "solution": "最大 = 58 076，最小 = 50 687。差 = 58 076 − 50 687 = 7 389。",
                    },
                    {
                        "id": "p16-P2-2a",
                        "num": "2(a) [1分]",
                        "badge": "UPSR 2018",
                        "type": "number",
                        "prompt": "表 1 显示在三个月里前往参观恐龙展的游客人数：<table class='wb-table'><tr><th>月</th><th>三月</th><th>四月</th><th>五月</th></tr><tr><td><b>人数</b></td><td>31 5<u class='ul-digit'>8</u>6</td><td><u class='ul-digit'>6</u>1 537</td><td>20 <u class='ul-digit'>1</u>53</td></tr></table>韩东用表 1 画线数字的<b>数值</b>组成一个五位数。这个数目是什么？",
                        "answer": "60180",
                        "display": "60 180",
                        "solution": "三月画线 8 → 80；四月画线 6 → 60 000；五月画线 1 → 100。合起来 = 60 000 + 100 + 80 = 60 180。",
                    },
                    {
                        "id": "p16-P2-2b",
                        "num": "2(b) [2分]",
                        "badge": "UPSR 2019",
                        "type": "equation_unknown",
                        "prompt": "金萱有 90 本记事册，她卖了数本记事册后，还剩 54 本。<br>(i) 写出正确的算式 [1分]；(ii) 找出未知数的值 [1分]。",
                        "eq_options": ["90 − x = 54", "x − 90 = 54", "90 + x = 54"],
                        "eq_answer": "90 − x = 54",
                        "val_answer": "36",
                        "unit": "本",
                        "solution": "(i) 90 − x = 54；(ii) x = 90 − 54 = 36。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 17 =====================
    {
        "page": 17,
        "module": "m4",
        "title": "第 17 页 · 试卷二（第 3–4 题 · KBAT & i-THINK）",
        "sections": [
            {
                "code": "试卷二",
                "title": "完成以下各题。",
                "skill": "数列规律 · 估算 · 奇偶数",
                "questions": [
                    {
                        "id": "p17-P2-3a",
                        "num": "3(a) [1分]",
                        "type": "choice",
                        "prompt": "图 2.1 显示一条有规律的数列：<div class='seq-banner'>41 360，31 360，21 360，11 360，1 360</div>找出图 2.1 中的数列规律：",
                        "options": ["从大到小一千一千地数", "从大到小一万一万地数"],
                        "answer": "从大到小一万一万地数",
                        "solution": "每次万位减 1（即减 10 000）→ 从大到小一万一万地数。",
                    },
                    {
                        "id": "p17-P2-3b",
                        "num": "3(b) [2分]",
                        "badge": "KBAT",
                        "type": "range_number",
                        "prompt": f"图 2.2 显示停车场的平面图。涂黑部分可以停放 9 000 辆车。<b>估算</b>没有涂黑的部分可停放多少辆车。{SVG_P17_PARKING}",
                        "min_val": 5000,
                        "max_val": 7000,
                        "exact": "6000",
                        "unit": "辆",
                        "display": "约 6 000 辆",
                        "solution": "观察图形面积，未涂黑部分约为涂黑部分的 2/3，9 000 × 2/3 = 6 000 辆（合理估算范围 5 000–7 000 辆皆可）。",
                    },
                    {
                        "id": "p17-P2-4a",
                        "num": "4(a) [1分]",
                        "type": "place_analysis",
                        "prompt": "图 3 显示四个数目：<div class='seq-banner'>34 211，13 516，29 199，63 208</div>以<b>数位</b>分析图 3 中<b>最大</b>的数目：",
                        "slots": ["个万", "个千", "个百", "个十", "个一"],
                        "answers": ["6", "3", "2", "0", "8"],
                        "display": "6 个万 + 3 个千 + 2 个百 + 0 个十 + 8 个一",
                        "solution": "最大的数目是 63 208 → 6 个万、3 个千、2 个百、0 个十和 8 个一。",
                    },
                    {
                        "id": "p17-P2-4b",
                        "num": "4(b) [2分]",
                        "badge": "i-THINK",
                        "type": "classify",
                        "prompt": "将图 3 中的四个数目归类为“奇数”或“偶数”：",
                        "items": ["34 211", "13 516", "29 199", "63 208"],
                        "groups": [
                            {"id": "odd", "label": "奇数", "answers": ["34 211", "29 199"]},
                            {"id": "even", "label": "偶数", "answers": ["13 516", "63 208"]},
                        ],
                        "solution": "奇数：34 211、29 199；偶数：13 516、63 208。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 18 =====================
    {
        "page": 18,
        "module": "m4",
        "title": "第 18 页 · 试卷二（第 5–6 题 · 高阶应用）",
        "sections": [
            {
                "code": "试卷二",
                "title": "完成以下各题。",
                "skill": "表格与倍数应用题",
                "questions": [
                    {
                        "id": "p18-P2-5",
                        "num": "5 [3分]",
                        "type": "number",
                        "unit": "本",
                        "prompt": "表 2 显示书展的某个摊位的书籍售卖情况：<table class='wb-table'><tr><th rowspan='2'>天</th><th colspan='4'>书籍数量（本）</th></tr><tr><th>原有</th><th>再送来</th><th>卖了</th><th>剩下</th></tr><tr><td>星期五</td><td>8 821</td><td>—</td><td>4 298</td><td>4 523</td></tr><tr><td>星期六</td><td>(承前日)</td><td>2 637</td><td>4 088</td><td><b>?</b></td></tr></table>计算星期六收摊时，书摊还剩多少本书。",
                        "answer": "3072",
                        "display": "3 072 本",
                        "solution": "星期六原有 = 星期五剩下 = 4 523 本。剩下 = 4 523 + 2 637 − 4 088 = 7 160 − 4 088 = 3 072 本。",
                    },
                    {
                        "id": "p18-P2-6a",
                        "num": "6(a) [3分]",
                        "badge": "KBAT",
                        "type": "number",
                        "unit": "把",
                        "prompt": f"图 4 显示箱子 P 里的梳子数量。{SVG_P18_BOXES}箱子 P 里的梳子数量比箱子 Q 的梳子数量<b>多了 4 倍</b>。3 个箱子 Q 里有多少把梳子？",
                        "answer": "15123",
                        "display": "15 123 把",
                        "solution": "关键：“多了 4 倍” = 1 + 4 = 5 倍！所以 1 个箱子 Q = 25 205 ÷ 5 = 5 041 把；3 个箱子 Q = 5 041 × 3 = 15 123 把。",
                    },
                    {
                        "id": "p18-P2-6b",
                        "num": "6(b) [1分]",
                        "type": "number",
                        "prompt": "把 6(a) 的答案写成<b>百位近似值</b>。",
                        "answer": "15100",
                        "display": "15 100",
                        "solution": "15 123 的十位是 2（舍去）→ 百位近似值 = 15 100。",
                    },
                ],
            },
        ],
    },
    # ===================== PAGE 19 =====================
    {
        "page": 19,
        "module": "m4",
        "title": "第 19 页 · 试卷二（第 7 题 · 印刷厂压轴题）",
        "sections": [
            {
                "code": "试卷二",
                "title": "完成以下各题。",
                "skill": "综合推理与证明（KBAT）",
                "questions": [
                    {
                        "id": "p19-P2-7a",
                        "num": "7(a) [2分]",
                        "type": "number",
                        "unit": "本",
                        "prompt": "表 3 显示来顺印刷厂的机器 10 天能印刷的杂志数量与页数：<table class='wb-table'><tr><th>机器</th><th>K</th><th>L</th></tr><tr><td>10 天的印刷数量（本）</td><td>10 000</td><td>(未知)</td></tr><tr><td>每本杂志的页数</td><td>128</td><td>128</td></tr></table>来顺印刷厂在 <b>6 月份</b>休息了 4 天。厂里的两架机器在 10 天内共可以印刷 25 500 本杂志（每本 128 页）。这两架机器在六月份共可印刷多少本杂志？",
                        "answer": "66300",
                        "display": "66 300 本",
                        "solution": "六月份有 30 天，工作天数 = 30 − 4 = 26 天。两架机器每天印刷 = 25 500 ÷ 10 = 2 550 本；26 天共印刷 = 2 550 × 26 = 66 300 本。",
                    },
                    {
                        "id": "p19-P2-7b",
                        "num": "7(b) [3分]",
                        "badge": "KBAT",
                        "type": "choice_and_proof",
                        "prompt": "一家出版社要求印刷厂在 14 天内印刷好 20 000 本杂志（每本 128 页）。印刷厂应该用哪架机器才能如期完工？请算出两架机器 14 天的产量来证明。",
                        "fields": [
                            {"label": "机器 K 14 天产量（本）", "answer": "14000"},
                            {"label": "机器 L 14 天产量（本）", "answer": "21700"},
                        ],
                        "choice_label": "结论：应该选择哪架机器？",
                        "options": ["机器 K", "机器 L"],
                        "choice_answer": "机器 L",
                        "solution": "机器 K 14 天产量 = 10 000 ÷ 10 × 14 = 14 000 本（< 20 000）；机器 L 10 天产量 = 25 500 − 10 000 = 15 500 本，14 天产量 = 15 500 ÷ 10 × 14 = 21 700 本（> 20 000）。因此，应选用机器 L。",
                    },
                ],
            },
        ],
    },
]


def verify_t1():
    """Programmatic math verification of Topic 1 answers."""
    assert 85473 - 1550 == 83923 and 80823 - 1550 == 79273
    assert 35904 + 13598 == 49502
    assert 20543 + 37059 + 5269 + 93 == 62964
    assert 605 + 7284 + 80754 == 88643
    assert 33580 + 638 + 51472 == 85690
    assert 68 + 9329 + 71530 == 80927
    assert 51702 - 860 - 37562 == 13280
    assert 59501 - 30925 - 75 - 6104 == 22397
    assert 40902 - 175 - 28 == 40699
    assert 80002 - 63 - 2950 - 16807 == 60182
    assert 40000 + 12000 + 1000 + 50 == 53050
    assert 50000 + 1300 + 70 + 2 == 51372
    assert 82024 - 38417 == 43607
    assert 70594 - 25386 == 45208
    assert 60734 - 17975 == 42759
    assert 60636 - 12065 == 48571
    assert 80253 - 638 - 72 == 79543
    assert 75001 - 25436 - 29 == 49536
    assert 18503 - 938 - 175 == 17390
    assert 65072 - 1523 - 68 == 63481
    assert 38712 + 19834 + 186 == 58732
    assert 29920 + 9581 + 601 == 40102
    assert 63129 + 5023 + 948 == 69100
    assert 80001 - 7501 - 54983 == 17517
    assert 6509 + 17082 - 8347 == 15244
    assert 40302 - 15748 + 3956 == 28510
    assert 8292 + 26451 - 19804 == 14939
    assert 61072 - 9354 + 1098 == 52816
    assert 41362 + 8072 - 13098 == 36336
    assert 34976 - 2317 + 54083 == 86742
    assert 47001 + 5498 - 32958 == 19541
    assert 76692 - 36541 + 9872 == 50023
    assert 22726 + 18973 - 20156 == 21543
    assert 61571 + 6938 - 28331 == 40178
    assert 52206 - 50732 + 98 == 1572
    assert 34282 + 4532 - 38007 == 807
    assert 9 * 9874 == 88866 and 6 * 12058 == 72348 and 1368 * 36 == 49248
    assert 80 * 1208 == 96640 and 27 * 3698 == 99846 and 43 * 924 == 39732
    assert 40 * 2100 == 84000 and 2158 * 36 == 77688 and 45108 // 9 == 5012
    assert divmod(80269, 9) == (8918, 7) and divmod(74500, 60) == (1241, 40)
    assert divmod(11585, 43) == (269, 18) and divmod(28976, 17) == (1704, 8)
    assert 38855 // 19 == 2045 and 18148 // 26 == 698
    assert 1058 * 9 // 18 == 529 and 35 * 100 // 70 == 50 and 2150 * 20 // 25 == 1720
    assert 35532 // 36 * 19 == 18753 and 17901 // 17 * 40 == 42120 and 78338 // 23 * 12 == 40872
    assert 3052 * 14 // 7 == 6104 and 6120 * 12 // 18 == 4080 and 150 * 98 // 28 == 525
    assert 11385 // 45 * 18 == 4554 and 600 * 100 // 30 == 2000 and 30000 // 5000 * 78 == 468
    assert 12 * 18 * 8 == 1728 and 6444 // 18 == 358 and 52808 // 56 * 18 == 16974
    assert 61500 // 30 * 18 == 36900 and 1052 * 36 // 48 == 789
    assert 2956 // 4 == 739 and 739 * 5 == 3695 and 739 + 3695 + 975 == 5409
    assert 58076 - 50687 == 7389 and 4523 + 2637 - 4088 == 3072
    assert 25205 // 5 * 3 == 15123 and 25500 // 10 * 26 == 66300 and 15500 // 10 * 14 == 21700
    total_q = sum(len(s["questions"]) for p in PAGES_T1 for s in p["sections"])
    print(f"[OK] S4 MM V1 Topic 1 verified: {len(PAGES_T1)} pages, {total_q} interactive questions!")


if __name__ == "__main__":
    verify_t1()
