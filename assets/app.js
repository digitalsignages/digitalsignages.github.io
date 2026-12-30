(function () {
  // Mobile nav toggle
  const header = document.querySelector('.site-header');
  const toggle = document.querySelector('.nav-toggle');
  if (header && toggle) {
    toggle.addEventListener('click', () => {
      const open = header.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
    });
  }

  // Product detail image gallery switcher
  const mainImg = document.getElementById('pd-main-img');
  const stage = document.getElementById('pd-stage');
  const thumbs = document.querySelectorAll('.pd-thumb');
  if (mainImg && thumbs.length) {
    thumbs.forEach(btn => {
      btn.addEventListener('click', () => {
        const src = btn.dataset.src;
        const alt = btn.dataset.alt || '';
        const isScene = btn.dataset.scene === '1';
        if (src) {
          mainImg.src = src;
          mainImg.alt = alt;
          if (stage) stage.classList.toggle('is-scene', isScene);
          thumbs.forEach(b => b.classList.remove('active'));
          btn.classList.add('active');
        }
      });
    });
  }

  // Mobile filter drawer controls
  const sidebar = document.getElementById('filter-sidebar');
  const backdrop = document.getElementById('sidebar-backdrop');
  const openBtn = document.getElementById('mobile-filter-open');
  const closeBtn = document.getElementById('sidebar-close');
  function setDrawer(open) {
    if (!sidebar) return;
    sidebar.classList.toggle('open', open);
    if (backdrop) backdrop.classList.toggle('open', open);
    document.body.style.overflow = open ? 'hidden' : '';
  }
  if (openBtn) openBtn.addEventListener('click', () => setDrawer(true));
  if (closeBtn) closeBtn.addEventListener('click', () => setDrawer(false));
  if (backdrop) backdrop.addEventListener('click', () => setDrawer(false));

  // Multi-dimensional catalog facet filtering (Plan A)
  const grid = document.getElementById('catalog-grid');
  if (grid) {
    const cards = Array.from(grid.querySelectorAll('.product-card'));
    const searchInput = document.getElementById('catalog-search');
    const sizeChecks = Array.from(document.querySelectorAll('input[data-filter="size"]'));
    const featChecks = Array.from(document.querySelectorAll('input[data-filter="feat"]'));
    const chipChecks = Array.from(document.querySelectorAll('input[data-filter="chip"]'));
    const countEl = document.getElementById('catalog-count');
    const emptyEl = document.getElementById('catalog-empty');
    const chipsBar = document.getElementById('active-chips');

    const params = new URLSearchParams(window.location.search);
    if (searchInput && params.get('q')) searchInput.value = params.get('q');

    function selected(inputs) {
      return inputs.filter(el => el.checked).map(el => el.value);
    }

    function renderChips(selSizes, selFeats, selChips, q) {
      if (!chipsBar) return;
      const items = [];
      if (q) items.push({ label: `"${q}"`, clear: () => { if (searchInput) searchInput.value = ''; } });
      sizeChecks.forEach(el => {
        if (el.checked) items.push({ label: el.dataset.label || el.value, clear: () => { el.checked = false; } });
      });
      featChecks.forEach(el => {
        if (el.checked) items.push({ label: el.dataset.label || el.value, clear: () => { el.checked = false; } });
      });
      chipChecks.forEach(el => {
        if (el.checked) items.push({ label: el.dataset.label || el.value, clear: () => { el.checked = false; } });
      });

      chipsBar.innerHTML = '';
      if (!items.length) return;
      items.forEach(it => {
        const span = document.createElement('span');
        span.className = 'active-chip';
        span.textContent = it.label + ' ';
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.setAttribute('aria-label', 'Remove filter ' + it.label);
        btn.textContent = '×';
        btn.addEventListener('click', () => { it.clear(); applyFilters(); });
        span.appendChild(btn);
        chipsBar.appendChild(span);
      });
      const reset = document.createElement('button');
      reset.type = 'button';
      reset.className = 'clear-all-btn';
      reset.textContent = 'Clear all';
      reset.addEventListener('click', () => {
        if (searchInput) searchInput.value = '';
        [...sizeChecks, ...featChecks, ...chipChecks].forEach(el => { el.checked = false; });
        applyFilters();
      });
      chipsBar.appendChild(reset);
    }

    function applyFilters() {
      const q = (searchInput ? searchInput.value : '').trim().toLowerCase();
      const selSizes = selected(sizeChecks);
      const selFeats = selected(featChecks);
      const selChips = selected(chipChecks);
      let visible = 0;

      cards.forEach(card => {
        const sizes = (card.dataset.sizes || '').split(',').map(Number).filter(Boolean);
        const feats = (card.dataset.feats || '').split(',').filter(Boolean);
        const chips = (card.dataset.chips || '').split(',').filter(Boolean);
        const text = (card.dataset.search || '').toLowerCase();

        let ok = true;
        if (selSizes.length) {
          ok = selSizes.some(b => {
            if (b === 'small') return sizes.some(s => s <= 11.5);
            if (b === 'medium') return sizes.some(s => s > 11.5 && s <= 22);
            if (b === 'large') return sizes.some(s => s > 22);
            return false;
          });
        }
        if (ok && selFeats.length) {
          ok = selFeats.every(f => feats.includes(f));
        }
        if (ok && selChips.length) {
          ok = selChips.some(c => chips.includes(c));
        }
        if (ok && q && !text.includes(q)) ok = false;

        card.style.display = ok ? '' : 'none';
        if (ok) visible++;
      });

      if (countEl) {
        countEl.textContent = `Showing ${visible} of ${cards.length} product${cards.length === 1 ? '' : 's'}`;
      }
      if (emptyEl) {
        emptyEl.style.display = visible === 0 ? 'block' : 'none';
      }
      renderChips(selSizes, selFeats, selChips, q);
    }

    if (searchInput) searchInput.addEventListener('input', applyFilters);
    [...sizeChecks, ...featChecks, ...chipChecks].forEach(el => el.addEventListener('change', applyFilters));
    applyFilters();
  }
})();
