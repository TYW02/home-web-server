#!/usr/bin/env python3
from pathlib import Path
import markdown
import generate_sitemap

# Path to your synced Obsidian folder on the Raspberry Pi
OBSIDIAN_DIR = Path("obsidian-notes")
WEBSITE_NOTES_DIR = Path(__file__).resolve().parent / "notes"

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} // PI-NODE</title>
  <meta name="description" content="Obsidian study note: {title}" />
  <meta name="hud-tag" content="OBSIDIAN" />
  <link rel="stylesheet" href="{root_prefix}css/theme.css" />
  <style>
    .note-body h1, .note-body h2, .note-body h3 {{ color: var(--telemetry-cyan); margin: 1.4rem 0 0.6rem; }}
    .note-body p, .note-body li {{ color: var(--text-main); line-height: 1.7; margin-bottom: 0.75rem; }}
    .note-body ul, .note-body ol {{ padding-left: 1.5rem; }}
    .note-body code {{ background: rgba(0, 229, 255, 0.1); padding: 0.15rem 0.4rem; color: var(--telemetry-cyan); }}
    .note-body pre {{ background: #080A0F; border: 1px solid var(--border-dim); padding: 1rem; overflow-x: auto; margin: 1rem 0; }}
    .note-body blockquote {{ border-left: 3px solid var(--geass-crimson); padding-left: 1rem; color: var(--text-muted); }}
  </style>
</head>
<body data-root="{root_prefix}">
  <div class="hud-wrapper">
    <header class="hud-panel top-bar mono">
      <div class="sys-id"><span class="pulse-beacon"></span><span>FRAME_OS // OBSIDIAN_LOG</span></div>
      <div class="telemetry-metrics"><span id="clockReadout">SYS_TIME: 00:00:00</span></div>
    </header>
    <article class="hud-panel note-body">
      <div class="eyebrow mono">// MODULE: {module_name}</div>
      {content}
    </article>
  </div>
  <footer class="mono"><span>SOURCE: OBSIDIAN VAULT</span><span>SYNCED TO PI-NODE</span></footer>
  <script src="{root_prefix}js/site-map.js" defer></script>
  <script src="{root_prefix}js/hud-core.js" defer></script>
</body>
</html>
"""

def build_notes():
    if not OBSIDIAN_DIR.exists():
        print(f"[WARN] Obsidian folder not found at {OBSIDIAN_DIR}")
        return

    count = 0
    for md_file in OBSIDIAN_DIR.rglob("*.md"):
        rel_path = md_file.relative_to(OBSIDIAN_DIR)
        out_file = (WEBSITE_NOTES_DIR / rel_path).with_suffix(".html")
        out_file.parent.mkdir(parents=True, exist_ok=True)

        # Calculate relative depth back to website root (e.g., notes/cyber/file.html -> ../../)
        depth = len(out_file.relative_to(WEBSITE_NOTES_DIR.parent).parts) - 1
        root_prefix = "../" * depth

        raw_md = md_file.read_text(encoding="utf-8")
        html_content = markdown.markdown(raw_md, extensions=["fenced_code", "tables"])
        title = md_file.stem.replace("-", " ").replace("_", " ").title()
        module_name = rel_path.parent.name.upper() if rel_path.parent.name else "GENERAL"

        rendered = HTML_TEMPLATE.format(
            title=title,
            root_prefix=root_prefix,
            module_name=module_name,
            content=html_content,
        )
        out_file.write_text(rendered, encoding="utf-8")
        count += 1

    print(f"[OK] Converted {count} Obsidian Markdown notes to Tactical HUD HTML.")
    # Automatically refresh js/site-map.js right after converting
    generate_sitemap.main()

if __name__ == "__main__":
    build_notes()