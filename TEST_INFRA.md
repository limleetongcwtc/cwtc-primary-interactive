# E2E Test Infrastructure Architecture (`TEST_INFRA.md`)

**Owner:** E2E Testing Track (`sub_orch_e2e`)  
**Project Root:** `/home/antigravity/cwtc-primary-interactive`  
**Contract Reference:** `PROJECT.md § Interface Contract #5` & `ORIGINAL_REQUEST.md`  
**Methodology:** Opaque-Box Requirement-Driven 4-Tier Verification (Category-Partition + Boundary Value Analysis + Pairwise Combinations + Real-World Application Scenarios)

---

## 1. Runtime Environment & Technology Stack

Verified pre-installed in the workspace (zero `pip`/`npm` installs, zero `node_modules` pollution):

| Component | Exact Path / Version | Role |
|---|---|---|
| Python 3 | `Python 3.12.16` (`/opt/pyenv/shims/python3`) | Test runner, local HTTP server, structural assertions |
| Playwright (Python) | `playwright 1.65.2` (`playwright.sync_api`) | Real headless browser automation & network route interception |
| Real Browser | `/usr/bin/google-chrome` (`Google Chrome 158.x`) | Primary execution engine (`--browser chrome`, fallback `chromium`) |
| Node.js | `v22.23.5` | Subprocess execution of `node scripts/audit_all.js` in Tier 4 |

---

## 2. Directory & File Layout (`tests/e2e/`)

Strictly **6 Python files** (zero `.html` files inside `tests/e2e/` to keep `audit_all.js` and Drive sync clean; leaves room for `tier5_adversarial.py` in M7):

```
tests/e2e/
├── run_e2e.py           # Unified CLI runner (--all, --tier 1|2|3|4, --baseline, --filter, --browser, --json-report)
├── harness.py           # Ephemeral ThreadingHTTPServer (127.0.0.1:0, 204 /favicon.ico), Playwright launcher,
│                        # isolated BrowserContext factory, route blocker, dynamic catalog/HTML discovery,
│                        # universal opaque-box v1+v2 DOM question driver, @test_case registry
├── tier1_features.py    # Tier 1: Feature Coverage — 48 tests (8 feature areas × 6 tests: T1-A1..T1-H6)
├── tier2_boundaries.py  # Tier 2: Boundary & Corner Cases — 28 tests (5 groups: T2-A1..T2-E5)
├── tier3_pairwise.py    # Tier 3: Cross-Feature Pairwise Journeys — 14 tests (T3-01..T3-14)
└── tier4_scenarios.py   # Tier 4: Real-World User Workloads & Ops Hygiene — 7 tests (T4-01..T4-07)
```

Total opaque-box E2E tests across Tiers 1–4: **97 distinct tests**.

---

## 3. Core Harness Design (`tests/e2e/harness.py`)

1. **Local Ephemeral HTTP Server (`ThreadingHTTPServer(("127.0.0.1", 0))`):**
   - Serves `/home/antigravity/cwtc-primary-interactive` on an OS-assigned ephemeral port (`http://127.0.0.1:<port>/`), torn down cleanly in `finally`.
   - Responds `204 No Content` to `/favicon.ico` so Chrome's implicit favicon fetch never triggers false-positive `console.error`s while genuine missing assets (404s) remain fatal.
2. **Real Browser + Isolated Contexts:**
   - Launches `/usr/bin/google-chrome` in headless mode once per invocation for speed; creates a fresh `browser.new_context()` per test (clean `localStorage`, zero cross-test state bleed).
   - Attaches automatic `pageerror`, `console` (`error`), and optional external-network-request collectors to every page.
   - Also supports direct `file:///home/antigravity/cwtc-primary-interactive/...` protocol verification for offline single-file portability.
3. **Opaque-Box Dynamic Discovery (Zero Hardcoded Lesson Lists, Zero Compiler Coupling):**
   - Discovers live artifacts dynamically by parsing `assets/student-catalog.js`, `assets/curriculum-data.js`, and scanning `lessons/s*/*.html` + `lessons/teacher/s*/*-teacher.html`.
   - Reads embedded `const DATA = {...};` from compiled HTML purely as a read-only test oracle (to know which question types, QIDs, pages, and expected answers exist so Playwright can drive real user clicks/typing and verify DOM grading — never calling private internal JS/Python functions directly).
   - Automatically scales from the baseline 14 compiled HTMLs (7 twins) to 110+ compiled HTMLs as M2–M6 land with zero test changes.
4. **Live-Verified DOM Quirks Handled Cleanly:**
   - **Legacy Standalone Exceptions:** Explicitly recognizes the two pre-existing standalone legacy lessons (`lessons/s2/s2-mm-c7-space-geometry.html` — Student-only, no `const DATA`, external CDN Three.js demo; and `lessons/s4/s4-bc-v1-t1-p5-xing-si-zi.html` + Teacher twin — offline-ready, no `const DATA`, Teacher starts with `teacher-mode` OFF). Zero new lessons are ever exempted.
   - **Whiteboard Overlay Z-Index:** `#wb-canvas` (`z-index: 60`) sits above `.topbar` (`z-index: 40`); closing the whiteboard uses `.wb-toolbar button[onclick="toggleWhiteboard()"]` (`z-index: 70`).
   - **Hash Routing (`bootFromHash()`):** Runs on initial page load (no `hashchange` listener); hash-navigation tests use full page loads (`about:blank` → `goto(url + hash)`) or UI nav clicks.
   - **Teacher `fillCurrentPageAnswers()`:** Populates all inputs/selections and renders teacher feedback in `#fb-<qid>` without incrementing Student/Teacher `solvedMap` until checked (and `resetCurrentPage()` clears the active page while preserving other pages' progress).
   - **Static Student Isolation Scan:** Strips `<style>...</style>` before scanning `<body>` + `<script>` for forbidden Teacher tokens (since unused `.btn-teacher` CSS may exist in stylesheet), paired with strict live DOM `count === 0` and `#teacher=1` bypass checks.
   - **Localization & M1 Resilient Locators:** Never hardcodes Chinese-only labels or unconfirmed M1 filter container IDs; locates portal Subject/Volume pills structurally inside `section[aria-labelledby="live-heading"]` by semantic token (`ALL`, `MM`, `SC`, `BC`, `BM`, `ENG`, `V1`–`V4`).

---

## 4. 4-Tier Coverage Summary & Progressive Testability

| Tier | File | Tests | Baseline-Ready | M1-Gate | Content-Gate (M2–M6) |
|---|---|---:|---:|---:|---:|
| **Tier 1 — Feature Coverage** | `tier1_features.py` | 48 | 41 | 3 | 4 |
| **Tier 2 — Boundary & Corner Cases** | `tier2_boundaries.py` | 28 | 19 | 3 | 6 |
| **Tier 3 — Cross-Feature Pairwise** | `tier3_pairwise.py` | 14 | 11 | 1 | 2 |
| **Tier 4 — Real-World Scenarios & Ops** | `tier4_scenarios.py` | 7 | 4 | 1 | 2 |
| **Total** | **6 files in `tests/e2e/`** | **97** | **75** | **8** | **14** |

### Progressive Testability Rules
- **Strict Default Modes (`--all`, `--tier 1`, `--tier 2`, `--tier 3`, `--tier 4`):** Run 100% of selected tests. Exit `0` **ONLY** when every selected test passes; exit `1` on ANY failure.
- **Clean Diagnostic Gates (Zero Harness Crashes):** Tests gated on M1 (`[M1-GATE ...]`) or M2–M6 (`[CONTENT-GATE ...]`) never throw `KeyError`/`TypeError`/`TimeoutError`; they emit a clean, actionable `AssertionError` until the corresponding milestone merges, then automatically turn **GREEN** with zero test modifications.
- **Baseline Self-Check (`--baseline`):** Runs only the 75 baseline-ready tests (`requires=[]`) and prints the exact deferred M1/Content gate counts; exits `0` only if 100% of baseline tests pass.

---

## 5. CLI Interface (`tests/e2e/run_e2e.py`)

```bash
# Run all Tiers 1–4 strictly (final M7 acceptance gate)
python3 tests/e2e/run_e2e.py --all

# Run a single tier strictly
python3 tests/e2e/run_e2e.py --tier 1
python3 tests/e2e/run_e2e.py --tier 2
python3 tests/e2e/run_e2e.py --tier 3
python3 tests/e2e/run_e2e.py --tier 4

# Run baseline-ready tests only (for parallel track harness verification)
python3 tests/e2e/run_e2e.py --baseline

# Optional filtering & machine-readable report (written outside repo or explicit path)
python3 tests/e2e/run_e2e.py --all --filter T1-A
python3 tests/e2e/run_e2e.py --all --browser chrome --json-report /tmp/e2e_report.json
```
