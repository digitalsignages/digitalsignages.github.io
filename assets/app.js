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

  // Product detail image gallery switcher + swipe + fullscreen zoom lightbox
  const mainImg = document.getElementById('pd-main-img');
  const stage = document.getElementById('pd-stage');
  const thumbs = Array.from(document.querySelectorAll('.pd-thumb'));

  if (mainImg && stage) {
    const items = thumbs.length
      ? thumbs.map(btn => ({
          src: btn.dataset.src,
          alt: btn.dataset.alt || mainImg.alt || '',
          scene: btn.dataset.scene === '1',
        }))
      : [{ src: mainImg.src, alt: mainImg.alt || '', scene: false }];

    let currentIdx = 0;

    // Add counter & zoom hint
    const counterEl = document.createElement('span');
    counterEl.className = 'stage-counter';
    const hintEl = document.createElement('span');
    hintEl.className = 'stage-zoom-hint';
    hintEl.textContent = 'Click to zoom';
    stage.appendChild(hintEl);

    let prevStageBtn = null;
    let nextStageBtn = null;
    if (items.length > 1) {
      stage.appendChild(counterEl);
      prevStageBtn = document.createElement('button');
      prevStageBtn.type = 'button';
      prevStageBtn.className = 'stage-nav prev';
      prevStageBtn.setAttribute('aria-label', 'Previous image');
      prevStageBtn.textContent = '‹';
      nextStageBtn = document.createElement('button');
      nextStageBtn.type = 'button';
      nextStageBtn.className = 'stage-nav next';
      nextStageBtn.setAttribute('aria-label', 'Next image');
      nextStageBtn.textContent = '›';
      stage.appendChild(prevStageBtn);
      stage.appendChild(nextStageBtn);
    }

    function setStageIndex(idx) {
      currentIdx = (idx + items.length) % items.length;
      const it = items[currentIdx];
      mainImg.src = it.src;
      mainImg.alt = it.alt;
      stage.classList.toggle('is-scene', it.scene);
      thumbs.forEach((b, i) => b.classList.toggle('active', i === currentIdx));
      if (items.length > 1) {
        counterEl.textContent = `${currentIdx + 1} / ${items.length}`;
      }
    }

    setStageIndex(0);

    thumbs.forEach((btn, idx) => {
      btn.addEventListener('click', () => setStageIndex(idx));
    });
    if (prevStageBtn) {
      prevStageBtn.addEventListener('click', e => {
        e.stopPropagation();
        setStageIndex(currentIdx - 1);
      });
    }
    if (nextStageBtn) {
      nextStageBtn.addEventListener('click', e => {
        e.stopPropagation();
        setStageIndex(currentIdx + 1);
      });
    }

    // Touch swipe on inline stage
    let stageTouchX = 0;
    let stageTouchY = 0;
    let stageSwiped = false;
    stage.addEventListener('touchstart', e => {
      if (e.touches.length === 1) {
        stageTouchX = e.touches[0].clientX;
        stageTouchY = e.touches[0].clientY;
        stageSwiped = false;
      }
    }, { passive: true });
    stage.addEventListener('touchend', e => {
      if (items.length <= 1 || e.changedTouches.length !== 1) return;
      const dx = e.changedTouches[0].clientX - stageTouchX;
      const dy = e.changedTouches[0].clientY - stageTouchY;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.2) {
        stageSwiped = true;
        setStageIndex(currentIdx + (dx < 0 ? 1 : -1));
      }
    }, { passive: true });

    // ---------- Lightbox Modal ----------
    const overlay = document.createElement('div');
    overlay.className = 'lb-overlay';
    overlay.setAttribute('role', 'dialog');
    overlay.setAttribute('aria-modal', 'true');
    overlay.setAttribute('aria-label', 'Image preview');
    overlay.innerHTML = `
      <div class="lb-bar">
        <div class="lb-meta">
          <span class="lb-count" id="lb-count">1 / ${items.length}</span>
          <span class="lb-caption" id="lb-caption"></span>
        </div>
        <div class="lb-controls">
          <button type="button" class="lb-btn" id="lb-zoom-out" title="Zoom out (-)" aria-label="Zoom out">&minus;</button>
          <span class="lb-zoom-val" id="lb-zoom-val">100%</span>
          <button type="button" class="lb-btn" id="lb-zoom-in" title="Zoom in (+)" aria-label="Zoom in">+</button>
          <button type="button" class="lb-btn" id="lb-zoom-reset" title="Reset zoom (0)">1:1</button>
          <button type="button" class="lb-btn" id="lb-close" title="Close (Esc)" aria-label="Close preview">&times;</button>
        </div>
      </div>
      <div class="lb-viewport" id="lb-viewport">
        ${items.length > 1 ? '<button type="button" class="lb-nav prev" id="lb-prev" aria-label="Previous image">‹</button>' : ''}
        <img class="lb-img" id="lb-img" alt="">
        ${items.length > 1 ? '<button type="button" class="lb-nav next" id="lb-next" aria-label="Next image">›</button>' : ''}
      </div>
      ${items.length > 1 ? '<div class="lb-thumbs" id="lb-thumbs"></div>' : ''}
    `;
    document.body.appendChild(overlay);

    const lbImg = overlay.querySelector('#lb-img');
    const lbViewport = overlay.querySelector('#lb-viewport');
    const lbCount = overlay.querySelector('#lb-count');
    const lbCaption = overlay.querySelector('#lb-caption');
    const lbZoomVal = overlay.querySelector('#lb-zoom-val');
    const lbThumbsWrap = overlay.querySelector('#lb-thumbs');
    const lbThumbBtns = [];

    if (lbThumbsWrap) {
      items.forEach((it, idx) => {
        const b = document.createElement('button');
        b.type = 'button';
        b.className = 'lb-thumb';
        b.setAttribute('aria-label', `Preview image ${idx + 1}`);
        const im = document.createElement('img');
        im.src = it.src;
        im.alt = it.alt;
        b.appendChild(im);
        b.addEventListener('click', () => goLb(idx));
        lbThumbsWrap.appendChild(b);
        lbThumbBtns.push(b);
      });
    }

    let scale = 1;
    let panX = 0;
    let panY = 0;
    let lbOpen = false;

    function applyTransform() {
      lbImg.style.transform = `translate(${panX}px, ${panY}px) scale(${scale})`;
      lbZoomVal.textContent = `${Math.round(scale * 100)}%`;
      lbImg.classList.toggle('zoomed', scale > 1.01);
    }

    function setZoom(nextScale) {
      scale = Math.min(4, Math.max(0.5, nextScale));
      if (scale <= 1.01) {
        panX = 0;
        panY = 0;
      }
      applyTransform();
    }

    function goLb(idx) {
      setStageIndex(idx);
      const it = items[currentIdx];
      lbImg.src = it.src;
      lbImg.alt = it.alt;
      lbCount.textContent = `${currentIdx + 1} / ${items.length}`;
      lbCaption.textContent = it.alt;
      lbThumbBtns.forEach((b, i) => b.classList.toggle('active', i === currentIdx));
      scale = 1;
      panX = 0;
      panY = 0;
      applyTransform();
    }

    function openLb(idx) {
      lbOpen = true;
      overlay.classList.add('open');
      document.body.style.overflow = 'hidden';
      goLb(idx);
    }

    function closeLb() {
      lbOpen = false;
      overlay.classList.remove('open');
      document.body.style.overflow = '';
    }

    stage.addEventListener('click', () => {
      if (stageSwiped) {
        stageSwiped = false;
        return;
      }
      openLb(currentIdx);
    });

    // Clicking scene gallery images below specs opens the matching lightbox slide
    document.querySelectorAll('.scene-fig img').forEach(imgEl => {
      imgEl.addEventListener('click', () => {
        const src = imgEl.getAttribute('src');
        const idx = items.findIndex(it => it.src === src);
        openLb(idx >= 0 ? idx : 0);
      });
    });

    overlay.querySelector('#lb-close').addEventListener('click', closeLb);
    overlay.querySelector('#lb-zoom-in').addEventListener('click', () => setZoom(scale + 0.5));
    overlay.querySelector('#lb-zoom-out').addEventListener('click', () => setZoom(scale - 0.5));
    overlay.querySelector('#lb-zoom-reset').addEventListener('click', () => setZoom(1));

    const lbPrev = overlay.querySelector('#lb-prev');
    const lbNext = overlay.querySelector('#lb-next');
    if (lbPrev) lbPrev.addEventListener('click', e => { e.stopPropagation(); goLb(currentIdx - 1); });
    if (lbNext) lbNext.addEventListener('click', e => { e.stopPropagation(); goLb(currentIdx + 1); });

    // Close on backdrop click
    lbViewport.addEventListener('click', e => {
      if (e.target === lbViewport) closeLb();
    });

    // Double click image to toggle zoom
    lbImg.addEventListener('dblclick', e => {
      e.preventDefault();
      setZoom(scale > 1.2 ? 1 : 2);
    });

    // Mouse wheel zoom
    lbViewport.addEventListener('wheel', e => {
      if (!lbOpen) return;
      e.preventDefault();
      setZoom(scale + (e.deltaY < 0 ? 0.25 : -0.25));
    }, { passive: false });

    // Mouse drag to pan when zoomed
    let dragging = false;
    let dragStartX = 0;
    let dragStartY = 0;
    let panStartX = 0;
    let panStartY = 0;
    lbImg.addEventListener('mousedown', e => {
      if (scale <= 1.01) return;
      dragging = true;
      dragStartX = e.clientX;
      dragStartY = e.clientY;
      panStartX = panX;
      panStartY = panY;
      lbImg.classList.add('dragging');
      e.preventDefault();
    });
    window.addEventListener('mousemove', e => {
      if (!dragging) return;
      panX = panStartX + (e.clientX - dragStartX);
      panY = panStartY + (e.clientY - dragStartY);
      applyTransform();
    });
    window.addEventListener('mouseup', () => {
      if (!dragging) return;
      dragging = false;
      lbImg.classList.remove('dragging');
    });

    // Touch pinch-to-zoom, pan when zoomed, and swipe when at 100%
    let touchMode = '';
    let tStartX = 0;
    let tStartY = 0;
    let tPanX = 0;
    let tPanY = 0;
    let pinchStartDist = 0;
    let pinchStartScale = 1;

    function touchDist(t1, t2) {
      return Math.hypot(t2.clientX - t1.clientX, t2.clientY - t1.clientY);
    }

    lbViewport.addEventListener('touchstart', e => {
      if (e.touches.length === 2) {
        touchMode = 'pinch';
        pinchStartDist = touchDist(e.touches[0], e.touches[1]);
        pinchStartScale = scale;
      } else if (e.touches.length === 1) {
        tStartX = e.touches[0].clientX;
        tStartY = e.touches[0].clientY;
        tPanX = panX;
        tPanY = panY;
        touchMode = scale > 1.01 ? 'pan' : 'swipe';
        if (touchMode === 'pan') lbImg.classList.add('dragging');
      }
    }, { passive: true });

    lbViewport.addEventListener('touchmove', e => {
      if (touchMode === 'pinch' && e.touches.length === 2) {
        const d = touchDist(e.touches[0], e.touches[1]);
        if (pinchStartDist > 0) setZoom(pinchStartScale * (d / pinchStartDist));
      } else if (touchMode === 'pan' && e.touches.length === 1) {
        panX = tPanX + (e.touches[0].clientX - tStartX);
        panY = tPanY + (e.touches[0].clientY - tStartY);
        applyTransform();
      }
    }, { passive: true });

    lbViewport.addEventListener('touchend', e => {
      lbImg.classList.remove('dragging');
      if (touchMode === 'swipe' && items.length > 1 && e.changedTouches.length === 1) {
        const dx = e.changedTouches[0].clientX - tStartX;
        const dy = e.changedTouches[0].clientY - tStartY;
        if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy) * 1.2) {
          goLb(currentIdx + (dx < 0 ? 1 : -1));
        }
      }
      touchMode = '';
    }, { passive: true });

    // Keyboard shortcuts
    window.addEventListener('keydown', e => {
      if (!lbOpen) return;
      if (e.key === 'Escape') closeLb();
      else if (e.key === 'ArrowLeft' && items.length > 1) goLb(currentIdx - 1);
      else if (e.key === 'ArrowRight' && items.length > 1) goLb(currentIdx + 1);
      else if (e.key === '+' || e.key === '=') setZoom(scale + 0.5);
      else if (e.key === '-') setZoom(scale - 0.5);
      else if (e.key === '0') setZoom(1);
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
