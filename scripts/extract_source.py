#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Source Extraction Toolkit for CWTC Primary Interactive Workbooks (.pptx & legacy .ppt).

Usage:
  python3 scripts/extract_source.py pptx <input.pptx> --out <temp_dir>
  python3 scripts/extract_source.py ppt  <input.ppt>  --out <temp_dir>
"""

import argparse
import io
import json
import os
import posixpath
import shutil
import struct
import sys
import xml.etree.ElementTree as ET
import zipfile
import zlib
from pathlib import Path

NS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}

PRESET_COLORS = {
    "black": "000000", "white": "FFFFFF", "gray": "808080", "grey": "808080",
    "dkgray": "A9A9A9", "ltgray": "D3D3D3", "silver": "C0C0C0",
    "red": "FF0000", "darkred": "8B0000", "crimson": "DC143C", "firebrick": "B22222",
    "blue": "0000FF", "darkblue": "00008B", "navy": "000080", "royalblue": "4169E1",
    "dodgerblue": "1E90FF", "deepskyblue": "00BFFF", "skyblue": "87CEEB",
    "green": "008000", "darkgreen": "006400", "lime": "00FF00", "forestgreen": "228B22",
    "yellow": "FFFF00", "gold": "FFD700", "orange": "FFA500", "darkorange": "FF8C00",
    "purple": "800080", "violet": "EE82EE", "magenta": "FF00FF", "fuchsia": "FF00FF",
    "pink": "FFC0CB", "hotpink": "FF69B4", "cyan": "00FFFF", "aqua": "00FFFF",
    "teal": "008080", "brown": "A52A2A", "maroon": "800000", "indigo": "4B0082",
}

# MS-ODRAW BLIP metadata: recType -> (ext, is_metafile, two_uid_instances)
BLIP_TYPES = {
    0xF01E: (".png", False, {0x6E1}),
    0xF01D: (".jpg", False, {0x46B, 0x6E3}),
    0xF01F: (".dib", False, {0x7A9}),
    0xF029: (".tif", False, {0x6E5}),
    0xF01A: (".emf", True, {0x3D5}),
    0xF01B: (".wmf", True, {0x217}),
    0xF01C: (".pict", True, {0x543}),
}

# PPT record types
RT_DOCUMENT = 1000
RT_SLIDE = 1006
RT_SLIDE_PERSIST_ATOM = 1011
RT_DRAWING_GROUP = 1035
RT_DRAWING = 1036
RT_TEXT_CHARS_ATOM = 4000
RT_TEXT_BYTES_ATOM = 4008
RT_SLIDE_LIST_WITH_TEXT = 4080
RT_USER_EDIT_ATOM = 4085
RT_CURRENT_USER_ATOM = 4086
RT_PERSIST_DIRECTORY_ATOM = 6002

# OfficeArt record types
OA_DGG_CONTAINER = 0xF000
OA_BSTORE_CONTAINER = 0xF001
OA_DG_CONTAINER = 0xF002
OA_SPGR_CONTAINER = 0xF003
OA_SP_CONTAINER = 0xF004
OA_FBSE = 0xF007
OA_FOPT = 0xF00B
OA_CLIENT_TEXTBOX = 0xF00D
OA_TERTIARY_FOPT = 0xF122
OA_SECONDARY_FOPT = 0xF121


def ensure_ppt_deps() -> None:
    """Auto-reexec via uv with olefile & pillow when extracting legacy .ppt files."""
    try:
        import olefile  # noqa: F401
        from PIL import Image  # noqa: F401
        return
    except ImportError:
        pass
    if os.environ.get("EXTRACT_SOURCE_UV_REEXEC") == "1":
        print(
            "ERROR: olefile/Pillow still unavailable after uv re-exec.",
            file=sys.stderr,
        )
        sys.exit(2)
    uv = shutil.which("uv")
    if not uv:
        print(
            "ERROR: 'olefile' and 'pillow' are required for .ppt extraction. "
            "Install them or run via: uv run --with olefile --with pillow python3 scripts/extract_source.py ppt ...",
            file=sys.stderr,
        )
        sys.exit(2)
    env = os.environ.copy()
    env["EXTRACT_SOURCE_UV_REEXEC"] = "1"
    os.execvpe(
        uv,
        [uv, "run", "--quiet", "--with", "olefile", "--with", "pillow", "python3", *sys.argv],
        env,
    )


def _is_chromatic(hex_rrggbb: str) -> bool:
    """Return True if hex color has chroma > 20 (i.e., not black, white, or gray)."""
    h = hex_rrggbb.lstrip("#").upper()
    if len(h) != 6:
        return False
    try:
        r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    except ValueError:
        return False
    return (max(r, g, b) - min(r, g, b)) > 20


def _norm_hex(val: str) -> str:
    h = val.strip().lstrip("#").upper()
    return f"#{h}" if len(h) == 6 else ""


def _parse_rels(zf: zipfile.ZipFile, rels_path: str) -> dict:
    """Return {rId: (target, target_mode)} from an OOXML .rels file."""
    out = {}
    if rels_path not in zf.namelist():
        return out
    try:
        root = ET.fromstring(zf.read(rels_path))
    except ET.ParseError:
        return out
    for rel in root.iter(f"{{{NS['rel']}}}Relationship"):
        rid = rel.attrib.get("Id")
        tgt = rel.attrib.get("Target", "")
        mode = rel.attrib.get("TargetMode", "")
        if rid:
            out[rid] = (tgt, mode)
    return out


def _resolve_zip_target(base_part: str, target: str) -> str:
    if target.startswith("/"):
        return target.lstrip("/")
    return posixpath.normpath(posixpath.join(posixpath.dirname(base_part), target))


def _parse_theme_colors(zf: zipfile.ZipFile) -> dict:
    """Parse ppt/theme/theme1.xml <a:clrScheme> into lowercase schemeName -> RRGGBB."""
    theme_map = {
        "dk1": "000000", "lt1": "FFFFFF", "dk2": "1F497D", "lt2": "EEECE1",
        "accent1": "4F81BD", "accent2": "C0504D", "accent3": "9BBB59",
        "accent4": "8064A2", "accent5": "4BACC6", "accent6": "F79646",
        "hlink": "0000FF", "folhlink": "800080",
    }
    candidates = [n for n in zf.namelist() if n.startswith("ppt/theme/theme") and n.endswith(".xml")]
    candidates.sort()
    if candidates:
        try:
            root = ET.fromstring(zf.read(candidates[0]))
            scheme = root.find(f".//{{{NS['a']}}}clrScheme")
            if scheme is not None:
                for child in scheme:
                    tag = child.tag.split("}")[-1].lower()
                    srgb = child.find(f"{{{NS['a']}}}srgbClr")
                    sysc = child.find(f"{{{NS['a']}}}sysClr")
                    if srgb is not None and srgb.attrib.get("val"):
                        theme_map[tag] = srgb.attrib["val"].upper()
                    elif sysc is not None and sysc.attrib.get("lastClr"):
                        theme_map[tag] = sysc.attrib["lastClr"].upper()
        except ET.ParseError:
            pass
    theme_map["tx1"] = theme_map.get("dk1", "000000")
    theme_map["bg1"] = theme_map.get("lt1", "FFFFFF")
    theme_map["tx2"] = theme_map.get("dk2", "1F497D")
    theme_map["bg2"] = theme_map.get("lt2", "EEECE1")
    return theme_map


def _extract_solid_fill_hex(parent_elem, theme_map: dict):
    """Extract #RRGGBB from <a:solidFill> child of parent_elem, or None."""
    if parent_elem is None:
        return None
    sf = parent_elem.find(f"{{{NS['a']}}}solidFill")
    if sf is None:
        return None
    srgb = sf.find(f"{{{NS['a']}}}srgbClr")
    if srgb is not None and srgb.attrib.get("val"):
        return _norm_hex(srgb.attrib["val"])
    sch = sf.find(f"{{{NS['a']}}}schemeClr")
    if sch is not None and sch.attrib.get("val"):
        key = sch.attrib["val"].strip().lower()
        if key in theme_map:
            return _norm_hex(theme_map[key])
    prst = sf.find(f"{{{NS['a']}}}prstClr")
    if prst is not None and prst.attrib.get("val"):
        key = prst.attrib["val"].strip().lower()
        if key in PRESET_COLORS:
            return _norm_hex(PRESET_COLORS[key])
    return None


def _extract_txbody_info(txbody, shape_name: str, theme_map: dict, pos=None):
    """Extract text, resolved colors, and colored-overlay status from a <p:txBody> or <a:txBody>."""
    para_texts = []
    all_resolved_colors = []
    chromatic_colors = []

    def record_color(hx):
        if not hx:
            return
        if hx not in all_resolved_colors:
            all_resolved_colors.append(hx)
        if _is_chromatic(hx) and hx not in chromatic_colors:
            chromatic_colors.append(hx)

    # Check lstStyle default colors if present
    lst = txbody.find(f"{{{NS['a']}}}lstStyle")
    if lst is not None:
        for def_rpr in lst.iter(f"{{{NS['a']}}}defRPr"):
            record_color(_extract_solid_fill_hex(def_rpr, theme_map))

    for p in txbody.findall(f"{{{NS['a']}}}p"):
        ppr = p.find(f"{{{NS['a']}}}pPr")
        p_def_col = _extract_solid_fill_hex(ppr.find(f"{{{NS['a']}}}defRPr") if ppr is not None else None, theme_map)
        record_color(p_def_col)

        end_rpr = p.find(f"{{{NS['a']}}}endParaRPr")
        record_color(_extract_solid_fill_hex(end_rpr, theme_map))

        chunks = []
        for child in p:
            local = child.tag.split("}")[-1]
            if local in ("r", "fld"):
                rpr = child.find(f"{{{NS['a']}}}rPr")
                r_col = _extract_solid_fill_hex(rpr, theme_map) or p_def_col
                record_color(r_col)
                t_el = child.find(f"{{{NS['a']}}}t")
                if t_el is not None and t_el.text is not None:
                    chunks.append(t_el.text)
            elif local == "br":
                chunks.append("\n")
        para_texts.append("".join(chunks))

    full_text = "\n".join(para_texts).strip()
    if not full_text:
        return None

    is_overlay = len(chromatic_colors) > 0
    primary_color = chromatic_colors[0] if is_overlay else (all_resolved_colors[0] if all_resolved_colors else None)
    entry = {
        "text": full_text,
        "shape_name": shape_name,
        "color_hex": primary_color,
        "all_colors": chromatic_colors if is_overlay else all_resolved_colors,
        "is_colored_overlay": is_overlay,
    }
    if pos is not None:
        entry["pos"] = pos
    return entry


def _extract_headers_from_texts(texts: list) -> list:
    """Heuristically gather clean non-overlay header/title strings."""
    headers = []
    for item in texts:
        if item.get("is_colored_overlay"):
            continue
        txt = item["text"].strip()
        if not txt:
            continue
        first_line = txt.splitlines()[0].strip()
        if first_line and len(first_line) <= 80 and first_line not in headers:
            headers.append(first_line)
        if len(headers) >= 4:
            break
    return headers


def extract_pptx(input_path: Path, out_dir: Path) -> dict:
    """Extract slides, raw & <a:srcRect>-cropped images, texts, and colored overlays from .pptx."""
    from PIL import Image

    raw_dir = out_dir / "raw"
    crop_dir = out_dir / "cropped"
    raw_dir.mkdir(parents=True, exist_ok=True)
    crop_dir.mkdir(parents=True, exist_ok=True)

    extracted_raw = {}  # zip_media_path -> (rel_raw_path, raw_size_or_None)
    cropped_count = 0
    slides_out = []

    with zipfile.ZipFile(input_path, "r") as zf:
        theme_map = _parse_theme_colors(zf)
        pres_rels = _parse_rels(zf, "ppt/_rels/presentation.xml.rels")

        slide_paths = []
        if "ppt/presentation.xml" in zf.namelist():
            pres_root = ET.fromstring(zf.read("ppt/presentation.xml"))
            for sld_id in pres_root.findall(f".//{{{NS['p']}}}sldIdLst/{{{NS['p']}}}sldId"):
                rid = sld_id.attrib.get(f"{{{NS['r']}}}id")
                if rid and rid in pres_rels:
                    tgt, mode = pres_rels[rid]
                    if mode != "External":
                        resolved = _resolve_zip_target("ppt/presentation.xml", tgt)
                        if resolved in zf.namelist():
                            slide_paths.append(resolved)

        if not slide_paths:
            # Fallback only if presentation.xml lacks sldIdLst
            candidates = [
                n for n in zf.namelist()
                if n.startswith("ppt/slides/slide") and n.endswith(".xml")
            ]
            def _slide_sort_key(p):
                stem = Path(p).stem.replace("slide", "")
                return int(stem) if stem.isdigit() else 999999
            slide_paths = sorted(candidates, key=_slide_sort_key)

        for slide_idx, slide_path in enumerate(slide_paths, start=1):
            slide_root = ET.fromstring(zf.read(slide_path))
            rels_path = posixpath.join(
                posixpath.dirname(slide_path), "_rels", posixpath.basename(slide_path) + ".rels"
            )
            slide_rels = _parse_rels(zf, rels_path)

            # 1. Extract text boxes & colored overlays (including inside groups & tables)
            texts = []
            colored_overlays = []

            for sp in slide_root.iter(f"{{{NS['p']}}}sp"):
                txbody = sp.find(f"{{{NS['p']}}}txBody")
                if txbody is None:
                    continue
                cnv = sp.find(f"{{{NS['p']}}}nvSpPr/{{{NS['p']}}}cNvPr")
                sname = cnv.attrib.get("name", "") if cnv is not None else ""
                off = sp.find(f"{{{NS['p']}}}spPr/{{{NS['a']}}}xfrm/{{{NS['a']}}}off")
                pos = None
                if off is not None:
                    try:
                        pos = [int(off.attrib.get("x", 0)), int(off.attrib.get("y", 0))]
                    except ValueError:
                        pos = None
                info = _extract_txbody_info(txbody, sname, theme_map, pos=pos)
                if info:
                    texts.append(info)
                    if info["is_colored_overlay"]:
                        colored_overlays.append({
                            "text": info["text"],
                            "color_hex": info["color_hex"],
                            "all_colors": info["all_colors"],
                            "shape_name": info["shape_name"],
                        })

            # Also inspect table cells if present
            for tc_idx, tc in enumerate(slide_root.iter(f"{{{NS['a']}}}tc"), start=1):
                txbody = tc.find(f"{{{NS['a']}}}txBody")
                if txbody is None:
                    continue
                info = _extract_txbody_info(txbody, f"table_cell_{tc_idx}", theme_map)
                if info:
                    texts.append(info)
                    if info["is_colored_overlay"]:
                        colored_overlays.append({
                            "text": info["text"],
                            "color_hex": info["color_hex"],
                            "all_colors": info["all_colors"],
                            "shape_name": info["shape_name"],
                        })

            # 2. Extract pictures recursively (including inside <p:grpSp>)
            images = []
            pic_idx = 0
            for pic in slide_root.iter(f"{{{NS['p']}}}pic"):
                blip_fill = pic.find(f"{{{NS['p']}}}blipFill")
                if blip_fill is None:
                    continue
                blip = blip_fill.find(f"{{{NS['a']}}}blip")
                if blip is None:
                    continue
                rid = blip.attrib.get(f"{{{NS['r']}}}embed")
                if not rid or rid not in slide_rels:
                    continue
                tgt, mode = slide_rels[rid]
                if mode == "External":
                    continue
                media_zip_path = _resolve_zip_target(slide_path, tgt)
                if media_zip_path not in zf.namelist():
                    continue

                pic_idx += 1
                media_name = posixpath.basename(media_zip_path)
                if media_zip_path not in extracted_raw:
                    raw_bytes = zf.read(media_zip_path)
                    raw_file = raw_dir / media_name
                    raw_file.write_bytes(raw_bytes)
                    raw_size = None
                    try:
                        with Image.open(io.BytesIO(raw_bytes)) as im:
                            raw_size = [im.width, im.height]
                    except Exception:
                        raw_size = None
                    extracted_raw[media_zip_path] = (f"raw/{media_name}", raw_size)

                rel_raw_path, raw_size = extracted_raw[media_zip_path]
                img_entry = {
                    "pic_index": pic_idx,
                    "media_name": media_name,
                    "raw_path": rel_raw_path,
                    "cropped_path": None,
                    "crop": None,
                    "raw_size": raw_size,
                    "cropped_size": None,
                }

                # Parse & clamp <a:srcRect>
                sr = blip_fill.find(f"{{{NS['a']}}}srcRect")
                if sr is not None and raw_size is not None:
                    def _clamped(attr):
                        try:
                            return max(0, min(100000, int(sr.attrib.get(attr, 0))))
                        except (ValueError, TypeError):
                            return 0

                    l_val = _clamped("l")
                    t_val = _clamped("t")
                    r_val = _clamped("r")
                    b_val = _clamped("b")
                    if (l_val > 0 or t_val > 0 or r_val > 0 or b_val > 0) and (l_val + r_val < 100000) and (t_val + b_val < 100000):
                        try:
                            with Image.open(out_dir / rel_raw_path) as im:
                                w, h = im.size
                                x0 = round(w * l_val / 100000.0)
                                y0 = round(h * t_val / 100000.0)
                                x1 = round(w * (100000 - r_val) / 100000.0)
                                y1 = round(h * (100000 - b_val) / 100000.0)
                                if x1 > x0 and y1 > y0:
                                    cropped = im.crop((x0, y0, x1, y1))
                                    if cropped.mode in ("CMYK", "YCbCr"):
                                        cropped = cropped.convert("RGB")
                                    stem = Path(media_name).stem
                                    crop_name = f"s{slide_idx:02d}_p{pic_idx:02d}_{stem}.png"
                                    crop_path = crop_dir / crop_name
                                    cropped.save(crop_path, format="PNG")
                                    cropped_count += 1
                                    img_entry["cropped_path"] = f"cropped/{crop_name}"
                                    img_entry["cropped_size"] = [cropped.width, cropped.height]
                                    img_entry["crop"] = {
                                        "l": round(l_val / 100000.0, 5),
                                        "t": round(t_val / 100000.0, 5),
                                        "r": round(r_val / 100000.0, 5),
                                        "b": round(b_val / 100000.0, 5),
                                    }
                        except Exception:
                            pass

                images.append(img_entry)

            slides_out.append({
                "slide_num": slide_idx,
                "headers": _extract_headers_from_texts(texts),
                "texts": texts,
                "colored_overlays": colored_overlays,
                "images": images,
            })

    manifest = {
        "source_file": input_path.name,
        "format": "pptx",
        "slide_count": len(slides_out),
        "raw_media_count": len(extracted_raw),
        "cropped_image_count": cropped_count,
        "slides": slides_out,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return manifest


# ---------------------------------------------------------------------------
# Legacy .ppt (OLE2 / [MS-PPT] & [MS-ODRAW]) Extraction
# ---------------------------------------------------------------------------

def _iter_records(buf: bytes, start: int, end: int):
    """Yield (rec_start, ver, inst, rec_type, rec_len, body_start, body_end)."""
    pos = start
    limit = min(end, len(buf))
    while pos + 8 <= limit:
        ver_inst, rec_type, rec_len = struct.unpack_from("<HHI", buf, pos)
        ver = ver_inst & 0x0F
        inst = ver_inst >> 4
        body_start = pos + 8
        body_end = min(body_start + rec_len, limit)
        yield (pos, ver, inst, rec_type, rec_len, body_start, body_end)
        if body_end <= pos:
            break
        pos = body_end


def _decode_blip_payload(buf: bytes, rec_type: int, inst: int, body_start: int, body_end: int):
    """Extract raw image bytes & extension from an OfficeArt BLIP record."""
    if rec_type not in BLIP_TYPES:
        return None, None
    ext, is_meta, two_uid_set = BLIP_TYPES[rec_type]
    has_two_uids = inst in two_uid_set
    if not is_meta:
        hdr_len = 33 if has_two_uids else 17
        payload_start = body_start + hdr_len
        if payload_start >= body_end:
            return None, None
        return ext, buf[payload_start:body_end]
    # Metafile (EMF/WMF/PICT)
    uid_len = 32 if has_two_uids else 16
    meta_hdr_start = body_start + uid_len
    payload_start = meta_hdr_start + 34
    if payload_start > body_end:
        return None, None
    compression = buf[meta_hdr_start + 32] if meta_hdr_start + 33 <= body_end else 0xFE
    raw = buf[payload_start:body_end]
    if compression == 0:
        try:
            raw = zlib.decompress(raw)
        except Exception:
            pass
    return ext, raw


def _parse_pictures_stream(pics: bytes, raw_dir: Path) -> tuple:
    """Extract all BLIPs from OLE2 Pictures stream. Returns (blips_list, offset_to_blip)."""
    from PIL import Image

    blips = []
    by_offset = {}
    idx = 0
    for pos, _ver, inst, rec_type, rec_len, bs, be in _iter_records(pics, 0, len(pics)):
        ext, payload = _decode_blip_payload(pics, rec_type, inst, bs, be)
        if not payload:
            continue
        idx += 1
        fname = f"blip_{idx:03d}{ext}"
        fpath = raw_dir / fname
        fpath.write_bytes(payload)
        raw_size = None
        try:
            with Image.open(io.BytesIO(payload)) as im:
                raw_size = [im.width, im.height]
        except Exception:
            raw_size = None
        info = {
            "blip_num": idx,
            "fo_delay": pos,
            "rec_type": f"0x{rec_type:04X}",
            "media_name": fname,
            "raw_path": f"raw/{fname}",
            "raw_size": raw_size,
            "byte_len": len(payload),
        }
        blips.append(info)
        by_offset[pos] = info
    return blips, by_offset


def _parse_persist_directory(ppdoc: bytes, current_user: bytes) -> tuple:
    """Follow Current User -> UserEditAtom chain -> PersistDirectoryAtom. Returns (persist_map, doc_persist_id)."""
    if len(current_user) < 20:
        return {}, None
    _, rec_type, _ = struct.unpack_from("<HHI", current_user, 0)
    if rec_type != RT_CURRENT_USER_ATOM:
        return {}, None
    _, _, offset_to_current_edit = struct.unpack_from("<III", current_user, 8)

    edits = []
    seen = set()
    off = offset_to_current_edit
    doc_persist_id = None

    while off and off not in seen and off + 8 <= len(ppdoc):
        seen.add(off)
        _, rtype, rlen = struct.unpack_from("<HHI", ppdoc, off)
        if rtype != RT_USER_EDIT_ATOM or off + 8 + 26 > len(ppdoc):
            break
        _, _, off_last_edit, off_persist_dir, doc_pid_ref, _, _ = struct.unpack_from("<IIIIIIH", ppdoc, off + 8)
        if doc_persist_id is None:
            doc_persist_id = doc_pid_ref
        edits.append(off_persist_dir)
        off = off_last_edit

    persist_map = {}
    # Apply oldest -> newest so newer edits win
    for pdir_off in reversed(edits):
        if not pdir_off or pdir_off + 8 > len(ppdoc):
            continue
        _, rtype, rlen = struct.unpack_from("<HHI", ppdoc, pdir_off)
        if rtype != RT_PERSIST_DIRECTORY_ATOM:
            continue
        pos = pdir_off + 8
        end = min(pos + rlen, len(ppdoc))
        while pos + 4 <= end:
            hdr = struct.unpack_from("<I", ppdoc, pos)[0]
            pos += 4
            pid = hdr & 0x000FFFFF
            cnt = (hdr >> 20) & 0xFFF
            for i in range(cnt):
                if pos + 4 > end:
                    break
                obj_off = struct.unpack_from("<I", ppdoc, pos)[0]
                pos += 4
                persist_map[pid + i] = obj_off

    return persist_map, doc_persist_id


def _parse_fbse_list(ppdoc: bytes, doc_bs: int, doc_be: int, raw_dir: Path, blips_list: list, by_offset: dict) -> list:
    """Parse OfficeArtBStoreContainer -> OfficeArtFBSE list (1-based pib index)."""
    from PIL import Image

    fbse_list = []

    def _walk_for_bstore(s, e):
        for _, ver, _, rtype, _, bs, be in _iter_records(ppdoc, s, e):
            if rtype == OA_BSTORE_CONTAINER:
                for _, _, _, ftype, flen, fbs, fbe in _iter_records(ppdoc, bs, be):
                    if ftype != OA_FBSE or fbe - fbs < 36:
                        continue
                    _, _, _, fo_delay, _, cb_name, _, _ = struct.unpack_from("<HIIIBBBB", ppdoc, fbs + 18)
                    blip_info = by_offset.get(fo_delay) if fo_delay != 0xFFFFFFFF else None
                    # Handle inline BLIP embedded inside FBSE when not in Pictures stream
                    inline_start = fbs + 36 + cb_name
                    if blip_info is None and inline_start + 8 <= fbe:
                        _, _, binst, btype, _, bbs, bbe = next(_iter_records(ppdoc, inline_start, fbe), (0, 0, 0, 0, 0, 0, 0))
                        ext, payload = _decode_blip_payload(ppdoc, btype, binst, bbs, bbe)
                        if payload:
                            idx = len(blips_list) + 1
                            fname = f"blip_{idx:03d}{ext}"
                            (raw_dir / fname).write_bytes(payload)
                            raw_size = None
                            try:
                                with Image.open(io.BytesIO(payload)) as im:
                                    raw_size = [im.width, im.height]
                            except Exception:
                                raw_size = None
                            blip_info = {
                                "blip_num": idx,
                                "fo_delay": None,
                                "rec_type": f"0x{btype:04X}",
                                "media_name": fname,
                                "raw_path": f"raw/{fname}",
                                "raw_size": raw_size,
                                "byte_len": len(payload),
                            }
                            blips_list.append(blip_info)
                    fbse_list.append({"fo_delay": fo_delay, "blip": blip_info})
            elif ver == 0xF or rtype in (RT_DRAWING_GROUP, OA_DGG_CONTAINER):
                _walk_for_bstore(bs, be)

    _walk_for_bstore(doc_bs, doc_be)
    return fbse_list


def _decode_ppt_text(rtype: int, raw: bytes) -> str:
    if rtype == RT_TEXT_CHARS_ATOM:
        txt = raw.decode("utf-16le", errors="replace")
    else:
        txt = raw.decode("cp1252", errors="replace")
    return txt.replace("\r\n", "\n").replace("\r", "\n").strip()


def _parse_fopt_props(buf: bytes, inst: int, bs: int, be: int) -> dict:
    """Parse OfficeArtFOPT property table (6 bytes per property: <HI)."""
    props = {}
    pos = bs
    for _ in range(inst):
        if pos + 6 > be:
            break
        opid_raw, op_val = struct.unpack_from("<HI", buf, pos)
        pos += 6
        prop_id = opid_raw & 0x3FFF
        props[prop_id] = op_val
    return props


def _fixed_16_16_to_clamped_float(u32: int) -> float:
    signed = struct.unpack("<i", struct.pack("<I", u32))[0]
    return max(0.0, min(1.0, signed / 65536.0))


def _scan_slide_contents(ppdoc: bytes, s_bs: int, s_be: int) -> tuple:
    """Recursively extract (texts_list, shape_pics_list) from an RT_Slide record."""
    texts = []
    shape_pics = []

    def _walk(s, e, in_sp_props=None):
        for _, ver, inst, rtype, _, bs, be in _iter_records(ppdoc, s, e):
            if rtype in (RT_TEXT_CHARS_ATOM, RT_TEXT_BYTES_ATOM):
                t = _decode_ppt_text(rtype, ppdoc[bs:be])
                if t:
                    texts.append(t)
            elif rtype == OA_SP_CONTAINER:
                sp_props = {}
                _walk(bs, be, in_sp_props=sp_props)
                if 0x0104 in sp_props:
                    shape_pics.append(sp_props)
            elif rtype in (OA_FOPT, OA_SECONDARY_FOPT, OA_TERTIARY_FOPT):
                props = _parse_fopt_props(ppdoc, inst, bs, be)
                if in_sp_props is not None:
                    in_sp_props.update(props)
                elif 0x0104 in props:
                    shape_pics.append(props)
            elif ver == 0xF or rtype in (RT_DRAWING, OA_DG_CONTAINER, OA_SPGR_CONTAINER, OA_CLIENT_TEXTBOX):
                _walk(bs, be, in_sp_props=in_sp_props)

    _walk(s_bs, s_be)
    return texts, shape_pics


def extract_ppt(input_path: Path, out_dir: Path) -> dict:
    """Extract live slides, BLIP images, FOPT cropped panels, and texts from legacy .ppt."""
    import olefile
    from PIL import Image

    raw_dir = out_dir / "raw"
    crop_dir = out_dir / "cropped"
    raw_dir.mkdir(parents=True, exist_ok=True)
    crop_dir.mkdir(parents=True, exist_ok=True)

    with olefile.OleFileIO(str(input_path)) as ole:
        ppdoc = ole.openstream("PowerPoint Document").read() if ole.exists("PowerPoint Document") else b""
        cur_user = ole.openstream("Current User").read() if ole.exists("Current User") else b""
        pics_bytes = ole.openstream("Pictures").read() if ole.exists("Pictures") else b""

    blips_list, by_offset = _parse_pictures_stream(pics_bytes, raw_dir) if pics_bytes else ([], {})
    persist_map, doc_pid = _parse_persist_directory(ppdoc, cur_user)

    # Locate Document record
    doc_bs = doc_be = None
    if doc_pid is not None and doc_pid in persist_map:
        d_off = persist_map[doc_pid]
        if d_off + 8 <= len(ppdoc):
            _, rtype, rlen = struct.unpack_from("<HHI", ppdoc, d_off)
            if rtype == RT_DOCUMENT:
                doc_bs, doc_be = d_off + 8, min(d_off + 8 + rlen, len(ppdoc))
    if doc_bs is None:
        for _, _, _, rtype, _, bs, be in _iter_records(ppdoc, 0, len(ppdoc)):
            if rtype == RT_DOCUMENT:
                doc_bs, doc_be = bs, be
                break

    fbse_list = _parse_fbse_list(ppdoc, doc_bs, doc_be, raw_dir, blips_list, by_offset) if doc_bs is not None else []

    # Collect authoritative live slides from RT_SlideListWithText (recInstance == 0)
    live_slides = []  # list of (slide_offset, slwt_texts)
    if doc_bs is not None:
        for _, _, inst, rtype, _, bs, be in _iter_records(ppdoc, doc_bs, doc_be):
            if rtype == RT_SLIDE_LIST_WITH_TEXT and inst == 0:
                cur_entry = None
                for _, _, _, ctype, _, cbs, cbe in _iter_records(ppdoc, bs, be):
                    if ctype == RT_SLIDE_PERSIST_ATOM and cbe - cbs >= 4:
                        psr_ref = struct.unpack_from("<I", ppdoc, cbs)[0]
                        s_off = persist_map.get(psr_ref)
                        cur_entry = [s_off, []]
                        live_slides.append(cur_entry)
                    elif ctype in (RT_TEXT_CHARS_ATOM, RT_TEXT_BYTES_ATOM) and cur_entry is not None:
                        t = _decode_ppt_text(ctype, ppdoc[cbs:cbe])
                        if t:
                            cur_entry[1].append(t)

    # Fallback: sequential RT_Slide scan only if Current User / SlideListWithText yielded 0 slides
    if not live_slides:
        for pos, _, _, rtype, _, _, _ in _iter_records(ppdoc, 0, len(ppdoc)):
            if rtype == RT_SLIDE:
                live_slides.append([pos, []])

    cropped_count = 0
    slides_out = []

    for slide_idx, (s_off, slwt_texts) in enumerate(live_slides, start=1):
        slide_texts_raw = list(slwt_texts)
        shape_pics = []
        if s_off is not None and s_off + 8 <= len(ppdoc):
            _, rtype, rlen = struct.unpack_from("<HHI", ppdoc, s_off)
            if rtype == RT_SLIDE:
                s_texts, shape_pics = _scan_slide_contents(ppdoc, s_off + 8, min(s_off + 8 + rlen, len(ppdoc)))
                slide_texts_raw.extend(s_texts)

        # Deduplicate preserving order
        seen_t = set()
        texts = []
        for idx_t, t in enumerate(slide_texts_raw, start=1):
            if t and t not in seen_t:
                seen_t.add(t)
                texts.append({
                    "text": t,
                    "shape_name": f"ppt_text_{idx_t}",
                    "color_hex": None,
                    "all_colors": [],
                    "is_colored_overlay": False,
                })

        images = []
        pic_idx = 0
        for props in shape_pics:
            pib = props.get(0x0104, 0)
            if not (1 <= pib <= len(fbse_list)):
                continue
            fbse = fbse_list[pib - 1]
            blip = fbse.get("blip")
            if blip is None:
                continue
            pic_idx += 1
            img_entry = {
                "pic_index": pic_idx,
                "blip_index": pib,
                "fo_delay": fbse.get("fo_delay"),
                "media_name": blip["media_name"],
                "raw_path": blip["raw_path"],
                "cropped_path": None,
                "crop": None,
                "raw_size": blip["raw_size"],
                "cropped_size": None,
            }

            t_f = _fixed_16_16_to_clamped_float(props.get(0x0100, 0))
            b_f = _fixed_16_16_to_clamped_float(props.get(0x0101, 0))
            l_f = _fixed_16_16_to_clamped_float(props.get(0x0102, 0))
            r_f = _fixed_16_16_to_clamped_float(props.get(0x0103, 0))

            if (l_f > 0.0 or t_f > 0.0 or r_f > 0.0 or b_f > 0.0) and (l_f + r_f < 1.0) and (t_f + b_f < 1.0) and blip["raw_size"]:
                try:
                    with Image.open(out_dir / blip["raw_path"]) as im:
                        w, h = im.size
                        x0 = round(w * l_f)
                        y0 = round(h * t_f)
                        x1 = round(w * (1.0 - r_f))
                        y1 = round(h * (1.0 - b_f))
                        if x1 > x0 and y1 > y0:
                            cropped = im.crop((x0, y0, x1, y1))
                            if cropped.mode in ("CMYK", "YCbCr"):
                                cropped = cropped.convert("RGB")
                            stem = Path(blip["media_name"]).stem
                            crop_name = f"s{slide_idx:02d}_p{pic_idx:02d}_{stem}.png"
                            crop_path = crop_dir / crop_name
                            cropped.save(crop_path, format="PNG")
                            cropped_count += 1
                            img_entry["cropped_path"] = f"cropped/{crop_name}"
                            img_entry["cropped_size"] = [cropped.width, cropped.height]
                            img_entry["crop"] = {
                                "l": round(l_f, 5),
                                "t": round(t_f, 5),
                                "r": round(r_f, 5),
                                "b": round(b_f, 5),
                            }
                except Exception:
                    pass

            images.append(img_entry)

        slides_out.append({
            "slide_num": slide_idx,
            "headers": _extract_headers_from_texts(texts),
            "texts": texts,
            "colored_overlays": [],
            "images": images,
        })

    manifest = {
        "source_file": input_path.name,
        "format": "ppt",
        "slide_count": len(slides_out),
        "raw_media_count": len(blips_list),
        "cropped_image_count": cropped_count,
        "blips": blips_list,
        "slides": slides_out,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return manifest


def main():
    parser = argparse.ArgumentParser(
        description="Extract slide images, cropped answer panels, texts, and colored overlays from .pptx or legacy .ppt files."
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_pptx = sub.add_parser("pptx", help="Extract from OOXML .pptx file")
    p_pptx.add_argument("input", type=Path, help="Path to .pptx file")
    p_pptx.add_argument("--out", required=True, type=Path, help="Output directory")

    p_ppt = sub.add_parser("ppt", help="Extract from legacy OLE2 .ppt file")
    p_ppt.add_argument("input", type=Path, help="Path to .ppt file")
    p_ppt.add_argument("--out", required=True, type=Path, help="Output directory")

    args = parser.parse_args()
    if not args.input.is_file():
        print(f"ERROR: Input file not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    if args.cmd == "ppt":
        ensure_ppt_deps()
        manifest = extract_ppt(args.input, args.out)
    else:
        try:
            manifest = extract_pptx(args.input, args.out)
        except zipfile.BadZipFile:
            print(f"ERROR: Invalid or corrupted .pptx (not a valid ZIP archive): {args.input}", file=sys.stderr)
            sys.exit(1)

    print(
        f"Extracted [{manifest['format']}] {manifest['source_file']}: "
        f"{manifest['slide_count']} slides, {manifest['raw_media_count']} raw media, "
        f"{manifest['cropped_image_count']} cropped images -> {args.out / 'manifest.json'}"
    )


if __name__ == "__main__":
    main()
