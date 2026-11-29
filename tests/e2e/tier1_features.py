# -*- coding: utf-8 -*-
"""Tier 1: Feature Coverage (48 opaque-box E2E tests: T1-A1 .. T1-H6)."""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Dict, List, Set

from harness import (
    CANONICAL_COLORS,
    CANONICAL_SUBJECTS,
    ENGINE_V1_NUMERIC_TEXT_TYPES,
    ENGINE_V1_WIDGET_TYPES,
    ENGINE_V2_INPUT_VISUAL_TYPES,
    ENGINE_V2_SELECTION_TYPES,
    FORBIDDEN_STUDENT_TOKENS,
    LEGACY_CDN_ALLOWLIST,
    LEGACY_STANDALONE_FILES,
    LEGACY_STUDENT_ONLY,
    E2EEnv,
    click_card_check,
    click_page_pill,
    close_whiteboard_safely,
    discover_all_lesson_htmls,
    discover_live_filter_groups,
    find_question_instances,
    find_twin_teacher_rel,
    get_fb_info,
    is_card_ok,
    is_sol_visible,
    iter_questions,
    parse_progress_fraction,
    solve_question_via_dom,
    strip_style_blocks,
    test_case,
    verify_teacher_fill_populated_page,
)


def _representative_student_workbooks(env: E2EEnv) -> List[Dict[str, Any]]:
    """Pick one compiled Student workbook per present subject (plus first S2 & S4)."""
    wbs = env.compiled_workbooks("student")
    by_subj: Dict[str, Dict[str, Any]] = {}
    for wb in wbs:
        by_subj.setdefault(wb["subject"], wb)
    return list(by_subj.values())


def _first_compiled_pair(env: E2EEnv):
    student_wbs = env.compiled_workbooks("student")
    assert student_wbs, "No compiled Student workbooks found on disk"
    swb = next((w for w in student_wbs if w["grade"] == "S2"), student_wbs[0])
    trel = find_twin_teacher_rel(swb["rel_path"])
    twb = next((w for w in env.compiled_workbooks("teacher") if w["rel_path"] == trel), None)
    assert twb is not None, f"Missing Teacher twin for {swb['rel_path']}: {trel}"
    return swb, twb


# ============================================================================
# Group 1A: Student vs Teacher Isolation (6 tests — all Baseline)
# ============================================================================

@test_case("T1-A1", 1, "Student DOM Zero Teacher Controls")
def t1_a1_student_dom_zero_teacher_controls(env: E2EEnv) -> None:
    reps = _representative_student_workbooks(env)
    assert reps, "No compiled Student workbooks discovered"
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for wb in reps:
            first_pg = wb["data"]["pages"][0]["page"]
            for frag in ("#lab", f"#page={first_pg}"):
                env.goto_fresh_hash(page, env.url_for(wb["rel_path"], frag))
                for sel in (
                    "#btn-teacher",
                    ".teacher-bar",
                    '[onclick*="fillCurrentPageAnswers"]',
                    '[onclick*="resetCurrentPage"]',
                    "#share-teacher-url",
                    ".ed-teacher",
                ):
                    assert page.locator(sel).count() == 0, (
                        f"{wb['rel_path']}{frag}: forbidden teacher selector {sel} present"
                    )
                has_tm = page.evaluate("() => document.body.classList.contains('teacher-mode')")
                assert not has_tm, f"{wb['rel_path']}{frag}: body.teacher-mode unexpectedly set"

        # Also check standalone legacy S4 BC Student edition
        legacy_bc = "lessons/s4/s4-bc-v1-t1-p5-xing-si-zi.html"
        if (env.root / legacy_bc).exists():
            page.goto(env.url_for(legacy_bc), wait_until="load")
            assert page.locator("#btn-teacher").count() == 0
            assert page.locator(".teacher-ans").count() == 0
            assert not page.evaluate("() => document.body.classList.contains('teacher-mode')")
        diag.assert_clean("T1-A1", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-A2", 1, "Static Forbidden Token Sweep Across ALL Student HTMLs")
def t1_a2_static_forbidden_token_sweep(env: E2EEnv) -> None:
    discovered = discover_all_lesson_htmls(env.root)
    targets = ["student.html"] + discovered["student"]
    assert len(targets) >= 2, "Expected student.html + student lessons"
    for rel in targets:
        raw = (env.root / rel).read_text(encoding="utf-8")
        # Strip <style>...</style> so unused stylesheet rules do not create false positives;
        # live DOM isolation is strictly enforced in T1-A1 / T1-A4 / T1-A5.
        body_and_scripts = strip_style_blocks(raw)
        for token in FORBIDDEN_STUDENT_TOKENS:
            assert token not in body_and_scripts, (
                f"Student file {rel} leaks forbidden Teacher token {token!r} outside <style>"
            )


@test_case("T1-A3", 1, "Student Catalog Strict Isolation (assets/student-catalog.js)")
def t1_a3_student_catalog_isolation(env: E2EEnv) -> None:
    raw = (env.root / "assets" / "student-catalog.js").read_text(encoding="utf-8")
    for forbidden in (
        "teacherHref",
        "driveUrl",
        "driveRootUrl",
        "lessons/teacher/",
        "drive.google.com",
        '"sources"',
    ):
        assert forbidden not in raw, f"assets/student-catalog.js leaks forbidden token {forbidden!r}"

    cat = env.student_catalog()
    assert "sources" not in cat and "driveRootUrl" not in cat
    assert cat.get("interactive"), "CWTC_STUDENT_CATALOG.interactive is empty"
    for item in cat["interactive"]:
        assert "teacherHref" not in item and "driveUrl" not in item
        href = item.get("href", "")
        assert href.startswith("lessons/s"), f"Student catalog item {item.get('id')} bad href: {href}"
        assert "-teacher.html" not in href and "lessons/teacher/" not in href, (
            f"Student catalog item {item.get('id')} points to teacher file: {href}"
        )


@test_case("T1-A4", 1, "#teacher=1 & ?teacher=1 Bypass Resistance")
def t1_a4_teacher_hash_bypass_resistance(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    first_pg = swb["data"]["pages"][0]["page"]
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        attack_urls = [
            env.url_for(swb["rel_path"], "#teacher=1"),
            env.url_for(swb["rel_path"], f"#page={first_pg}&teacher=1"),
            f"{env.url_for(swb['rel_path'])}?teacher=1#page={first_pg}",
        ]
        for url in attack_urls:
            env.goto_fresh_hash(page, url)
            assert not page.evaluate("() => document.body.classList.contains('teacher-mode')"), (
                f"Bypass succeeded on {url}"
            )
            assert page.locator("#btn-teacher").count() == 0, f"#btn-teacher appeared on {url}"
            # Verify every .teacher-sol is hidden
            sols = page.locator(".teacher-sol")
            for i in range(sols.count()):
                disp = sols.nth(i).evaluate("el => getComputedStyle(el).display")
                assert disp == "none", f"Solution #{i} exposed (display={disp}) on {url}"
        diag.assert_clean("T1-A4", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-A5", 1, "Zero Drive or Teacher Hub Links in Rendered Student DOM")
def t1_a5_zero_drive_or_teacher_links_in_student_dom(env: E2EEnv) -> None:
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        # 1. student.html
        page.goto(env.url_for("student.html"), wait_until="load")
        hrefs = page.eval_on_selector_all("a[href]", "els => els.map(e => e.getAttribute('href') || '')")
        assert len(hrefs) > 0, "student.html rendered zero links"
        for h in hrefs:
            for bad in ("index.html", "lessons/teacher/", "drive.google.com", "-teacher.html"):
                assert bad not in h, f"student.html rendered forbidden link href={h!r}"

        # 2. Representative compiled Student lessons
        for wb in _representative_student_workbooks(env):
            first_pg = wb["data"]["pages"][0]["page"]
            env.goto_fresh_hash(page, env.url_for(wb["rel_path"], f"#page={first_pg}"))
            hrefs = page.eval_on_selector_all("a[href]", "els => els.map(e => e.getAttribute('href') || '')")
            for h in hrefs:
                for bad in ("index.html", "lessons/teacher/", "drive.google.com", "-teacher.html"):
                    assert bad not in h, f"{wb['rel_path']} rendered forbidden link href={h!r}"
            hub_back = page.locator("a.hub-back")
            assert hub_back.count() == 1, f"{wb['rel_path']} missing a.hub-back"
            assert hub_back.get_attribute("href") == "../../student.html", (
                f"{wb['rel_path']} a.hub-back href={hub_back.get_attribute('href')!r}"
            )
        diag.assert_clean("T1-A5", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-A6", 1, "Per-Question Solution Lock & Unlock Discipline")
def t1_a6_solution_lock_unlock_discipline(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    # Pick a page with at least 2 questions
    pg_obj = next(
        p for p in swb["data"]["pages"]
        if sum(len(s["questions"]) for s in p["sections"]) >= 2
    )
    qs = [q for s in pg_obj["sections"] for q in s["questions"]]
    q1, q2 = qs[0], qs[1]

    ctx, page, diag = env.open_page(env.url_for(swb["rel_path"], f"#page={pg_obj['page']}"), block_external=True)
    try:
        # Initially ALL solutions hidden
        for q in qs:
            assert not is_sol_visible(page, q["id"]), f"Solution for {q['id']} visible before solving"

        # Submit WRONG answer to Q1 -> stays hidden
        solve_question_via_dom(page, q1, wrong=True)
        assert not is_card_ok(page, q1["id"]), "Q1 marked ok after wrong answer"
        assert not is_sol_visible(page, q1["id"]), "Q1 solution exposed after wrong answer"

        # Submit CORRECT answer to Q1 -> ONLY Q1 reveals, Q2 remains hidden
        solve_question_via_dom(page, q1, wrong=False)
        assert is_card_ok(page, q1["id"]), "Q1 not marked state-ok after correct answer"
        assert is_sol_visible(page, q1["id"]), "Q1 solution did not unlock after correct answer"
        assert not is_sol_visible(page, q2["id"]), "Q2 solution unlocked prematurely when only Q1 solved"
        diag.assert_clean("T1-A6", allow_external=False)
    finally:
        ctx.close()


# ============================================================================
# Group 1B: Teacher Edition Features (6 tests — all Baseline)
# ============================================================================

@test_case("T1-B1", 1, "Teacher Mode Default & Projection Toggle (#btn-teacher)")
def t1_b1_teacher_mode_toggle(env: E2EEnv) -> None:
    _, twb = _first_compiled_pair(env)
    first_pg = twb["data"]["pages"][0]
    first_q = first_pg["sections"][0]["questions"][0]

    ctx, page, diag = env.open_page(env.url_for(twb["rel_path"], f"#page={first_pg['page']}"), block_external=True)
    try:
        assert page.evaluate("() => document.body.classList.contains('teacher-mode')"), (
            "Teacher edition did not start with body.teacher-mode active"
        )
        assert is_sol_visible(page, first_q["id"]), "Teacher solution not visible by default"

        # Toggle OFF (projection mode)
        page.locator("#btn-teacher").click()
        assert not page.evaluate("() => document.body.classList.contains('teacher-mode')")
        assert not is_sol_visible(page, first_q["id"]), "Solution remained visible when Teacher Mode toggled OFF"

        # Toggle back ON
        page.locator("#btn-teacher").click()
        assert page.evaluate("() => document.body.classList.contains('teacher-mode')")
        assert is_sol_visible(page, first_q["id"]), "Solution did not restore when Teacher Mode toggled ON"
        diag.assert_clean("T1-B1", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-B2", 1, "One-Click Fill Current Page Answers (fillCurrentPageAnswers)")
def t1_b2_fill_current_page_answers(env: E2EEnv) -> None:
    _, twb = _first_compiled_pair(env)
    first_pg = twb["data"]["pages"][0]
    first_q = first_pg["sections"][0]["questions"][0]

    ctx, page, diag = env.open_page(env.url_for(twb["rel_path"], f"#page={first_pg['page']}"), block_external=True)
    try:
        fill_btn = page.locator('[onclick*="fillCurrentPageAnswers"]')
        assert fill_btn.count() >= 1, "fillCurrentPageAnswers button missing on Teacher page"
        fill_btn.first.click()

        # Verify every card on the active page has populated input/selection & non-empty feedback (or state-ok)
        verify_teacher_fill_populated_page(page, first_pg)

        # Also verify checking a filled question grades cleanly as state-ok
        if first_q["type"] != "choice" and not is_card_ok(page, first_q["id"]):
            click_card_check(page, first_q["id"])
            assert is_card_ok(page, first_q["id"]), (
                f"Checking Teacher-filled question {first_q['id']} did not pass!"
            )
        diag.assert_clean("T1-B2", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-B3", 1, "Reset Current Page (resetCurrentPage)")
def t1_b3_reset_current_page(env: E2EEnv) -> None:
    _, twb = _first_compiled_pair(env)
    p1 = twb["data"]["pages"][0]
    p2 = twb["data"]["pages"][1]
    p1_q = p1["sections"][0]["questions"][0]
    p2_q = p2["sections"][0]["questions"][0]

    ctx, page, diag = env.open_page(env.url_for(twb["rel_path"], f"#page={p1['page']}"), block_external=True)
    try:
        # Solve 1 question on page 1 so page 1 has persisted solvedMap progress
        solve_question_via_dom(page, p1_q, wrong=False)
        assert is_card_ok(page, p1_q["id"])
        done_p1, _ = parse_progress_fraction(page)
        assert done_p1 == 1, f"Expected progress 1 after solving p1_q, got {done_p1}"

        # Navigate to page 2, solve p2_q and also click Fill
        click_page_pill(page, p2["page"])
        solve_question_via_dom(page, p2_q, wrong=False)
        assert is_card_ok(page, p2_q["id"])
        done_both, _ = parse_progress_fraction(page)
        assert done_both == 2, f"Expected progress 2 after solving p2_q, got {done_both}"

        page.locator('[onclick*="fillCurrentPageAnswers"]').first.click()
        verify_teacher_fill_populated_page(page, p2)

        # Reset page 2 ONLY
        page.locator('[onclick*="resetCurrentPage"]').first.click()
        assert not is_card_ok(page, p2_q["id"]), "Page 2 card still state-ok after resetCurrentPage()"
        fb_txt, _ = get_fb_info(page, p2_q["id"])
        assert fb_txt == "", f"Page 2 feedback not cleared after resetCurrentPage(): {fb_txt!r}"

        # Page 1 progress must remain preserved!
        done_after, _ = parse_progress_fraction(page)
        assert done_after == 1, f"Page 1 progress lost after resetting page 2! Got {done_after}"
        storage_key = f"cwtc_wb_{twb['id']}_teacher_v1"
        saved = page.evaluate("(k) => JSON.parse(localStorage.getItem(k) || '{}')", storage_key)
        assert saved.get(p1_q["id"], {}).get("ok") is True, "Page 1 solvedMap entry lost in localStorage"
        assert p2_q["id"] not in saved, "Page 2 solvedMap entry not deleted by resetCurrentPage()"
        diag.assert_clean("T1-B3", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-B4", 1, "Drive PPTX Source Link Present & Valid")
def t1_b4_drive_pptx_source_link(env: E2EEnv) -> None:
    teacher_wbs = env.compiled_workbooks("teacher")
    assert teacher_wbs, "No compiled Teacher workbooks found"

    # Static check across ALL compiled Teacher workbooks
    for twb in teacher_wbs:
        drive_url = twb["meta"].get("drive_source_url", "")
        assert re.match(r"^https://drive\.google\.com/file/d/[A-Za-z0-9_-]{10,}", drive_url), (
            f"{twb['rel_path']}: invalid or missing DATA.meta.drive_source_url={drive_url!r}"
        )

    # Live DOM check on representative Teacher workbook
    _, twb = _first_compiled_pair(env)
    ctx, page, diag = env.open_page(env.url_for(twb["rel_path"], "#lab"), block_external=True)
    try:
        link = page.locator('.teacher-bar a[href*="drive.google.com"]')
        assert link.count() >= 1, f"{twb['rel_path']}: Drive link missing in .teacher-bar"
        href = link.first.get_attribute("href") or ""
        assert "drive.google.com/file/d/" in href, f"Unexpected Drive link href: {href}"
        assert link.first.get_attribute("target") == "_blank", "Drive link must open in target='_blank'"
        diag.assert_clean("T1-B4", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-B5", 1, "Classroom Whiteboard Drawing, Color Switch & Clear")
def t1_b5_classroom_whiteboard(env: E2EEnv) -> None:
    _, twb = _first_compiled_pair(env)
    first_pg = twb["data"]["pages"][0]["page"]
    ctx, page, diag = env.open_page(env.url_for(twb["rel_path"], f"#page={first_pg}"), block_external=True)
    try:
        # Open whiteboard
        page.locator("#btn-wb").click()
        assert page.evaluate("() => document.body.classList.contains('wb-on')"), "body.wb-on not active"
        assert page.locator("#wb-canvas").is_visible()
        assert page.locator(".wb-toolbar").is_visible()

        # Draw a stroke across the canvas
        page.mouse.move(250, 250)
        page.mouse.down()
        page.mouse.move(480, 340, steps=8)
        page.mouse.up()

        non_zero_before = page.evaluate(
            """() => {
                const c = document.getElementById('wb-canvas');
                const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
                let cnt = 0;
                for (let i = 3; i < d.length; i += 4) if (d[i] > 0) cnt++;
                return cnt;
            }"""
        )
        assert non_zero_before > 50, f"Expected painted pixels on whiteboard canvas, got {non_zero_before}"

        # Switch color dot
        dots = page.locator(".wb-dot")
        assert dots.count() >= 2, "Expected >=2 whiteboard color dots"
        dots.nth(1).click()
        assert "active" in (dots.nth(1).get_attribute("class") or ""), "Second .wb-dot did not become active"

        # Clear canvas
        page.locator('.wb-toolbar button[onclick="clearWb()"]').click()
        non_zero_after = page.evaluate(
            """() => {
                const c = document.getElementById('wb-canvas');
                const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
                let cnt = 0;
                for (let i = 3; i < d.length; i += 4) if (d[i] > 0) cnt++;
                return cnt;
            }"""
        )
        assert non_zero_after == 0, f"Whiteboard not cleared cleanly; {non_zero_after} non-zero pixels remain"

        # Close whiteboard via toolbar button (z-index 70 > #wb-canvas z-index 60)
        close_whiteboard_safely(page)
        assert not page.evaluate("() => document.body.classList.contains('wb-on')"), "Whiteboard did not close"
        diag.assert_clean("T1-B5", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-B6", 1, "Teacher Dual-URL Share Modal (Student Deep-Link vs Teacher Link)")
def t1_b6_teacher_share_modal(env: E2EEnv) -> None:
    swb, twb = _first_compiled_pair(env)
    target_pg = twb["data"]["pages"][min(1, len(twb["data"]["pages"]) - 1)]["page"]
    ctx, page, diag = env.open_page(env.url_for(twb["rel_path"], f"#page={target_pg}"), block_external=True)
    try:
        page.locator('button[onclick*="openShareModal"]').first.click()
        assert "open" in (page.locator("#share-modal").get_attribute("class") or ""), "Share modal did not open"

        student_url = page.locator("#share-student-url").input_value()
        teacher_url = page.locator("#share-teacher-url").input_value()

        assert student_url != teacher_url, "Student and Teacher share URLs must be distinct"
        assert student_url.endswith(f"/{swb['rel_path']}#page={target_pg}"), (
            f"Unexpected Student share URL: {student_url}"
        )
        assert "lessons/teacher/" not in student_url and "-teacher.html" not in student_url, (
            f"Student share URL leaks teacher path: {student_url}"
        )
        assert teacher_url.endswith(f"/{twb['rel_path']}#page={target_pg}"), (
            f"Unexpected Teacher share URL: {teacher_url}"
        )
        diag.assert_clean("T1-B6", allow_external=False)
    finally:
        ctx.close()


# ============================================================================
# Group 1C: Student Portal & Teacher Hub Rendering & Filtering (6 tests)
# ============================================================================

@test_case("T1-C1", 1, "Student Portal & Teacher Hub Clean Render & Hero Stats")
def t1_c1_portals_render_and_hero_stats(env: E2EEnv) -> None:
    s_cat = env.student_catalog()
    t_cat = env.teacher_catalog()
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for portal, cat in (("student.html", s_cat), ("index.html", t_cat)):
            page.goto(env.url_for(portal), wait_until="load")
            cards = page.locator("#live-grid .live-card")
            assert cards.count() == len(cat["interactive"]), (
                f"{portal}: rendered {cards.count()} cards, expected {len(cat['interactive'])}"
            )
            stats_txt = page.locator("#hero-stats").inner_text()
            total_pages = sum(x["pages"] for x in cat["interactive"])
            total_qs = sum(x["questions"] for x in cat["interactive"])
            assert str(len(cat["interactive"])) in stats_txt, f"{portal}: unit count missing in #hero-stats"
            assert str(total_pages) in stats_txt, f"{portal}: total pages {total_pages} missing in #hero-stats"
            assert str(total_qs) in stats_txt, f"{portal}: total questions {total_qs} missing in #hero-stats"
        diag.assert_clean("T1-C1", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-C2", 1, "Grade Filter Pills on Both Portals")
def t1_c2_grade_filter_pills(env: E2EEnv) -> None:
    s_cat = env.student_catalog()
    total_cnt = len(s_cat["interactive"])
    s2_cnt = sum(1 for x in s_cat["interactive"] if x["grade"] == "S2")
    s4_cnt = sum(1 for x in s_cat["interactive"] if x["grade"] == "S4")
    assert s2_cnt > 0 and s4_cnt > 0

    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for portal in ("student.html", "index.html"):
            page.goto(env.url_for(portal), wait_until="load")
            groups = discover_live_filter_groups(page)
            assert "S2" in groups["grade"] and "S4" in groups["grade"] and "ALL" in groups["grade"], (
                f"{portal}: missing grade filter pills: {list(groups['grade'].keys())}"
            )
            groups["grade"]["S2"].click()
            cards = page.locator("#live-grid .live-card")
            assert cards.count() == s2_cnt, f"{portal} S2 filter: got {cards.count()}, expected {s2_cnt}"
            for i in range(cards.count()):
                txt = cards.nth(i).inner_text()
                assert "S2" in txt and "S4" not in txt, f"{portal} S2 filter leaked non-S2 card: {txt[:80]}"

            groups = discover_live_filter_groups(page)
            groups["grade"]["S4"].click()
            assert cards.count() == s4_cnt, f"{portal} S4 filter: got {cards.count()}, expected {s4_cnt}"
            for i in range(cards.count()):
                txt = cards.nth(i).inner_text()
                assert "S4" in txt and "S2" not in txt, f"{portal} S4 filter leaked non-S4 card: {txt[:80]}"

            groups = discover_live_filter_groups(page)
            groups["grade"]["ALL"].click()
            assert cards.count() == total_cnt, f"{portal} ALL filter did not restore {total_cnt} cards"
        diag.assert_clean("T1-C2", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-C3", 1, "Subject Filter Pills (ALL, MM, SC, BC, BM, ENG) on Both Live Grids", gate="M1")
def t1_c3_subject_filter_pills(env: E2EEnv) -> None:
    expected_subjs = ("ALL", "MM", "SC", "BC", "BM", "ENG")
    cat = env.student_catalog()
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for portal in ("student.html", "index.html"):
            page.goto(env.url_for(portal), wait_until="load")
            groups = discover_live_filter_groups(page)
            missing = [tok for tok in expected_subjs if tok not in groups["subject"]]
            assert not missing, (
                f"[M1-GATE Feature #7] {portal} live grid is missing Subject filter pills {missing} "
                f"(found: {sorted(groups['subject'].keys())})"
            )

            # Click MM -> only MM cards render
            groups["subject"]["MM"].click()
            mm_expected = sum(1 for x in cat["interactive"] if x["subject"] == "MM")
            cards = page.locator("#live-grid .live-card")
            assert cards.count() == mm_expected, (
                f"{portal} MM subject filter: got {cards.count()}, expected {mm_expected}"
            )
            for i in range(cards.count()):
                assert "MM" in cards.nth(i).locator(".tag-subj").inner_text()

            # Click BC -> only BC cards (or 0 clean state)
            groups = discover_live_filter_groups(page)
            groups["subject"]["BC"].click()
            bc_expected = sum(1 for x in cat["interactive"] if x["subject"] == "BC")
            assert cards.count() == bc_expected

            # Click SC -> only SC cards (or 0 clean state)
            groups = discover_live_filter_groups(page)
            groups["subject"]["SC"].click()
            sc_expected = sum(1 for x in cat["interactive"] if x["subject"] == "SC")
            assert cards.count() == sc_expected

            # Restore ALL
            groups = discover_live_filter_groups(page)
            groups["subject"]["ALL"].click()
            assert cards.count() == len(cat["interactive"])
        diag.assert_clean("T1-C3", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-C4", 1, "Volume Filter Pills (ALL, V1, V2, V3, V4) on Both Live Grids", gate="M1")
def t1_c4_volume_filter_pills(env: E2EEnv) -> None:
    expected_vols = ("ALL", "V1", "V2", "V3", "V4")
    cat = env.student_catalog()
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for portal in ("student.html", "index.html"):
            page.goto(env.url_for(portal), wait_until="load")
            groups = discover_live_filter_groups(page)
            missing = [tok for tok in expected_vols if tok not in groups["volume"]]
            assert not missing, (
                f"[M1-GATE Feature #7] {portal} live grid is missing Volume filter pills {missing} "
                f"(found: {sorted(groups['volume'].keys())})"
            )

            groups["volume"]["V1"].click()
            v1_expected = sum(1 for x in cat["interactive"] if x["volume"] == "V1")
            cards = page.locator("#live-grid .live-card")
            assert cards.count() == v1_expected
            for i in range(cards.count()):
                assert "V1" in cards.nth(i).inner_text()

            groups = discover_live_filter_groups(page)
            groups["volume"]["V4"].click()
            v4_expected = sum(1 for x in cat["interactive"] if x["volume"] == "V4")
            assert cards.count() == v4_expected
            for i in range(cards.count()):
                assert "V4" in cards.nth(i).inner_text()

            groups = discover_live_filter_groups(page)
            groups["volume"]["ALL"].click()
            assert cards.count() == len(cat["interactive"])
        diag.assert_clean("T1-C4", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-C5", 1, "Bilingual Toggle (EN + 中文) & Teacher Source Library Explorer")
def t1_c5_bilingual_and_source_explorer(env: E2EEnv) -> None:
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        # Bilingual toggle on both portals
        for portal in ("student.html", "index.html"):
            page.goto(env.url_for(portal), wait_until="load")
            zh_title = page.locator("#hero-title").inner_text().strip()
            page.locator("#btn-lang").click()
            en_title = page.locator("#hero-title").inner_text().strip()
            assert en_title != zh_title and re.search(r"[A-Za-z]{4,}", en_title), (
                f"{portal}: bilingual toggle did not switch hero title to English ({en_title!r})"
            )
            page.locator("#btn-lang").click()
            restored = page.locator("#hero-title").inner_text().strip()
            assert restored == zh_title, f"{portal}: second toggle did not restore Chinese title"

        # Teacher source library explorer on index.html
        initial_rows = page.locator("#source-list .source-row").count()
        assert initial_rows > 0, "Source explorer rendered 0 initial rows"

        # Load More
        load_more = page.locator("#load-more-wrap button")
        if load_more.count() > 0:
            load_more.click()
            after_more = page.locator("#source-list .source-row").count()
            assert after_more > initial_rows, "Load More did not increase displayed source rows"

        # Filter S2 + MM + V1 + search
        page.locator("#grade-pills .f-pill", has_text="S2").first.click()
        page.locator("#subject-pills .f-pill", has_text="MM").first.click()
        page.locator("#vol-pills .f-pill", has_text="V1").first.click()
        summary_s2 = page.locator("#lib-summary").inner_text()
        assert page.locator("#source-list .source-row").count() > 0, "S2 MM V1 returned 0 sources"

        page.locator("#search-inp").fill("T1")
        summary_t1 = page.locator("#lib-summary").inner_text()
        assert summary_t1 != summary_s2 or page.locator("#source-list .source-row").count() >= 1
        diag.assert_clean("T1-C5", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-C6", 1, "Catalog Link Integrity & Feature #2 Metadata Fixes", gate="M1")
def t1_c6_catalog_links_and_m1_metadata_fixes(env: E2EEnv) -> None:
    t_cat = env.teacher_catalog()
    s_cat = env.student_catalog()
    compiled_by_rel = {w["rel_path"]: w for w in env.compiled_workbooks()}

    # Every href, teacherHref, and quickJumps target must exist on disk
    for item in t_cat["interactive"]:
        assert (env.root / item["href"]).exists(), f"Missing student href on disk: {item['href']}"
        assert (env.root / item["teacherHref"]).exists(), f"Missing teacherHref on disk: {item['teacherHref']}"
        wb = compiled_by_rel.get(item["href"])
        if wb:
            valid_pages = {p["page"] for p in wb["data"]["pages"]}
            for qj in item.get("quickJumps", []):
                h = qj.get("hash", "")
                if h.startswith("#page="):
                    pg_num = int(h.split("=", 1)[1])
                    assert pg_num in valid_pages, f"{item['id']} quickJump {h} not in {sorted(valid_pages)}"

    for item in s_cat["interactive"]:
        assert (env.root / item["href"]).exists(), f"Missing student-catalog href on disk: {item['href']}"

    # M1 Feature #2 checks
    c7 = next((x for x in t_cat["interactive"] if x["id"] == "s2-mm-c7-space"), None)
    assert c7 is not None, "s2-mm-c7-space missing from curriculum-data.js"
    assert "1vF3Nkikdb-mF-G9Ldr_oBSjqMtFB-kJt" in c7.get("driveUrl", ""), (
        f"[M1-GATE Feature #2] s2-mm-c7-space driveUrl not updated to 1vF3Nkikdb-mF-G9Ldr_oBSjqMtFB-kJt "
        f"(got {c7.get('driveUrl')!r})"
    )

    conj = next(
        (s for s in t_cat.get("sources", []) if "Coordinating Conjunctions Worksheet.pdf" in s.get("name", "")),
        None,
    )
    assert conj is not None, "Coordinating Conjunctions Worksheet.pdf not found in CWTC_CATALOG.sources"
    assert conj.get("subject") == "ENG", (
        f"[M1-GATE Feature #2] Coordinating Conjunctions Worksheet.pdf has subject={conj.get('subject')!r}, expected 'ENG'"
    )

    gen_at = str(t_cat.get("generatedAt", ""))
    assert re.match(r"^\d{4}-\d{2}-\d{2}", gen_at) and gen_at[:10] >= "2026-11-28", (
        f"[M1-GATE Feature #2] CWTC_CATALOG.generatedAt={gen_at!r} is stale (expected dynamic ISO UTC date >= 2026-11-28)"
    )


# ============================================================================
# Group 1D: Concept Lab Rendering & Interactivity (6 tests)
# ============================================================================

@test_case("T1-D1", 1, "Every Compiled Lesson #lab Renders Cleanly")
def t1_d1_every_compiled_lab_renders(env: E2EEnv) -> None:
    student_wbs = env.compiled_workbooks("student")
    assert student_wbs, "No compiled Student workbooks found"
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for wb in student_wbs:
            env.goto_fresh_hash(page, env.url_for(wb["rel_path"], "#lab"))
            assert page.locator("#view-lab").is_visible(), f"{wb['rel_path']}: #view-lab not visible on #lab"
            txt = page.locator("#view-lab").inner_text().strip()
            assert len(txt) > 20, f"{wb['rel_path']}: #view-lab rendered empty/too short ({len(txt)} chars)"
            has_fn = page.evaluate("() => typeof window.initConceptLab === 'function'")
            assert has_fn, f"{wb['rel_path']}: window.initConceptLab is not defined"
        diag.assert_clean("T1-D1", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-D2", 1, "S2 MM V1 Concept Labs Interactive Controls")
def t1_d2_s2_mm_v1_labs_interactive(env: E2EEnv) -> None:
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        # T1: place-value increment/random, rounding selector, abacus demo
        t1_rel = "lessons/s2/s2-mm-v1-t1-whole-numbers-1000.html"
        page.goto(env.url_for(t1_rel, "#lab"), wait_until="load")
        before_ro = page.locator("#s2pv-readout").inner_text()
        page.locator('#view-lab button[onclick*="s2PvStep(0, 1)"], #view-lab button[onclick*="s2PvStep(0,1)"]').first.click()
        after_ro = page.locator("#s2pv-readout").inner_text()
        assert after_ro != before_ro, "T1 place-value increment did not update #s2pv-readout"

        before_rl = page.locator("#s2rl-visual").inner_text()
        page.locator("#s2rl-btns button").nth(1).click()
        after_rl = page.locator("#s2rl-visual").inner_text()
        assert after_rl != before_rl, "T1 rounding button did not update #s2rl-visual"

        abacus_btns = page.locator('#view-lab button[onclick*="s2ShowAbacusDemo"]')
        assert abacus_btns.count() >= 2
        before_ab = page.locator("#s2-abacus-stage").inner_text()
        abacus_btns.nth(1).click()
        after_ab = page.locator("#s2-abacus-stage").inner_text()
        assert after_ab != before_ab, "T1 abacus demo tab did not update #s2-abacus-stage"

        # T2.1/T2.2/T2.3/T2.4 lab interactive controls (buttons or range sliders) mutate DOM cleanly
        for rel in (
            "lessons/s2/s2-mm-v1-t2-1-addition.html",
            "lessons/s2/s2-mm-v1-t2-2-subtraction.html",
            "lessons/s2/s2-mm-v1-t2-3-multiplication.html",
            "lessons/s2/s2-mm-v1-t2-4-division.html",
        ):
            env.goto_fresh_hash(page, env.url_for(rel, "#lab"))
            lab_btns = page.locator("#view-lab button:visible")
            lab_ranges = page.locator('#view-lab input[type="range"]:visible')
            assert lab_btns.count() > 0 or lab_ranges.count() > 0, (
                f"{rel}: no interactive buttons or range sliders inside #view-lab"
            )
            if lab_btns.count() > 0:
                for i in range(min(3, lab_btns.count())):
                    lab_btns.nth(i).click()
            if lab_ranges.count() > 0:
                before_txt = page.locator("#view-lab").inner_text()
                slider = lab_ranges.first
                cur_val = int(slider.input_value())
                max_val = int(slider.get_attribute("max") or "10")
                min_val = int(slider.get_attribute("min") or "1")
                new_val = cur_val + 1 if cur_val < max_val else max(min_val, cur_val - 1)
                slider.fill(str(new_val))
                slider.dispatch_event("input")
                after_txt = page.locator("#view-lab").inner_text()
                assert after_txt != before_txt, f"{rel}: adjusting #view-lab slider did not update DOM readout"
        diag.assert_clean("T1-D2", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-D3", 1, "S2 MM V2–V4 & Non-Math Subject Labs (SC, BC, BM, ENG) Interactivity", gate="CONTENT")
def t1_d3_s2_v2_v4_and_subject_labs(env: E2EEnv) -> None:
    s2_wbs = [w for w in env.compiled_workbooks("student") if w["grade"] == "S2"]
    present_subjects = {w["subject"] for w in s2_wbs}
    required_subjects = {"MM", "SC", "BC", "BM", "ENG"}
    missing_subjects = sorted(required_subjects - present_subjects)
    assert not missing_subjects, (
        f"[CONTENT-GATE Features #6,#13-#28] Missing compiled S2 workbooks for subjects: {missing_subjects}"
    )

    mm_v2_v4_labs = {
        "s2_fractions_decimals",
        "s2_money_myr",
        "s2_time_clock",
        "s2_measurement",
        "s2_space_3d",
        "s2_data_charts",
    }
    present_mm_labs = {w["lab_type"] for w in s2_wbs if w["subject"] == "MM"}
    matched_mm_labs = present_mm_labs & mm_v2_v4_labs
    assert len(matched_mm_labs) >= 4, (
        f"[CONTENT-GATE Features #6,#10-#12] Expected S2 MM V2-V4 Concept Labs ({sorted(mm_v2_v4_labs)}), "
        f"found only {sorted(matched_mm_labs)}"
    )

    # Pick one representative per distinct lab_type across new MM labs and all 4 non-Math subjects
    samples: Dict[str, Dict[str, Any]] = {}
    for w in s2_wbs:
        if w["subject"] in ("SC", "BC", "BM", "ENG") or w["lab_type"] in mm_v2_v4_labs:
            key = f"{w['subject']}:{w['lab_type']}"
            samples.setdefault(key, w)

    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for key, wb in samples.items():
            env.goto_fresh_hash(page, env.url_for(wb["rel_path"], "#lab"))
            assert page.locator("#view-lab").is_visible(), f"{key}: #view-lab hidden"
            assert len(page.locator("#view-lab").inner_text().strip()) > 20, f"{key}: #view-lab empty"
            btns = page.locator("#view-lab button:visible")
            for i in range(min(3, btns.count())):
                btns.nth(i).click()
        diag.assert_clean("T1-D3", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-D4", 1, "Standalone s2-mm-c7-space-geometry.html Lab & Interactivity")
def t1_d4_standalone_space_geometry(env: E2EEnv) -> None:
    rel = "lessons/s2/s2-mm-c7-space-geometry.html"
    assert (env.root / rel).exists(), f"Missing standalone file {rel}"

    # Open allowing CDN (if reachable) or gracefully handling CDN failure if VM has no internet
    ctx, page, diag = env.open_page(env.url_for(rel), block_external=False)
    try:
        assert page.locator("#nav-concepts").is_visible(), "Missing #nav-concepts tab"
        assert page.locator("#nav-lab2d").is_visible(), "Missing #nav-lab2d tab"
        assert page.locator("#nav-quiz").is_visible(), "Missing #nav-quiz tab"

        # Switch tabs cleanly
        page.locator("#nav-lab2d").click()
        assert page.locator("#tab-lab2d").is_visible(), "#tab-lab2d did not become visible"
        page.locator("#nav-quiz").click()
        assert page.locator("#tab-quiz").is_visible(), "#tab-quiz did not become visible"
        page.locator("#nav-concepts").click()
        assert page.locator("#tab-concepts").is_visible(), "#tab-concepts did not become visible"

        # Student isolation: zero teacher controls
        assert page.locator("#btn-teacher, .teacher-bar").count() == 0
        # Filter out only offline-CDN THREE/font errors if the sandbox has no external internet
        non_cdn_pageerrors = [e for e in diag.pageerrors if "THREE" not in e]
        assert not non_cdn_pageerrors, f"Unexpected pageerrors in {rel}: {non_cdn_pageerrors}"
    finally:
        ctx.close()


@test_case("T1-D5", 1, "Concept Lab Strict Isolation (Zero Teacher Leaks)")
def t1_d5_concept_lab_isolation(env: E2EEnv) -> None:
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for wb in env.compiled_workbooks("student"):
            env.goto_fresh_hash(page, env.url_for(wb["rel_path"], "#lab"))
            lab = page.locator("#view-lab")
            assert lab.locator("#btn-teacher, .teacher-bar, [onclick*='fillCurrentPageAnswers']").count() == 0
            assert lab.locator('a[href*="drive.google.com"], a[href*="lessons/teacher/"]').count() == 0
        diag.assert_clean("T1-D5", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-D6", 1, "Lab <-> Workbook Round-Trip Stability")
def t1_d6_lab_workbook_roundtrip(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    first_pg = swb["data"]["pages"][0]["page"]
    ctx, page, diag = env.open_page(env.url_for(swb["rel_path"], "#lab"), block_external=True)
    try:
        assert page.locator("#view-lab").is_visible()
        # Interact with a lab button
        page.locator("#view-lab button:visible").first.click()

        # Switch to page 1 via #page-pills
        page.locator("#page-pills .pg-pill").first.click()
        assert page.locator("#view-page").is_visible()
        assert not page.locator("#view-lab").is_visible()
        assert page.evaluate("() => location.hash") == f"#page={first_pg}"

        # Return to #lab via mode pill or back-to-lab button
        page.locator('#mode-pills button[onclick*="openLab"], #view-page button[onclick*="openLab"]').first.click()
        assert page.locator("#view-lab").is_visible()
        assert not page.locator("#view-page").is_visible()
        assert page.evaluate("() => location.hash") == "#lab"

        # Lab controls remain interactive
        page.locator("#view-lab button:visible").first.click()
        diag.assert_clean("T1-D6", allow_external=False)
    finally:
        ctx.close()


# ============================================================================
# Group 1E: Workbook Navigation, Mastery Report & Persistence (6 tests)
# ============================================================================

@test_case("T1-E1", 1, "Direct Hash Deep-Linking (#lab, #page=N, #report)")
def t1_e1_direct_hash_deep_linking(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    last_pg = swb["data"]["pages"][-1]["page"]
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        checks = [
            ("#lab", "view-lab"),
            (f"#page={last_pg}", "view-page"),
            ("#report", "view-report"),
        ]
        for frag, active_id in checks:
            env.goto_fresh_hash(page, env.url_for(swb["rel_path"], frag))
            for vid in ("view-lab", "view-page", "view-report"):
                vis = page.locator(f"#{vid}").is_visible()
                assert vis == (vid == active_id), f"{frag}: #{vid} visible={vis}, expected {vid == active_id}"
            if frag.startswith("#page="):
                active_pill = page.locator("#page-pills .pg-pill.active")
                assert active_pill.count() == 1, f"{frag}: expected 1 active page pill, got {active_pill.count()}"
                onclick_attr = active_pill.get_attribute("onclick") or ""
                pill_txt = active_pill.inner_text()
                assert f"openPage({last_pg})" in onclick_attr or str(last_pg) in pill_txt, (
                    f"Active page pill onclick={onclick_attr!r} text={pill_txt!r} does not match {last_pg}"
                )
        diag.assert_clean("T1-E1", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-E2", 1, "Footer Prev / Next Sequential Traversal")
def t1_e2_footer_prev_next_traversal(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    pages = swb["data"]["pages"]
    assert len(pages) >= 2
    p1, p2, plast = pages[0]["page"], pages[1]["page"], pages[-1]["page"]

    ctx, page, diag = env.open_page(env.url_for(swb["rel_path"], f"#page={p1}"), block_external=True)
    try:
        # Next -> page 2
        page.locator(".page-footer-nav button.btn-primary").click()
        assert page.evaluate("() => location.hash") == f"#page={p2}"

        # Prev -> page 1
        page.locator(".page-footer-nav button.btn-soft").click()
        assert page.evaluate("() => location.hash") == f"#page={p1}"

        # Jump to last page -> Next -> #report
        env.goto_fresh_hash(page, env.url_for(swb["rel_path"], f"#page={plast}"))
        page.locator(".page-footer-nav button.btn-primary").click()
        assert page.locator("#view-report").is_visible()
        assert page.evaluate("() => location.hash") == "#report"
        diag.assert_clean("T1-E2", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-E3", 1, "Module Tabs (#mode-pills) Filtering & Page Pills")
def t1_e3_module_tabs_filtering(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    modules = swb["meta"].get("modules", [])
    assert len(modules) >= 2, f"Expected >=2 modules in {swb['rel_path']}"

    ctx, page, diag = env.open_page(env.url_for(swb["rel_path"], "#lab"), block_external=True)
    try:
        for mod in modules:
            mod_id = mod["id"]
            expected_pages = [p["page"] for p in swb["data"]["pages"] if p["module"] == mod_id]
            page.locator(f'#mode-pills button[onclick*="selectModule(\'{mod_id}\')"]').click()
            assert page.evaluate("() => location.hash") == f"#page={expected_pages[0]}", (
                f"Clicking module {mod_id} did not jump to first page {expected_pages[0]}"
            )
            pills = page.locator("#page-pills .pg-pill")
            assert pills.count() == len(expected_pages), (
                f"Module {mod_id}: expected {len(expected_pages)} page pills, got {pills.count()}"
            )
        diag.assert_clean("T1-E3", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-E4", 1, "Mastery Report (#report) Accuracy & Copy Summary")
def t1_e4_mastery_report_accuracy(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    pg_obj = next(
        p for p in swb["data"]["pages"]
        if sum(len(s["questions"]) for s in p["sections"]) >= 2
    )
    qs = [q for s in pg_obj["sections"] for q in s["questions"]]
    k = 2
    total = swb["questions_count"]

    ctx, page, diag = env.open_page(env.url_for(swb["rel_path"], f"#page={pg_obj['page']}"), block_external=True)
    try:
        for q in qs[:k]:
            solve_question_via_dom(page, q, wrong=False)
            assert is_card_ok(page, q["id"])

        page.locator('#mode-pills button[onclick*="openReport"]').click()
        assert page.locator("#view-report").is_visible()

        kpi_vals = [
            page.locator("#view-report .kpi-card .kpi-val").nth(i).inner_text().strip()
            for i in range(page.locator("#view-report .kpi-card .kpi-val").count())
        ]
        expected_pct = f"{round((k / total) * 100)}%"
        assert f"{k} / {total}" in kpi_vals[0], f"Report KPI solved mismatch: {kpi_vals}"
        assert expected_pct in kpi_vals[1], f"Report KPI pct mismatch: {kpi_vals} vs {expected_pct}"
        assert page.locator("#view-report .skill-bar-row").count() >= 1

        # Clicking copy summary must not throw
        page.locator('#view-report button[onclick*="copyReportSummary"]').click()
        diag.assert_clean("T1-E4", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-E5", 1, "localStorage Persistence Across Full Reload")
def t1_e5_localstorage_persistence(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    pg_obj = next(
        p for p in swb["data"]["pages"]
        if sum(len(s["questions"]) for s in p["sections"]) >= 3
    )
    qs = [q for s in pg_obj["sections"] for q in s["questions"]]
    q1, q2, q3 = qs[0], qs[1], qs[2]
    storage_key = f"cwtc_wb_{swb['id']}_student_v1"

    ctx, page, diag = env.open_page(env.url_for(swb["rel_path"], f"#page={pg_obj['page']}"), block_external=True)
    try:
        solve_question_via_dom(page, q1, wrong=False)
        solve_question_via_dom(page, q2, wrong=False)
        stored = page.evaluate("(k) => JSON.parse(localStorage.getItem(k) || '{}')", storage_key)
        assert stored.get(q1["id"], {}).get("ok") is True
        assert stored.get(q2["id"], {}).get("ok") is True

        # Full reload
        page.reload(wait_until="load")
        done, total = parse_progress_fraction(page)
        assert done == 2 and total == swb["questions_count"]
        assert is_card_ok(page, q1["id"]) and is_card_ok(page, q2["id"])
        assert is_sol_visible(page, q1["id"]) and is_sol_visible(page, q2["id"])
        assert not is_card_ok(page, q3["id"]) and not is_sol_visible(page, q3["id"])
        diag.assert_clean("T1-E5", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-E6", 1, "Audio Sound Toggle (#btn-sound) Headless Stability")
def t1_e6_audio_sound_toggle(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    p1 = swb["data"]["pages"][0]
    q1 = p1["sections"][0]["questions"][0]

    ctx, page, diag = env.open_page(env.url_for(swb["rel_path"], f"#page={p1['page']}"), block_external=True)
    try:
        btn = page.locator("#btn-sound")
        lbl_on = btn.inner_text().strip()
        btn.click()
        lbl_off = btn.inner_text().strip()
        assert lbl_off != lbl_on, f"#btn-sound label did not toggle ({lbl_on!r})"
        solve_question_via_dom(page, q1, wrong=True)
        btn.click()
        lbl_on2 = btn.inner_text().strip()
        assert lbl_on2 == lbl_on, f"#btn-sound label did not toggle back ({lbl_on2!r})"
        solve_question_via_dom(page, q1, wrong=False)
        assert is_card_ok(page, q1["id"])
        diag.assert_clean("T1-E6", allow_external=False)
    finally:
        ctx.close()


# ============================================================================
# Group 1F: Interactive Question Types (All v1 + All v2 + SVG + i18n) (6 tests)
# ============================================================================

def _sweep_question_types_on_student(env: E2EEnv, q_types: List[str], label: str) -> None:
    student_wbs = env.compiled_workbooks("student")
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for qt in q_types:
            hits = find_question_instances(student_wbs, qt)
            assert hits, f"{label}: no compiled Student workbook contains question type {qt!r}"
            wb, pg_num, q = hits[0]
            env.goto_fresh_hash(page, env.url_for(wb["rel_path"], f"#page={pg_num}"))

            # Wrong submission -> must NOT pass and feedback must be non-empty
            solve_question_via_dom(page, q, wrong=True)
            assert not is_card_ok(page, q["id"]), (
                f"{qt} ({wb['id']}#{q['id']}): marked state-ok on WRONG submission!"
            )
            fb_txt, _ = get_fb_info(page, q["id"])
            assert len(fb_txt) > 0, f"{qt} ({q['id']}): empty feedback on wrong submission"
            assert not is_sol_visible(page, q["id"]), f"{qt} ({q['id']}): solution leaked on wrong submission"

            # Correct submission -> must pass and unlock solution
            solve_question_via_dom(page, q, wrong=False)
            assert is_card_ok(page, q["id"]), (
                f"{qt} ({wb['id']}#{q['id']}): did NOT mark state-ok on CORRECT submission!"
            )
            assert is_sol_visible(page, q["id"]), (
                f"{qt} ({wb['id']}#{q['id']}): solution did not unlock after correct submission!"
            )
        diag.assert_clean(label, allow_external=False)
    finally:
        ctx.close()


@test_case("T1-F1", 1, "Engine v1 Core Numeric & Text Types (Dynamic Sweep)")
def t1_f1_v1_numeric_text_types(env: E2EEnv) -> None:
    _sweep_question_types_on_student(env, ENGINE_V1_NUMERIC_TEXT_TYPES, "T1-F1")


@test_case("T1-F2", 1, "Engine v1 Interactive Widget Types (Dynamic Sweep)")
def t1_f2_v1_interactive_widget_types(env: E2EEnv) -> None:
    _sweep_question_types_on_student(env, ENGINE_V1_WIDGET_TYPES, "T1-F2")


def _sweep_v2_types_student_and_teacher(env: E2EEnv, q_types: List[str], label: str) -> None:
    student_wbs = env.compiled_workbooks("student")
    missing = [qt for qt in q_types if not find_question_instances(student_wbs, qt)]
    assert not missing, (
        f"[CONTENT-GATE Feature #4] No compiled Student workbook currently contains Engine v2 type(s): "
        f"{missing} — awaiting M1 + M2-M6 content compilation"
    )
    _sweep_question_types_on_student(env, q_types, f"{label}-student")

    # Also verify Teacher fillCurrentPageAnswers() handles each v2 type with zero errors
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for qt in q_types:
            wb, pg_num, q = find_question_instances(student_wbs, qt)[0]
            trel = find_twin_teacher_rel(wb["rel_path"])
            env.goto_fresh_hash(page, env.url_for(trel, f"#page={pg_num}"))
            page.locator('[onclick*="fillCurrentPageAnswers"]').first.click()
            fb_txt, _ = get_fb_info(page, q["id"])
            assert len(fb_txt) > 0 or is_card_ok(page, q["id"]), (
                f"{label}-teacher: fillCurrentPageAnswers failed to populate v2 {qt} ({q['id']})"
            )
        diag.assert_clean(f"{label}-teacher", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-F3", 1, "Engine v2 Selection & Pairing Types (matching, word_bank, inline_choice, multi_select, true_false_group)", gate="CONTENT")
def t1_f3_v2_selection_pairing_types(env: E2EEnv) -> None:
    _sweep_v2_types_student_and_teacher(env, ENGINE_V2_SELECTION_TYPES, "T1-F3")


@test_case("T1-F4", 1, "Engine v2 Structured Input, Visual & Writing Types (multi_text, data_table, shade_grid, guided_writing)", gate="CONTENT")
def t1_f4_v2_structured_visual_writing_types(env: E2EEnv) -> None:
    _sweep_v2_types_student_and_teacher(env, ENGINE_V2_INPUT_VISUAL_TYPES, "T1-F4")


@test_case("T1-F5", 1, "Inline SVG Visuals & Section Stimulus Integrity")
def t1_f5_svg_and_stimulus_integrity(env: E2EEnv) -> None:
    student_wbs = env.compiled_workbooks("student")
    # Find pages with inline <svg> or <img> or section stimulus across subjects
    sampled: List[tuple] = []
    seen_subjects: Set[str] = set()
    for wb in student_wbs:
        for pg in wb["data"]["pages"]:
            has_svg = any(
                "<svg" in (str(q.get("prompt", "")) + str(q.get("visual", "")) + str(s.get("stimulus", "")))
                for s in pg["sections"]
                for q in s["questions"]
            )
            has_stim = any(bool(s.get("stimulus")) for s in pg["sections"])
            if has_svg or has_stim or wb["subject"] not in seen_subjects:
                sampled.append((wb, pg["page"]))
                seen_subjects.add(wb["subject"])
                if len(sampled) >= 12:
                    break
        if len(sampled) >= 12:
            break

    assert sampled, "No compiled workbook pages sampled for SVG/img audit"
    svg_verified = 0
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for wb, pg_num in sampled:
            env.goto_fresh_hash(page, env.url_for(wb["rel_path"], f"#page={pg_num}"))
            svg_rects = page.eval_on_selector_all(
                "#view-page svg",
                "els => els.map(e => { const r = e.getBoundingClientRect(); return {w: r.width, h: r.height}; })",
            )
            for rect in svg_rects:
                assert rect["w"] > 0 and rect["h"] > 0, (
                    f"{wb['rel_path']}#page={pg_num}: degenerate <svg> bounding box {rect}"
                )
                svg_verified += 1

            img_states = page.eval_on_selector_all(
                "#view-page img",
                "els => els.map(e => ({complete: e.complete, nw: e.naturalWidth, src: e.src.slice(0, 40)}))",
            )
            for st in img_states:
                assert st["complete"] and st["nw"] > 0, (
                    f"{wb['rel_path']}#page={pg_num}: broken <img> {st}"
                )

            # If any .stimulus-box is present on this page, verify non-empty and placed above .q-grid
            stim_boxes = page.locator("#view-page .stimulus-box")
            for i in range(stim_boxes.count()):
                assert len(stim_boxes.nth(i).inner_text().strip()) > 0, (
                    f"{wb['rel_path']}#page={pg_num}: empty .stimulus-box"
                )
        assert svg_verified > 0, "Expected at least 1 rendered inline <svg> across sampled workbook pages"
        diag.assert_clean("T1-F5", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-F6", 1, "Localized Non-Math UI (ui_lang: zh, ms, en) & Speech Button (audio_text)", gate="CONTENT")
def t1_f6_localized_ui_and_speech(env: E2EEnv) -> None:
    s2_wbs = [w for w in env.compiled_workbooks("student") if w["grade"] == "S2"]
    bm_wb = next((w for w in s2_wbs if w["subject"] == "BM"), None)
    eng_wb = next((w for w in s2_wbs if w["subject"] == "ENG"), None)
    sc_wb = next((w for w in s2_wbs if w["subject"] == "SC"), None)
    bc_wb = next((w for w in s2_wbs if w["subject"] == "BC"), None)

    missing = [s for s, w in (("BM", bm_wb), ("ENG", eng_wb), ("SC", sc_wb), ("BC", bc_wb)) if w is None]
    assert not missing, (
        f"[CONTENT-GATE Features #3,#13-#28] Missing compiled S2 non-Math workbooks for localization audit: {missing}"
    )

    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        # BM -> lang starts with 'ms', no Math-only '算式与解析'
        env.goto_fresh_hash(page, env.url_for(bm_wb["rel_path"], f"#page={bm_wb['data']['pages'][0]['page']}"))
        bm_lang = page.locator("html").get_attribute("lang") or ""
        assert bm_lang.lower().startswith("ms"), f"BM workbook html[lang]={bm_lang!r}, expected 'ms*'"
        assert "算式与解析" not in page.locator("#view-page").inner_html(), "BM workbook leaked Math label '算式与解析'"

        # ENG -> lang starts with 'en', no Math-only '算式与解析'
        env.goto_fresh_hash(page, env.url_for(eng_wb["rel_path"], f"#page={eng_wb['data']['pages'][0]['page']}"))
        eng_lang = page.locator("html").get_attribute("lang") or ""
        assert eng_lang.lower().startswith("en"), f"ENG workbook html[lang]={eng_lang!r}, expected 'en*'"
        assert "算式与解析" not in page.locator("#view-page").inner_html(), "ENG workbook leaked Math label '算式与解析'"

        # SC & BC -> no Math-only '算式与解析'
        for subj_label, wb in (("SC", sc_wb), ("BC", bc_wb)):
            env.goto_fresh_hash(page, env.url_for(wb["rel_path"], f"#page={wb['data']['pages'][0]['page']}"))
            assert "算式与解析" not in page.locator("#view-page").inner_html(), (
                f"{subj_label} workbook leaked Math-specific label '算式与解析'"
            )

        # If any audio_text button exists, verify clicking it works cleanly even when speechSynthesis is absent
        for wb in s2_wbs:
            for pg, _sec, q in iter_questions(wb["data"]):
                if q.get("audio_text"):
                    env.goto_fresh_hash(page, env.url_for(wb["rel_path"], f"#page={pg['page']}"))
                    page.evaluate("() => { try { delete window.speechSynthesis; } catch(e) {} }")
                    sp_btn = page.locator(f"#card-{q['id']} button[onclick*='speak']")
                    if sp_btn.count() > 0:
                        sp_btn.first.click()
                    break
            else:
                continue
            break

        diag.assert_clean("T1-F6", allow_external=False)
    finally:
        ctx.close()


# ============================================================================
# Group 1G: Offline Single-File Portability (6 tests — all Baseline)
# ============================================================================

@test_case("T1-G1", 1, "Zero External Network Requests (Playwright Route Aborter)")
def t1_g1_zero_external_network_requests(env: E2EEnv) -> None:
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for portal in ("student.html", "index.html"):
            page.goto(env.url_for(portal), wait_until="load")

        for swb in _representative_student_workbooks(env):
            first_pg = swb["data"]["pages"][0]["page"]
            for rel in (swb["rel_path"], find_twin_teacher_rel(swb["rel_path"])):
                for frag in ("#lab", f"#page={first_pg}", "#report"):
                    env.goto_fresh_hash(page, env.url_for(rel, frag))
        diag.assert_clean("T1-G1", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-G2", 1, "Direct file:// Protocol Loading of Compiled Student & Teacher Lessons")
def t1_g2_direct_file_protocol_loading(env: E2EEnv) -> None:
    swb, twb = _first_compiled_pair(env)
    p1 = swb["data"]["pages"][0]
    q1 = p1["sections"][0]["questions"][0]

    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        # Student via file://
        page.goto(env.file_url_for(swb["rel_path"], "#lab"), wait_until="load")
        assert page.locator("#view-lab").is_visible()
        page.locator("#page-pills .pg-pill").first.click()
        assert page.locator("#view-page").is_visible()
        solve_question_via_dom(page, q1, wrong=False)
        assert is_card_ok(page, q1["id"])

        # Teacher via file://
        page.goto(env.file_url_for(twb["rel_path"], f"#page={p1['page']}"), wait_until="load")
        assert page.locator("#view-page").is_visible()
        assert page.locator(".teacher-bar").is_visible()
        page.locator('[onclick*="fillCurrentPageAnswers"]').first.click()
        verify_teacher_fill_populated_page(page, p1)
        diag.assert_clean("T1-G2", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-G3", 1, "Zero External CDN / Font / Script / Stylesheet References (Static Scan)")
def t1_g3_zero_external_cdn_static_scan(env: E2EEnv) -> None:
    discovered = discover_all_lesson_htmls(env.root)
    files = ["index.html", "student.html", "assets/hub.css"] + discovered["student"] + discovered["teacher"]
    cdn_patterns = [
        re.compile(r'<script[^>]+src=["\']https?://', re.IGNORECASE),
        re.compile(r'<link[^>]+href=["\']https?://', re.IGNORECASE),
        re.compile(r'@import\s+url\(["\']?https?://', re.IGNORECASE),
        re.compile(r"fonts\.googleapis\.com|cdnjs\.|unpkg\.com|jsdelivr\.net|cdn\.tailwindcss\.com", re.IGNORECASE),
    ]
    for rel in files:
        if rel in LEGACY_CDN_ALLOWLIST:
            # Explicit documented exemption ONLY for pre-existing legacy Three.js demo
            continue
        content = (env.root / rel).read_text(encoding="utf-8")
        for pat in cdn_patterns:
            m = pat.search(content)
            assert m is None, f"{rel} contains external CDN reference {m.group(0)!r}"


@test_case("T1-G4", 1, "Embedded Data-URI Images Decode Cleanly Offline")
def t1_g4_embedded_data_uri_images_offline(env: E2EEnv) -> None:
    wbs_with_data_img = [
        w for w in env.compiled_workbooks("student")
        if "data:image/" in w["abs_path"].read_text(encoding="utf-8")
    ]
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        checked_imgs = 0
        for wb in wbs_with_data_img:
            for pg in wb["data"]["pages"]:
                pg_json = str(pg)
                if "data:image/" not in pg_json:
                    continue
                env.goto_fresh_hash(page, env.url_for(wb["rel_path"], f"#page={pg['page']}"))
                imgs = page.eval_on_selector_all(
                    'img[src^="data:image/"]',
                    "els => els.map(e => ({complete: e.complete, nw: e.naturalWidth, nh: e.naturalHeight}))",
                )
                for im in imgs:
                    assert im["complete"] and im["nw"] > 0 and im["nh"] > 0, (
                        f"{wb['rel_path']}#page={pg['page']}: broken data-URI image {im}"
                    )
                    checked_imgs += 1
        # Even if baseline has 0 raster data:image/ (pure SVG), ensure any <img> anywhere on page 1 is valid
        if checked_imgs == 0:
            swb, _ = _first_compiled_pair(env)
            env.goto_fresh_hash(page, env.url_for(swb["rel_path"], f"#page={swb['data']['pages'][0]['page']}"))
            bad_imgs = page.eval_on_selector_all(
                "img",
                "els => els.filter(e => !e.complete || e.naturalWidth === 0).length",
            )
            assert bad_imgs == 0
        diag.assert_clean("T1-G4", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-G5", 1, "Standalone Legacy Lessons Offline via file://")
def t1_g5_standalone_legacy_offline(env: E2EEnv) -> None:
    # S4 BC legacy Student + Teacher MUST work 100% offline via file:// with 0 external requests
    s4_bc_student = "lessons/s4/s4-bc-v1-t1-p5-xing-si-zi.html"
    s4_bc_teacher = "lessons/teacher/s4/s4-bc-v1-t1-p5-xing-si-zi-teacher.html"
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for rel in (s4_bc_student, s4_bc_teacher):
            assert (env.root / rel).exists(), f"Missing legacy file {rel}"
            page.goto(env.file_url_for(rel), wait_until="load")
            assert page.locator("#tab-btn-h").is_visible(), f"{rel}: missing #tab-btn-h"
            page.locator("#tab-btn-i").click()
            page.locator("#tab-btn-report").click()
        diag.assert_clean("T1-G5-s4-bc", allow_external=False)
    finally:
        ctx.close()

    # Verify s2-mm-c7-space-geometry.html is the ONLY file in LEGACY_CDN_ALLOWLIST
    # and has zero Teacher controls
    assert LEGACY_CDN_ALLOWLIST == {"lessons/s2/s2-mm-c7-space-geometry.html"}
    c7_text = strip_style_blocks((env.root / "lessons/s2/s2-mm-c7-space-geometry.html").read_text(encoding="utf-8"))
    for tok in FORBIDDEN_STUDENT_TOKENS:
        assert tok not in c7_text, f"Legacy s2-mm-c7-space-geometry.html contains forbidden token {tok!r}"


@test_case("T1-G6", 1, "Relative Hub Back-Links Resolve Locally Under file://")
def t1_g6_relative_hub_back_links_file_protocol(env: E2EEnv) -> None:
    swb, twb = _first_compiled_pair(env)
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        # Student lesson -> ../../student.html
        page.goto(env.file_url_for(swb["rel_path"], "#lab"), wait_until="load")
        page.locator("a.hub-back").click()
        page.wait_for_load_state("load")
        assert page.url.endswith("/student.html"), f"Student .hub-back landed on {page.url}"
        assert page.locator("#live-grid .live-card").count() > 0

        # Teacher lesson -> ../../../index.html
        page.goto(env.file_url_for(twb["rel_path"], "#lab"), wait_until="load")
        page.locator("a.hub-back").click()
        page.wait_for_load_state("load")
        assert page.url.endswith("/index.html"), f"Teacher .hub-back landed on {page.url}"
        assert page.locator("#live-grid .live-card").count() > 0
        diag.assert_clean("T1-G6", allow_external=False)
    finally:
        ctx.close()


# ============================================================================
# Group 1H: Curriculum Structure & Metadata Integrity (6 tests — all Baseline)
# ============================================================================

@test_case("T1-H1", 1, "Canonical Subject IDs ONLY (Zero 'SCI' Anywhere)")
def t1_h1_canonical_subject_ids_only(env: E2EEnv) -> None:
    for name, cat in (("student-catalog.js", env.student_catalog()), ("curriculum-data.js", env.teacher_catalog())):
        subj_ids = {s["id"] for s in cat["subjects"]}
        assert subj_ids.issubset(CANONICAL_SUBJECTS), f"{name}: non-canonical subjects {subj_ids - CANONICAL_SUBJECTS}"
        assert "SCI" not in subj_ids, f"{name}: forbidden subject ID 'SCI'"
        for item in cat["interactive"]:
            assert item["subject"] in CANONICAL_SUBJECTS and item["subject"] != "SCI", (
                f"{name}: item {item['id']} has invalid subject {item['subject']!r}"
            )
    for src in env.teacher_catalog().get("sources", []):
        assert src["subject"] != "SCI", f"Source entry uses forbidden 'SCI': {src}"
    for wb in env.compiled_workbooks():
        assert wb["subject"] in CANONICAL_SUBJECTS and wb["subject"] != "SCI", (
            f"{wb['rel_path']}: invalid DATA.meta.subject={wb['subject']!r}"
        )


@test_case("T1-H2", 1, "Strict Skip-S1 Policy (Zero S1 Lessons)")
def t1_h2_strict_skip_s1_policy(env: E2EEnv) -> None:
    s1_dir = env.root / "lessons" / "s1"
    if s1_dir.exists():
        assert not list(s1_dir.rglob("*.html")), "lessons/s1/ must not contain any HTML lessons"
    s1_tdir = env.root / "lessons" / "teacher" / "s1"
    if s1_tdir.exists():
        assert not list(s1_tdir.rglob("*.html")), "lessons/teacher/s1/ must not contain any HTML lessons"

    for name, cat in (("student-catalog.js", env.student_catalog()), ("curriculum-data.js", env.teacher_catalog())):
        assert all(g["id"] != "S1" for g in cat["grades"]), f"{name}: S1 present in grades"
        assert all(x["grade"] != "S1" for x in cat["interactive"]), f"{name}: S1 present in interactive"

    for wb in env.compiled_workbooks():
        assert wb["grade"] != "S1", f"{wb['rel_path']}: forbidden S1 workbook"


def _has_valid_answer_key(q: Dict[str, Any]) -> bool:
    qt = q.get("type")
    if qt in ("number", "decimal", "choice", "order"):
        return q.get("answer") not in (None, "", [])
    if qt == "text":
        return bool(q.get("answers")) or bool(q.get("accept_keywords"))
    if qt == "fraction":
        return q.get("n") is not None and q.get("d") not in (None, 0)
    if qt == "divrem":
        return q.get("q") is not None and q.get("r") is not None
    if qt in ("place_analysis", "value_analysis", "multi_select"):
        return bool(q.get("answers"))
    if qt == "sequence":
        return any(n.get("blank") and n.get("answer") not in (None, "") for n in q.get("nodes", []))
    if qt == "classify":
        return bool(q.get("groups")) and all(isinstance(g.get("answers"), list) for g in q["groups"])
    if qt == "rounding_table":
        return bool(q.get("rows")) and all(bool(r.get("answers")) for r in q["rows"])
    if qt == "range_number":
        return q.get("min_val") is not None and q.get("max_val") is not None
    if qt in ("range_set", "custom_digits_order"):
        return bool(q.get("sample"))
    if qt == "equation_unknown":
        return bool(q.get("eq_answer")) and q.get("val_answer") not in (None, "")
    if qt in ("multi_number", "choice_and_proof"):
        return bool(q.get("fields"))
    if qt == "matching":
        return bool(q.get("left")) and bool(q.get("right")) and bool(q.get("answers"))
    if qt == "word_bank":
        return bool(q.get("bank")) and (bool(q.get("items")) or bool(q.get("answers")))
    if qt == "inline_choice":
        return any(isinstance(s, dict) and s.get("answer") for s in q.get("segments", []))
    if qt == "multi_text":
        return bool(q.get("fields"))
    if qt == "data_table":
        return bool(q.get("rows"))
    if qt == "shade_grid":
        return q.get("target") is not None or bool(q.get("exact_cells"))
    if qt == "true_false_group":
        return bool(q.get("statements"))
    if qt == "guided_writing":
        return bool(q.get("model_answer"))
    return False


@test_case("T1-H3", 1, "Student + Teacher Twin Parity & Non-Empty Answers/Solutions")
def t1_h3_twin_parity_and_answers(env: E2EEnv) -> None:
    student_wbs = env.compiled_workbooks("student")
    teacher_by_rel = {w["rel_path"]: w for w in env.compiled_workbooks("teacher")}
    assert student_wbs, "No compiled Student workbooks discovered"

    # Also verify no unknown legacy files crept in without const DATA
    for leg in env.legacy_htmls():
        assert leg in LEGACY_STANDALONE_FILES, (
            f"Unexpected non-compiled HTML without const DATA outside legacy allowlist: {leg}"
        )

    for swb in student_wbs:
        trel = find_twin_teacher_rel(swb["rel_path"])
        twb = teacher_by_rel.get(trel)
        assert twb is not None, f"Missing Teacher twin {trel} for Student workbook {swb['rel_path']}"
        assert swb["pages_count"] == twb["pages_count"], (
            f"Page count mismatch: {swb['rel_path']} ({swb['pages_count']}) vs {trel} ({twb['pages_count']})"
        )
        assert swb["meta"].get("edition") == "student"
        assert twb["meta"].get("edition") == "teacher"

        s_qids = [q["id"] for _, _, q in iter_questions(swb["data"])]
        t_qids = [q["id"] for _, _, q in iter_questions(twb["data"])]
        assert s_qids == t_qids, f"QID parity mismatch between {swb['rel_path']} and {trel}"
        assert len(s_qids) == len(set(s_qids)), f"Duplicate QID(s) found in {swb['rel_path']}"

        for _pg, _sec, q in iter_questions(swb["data"]):
            assert str(q.get("prompt", "")).strip(), f"{swb['id']}#{q['id']}: empty prompt"
            sol = q.get("solution") or q.get("model_answer") or ""
            assert str(sol).strip(), f"{swb['id']}#{q['id']}: empty solution/model_answer"
            assert _has_valid_answer_key(q), f"{swb['id']}#{q['id']} ({q.get('type')}): missing/empty answer key"


@test_case("T1-H4", 1, "Catalog <-> Disk Counts Exact Parity")
def t1_h4_catalog_disk_counts_parity(env: E2EEnv) -> None:
    s_cat = env.student_catalog()
    t_cat = env.teacher_catalog()
    s_ids = [x["id"] for x in s_cat["interactive"]]
    t_ids = [x["id"] for x in t_cat["interactive"]]
    assert s_ids == t_ids, f"Catalog ID mismatch: student={s_ids} vs teacher={t_ids}"

    compiled_by_rel = {w["rel_path"]: w for w in env.compiled_workbooks("student")}
    for s_item, t_item in zip(s_cat["interactive"], t_cat["interactive"]):
        for key in ("id", "grade", "volume", "subject", "pages", "questions", "href"):
            assert s_item[key] == t_item[key], (
                f"Catalog parity mismatch on {s_item['id']}.{key}: {s_item[key]!r} vs {t_item[key]!r}"
            )
        wb = compiled_by_rel.get(s_item["href"])
        if wb is not None:
            assert s_item["pages"] == wb["pages_count"], (
                f"{s_item['id']}: catalog pages={s_item['pages']} != disk pages={wb['pages_count']}"
            )
            assert s_item["questions"] == wb["questions_count"], (
                f"{s_item['id']}: catalog questions={s_item['questions']} != disk questions={wb['questions_count']}"
            )


@test_case("T1-H5", 1, "S4 Legacy Regression Guard (DO NOT BREAK)")
def t1_h5_s4_legacy_regression_guard(env: E2EEnv) -> None:
    expected = {
        "s4-mm-v1-t1": (19, 129),
        "s4-mm-v1-t2": (14, 113),
        "s4-bc-v1-t1-p5": (1, 24),
    }
    t_by_id = {x["id"]: x for x in env.teacher_catalog()["interactive"]}
    s_by_id = {x["id"]: x for x in env.student_catalog()["interactive"]}

    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for cid, (exp_p, exp_q) in expected.items():
            assert cid in t_by_id and cid in s_by_id, f"S4 workbook {cid} missing from catalogs"
            assert (t_by_id[cid]["pages"], t_by_id[cid]["questions"]) == (exp_p, exp_q), (
                f"S4 {cid} counts regressed: {(t_by_id[cid]['pages'], t_by_id[cid]['questions'])} != {(exp_p, exp_q)}"
            )
            for rel in (t_by_id[cid]["href"], t_by_id[cid]["teacherHref"]):
                assert (env.root / rel).exists(), f"Missing S4 HTML file {rel}"
                page.goto(env.url_for(rel), wait_until="load")
        diag.assert_clean("T1-H5", allow_external=False)
    finally:
        ctx.close()


@test_case("T1-H6", 1, "Canonical Subject Color Palette Integrity")
def t1_h6_canonical_subject_colors(env: E2EEnv) -> None:
    for name, cat in (("student-catalog.js", env.student_catalog()), ("curriculum-data.js", env.teacher_catalog())):
        for s in cat["subjects"]:
            exp_color = CANONICAL_COLORS.get(s["id"])
            assert exp_color and s.get("color", "").lower() == exp_color.lower(), (
                f"{name}: subject {s['id']} color={s.get('color')!r}, expected {exp_color!r}"
            )
    # Every compiled workbook must define a valid 6-digit hex chapter accent color
    for wb in env.compiled_workbooks("student"):
        accent = wb["meta"].get("accent", "")
        assert re.fullmatch(r"#[0-9a-fA-F]{6}", accent), (
            f"{wb['rel_path']}: invalid DATA.meta.accent={accent!r} (expected #RRGGBB hex color)"
        )
