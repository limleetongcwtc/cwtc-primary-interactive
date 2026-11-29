# -*- coding: utf-8 -*-
"""Opaque-box E2E test harness for CWTC Primary Interactive Workbooks.

Provides:
- Ephemeral ThreadingHTTPServer (127.0.0.1:0) with 204 /favicon.ico handling
- Shared Playwright Chrome/Chromium browser with isolated per-test BrowserContexts
- Automatic pageerror, console.error, and external-network-request collectors
- Dynamic catalog & compiled-HTML discovery (zero hardcoded lesson lists)
- Universal opaque-box DOM question driver for all 18 Engine v1 + 9 Engine v2 types
- @test_case registry supporting Tiers 1-4 and progressive gate metadata
"""
from __future__ import annotations

import functools
import html as html_mod
import http.server
import json
import os
import re
import socketserver
import threading
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, Iterator, List, Optional, Tuple
from urllib.parse import urlparse

from playwright.sync_api import Browser, BrowserContext, Page, Playwright, sync_playwright

ROOT = Path("/home/antigravity/cwtc-primary-interactive")
CHROME_PATH = "/usr/bin/google-chrome"

CANONICAL_SUBJECTS = {"MM", "SC", "BC", "BM", "ENG", "SEJ"}
CANONICAL_COLORS = {
    "MM": "#0d9488",
    "SC": "#2563eb",
    "BC": "#dc2626",
    "BM": "#d97706",
    "ENG": "#7c3aed",
    "SEJ": "#b45309",
}

# Explicit allowlist ONLY for the two pre-existing standalone legacy lessons.
# Never exempt any newly created workbooks.
LEGACY_STANDALONE_FILES = {
    "lessons/s2/s2-mm-c7-space-geometry.html",
    "lessons/s4/s4-bc-v1-t1-p5-xing-si-zi.html",
    "lessons/teacher/s4/s4-bc-v1-t1-p5-xing-si-zi-teacher.html",
}
LEGACY_STUDENT_ONLY = {
    "lessons/s2/s2-mm-c7-space-geometry.html",
}
LEGACY_CDN_ALLOWLIST = {
    "lessons/s2/s2-mm-c7-space-geometry.html",
}

FORBIDDEN_STUDENT_TOKENS = [
    'id="btn-teacher"',
    "toggleTeacher",
    "fillCurrentPageAnswers",
    "一键填入本页答案",
    "教师模式",
    "teacherHref",
    "lessons/teacher/",
    "drive_source_url",
    "drive.google.com/file/",
]

ENGINE_V1_NUMERIC_TEXT_TYPES = [
    "number",
    "text",
    "decimal",
    "multi_number",
    "sequence",
    "divrem",
    "fraction",
    "range_number",
    "range_set",
]

ENGINE_V1_WIDGET_TYPES = [
    "choice",
    "choice_and_proof",
    "order",
    "classify",
    "equation_unknown",
    "place_analysis",
    "value_analysis",
    "rounding_table",
    "custom_digits_order",
]

ENGINE_V2_SELECTION_TYPES = [
    "matching",
    "word_bank",
    "inline_choice",
    "multi_select",
    "true_false_group",
]

ENGINE_V2_INPUT_VISUAL_TYPES = [
    "multi_text",
    "data_table",
    "shade_grid",
    "guided_writing",
]

ALL_V1_TYPES = set(ENGINE_V1_NUMERIC_TEXT_TYPES) | set(ENGINE_V1_WIDGET_TYPES)
ALL_V2_TYPES = set(ENGINE_V2_SELECTION_TYPES) | set(ENGINE_V2_INPUT_VISUAL_TYPES)
ALL_KNOWN_Q_TYPES = ALL_V1_TYPES | ALL_V2_TYPES


# ---------------------------------------------------------------------------
# Test Registry
# ---------------------------------------------------------------------------

@dataclass
class TestSpec:
    test_id: str
    tier: int
    name: str
    fn: Callable[["E2EEnv"], None]
    gate: Optional[str] = None  # None (baseline), "M1", or "CONTENT"


_REGISTRY: List[TestSpec] = []


def test_case(test_id: str, tier: int, name: str, gate: Optional[str] = None):
    """Decorator registering an opaque-box E2E test case."""
    if gate not in (None, "M1", "CONTENT"):
        raise ValueError(f"Invalid gate {gate!r} for {test_id}")

    def decorator(fn: Callable[["E2EEnv"], None]):
        _REGISTRY.append(TestSpec(test_id=test_id, tier=tier, name=name, fn=fn, gate=gate))
        return fn

    return decorator


def get_registered_tests() -> List[TestSpec]:
    return list(_REGISTRY)


# ---------------------------------------------------------------------------
# Ephemeral Local HTTP Server
# ---------------------------------------------------------------------------

class QuietStaticHandler(http.server.SimpleHTTPRequestHandler):
    """Static file handler that silences logs and returns 204 for /favicon.ico."""

    def do_GET(self):
        if self.path.split("?", 1)[0] == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return
        super().do_GET()

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        return


class _ThreadingHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


class LocalStaticServer:
    def __init__(self, root: Path = ROOT):
        self.root = root
        self._httpd: Optional[_ThreadingHTTPServer] = None
        self._thread: Optional[threading.Thread] = None
        self.port: int = 0

    @property
    def base_url(self) -> str:
        return f"http://127.0.0.1:{self.port}"

    def start(self) -> "LocalStaticServer":
        handler = functools.partial(QuietStaticHandler, directory=str(self.root))
        self._httpd = _ThreadingHTTPServer(("127.0.0.1", 0), handler)
        self.port = self._httpd.server_address[1]
        self._thread = threading.Thread(target=self._httpd.serve_forever, daemon=True)
        self._thread.start()
        return self

    def stop(self) -> None:
        if self._httpd is not None:
            self._httpd.shutdown()
            self._httpd.server_close()
            self._httpd = None
        if self._thread is not None:
            self._thread.join(timeout=3)
            self._thread = None


# ---------------------------------------------------------------------------
# Browser Session & Error Collectors
# ---------------------------------------------------------------------------

@dataclass
class PageDiagnostics:
    pageerrors: List[str] = field(default_factory=list)
    console_errors: List[str] = field(default_factory=list)
    external_requests: List[str] = field(default_factory=list)

    def clear(self) -> None:
        self.pageerrors.clear()
        self.console_errors.clear()
        self.external_requests.clear()

    def assert_clean(self, label: str = "", allow_external: bool = True) -> None:
        prefix = f"[{label}] " if label else ""
        assert not self.pageerrors, f"{prefix}Uncaught pageerror(s): {self.pageerrors}"
        assert not self.console_errors, f"{prefix}Console error(s): {self.console_errors}"
        if not allow_external:
            assert not self.external_requests, (
                f"{prefix}Unexpected external network request(s): {self.external_requests}"
            )


def _is_local_or_inline_url(url: str) -> bool:
    if url.startswith(("data:", "blob:", "about:", "file://")):
        return True
    parsed = urlparse(url)
    return parsed.hostname in ("127.0.0.1", "localhost")


class E2EEnv:
    """Shared server + Playwright browser environment passed to every test."""

    def __init__(self, browser_kind: str = "chrome", root: Path = ROOT):
        self.root = root
        self.browser_kind = browser_kind
        self.server = LocalStaticServer(root=root)
        self._pw: Optional[Playwright] = None
        self._browser: Optional[Browser] = None
        self._cache: Dict[str, Any] = {}

    @property
    def base_url(self) -> str:
        return self.server.base_url

    def url_for(self, rel_path: str, hash_frag: str = "") -> str:
        rel = rel_path.lstrip("/")
        return f"{self.base_url}/{rel}{hash_frag}"

    def file_url_for(self, rel_path: str, hash_frag: str = "") -> str:
        abs_path = (self.root / rel_path.lstrip("/")).resolve()
        return f"{abs_path.as_uri()}{hash_frag}"

    def _launch_browser(self) -> Browser:
        assert self._pw is not None, "Playwright not started"
        launch_args = [
            "--no-sandbox",
            "--disable-dev-shm-usage",
            "--disable-gpu",
            "--disable-crash-reporter",
            "--disable-extensions",
            "--disable-background-networking",
            "--no-first-run",
            "--disable-features=Translate,BackForwardCache",
        ]
        if self.browser_kind == "chrome" and os.path.exists(CHROME_PATH):
            return self._pw.chromium.launch(
                executable_path=CHROME_PATH,
                headless=True,
                args=launch_args,
            )
        return self._pw.chromium.launch(
            headless=True,
            args=launch_args,
        )

    def start(self) -> "E2EEnv":
        self.server.start()
        self._pw = sync_playwright().start()
        self._browser = self._launch_browser()
        return self

    def restart_browser(self) -> None:
        if self._browser is not None:
            try:
                self._browser.close()
            except Exception:
                pass
            self._browser = None
        self._browser = self._launch_browser()

    def stop(self) -> None:
        try:
            if self._browser is not None:
                self._browser.close()
        finally:
            self._browser = None
            if self._pw is not None:
                self._pw.stop()
                self._pw = None
            self.server.stop()

    def new_context(
        self,
        block_external: bool = False,
        viewport: Optional[Dict[str, int]] = None,
    ) -> Tuple[BrowserContext, PageDiagnostics]:
        assert self._browser is not None, "E2EEnv not started"
        kwargs: Dict[str, Any] = {
            "viewport": viewport or {"width": 1280, "height": 900},
        }
        ctx = self._browser.new_context(**kwargs)
        diag = PageDiagnostics()

        def _attach_page(page: Page) -> None:
            page.set_default_timeout(10000)
            page.on("pageerror", lambda exc: diag.pageerrors.append(str(exc)))
            page.on(
                "console",
                lambda msg: diag.console_errors.append(msg.text)
                if msg.type == "error"
                else None,
            )

        ctx.on("page", _attach_page)

        if block_external:
            external_url_re = re.compile(r"^https?://(?!(?:127\.0\.0\.1|localhost)(?::\d+)?(?:/|$))", re.IGNORECASE)

            def _handle_external_route(route):
                req_url = route.request.url
                diag.external_requests.append(req_url)
                route.abort("blockedbyclient")

            ctx.route(external_url_re, _handle_external_route)

        def _record_external(req):
            if not _is_local_or_inline_url(req.url) and req.url not in diag.external_requests:
                diag.external_requests.append(req.url)

        ctx.on("request", _record_external)

        return ctx, diag

    def open_page(
        self,
        url: str,
        block_external: bool = False,
        viewport: Optional[Dict[str, int]] = None,
        wait_until: str = "load",
    ) -> Tuple[BrowserContext, Page, PageDiagnostics]:
        ctx, diag = self.new_context(block_external=block_external, viewport=viewport)
        page = ctx.new_page()
        page.goto(url, wait_until=wait_until)
        return ctx, page, diag

    def goto_fresh_hash(self, page: Page, url_with_hash: str) -> None:
        """Navigate cleanly via about:blank so bootFromHash() executes fresh."""
        page.goto("about:blank", wait_until="domcontentloaded")
        try:
            page.goto(url_with_hash, wait_until="load")
        except Exception as exc:
            if "ERR_ABORTED" in str(exc):
                page.goto("about:blank", wait_until="domcontentloaded")
                page.goto(url_with_hash, wait_until="load")
            else:
                raise

    # Cached read-only discovery helpers
    def student_catalog(self) -> Dict[str, Any]:
        if "student_catalog" not in self._cache:
            self._cache["student_catalog"] = load_student_catalog(self.root)
        return self._cache["student_catalog"]

    def teacher_catalog(self) -> Dict[str, Any]:
        if "teacher_catalog" not in self._cache:
            self._cache["teacher_catalog"] = load_teacher_catalog(self.root)
        return self._cache["teacher_catalog"]

    def compiled_workbooks(self, edition: Optional[str] = None) -> List[Dict[str, Any]]:
        if "compiled_workbooks" not in self._cache:
            self._cache["compiled_workbooks"] = discover_compiled_workbooks(self.root)
        all_wbs = self._cache["compiled_workbooks"]
        if edition is None:
            return list(all_wbs)
        return [w for w in all_wbs if w["edition"] == edition]

    def legacy_htmls(self) -> List[str]:
        if "legacy_htmls" not in self._cache:
            self._cache["legacy_htmls"] = discover_legacy_htmls(self.root)
        return list(self._cache["legacy_htmls"])


# ---------------------------------------------------------------------------
# Dynamic Catalog & Compiled Artifact Discovery
# ---------------------------------------------------------------------------

def _parse_js_window_object(js_path: Path, var_name: str) -> Dict[str, Any]:
    raw = js_path.read_text(encoding="utf-8")
    pattern = rf"window\.{re.escape(var_name)}\s*=\s*(\{{[\s\S]*\}})\s*;?\s*$"
    m = re.search(pattern, raw.strip())
    if not m:
        raise AssertionError(f"Could not parse window.{var_name} from {js_path}")
    return json.loads(m.group(1))


def load_student_catalog(root: Path = ROOT) -> Dict[str, Any]:
    return _parse_js_window_object(root / "assets" / "student-catalog.js", "CWTC_STUDENT_CATALOG")


def load_teacher_catalog(root: Path = ROOT) -> Dict[str, Any]:
    return _parse_js_window_object(root / "assets" / "curriculum-data.js", "CWTC_CATALOG")


def strip_style_blocks(html_text: str) -> str:
    return re.sub(r"<style\b[^>]*>[\s\S]*?</style>", "", html_text, flags=re.IGNORECASE)


def strip_html_tags(text: str) -> str:
    cleaned = re.sub(r"<[^>]+>", " ", str(text or ""))
    cleaned = html_mod.unescape(cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def extract_embedded_data(html_path: Path) -> Optional[Dict[str, Any]]:
    text = html_path.read_text(encoding="utf-8")
    m = re.search(r"const\s+DATA\s*=\s*(\{[\s\S]*?\});\s*\n", text)
    if not m:
        return None
    return json.loads(m.group(1))


def discover_all_lesson_htmls(root: Path = ROOT) -> Dict[str, List[str]]:
    lessons_dir = root / "lessons"
    student_files: List[str] = []
    teacher_files: List[str] = []
    if not lessons_dir.exists():
        return {"student": [], "teacher": []}
    for p in sorted(lessons_dir.rglob("*.html")):
        rel = p.relative_to(root).as_posix()
        if rel.startswith("lessons/teacher/"):
            teacher_files.append(rel)
        else:
            student_files.append(rel)
    return {"student": student_files, "teacher": teacher_files}


def discover_compiled_workbooks(root: Path = ROOT) -> List[Dict[str, Any]]:
    discovered = discover_all_lesson_htmls(root)
    results: List[Dict[str, Any]] = []
    for edition_key in ("student", "teacher"):
        for rel in discovered[edition_key]:
            abs_path = root / rel
            data = extract_embedded_data(abs_path)
            if data is None:
                continue
            meta = data.get("meta", {})
            pages = data.get("pages", [])
            q_list = list(iter_questions(data))
            results.append(
                {
                    "rel_path": rel,
                    "abs_path": abs_path,
                    "edition": edition_key,
                    "data": data,
                    "meta": meta,
                    "id": meta.get("id", ""),
                    "grade": meta.get("grade", ""),
                    "subject": meta.get("subject", ""),
                    "volume": meta.get("volume", ""),
                    "lab_type": meta.get("lab_type", ""),
                    "pages_count": len(pages),
                    "questions_count": len(q_list),
                }
            )
    return results


def discover_legacy_htmls(root: Path = ROOT) -> List[str]:
    discovered = discover_all_lesson_htmls(root)
    legacy: List[str] = []
    for rel in discovered["student"] + discovered["teacher"]:
        if extract_embedded_data(root / rel) is None:
            legacy.append(rel)
    return sorted(legacy)


def iter_questions(data: Dict[str, Any]) -> Iterator[Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any]]]:
    for page_obj in data.get("pages", []):
        for sec in page_obj.get("sections", []):
            for q in sec.get("questions", []):
                yield page_obj, sec, q


def find_question_instances(
    workbooks: List[Dict[str, Any]],
    q_type: str,
) -> List[Tuple[Dict[str, Any], int, Dict[str, Any]]]:
    hits: List[Tuple[Dict[str, Any], int, Dict[str, Any]]] = []
    for wb in workbooks:
        for page_obj, _sec, q in iter_questions(wb["data"]):
            if q.get("type") == q_type:
                hits.append((wb, page_obj["page"], q))
    return hits


def find_twin_teacher_rel(student_rel: str) -> str:
    # lessons/s2/foo.html -> lessons/teacher/s2/foo-teacher.html
    parts = student_rel.split("/")
    assert len(parts) == 3 and parts[0] == "lessons", f"Unexpected student path: {student_rel}"
    stem = parts[2][:-5] if parts[2].endswith(".html") else parts[2]
    return f"lessons/teacher/{parts[1]}/{stem}-teacher.html"


def find_twin_student_rel(teacher_rel: str) -> str:
    # lessons/teacher/s2/foo-teacher.html -> lessons/s2/foo.html
    parts = teacher_rel.split("/")
    assert len(parts) == 4 and parts[0] == "lessons" and parts[1] == "teacher", (
        f"Unexpected teacher path: {teacher_rel}"
    )
    fname = parts[3]
    if fname.endswith("-teacher.html"):
        fname = fname[:-len("-teacher.html")] + ".html"
    return f"lessons/{parts[2]}/{fname}"


# ---------------------------------------------------------------------------
# Portal Filter Discovery (M1-Resilient Structural Locators)
# ---------------------------------------------------------------------------

def discover_live_filter_groups(page: Page) -> Dict[str, Dict[str, Any]]:
    """Inspect pills inside section[aria-labelledby='live-heading'] semantically.

    Returns dict with keys 'grade', 'subject', 'volume', each mapping canonical
    token (e.g. 'ALL', 'S2', 'MM', 'SC', 'V1') to a Playwright locator.
    """
    live_sec = page.locator('section[aria-labelledby="live-heading"]')
    groups = live_sec.locator(".pill-group, [role='group'], .filter-row, .filter-bar, div:has(> button.f-pill)")
    group_count = groups.count()

    result: Dict[str, Dict[str, Any]] = {"grade": {}, "subject": {}, "volume": {}}
    subject_tokens = ["MM", "SC", "BC", "BM", "ENG", "SEJ"]
    volume_tokens = ["V1", "V2", "V3", "V4"]
    grade_tokens = ["S2", "S3", "S4", "S5", "S6"]

    for gi in range(group_count):
        grp = groups.nth(gi)
        pills = grp.locator(":scope > button.f-pill, :scope > .f-pill")
        if pills.count() == 0:
            pills = grp.locator("button.f-pill, .f-pill")
        n = pills.count()
        if n == 0:
            continue
        texts = [pills.nth(i).inner_text().strip() for i in range(n)]
        joined = " | ".join(texts)

        # Classify group by tokens present
        subj_hits = [t for t in subject_tokens if re.search(rf"\b{t}\b", joined)]
        vol_hits = [t for t in volume_tokens if re.search(rf"\b{t}\b", joined)]
        grade_hits = [t for t in grade_tokens if re.search(rf"\b{t}\b", joined)]

        if len(subj_hits) >= 2 and not result["subject"]:
            kind = "subject"
            tokens = subject_tokens
        elif len(vol_hits) >= 2 and not result["volume"]:
            kind = "volume"
            tokens = volume_tokens
        elif len(grade_hits) >= 1 and not result["grade"]:
            kind = "grade"
            tokens = grade_tokens
        else:
            continue

        for i, txt in enumerate(texts):
            loc = pills.nth(i)
            matched_tok = None
            for tok in tokens:
                if re.search(rf"\b{tok}\b", txt):
                    matched_tok = tok
                    break
            if matched_tok:
                result[kind][matched_tok] = loc
            elif i == 0 or "ALL" in txt.upper() or "全部" in txt or "All" in txt:
                result[kind]["ALL"] = loc

    return result


# ---------------------------------------------------------------------------
# Universal Opaque-Box DOM Question Driver (18 v1 + 9 v2 Types)
# ---------------------------------------------------------------------------

def _norm_compare(s: str) -> str:
    return re.sub(r"\s+", " ", strip_html_tags(s)).strip()


def click_card_check(page: Page, qid: str) -> None:
    btn = page.locator(f"#card-{qid} button[onclick*='checkQ']").first
    if btn.count() > 0:
        btn.click()
        return
    # Fallback: last primary button inside card
    fallback = page.locator(f"#card-{qid} button.btn-primary").last
    assert fallback.count() > 0, f"No Check button found inside #card-{qid}"
    fallback.click()


def _pick_wrong_number(ans: Any) -> str:
    s = re.sub(r"[^0-9.\-]", "", str(ans))
    try:
        v = float(s)
        wrong_v = int(v) + 97 if v == int(v) else round(v + 9.37, 2)
        return str(wrong_v)
    except ValueError:
        return "99999"


def _click_button_matching_text(buttons_locator, target_text: str) -> bool:
    """Click first button whose normalized text matches target_text (or stripped HTML)."""
    target_norm = _norm_compare(target_text)
    n = buttons_locator.count()
    # Pass 1: exact normalized match
    for i in range(n):
        b = buttons_locator.nth(i)
        if _norm_compare(b.inner_text()) == target_norm:
            b.click()
            return True
    # Pass 2: innerHTML normalized match
    for i in range(n):
        b = buttons_locator.nth(i)
        raw_html = b.evaluate("el => el.innerHTML")
        if _norm_compare(raw_html) == target_norm or raw_html.strip() == str(target_text).strip():
            b.click()
            return True
    return False


def solve_question_via_dom(page: Page, q: Dict[str, Any], wrong: bool = False, check: bool = True) -> None:
    """Drive a question strictly via real Playwright DOM user actions (fill/click).

    Supports all 18 Engine v1 types and all 9 Engine v2 types.
    NEVER calls checkQ() or internal grading JS helpers directly.
    """
    qid = q["id"]
    qtype = q["type"]
    card = page.locator(f"#card-{qid}")
    assert card.count() == 1, f"Question card #card-{qid} not found on current page"

    # ---------------- Engine v1 types ----------------
    if qtype == "number":
        val = _pick_wrong_number(q["answer"]) if wrong else str(q["answer"])
        page.locator(f"#inp-{qid}").fill(val)
        if check:
            click_card_check(page, qid)
        return

    if qtype == "decimal":
        val = _pick_wrong_number(q["answer"]) if wrong else str(q["answer"])
        page.locator(f"#inp-{qid}").fill(val)
        if check:
            click_card_check(page, qid)
        return

    if qtype == "text":
        answers = q.get("answers", [])
        if wrong:
            val = "___DEFINITELY_WRONG_ANSWER_XYZ987___"
        elif answers:
            val = str(answers[0])
        elif q.get("accept_keywords"):
            # Build an answer containing one keyword from every required group
            parts = [grp[0] for grp in q["accept_keywords"] if grp]
            val = " ".join(parts)
        else:
            val = str(q.get("display", ""))
        page.locator(f"#inp-{qid}").fill(val)
        if check:
            click_card_check(page, qid)
        return

    if qtype == "range_number":
        if wrong:
            val = str(int(q["max_val"]) + 50000)
        else:
            val = str(q.get("exact", q["min_val"]))
        page.locator(f"#inp-{qid}").fill(val)
        if check:
            click_card_check(page, qid)
        return

    if qtype == "choice":
        opts = q["options"]
        ans = q["answer"]
        target = next((o for o in opts if o != ans), opts[0]) if wrong else ans
        btns = page.locator(f"#ch-{qid} .choice-btn")
        assert _click_button_matching_text(btns, target), (
            f"Could not find choice button {target!r} in #ch-{qid}"
        )
        # choice auto-checks on click
        return

    if qtype == "divrem":
        if wrong:
            page.locator(f"#inp-{qid}-q").fill(_pick_wrong_number(q["q"]))
            page.locator(f"#inp-{qid}-r").fill("99")
        else:
            page.locator(f"#inp-{qid}-q").fill(str(q["q"]))
            page.locator(f"#inp-{qid}-r").fill(str(q["r"]))
        if check:
            click_card_check(page, qid)
        return

    if qtype == "fraction":
        w_inp = page.locator(f"#inp-{qid}-w")
        if wrong:
            if w_inp.count() > 0:
                w_inp.fill("9")
            page.locator(f"#inp-{qid}-n").fill("97")
            page.locator(f"#inp-{qid}-d").fill("99")
        else:
            if w_inp.count() > 0:
                w_val = q.get("w", 0)
                w_inp.fill(str(w_val) if w_val else "")
            page.locator(f"#inp-{qid}-n").fill(str(q["n"]))
            page.locator(f"#inp-{qid}-d").fill(str(q["d"]))
        if check:
            click_card_check(page, qid)
        return

    if qtype == "place_analysis":
        for i, ans in enumerate(q["answers"]):
            val = _pick_wrong_number(ans) if wrong else str(ans)
            page.locator(f"#inp-{qid}-{i}").fill(val)
        if check:
            click_card_check(page, qid)
        return

    if qtype == "value_analysis":
        for i, ans in enumerate(q["answers"]):
            val = _pick_wrong_number(ans) if wrong else str(ans)
            page.locator(f"#inp-{qid}-{i}").fill(val)
        if check:
            click_card_check(page, qid)
        return

    if qtype == "order":
        # Reset first if already interacted
        reset_btn = card.locator("button[onclick*='orderReset']")
        if reset_btn.count() > 0:
            reset_btn.first.click()
        seq = list(reversed(q["answer"])) if wrong else list(q["answer"])
        if wrong and seq == q["answer"] and len(seq) >= 2:
            seq[0], seq[1] = seq[1], seq[0]
        for label in seq:
            bank_btns = page.locator(f"#ob-{qid} .order-chip:not(.used)")
            assert _click_button_matching_text(bank_btns, label), (
                f"Could not find unused order chip {label!r} in #ob-{qid}"
            )
        if check:
            click_card_check(page, qid)
        return

    if qtype == "sequence":
        blanks = [n for n in q["nodes"] if n.get("blank")]
        for i, b in enumerate(blanks):
            val = _pick_wrong_number(b["answer"]) if wrong else str(b["answer"])
            page.locator(f"#inp-{qid}-{i}").fill(val)
        if check:
            click_card_check(page, qid)
        return

    if qtype == "classify":
        reset_btn = card.locator("button[onclick*='classifyReset']")
        if reset_btn.count() > 0:
            reset_btn.first.click()
        groups = q["groups"]
        if wrong and len(groups) >= 2:
            # Place all items into the wrong group (rotated by +1)
            for gi, g in enumerate(groups):
                wrong_g = groups[(gi + 1) % len(groups)]
                page.locator(f"#cbox-{qid}-{wrong_g['id']}").click()
                for item in g["answers"]:
                    chip = page.locator(f"#cb-{qid} .order-chip:not(.used)")
                    assert _click_button_matching_text(chip, item), (
                        f"Classify chip {item!r} not found in #cb-{qid}"
                    )
        else:
            for g in groups:
                page.locator(f"#cbox-{qid}-{g['id']}").click()
                for item in g["answers"]:
                    chip = page.locator(f"#cb-{qid} .order-chip:not(.used)")
                    assert _click_button_matching_text(chip, item), (
                        f"Classify chip {item!r} not found in #cb-{qid}"
                    )
        if check:
            click_card_check(page, qid)
        return

    if qtype == "rounding_table":
        for ri, row in enumerate(q["rows"]):
            for ci, ans in enumerate(row["answers"]):
                val = _pick_wrong_number(ans) if wrong else str(ans)
                page.locator(f"#inp-{qid}-{ri}-{ci}").fill(val)
        if check:
            click_card_check(page, qid)
        return

    if qtype == "range_set":
        sample = q["sample"]
        for i in range(q["count"]):
            val = str(int(q["max_val"]) + 5000 + i) if wrong else str(sample[i])
            page.locator(f"#inp-{qid}-{i}").fill(val)
        if check:
            click_card_check(page, qid)
        return

    if qtype == "custom_digits_order":
        sample = list(q["sample"])
        vals = list(reversed(sample)) if wrong else sample
        for i, v in enumerate(vals):
            page.locator(f"#inp-{qid}-{i}").fill(str(v))
        if check:
            click_card_check(page, qid)
        return

    if qtype == "equation_unknown":
        eq_opts = q["eq_options"]
        eq_ans = q["eq_answer"]
        target_eq = next((o for o in eq_opts if o != eq_ans), eq_opts[0]) if wrong else eq_ans
        btns = page.locator(f"#eqch-{qid} .choice-btn")
        assert _click_button_matching_text(btns, target_eq), (
            f"Equation choice {target_eq!r} not found in #eqch-{qid}"
        )
        v_str = _pick_wrong_number(q["val_answer"]) if wrong else str(q["val_answer"])
        page.locator(f"#inp-{qid}-val").fill(v_str)
        if check:
            click_card_check(page, qid)
        return

    if qtype == "multi_number":
        for i, f in enumerate(q["fields"]):
            val = _pick_wrong_number(f["answer"]) if wrong else str(f["answer"])
            page.locator(f"#inp-{qid}-{i}").fill(val)
        if check:
            click_card_check(page, qid)
        return

    if qtype == "choice_and_proof":
        for i, f in enumerate(q["fields"]):
            val = _pick_wrong_number(f["answer"]) if wrong else str(f["answer"])
            page.locator(f"#inp-{qid}-{i}").fill(val)
        opts = q["options"]
        ans = q["choice_answer"]
        target = next((o for o in opts if o != ans), opts[0]) if wrong else ans
        btns = page.locator(f"#cpch-{qid} .choice-btn")
        assert _click_button_matching_text(btns, target), (
            f"Choice-and-proof option {target!r} not found in #cpch-{qid}"
        )
        if check:
            click_card_check(page, qid)
        return

    # ---------------- Engine v2 types (structural opaque-box DOM drivers) ----------------
    if qtype == "multi_text":
        inputs = card.locator("input")
        fields = q["fields"]
        assert inputs.count() >= len(fields), f"multi_text #{qid}: expected >= {len(fields)} inputs"
        for i, f in enumerate(fields):
            ans_list = f.get("answers", [])
            correct_val = str(ans_list[0] if ans_list else f.get("display", ""))
            val = "___WRONG_MULTI_TEXT___" if wrong else correct_val
            inputs.nth(i).fill(val)
        if check:
            click_card_check(page, qid)
        return

    if qtype == "data_table":
        inputs = card.locator("table input")
        expected_vals: List[str] = []
        for row in q["rows"]:
            for cell in row["cells"]:
                if "fixed" not in cell:
                    ans_list = cell.get("answers", [])
                    expected_vals.append(str(ans_list[0] if ans_list else cell.get("display", "")))
        assert inputs.count() >= len(expected_vals), (
            f"data_table #{qid}: expected >= {len(expected_vals)} inputs, got {inputs.count()}"
        )
        for i, exp in enumerate(expected_vals):
            val = "___WRONG_CELL___" if wrong else exp
            inputs.nth(i).fill(val)
        if check:
            click_card_check(page, qid)
        return

    if qtype == "guided_writing":
        field_el = card.locator("textarea, input[type='text'], input:not([type])").first
        assert field_el.count() > 0, f"guided_writing #{qid}: no textarea/input found"
        if wrong:
            field_el.fill("a")
        else:
            model = strip_html_tags(q.get("model_answer", ""))
            kws = q.get("required_keywords", [])
            parts = [model] if model else []
            for kw in kws:
                if isinstance(kw, list) and kw:
                    if not any(k.lower() in model.lower() for k in kw):
                        parts.append(str(kw[0]))
                elif isinstance(kw, str) and kw.lower() not in model.lower():
                    parts.append(kw)
            text = " ".join(p for p in parts if p).strip()
            min_chars = int(q.get("min_chars", 6))
            if len(text) < min_chars:
                text = (text + " " + " ".join(q.get("cues", [])) + " complete answer").strip()
            field_el.fill(text)
        if check:
            click_card_check(page, qid)
        return

    if qtype == "multi_select":
        # Click interactive option buttons (exclude check/reset/audio buttons)
        opt_btns = card.locator("button:not([onclick*='checkQ']):not([onclick*='Reset']):not([onclick*='speak'])")
        answers = set(q["answers"])
        opts = q["options"]
        if wrong:
            wrong_opts = [o for o in opts if o not in answers]
            target_set = [wrong_opts[0]] if wrong_opts else [opts[0]]
        else:
            target_set = list(q["answers"])
        # Clear any already-selected buttons first
        for i in range(opt_btns.count()):
            b = opt_btns.nth(i)
            cls = b.get_attribute("class") or ""
            if "selected" in cls or "active" in cls:
                b.click()
        for target in target_set:
            assert _click_button_matching_text(opt_btns, target), (
                f"multi_select #{qid}: option {target!r} not found"
            )
        if check:
            click_card_check(page, qid)
        return

    if qtype == "true_false_group":
        stmts = q["statements"]
        labels = q.get("labels", ["✓", "✗"])
        rows = card.locator("tr:has(button), .tf-row:has(button), [data-tf-row]")
        assert rows.count() >= len(stmts), (
            f"true_false_group #{qid}: expected >= {len(stmts)} rows, got {rows.count()}"
        )
        for i, st in enumerate(stmts):
            want_true = (not bool(st["answer"])) if wrong else bool(st["answer"])
            row_btns = rows.nth(i).locator("button")
            assert row_btns.count() >= 2, f"true_false_group #{qid} row {i}: expected >=2 buttons"
            target_label = labels[0] if want_true else labels[1]
            if not _click_button_matching_text(row_btns, target_label):
                row_btns.nth(0 if want_true else 1).click()
        if check:
            click_card_check(page, qid)
        return

    if qtype == "shade_grid":
        reset_btn = card.locator("button[onclick*='Reset'], button[onclick*='reset']")
        if reset_btn.count() > 0:
            reset_btn.first.click()
        cells = card.locator("[data-cell], .shade-cell, .sg-cell, .grid-cell, svg [onclick]")
        total_cells = cells.count()
        assert total_cells > 0, f"shade_grid #{qid}: no clickable shade cells found"
        if wrong:
            target_cnt = int(q.get("target", len(q.get("exact_cells", []))))
            pick_cnt = 1 if target_cnt != 1 else (2 if total_cells >= 2 else 0)
            for idx in range(pick_cnt):
                cells.nth(idx).click()
        else:
            exact = q.get("exact_cells")
            if exact:
                for idx in exact:
                    cells.nth(int(idx)).click()
            else:
                target_cnt = int(q["target"])
                for idx in range(target_cnt):
                    cells.nth(idx).click()
        if check:
            click_card_check(page, qid)
        return

    if qtype == "inline_choice":
        seg_choices = [s for s in q["segments"] if isinstance(s, dict) and "options" in s]
        groups = card.locator(".ic-group, .inline-choice-group, [data-ic-idx]")
        if groups.count() >= len(seg_choices):
            for gi, seg in enumerate(seg_choices):
                ans = seg["answer"]
                target = next((o for o in seg["options"] if o != ans), seg["options"][0]) if wrong else ans
                assert _click_button_matching_text(groups.nth(gi).locator("button"), target), (
                    f"inline_choice #{qid} group {gi}: option {target!r} not found"
                )
        else:
            # Fallback: select directly across inline choice buttons inside card
            all_btns = card.locator("button:not([onclick*='checkQ']):not([onclick*='Reset']):not([onclick*='speak'])")
            for seg in seg_choices:
                ans = seg["answer"]
                target = next((o for o in seg["options"] if o != ans), seg["options"][0]) if wrong else ans
                assert _click_button_matching_text(all_btns, target), (
                    f"inline_choice #{qid}: option {target!r} not found"
                )
        if check:
            click_card_check(page, qid)
        return

    if qtype == "word_bank":
        reset_btn = card.locator("button[onclick*='Reset'], button[onclick*='reset']")
        if reset_btn.count() > 0:
            reset_btn.first.click()
        if "items" in q and q["items"]:
            ans_seq = [it["answer"] for it in q["items"]]
        else:
            ans_seq = list(q.get("answers", []))
        bank = list(q.get("bank", []))
        if wrong:
            # Pick a wrong word for the first slot
            seq = []
            for a in ans_seq:
                alt = next((w for w in bank if w != a), a)
                seq.append(alt)
        else:
            seq = ans_seq
        bank_container = card.locator(".wb-bank, .word-bank, [id^='wbb-'], [data-wb-bank]").first
        blanks = card.locator(".wb-blank, .word-blank, [data-wb-slot]")
        for i, word in enumerate(seq):
            if blanks.count() > i:
                blanks.nth(i).click()
            chip_scope = bank_container if bank_container.count() > 0 else card
            chips = chip_scope.locator("button:not(.used):not([onclick*='checkQ']):not([onclick*='Reset'])")
            if chips.count() == 0:
                chips = chip_scope.locator("button:not([onclick*='checkQ']):not([onclick*='Reset'])")
            assert _click_button_matching_text(chips, word), (
                f"word_bank #{qid}: chip {word!r} not found"
            )
        if check:
            click_card_check(page, qid)
        return

    if qtype == "matching":
        reset_btn = card.locator("button[onclick*='Reset'], button[onclick*='reset']")
        if reset_btn.count() > 0:
            reset_btn.first.click()
        left_items = q["left"]
        right_items = q["right"]
        raw_ans = q["answers"]
        if isinstance(raw_ans, list):
            pair_map = {i: int(r) for i, r in enumerate(raw_ans)}
        else:
            pair_map = {int(k): int(v) for k, v in raw_ans.items()}

        left_btns = card.locator(".match-left button, .match-col-l button, [data-side='left'], [id^='ml-'], [id^='mleft-']")
        right_btns = card.locator(".match-right button, .match-col-r button, [data-side='right'], [id^='mr-'], [id^='mright-']")
        assert left_btns.count() >= len(left_items) and right_btns.count() >= len(right_items), (
            f"matching #{qid}: left/right buttons not found (L={left_btns.count()}, R={right_btns.count()})"
        )
        for li in range(len(left_items)):
            target_ri = pair_map[li]
            if wrong:
                target_ri = (target_ri + 1) % len(right_items)
            left_btns.nth(li).click()
            right_btns.nth(target_ri).click()
        if check:
            click_card_check(page, qid)
        return

    raise AssertionError(f"Unsupported question type {qtype!r} on #{qid}")


def is_card_ok(page: Page, qid: str) -> bool:
    cls = page.locator(f"#card-{qid}").get_attribute("class") or ""
    return "state-ok" in cls.split()


def is_sol_visible(page: Page, qid: str) -> bool:
    return page.locator(f"#sol-{qid}").is_visible()


def get_fb_info(page: Page, qid: str) -> Tuple[str, List[str]]:
    fb = page.locator(f"#fb-{qid}")
    text = fb.inner_text().strip()
    classes = (fb.get_attribute("class") or "").split()
    return text, classes


def parse_progress_fraction(page: Page) -> Tuple[int, int]:
    """Parse '#stat-progress' text like '⭐ 2 / 106 题' -> (2, 106)."""
    txt = page.locator("#stat-progress").inner_text()
    m = re.search(r"(\d+)\s*/\s*(\d+)", txt)
    assert m, f"Could not parse progress from #stat-progress: {txt!r}"
    return int(m.group(1)), int(m.group(2))


def click_page_pill(page: Page, page_num: int) -> None:
    """Click the page pill for `page_num` regardless of UI language or custom page title."""
    exact = page.locator(f'#page-pills .pg-pill[onclick="openPage({page_num})"]')
    if exact.count() > 0:
        exact.first.click()
        return
    contains = page.locator(f'#page-pills .pg-pill[onclick*="openPage({page_num})"]')
    assert contains.count() > 0, f"Page pill for openPage({page_num}) not found in #page-pills"
    contains.first.click()


def close_whiteboard_safely(page: Page) -> None:
    """Close whiteboard via .wb-toolbar button (z-index 70 > #wb-canvas z-index 60)."""
    close_btn = page.locator('.wb-toolbar button[onclick="toggleWhiteboard()"]')
    assert close_btn.count() == 1, "Whiteboard toolbar close button not found"
    close_btn.click()


def verify_teacher_fill_populated_page(page: Page, page_obj: Dict[str, Any]) -> None:
    """Verify fillCurrentPageAnswers() populated every question card on the active page.

    Compatible with both Engine v1 (populates inputs/selections & sets non-empty #fb-<qid>
    teacher banner without mutating solvedMap) and Engine v2 (which may also set .state-ok).
    """
    for sec in page_obj["sections"]:
        for q in sec["questions"]:
            qid = q["id"]
            card = page.locator(f"#card-{qid}")
            assert card.count() == 1, f"Card #card-{qid} missing on page {page_obj['page']}"
            fb_text, _ = get_fb_info(page, qid)
            assert len(fb_text) > 0 or is_card_ok(page, qid), (
                f"Teacher fill did not update #fb-{qid} or .state-ok for {qid} ({q['type']})"
            )
            qtype = q["type"]
            if qtype in ("number", "decimal", "text", "range_number"):
                val = page.locator(f"#inp-{qid}").input_value().strip()
                assert len(val) > 0, f"Teacher fill left #inp-{qid} empty"
            elif qtype == "choice":
                if "<" not in str(q.get("answer", "")):
                    sel = page.locator(f"#ch-{qid} .choice-btn.selected").count()
                    assert sel == 1, f"Teacher fill did not select an option for choice #{qid}"
            elif qtype == "fraction":
                n_val = page.locator(f"#inp-{qid}-n").input_value().strip()
                d_val = page.locator(f"#inp-{qid}-d").input_value().strip()
                assert n_val and d_val, f"Teacher fill left fraction #{qid} numerator/denominator empty"
            elif qtype == "divrem":
                q_val = page.locator(f"#inp-{qid}-q").input_value().strip()
                assert len(q_val) > 0, f"Teacher fill left divrem #{qid} quotient empty"
            elif qtype == "order":
                placed = page.locator(f"#os-{qid} .order-placed").count()
                assert placed == len(q["answer"]), (
                    f"Teacher fill placed {placed}/{len(q['answer'])} order chips for #{qid}"
                )
            elif qtype == "classify":
                placed = page.locator(f"#card-{qid} .classify-items .order-placed").count()
                assert placed == len(q["items"]), (
                    f"Teacher fill placed {placed}/{len(q['items'])} classify chips for #{qid}"
                )
            elif qtype == "equation_unknown":
                sel = page.locator(f"#eqch-{qid} .choice-btn.selected").count()
                v_val = page.locator(f"#inp-{qid}-val").input_value().strip()
                assert sel == 1 and len(v_val) > 0, f"Teacher fill incomplete for equation_unknown #{qid}"
            elif qtype == "choice_and_proof":
                sel = page.locator(f"#cpch-{qid} .choice-btn.selected").count()
                assert sel == 1, f"Teacher fill did not select choice for choice_and_proof #{qid}"
            elif qtype in ("multi_number", "place_analysis", "value_analysis", "range_set", "custom_digits_order"):
                inputs = card.locator("input")
                assert inputs.count() > 0
                for idx in range(inputs.count()):
                    assert inputs.nth(idx).input_value().strip() != "", (
                        f"Teacher fill left input #{idx} empty on {qtype} #{qid}"
                    )
            elif qtype == "sequence":
                blanks = [n for n in q["nodes"] if n.get("blank")]
                for idx in range(len(blanks)):
                    assert page.locator(f"#inp-{qid}-{idx}").input_value().strip() != "", (
                        f"Teacher fill left sequence blank #{idx} empty on #{qid}"
                    )
            elif qtype == "rounding_table":
                inputs = card.locator("table input")
                for idx in range(inputs.count()):
                    assert inputs.nth(idx).input_value().strip() != "", (
                        f"Teacher fill left rounding_table cell #{idx} empty on #{qid}"
                    )
            elif qtype in ("multi_text", "data_table"):
                inputs = card.locator("input")
                for idx in range(inputs.count()):
                    assert inputs.nth(idx).input_value().strip() != "", (
                        f"Teacher fill left {qtype} input #{idx} empty on #{qid}"
                    )
            elif qtype == "guided_writing":
                fld = card.locator("textarea, input[type='text'], input:not([type])").first
                assert fld.count() > 0 and fld.input_value().strip() != "", (
                    f"Teacher fill left guided_writing #{qid} empty"
                )
