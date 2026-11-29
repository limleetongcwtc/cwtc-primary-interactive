# -*- coding: utf-8 -*-
"""Tier 4: Real-World Application Scenarios & Ops Hygiene (7 opaque-box tests: T4-01 .. T4-07)."""
from __future__ import annotations

import ast
import json
import re
import subprocess
from collections import defaultdict
from typing import Any, Dict, List, Set

from harness import (
    E2EEnv,
    click_page_pill,
    close_whiteboard_safely,
    discover_live_filter_groups,
    find_twin_teacher_rel,
    is_card_ok,
    is_sol_visible,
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


@test_case("T4-01", 4, "Complete S2 Student 5-Subject Study Session (MM, SC, BC, BM, ENG)", gate="CONTENT")
def t4_01_student_5_subject_study_session(env: E2EEnv) -> None:
    s2_wbs = [w for w in env.compiled_workbooks("student") if w["grade"] == "S2"]
    by_subj: Dict[str, Dict[str, Any]] = {}
    for w in s2_wbs:
        by_subj.setdefault(w["subject"], w)

    required = ("MM", "SC", "BC", "BM", "ENG")
    missing = [s for s in required if s not in by_subj]
    assert not missing, (
        f"[CONTENT-GATE Features #10-#28] Cannot complete 5-subject S2 Student study session; "
        f"missing compiled S2 workbooks for subjects: {missing}"
    )

    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for subj in required:
            wb = by_subj[subj]
            # 1. Start at student.html and filter to S2
            page.goto(env.url_for("student.html"), wait_until="load")
            groups = discover_live_filter_groups(page)
            if "S2" in groups["grade"]:
                groups["grade"]["S2"].click()

            link = page.locator(f'#live-grid .live-card a.btn-primary[href="{wb["rel_path"]}"]')
            assert link.count() == 1, f"student.html S2 grid missing {subj} workbook {wb['rel_path']}"
            link.click()
            page.wait_for_load_state("load")

            # Verify strict Student isolation throughout
            assert page.locator("#btn-teacher, .teacher-bar, #share-teacher-url").count() == 0
            assert not page.evaluate("() => document.body.classList.contains('teacher-mode')")

            # 2. Interact with Concept Lab
            assert page.locator("#view-lab").is_visible()
            lab_btns = page.locator("#view-lab button:visible")
            if lab_btns.count() > 0:
                lab_btns.first.click()

            # 3. Navigate to first page, submit 1 wrong answer then solve up to 3 questions
            p1 = wb["data"]["pages"][0]
            qs = [q for s in p1["sections"] for q in s["questions"]]
            assert len(qs) >= 1, f"{wb['rel_path']}: page 1 has 0 questions"
            solve_count = min(3, len(qs))

            click_page_pill(page, p1["page"])
            solve_question_via_dom(page, qs[0], wrong=True)
            assert not is_card_ok(page, qs[0]["id"]), f"{subj}: Q1 passed on wrong answer"
            assert not is_sol_visible(page, qs[0]["id"]), f"{subj}: Q1 solution leaked on wrong answer"

            for q in qs[:solve_count]:
                solve_question_via_dom(page, q, wrong=False)
                assert is_card_ok(page, q["id"]), f"{subj}#{q['id']}: failed on correct answer"
                assert is_sol_visible(page, q["id"]), f"{subj}#{q['id']}: solution did not unlock"

            # 4. Check Mastery Report
            page.locator('#mode-pills button[onclick*="openReport"]').click()
            assert page.locator("#view-report").is_visible()
            kpi0 = page.locator("#view-report .kpi-card .kpi-val").first.inner_text()
            assert f"{solve_count} / {wb['questions_count']}" in kpi0, f"{subj}: report KPI mismatch {kpi0}"

            # 5. Reload and verify localStorage persistence
            page.reload(wait_until="load")
            done, total = parse_progress_fraction(page)
            assert done == solve_count and total == wb["questions_count"], (
                f"{subj}: progress did not persist after reload ({done}/{total})"
            )

        diag.assert_clean("T4-01", allow_external=False)
    finally:
        ctx.close()


@test_case("T4-02", 4, "Complete Teacher Classroom Projection, Whiteboard & Homework Sharing Workflow")
def t4_02_teacher_classroom_and_sharing_workflow(env: E2EEnv) -> None:
    swb, twb = _first_compiled_pair(env)
    p1 = twb["data"]["pages"][0]
    q1 = p1["sections"][0]["questions"][0]

    ctx_t, page_t, diag_t = env.open_page(env.url_for("index.html"), block_external=True)
    try:
        # 1. Select S2 Teacher workbook from Teacher Hub
        t_link = page_t.locator(f'#live-grid .live-card a.btn-teacher[href="{twb["rel_path"]}"]')
        assert t_link.count() == 1
        t_link.click()
        page_t.wait_for_load_state("load")

        # 2. Demo Concept Lab
        assert page_t.locator("#view-lab").is_visible()
        page_t.locator("#view-lab button:visible").first.click()

        # 3. Navigate to page 1 & toggle Answer Key OFF for classroom projection
        click_page_pill(page_t, p1["page"])
        assert page_t.evaluate("() => document.body.classList.contains('teacher-mode')")
        page_t.locator("#btn-teacher").click()
        assert not is_sol_visible(page_t, q1["id"]), "Solution remained visible in projection mode"

        # 4. Open Classroom Whiteboard, draw in 2 colors, verify pixels, clear & close
        page_t.locator("#btn-wb").click()
        assert page_t.evaluate("() => document.body.classList.contains('wb-on')")
        page_t.mouse.move(220, 220)
        page_t.mouse.down()
        page_t.mouse.move(400, 260, steps=6)
        page_t.mouse.up()

        page_t.locator(".wb-dot").nth(1).click()
        page_t.mouse.move(220, 320)
        page_t.mouse.down()
        page_t.mouse.move(420, 360, steps=6)
        page_t.mouse.up()

        painted = page_t.evaluate(
            """() => {
                const c = document.getElementById('wb-canvas');
                const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
                let n = 0; for (let i = 3; i < d.length; i += 4) if (d[i] > 0) n++;
                return n;
            }"""
        )
        assert painted > 100, f"Expected painted whiteboard strokes, got {painted} pixels"
        page_t.locator('.wb-toolbar button[onclick="clearWb()"]').click()
        close_whiteboard_safely(page_t)

        # 5. Toggle Answer Key ON & click Fill Current Page Answers
        page_t.locator("#btn-teacher").click()
        assert is_sol_visible(page_t, q1["id"])
        page_t.locator('[onclick*="fillCurrentPageAnswers"]').first.click()
        verify_teacher_fill_populated_page(page_t, p1)

        # 6. Verify Drive PPTX source link present in .teacher-bar
        drive_a = page_t.locator('.teacher-bar a[href*="drive.google.com/file/d/"]')
        assert drive_a.count() >= 1 and drive_a.first.get_attribute("target") == "_blank"

        # 7. Open Share Modal & extract clean Student homework URL
        page_t.locator('button[onclick*="openShareModal"]').first.click()
        student_url = page_t.locator("#share-student-url").input_value()
        teacher_url = page_t.locator("#share-teacher-url").input_value()
        assert student_url != teacher_url
        assert student_url.endswith(f"/{swb['rel_path']}#page={p1['page']}")
        assert "lessons/teacher/" not in student_url and "-teacher.html" not in student_url
        diag_t.assert_clean("T4-02-teacher", allow_external=False)
    finally:
        ctx_t.close()

    # 8. Open shared Student URL in clean incognito context -> ZERO answers / teacher buttons
    ctx_s, page_s, diag_s = env.open_page(student_url, block_external=True)
    try:
        assert page_s.locator("#view-page").is_visible()
        assert page_s.locator("#btn-teacher, .teacher-bar, #share-teacher-url").count() == 0
        assert not page_s.evaluate("() => document.body.classList.contains('teacher-mode')")
        sols = page_s.locator(".teacher-sol")
        assert sols.count() > 0
        for i in range(sols.count()):
            assert sols.nth(i).evaluate("el => getComputedStyle(el).display") == "none"
        diag_s.assert_clean("T4-02-student", allow_external=False)
    finally:
        ctx_s.close()


@test_case("T4-03", 4, "Complete S2 V1-V4 Curriculum Coverage Audit (Exact Spec Gate)", gate="CONTENT")
def t4_03_s2_v1_v4_curriculum_coverage_audit(env: E2EEnv) -> None:
    s_cat = env.student_catalog()
    t_cat = env.teacher_catalog()
    student_wbs = env.compiled_workbooks("student")
    teacher_by_rel = {w["rel_path"]: w for w in env.compiled_workbooks("teacher")}

    # Zero S1 lessons
    assert all(w["grade"] != "S1" for w in student_wbs), "Forbidden S1 workbook found"

    # S4 preservation
    s4_ids = {x["id"] for x in s_cat["interactive"] if x["grade"] == "S4"}
    assert {"s4-mm-v1-t1", "s4-mm-v1-t2", "s4-bc-v1-t1-p5"}.issubset(s4_ids), (
        f"S4 regression: missing baseline S4 items (found {sorted(s4_ids)})"
    )

    # Catalog parity
    assert len(s_cat["interactive"]) == len(t_cat["interactive"])

    # Group compiled S2 workbooks by subject and volume
    s2_wbs = [w for w in student_wbs if w["grade"] == "S2"]
    by_subj_vol: Dict[str, Dict[str, List[Dict[str, Any]]]] = defaultdict(lambda: defaultdict(list))
    for w in s2_wbs:
        assert w["subject"] != "SCI", f"Forbidden 'SCI' subject on {w['rel_path']}"
        trel = find_twin_teacher_rel(w["rel_path"])
        assert trel in teacher_by_rel, f"Missing Teacher twin {trel}"
        by_subj_vol[w["subject"]][w["volume"]].append(w)

    gaps: List[str] = []

    # MM (S2): V1>=5, V2>=3, V3>=2, V4>=3 compiled (+ C7 standalone)
    mm_req = {"V1": 5, "V2": 3, "V3": 2, "V4": 3}
    for vol, minimum in mm_req.items():
        cnt = len(by_subj_vol["MM"][vol])
        if cnt < minimum:
            gaps.append(f"S2 MM {vol}: {cnt}/{minimum} compiled units")

    # SC (S2): V1>=4, V2>=3, V3>=3, V4>=3 (total >=13)
    sc_req = {"V1": 4, "V2": 3, "V3": 3, "V4": 3}
    for vol, minimum in sc_req.items():
        cnt = len(by_subj_vol["SC"][vol])
        if cnt < minimum:
            gaps.append(f"S2 SC {vol}: {cnt}/{minimum} compiled units")

    # BC (S2): V1>=4, V2>=5, V3>=7, V4>=4 (total >=20)
    bc_req = {"V1": 4, "V2": 5, "V3": 7, "V4": 4}
    for vol, minimum in bc_req.items():
        cnt = len(by_subj_vol["BC"][vol])
        if cnt < minimum:
            gaps.append(f"S2 BC {vol}: {cnt}/{minimum} compiled units")

    # BM (S2): all 4 volumes >=1 each, >=4 total workbooks, >=80 cumulative pages
    bm_total_wbs = sum(len(v) for v in by_subj_vol["BM"].values())
    bm_total_pages = sum(w["pages_count"] for v in by_subj_vol["BM"].values() for w in v)
    for vol in ("V1", "V2", "V3", "V4"):
        if len(by_subj_vol["BM"][vol]) < 1:
            gaps.append(f"S2 BM {vol}: {len(by_subj_vol['BM'][vol])}/1 compiled units")
    if bm_total_wbs < 4 or bm_total_pages < 80:
        gaps.append(f"S2 BM totals: {bm_total_wbs} workbooks ({bm_total_pages} pages), need >=4 wbs & >=80p")

    # ENG (S2): V1>=2, V2..V4>=1 each, >=5 total workbooks, >=100 cumulative pages
    eng_req = {"V1": 2, "V2": 1, "V3": 1, "V4": 1}
    eng_total_wbs = sum(len(v) for v in by_subj_vol["ENG"].values())
    eng_total_pages = sum(w["pages_count"] for v in by_subj_vol["ENG"].values() for w in v)
    for vol, minimum in eng_req.items():
        if len(by_subj_vol["ENG"][vol]) < minimum:
            gaps.append(f"S2 ENG {vol}: {len(by_subj_vol['ENG'][vol])}/{minimum} compiled units")
    if eng_total_wbs < 5 or eng_total_pages < 100:
        gaps.append(f"S2 ENG totals: {eng_total_wbs} workbooks ({eng_total_pages} pages), need >=5 wbs & >=100p")

    if len(s2_wbs) < 55:
        gaps.append(f"Global S2 compiled workbooks: {len(s2_wbs)}/55")

    assert not gaps, (
        "[CONTENT-GATE Features #10-#28] S2 V1-V4 curriculum coverage incomplete: "
        + "; ".join(gaps)
    )


@test_case("T4-04", 4, "Dynamic 100% Disk All-Lesson Smoke Sweep")
def t4_04_dynamic_all_lesson_smoke_sweep(env: E2EEnv) -> None:
    all_wbs = env.compiled_workbooks()
    assert all_wbs, "No compiled HTML workbooks found on disk"

    # Reuse ONE BrowserContext for speed across 14 -> 110+ compiled files
    ctx, diag = env.new_context(block_external=True)
    try:
        page = ctx.new_page()
        for idx, wb in enumerate(all_wbs):
            first_pg_obj = wb["data"]["pages"][0]
            first_pg = first_pg_obj["page"]
            expected_q_cnt = sum(len(s["questions"]) for s in first_pg_obj["sections"])

            # Load #lab cleanly
            env.goto_fresh_hash(page, env.url_for(wb["rel_path"], "#lab"))
            if idx > 0:
                page.evaluate("() => localStorage.clear()")
            assert page.locator("#view-lab").is_visible(), f"{wb['rel_path']}: #view-lab not visible"
            assert len(page.locator("#view-lab").inner_text().strip()) > 20, f"{wb['rel_path']}: empty #view-lab"

            # Open page 1 -> verify all page-1 question cards render
            click_page_pill(page, first_pg)
            assert page.locator("#view-page").is_visible(), f"{wb['rel_path']}: #view-page not visible"
            card_cnt = page.locator("#view-page .q-card").count()
            assert card_cnt == expected_q_cnt, (
                f"{wb['rel_path']}#page={first_pg}: rendered {card_cnt} cards, expected {expected_q_cnt}"
            )

            # On every Teacher workbook, test one-click Fill Current Page Answers!
            if wb["edition"] == "teacher":
                page.locator('[onclick*="fillCurrentPageAnswers"]').first.click()
                verify_teacher_fill_populated_page(page, first_pg_obj)
            else:
                assert page.locator("#btn-teacher, .teacher-bar").count() == 0, (
                    f"{wb['rel_path']}: Student file rendered Teacher controls!"
                )

            # Open #report -> verify report renders cleanly
            page.locator('#mode-pills button[onclick*="openReport"]').click()
            assert page.locator("#view-report").is_visible(), f"{wb['rel_path']}: #view-report not visible"

        diag.assert_clean(f"T4-04 ({len(all_wbs)} files)", allow_external=False)
    finally:
        ctx.close()


@test_case("T4-05", 4, "True Offline Classroom Simulation (file:// + Network-Blocked HTTP)")
def t4_05_true_offline_classroom_simulation(env: E2EEnv) -> None:
    # Pick 1 Student + Teacher pair per present subject
    by_subj: Dict[str, Dict[str, Any]] = {}
    for w in env.compiled_workbooks("student"):
        by_subj.setdefault(w["subject"], w)
    assert by_subj, "No compiled Student workbooks discovered"

    # 1. Network-blocked HTTP mode across portals + all present subjects
    ctx_http, diag_http = env.new_context(block_external=True)
    try:
        page = ctx_http.new_page()
        for portal in ("student.html", "index.html"):
            page.goto(env.url_for(portal), wait_until="load")
            assert page.locator("#live-grid .live-card").count() > 0

        for subj, swb in by_subj.items():
            p1 = swb["data"]["pages"][0]
            q1 = p1["sections"][0]["questions"][0]
            env.goto_fresh_hash(page, env.url_for(swb["rel_path"], "#lab"))
            assert page.locator("#view-lab").is_visible()
            click_page_pill(page, p1["page"])
            solve_question_via_dom(page, q1, wrong=False)
            assert is_card_ok(page, q1["id"])
        diag_http.assert_clean("T4-05-http-offline", allow_external=False)
    finally:
        ctx_http.close()

    # 2. Direct file:// protocol mode across portals + Student/Teacher pairs + SVG + hub-back
    ctx_file, diag_file = env.new_context(block_external=True)
    try:
        page = ctx_file.new_page()
        for portal in ("student.html", "index.html"):
            page.goto(env.file_url_for(portal), wait_until="load")
            assert page.locator("#live-grid .live-card").count() > 0

        for subj, swb in by_subj.items():
            p1 = swb["data"]["pages"][0]
            q1 = p1["sections"][0]["questions"][0]
            trel = find_twin_teacher_rel(swb["rel_path"])

            # Student via file://
            page.goto(env.file_url_for(swb["rel_path"], "#lab"), wait_until="load")
            assert page.locator("#view-lab").is_visible()
            lab_btns = page.locator("#view-lab button:visible")
            if lab_btns.count() > 0:
                lab_btns.first.click()
            click_page_pill(page, p1["page"])
            # Verify any rendered SVGs have non-zero size offline
            bad_svgs = page.eval_on_selector_all(
                "#view-page svg",
                "els => els.filter(e => { const r = e.getBoundingClientRect(); return r.width <= 0 || r.height <= 0; }).length",
            )
            assert bad_svgs == 0, f"{swb['rel_path']} file:// rendered {bad_svgs} degenerate <svg> elements"
            solve_question_via_dom(page, q1, wrong=False)
            assert is_card_ok(page, q1["id"])
            page.locator("a.hub-back").click()
            page.wait_for_load_state("load")
            assert page.url.endswith("/student.html")

            # Teacher via file://
            page.goto(env.file_url_for(trel, f"#page={p1['page']}"), wait_until="load")
            page.locator('[onclick*="fillCurrentPageAnswers"]').first.click()
            verify_teacher_fill_populated_page(page, p1)
            page.locator("a.hub-back").click()
            page.wait_for_load_state("load")
            assert page.url.endswith("/index.html")

        diag_file.assert_clean("T4-05-file-offline", allow_external=False)
    finally:
        ctx_file.close()


@test_case("T4-06", 4, "Full Static Audit Gate (node scripts/audit_all.js)")
def t4_06_full_static_audit_gate(env: E2EEnv) -> None:
    proc = subprocess.run(
        ["node", "scripts/audit_all.js"],
        cwd=str(env.root),
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert proc.returncode == 0, (
        f"node scripts/audit_all.js exited {proc.returncode}\n"
        f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    )
    assert "[ALL AUDITS PASSED]" in proc.stdout, (
        f"Expected '[ALL AUDITS PASSED]' in audit_all.js stdout, got:\n{proc.stdout}"
    )


@test_case("T4-07", 4, "Repository Hygiene, .gitignore, Backup Inventory & sync_drive.py Safety", gate="M1")
def t4_07_repo_hygiene_and_sync_safety(env: E2EEnv) -> None:
    # 1. .gitignore contains .agents/ and git recognizes .agents/ as ignored
    gitignore = (env.root / ".gitignore").read_text(encoding="utf-8")
    gitignore_lines = [ln.strip() for ln in gitignore.splitlines()]
    assert any(ln in (".agents/", ".agents") for ln in gitignore_lines), (
        "[M1-GATE Feature #1] .gitignore does not exclude .agents/"
    )
    chk_ign = subprocess.run(
        ["git", "check-ignore", "-q", ".agents/"],
        cwd=str(env.root),
        capture_output=True,
        text=True,
        timeout=15,
    )
    assert chk_ign.returncode == 0, "[M1-GATE Feature #1] git check-ignore -q .agents/ exited non-zero"

    # 2. Zero tracked files under .agents/
    ls_agents = subprocess.run(
        ["git", "ls-files", ".agents"],
        cwd=str(env.root),
        capture_output=True,
        text=True,
        timeout=15,
    )
    assert ls_agents.returncode == 0
    assert ls_agents.stdout.strip() == "", f"Tracked files found under .agents/: {ls_agents.stdout}"

    # 3. scripts/audit_all.js skips tests/ directory in its HTML walker (pure static check)
    audit_src = (env.root / "scripts" / "audit_all.js").read_text(encoding="utf-8")
    assert re.search(r"['\"]tests['\"]", audit_src), (
        "[M1-GATE Feature #1/#9] scripts/audit_all.js does not exclude 'tests' from HTML walking"
    )

    # 4. scripts/sync_drive.py excludes dotfiles, tests, scripts, __pycache__, PROJECT.md, TEST_INFRA.md, TEST_READY.md
    # Verified purely locally via AST/static inspection — NEVER executes gdrive commands!
    sync_src = (env.root / "scripts" / "sync_drive.py").read_text(encoding="utf-8")
    tree = ast.parse(sync_src)
    skip_literals: Set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            skip_literals.add(node.value)
    required_skips = {"tests", "scripts", "__pycache__", "PROJECT.md", "TEST_INFRA.md", "TEST_READY.md"}
    missing_skips = sorted(required_skips - skip_literals)
    assert not missing_skips, (
        f"[M1-GATE Feature #1] scripts/sync_drive.py is missing required exclusion entries: {missing_skips}"
    )
    assert 'startswith(".")' in sync_src or "startswith('.')" in sync_src, (
        "[M1-GATE Feature #1] scripts/sync_drive.py does not exclude dotfiles (.agents/, .git/)"
    )

    # 5. scripts/sjkc_inventory_backup.json exists, parses as valid JSON, and covers S2-S6 (Feature #2)
    backup_path = env.root / "scripts" / "sjkc_inventory_backup.json"
    assert backup_path.exists(), (
        "[M1-GATE Feature #2] Missing scripts/sjkc_inventory_backup.json (persisted S2-S6 Drive inventory fallback)"
    )
    backup_data = json.loads(backup_path.read_text(encoding="utf-8"))
    assert isinstance(backup_data, dict), "scripts/sjkc_inventory_backup.json must be a JSON object"
    missing_grades = [g for g in ("S2", "S3", "S4", "S5", "S6") if g not in backup_data]
    assert not missing_grades, (
        f"[M1-GATE Feature #2] scripts/sjkc_inventory_backup.json missing grade keys: {missing_grades}"
    )
