# -*- coding: utf-8 -*-
"""Workbook registry for Standard 2 Bahasa Melayu (S2 BM) interactive workbooks."""


def _bm(module, slug, jumps):
    return {
        "module": module,
        "meta_attr": "META",
        "pages_attr": "PAGES",
        "verify_attr": "verify",
        "grade_dir": "s2",
        "subject": "BM",
        "slug": slug,
        "featured": False,
        "quick_jumps": [{"label": "Makmal Konsep", "hash": "#lab"}]
        + [{"label": label, "hash": f"#page={n}"} for n, label in jumps],
    }


WORKBOOKS = [
    # --- Volume 1 (V1) ---
    _bm("data_s2_bm_v1_u1", "s2-bm-v1-u1-keluarga-guan-hong",
        [(1, "ms 1 · Rutin harian"), (2, "ms 2 · Aktiviti keluarga"), (3, "ms 3 · Kata Nama Am")]),
]
