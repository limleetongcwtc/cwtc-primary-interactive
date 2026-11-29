#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unified opaque-box E2E test runner for CWTC Primary Interactive Workbooks.

Usage:
    python3 tests/e2e/run_e2e.py --all
    python3 tests/e2e/run_e2e.py --tier 1
    python3 tests/e2e/run_e2e.py --tier 2
    python3 tests/e2e/run_e2e.py --tier 3
    python3 tests/e2e/run_e2e.py --tier 4
    python3 tests/e2e/run_e2e.py --baseline
    python3 tests/e2e/run_e2e.py --all --filter T1-A
    python3 tests/e2e/run_e2e.py --all --browser chrome --json-report /tmp/e2e_report.json
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import traceback
from pathlib import Path
from typing import Any, Dict, List

# Ensure tests/e2e is on sys.path (never imports anything from scripts/)
E2E_DIR = Path(__file__).resolve().parent
if str(E2E_DIR) not in sys.path:
    sys.path.insert(0, str(E2E_DIR))

from harness import E2EEnv, TestSpec, get_registered_tests  # noqa: E402

# Register all 4 tiers in deterministic order
import tier1_features  # noqa: E402, F401
import tier2_boundaries  # noqa: E402, F401
import tier3_pairwise  # noqa: E402, F401
import tier4_scenarios  # noqa: E402, F401


def _gate_label(gate: str | None) -> str:
    if gate == "M1":
        return "M1-GATE"
    if gate == "CONTENT":
        return "CONTENT-GATE"
    return "BASELINE"


def parse_args(argv: List[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="CWTC Primary Interactive Workbooks — Opaque-Box E2E Test Suite (Tiers 1-4)",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--all", action="store_true", help="Run all Tiers 1-4 tests strictly (97 tests)")
    mode.add_argument("--tier", type=int, choices=[1, 2, 3, 4], help="Run all tests in a single tier strictly")
    mode.add_argument("--baseline", action="store_true", help="Run only baseline-ready tests (requires=[])")

    parser.add_argument("--filter", type=str, default="", help="Case-insensitive substring filter on test ID or name")
    parser.add_argument(
        "--browser",
        type=str,
        choices=["chrome", "chromium"],
        default="chrome",
        help="Browser engine to launch (default: chrome -> /usr/bin/google-chrome, fallback chromium)",
    )
    parser.add_argument("--json-report", type=str, default="", help="Optional path to write JSON results report")
    parser.add_argument("--verbose-trace", action="store_true", help="Print full tracebacks for non-AssertionError errors")
    return parser.parse_args(argv)


def main(argv: List[str]) -> int:
    args = parse_args(argv)
    all_tests: List[TestSpec] = get_registered_tests()

    # Validate unique test IDs
    ids = [t.test_id for t in all_tests]
    if len(ids) != len(set(ids)):
        dups = sorted({x for x in ids if ids.count(x) > 1})
        print(f"[FATAL] Duplicate test IDs registered: {dups}", file=sys.stderr)
        return 2

    # Select tests according to CLI mode
    deferred_m1 = 0
    deferred_content = 0

    if args.tier is not None:
        selected = [t for t in all_tests if t.tier == args.tier]
        mode_desc = f"TIER {args.tier}"
    elif args.baseline:
        selected = [t for t in all_tests if t.gate is None]
        deferred_m1 = sum(1 for t in all_tests if t.gate == "M1")
        deferred_content = sum(1 for t in all_tests if t.gate == "CONTENT")
        mode_desc = "BASELINE"
    else:
        selected = list(all_tests)
        mode_desc = "ALL (Tiers 1-4)"

    if args.filter:
        flt = args.filter.lower()
        selected = [
            t for t in selected
            if flt in t.test_id.lower() or flt in t.name.lower()
        ]
        mode_desc += f" [filter={args.filter!r}]"

    if not selected:
        print(f"[FAIL] No tests matched selection ({mode_desc}).", file=sys.stderr)
        return 1

    print("=" * 78)
    print(f"CWTC Primary Interactive Workbooks — Opaque-Box E2E Suite | Mode: {mode_desc}")
    print(f"Registered total: {len(all_tests)} | Selected: {len(selected)} | Browser: {args.browser}")
    if args.baseline:
        print(f"Deferred gates (not run in --baseline): {deferred_m1} M1-GATE, {deferred_content} CONTENT-GATE")
    print("=" * 78)

    results: List[Dict[str, Any]] = []
    passed = 0
    failed = 0
    errored = 0
    suite_t0 = time.monotonic()

    env = E2EEnv(browser_kind=args.browser)
    try:
        env.start()
        for spec in selected:
            t0 = time.monotonic()
            status = "PASS"
            message = ""
            tb_str = ""
            for attempt in range(2):
                try:
                    spec.fn(env)
                    status = "PASS"
                    passed += 1
                    break
                except AssertionError as exc:
                    status = "FAIL"
                    message = str(exc).strip() or "Assertion failed"
                    failed += 1
                    break
                except Exception as exc:  # noqa: BLE001
                    err_txt = str(exc)
                    is_renderer_crash = (
                        type(exc).__name__ == "TargetClosedError"
                        or "Page crashed" in err_txt
                        or "page crashed" in err_txt
                    )
                    if is_renderer_crash and attempt == 0:
                        env.restart_browser()
                        continue
                    status = "ERROR"
                    message = f"{type(exc).__name__}: {exc}"
                    tb_str = traceback.format_exc()
                    errored += 1
                    break

            elapsed = time.monotonic() - t0
            gate_lbl = _gate_label(spec.gate)
            tag = "PASS" if status == "PASS" else ("FAIL" if status == "FAIL" else "ERR ")
            print(f"[{tag}] {spec.test_id:<6} (T{spec.tier} {gate_lbl:<12}) {elapsed:5.2f}s | {spec.name}")
            if status != "PASS":
                first_line = message.splitlines()[0] if message else ""
                print(f"       -> {first_line}")
                if status == "ERROR" and (args.verbose_trace or True):
                    # Always show concise last frame for unexpected harness/runtime errors
                    tb_lines = [ln for ln in tb_str.splitlines() if ln.strip()]
                    if len(tb_lines) >= 2:
                        print(f"       -> {tb_lines[-2]}")

            results.append(
                {
                    "id": spec.test_id,
                    "tier": spec.tier,
                    "gate": gate_lbl,
                    "name": spec.name,
                    "status": status,
                    "duration_s": round(elapsed, 3),
                    "message": message,
                }
            )
    finally:
        env.stop()

    total_elapsed = time.monotonic() - suite_t0

    # Summary breakdown by gate
    by_gate: Dict[str, Dict[str, int]] = {}
    for r in results:
        g = r["gate"]
        by_gate.setdefault(g, {"pass": 0, "fail": 0, "error": 0})
        if r["status"] == "PASS":
            by_gate[g]["pass"] += 1
        elif r["status"] == "FAIL":
            by_gate[g]["fail"] += 1
        else:
            by_gate[g]["error"] += 1

    print("-" * 78)
    print(
        f"SUMMARY ({mode_desc}): {passed}/{len(selected)} PASSED | "
        f"{failed} FAILED | {errored} ERRORS | {total_elapsed:.2f}s"
    )
    for g in ("BASELINE", "M1-GATE", "CONTENT-GATE"):
        if g in by_gate:
            c = by_gate[g]
            print(f"  {g:<13}: {c['pass']} pass, {c['fail']} fail, {c['error']} error")
    if args.baseline:
        print(f"  DEFERRED     : {deferred_m1} M1-GATE, {deferred_content} CONTENT-GATE")
    print("=" * 78)

    if args.json_report:
        report_path = Path(args.json_report)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "mode": mode_desc,
            "browser": args.browser,
            "registered_total": len(all_tests),
            "selected": len(selected),
            "passed": passed,
            "failed": failed,
            "errored": errored,
            "deferred_m1": deferred_m1,
            "deferred_content": deferred_content,
            "duration_s": round(total_elapsed, 3),
            "by_gate": by_gate,
            "results": results,
        }
        report_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"JSON report written to: {report_path}")

    return 0 if (failed == 0 and errored == 0 and len(selected) > 0) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
