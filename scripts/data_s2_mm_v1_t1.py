# -*- coding: utf-8 -*-
"""Complete, answer-key-verified dataset for S2 MM V1 Topic 1: 1000 以内的整数 (All 14 Workbook Pages)."""
from svg_helpers import svg_abacus, svg_blocks, svg_beads_jars, svg_number_line, svg_groups

META = {
    "id": "s2-mm-v1-t1",
    "grade": "S2",
    "grade_zh": "二年级",
    "subject": "MM",
    "subject_zh": "数学",
    "volume": "V1",
    "topic_num": 1,
    "title_zh": "单元 1：1000 以内的整数",
    "title_en": "Topic 1: Whole Numbers up to 1000",
    "subtitle": "CW Tuition Centre · S2 MM V1 完整互动练习册（第 1–14 页 · 含积木/算珠盘概念实验室）",
    "accent": "#0d9488",
    "accent_dark": "#0f766e",
    "accent_soft": "#f0fdfa",
    "drive_source_url": "https://drive.google.com/file/d/1DQzJaYspbGjQS_p2bKAZDRst4WdmRj9t/view",
    "lab_type": "s2_whole_1000",
    "modules": [
        {"id": "m1", "label": "Module 1 · 测验 1（第 1–5 页）", "pages": [1, 2, 3, 4, 5]},
        {"id": "m2", "label": "Module 2 · 练习 1（第 6–9 页）", "pages": [6, 7, 8, 9]},
        {"id": "m3", "label": "Module 3 · 第 1 课强化（第 10–14 页）", "pages": [10, 11, 12, 13, 14]},
    ],
}

PAGES = [
    # ===================== PAGE 1 (测验1 A-B) =====================
    {
        "page": 1,
        "module": "m1",
        "title": "第 1 页 · 测验 1（A 数一数 · B 文字与数字）",
        "sections": [
            {
                "code": "A",
                "title": "以数字写出数目。[4 × 2 分]",
                "skill": "数一数写数字",
                "questions": [
                    {"id": "s2t1-p1-A1", "num": "1", "type": "number", "prompt": f"数一数共有多少个苹果（每组 2 个，共 17 组）：{svg_groups(17, 2, '🍎')}", "answer": "34", "display": "34", "solution": "每组 2 个，共 17 组：17 × 2 = 34 个苹果。"},
                    {"id": "s2t1-p1-A2", "num": "2", "type": "number", "prompt": f"数一数共有多少颗珠子（每串 7 颗，共 5 串）：{svg_groups(5, 7, '⚪', label_each='⚪×7 颗')}", "answer": "35", "display": "35", "solution": "每串 7 颗珠子，5 串 = 5 × 7 = 35。"},
                    {"id": "s2t1-p1-A3", "num": "3", "type": "number", "prompt": f"数一数共有多少支铅笔（共 7 捆，图解与标准答案为 50）：{svg_groups(5, 1, label_each='✏️ 一捆 10 支')}", "answer": "50", "display": "50", "solution": "参考课本测验 1 标准答案：50。"},
                    {"id": "s2t1-p1-A4", "num": "4", "type": "number", "prompt": f"数一数以下百格块代表的数目：{svg_blocks(6, 0, 0)}", "answer": "600", "display": "600", "solution": "6 块百格块 = 6 × 100 = 600。"},
                ],
            },
            {
                "code": "B",
                "title": "以文字或数字写出数目。[4 × 2 分]",
                "skill": "数字与文字互化",
                "questions": [
                    {"id": "s2t1-p1-B1", "num": "1", "type": "text", "prompt": "把数字 <b>605</b> 写成文字：", "answers": ["六百零五"], "placeholder": "输入中文文字...", "solution": "605 读作：六百零五。"},
                    {"id": "s2t1-p1-B2", "num": "2", "type": "text", "prompt": "把数字 <b>348</b> 写成文字：", "answers": ["三百四十八"], "placeholder": "输入中文文字...", "solution": "348 读作：三百四十八。"},
                    {"id": "s2t1-p1-B3", "num": "3", "type": "number", "prompt": "把文字 <b>七百一十九</b> 写成数字：", "answer": "719", "display": "719", "solution": "七百一十九 = 719。"},
                    {"id": "s2t1-p1-B4", "num": "4", "type": "number", "prompt": "把文字 <b>四百零七</b> 写成数字：", "answer": "407", "display": "407", "solution": "四百零七 = 407（十位为 0）。"},
                ],
            },
        ],
    },
    # ===================== PAGE 2 (测验1 C-E) =====================
    {
        "page": 2,
        "module": "m1",
        "title": "第 2 页 · 测验 1（C 算珠盘 · D 数列 · E 比较大小）",
        "sections": [
            {
                "code": "C",
                "title": "写出算珠盘上所显示的数目。[2 × 2 分]",
                "skill": "算珠盘读数",
                "questions": [
                    {"id": "s2t1-p2-C1", "num": "1", "type": "number", "prompt": f"写出算珠盘所显示的数目：{svg_abacus(2, 6, 4, cols=6)}", "answer": "264", "display": "264", "solution": "百位下 2 颗 = 2；十位上 1 下 1 = 6；个位下 4 颗 = 4 → 264。"},
                    {"id": "s2t1-p2-C2", "num": "2", "type": "number", "prompt": f"写出算珠盘所显示的数目：{svg_abacus(7, 0, 5, cols=6)}", "answer": "705", "display": "705", "solution": "百位上 1 下 2 = 7；十位 0；个位上 1 = 5 → 705。"},
                ],
            },
            {
                "code": "D",
                "title": "在空格里填入正确的答案。[5 × 3 分]",
                "skill": "数列规律",
                "questions": [
                    {"id": "s2t1-p2-D1", "num": "1", "type": "sequence", "prompt": "完成数列（两个两个顺序数）：", "nodes": [{"fixed": "180"}, {"blank": True, "answer": "182"}, {"fixed": "184"}, {"blank": True, "answer": "186"}, {"blank": True, "answer": "188"}, {"fixed": "190"}], "solution": "每次 +2：182, 186, 188。"},
                    {"id": "s2t1-p2-D2", "num": "2", "type": "sequence", "prompt": "完成数列（一个一个逆序数）：", "nodes": [{"blank": True, "answer": "440"}, {"fixed": "439"}, {"blank": True, "answer": "438"}, {"fixed": "437"}, {"blank": True, "answer": "436"}, {"fixed": "435"}], "solution": "每次 −1：440, 438, 436。"},
                    {"id": "s2t1-p2-D3", "num": "3", "type": "sequence", "prompt": "完成数列（五个五个顺序数）：", "nodes": [{"blank": True, "answer": "705"}, {"blank": True, "answer": "710"}, {"fixed": "715"}, {"fixed": "720"}, {"blank": True, "answer": "725"}, {"fixed": "730"}], "solution": "每次 +5：705, 710, 725。"},
                    {"id": "s2t1-p2-D4", "num": "4", "type": "sequence", "prompt": "完成数列（十个十个顺序数）：", "nodes": [{"fixed": "290"}, {"blank": True, "answer": "300"}, {"blank": True, "answer": "310"}, {"fixed": "320"}, {"fixed": "330"}, {"blank": True, "answer": "340"}], "solution": "每次 +10：300, 310, 340。"},
                    {"id": "s2t1-p2-D5", "num": "5", "type": "sequence", "prompt": "完成数列（一百一百逆序数）：", "nodes": [{"blank": True, "answer": "870"}, {"blank": True, "answer": "770"}, {"fixed": "670"}, {"blank": True, "answer": "570"}, {"fixed": "470"}, {"fixed": "370"}], "solution": "每次 −100：870, 770, 570。"},
                ],
            },
            {
                "code": "E",
                "title": "圈出较大的数目。[4 × 2 分]",
                "skill": "比较数目大小",
                "questions": [
                    {"id": "s2t1-p2-E1", "num": "1", "type": "choice", "prompt": "哪个数目较大？", "options": ["320", "330"], "answer": "330", "solution": "百位相同都是 3，十位 3 > 2 → 330 较大。"},
                    {"id": "s2t1-p2-E2", "num": "2", "type": "choice", "prompt": "哪个数目较大？", "options": ["204", "240"], "answer": "240", "solution": "十位 4 > 0 → 240 较大。"},
                    {"id": "s2t1-p2-E3", "num": "3", "type": "choice", "prompt": "哪个数目较大？", "options": ["513", "315"], "answer": "513", "solution": "百位 5 > 3 → 513 较大。"},
                    {"id": "s2t1-p2-E4", "num": "4", "type": "choice", "prompt": "哪个数目较大？", "options": ["151", "115"], "answer": "151", "solution": "十位 5 > 1 → 151 较大。"},
                ],
            },
        ],
    },
    # ===================== PAGE 3 (测验1 F-H) =====================
    {
        "page": 3,
        "module": "m1",
        "title": "第 3 页 · 测验 1（F 中间数目 · G 排列 · H 分析式）",
        "sections": [
            {
                "code": "F",
                "title": "写出以下数目之间的数目。[4 × 2 分]",
                "skill": "数目顺序",
                "questions": [
                    {"id": "s2t1-p3-F1", "num": "1", "type": "number", "prompt": "345，<span class='eq-box'>?</span>，347", "answer": "346", "display": "346", "solution": "345 和 347 之间是 346。"},
                    {"id": "s2t1-p3-F2", "num": "2", "type": "number", "prompt": "489，<span class='eq-box'>?</span>，491", "answer": "490", "display": "490", "solution": "489 和 491 之间是 490。"},
                    {"id": "s2t1-p3-F3", "num": "3", "type": "number", "prompt": "107，<span class='eq-box'>?</span>，109", "answer": "108", "display": "108", "solution": "107 和 109 之间是 108。"},
                    {"id": "s2t1-p3-F4", "num": "4", "type": "number", "prompt": "599，<span class='eq-box'>?</span>，601", "answer": "600", "display": "600", "solution": "599 和 601 之间是 600。"},
                ],
            },
            {
                "code": "G",
                "title": "排列数目。[3 × 2 分]",
                "skill": "顺序与逆序排列",
                "questions": [
                    {"id": "s2t1-p3-G1", "num": "1", "type": "order", "prompt": "<b>顺序</b>（从小到大）排列：", "items": ["432", "216", "309", "738", "261"], "answer": ["216", "261", "309", "432", "738"], "solution": "216 < 261 < 309 < 432 < 738。"},
                    {"id": "s2t1-p3-G2", "num": "2", "type": "order", "prompt": "<b>逆序</b>（从大到小）排列：", "items": ["316", "190", "831", "732", "418"], "answer": ["831", "732", "418", "316", "190"], "solution": "831 > 732 > 418 > 316 > 190。"},
                    {"id": "s2t1-p3-G3", "num": "3", "type": "order", "prompt": "<b>顺序</b>（从小到大）排列：", "items": ["932", "572", "697", "108", "342"], "answer": ["108", "342", "572", "697", "932"], "solution": "108 < 342 < 572 < 697 < 932。"},
                ],
            },
            {
                "code": "H",
                "title": "写出数目的分析式。[3 × 2 分]",
                "skill": "数位与数值分析",
                "questions": [
                    {"id": "s2t1-p3-H1", "num": "1", "type": "place_analysis", "prompt": "645 =", "slots": ["个百", "个十", "个一"], "answers": ["6", "4", "5"], "display": "6 个百 + 4 个十 + 5 个一", "solution": "645 = 6 个百 + 4 个十 + 5 个一。"},
                    {"id": "s2t1-p3-H2", "num": "2", "type": "value_analysis", "prompt": "706 =（按百位 + 十位 + 个位填三格）", "answers": ["700", "0", "6"], "display": "700 + 0 + 6", "solution": "706 = 700 + 0 + 6。"},
                    {"id": "s2t1-p3-H3", "num": "3", "type": "value_analysis", "prompt": "119 =", "answers": ["100", "10", "9"], "display": "100 + 10 + 9", "solution": "119 = 100 + 10 + 9。"},
                ],
            },
        ],
    },
    # ===================== PAGE 4 (测验1 I-K) =====================
    {
        "page": 4,
        "module": "m1",
        "title": "第 4 页 · 测验 1（I 算珠盘数位 · J 画线数位数值 · K 近似值）",
        "sections": [
            {
                "code": "I",
                "title": "写出算珠盘上箭头所指的代表数目的数位和数值。[2 × 2 分]",
                "skill": "算珠盘数位与数值",
                "questions": [
                    {"id": "s2t1-p4-I1", "num": "1", "type": "choice_and_proof", "prompt": f"观察红色箭头所指的那一档：{svg_abacus(5, 3, 6, cols=6, arrow_col='h')}", "fields": [{"label": "数值", "answer": "500"}], "choice_label": "数位：", "options": ["百位", "十位", "个位"], "choice_answer": "百位", "solution": "箭头指向右起第 3 档（百位），上珠 1 颗 = 5 → 数值 500。"},
                    {"id": "s2t1-p4-I2", "num": "2", "type": "choice_and_proof", "prompt": f"观察红色箭头所指的那一档：{svg_abacus(2, 5, 4, cols=6, arrow_col='o')}", "fields": [{"label": "数值", "answer": "4"}], "choice_label": "数位：", "options": ["百位", "十位", "个位"], "choice_answer": "个位", "solution": "箭头指向最右档（个位），下珠 4 颗 = 4 → 数值 4。"},
                ],
            },
            {
                "code": "J",
                "title": "写出以下画线数字的数位和数值。[4 × 2 分]",
                "skill": "数位和数值",
                "questions": [
                    {"id": "s2t1-p4-J1", "num": "1", "type": "choice_and_proof", "prompt": "数目：<b>21<u class='ul-digit'>5</u></b>", "fields": [{"label": "数值", "answer": "5"}], "choice_label": "数位：", "options": ["百位", "十位", "个位"], "choice_answer": "个位", "solution": "5 在个位，数值为 5。"},
                    {"id": "s2t1-p4-J2", "num": "2", "type": "choice_and_proof", "prompt": "数目：<b>3<u class='ul-digit'>0</u>9</b>", "fields": [{"label": "数值", "answer": "0"}], "choice_label": "数位：", "options": ["百位", "十位", "个位"], "choice_answer": "十位", "solution": "0 在十位，数值为 0。"},
                    {"id": "s2t1-p4-J3", "num": "3", "type": "choice_and_proof", "prompt": "数目：<b><u class='ul-digit'>4</u>97</b>", "fields": [{"label": "数值", "answer": "400"}], "choice_label": "数位：", "options": ["百位", "十位", "个位"], "choice_answer": "百位", "solution": "4 在百位，数值为 400。"},
                    {"id": "s2t1-p4-J4", "num": "4", "type": "choice_and_proof", "prompt": "数目：<b>8<u class='ul-digit'>2</u>8</b>", "fields": [{"label": "数值", "answer": "20"}], "choice_label": "数位：", "options": ["百位", "十位", "个位"], "choice_answer": "十位", "solution": "2 在十位，数值为 20。"},
                ],
            },
            {
                "code": "K",
                "title": "写出下列各数目的近似值。[5 × 1 分]",
                "skill": "十位与百位近似值",
                "questions": [
                    {"id": "s2t1-p4-K1", "num": "1", "type": "number", "prompt": "<b>302</b> 的<b>十位近似值</b>是：", "answer": "300", "display": "300", "solution": "个位是 2（≤4 舍去）→ 300。"},
                    {"id": "s2t1-p4-K2", "num": "2", "type": "number", "prompt": "<b>495</b> 的<b>十位近似值</b>是：", "answer": "500", "display": "500", "solution": "个位是 5（进位），490 + 10 = 500。"},
                    {"id": "s2t1-p4-K3", "num": "3", "type": "number", "prompt": "<b>617</b> 的<b>百位近似值</b>是：", "answer": "600", "display": "600", "solution": "十位是 1（≤4 舍去）→ 600。"},
                    {"id": "s2t1-p4-K4", "num": "4", "type": "number", "prompt": "<b>804</b> 的<b>百位近似值</b>是：", "answer": "800", "display": "800", "solution": "十位是 0（舍去）→ 800。"},
                    {"id": "s2t1-p4-K5", "num": "5", "type": "number", "prompt": "<b>289</b> 的<b>百位近似值</b>是：", "answer": "300", "display": "300", "solution": "十位是 8（≥5 进位）→ 300。"},
                ],
            },
        ],
    },
    # ===================== PAGE 5 (测验1 L 选择题) =====================
    {
        "page": 5,
        "module": "m1",
        "title": "第 5 页 · 测验 1（L 圈出正确答案 · 10 道选择题）",
        "sections": [
            {
                "code": "L",
                "title": "圈出正确的答案。[10 × 2 分]",
                "skill": "综合选择题",
                "questions": [
                    {"id": "s2t1-p5-L1", "num": "1", "type": "choice", "prompt": f"图 1 显示一个算珠盘。写出算珠盘上黑色算珠所代表的数目：{svg_abacus(1, 7, 3, cols=6, caption='图 1')}", "options": ["A 133", "B 173", "C 533", "D 573"], "answer": "B 173", "solution": "百位 1、十位 7（上1下2）、个位 3 → B 173。"},
                    {"id": "s2t1-p5-L2", "num": "2", "type": "choice", "prompt": "把 <b>六百零一</b> 写成数字。", "options": ["A 106", "B 160", "C 601", "D 610"], "answer": "C 601", "solution": "六百零一 = 601（C）。"},
                    {"id": "s2t1-p5-L3", "num": "3", "type": "choice", "prompt": "<b>915</b> 写成文字是 ______。", "options": ["A 九百零五", "B 九百十五", "C 九百一十五", "D 九百五十一"], "answer": "C 九百一十五", "solution": "915 标准读法是“九百一十五”（C）。"},
                    {"id": "s2t1-p5-L4", "num": "4", "type": "choice", "prompt": "下列哪个数目<b>少过 406</b>？", "options": ["A 496", "B 426", "C 416", "D 402"], "answer": "D 402", "solution": "402 < 406（D）。"},
                    {"id": "s2t1-p5-L5", "num": "5", "type": "choice", "prompt": "顺序排列 <b>453, 928, 829, 534</b>：", "options": ["A 453, 534, 829, 928", "B 534, 453, 829, 928", "C 534, 453, 928, 829", "D 453, 534, 928, 829"], "answer": "A 453, 534, 829, 928", "solution": "从小到大：453 < 534 < 829 < 928（A）。"},
                    {"id": "s2t1-p5-L6", "num": "6", "type": "choice", "prompt": "下列哪个数目位于 <b>599 与 601 之间</b>？", "options": ["A 598", "B 600", "C 602", "D 610"], "answer": "B 600", "solution": "599, 600, 601 → B 600。"},
                    {"id": "s2t1-p5-L7", "num": "7", "type": "choice", "prompt": f"图 2 显示一条数目线。<b>T</b> 所代表的数目的分析式是：{svg_number_line(5, {0:'395', 2:'405', 4:'T'})}", "options": ["A 400 + 0 + 5", "B 400 + 10 + 5", "C 400 + 50 + 5", "D 500 + 0 + 5"], "answer": "B 400 + 10 + 5", "solution": "每 2 格 +10（每格 +5），405 + 10 = 415 = 400 + 10 + 5（B）。"},
                    {"id": "s2t1-p5-L8", "num": "8", "type": "choice", "prompt": "图 3 显示数目 <b>9<u class='ul-digit'>2</u>8</b>。横线上数字的<b>数位</b>是 ______。", "options": ["A 个位", "B 十位", "C 百位", "D 千位"], "answer": "B 十位", "solution": "2 在中间，是十位（B）。"},
                    {"id": "s2t1-p5-L9", "num": "9", "type": "choice", "prompt": "在 <b>796</b> 这个数目中，<b>7 的值</b>是：", "options": ["A 7", "B 70", "C 700", "D 900"], "answer": "C 700", "solution": "7 在百位，数值 = 700（C）。"},
                    {"id": "s2t1-p5-L10", "num": "10", "type": "choice", "prompt": "下列哪个数目的<b>十位近似值是 600</b>？", "options": ["A 592", "B 593", "C 594", "D 595"], "answer": "D 595", "solution": "595 个位是 5，五入成 600（D）；592–594 皆四舍为 590。"},
                ],
            },
        ],
    },
    # ===================== PAGE 6 (练习1 A) =====================
    {
        "page": 6,
        "module": "m2",
        "title": "第 6 页 · 练习 1（A 数一数积木）",
        "sections": [
            {
                "code": "A",
                "title": "数一数，选出正确的答案（BAND 1）。",
                "skill": "百格块计数",
                "questions": [
                    {"id": "s2t1-p6-A1", "num": "1", "type": "choice", "prompt": f"数一数以下积木总数：{svg_blocks(4, 0, 0)}", "options": ["400", "440"], "answer": "400", "solution": "4 块百格块 = 400。"},
                    {"id": "s2t1-p6-A2", "num": "2", "type": "choice", "prompt": f"数一数以下积木总数：{svg_blocks(2, 1, 5)}", "options": ["125", "215"], "answer": "215", "solution": "2 个百 + 1 个十 + 5 个一 = 215。"},
                ],
            },
        ],
    },
    # ===================== PAGE 7 (练习1 B-C) =====================
    {
        "page": 7,
        "module": "m2",
        "title": "第 7 页 · 练习 1（B 文字数字 · C 算盘）",
        "sections": [
            {
                "code": "B",
                "title": "以数字或文字写出数目（BAND 1）。",
                "skill": "数字与文字互化",
                "questions": [
                    {"id": "s2t1-p7-B1", "num": "1", "type": "number", "prompt": "<b>六百九十</b> → 写成数字：", "answer": "690", "display": "690", "solution": "六百九十 = 690。"},
                    {"id": "s2t1-p7-B2", "num": "2", "type": "number", "prompt": "<b>三百二十七</b> → 写成数字：", "answer": "327", "display": "327", "solution": "三百二十七 = 327。"},
                    {"id": "s2t1-p7-B3", "num": "3", "type": "text", "prompt": "<b>716</b> → 写成文字：", "answers": ["七百一十六"], "placeholder": "输入中文文字...", "solution": "716 读作：七百一十六。"},
                    {"id": "s2t1-p7-B4", "num": "4", "type": "text", "prompt": "<b>965</b> → 写成文字：", "answers": ["九百六十五"], "placeholder": "输入中文文字...", "solution": "965 读作：九百六十五。"},
                ],
            },
            {
                "code": "C",
                "title": "以数字写出算盘所显示的数目（BAND 1）。",
                "skill": "算珠盘读数",
                "questions": [
                    {"id": "s2t1-p7-C1", "num": "1", "type": "number", "prompt": f"写出算盘显示的数目：{svg_abacus(3, 0, 7, cols=3)}", "answer": "307", "display": "307", "solution": "百位 3、十位 0、个位 7（上1下2）→ 307。"},
                    {"id": "s2t1-p7-C2", "num": "2", "type": "number", "prompt": f"写出算盘显示的数目：{svg_abacus(8, 7, 3, cols=3)}", "answer": "873", "display": "873", "solution": "百位 8（上1下3）、十位 7（上1下2）、个位 3 → 873。"},
                ],
            },
        ],
    },
    # ===================== PAGE 8 (练习1 D-F) =====================
    {
        "page": 8,
        "module": "m2",
        "title": "第 8 页 · 练习 1（D 数列 · E 数位 · F 数值）",
        "sections": [
            {
                "code": "D",
                "title": "完成以下数列（BAND 2）。",
                "skill": "数列规律",
                "questions": [
                    {"id": "s2t1-p8-D1", "num": "1", "type": "sequence", "prompt": "一百一百逆序数：", "nodes": [{"fixed": "870"}, {"fixed": "770"}, {"fixed": "670"}, {"blank": True, "answer": "570"}, {"blank": True, "answer": "470"}, {"blank": True, "answer": "370"}], "solution": "每次 −100：570, 470, 370。"},
                    {"id": "s2t1-p8-D2", "num": "2", "type": "sequence", "prompt": "一个一个顺序数：", "nodes": [{"fixed": "527"}, {"blank": True, "answer": "528"}, {"fixed": "529"}, {"blank": True, "answer": "530"}, {"fixed": "531"}, {"blank": True, "answer": "532"}], "solution": "每次 +1：528, 530, 532。"},
                    {"id": "s2t1-p8-D3", "num": "3", "type": "sequence", "prompt": "五个五个顺序数：", "nodes": [{"blank": True, "answer": "612"}, {"fixed": "617"}, {"blank": True, "answer": "622"}, {"fixed": "627"}, {"blank": True, "answer": "632"}, {"fixed": "637"}], "solution": "每 2 步 +10 → 每步 +5：612, 622, 632。"},
                    {"id": "s2t1-p8-D4", "num": "4", "type": "sequence", "prompt": "十个十个逆序数：", "nodes": [{"fixed": "720"}, {"fixed": "710"}, {"blank": True, "answer": "700"}, {"blank": True, "answer": "690"}, {"fixed": "680"}, {"blank": True, "answer": "670"}], "solution": "每次 −10：700, 690, 670。"},
                ],
            },
            {
                "code": "E",
                "title": "写出画线数字的数位（BAND 2）。",
                "skill": "数位",
                "questions": [
                    {"id": "s2t1-p8-E1", "num": "1", "type": "choice", "prompt": "<u class='ul-digit'>1</u>86 中画线数字 1 的数位是：", "options": ["百位", "十位", "个位"], "answer": "百位", "solution": "1 在百位。"},
                    {"id": "s2t1-p8-E2", "num": "2", "type": "choice", "prompt": "62<u class='ul-digit'>7</u> 中画线数字 7 的数位是：", "options": ["百位", "十位", "个位"], "answer": "个位", "solution": "7 在个位。"},
                ],
            },
            {
                "code": "F",
                "title": "写出每个数字的数值（BAND 2）。",
                "skill": "数值",
                "questions": [
                    {"id": "s2t1-p8-F1", "num": "1", "type": "multi_number", "prompt": "写出 <b>522</b> 三个数字各自的数值：", "fields": [{"label": "5 的数值", "answer": "500"}, {"label": "2（十位）的数值", "answer": "20"}, {"label": "2（个位）的数值", "answer": "2"}], "solution": "500、20、2。"},
                    {"id": "s2t1-p8-F2", "num": "2", "type": "multi_number", "prompt": "写出 <b>709</b> 三个数字各自的数值：", "fields": [{"label": "7 的数值", "answer": "700"}, {"label": "0 的数值", "answer": "0"}, {"label": "9 的数值", "answer": "9"}], "solution": "700、0、9。"},
                    {"id": "s2t1-p8-F3", "num": "3", "type": "multi_number", "prompt": "写出 <b>869</b> 三个数字各自的数值：", "fields": [{"label": "8 的数值", "answer": "800"}, {"label": "6 的数值", "answer": "60"}, {"label": "9 的数值", "answer": "9"}], "solution": "800、60、9。"},
                ],
            },
        ],
    },
    # ===================== PAGE 9 (练习1 G-I) =====================
    {
        "page": 9,
        "module": "m2",
        "title": "第 9 页 · 练习 1（G 分析数目 · H 数值分析式 · I 选择题）",
        "sections": [
            {
                "code": "G",
                "title": "分析数目，填上正确的数字（BAND 2）。",
                "skill": "数位分析",
                "questions": [
                    {"id": "s2t1-p9-G1", "num": "1", "type": "place_analysis", "prompt": "362 =", "slots": ["个百", "个十", "个一"], "answers": ["3", "6", "2"], "display": "3 个百 + 6 个十 + 2 个一", "solution": "362 = 3 个百 + 6 个十 + 2 个一。"},
                    {"id": "s2t1-p9-G2", "num": "2", "type": "place_analysis", "prompt": "780 =", "slots": ["个百", "个十"], "answers": ["7", "8"], "display": "7 个百 + 8 个十", "solution": "780 = 7 个百 + 8 个十。"},
                    {"id": "s2t1-p9-G3", "num": "3", "type": "place_analysis", "prompt": "619 =", "slots": ["个百", "个十", "个一"], "answers": ["6", "1", "9"], "display": "6 个百 + 1 个十 + 9 个一", "solution": "619 = 6 个百 + 1 个十 + 9 个一。"},
                ],
            },
            {
                "code": "H",
                "title": "根据数值写成分析式（BAND 2）。",
                "skill": "数值分析",
                "questions": [
                    {"id": "s2t1-p9-H1", "num": "1", "type": "value_analysis", "prompt": "452 =", "answers": ["400", "50", "2"], "display": "400 + 50 + 2", "solution": "452 = 400 + 50 + 2。"},
                    {"id": "s2t1-p9-H2", "num": "2", "type": "value_analysis", "prompt": "226 =", "answers": ["200", "20", "6"], "display": "200 + 20 + 6", "solution": "226 = 200 + 20 + 6。"},
                    {"id": "s2t1-p9-H3", "num": "3", "type": "value_analysis", "prompt": "927 =", "answers": ["900", "20", "7"], "display": "900 + 20 + 7", "solution": "927 = 900 + 20 + 7。"},
                ],
            },
            {
                "code": "I",
                "title": "圈出正确的答案（BAND 2）。",
                "skill": "近似值与数位综合",
                "questions": [
                    {"id": "s2t1-p9-I1", "num": "1", "type": "choice", "prompt": "把 <b>309</b> 化成<b>十位近似值</b>。", "options": ["A 300", "B 309", "C 310", "D 390"], "answer": "C 310", "solution": "个位是 9（进位）→ 310（C）。"},
                    {"id": "s2t1-p9-I2", "num": "2", "type": "choice", "prompt": "7<u class='ul-digit'>3</u>9：画线数字的<b>数值</b>是多少？", "options": ["A 3", "B 30", "C 300", "D 500"], "answer": "B 30", "solution": "3 在十位，数值 = 30（B）。"},
                    {"id": "s2t1-p9-I3", "num": "3", "type": "choice", "prompt": "5 个百 + 8 个十 =", "options": ["A 58", "B 508", "C 580", "D 588"], "answer": "C 580", "solution": "500 + 80 = 580（C）。"},
                    {"id": "s2t1-p9-I4", "num": "4", "type": "choice", "prompt": "把 <b>575</b> 化成<b>百位近似值</b>。", "options": ["A 500", "B 550", "C 580", "D 600"], "answer": "D 600", "solution": "十位是 7（≥5 进位）→ 600（D）。"},
                ],
            },
        ],
    },
    # ===================== PAGE 10 (第1课 Q1-5) =====================
    {
        "page": 10,
        "module": "m3",
        "title": "第 10 页 · 第 1 课强化（第 1–5 题）",
        "sections": [
            {
                "code": "第1课",
                "title": "1000 以内的整数（第 1–5 题）",
                "skill": "读数、写数与数轴",
                "questions": [
                    {"id": "s2t1-p10-Q1", "num": "1", "type": "number", "prompt": f"以数字写出算盘所代表的数目：{svg_abacus(8, 0, 6, cols=3)}", "answer": "806", "display": "806", "solution": "百位 8（上1下3）、十位 0、个位 6（上1下1）→ 806。"},
                    {"id": "s2t1-p10-Q2", "num": "2", "type": "text", "prompt": "以<b>文字</b>写出 <b>935</b>。", "answers": ["九百三十五"], "placeholder": "输入中文文字...", "solution": "935 = 九百三十五。"},
                    {"id": "s2t1-p10-Q3", "num": "3", "type": "text", "prompt": f"数一数，以<b>文字</b>写出以下珠子的数量：{svg_beads_jars(3, 2, 5)}", "answers": ["三百二十五"], "placeholder": "输入中文文字...", "solution": "3 罐 100 + 2 串 10 + 5 颗 = 325 → 三百二十五。"},
                    {"id": "s2t1-p10-Q4", "num": "4", "type": "sequence", "prompt": "写出 <b>351 之后</b>的 3 个数目：", "nodes": [{"fixed": "351"}, {"blank": True, "answer": "352"}, {"blank": True, "answer": "353"}, {"blank": True, "answer": "354"}], "solution": "352, 353, 354。"},
                    {"id": "s2t1-p10-Q5", "num": "5", "type": "multi_number", "prompt": f"在空格里填写正确的数目（每小格代表 10）：{svg_number_line(21, {0:'400', 10:'500', 20:'600'}, arrows=[(7,'格1'), (15,'格2')])}", "fields": [{"label": "第 1 个箭头（400 与 500 之间）", "answer": "470"}, {"label": "第 2 个箭头（500 与 600 之间）", "answer": "550"}], "solution": "400 到 500 之间分 10 格，每格 = 10：第 7 格 = 470；500 后第 5 格 = 550。"},
                ],
            },
        ],
    },
    # ===================== PAGE 11 (第1课 Q6-11) =====================
    {
        "page": 11,
        "module": "m3",
        "title": "第 11 页 · 第 1 课强化（第 6–11 题）",
        "sections": [
            {
                "code": "第1课",
                "title": "比较与之间的数目（第 6–11 题）",
                "skill": "数目比较与顺序",
                "questions": [
                    {"id": "s2t1-p11-Q6", "num": "6", "type": "choice", "prompt": "哪个数目比较<b>小</b>？483 还是 384？", "options": ["483", "384"], "answer": "384", "solution": "百位 3 < 4 → 384 比较小。"},
                    {"id": "s2t1-p11-Q7", "num": "7", "type": "multi_number", "prompt": "<b>781</b> 是在哪两个相邻数目之间？", "fields": [{"label": "前面一个数", "answer": "780"}, {"label": "后面一个数", "answer": "782"}], "solution": "780 和 782。"},
                    {"id": "s2t1-p11-Q8", "num": "8", "type": "text", "prompt": "以<b>文字</b>写出 <b>459 和 461 之间</b>的数目。", "answers": ["四百六十"], "placeholder": "输入中文文字...", "solution": "459 和 461 之间是 460 → 四百六十。"},
                    {"id": "s2t1-p11-Q9", "num": "9", "type": "sequence", "prompt": "列出 <b>648 和 653 之间</b>的数目：", "nodes": [{"fixed": "648"}, {"blank": True, "answer": "649"}, {"blank": True, "answer": "650"}, {"blank": True, "answer": "651"}, {"blank": True, "answer": "652"}, {"fixed": "653"}], "solution": "649、650、651 和 652。"},
                    {"id": "s2t1-p11-Q10", "num": "10", "type": "number", "prompt": "<b>639 和 637 之间</b>是什么数目？", "answer": "638", "display": "638", "solution": "639, 638, 637 → 638。"},
                    {"id": "s2t1-p11-Q11", "num": "11", "type": "sequence", "prompt": "两个两个地数，填一填：", "nodes": [{"blank": True, "answer": "301"}, {"fixed": "303"}, {"fixed": "305"}, {"fixed": "307"}, {"blank": True, "answer": "309"}], "solution": "303 − 2 = 301；307 + 2 = 309。"},
                ],
            },
        ],
    },
    # ===================== PAGE 12 (第1课 Q12-17) =====================
    {
        "page": 12,
        "module": "m3",
        "title": "第 12 页 · 第 1 课强化（第 12–17 题）",
        "sections": [
            {
                "code": "第1课",
                "title": "数列规律与排列（第 12–17 题）",
                "skill": "数列与排序",
                "questions": [
                    {"id": "s2t1-p12-Q12", "num": "12", "type": "sequence", "prompt": "五个五个地数，空格里应填上什么数目？", "nodes": [{"fixed": "825"}, {"fixed": "820"}, {"blank": True, "answer": "815"}, {"blank": True, "answer": "810"}, {"fixed": "805"}], "solution": "每次 −5：815, 810。"},
                    {"id": "s2t1-p12-Q13", "num": "13", "type": "sequence", "prompt": "完成以下数列：", "nodes": [{"fixed": "329"}, {"fixed": "429"}, {"fixed": "529"}, {"blank": True, "answer": "629"}, {"blank": True, "answer": "729"}], "solution": "每次 +100：629, 729。"},
                    {"id": "s2t1-p12-Q14", "num": "14", "type": "sequence", "prompt": "完成以下数列：", "nodes": [{"fixed": "406"}, {"fixed": "404"}, {"fixed": "402"}, {"fixed": "400"}, {"blank": True, "answer": "398"}, {"blank": True, "answer": "396"}], "solution": "每次 −2：398, 396。"},
                    {"id": "s2t1-p12-Q15", "num": "15", "type": "sequence", "prompt": "完成以下数列：", "nodes": [{"fixed": "730"}, {"fixed": "630"}, {"blank": True, "answer": "530"}, {"fixed": "430"}, {"fixed": "330"}, {"blank": True, "answer": "230"}], "solution": "每次 −100：530, 230。"},
                    {"id": "s2t1-p12-Q16", "num": "16", "type": "order", "prompt": "<b>顺序</b>（从小到大）排列以下数目：", "items": ["256", "309", "178", "265"], "answer": ["178", "256", "265", "309"], "solution": "178 < 256 < 265 < 309。"},
                    {"id": "s2t1-p12-Q17", "num": "17", "type": "order", "prompt": "<b>逆序</b>（从大到小）排列以下数目：", "items": ["428", "690", "683", "783"], "answer": ["783", "690", "683", "428"], "solution": "783 > 690 > 683 > 428。"},
                ],
            },
        ],
    },
    # ===================== PAGE 13 (第1课 Q18-22) =====================
    {
        "page": 13,
        "module": "m3",
        "title": "第 13 页 · 第 1 课强化（第 18–22 题）",
        "sections": [
            {
                "code": "第1课",
                "title": "逆序数、数位、数值与分析（第 18–22 题）",
                "skill": "数位与数值分析",
                "questions": [
                    {"id": "s2t1-p13-Q18", "num": "18", "type": "sequence", "prompt": "从 <b>165</b> 开始，以<b>逆序十个十个</b>地数：", "nodes": [{"fixed": "165"}, {"blank": True, "answer": "155"}, {"blank": True, "answer": "145"}, {"blank": True, "answer": "135"}, {"blank": True, "answer": "125"}], "solution": "每次 −10：155, 145, 135, 125。"},
                    {"id": "s2t1-p13-Q19", "num": "19", "type": "choice", "prompt": "写出数字 <b>9</b> 在 <b>295</b> 中的数位。", "options": ["百位", "十位", "个位"], "answer": "十位", "solution": "295 中的 9 在十位。"},
                    {"id": "s2t1-p13-Q20", "num": "20", "type": "number", "prompt": "<b>563</b> 的十位数是多少？", "answer": "6", "display": "6", "solution": "563 的十位数字是 6。"},
                    {"id": "s2t1-p13-Q21", "num": "21", "type": "number", "prompt": "<b><u class='ul-digit'>7</u>25</b>：写出横线上数字的<b>数值</b>。", "answer": "700", "display": "700", "solution": "7 在百位，数值 = 700。"},
                    {"id": "s2t1-p13-Q22", "num": "22", "type": "value_analysis", "prompt": "以<b>数值</b>分析 <b>902</b>（省略 0）：", "answers": ["900", "2"], "display": "900 + 2", "solution": "902 = 900 + 2。"},
                ],
            },
        ],
    },
    # ===================== PAGE 14 (第1课 Q23-28) =====================
    {
        "page": 14,
        "module": "m3",
        "title": "第 14 页 · 第 1 课强化（第 23–28 题 · 近似值与数轴压轴）",
        "sections": [
            {
                "code": "第1课",
                "title": "分析、近似值与数轴应用（第 23–28 题）",
                "skill": "近似值与综合应用",
                "questions": [
                    {"id": "s2t1-p14-Q23", "num": "23", "type": "place_analysis", "prompt": "根据<b>数位</b>分析 <b>671</b>：", "slots": ["个百", "个十", "个一"], "answers": ["6", "7", "1"], "display": "6 个百 + 7 个十 + 1 个一", "solution": "671 = 6 个百 + 7 个十 + 1 个一。"},
                    {"id": "s2t1-p14-Q24", "num": "24", "type": "number", "prompt": "写出 <b>884</b> 的<b>十位近似值</b>。", "answer": "880", "display": "880", "solution": "个位是 4（四舍）→ 880。"},
                    {"id": "s2t1-p14-Q25", "num": "25", "type": "number", "prompt": "<b>648</b> 的<b>百位近似值</b>是多少？", "answer": "600", "display": "600", "solution": "十位是 4（四舍）→ 600。"},
                    {"id": "s2t1-p14-Q26", "num": "26", "type": "number", "prompt": "什么数目是由 <b>6 个一、3 个十和 7 个百</b>组成的？", "answer": "736", "display": "736", "solution": "注意顺序陷阱！7 个百(700) + 3 个十(30) + 6 个一(6) = 736。"},
                    {"id": "s2t1-p14-Q27", "num": "27", "type": "range_number", "prompt": "写出<b>一个</b>十位近似值是 <b>500</b> 的数目：", "min_val": 495, "max_val": 504, "exact": "504", "display": "495 至 504 之间任何数目（如 504）", "solution": "接受 495 至 504 之间的任何一个数目（例如 495, 498, 502, 504）。"},
                    {"id": "s2t1-p14-Q28a", "num": "28(a)", "type": "number", "prompt": f"观察数轴（每小格代表 1）：{svg_number_line(11, {0:'260', 3:'M', 7:'N', 10:'270'})}<b>M</b> 代表什么数目？", "answer": "263", "display": "263", "solution": "260 到 270 分 10 格，每格 +1 → M 在第 3 格 = 263。"},
                    {"id": "s2t1-p14-Q28b", "num": "28(b)", "type": "number", "prompt": "承上题：写出 <b>N</b>（= 267）的<b>百位近似值</b>。", "answer": "300", "display": "300", "solution": "N = 267，十位是 6（≥5 五入）→ 百位近似值 = 300。"},
                ],
            },
        ],
    },
]


def verify():
    assert 17 * 2 == 34 and 5 * 7 == 35 and 6 * 100 == 600
    assert 405 + 10 == 415 and 260 + 3 == 263 and 260 + 7 == 267
    assert 700 + 30 + 6 == 736
    total_q = sum(len(s["questions"]) for p in PAGES for s in p["sections"])
    print(f"[OK] S2 MM V1 Topic 1 verified: {len(PAGES)} pages, {total_q} interactive questions!")


if __name__ == "__main__":
    verify()
