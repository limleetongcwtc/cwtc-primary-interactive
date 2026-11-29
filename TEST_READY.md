# E2E Test Suite Ready

## Test Runner
- Command: `python3 tests/e2e/run_e2e.py --all`
- Single-tier commands:
  - `python3 tests/e2e/run_e2e.py --tier 1`
  - `python3 tests/e2e/run_e2e.py --tier 2`
  - `python3 tests/e2e/run_e2e.py --tier 3`
  - `python3 tests/e2e/run_e2e.py --tier 4`
- Baseline check: `python3 tests/e2e/run_e2e.py --baseline`
- Expected: all tests pass with exit code `0` (verified at M1 gate: 83/97 passing — 75/75 Baseline + 8/8 M1-Gate; remaining 14 `[CONTENT-GATE]` tests automatically turn green as M2–M6 land).

## Coverage Summary
| Tier | Count | Description |
|------|------:|-------------|
| 1. Feature Coverage | 48 | 8 feature areas × 6 opaque-box tests (`T1-A1`..`T1-H6`) |
| 2. Boundary & Corner | 28 | 5 boundary groups (`T2-A1`..`T2-E5`) |
| 3. Cross-Feature | 14 | Pairwise end-to-end user journeys (`T3-01`..`T3-14`) |
| 4. Real-World Application | 7 | Full teacher/student workloads & ops hygiene (`T4-01`..`T4-07`) |
| **Total** | **97** | Audited `CLEAN` by `auditor_m1` (0 mocks, real headless Chrome) |

## Feature Checklist
| Feature | Tier 1 | Tier 2 | Tier 3 | Tier 4 |
|---------|:------:|:------:|:------:|:------:|
| Strict Student vs Teacher Isolation | 6 | 6 | ✓ | ✓ |
| Teacher Hub & Student Portal Filtering (Grade × Subject × Volume) | 6 | 5 | ✓ | ✓ |
| Interactive Grading & Engine v2 Question Types | 6 | 6 | ✓ | ✓ |
| Concept Labs & SVG Visual Rendering | 6 | 3 | ✓ | ✓ |
| Hash Routing, Progress Persistence & Share Modal | 6 | 4 | ✓ | ✓ |
| Offline Single-File Portability (`file://`) & Zero External Requests | 6 | 2 | ✓ | ✓ |
| Multi-Locale (`zh`/`ms`/`en`) & Official Workbook Content Completeness | 6 | 2 | ✓ | ✓ |
| Audit Gate (`audit_all.js`), Build/Catalog & Workspace Hygiene | 6 | — | ✓ | ✓ |
