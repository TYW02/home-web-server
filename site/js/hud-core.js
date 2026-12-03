// js/hud-core.js
// Handles telemetry clock, top navigation injection, and the Ctrl+K Quick-Jump Palette.

document.addEventListener('DOMContentLoaded', () => {
  // Determine relative prefix ("" for root, "../" for subfolders)
  const rootPrefix = document.body.dataset.root || '';

  // 1. Telemetry Clock & Session Counter
  const clockReadout = document.getElementById('clockReadout');
  const sessionReadout = document.getElementById('sessionReadout');
  const bootTimestamp = Date.now();

  function updateHUD() {
    if (clockReadout) {
      const now = new Date();
      clockReadout.textContent = `SYS_TIME: ${now.toTimeString().split(' ')[0]}`;
    }
    if (sessionReadout) {
      const diff = Math.floor((Date.now() - bootTimestamp) / 1000);
      const mins = String(Math.floor(diff / 60)).padStart(2, '0');
      const secs = String(diff % 60).padStart(2, '0');
      sessionReadout.textContent = `SESSION: ${mins}:${secs}`;
    }
  }

  if (clockReadout || sessionReadout) {
    updateHUD();
    setInterval(updateHUD, 1000);
  }

  // 2. Inject Top Nav Controls (Directory Link + Ctrl+K Trigger)
  const topBar = document.querySelector('.top-bar');
  if (topBar) {
    const navControls = document.createElement('div');
    navControls.className = 'hud-nav-controls';
    navControls.innerHTML = `
      <a href="${rootPrefix}index.html" class="nav-link">[HOME]</a>
      <a href="${rootPrefix}directory.html" class="nav-link">[DIRECTORY]</a>
      <button type="button" id="openPaletteBtn" class="palette-trigger mono" title="Quick Jump (Ctrl+K or /)">
        <span>JUMP</span>
        <kbd>CTRL+K</kbd>
      </button>
    `;
    topBar.appendChild(navControls);
  }

  // 3. Build & Inject Quick-Jump Command Palette (requires SITE_MAP)
  if (typeof SITE_MAP === 'undefined') return;

  const allPages = SITE_MAP.flatMap(group => {
    const directPages = (group.pages || []).map(page => ({
      ...page,
      folder: group.folder
    }));

    const nestedPages = (group.subfolders || []).flatMap(sub =>
      (sub.pages || []).map(page => ({
        ...page,
        folder: `${group.folder} > ${sub.name}/`
      }))
    );

    return [...directPages, ...nestedPages];
  });

  const modal = document.createElement('div');
  modal.id = 'quickJumpModal';
  modal.className = 'palette-backdrop hidden';
  modal.innerHTML = `
    <div class="palette-box hud-panel mono" role="dialog" aria-modal="true" aria-label="Quick Page Jump">
      <div class="palette-header">
        <span>// QUICK_JUMP_NAVIGATOR</span>
        <span>[ESC TO CLOSE]</span>
      </div>
      <div class="palette-input-wrap">
        <span class="prompt-symbol">&gt;</span>
        <input type="text" id="paletteSearch" placeholder="Type page name, folder, or tag..." autocomplete="off" />
      </div>
      <ul id="paletteResults" class="palette-results"></ul>
      <div class="palette-footer">
        <span>↑↓ NAVIGATE</span>
        <span>ENTER TO JUMP</span>
      </div>
    </div>
  `;
  document.body.appendChild(modal);

  const searchInput = document.getElementById('paletteSearch');
  const resultsList = document.getElementById('paletteResults');
  const openBtn = document.getElementById('openPaletteBtn');
  let selectedIndex = 0;
  let filteredPages = [...allPages];

  function renderResults() {
    resultsList.innerHTML = '';
    if (filteredPages.length === 0) {
      resultsList.innerHTML = `<li class="palette-empty">NO MATCHING NODES FOUND</li>`;
      return;
    }

    filteredPages.forEach((item, idx) => {
      const li = document.createElement('li');
      li.className = `palette-item ${idx === selectedIndex ? 'selected' : ''}`;
      li.innerHTML = `
        <div class="palette-item-main">
          <span class="palette-tag">[${item.tag}]</span>
          <span class="palette-name">${item.name}</span>
        </div>
        <span class="palette-path">${item.path}</span>
      `;
      li.addEventListener('click', () => {
        window.location.href = rootPrefix + item.path;
      });
      li.addEventListener('mouseenter', () => {
        selectedIndex = idx;
        updateSelection();
      });
      resultsList.appendChild(li);
    });
  }

  function updateSelection() {
    const items = resultsList.querySelectorAll('.palette-item');
    items.forEach((el, idx) => {
      el.classList.toggle('selected', idx === selectedIndex);
    });
  }

  function openPalette() {
    modal.classList.remove('hidden');
    searchInput.value = '';
    filteredPages = [...allPages];
    selectedIndex = 0;
    renderResults();
    searchInput.focus();
  }

  function closePalette() {
    modal.classList.add('hidden');
  }

  if (openBtn) openBtn.addEventListener('click', openPalette);

  modal.addEventListener('click', (e) => {
    if (e.target === modal) closePalette();
  });

  searchInput.addEventListener('input', () => {
    const q = searchInput.value.trim().toLowerCase();
    filteredPages = allPages.filter(p =>
      p.name.toLowerCase().includes(q) ||
      p.path.toLowerCase().includes(q) ||
      p.tag.toLowerCase().includes(q) ||
      p.folder.toLowerCase().includes(q)
    );
    selectedIndex = 0;
    renderResults();
  });

  searchInput.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowDown') {
      e.preventDefault();
      selectedIndex = (selectedIndex + 1) % Math.max(filteredPages.length, 1);
      updateSelection();
    } else if (e.key === 'ArrowUp') {
      e.preventDefault();
      selectedIndex = (selectedIndex - 1 + filteredPages.length) % Math.max(filteredPages.length, 1);
      updateSelection();
    } else if (e.key === 'Enter' && filteredPages[selectedIndex]) {
      e.preventDefault();
      window.location.href = rootPrefix + filteredPages[selectedIndex].path;
    }
  });

  // Global Keyboard Shortcuts: Ctrl+K, Cmd+K, or '/' (when not typing in an input)
  document.addEventListener('keydown', (e) => {
    const tag = document.activeElement.tagName;
    const isTyping = tag === 'INPUT' || tag === 'TEXTAREA';

    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      modal.classList.contains('hidden') ? openPalette() : closePalette();
    } else if (!isTyping && e.key === '/') {
      e.preventDefault();
      openPalette();
    } else if (e.key === 'Escape' && !modal.classList.contains('hidden')) {
      closePalette();
    }
  });
});