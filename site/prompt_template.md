Generate a self-contained interactive HTML study guide about [TOPIC] based on the attached lecture slides.

### STRICT TECHNICAL & THEME CONSTRAINTS:
1. **Use the exact HTML boilerplate below.** Do not invent a new page layout, header, or footer.
2. **Relative Path Depth:** This file will be saved at `notes/[MODULE_FOLDER]/[FILENAME].html`, so all shared assets MUST use the relative prefix `../../` (and `<body data-root="../../">`).
3. **Styling & CSS Variables:** Reuse the classes from `../../css/theme.css` (`.hud-panel`, `.eyebrow`, `.hud-btn`, `.hud-btn.crimson`, `.mono`) and style any custom interactive widgets using ONLY these existing CSS variables:
   - `--bg-obsidian` (#080A0F)
   - `--panel-bg` (#10141D)
   - `--panel-hover` (#151B27)
   - `--geass-crimson` (#E6004C)
   - `--telemetry-cyan` (#00E5FF)
   - `--text-main` (#E6EDF3)
   - `--text-muted` (#7D8590)
   - `--border-dim` (rgba(255, 255, 255, 0.08))
4. **Zero External Dependencies:** Use pure vanilla HTML, CSS (inside a `<style>` block in `<head>`), and vanilla JavaScript (inside a `<script defer>` block at the bottom). No external CDNs, frameworks, or Google Fonts.
5. **Metadata:** Fill in the `<title>`, `<meta name="description">`, and `<meta name="hud-tag">` accurately so `generate_sitemap.py` indexes it properly.
6. **Interactive Learning Requirements:** Inside `<main>`, build:
   - Concise, first-principles breakdown cards using `.hud-panel`.
   - At least 2 interactive elements tailored to the topic (e.g., step-by-step algorithm/math tracer, interactive slider/visualizer, parameter simulator, or self-test practice questions with instant feedback).

### REQUIRED HTML BOILERPLATE:
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>[TOPIC TITLE] // PI-NODE</title>
  <meta name="description" content="[1-sentence summary of concepts covered]" />
  <meta name="hud-tag" content="[MODULE TAG e.g. ML / SEC / ARCH]" />
  <link rel="stylesheet" href="../../css/theme.css" />
  <style>
    /* Add page-specific interactive widget styles here using var(--telemetry-cyan), var(--geass-crimson), etc. */
  </style>
</head>
<body data-root="../../">

  <div class="hud-wrapper">
    <!-- TOP TELEMETRY BAR (Automatically gets [HOME], [DIRECTORY], and Ctrl+K from hud-core.js) -->
    <header class="hud-panel top-bar mono">
      <div class="sys-id">
        <span class="pulse-beacon"></span>
        <span>FRAME_OS // STUDY_MODULE</span>
      </div>
      <div class="telemetry-metrics">
        <span id="clockReadout">SYS_TIME: 00:00:00</span>
        <span id="sessionReadout">SESSION: 00:00</span>
      </div>
    </header>

    <!-- MAIN INTERACTIVE CONTENT -->
    <main style="display: flex; flex-direction: column; gap: 1.5rem;">
      <!-- AI: Generate .hud-panel sections, interactive visualizers, and practice checks here -->
    </main>
  </div>

  <footer class="mono">
    <span>HOST: RASPBERRY PI HTTP SERVER</span>
    <span>MODULE: [MODULE NAME]</span>
  </footer>

  <!-- Shared Navigation & Telemetry -->
  <script src="../../js/site-map.js" defer></script>
  <script src="../../js/hud-core.js" defer></script>
  <script defer>
    // AI: Add vanilla JS for interactive visualizers, sliders, and quizzes here
  </script>
</body>
</html>