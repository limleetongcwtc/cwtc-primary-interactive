# -*- coding: utf-8 -*-
"""Tier 3: Cross-Feature Pairwise Combinations (14 opaque-box E2E journeys: T3-01 .. T3-14)."""
from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

from harness import (
    ALL_V2_TYPES,
    CANONICAL_COLORS,
    E2EEnv,
    click_card_check,
    click_page_pill,
    close_whiteboard_safely,
    discover_live_filter_groups,
    find_twin_teacher_rel,
    get_fb_info,
    is_card_ok,
    is_sol_visible,
    iter_questions,
    parse_progress_fraction,
    solve_question_via_dom,
    test_case,
    verify_teacher_fill_populated_page,
)


def _first_compiled_pair(env: E2EEnv):
    student_wbs = env.compiled_workbooks("student")
    assert student_wbs, "No compiled Student workbooks found"
    swb = next((w for w in student_wbs if w["grade"] == "S2"), student_wbs[0])
    trel = find_twin_teacher_rel(swb["rel_path"])
    twb = next((w for w in env.compiled_workbooks("teacher") if w["rel_path"] == trel), None)
    assert twb is not None, f"Missing Teacher twin for {swb['rel_path']}"
    return swb, twb


def _close_share_modal(page) -> None:
    close_btn = page.locator('#share-modal button[onclick*="closeShareModal"], #share-modal .modal-close, #share-modal button.btn-soft')
    if close_btn.count() > 0:
        close_btn.first.click()
    else:
        page.keyboard.press("Escape")
    assert "open" not in (page.locator("#share-modal").get_attribute("class") or ""), "Share modal did not close"


@test_case("T3-01", 3, "Student Portal (Grade x Subject x Volume Filters) -> Lesson -> Solve -> Report -> Return", gate="M1")
def t3_01_student_portal_filtered_study_loop(env: E2EEnv) -> None:
    ctx, page, diag = env.open_page(env.url_for("student.html"), block_external=True)
    try:
        groups = discover_live_filter_groups(page)
        for kind, tok in (("grade", "S2"), ("subject", "MM"), ("volume", "V1")):
            assert tok in groups[kind], (
                f"[M1-GATE Feature #7] student.html missing live {kind} filter pill {tok!r} "
                f"(found: {sorted(groups[kind].keys())})"
            )
            groups[kind][tok].click()
            groups = discover_live_filter_groups(page)

        cards = page.locator("#live-grid .live-card")
        assert cards.count() >= 1, "S2 x MM x V1 filter yielded 0 cards on student.html"

        # Click Start Practice on the first filtered card
        first_link = cards.first.locator(".card-actions a.btn-primary")
        href = first_link.get_attribute("href") or ""
        assert href.startswith("lessons/s2/") and "-teacher.html" not in href
        first_link.click()
        page.wait_for_load_state("load")

        # Verify zero teacher controls
        assert page.locator("#btn-teacher, .teacher-bar").count() == 0
        assert not page.evaluate("() => document.body.classList.contains('teacher-mode')")

        # Find workbook data for this lesson to drive 2 questions on page 1
        wb = next((w for w in env.compiled_workbooks("student") if w["rel_path"] == href), None)
        assert wb is not None, f"Opened link {href} not in compiled Student workbooks"
        p1 = wb["data"]["pages"][0]
        qs = [q for s in p1["sections"] for q in s["questions"]]
        assert len(qs) >= 2

        click_page_pill(page, p1["page"])
        for q in qs[:2]:
            solve_question_via_dom(page, q, wrong=False)
            assert is_card_ok(page, q["id"])

        # Open Mastery Report -> verify 2 solved
        page.locator('#mode-pills button[onclick*="openReport"]').click()
        assert page.locator("#view-report").is_visible()
        kpi0 = page.locator("#view-report .kpi-card .kpi-val").first.inner_text()
        assert f"2 / {wb['questions_count']}" in kpi0, f"Unexpected report KPI: {kpi0}"

        # Return to student.html via .hub-back
        page.locator("a.hub-back").click()
        page.wait_for_load_state("load")
        assert page.url.endswith("/student.html")
        assert page.locator("#live-grid .live-card").count() > 0
        diag.assert_clean("T3-01", allow_external=False)
    finally:
        ctx.close()


@test_case("T3-02", 3, "Teacher Hub -> Teacher Lesson -> #page=2 -> Share Modal Student Deep-Link Round-Trip")
def t3_02_teacher_hub_share_student_deeplink_roundtrip(env: E2EEnv) -> None:
    swb, twb = _first_compiled_pair(env)
    p2_num = twb["data"]["pages"][1]["page"]

    ctx_t, page_t, diag_t = env.open_page(env.url_for("index.html"), block_external=True)
    try:
        # Click Teacher Edition button for twb
        teacher_link = page_t.locator(f'#live-grid .live-card a.btn-teacher[href="{twb["rel_path"]}"]')
        assert teacher_link.count() == 1, f"Teacher card link for {twb['rel_path']} not found on index.html"
        teacher_link.click()
        page_t.wait_for_load_state("load")

        # Navigate to page 2
        click_page_pill(page_t, p2_num)
        assert page_t.evaluate("() => location.hash") == f"#page={p2_num}"

        # Open Share Modal & read clean Student deep-link
        page_t.locator('button[onclick*="openShareModal"]').first.click()
        student_deep_url = page_t.locator("#share-student-url").input_value()
        assert student_deep_url.endswith(f"/{swb['rel_path']}#page={p2_num}"), (
            f"Unexpected shared student deep-link: {student_deep_url}"
        )
        assert "lessons/teacher/" not in student_deep_url and "-teacher.html" not in student_deep_url
        diag_t.assert_clean("T3-02-teacher", allow_external=False)
    finally:
        ctx_t.close()

    # Open the exact shared Student URL in a brand-new isolated context
    ctx_s, page_s, diag_s = env.open_page(student_deep_url, block_external=True)
    try:
        assert page_s.locator("#view-page").is_visible(), "Student deep-link did not open #view-page"
        assert page_s.evaluate("() => location.hash") == f"#page={p2_num}"
        assert page_s.locator("#btn-teacher, .teacher-bar, #share-teacher-url").count() == 0
        assert not page_s.evaluate("() => document.body.classList.contains('teacher-mode')")
        sols = page_s.locator(".teacher-sol")
        assert sols.count() > 0
        for i in range(sols.count()):
            assert sols.nth(i).evaluate("el => getComputedStyle(el).display") == "none", (
                f"Shared student page exposed solution #{i}"
            )
        diag_s.assert_clean("T3-02-student", allow_external=False)
    finally:
        ctx_s.close()


@test_case("T3-03", 3, "Concept Lab -> Workbook Solve -> Full Reload -> Mastery Report Sync")
def t3_03_lab_solve_reload_report_sync(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    pg_obj = next(p for p in swb["data"]["pages"] if sum(len(s["questions"]) for s in p["sections"]) >= 3)
    qs = [q for s in pg_obj["sections"] for q in s["questions"]]

    ctx, page, diag = env.open_page(env.url_for(swb["rel_path"], "#lab"), block_external=True)
    try:
        # Interact with lab
        assert page.locator("#view-lab").is_visible()
        page.locator("#view-lab button:visible").first.click()

        # Switch to page and solve 3 questions
        click_page_pill(page, pg_obj["page"])
        for q in qs[:3]:
            solve_question_via_dom(page, q, wrong=False)
            assert is_card_ok(page, q["id"])

        # Reload full page
        page.reload(wait_until="load")
        done, total = parse_progress_fraction(page)
        assert done == 3 and total == swb["questions_count"]

        pill_txt = page.locator(f'#page-pills .pg-pill[onclick="openPage({pg_obj["page"]})"]').inner_text()
        assert f"(3/{len(qs)})" in pill_txt, f"Page pill progress out of sync after reload: {pill_txt}"

        # Open report and verify exact sync
        page.locator('#mode-pills button[onclick*="openReport"]').click()
        assert page.locator("#view-report").is_visible()
        kpi0 = page.locator("#view-report .kpi-card .kpi-val").first.inner_text()
        assert f"3 / {total}" in kpi0, f"Report solved count mismatch after reload: {kpi0}"
        diag.assert_clean("T3-03", allow_external=False)
    finally:
        ctx.close()


@test_case("T3-04", 3, "Teacher Fill & Reset vs Student localStorage Namespace Isolation")
def t3_04_teacher_student_localstorage_isolation(env: E2EEnv) -> None:
    swb, twb = _first_compiled_pair(env)
    p1 = swb["data"]["pages"][0]
    q1 = p1["sections"][0]["questions"][0]

    # Single shared BrowserContext (same origin localStorage!)
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()

        # 1. On Teacher edition: Fill page 1 & check Q1 so Teacher storage has solved state
        page.goto(env.url_for(twb["rel_path"], f"#page={p1['page']}"), wait_until="load")
        page.locator('[onclick*="fillCurrentPageAnswers"]').first.click()
        verify_teacher_fill_populated_page(page, p1)
        if q1["type"] != "choice" and not is_card_ok(page, q1["id"]):
            click_card_check(page, q1["id"])
        assert is_card_ok(page, q1["id"])

        # 2. Navigate to Student twin -> Student progress MUST still be 0 / N!
        env.goto_fresh_hash(page, env.url_for(swb["rel_path"], f"#page={p1['page']}"))
        done_s, _ = parse_progress_fraction(page)
        assert done_s == 0, f"Teacher storage bled into Student edition! Student progress={done_s}"
        assert page.locator("#view-page .q-card.state-ok").count() == 0

        # 3. Solve 1 Student question
        solve_question_via_dom(page, q1, wrong=False)
        assert is_card_ok(page, q1["id"])
        done_s2, _ = parse_progress_fraction(page)
        assert done_s2 == 1

        # 4. Return to Teacher edition & click resetCurrentPage()
        env.goto_fresh_hash(page, env.url_for(twb["rel_path"], f"#page={p1['page']}"))
        page.locator('[onclick*="resetCurrentPage"]').first.click()
        assert not is_card_ok(page, q1["id"])

        # 5. Return to Student edition -> Student's 1 solved question MUST STILL BE INTACT!
        env.goto_fresh_hash(page, env.url_for(swb["rel_path"], f"#page={p1['page']}"))
        done_s3, _ = parse_progress_fraction(page)
        assert done_s3 == 1, f"Teacher resetCurrentPage() wiped Student progress! Got {done_s3}"
        assert is_card_ok(page, q1["id"])
        diag.assert_clean("T3-04", allow_external=False)
    finally:
        ctx.close()


@test_case("T3-05", 3, "Teacher Projection Mode OFF x Fill Answers x Whiteboard Overlay")
def t3_05_teacher_projection_whiteboard_fill(env: E2EEnv) -> None:
    _, twb = _first_compiled_pair(env)
    p1 = twb["data"]["pages"][0]
    q1 = p1["sections"][0]["questions"][0]

    ctx, page, diag = env.open_page(env.url_for(twb["rel_path"], f"#page={p1['page']}"), block_external=True)
    try:
        # 1. Toggle Teacher Mode OFF (projection mode)
        page.locator("#btn-teacher").click()
        assert not page.evaluate("() => document.body.classList.contains('teacher-mode')")
        assert not is_sol_visible(page, q1["id"])

        # 2. Draw on Whiteboard, clear, and close safely
        page.locator("#btn-wb").click()
        assert page.evaluate("() => document.body.classList.contains('wb-on')")
        page.mouse.move(260, 260)
        page.mouse.down()
        page.mouse.move(460, 360, steps=6)
        page.mouse.up()
        page.locator('.wb-toolbar button[onclick="clearWb()"]').click()
        close_whiteboard_safely(page)

        # 3. Solutions MUST remain hidden while Teacher Mode is OFF
        assert not is_sol_visible(page, q1["id"]), "Solution leaked after whiteboard close while Teacher Mode OFF"

        # 4. Toggle Teacher Mode ON & Fill page answers
        page.locator("#btn-teacher").click()
        assert page.evaluate("() => document.body.classList.contains('teacher-mode')")
        assert is_sol_visible(page, q1["id"])
        page.locator('[onclick*="fillCurrentPageAnswers"]').first.click()
        verify_teacher_fill_populated_page(page, p1)
        diag.assert_clean("T3-05", allow_external=False)
    finally:
        ctx.close()


@test_case("T3-06", 3, "Multi-Subject Student Navigation & Visual Identity (MM, SC, BC, BM, ENG)", gate="CONTENT")
def t3_06_multi_subject_student_identity(env: E2EEnv) -> None:
    s2_wbs = [w for w in env.compiled_workbooks("student") if w["grade"] == "S2"]
    by_subj: Dict[str, Dict[str, Any]] = {}
    for w in s2_wbs:
        by_subj.setdefault(w["subject"], w)

    required = ("MM", "SC", "BC", "BM", "ENG")
    missing = [s for s in required if s not in by_subj]
    assert not missing, (
        f"[CONTENT-GATE Features #10-#28] Missing compiled S2 Student workbooks for subjects {missing}"
    )

    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        seen_accents = set()
        for subj in required:
            wb = by_subj[subj]
            page.goto(env.url_for("student.html"), wait_until="load")
            card = page.locator(f'#live-grid .live-card:has(a.btn-primary[href="{wb["rel_path"]}"])')
            assert card.count() == 1, f"student.html missing card for {subj} ({wb['rel_path']})"
            badge_style = (card.locator(".tag-subj").get_attribute("style") or "").lower()
            exp_hex = CANONICAL_COLORS[subj].lower()
            r, g, b = int(exp_hex[1:3], 16), int(exp_hex[3:5], 16), int(exp_hex[5:7], 16)
            exp_rgb = f"rgb({r}, {g}, {b})"
            badge_bg = card.locator(".tag-subj").evaluate("el => getComputedStyle(el).backgroundColor").lower()
            assert exp_hex in badge_style or badge_bg == exp_rgb, (
                f"{subj}: portal badge style={badge_style!r} bg={badge_bg!r}, expected {exp_hex} ({exp_rgb})"
            )
            seen_accents.add(exp_hex)

            card.locator(f'a.btn-primary[href="{wb["rel_path"]}"]').click()
            page.wait_for_load_state("load")

            # Verify valid lesson hex accent color
            accent = wb["meta"].get("accent", "")
            assert accent.startswith("#") and len(accent) == 7, f"{subj}: invalid accent {accent!r}"

            # Verify lang localization on BM / ENG
            lang = (page.locator("html").get_attribute("lang") or "").lower()
            if subj == "BM":
                assert lang.startswith("ms"), f"BM lesson lang={lang!r}"
            elif subj == "ENG":
                assert lang.startswith("en"), f"ENG lesson lang={lang!r}"

            # Verify interactive lab renders cleanly
            assert page.locator("#view-lab").is_visible()
            assert len(page.locator("#view-lab").inner_text().strip()) > 20

            # Open first page and verify valid SVGs/prompts
            click_page_pill(page, wb["data"]["pages"][0]["page"])
            assert page.locator("#view-page .q-card").count() >= 1
        assert len(seen_accents) == 5, f"Expected 5 distinct subject accent colors, got {seen_accents}"
        diag.assert_clean("T3-06", allow_external=False)
    finally:
        ctx.close()


@test_case("T3-07", 3, "Portal Quick-Jump Anchors Parity (student.html & index.html)")
def t3_07_portal_quick_jump_parity(env: E2EEnv) -> None:
    s_cat = env.student_catalog()
    item = next(
        (
            x for x in s_cat["interactive"]
            if any(q["hash"] == "#lab" for q in x.get("quickJumps", []))
            and any(q["hash"].startswith("#page=") for q in x.get("quickJumps", []))
        ),
        None,
    )
    assert item is not None, "No catalog item found with both #lab and #page=N quickJumps"
    page_qj = next(q for q in item["quickJumps"] if q["hash"].startswith("#page="))

    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        # Student portal quick-jumps -> land on Student edition at exact target
        for qj_hash, expected_view in (("#lab", "#view-lab"), (page_qj["hash"], "#view-page")):
            page.goto(env.url_for("student.html"), wait_until="load")
            anchor = page.locator(f'#live-grid a.qj-link[href="{item["href"]}{qj_hash}"]')
            assert anchor.count() == 1, f"student.html missing quickJump {item['href']}{qj_hash}"
            anchor.click()
            page.wait_for_load_state("load")
            assert page.locator(expected_view).is_visible(), f"Student quickJump {qj_hash} did not open {expected_view}"
            assert page.locator("#btn-teacher").count() == 0

        # Teacher hub quick-jumps -> land on Teacher edition at exact target
        t_item = next(x for x in env.teacher_catalog()["interactive"] if x["id"] == item["id"])
        for qj_hash, expected_view in (("#lab", "#view-lab"), (page_qj["hash"], "#view-page")):
            page.goto(env.url_for("index.html"), wait_until="load")
            anchor = page.locator(f'#live-grid a.qj-link[href="{t_item["teacherHref"]}{qj_hash}"]')
            assert anchor.count() == 1, f"index.html missing quickJump {t_item['teacherHref']}{qj_hash}"
            anchor.click()
            page.wait_for_load_state("load")
            assert page.locator(expected_view).is_visible(), f"Teacher quickJump {qj_hash} did not open {expected_view}"
            assert page.locator("#btn-teacher").count() == 1
        diag.assert_clean("T3-07", allow_external=False)
    finally:
        ctx.close()


@test_case("T3-08", 3, "Teacher Hub Bilingual Toggle x Live Filters x Source Explorer Search")
def t3_08_hub_bilingual_with_active_filters(env: E2EEnv) -> None:
    ctx, page, diag = env.open_page(env.url_for("index.html"), block_external=True)
    try:
        # Activate live S2 filter + source explorer S2 + search "T1"
        groups = discover_live_filter_groups(page)
        groups["grade"]["S2"].click()
        s2_live_cnt = page.locator("#live-grid .live-card").count()
        assert s2_live_cnt > 0

        page.locator("#grade-pills .f-pill", has_text="S2").first.click()
        page.locator("#search-inp").fill("T1")
        src_cnt_zh = page.locator("#source-list .source-row").count()
        assert src_cnt_zh > 0

        # Toggle to EN -> counts & search input MUST remain intact
        zh_title = page.locator("#hero-title").inner_text().strip()
        page.locator("#btn-lang").click()
        en_title = page.locator("#hero-title").inner_text().strip()
        assert en_title != zh_title
        assert page.locator("#live-grid .live-card").count() == s2_live_cnt, (
            "Bilingual toggle lost live Grade filter state"
        )
        assert page.locator("#search-inp").input_value() == "T1"
        assert page.locator("#source-list .source-row").count() == src_cnt_zh, (
            "Bilingual toggle changed filtered source row count"
        )

        # Toggle back to ZH -> Chinese restored and filters still intact
        page.locator("#btn-lang").click()
        assert page.locator("#hero-title").inner_text().strip() == zh_title
        assert page.locator("#live-grid .live-card").count() == s2_live_cnt
        assert page.locator("#source-list .source-row").count() == src_cnt_zh
        diag.assert_clean("T3-08", allow_external=False)
    finally:
        ctx.close()


@test_case("T3-09", 3, "Student Share Modal URL Dynamic Tracking Across Views")
def t3_09_student_share_modal_dynamic_hash(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    p2_num = swb["data"]["pages"][1]["page"]

    ctx, page, diag = env.open_page(env.url_for(swb["rel_path"], "#lab"), block_external=True)
    try:
        # 1. #lab
        page.locator('button[onclick*="openShareModal"]').first.click()
        assert page.locator("#share-teacher-url").count() == 0, "Student modal leaked #share-teacher-url"
        assert page.locator("#share-student-url").input_value().endswith("#lab")
        _close_share_modal(page)

        # 2. #page=2
        click_page_pill(page, p2_num)
        page.locator('button[onclick*="openShareModal"]').first.click()
        assert page.locator("#share-student-url").input_value().endswith(f"#page={p2_num}")
        _close_share_modal(page)

        # 3. #report
        page.locator('#mode-pills button[onclick*="openReport"]').click()
        page.locator('button[onclick*="openShareModal"]').first.click()
        assert page.locator("#share-student-url").input_value().endswith("#report")
        _close_share_modal(page)
        diag.assert_clean("T3-09", allow_external=False)
    finally:
        ctx.close()


@test_case("T3-10", 3, "Module Tabs x Full-Page Completion Badge (.pg-pill.done) Sync")
def t3_10_module_tabs_and_page_done_badge(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    modules = swb["meta"].get("modules", [])
    assert len(modules) >= 2
    # Pick the page with the fewest questions across the workbook to complete 100% cleanly
    target_pg = min(
        swb["data"]["pages"],
        key=lambda p: sum(len(s["questions"]) for s in p["sections"]),
    )
    target_mod = target_pg["module"]
    other_mod = next(m["id"] for m in modules if m["id"] != target_mod)
    qs = [q for s in target_pg["sections"] for q in s["questions"]]
    assert len(qs) >= 1

    ctx, page, diag = env.open_page(env.url_for(swb["rel_path"], f"#page={target_pg['page']}"), block_external=True)
    try:
        # Solve every question on target_pg
        for q in qs:
            solve_question_via_dom(page, q, wrong=False)
            assert is_card_ok(page, q["id"]), f"Question {q['id']} failed to pass on target page"

        # Target page pill MUST have .done while an unsolved page does not
        target_pill = page.locator(f'#page-pills .pg-pill[onclick="openPage({target_pg["page"]})"]')
        assert "done" in (target_pill.get_attribute("class") or ""), (
            f"Completed page {target_pg['page']} did not receive .pg-pill.done class"
        )
        assert "✓" in target_pill.inner_text()

        # Switch to another module and back -> .done badge must persist
        page.locator(f'#mode-pills button[onclick*="selectModule(\'{other_mod}\')"]').click()
        page.locator(f'#mode-pills button[onclick*="selectModule(\'{target_mod}\')"]').click()
        target_pill_after = page.locator(f'#page-pills .pg-pill[onclick="openPage({target_pg["page"]})"]')
        assert "done" in (target_pill_after.get_attribute("class") or ""), (
            f"Completed page {target_pg['page']} lost .done badge after module switch"
        )
        diag.assert_clean("T3-10", allow_external=False)
    finally:
        ctx.close()


@test_case("T3-11", 3, "Standalone Legacy Lessons x Dual-Portal Reachability & Isolation")
def t3_11_standalone_legacy_dual_portal_reachability(env: E2EEnv) -> None:
    c7_rel = "lessons/s2/s2-mm-c7-space-geometry.html"
    bc_s_rel = "lessons/s4/s4-bc-v1-t1-p5-xing-si-zi.html"
    bc_t_rel = "lessons/teacher/s4/s4-bc-v1-t1-p5-xing-si-zi-teacher.html"

    # 1. S4 BC Student & Teacher offline-clean reachability
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        page.goto(env.url_for("student.html"), wait_until="load")
        assert page.locator(f'#live-grid a.btn-primary[href="{c7_rel}"]').count() == 1
        bc_link = page.locator(f'#live-grid a.btn-primary[href="{bc_s_rel}"]')
        assert bc_link.count() == 1
        bc_link.click()
        page.wait_for_load_state("load")
        assert page.locator("#btn-teacher, .teacher-ans").count() == 0

        page.goto(env.url_for("index.html"), wait_until="load")
        bc_t_link = page.locator(f'#live-grid a.btn-teacher[href="{bc_t_rel}"]')
        assert bc_t_link.count() == 1
        bc_t_link.click()
        page.wait_for_load_state("load")
        assert page.locator("#btn-teacher").count() == 1
        assert page.locator(".teacher-ans").count() >= 1
        diag.assert_clean("T3-11-s4-bc", allow_external=False)
    finally:
        ctx.close()

    # 2. C7 Space Geometry reachability from student.html (allows legacy CDN)
    ctx2, page2, diag2 = env.open_page(env.url_for("student.html"), block_external=False)
    try:
        page2.locator(f'#live-grid a.btn-primary[href="{c7_rel}"]').click()
        page2.wait_for_load_state("load")
        assert page2.locator("#nav-concepts").is_visible()
        assert page2.locator("#btn-teacher, .teacher-bar").count() == 0
        non_cdn_errs = [e for e in diag2.pageerrors if "THREE" not in e]
        assert not non_cdn_errs, f"Unexpected pageerrors on C7: {non_cdn_errs}"
    finally:
        ctx2.close()


@test_case("T3-12", 3, "Engine v2 .stimulus-box x Mixed v2 Question Page x Teacher Fill & Reset", gate="CONTENT")
def t3_12_stimulus_box_v2_teacher_fill_reset(env: E2EEnv) -> None:
    hit: Optional[Tuple[Dict[str, Any], Dict[str, Any]]] = None
    for twb in env.compiled_workbooks("teacher"):
        for pg in twb["data"]["pages"]:
            has_stim = any(bool(s.get("stimulus")) for s in pg["sections"])
            has_v2 = any(q.get("type") in ALL_V2_TYPES for s in pg["sections"] for q in s["questions"])
            if has_stim and has_v2:
                hit = (twb, pg)
                break
        if hit:
            break

    assert hit is not None, (
        "[CONTENT-GATE Feature #4] No compiled Teacher page currently combines section .stimulus-box "
        "with Engine v2 question type(s) — awaiting M1 + M3-M6 content"
    )
    twb, pg = hit
    ctx, page, diag = env.open_page(env.url_for(twb["rel_path"], f"#page={pg['page']}"), block_external=True)
    try:
        stim = page.locator("#view-page .stimulus-box").first
        assert stim.is_visible() and len(stim.inner_text().strip()) > 0

        # Verify .stimulus-box is positioned above the section's .q-grid
        above_ok = page.evaluate(
            """() => {
                const sec = document.querySelector('#view-page .sec-block:has(.stimulus-box)');
                if (!sec) return false;
                const sb = sec.querySelector('.stimulus-box').getBoundingClientRect();
                const qg = sec.querySelector('.q-grid').getBoundingClientRect();
                return sb.top <= qg.top;
            }"""
        )
        assert above_ok, ".stimulus-box is not rendered above .q-grid"

        # Fill -> Reset -> verify .stimulus-box remains intact
        page.locator('[onclick*="fillCurrentPageAnswers"]').first.click()
        verify_teacher_fill_populated_page(page, pg)

        page.locator('[onclick*="resetCurrentPage"]').first.click()
        assert page.locator("#view-page .stimulus-box").first.is_visible()
        first_q = pg["sections"][0]["questions"][0]
        fb_txt, _ = get_fb_info(page, first_q["id"])
        assert fb_txt == "" and not is_card_ok(page, first_q["id"])
        diag.assert_clean("T3-12", allow_external=False)
    finally:
        ctx.close()


@test_case("T3-13", 3, "Network-Blocked Offline Mode x Full Portal-to-Report Loop")
def t3_13_offline_full_portal_to_report_loop(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    p1 = swb["data"]["pages"][0]
    q1 = p1["sections"][0]["questions"][0]

    ctx, page, diag = env.open_page(env.url_for("student.html"), block_external=True)
    try:
        # 1. student.html -> click S2 lesson
        page.locator(f'#live-grid a.btn-primary[href="{swb["rel_path"]}"]').click()
        page.wait_for_load_state("load")

        # 2. Concept Lab interaction
        assert page.locator("#view-lab").is_visible()
        page.locator("#view-lab button:visible").first.click()

        # 3. Page 1 solve
        click_page_pill(page, p1["page"])
        solve_question_via_dom(page, q1, wrong=False)
        assert is_card_ok(page, q1["id"])

        # 4. Report view
        page.locator('#mode-pills button[onclick*="openReport"]').click()
        assert page.locator("#view-report").is_visible()

        # 5. Back to student.html
        page.locator("a.hub-back").click()
        page.wait_for_load_state("load")
        assert page.url.endswith("/student.html")
        diag.assert_clean("T3-13", allow_external=False)
    finally:
        ctx.close()


@test_case("T3-14", 3, "Audio Mute (#btn-sound) x Wrong/Right Grading x Lab Clicks")
def t3_14_audio_mute_grading_and_lab(env: E2EEnv) -> None:
    swb, _ = _first_compiled_pair(env)
    p1 = swb["data"]["pages"][0]
    q1 = p1["sections"][0]["questions"][0]

    ctx, page, diag = env.open_page(env.url_for(swb["rel_path"], "#lab"), block_external=True)
    try:
        # Mute sound
        btn = page.locator("#btn-sound")
        before_lbl = btn.inner_text().strip()
        btn.click()
        assert btn.inner_text().strip() != before_lbl

        # Interact with lab while muted
        page.locator("#view-lab button:visible").first.click()

        # Open page 1, submit wrong then right while muted
        click_page_pill(page, p1["page"])
        solve_question_via_dom(page, q1, wrong=True)
        assert not is_card_ok(page, q1["id"])
        assert not is_sol_visible(page, q1["id"])

        solve_question_via_dom(page, q1, wrong=False)
        assert is_card_ok(page, q1["id"])
        assert is_sol_visible(page, q1["id"])
        diag.assert_clean("T3-14", allow_external=False)
    finally:
        ctx.close()
