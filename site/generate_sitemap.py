#!/usr/bin/env python3
import json
import re
from pathlib import Path

# =========================================
# CONFIGURATION
# =========================================
ROOT_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = ROOT_DIR / "js" / "site-map.js"

# Folders to ignore when scanning
IGNORE_DIRS = {"css", "js", "assets", "images", "img", ".git", "__pycache__"}

# Optional custom descriptions & default tags for top-level folders
FOLDER_CONFIG = {
    "": {
        "title": "ROOT // /",
        "desc": "Core system entry points and node overview.",
        "default_tag": "CORE",
    },
    "notes": {
        "title": "NOTES // /notes/",
        "desc": "Technical study logs, university modules, and hardware setups.",
        "default_tag": "NOTE",
    },
    "projects": {
        "title": "LABS // /projects/",
        "desc": "Self-hosted utilities and experimental sandboxes.",
        "default_tag": "LAB",
    },
}


def humanize_slug(slug: str) -> str:
    """Converts 'ai-systems' or 'raspberry_pi' into 'Ai Systems'."""
    cleaned = re.sub(r"[-_]+", " ", slug).strip()
    return cleaned.title() if cleaned else "Untitled"


def extract_html_meta(file_path: Path, default_tag: str) -> dict:
    """Extracts <title>, <meta name='description'>, and <meta name='hud-tag'> from an HTML file."""
    try:
        content = file_path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        content = ""

    # 1. Extract <title>
    title_match = re.search(r"<title[^>]*>(.*?)</title>", content, re.IGNORECASE | re.DOTALL)
    if title_match:
        raw_title = re.sub(r"\s+", " ", title_match.group(1)).strip()
        # Strip common HUD suffix like " // PI-NODE" for cleaner card titles
        name = raw_title.split("//")[0].strip() or raw_title
    else:
        name = humanize_slug(file_path.stem)

    # 2. Extract optional <meta name="description" content="...">
    desc_match = re.search(
        r'<meta\s+[^>]*name=["\']description["\'][^>]*content=["\'](.*?)["\']',
        content,
        re.IGNORECASE | re.DOTALL,
    )
    if not desc_match:
        desc_match = re.search(
            r'<meta\s+[^>]*content=["\'](.*?)["\'][^>]*name=["\']description["\']',
            content,
            re.IGNORECASE | re.DOTALL,
        )
    desc = desc_match.group(1).strip() if desc_match else f"Hosted HTML document ({file_path.name})."

    # 3. Extract optional <meta name="hud-tag" content="...">
    tag_match = re.search(
        r'<meta\s+[^>]*name=["\']hud-tag["\'][^>]*content=["\'](.*?)["\']',
        content,
        re.IGNORECASE | re.DOTALL,
    )
    tag = tag_match.group(1).strip().upper() if tag_match else default_tag

    rel_path = file_path.relative_to(ROOT_DIR).as_posix()
    return {
        "name": name,
        "path": rel_path,
        "tag": tag,
        "desc": desc,
    }


def scan_site() -> list:
    """Scans root, top-level folders, and nested subfolders into SITE_MAP structure."""
    site_map = []

    # 1. Root HTML files (e.g., index.html, directory.html)
    root_html_files = sorted(
        [f for f in ROOT_DIR.glob("*.html") if f.is_file()],
        key=lambda p: (p.name != "index.html", p.name != "directory.html", p.name),
    )

    if root_html_files:
        cfg = FOLDER_CONFIG.get("", {})
        root_pages = []
        for f in root_html_files:
            meta = extract_html_meta(f, cfg.get("default_tag", "CORE"))
            if f.name == "index.html":
                meta["tag"] = "CORE"
            elif f.name == "directory.html":
                meta["tag"] = "INDEX"
            root_pages.append(meta)

        site_map.append({
            "folder": cfg.get("title", "ROOT // /"),
            "folderDesc": cfg.get("desc", "Core system entry points."),
            "pages": root_pages,
        })

    # 2. Top-level directories (e.g., notes/, projects/, or any new folder you create)
    top_dirs = sorted(
        [
            d for d in ROOT_DIR.iterdir()
            if d.is_dir() and d.name not in IGNORE_DIRS and not d.name.startswith(".")
        ],
        key=lambda d: d.name,
    )

    for top_dir in top_dirs:
        dir_key = top_dir.name
        cfg = FOLDER_CONFIG.get(dir_key, {})
        default_tag = cfg.get("default_tag", dir_key.upper()[:6])

        # Direct HTML files inside top_dir
        direct_files = sorted([f for f in top_dir.glob("*.html") if f.is_file()])
        direct_pages = [extract_html_meta(f, default_tag) for f in direct_files]

        # Nested subfolders inside top_dir (including deeper nested HTML files)
        subfolders = []
        sub_dirs = sorted(
            [
                sd for sd in top_dir.iterdir()
                if sd.is_dir() and sd.name not in IGNORE_DIRS and not sd.name.startswith(".")
            ],
            key=lambda d: d.name,
        )

        for sub_dir in sub_dirs:
            # rglob finds all .html files inside sub_dir (even if nested deeper)
            sub_files = sorted([f for f in sub_dir.rglob("*.html") if f.is_file()])
            if not sub_files:
                continue

            sub_tag = sub_dir.name.upper()[:8]
            sub_pages = [extract_html_meta(f, sub_tag) for f in sub_files]
            subfolders.append({
                "name": sub_dir.name,
                "path": f"{top_dir.relative_to(ROOT_DIR).as_posix()}/{sub_dir.name}/",
                "desc": f"{humanize_slug(sub_dir.name)} module files and notes.",
                "pages": sub_pages,
            })

        # Only add top-level folder if it contains at least one HTML file or populated subfolder
        if direct_pages or subfolders:
            entry = {
                "folder": cfg.get("title", f"{dir_key.upper()} // /{dir_key}/"),
                "folderDesc": cfg.get("desc", f"Hosted files inside /{dir_key}/."),
                "pages": direct_pages,
            }
            if subfolders:
                entry["subfolders"] = subfolders
            site_map.append(entry)

    return site_map


def main():
    site_map = scan_site()
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    js_payload = (
        "// AUTO-GENERATED BY generate_sitemap.py — DO NOT EDIT MANUALLY\n"
        "// Run `python3 generate_sitemap.py` after adding new folders or HTML files.\n\n"
        f"const SITE_MAP = {json.dumps(site_map, indent=2)};\n"
    )

    OUTPUT_FILE.write_text(js_payload, encoding="utf-8")

    # Summary output in terminal
    total_files = sum(
        len(g.get("pages", [])) + sum(len(s.get("pages", [])) for s in g.get("subfolders", []))
        for g in site_map
    )
    print(f"[OK] Regenerated {OUTPUT_FILE.relative_to(ROOT_DIR)} ({total_files} HTML files indexed).")


if __name__ == "__main__":
    main()