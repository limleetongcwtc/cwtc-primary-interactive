# -*- coding: utf-8 -*-
"""Sync the entire CWTC Primary Interactive Hub & dual editions to Google Drive."""
import json
import os
import subprocess

HUB_ID = "1dcfLFF3vd32W-gUQEz6mVJ8HAhOzOxj2"
BASE = "/home/antigravity/cwtc-primary-interactive"
SKIP_ENTRIES = {
    "scripts",
    "__pycache__",
    "tests",
    "PROJECT.md",
    "TEST_INFRA.md",
    "TEST_READY.md",
}


def ls_folder(fid):
    out = subprocess.check_output(["gdrive", "readonly", "ls", fid, "--max", "200", "--json"], text=True)
    return json.loads(out)


def ensure_dir(name, parent, cache):
    key = (parent, name)
    if key in cache:
        return cache[key]
    for item in ls_folder(parent):
        if item["name"] == name and item["mimeType"] == "application/vnd.google-apps.folder":
            cache[key] = item["id"]
            return item["id"]
    subprocess.check_output(["gdrive", "mutate", "mkdir", name, "--parent", parent], text=True)
    for item in ls_folder(parent):
        if item["name"] == name and item["mimeType"] == "application/vnd.google-apps.folder":
            cache[key] = item["id"]
            return item["id"]
    raise RuntimeError(f"Failed to create folder {name}")


def sync_file(local_path, parent_id, existing_map):
    fname = os.path.basename(local_path)
    ext = os.path.splitext(fname)[1].lower()
    mime = {
        ".html": "text/html",
        ".css": "text/css",
        ".js": "application/javascript",
        ".md": "text/markdown",
    }.get(ext)
    if fname in existing_map:
        cmd = ["gdrive", "mutate", "update", existing_map[fname], local_path]
        if mime:
            cmd += ["--mime-type", mime]
        subprocess.check_output(cmd, text=True)
        print(f"  [UPDATED] {fname}")
    else:
        cmd = ["gdrive", "mutate", "upload", local_path, "--parent", parent_id]
        if mime:
            cmd += ["--mime-type", mime]
        subprocess.check_output(cmd, text=True)
        print(f"  [UPLOADED] {fname}")


def sync_dir(local_dir, remote_folder_id, cache):
    items = ls_folder(remote_folder_id)
    existing_files = {
        it["name"]: it["id"]
        for it in items
        if it["mimeType"] != "application/vnd.google-apps.folder"
    }
    for entry in sorted(os.listdir(local_dir)):
        if entry.startswith(".") or entry in SKIP_ENTRIES:
            continue
        full = os.path.join(local_dir, entry)
        if os.path.isdir(full):
            sub_id = ensure_dir(entry, remote_folder_id, cache)
            sync_dir(full, sub_id, cache)
        elif os.path.isfile(full):
            sync_file(full, remote_folder_id, existing_files)


def main():
    cache = {}
    sync_dir(BASE, HUB_ID, cache)
    print("[DRIVE SYNC COMPLETE]")


if __name__ == "__main__":
    main()
