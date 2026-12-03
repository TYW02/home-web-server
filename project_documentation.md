# Raspberry Pi Personal Node

A zero-dependency, modular HTML, CSS, and vanilla JavaScript web interface designed to run on a lightweight Raspberry Pi HTTP server.

## 1. Directory Architecture

```
~/website/
├── index.html              # Main Tactical HUD landing page & interactive terminal
├── directory.html          # Visual file system tree & collapsible subfolder drawers
├── generate_sitemap.py     # Python script to auto-index folders/files into site-map.js
├── README.md               # This documentation file
├── css/
│   ├── theme.css           # Core HUD variables, panels, buttons, nav, & Ctrl+K modal
│   ├── landing.css         # Styles specific to index.html (reticle spin & terminal)
│   └── directory.css       # Styles for directory.html & collapsible subfolder drawers
├── js/
│   ├── site-map.js         # Auto-generated JSON registry of all hosted pages
│   ├── hud-core.js         # Telemetry clock, session timer, top nav, & Ctrl+K palette
│   └── terminal.js         # Reusable HudTerminal class for command-line widgets
└── notes/                  # Personal notes & study logs (supports nested subfolders)
    └── ai-ml/
        └── ai-systems.html

```

## 2. Core Features

1. **Global Quick-Jump Command Palette (`Ctrl + K` or `/`):**

   * Available on every page that loads `site-map.js` and `hud-core.js`.

   * Supports instant fuzzy searching across page titles, tags, folders, and file paths.

   * Navigate results using `↑` / `↓` arrow keys and press `Enter` to jump immediately.

2. **Visual Directory & Collapsible Subfolders (`directory.html`):**

   * Displays every top-level folder as a Tactical HUD section.

   * Nested subfolders (e.g., `notes/ai-ml/`, `notes/cybersecurity/`) render as clickable, collapsible drawers.

   * Typing in the live filter bar automatically expands any subfolder containing matching files.

3. **Automated Sitemap Indexing (`generate_sitemap.py`):**

   * Scans your directory tree for `.html` files and automatically rebuilds `js/site-map.js`.

   * Extracts page titles, descriptions, and custom HUD tags directly from each HTML file's `<head>`.

4. **Modular HUD Components:**

   * **Shared Theme (`css/theme.css`):** Provides CSS variables (`--geass-crimson`, `--telemetry-cyan`, `--bg-obsidian`), corner-reticle `.hud-panel` cards, and `.hud-btn` buttons.

   * **Interactive Terminal (`js/terminal.js`):** A reusable `HudTerminal` class that can be embedded on any page with custom command dictionaries.

## 3. Running the Server & Updating the Sitemap

### Start the HTTP Server

From your `~/website/` directory on the Raspberry Pi:

```
python3 -m http.server 8000

```

Access the site on your local network at `http://<raspberry-pi-ip>:8000`.

### Register New Folders or HTML Pages

Whenever you add a new `.html` file or create a new subfolder inside `notes/` or `projects/`, run:

```
python3 ~/website/generate_sitemap.py

```

This immediately updates `js/site-map.js` so your new page appears in both `directory.html` and the `Ctrl + K` Quick-Jump modal.

## 4. Creating a New Subpage (Boilerplate & Meta Tags)

When creating a new HTML file, two configuration details are required for navigation and indexing to work properly:

### A. Relative Depth (`data-root` and asset paths)

Because pages can live at different folder depths, set the `data-root` attribute on `<body>` so `hud-core.js` resolves links back to the root directory accurately:

* **Root level** (`page.html`): `data-root=""` and paths start with `css/...`

* **1 folder deep** (`notes/page.html`): `data-root="../"` and paths start with `../css/...`

* **2 folders deep** (`notes/ai-ml/page.html`): `data-root="../../"` and paths start with `../../css/...`

### B. Optional Metadata Tags (for `generate_sitemap.py`)

Include these tags inside `<head>` to customize how your page appears on `directory.html` and in the `Ctrl + K` menu:

* `<title>`: Used as the card title (anything after `//` is automatically trimmed for cleaner display).

* `<meta name="description" content="...">`: Sets the summary text shown on the directory card.

* `<meta name="hud-tag" content="...">`: Sets the crimson category badge (e.g., `ML / AI`, `INFRA`, `SEC`). If omitted, the script defaults to the folder name.

### Complete Subpage Starter Template (2 Levels Deep, e.g., `notes/ai-ml/example.html`)

```
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  
  <!-- Sitemap Metadata (Parsed by generate_sitemap.py) -->
  <title>Neural Architectures // PI-NODE</title>
  <meta name="description" content="Notes on tensor shapes, forward passes, and local model inference." />
  <meta name="hud-tag" content="ML / AI" />

  <!-- Shared HUD Styles (Adjust '../' count based on folder depth) -->
  <link rel="stylesheet" href="../../css/theme.css" />
</head>
<body data-root="../../">

  <div class="hud-wrapper">
    <!-- TOP TELEMETRY BAR (Nav & Ctrl+K injected automatically) -->
    <header class="hud-panel top-bar mono">
      <div class="sys-id">
        <span class="pulse-beacon"></span>
        <span>FRAME_OS // NOTE_ARCHIVE</span>
      </div>
      <div class="telemetry-metrics">
        <span id="clockReadout">SYS_TIME: 00:00:00</span>
      </div>
    </header>

    <!-- MAIN CONTENT PANEL -->
    <main class="hud-panel">
      <div class="eyebrow mono">// NOTES / AI-ML</div>
      <h1>Neural Architectures</h1>
      <p style="color: var(--text-muted); margin-top: 0.75rem; line-height: 1.6;">
        Write your technical notes, code blocks, or experiment logs here.
      </p>
    </main>
  </div>

  <footer class="mono">
    <span>HOST: RASPBERRY PI HTTP SERVER</span>
    <span>PRESS CTRL+K TO JUMP</span>
  </footer>

  <!-- Shared Scripts (Adjust '../' count based on folder depth) -->
  <script src="../../js/site-map.js" defer></script>
  <script src="../../js/hud-core.js" defer></script>
</body>
</html>

```

## 5. Reusing HUD Components

### Using HUD Panels & Buttons (`css/theme.css`)

Wrap any content block in `.hud-panel` to get the dark obsidian card with cyan/crimson corner brackets:

```
<section class="hud-panel">
  <div class="eyebrow mono">// SECTION_LABEL</div>
  <h2>Panel Heading</h2>
  <a href="directory.html" class="hud-btn mono">[CYAN_BUTTON]</a>
  <button type="button" class="hud-btn crimson mono">[CRIMSON_BUTTON]</button>
</section>

```

### Embedding a Custom Command Terminal (`js/terminal.js`)

You can place an interactive terminal on any subpage with page-specific commands (supporting both text responses and custom JavaScript functions):

```
<!-- 1. Add the Terminal Markup -->
<section class="hud-panel mono">
  <div id="pageTerminalOut" style="height: 140px; overflow-y: auto; margin-bottom: 0.75rem;"></div>
  <form id="pageTerminalForm" style="display: flex; gap: 0.5rem;">
    <span style="color: var(--geass-crimson);">NOTE@PI:~$</span>
    <input type="text" id="pageTerminalIn" style="background: transparent; border: none; color: #fff; width: 100%; outline: none;" />
  </form>
</section>

<!-- 2. Load terminal.js and Initialize -->
<script src="../js/terminal.js" defer></script>
<script defer>
  document.addEventListener('DOMContentLoaded', () => {
    new HudTerminal({
      outputId: 'pageTerminalOut',
      formId: 'pageTerminalForm',
      inputId: 'pageTerminalIn',
      prompt: 'NOTE@PI:~$',
      commands: {
        help: "Available commands: help | summary | clear",
        summary: "Key takeaway: Always verify tensor dimensions before matrix multiplication."
      }
    });
  });
</script>

```

## 6. Customizing `generate_sitemap.py`

Open `generate_sitemap.py` to adjust two dictionaries at the top of the file:

* **`IGNORE_DIRS`**: Add any folder names you do *not* want indexed (currently ignores `css`, `js`, `assets`, `images`, `img`, `.git`, `__pycache__`).

* **`FOLDER_CONFIG`**: Customize the display banner title, description, and fallback tag for any top-level directory (such as `notes` or `projects`). Any new top-level folder not listed here will still be indexed automatically using its folder name.