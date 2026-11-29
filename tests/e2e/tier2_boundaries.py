# -*- coding: utf-8 -*-
"""Tier 2: Boundary & Corner Cases (28 opaque-box E2E tests: T2-A1 .. T2-E5)."""
from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Tuple

from harness import (
    E2EEnv,
    click_card_check,
    close_whiteboard_safely,
    discover_live_filter_groups,
    find_question_instances,
    find_twin_teacher_rel,
    get_fb_info,
    is_card_ok,
    is_sol_visible,
    iter_questions,
    parse_progress_fraction,
    solve_question_via_dom,
    strip_html_tags,
    test_case,
    verify_teacher_fill_populated_page,
)


def _first_compiled_pair(env: E2EEnv):
    student_wbs = env.compiled_workbooks("student")
    assert student_wbs, "No compiled Student workbooks found on disk"
    swb = next((w for w in student_wbs if w["grade"] == "S2"), student_wbs[0])
    trel = find_twin_teacher_rel(swb["rel_path"])
    twb = next((w for w in env.compiled_workbooks("teacher") if w["rel_path"] == trel), None)
    assert twb is not None, f"Missing Teacher twin for {swb['rel_path']}: {trel}"
    return swb, twb


def _collect_clickable_strings(q: Dict[str, Any]) -> List[str]:
    qt = q.get("type")
    out: List[str] = []
    if qt == "choice":
        out.extend(str(o) for o in q.get("options", []))
    elif qt == "order":
        out.extend(str(it) for it in q.get("items", []))
    elif qt == "classify":
        out.extend(str(it) for it in q.get("items", []))
    elif qt == "equation_unknown":
        out.extend(str(o) for o in q.get("eq_options", []))
    elif qt == "choice_and_proof":
        out.extend(str(o) for o in q.get("options", []))
    elif qt == "inline_choice":
        for seg in q.get("segments", []):
            if isinstance(seg, dict):
                out.extend(str(o) for o in seg.get("options", []))
    elif qt == "word_bank":
        out.extend(str(w) for w in q.get("bank", []))
    elif qt == "multi_select":
        out.extend(str(o) for o in q.get("options", []))
    return out


# Tone-mark <-> tone-number helpers for opaque-box Pinyin testing (T2-B4)
_TONE_VOWEL_MAP = {
    "ā": ("a", 1), "á": ("a", 2), "ǎ": ("a", 3), "à": ("a", 4),
    "ē": ("e", 1), "é": ("e", 2), "ě": ("e", 3), "è": ("e", 4),
    "ī": ("i", 1), "í": ("i", 2), "ǐ": ("i", 3), "ì": ("i", 4),
    "ō": ("o", 1), "ó": ("o", 2), "ǒ": ("o", 3), "ò": ("o", 4),
    "ū": ("u", 1), "ú": ("u", 2), "ǔ": ("u", 3), "ù": ("u", 4),
    "ǖ": ("v", 1), "ǘ": ("v", 2), "ǚ": ("v", 3), "ǜ": ("v", 4),
}
_NUM_TO_TONE = {
    "a": ["ā", "á", "ǎ", "à"],
    "e": ["ē", "é", "ě", "è"],
    "i": ["ī", "í", "ǐ", "ì"],
    "o": ["ō", "ó", "ǒ", "ò"],
    "u": ["ū", "ú", "ǔ", "ù"],
    "ü": ["ǖ", "ǘ", "ǚ", "ǜ"],
    "v": ["ǖ", "ǘ", "ǚ", "ǜ"],
}


def _pinyin_to_numbered(syl: str) -> str:
    tokens = syl.strip().split()
    out = []
    for tok in tokens:
        tone = 0
        chars = []
        for ch in tok:
            low = ch.lower()
            if low in _TONE_VOWEL_MAP:
                base, t = _TONE_VOWEL_MAP[low]
                tone = t
                chars.append(base)
            else:
                chars.append(ch)
        out.append("".join(chars) + (str(tone) if tone else ""))
    return " ".join(out)


def _pinyin_to_marked(syl: str) -> str:
    tokens = syl.strip().split()
    out = []
    for tok in tokens:
        m = re.match(r"^([a-zA-ZüÜvV]+)([1-4])$", tok)
        if not m:
            out.append(tok)
            continue
        body, tone = m.group(1).lower(), int(m.group(2))
        if "a" in body:
            rep = "a"
        elif "e" in body:
            rep = "e"
        elif "ou" in body:
            rep = "o"
        else:
            vowels = [c for c in body if c in "iouüv"]
            rep = vowels[-1] if vowels else ""
        if rep and rep in _NUM_TO_TONE:
            idx = body.rfind(rep) if rep not in ("a", "e", "o") else body.find(rep)
            body = body[:idx] + _NUM_TO_TONE[rep][tone - 1] + body[idx + 1:]
        out.append(body)
    return " ".join(out)


# ============================================================================
# Group 2A: Special Characters, Quotes, Apostrophes & HTML Entities (6 tests)
# ============================================================================

@test_case("T2-A1", 2, "Zero Unescaped String Interpolation in Interactive onclick Attributes", gate="M1")
def t2_a1_index_based_onclick_handlers(env: E2EEnv) -> None:
    student_wbs = env.compiled_workbooks("student")
    assert student_wbs, "No compiled Student workbooks discovered"

    # Check both rendered DOM onclick attributes AND compiled script templates
    # for safe index-based dispatch on choice/order/classify/equation_unknown/choice_and_proof
    unsafe_hits: List[str] = []
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        target_types = ("choice", "order", "classify", "equation_unknown", "choice_and_proof")
        for qt in target_types:
            hits = find_question_instances(student_wbs, qt)
            if not hits:
                continue
            wb, pg_num, q = hits[0]
            env.goto_fresh_hash(page, env.url_for(wb["rel_path"], f"#page={pg_num}"))
            qid = q["id"]
            if qt == "choice":
                btns = page.locator(f"#ch-{qid} .choice-btn")
            elif qt == "order":
                btns = page.locator(f"#ob-{qid} .order-chip")
            elif qt == "classify":
                btns = page.locator(f"#cb-{qid} .order-chip")
            elif qt == "equation_unknown":
                btns = page.locator(f"#eqch-{qid} .choice-btn")
            else:
                btns = page.locator(f"#cpch-{qid} .choice-btn")

            assert btns.count() > 0, f"{qt} #{qid}: expected interactive buttons"
            onclick = (btns.first.get_attribute("onclick") or "").strip()
            # Index-based handlers pass numeric index (e.g. pickChoice('qid', 0, this) or orderPick('qid', 0))
            # NOT a quoted raw option string as the 2nd/3rd argument!
            if re.search(r"\(\s*'[^']+'\s*,\s*'[^']+'", onclick) or re.search(r",\s*\d+\s*,\s*'[^']+'", onclick):
                unsafe_hits.append(f"{qt} ({wb['id']}#{qid}): onclick={onclick!r}")
        diag.assert_clean("T2-A1", allow_external=False)
    finally:
        ctx.close()

    assert not unsafe_hits, (
        f"[M1-GATE Feature #3] Interactive buttons still interpolate raw string literals into onclick "
        f"(expected safe index-based handlers): {unsafe_hits[:5]}"
    )


@test_case("T2-A2", 2, "Apostrophes in Clickable Options (don't, Chandran's, it's)", gate="CONTENT")
def t2_a2_apostrophes_in_clickable_options(env: E2EEnv) -> None:
    student_wbs = env.compiled_workbooks("student")
    target_hit: Optional[Tuple[Dict[str, Any], int, Dict[str, Any]]] = None
    for wb in student_wbs:
        for pg, _sec, q in iter_questions(wb["data"]):
            strings = _collect_clickable_strings(q)
            if any("'" in s for s in strings):
                target_hit = (wb, pg["page"], q)
                break
        if target_hit:
            break

    assert target_hit is not None, (
        "[CONTENT-GATE Features #3,#21-#28] No compiled workbook currently has clickable options containing "
        "apostrophes (e.g. don't, Chandran's) — awaiting M5/M6 BM & ENG content"
    )

    wb, pg_num, q = target_hit
    ctx, page, diag = env.open_page(env.url_for(wb["rel_path"], f"#page={pg_num}"), block_external=True)
    try:
        solve_question_via_dom(page, q, wrong=False)
        assert is_card_ok(page, q["id"]), (
            f"Apostrophe option question {wb['id']}#{q['id']} ({q['type']}) failed to grade as state-ok"
        )
        diag.assert_clean("T2-A2", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-A3", 2, 'Double Quotes & Dialogue Marks ("Hello", “...”) in Options/Inputs', gate="CONTENT")
def t2_a3_double_quotes_and_dialogue_marks(env: E2EEnv) -> None:
    student_wbs = env.compiled_workbooks("student")
    quote_chars = ('"', "“", "”")
    target_hit: Optional[Tuple[Dict[str, Any], int, Dict[str, Any]]] = None

    for wb in student_wbs:
        for pg, _sec, q in iter_questions(wb["data"]):
            strings = _collect_clickable_strings(q)
            if q.get("type") == "text":
                strings.extend(str(a) for a in q.get("answers", []))
            if any(any(qc in s for qc in quote_chars) for s in strings):
                target_hit = (wb, pg["page"], q)
                break
        if target_hit:
            break

    assert target_hit is not None, (
        '[CONTENT-GATE Features #3,#17-#28] No compiled workbook currently has options or text answers '
        'containing double quotes / dialogue marks (" / “ / ”) — awaiting M4-M6 BC/BM/ENG content'
    )

    wb, pg_num, q = target_hit
    ctx, page, diag = env.open_page(env.url_for(wb["rel_path"], f"#page={pg_num}"), block_external=True)
    try:
        card_text = page.locator(f"#card-{q['id']}").inner_text()
        assert 'onclick="' not in card_text, f"Broken HTML attribute leaked into card text on #{q['id']}"
        solve_question_via_dom(page, q, wrong=False)
        assert is_card_ok(page, q["id"]), (
            f"Quoted option/text question {wb['id']}#{q['id']} failed to grade as state-ok"
        )
        diag.assert_clean("T2-A3", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-A4", 2, "HTML Markup & Entities Inside Options/Prompts (<sup>, <sub>, <, >)")
def t2_a4_html_markup_and_entities(env: E2EEnv) -> None:
    student_wbs = env.compiled_workbooks("student")
    hits: List[Tuple[Dict[str, Any], int, Dict[str, Any]]] = []

    for wb in student_wbs:
        for pg, _sec, q in iter_questions(wb["data"]):
            opt_strs = _collect_clickable_strings(q)
            prompt = str(q.get("prompt", ""))
            has_html_opt = any(tok in s for s in opt_strs for tok in ("<sup", "<sub", "<span", "&lt;", "&gt;", "&amp;", "<", ">"))
            has_html_prompt = any(tok in prompt for tok in ("<sup", "<sub", "&lt;", "&gt;", "<b>"))
            if has_html_opt or (has_html_prompt and q.get("type") in ("choice", "fraction", "number")):
                hits.append((wb, pg["page"], q))
                if len(hits) >= 3:
                    break
        if len(hits) >= 3:
            break

    assert hits, "Expected at least 1 compiled question containing HTML tags or entities in options/prompt"
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for wb, pg_num, q in hits:
            env.goto_fresh_hash(page, env.url_for(wb["rel_path"], f"#page={pg_num}"))
            card_txt = page.locator(f"#card-{q['id']}").inner_text()
            assert 'onclick="' not in card_txt and 'class="' not in card_txt, (
                f"Broken HTML attribute text rendered on {wb['id']}#{q['id']}"
            )
            solve_question_via_dom(page, q, wrong=False)
            assert is_card_ok(page, q["id"]), f"HTML-markup question {wb['id']}#{q['id']} failed grading"
        diag.assert_clean("T2-A4", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-A5", 2, "Unicode & CJK/Malay Diacritics in Text Inputs")
def t2_a5_unicode_and_diacritics_text_inputs(env: E2EEnv) -> None:
    hits = find_question_instances(env.compiled_workbooks("student"), "text")
    assert hits, "No compiled 'text' question found"
    wb, pg_num, q = hits[0]

    ctx, page, diag = env.open_page(env.url_for(wb["rel_path"], f"#page={pg_num}"), block_external=True)
    try:
        inp = page.locator(f"#inp-{q['id']}")
        # Submit Unicode diacritics + full-width CJK wrong string
        wrong_unicode = "测试答案·méng·ēn·diacritíc，。"
        inp.fill(wrong_unicode)
        assert inp.input_value() == wrong_unicode, "Unicode input value corrupted by DOM"
        click_card_check(page, q["id"])
        assert not is_card_ok(page, q["id"]), "Wrong Unicode text unexpectedly passed"

        # Now submit genuine answer -> must pass cleanly
        solve_question_via_dom(page, q, wrong=False)
        assert is_card_ok(page, q["id"]), f"Valid Unicode/CJK answer failed on {wb['id']}#{q['id']}"
        diag.assert_clean("T2-A5", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-A6", 2, "HTML/Script Injection Payloads in Text & Number Inputs (XSS Defense)")
def t2_a6_xss_injection_defense(env: E2EEnv) -> None:
    student_wbs = env.compiled_workbooks("student")
    text_hit = find_question_instances(student_wbs, "text")[0]
    num_hit = find_question_instances(student_wbs, "number")[0]
    payloads = [
        '<img src=x onerror="window.__xss=1">',
        "<b>test</b><script>window.__xss=2</script>",
    ]

    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for label, (wb, pg_num, q) in (("text", text_hit), ("number", num_hit)):
            env.goto_fresh_hash(page, env.url_for(wb["rel_path"], f"#page={pg_num}"))
            for payload in payloads:
                page.locator(f"#inp-{q['id']}").fill(payload)
                click_card_check(page, q["id"])
                assert page.evaluate("() => window.__xss") is None, (
                    f"XSS payload executed on {label} #{q['id']}: {payload}"
                )
                assert not is_card_ok(page, q["id"]), (
                    f"XSS payload unexpectedly marked correct on {label} #{q['id']}"
                )
        diag.assert_clean("T2-A6", allow_external=False)
    finally:
        ctx.close()


# ============================================================================
# Group 2B: Punctuation, Case Sensitivity, Pinyin & Keyword Grading (5 tests)
# ============================================================================

@test_case("T2-B1", 2, "Default Case-Insensitive & Whitespace/Punctuation-Tolerant text Grading")
def t2_b1_default_text_tolerance(env: E2EEnv) -> None:
    hits = [
        h for h in find_question_instances(env.compiled_workbooks("student"), "text")
        if not h[2].get("case_sensitive") and not h[2].get("keep_punct") and h[2].get("answers")
    ]
    assert hits, "No default 'text' question found"
    # Prefer one with ASCII letters if available to test case-insensitivity too
    ascii_hit = next((h for h in hits if re.search(r"[A-Za-z]", str(h[2]["answers"][0]))), hits[0])
    wb, pg_num, q = ascii_hit
    ans = str(q["answers"][0])

    # Build a padded + case-swapped + punctuation-sprinkled variant
    variant = f"  {ans.swapcase()} ， "

    ctx, page, diag = env.open_page(env.url_for(wb["rel_path"], f"#page={pg_num}"), block_external=True)
    try:
        page.locator(f"#inp-{q['id']}").fill(variant)
        click_card_check(page, q["id"])
        assert is_card_ok(page, q["id"]), (
            f"Default text question {wb['id']}#{q['id']} rejected tolerant variant {variant!r} for {ans!r}"
        )
        diag.assert_clean("T2-B1", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-B2", 2, "case_sensitive: true Enforcement", gate="CONTENT")
def t2_b2_case_sensitive_enforcement(env: E2EEnv) -> None:
    hits: List[Tuple[Dict[str, Any], int, Dict[str, Any], Optional[int]]] = []
    for wb in env.compiled_workbooks("student"):
        for pg, _sec, q in iter_questions(wb["data"]):
            if q.get("type") == "text" and q.get("case_sensitive") and q.get("answers"):
                ans = str(q["answers"][0])
                if ans != ans.lower() or ans != ans.upper():
                    hits.append((wb, pg["page"], q, None))
            elif q.get("type") == "multi_text":
                for fi, f in enumerate(q.get("fields", [])):
                    if f.get("case_sensitive") and f.get("answers"):
                        ans = str(f["answers"][0])
                        if ans != ans.lower() or ans != ans.upper():
                            hits.append((wb, pg["page"], q, fi))

    assert hits, (
        "[CONTENT-GATE Features #3,#21-#28] No compiled question currently uses case_sensitive=true "
        "— awaiting M5/M6 BM & ENG content"
    )
    wb, pg_num, q, field_idx = hits[0]
    ctx, page, diag = env.open_page(env.url_for(wb["rel_path"], f"#page={pg_num}"), block_external=True)
    try:
        if field_idx is None:
            ans = str(q["answers"][0])
            wrong_case = ans.lower() if ans != ans.lower() else ans.upper()
            page.locator(f"#inp-{q['id']}").fill(wrong_case)
            click_card_check(page, q["id"])
            assert not is_card_ok(page, q["id"]), f"case_sensitive question accepted wrong case {wrong_case!r}"
            page.locator(f"#inp-{q['id']}").fill(ans)
            click_card_check(page, q["id"])
            assert is_card_ok(page, q["id"]), f"case_sensitive question rejected exact case {ans!r}"
        else:
            inputs = page.locator(f"#card-{q['id']} input")
            for i, f in enumerate(q["fields"]):
                a = str(f["answers"][0])
                val = (a.lower() if a != a.lower() else a.upper()) if i == field_idx else a
                inputs.nth(i).fill(val)
            click_card_check(page, q["id"])
            assert not is_card_ok(page, q["id"]), "multi_text case_sensitive accepted wrong case"
            solve_question_via_dom(page, q, wrong=False)
            assert is_card_ok(page, q["id"]), "multi_text case_sensitive rejected exact case"
        diag.assert_clean("T2-B2", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-B3", 2, "keep_punct: true Enforcement", gate="CONTENT")
def t2_b3_keep_punct_enforcement(env: E2EEnv) -> None:
    punct_re = re.compile(r"[.,!?;:'\"，。！？；：、]")
    hits: List[Tuple[Dict[str, Any], int, Dict[str, Any], Optional[int]]] = []
    for wb in env.compiled_workbooks("student"):
        for pg, _sec, q in iter_questions(wb["data"]):
            if q.get("type") == "text" and q.get("keep_punct") and q.get("answers"):
                if punct_re.search(str(q["answers"][0])):
                    hits.append((wb, pg["page"], q, None))
            elif q.get("type") == "multi_text":
                for fi, f in enumerate(q.get("fields", [])):
                    if f.get("keep_punct") and f.get("answers") and punct_re.search(str(f["answers"][0])):
                        hits.append((wb, pg["page"], q, fi))

    assert hits, (
        "[CONTENT-GATE Features #3,#21-#28] No compiled question currently uses keep_punct=true "
        "— awaiting M4-M6 BC/BM/ENG content"
    )
    wb, pg_num, q, field_idx = hits[0]
    ctx, page, diag = env.open_page(env.url_for(wb["rel_path"], f"#page={pg_num}"), block_external=True)
    try:
        if field_idx is None:
            ans = str(q["answers"][0])
            stripped = punct_re.sub("", ans)
            page.locator(f"#inp-{q['id']}").fill(stripped)
            click_card_check(page, q["id"])
            assert not is_card_ok(page, q["id"]), f"keep_punct question accepted stripped {stripped!r}"
            page.locator(f"#inp-{q['id']}").fill(ans)
            click_card_check(page, q["id"])
            assert is_card_ok(page, q["id"]), f"keep_punct question rejected exact {ans!r}"
        else:
            inputs = page.locator(f"#card-{q['id']} input")
            for i, f in enumerate(q["fields"]):
                a = str(f["answers"][0])
                inputs.nth(i).fill(punct_re.sub("", a) if i == field_idx else a)
            click_card_check(page, q["id"])
            assert not is_card_ok(page, q["id"]), "multi_text keep_punct accepted stripped punctuation"
            solve_question_via_dom(page, q, wrong=False)
            assert is_card_ok(page, q["id"]), "multi_text keep_punct rejected exact punctuation"
        diag.assert_clean("T2-B3", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-B4", 2, "Pinyin Tone Normalization (pinyin_mode: true, hao3 <-> hǎo)", gate="CONTENT")
def t2_b4_pinyin_tone_normalization(env: E2EEnv) -> None:
    hits: List[Tuple[Dict[str, Any], int, Dict[str, Any], Optional[int]]] = []
    for wb in env.compiled_workbooks("student"):
        for pg, _sec, q in iter_questions(wb["data"]):
            if q.get("type") == "text" and q.get("pinyin_mode") and q.get("answers"):
                hits.append((wb, pg["page"], q, None))
            elif q.get("type") == "multi_text":
                for fi, f in enumerate(q.get("fields", [])):
                    if f.get("pinyin_mode") and f.get("answers"):
                        hits.append((wb, pg["page"], q, fi))

    assert hits, (
        "[CONTENT-GATE Features #3,#17-#20] No compiled S2 BC workbook currently contains pinyin_mode=true "
        "— awaiting M4 BC content"
    )
    wb, pg_num, q, field_idx = hits[0]
    raw_ans = str(q["answers"][0] if field_idx is None else q["fields"][field_idx]["answers"][0])
    numbered = _pinyin_to_numbered(raw_ans)
    marked = _pinyin_to_marked(numbered)
    # Construct a guaranteed wrong-tone form
    wrong_tone = re.sub(r"[1-4]", lambda m: "1" if m.group(0) != "1" else "4", numbered, count=1)
    if wrong_tone == numbered:
        wrong_tone = numbered + "4"

    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        # 1. Wrong tone -> REJECTED
        env.goto_fresh_hash(page, env.url_for(wb["rel_path"], f"#page={pg_num}"))
        if field_idx is None:
            page.locator(f"#inp-{q['id']}").fill(wrong_tone)
        else:
            inputs = page.locator(f"#card-{q['id']} input")
            for i, f in enumerate(q["fields"]):
                inputs.nth(i).fill(wrong_tone if i == field_idx else str(f["answers"][0]))
        click_card_check(page, q["id"])
        assert not is_card_ok(page, q["id"]), f"pinyin_mode accepted wrong tone {wrong_tone!r} for {raw_ans!r}"

        # 2. ASCII numbered form (e.g. hao3) -> ACCEPTED
        if field_idx is None:
            page.locator(f"#inp-{q['id']}").fill(numbered)
        else:
            inputs = page.locator(f"#card-{q['id']} input")
            for i, f in enumerate(q["fields"]):
                inputs.nth(i).fill(numbered if i == field_idx else str(f["answers"][0]))
        click_card_check(page, q["id"])
        assert is_card_ok(page, q["id"]), f"pinyin_mode rejected ASCII numbered form {numbered!r}"

        # 3. Fresh context -> tone-marked Unicode form (e.g. hǎo) -> ACCEPTED
        ctx2, page2, diag2 = env.open_page(env.url_for(wb["rel_path"], f"#page={pg_num}"), block_external=True)
        try:
            if field_idx is None:
                page2.locator(f"#inp-{q['id']}").fill(marked)
            else:
                inputs2 = page2.locator(f"#card-{q['id']} input")
                for i, f in enumerate(q["fields"]):
                    inputs2.nth(i).fill(marked if i == field_idx else str(f["answers"][0]))
            click_card_check(page2, q["id"])
            assert is_card_ok(page2, q["id"]), f"pinyin_mode rejected Unicode tone-marked form {marked!r}"
            diag2.assert_clean("T2-B4-marked", allow_external=False)
        finally:
            ctx2.close()
        diag.assert_clean("T2-B4", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-B5", 2, "Keyword Rubric Grading (accept_keywords)", gate="CONTENT")
def t2_b5_keyword_rubric_grading(env: E2EEnv) -> None:
    hits: List[Tuple[Dict[str, Any], int, Dict[str, Any]]] = []
    for wb in env.compiled_workbooks("student"):
        for pg, _sec, q in iter_questions(wb["data"]):
            if q.get("type") == "text" and q.get("accept_keywords"):
                hits.append((wb, pg["page"], q))

    assert hits, (
        "[CONTENT-GATE Features #3,#13-#28] No compiled workbook currently uses accept_keywords "
        "— awaiting M3-M6 SC/BC/BM/ENG content"
    )
    # Prefer a question with >= 2 keyword groups so partial-group rejection is also exercised
    wb, pg_num, q = next((h for h in hits if len(h[2]["accept_keywords"]) >= 2), hits[0])
    groups = q["accept_keywords"]

    ctx, page, diag = env.open_page(env.url_for(wb["rel_path"], f"#page={pg_num}"), block_external=True)
    try:
        inp = page.locator(f"#inp-{q['id']}")
        # 1. Irrelevant sentence -> REJECTED
        inp.fill("This completely unrelated placeholder text xyz999")
        click_card_check(page, q["id"])
        assert not is_card_ok(page, q["id"]), "accept_keywords passed irrelevant sentence"

        # 2. Only 1 of multiple required keyword groups -> REJECTED
        if len(groups) >= 2:
            inp.fill(str(groups[0][0]))
            click_card_check(page, q["id"])
            assert not is_card_ok(page, q["id"]), (
                f"accept_keywords passed partial 1/{len(groups)} keyword group on #{q['id']}"
            )

        # 3. One keyword from every required group -> ACCEPTED
        full_sentence = " ".join(str(g[0]) for g in groups if g)
        inp.fill(full_sentence)
        click_card_check(page, q["id"])
        assert is_card_ok(page, q["id"]), (
            f"accept_keywords rejected valid keyword sentence {full_sentence!r} on #{q['id']}"
        )
        diag.assert_clean("T2-B5", allow_external=False)
    finally:
        ctx.close()


# ============================================================================
# Group 2C: Currency & Numeric Edge Cases (6 tests)
# ============================================================================

@test_case("T2-C1", 2, "Currency Prefix (RM / rm) & % Stripping in decimal", gate="M1")
def t2_c1_decimal_rm_and_percent_stripping(env: E2EEnv) -> None:
    hits = find_question_instances(env.compiled_workbooks("student"), "decimal")
    assert hits, "No compiled 'decimal' question discovered"
    wb, pg_num, q = hits[0]
    ans = str(q["answer"])

    for variant_label, val in (
        ("RM prefix", f"RM{ans}"),
        ("rm + space prefix", f"rm {ans}"),
        ("% suffix", f"{ans}%"),
    ):
        ctx, page, diag = env.open_page(env.url_for(wb["rel_path"], f"#page={pg_num}"), block_external=True)
        try:
            page.locator(f"#inp-{q['id']}").fill(val)
            click_card_check(page, q["id"])
            assert is_card_ok(page, q["id"]), (
                f"[M1-GATE Feature #3] decimal question {wb['id']}#{q['id']} rejected {variant_label} ({val!r}) "
                f"— Engine v2 must strip leading RM/rm and trailing %"
            )
            diag.assert_clean(f"T2-C1-{variant_label}", allow_external=False)
        finally:
            ctx.close()


@test_case("T2-C2", 2, "Zero (0) Input Handling Across range_number, number, decimal, divrem", gate="M1")
def t2_c2_zero_input_handling(env: E2EEnv) -> None:
    student_wbs = env.compiled_workbooks("student")
    rng_hits = find_question_instances(student_wbs, "range_number")
    assert rng_hits, "No compiled 'range_number' question discovered"
    wb_r, pg_r, q_r = rng_hits[0]

    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        # 1. range_number with "0": MUST NOT trigger empty-input warning (v1 falsy-zero bug!)
        env.goto_fresh_hash(page, env.url_for(wb_r["rel_path"], f"#page={pg_r}"))
        page.locator(f"#inp-{q_r['id']}").fill("0")
        click_card_check(page, q_r["id"])
        fb_txt, fb_cls = get_fb_info(page, q_r["id"])
        assert "warn" not in fb_cls, (
            f"[M1-GATE Feature #3] range_number #{q_r['id']} rejected '0' as empty/missing input "
            f"(fb={fb_txt!r}, classes={fb_cls}) — Engine v1 falsy-zero bug not yet fixed"
        )
        if q_r["min_val"] <= 0 <= q_r["max_val"]:
            assert is_card_ok(page, q_r["id"]), f"range_number #{q_r['id']} did not accept in-range 0"
        else:
            assert "err" in fb_cls and not is_card_ok(page, q_r["id"]), (
                f"range_number #{q_r['id']} should grade out-of-range '0' as err, got {fb_cls}"
            )

        # 2. number, decimal, divrem with "0" -> zero pageerror, treated as valid numeric value
        for qt in ("number", "decimal", "divrem"):
            hits = find_question_instances(student_wbs, qt)
            assert hits, f"No compiled {qt} question discovered"
            wb, pg_num, q = hits[0]
            env.goto_fresh_hash(page, env.url_for(wb["rel_path"], f"#page={pg_num}"))
            if qt == "divrem":
                page.locator(f"#inp-{q['id']}-q").fill("0")
                page.locator(f"#inp-{q['id']}-r").fill("0")
            else:
                page.locator(f"#inp-{q['id']}").fill("0")
            click_card_check(page, q["id"])
            _txt, cls = get_fb_info(page, q["id"])
            assert "warn" not in cls, f"{qt} #{q['id']} treated '0' as empty warning ({cls})"

        diag.assert_clean("T2-C2", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-C3", 2, "Whitespace Padding & Thousands Separators (1,000, 1，000, ' 42 ')")
def t2_c3_whitespace_and_thousands_separators(env: E2EEnv) -> None:
    hits = find_question_instances(env.compiled_workbooks("student"), "number")
    assert hits, "No compiled 'number' question discovered"
    # Prefer a number >= 1000 so thousands comma separators are genuinely exercised
    big_hit = next(
        (h for h in hits if re.fullmatch(r"\d{4,}", re.sub(r"[\s,，]", "", str(h[2]["answer"])))),
        hits[0],
    )
    wb, pg_num, q = big_hit
    digits = re.sub(r"[\s,，]", "", str(q["answer"]))
    comma_fmt = f"{int(digits):,}" if digits.isdigit() else digits
    fullwidth_fmt = comma_fmt.replace(",", "，")

    for label, val in (
        ("padded-comma", f"  {comma_fmt}  "),
        ("fullwidth-comma", f" {fullwidth_fmt} "),
    ):
        ctx, page, diag = env.open_page(env.url_for(wb["rel_path"], f"#page={pg_num}"), block_external=True)
        try:
            page.locator(f"#inp-{q['id']}").fill(val)
            click_card_check(page, q["id"])
            assert is_card_ok(page, q["id"]), (
                f"number #{q['id']} rejected {label} input {val!r} for answer {q['answer']!r}"
            )
            diag.assert_clean(f"T2-C3-{label}", allow_external=False)
        finally:
            ctx.close()


@test_case("T2-C4", 2, "Empty Submit Boundary Across Input Types")
def t2_c4_empty_submit_boundary(env: E2EEnv) -> None:
    student_wbs = env.compiled_workbooks("student")
    check_types = [
        "number", "text", "decimal", "fraction", "divrem",
        "multi_number", "range_number", "sequence",
        "multi_text", "data_table", "guided_writing",
    ]
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        tested = 0
        for qt in check_types:
            hits = find_question_instances(student_wbs, qt)
            if not hits:
                continue
            wb, pg_num, q = hits[0]
            env.goto_fresh_hash(page, env.url_for(wb["rel_path"], f"#page={pg_num}"))
            click_card_check(page, q["id"])
            assert not is_card_ok(page, q["id"]), f"Empty submit passed on {qt} #{q['id']}"
            fb_txt, _ = get_fb_info(page, q["id"])
            assert len(fb_txt) > 0, f"Empty submit produced blank feedback on {qt} #{q['id']}"
            tested += 1
        assert tested >= 8, f"Expected >=8 input types tested for empty submit, got {tested}"
        diag.assert_clean("T2-C4", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-C5", 2, "Non-Numeric / Adversarial Numeric Inputs (abc, NaN, Infinity, --5, 1e309)")
def t2_c5_adversarial_numeric_inputs(env: E2EEnv) -> None:
    student_wbs = env.compiled_workbooks("student")
    bad_tokens = ["abc", "NaN", "Infinity", "--5", "1e309"]
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for qt in ("number", "decimal"):
            wb, pg_num, q = find_question_instances(student_wbs, qt)[0]
            env.goto_fresh_hash(page, env.url_for(wb["rel_path"], f"#page={pg_num}"))
            for tok in bad_tokens:
                page.locator(f"#inp-{q['id']}").fill(tok)
                click_card_check(page, q["id"])
                assert not is_card_ok(page, q["id"]), f"{qt} #{q['id']} accepted adversarial token {tok!r}"
                fb_txt, _ = get_fb_info(page, q["id"])
                assert len(fb_txt) > 0, f"{qt} #{q['id']} gave empty feedback for {tok!r}"
        diag.assert_clean("T2-C5", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-C6", 2, "Fraction Boundary Cases (d=0, Unreduced Equivalent, Exact Reduced)")
def t2_c6_fraction_boundary_cases(env: E2EEnv) -> None:
    hits = find_question_instances(env.compiled_workbooks("student"), "fraction")
    assert hits, "No compiled 'fraction' question discovered"
    wb, pg_num, q = hits[0]
    qid = q["id"]

    ctx, page, diag = env.open_page(env.url_for(wb["rel_path"], f"#page={pg_num}"), block_external=True)
    try:
        w_inp = page.locator(f"#inp-{qid}-w")
        n_inp = page.locator(f"#inp-{qid}-n")
        d_inp = page.locator(f"#inp-{qid}-d")

        # 1. Denominator = 0 -> rejected cleanly with zero crash
        if w_inp.count() > 0:
            w_inp.fill("")
        n_inp.fill("1")
        d_inp.fill("0")
        click_card_check(page, qid)
        assert not is_card_ok(page, qid), f"fraction #{qid} accepted denominator 0!"
        fb_txt, _ = get_fb_info(page, qid)
        assert len(fb_txt) > 0, f"fraction #{qid} gave empty feedback on d=0"

        # 2. Unreduced equivalent (2*n / 2*d) -> must NOT pass as simplified
        if w_inp.count() > 0:
            w_val = q.get("w", 0)
            w_inp.fill(str(w_val) if w_val else "")
        n_inp.fill(str(int(q["n"]) * 2))
        d_inp.fill(str(int(q["d"]) * 2))
        click_card_check(page, qid)
        assert not is_card_ok(page, qid), f"fraction #{qid} accepted unreduced {int(q['n'])*2}/{int(q['d'])*2}"
        fb_unred, _ = get_fb_info(page, qid)
        assert len(fb_unred) > 0, f"fraction #{qid} gave empty feedback on unreduced fraction"

        # 3. Exact reduced answer -> passes cleanly
        solve_question_via_dom(page, q, wrong=False)
        assert is_card_ok(page, qid), f"fraction #{qid} rejected exact reduced answer"
        diag.assert_clean("T2-C6", allow_external=False)
    finally:
        ctx.close()


# ============================================================================
# Group 2D: Malformed & Adversarial URL Hashes (6 tests — all Baseline)
# ============================================================================

@test_case("T2-D1", 2, "#page=0 Fallback")
def t2_d1_hash_page_zero_fallback(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    ctx, page, diag = env.open_page(env.url_for(swb["rel_path"], "#page=0"), block_external=True)
    try:
        assert page.locator("#view-page").is_visible(), "#page=0 did not render #view-page fallback"
        assert page.locator("#view-page .q-card").count() >= 1, "#page=0 rendered blank page"
        diag.assert_clean("T2-D1", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-D2", 2, "#page=9999 Out-of-Range Fallback")
def t2_d2_hash_page_out_of_range(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    ctx, page, diag = env.open_page(env.url_for(swb["rel_path"], "#page=9999"), block_external=True)
    try:
        assert page.locator("#view-page").is_visible(), "#page=9999 did not render #view-page fallback"
        assert page.locator("#view-page .q-card").count() >= 1, "#page=9999 rendered 0 questions"
        diag.assert_clean("T2-D2", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-D3", 2, "#page=-1 & #page=abc Invalid Page Token")
def t2_d3_hash_invalid_page_tokens(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for frag in ("#page=-1", "#page=abc"):
            env.goto_fresh_hash(page, env.url_for(swb["rel_path"], frag))
            vis_views = [
                vid for vid in ("view-lab", "view-page", "view-report")
                if page.locator(f"#{vid}").is_visible()
            ]
            assert len(vis_views) == 1, f"{frag}: expected 1 active view, got {vis_views}"
            assert len(page.locator(f"#{vis_views[0]}").inner_text().strip()) > 20, f"{frag}: blank fallback view"
        diag.assert_clean("T2-D3", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-D4", 2, "Adversarial #teacher=1 / #mode=teacher / ?teacher=true on Student Edition")
def t2_d4_adversarial_teacher_query_params(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    first_pg = swb["data"]["pages"][0]["page"]
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        urls = [
            env.url_for(swb["rel_path"], "#teacher=1"),
            env.url_for(swb["rel_path"], f"#mode=teacher&page={first_pg}"),
            f"{env.url_for(swb['rel_path'])}?teacher=true#page={first_pg}",
        ]
        for u in urls:
            env.goto_fresh_hash(page, u)
            assert not page.evaluate("() => document.body.classList.contains('teacher-mode')"), f"Leaked on {u}"
            assert page.locator("#btn-teacher, .teacher-bar").count() == 0, f"Teacher UI rendered on {u}"
            sols = page.locator(".teacher-sol")
            for i in range(sols.count()):
                disp = sols.nth(i).evaluate("el => getComputedStyle(el).display")
                assert disp == "none", f"Solution exposed on {u}"
        diag.assert_clean("T2-D4", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-D5", 2, "#nonexistent, Malformed URI (#%ZZ), & XSS Hash Defense")
def t2_d5_malformed_and_xss_hashes(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for frag in (
            "#nonexistent",
            "#%ZZ",
            "#<img src=x onerror=window.__hxss=1>",
        ):
            env.goto_fresh_hash(page, env.url_for(swb["rel_path"], frag))
            assert page.evaluate("() => window.__hxss") is None, f"XSS executed via hash {frag}"
            assert page.locator("#view-lab").is_visible(), f"{frag}: expected #view-lab fallback"
        diag.assert_clean("T2-D5", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-D6", 2, "Sequential View Exclusivity Under Rapid Hash Jumps")
def t2_d6_view_exclusivity_under_rapid_hash_jumps(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    p1 = swb["data"]["pages"][0]["page"]
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for frag in ("#lab", f"#page={p1}", "#report", "#page=9999", "#nonexistent"):
            env.goto_fresh_hash(page, env.url_for(swb["rel_path"], frag))
            vis = [
                vid for vid in ("view-lab", "view-page", "view-report")
                if page.locator(f"#{vid}").is_visible()
            ]
            assert len(vis) == 1, f"View exclusivity violated on {frag}: visible={vis}"
        diag.assert_clean("T2-D6", allow_external=False)
    finally:
        ctx.close()


# ============================================================================
# Group 2E: Rapid UI & State Recovery (5 tests — all Baseline)
# ============================================================================

@test_case("T2-E1", 2, "Rapid Double-Click / Multi-Click on Choice, Order & Classify Widgets")
def t2_e1_rapid_double_click_widgets(env: E2EEnv) -> None:
    student_wbs = env.compiled_workbooks("student")
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()

        # 1. Choice double-click
        wb, pg_num, q = find_question_instances(student_wbs, "choice")[0]
        env.goto_fresh_hash(page, env.url_for(wb["rel_path"], f"#page={pg_num}"))
        btn = page.locator(f"#ch-{q['id']} .choice-btn").first
        btn.dblclick()
        assert page.locator(f"#ch-{q['id']} .choice-btn.selected").count() == 1
        solve_question_via_dom(page, q, wrong=False)
        assert is_card_ok(page, q["id"])

        # 2. Order chip double-click -> must NOT duplicate placed token
        wb_o, pg_o, q_o = find_question_instances(student_wbs, "order")[0]
        env.goto_fresh_hash(page, env.url_for(wb_o["rel_path"], f"#page={pg_o}"))
        first_chip = page.locator(f"#ob-{q_o['id']} .order-chip").first
        first_chip.click()
        assert "used" in (first_chip.get_attribute("class") or ""), "Order chip did not gain .used class"
        first_chip.click(force=True)  # second rapid click on already-used chip must be ignored
        assert page.locator(f"#os-{q_o['id']} .order-placed").count() == 1, (
            f"Order chip duplicated on rapid double-click on #{q_o['id']}"
        )
        solve_question_via_dom(page, q_o, wrong=False)
        assert is_card_ok(page, q_o["id"])

        # 3. Classify chip double-click -> must NOT duplicate placed item
        wb_c, pg_c, q_c = find_question_instances(student_wbs, "classify")[0]
        env.goto_fresh_hash(page, env.url_for(wb_c["rel_path"], f"#page={pg_c}"))
        page.locator(f"#cbox-{q_c['id']}-{q_c['groups'][0]['id']}").click()
        c_chip = page.locator(f"#cb-{q_c['id']} .order-chip").first
        c_chip.click()
        assert "used" in (c_chip.get_attribute("class") or ""), "Classify chip did not gain .used class"
        c_chip.click(force=True)
        assert page.locator(f"#card-{q_c['id']} .classify-items .order-placed").count() == 1, (
            f"Classify chip duplicated on rapid double-click on #{q_c['id']}"
        )
        solve_question_via_dom(page, q_c, wrong=False)
        assert is_card_ok(page, q_c["id"])

        # 4. Also exercise any present v2 toggle widgets (shade_grid / multi_select) cleanly
        for qt in ("shade_grid", "multi_select"):
            v2_hits = find_question_instances(student_wbs, qt)
            if v2_hits:
                wb_v, pg_v, q_v = v2_hits[0]
                env.goto_fresh_hash(page, env.url_for(wb_v["rel_path"], f"#page={pg_v}"))
                solve_question_via_dom(page, q_v, wrong=False)
                assert is_card_ok(page, q_v["id"])

        diag.assert_clean("T2-E1", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-E2", 2, "Teacher Fill -> Reset -> Re-Fill -> Reload Recovery Cycle")
def t2_e2_teacher_fill_reset_refill_reload(env: E2EEnv) -> None:
    _, twb = _first_compiled_pair(env)
    p1 = twb["data"]["pages"][0]
    first_q = p1["sections"][0]["questions"][0]
    storage_key = f"cwtc_wb_{twb['id']}_teacher_v1"

    ctx, page, diag = env.open_page(env.url_for(twb["rel_path"], f"#page={p1['page']}"), block_external=True)
    try:
        # 1. Fill -> all cards populated
        page.locator('[onclick*="fillCurrentPageAnswers"]').first.click()
        verify_teacher_fill_populated_page(page, p1)
        if first_q["type"] != "choice" and not is_card_ok(page, first_q["id"]):
            click_card_check(page, first_q["id"])
        assert is_card_ok(page, first_q["id"])

        # 2. Reset -> all cleared
        page.locator('[onclick*="resetCurrentPage"]').first.click()
        assert not is_card_ok(page, first_q["id"]), "Card remained state-ok after Reset"
        fb_txt, _ = get_fb_info(page, first_q["id"])
        assert fb_txt == "", f"Feedback not cleared after Reset: {fb_txt!r}"

        # 3. Re-Fill -> all cards populated again, check Q1 -> state-ok & persisted in Teacher STORAGE_KEY
        page.locator('[onclick*="fillCurrentPageAnswers"]').first.click()
        verify_teacher_fill_populated_page(page, p1)
        if first_q["type"] != "choice" and not is_card_ok(page, first_q["id"]):
            click_card_check(page, first_q["id"])
        assert is_card_ok(page, first_q["id"])

        # 4. Reload -> Teacher STORAGE_KEY preserves solved state cleanly
        page.reload(wait_until="load")
        assert is_card_ok(page, first_q["id"]), "Teacher progress did not persist across reload"
        stored = page.evaluate("(k) => JSON.parse(localStorage.getItem(k) || '{}')", storage_key)
        assert stored.get(first_q["id"], {}).get("ok") is True, "Teacher STORAGE_KEY missing persisted entry"
        diag.assert_clean("T2-E2", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-E3", 2, "Corrupted & Cleared localStorage Resilience")
def t2_e3_corrupted_localstorage_resilience(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    p1 = swb["data"]["pages"][0]
    q1 = p1["sections"][0]["questions"][0]
    storage_key = f"cwtc_wb_{swb['id']}_student_v1"

    ctx, page, diag = env.open_page(env.url_for(swb["rel_path"], f"#page={p1['page']}"), block_external=True)
    try:
        for bad_val in ("{broken-json", "null", '{"nonexistent_q": "bad"}'):
            page.evaluate("([k, v]) => localStorage.setItem(k, v)", [storage_key, bad_val])
            page.reload(wait_until="load")
            done, total = parse_progress_fraction(page)
            assert done == 0 and total == swb["questions_count"], (
                f"Corrupted storage {bad_val!r} yielded unexpected progress {done}/{total}"
            )

        # Solving a question must cleanly overwrite storage with valid JSON
        solve_question_via_dom(page, q1, wrong=False)
        assert is_card_ok(page, q1["id"])
        raw_after = page.evaluate("(k) => localStorage.getItem(k)", storage_key)
        parsed = page.evaluate("(k) => JSON.parse(localStorage.getItem(k))", storage_key)
        assert raw_after and parsed.get(q1["id"], {}).get("ok") is True
        diag.assert_clean("T2-E3", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-E4", 2, "Whiteboard Rapid Toggle, Draw, Clear & Click-Through Recovery")
def t2_e4_whiteboard_rapid_toggle_and_clickthrough(env: E2EEnv) -> None:
    _, twb = _first_compiled_pair(env)
    p1 = twb["data"]["pages"][0]
    q1 = p1["sections"][0]["questions"][0]

    ctx, page, diag = env.open_page(env.url_for(twb["rel_path"], f"#page={p1['page']}"), block_external=True)
    try:
        for _ in range(5):
            page.locator("#btn-wb").click()
            assert page.evaluate("() => document.body.classList.contains('wb-on')")
            close_whiteboard_safely(page)
            assert not page.evaluate("() => document.body.classList.contains('wb-on')")

        # Open, draw, clear, close
        page.locator("#btn-wb").click()
        page.mouse.move(220, 220)
        page.mouse.down()
        page.mouse.move(400, 320, steps=6)
        page.mouse.up()
        page.locator('.wb-toolbar button[onclick="clearWb()"]').click()
        close_whiteboard_safely(page)

        # Underlying page inputs/buttons must be immediately clickable (no lingering overlay)
        wb_disp = page.locator("#wb-canvas").evaluate("el => getComputedStyle(el).display")
        assert wb_disp == "none", f"Whiteboard canvas remained display={wb_disp!r} after closing"
        solve_question_via_dom(page, q1, wrong=False)
        assert is_card_ok(page, q1["id"]), "Could not interact with question card after closing whiteboard"
        diag.assert_clean("T2-E4", allow_external=False)
    finally:
        ctx.close()


@test_case("T2-E5", 2, "Rapid Portal Filter Toggling & Zero-Match Combinations")
def t2_e5_rapid_portal_filters_and_zero_match(env: E2EEnv) -> None:
    t_cat = env.teacher_catalog()
    s_cat = env.student_catalog()
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()

        # 1. index.html rapid live-filter + source-explorer zero-match & recovery
        page.goto(env.url_for("index.html"), wait_until="load")
        for _ in range(2):
            groups = discover_live_filter_groups(page)
            for tok in ("S2", "S4", "ALL"):
                if tok in groups["grade"]:
                    groups["grade"][tok].click()
                    groups = discover_live_filter_groups(page)
            for tok in ("MM", "SC", "BC", "ALL"):
                if tok in groups["subject"]:
                    groups["subject"][tok].click()
                    groups = discover_live_filter_groups(page)
            for tok in ("V1", "V4", "ALL"):
                if tok in groups["volume"]:
                    groups["volume"][tok].click()
                    groups = discover_live_filter_groups(page)
        assert page.locator("#live-grid .live-card").count() == len(t_cat["interactive"])

        # Source explorer guaranteed zero-match search + immediate recovery
        page.locator("#search-inp").fill("zzzz_nonexistent_9999")
        assert page.locator("#source-list .source-row").count() == 0, "Expected 0 rows for nonexistent search"
        page.locator("#search-inp").fill("")
        assert page.locator("#source-list .source-row").count() > 0, "Source list did not recover after clearing search"

        # 2. student.html rapid live-filter cycling + recovery
        page.goto(env.url_for("student.html"), wait_until="load")
        groups = discover_live_filter_groups(page)
        for tok in ("S2", "S4", "ALL"):
            if tok in groups["grade"]:
                groups["grade"][tok].click()
                groups = discover_live_filter_groups(page)
        for tok in ("MM", "SC", "BM", "ENG", "ALL"):
            if tok in groups["subject"]:
                groups["subject"][tok].click()
                groups = discover_live_filter_groups(page)
        for tok in ("V1", "V2", "V3", "V4", "ALL"):
            if tok in groups["volume"]:
                groups["volume"][tok].click()
                groups = discover_live_filter_groups(page)
        assert page.locator("#live-grid .live-card").count() == len(s_cat["interactive"])

        diag.assert_clean("T2-E5", allow_external=False)
    finally:
        ctx.close()
