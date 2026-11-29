/* app.js — IBM SkillsBuild AI Experiential Learning Lab */

/* ---- Dynamic Chrome Offset Synchronization ---- */
function syncChromeMetrics() {
  var root = document.documentElement;
  var bar = document.getElementById('guardrailBar');
  var header = document.querySelector('.unified-header');
  var hud = document.querySelector('.presenter-hud');

  var barH = bar ? bar.offsetHeight : 30;
  var headerH = header ? header.offsetHeight : 46;
  root.style.setProperty('--guardrail-h', barH + 'px');
  root.style.setProperty('--chrome-offset', (barH + headerH) + 'px');

  if (document.body.classList.contains('presentation-mode') && hud) {
    var hudH = hud.offsetHeight || 34;
    root.style.setProperty('--hud-clearance', (hudH + 16) + 'px');
  } else {
    root.style.setProperty('--hud-clearance', '0px');
  }
}

/* ---- Presentation Mode (persists across tabs via sessionStorage + URL) ---- */
function applyPresentationState(isPresentation) {
  document.body.classList.toggle('presentation-mode', isPresentation);
  try {
    sessionStorage.setItem('ibm_lab_presentation', isPresentation ? '1' : '0');
  } catch (e) {}
  var btn = document.getElementById('presentationBtn');
  if (btn) {
    btn.textContent = isPresentation ? '⛶ Exit Presentation' : '⛶ Presentation View';
    btn.setAttribute('aria-pressed', isPresentation ? 'true' : 'false');
  }
  syncChromeMetrics();
}

function togglePresentation() {
  var nextState = !document.body.classList.contains('presentation-mode');
  applyPresentationState(nextState);
  var url = new URL(window.location.href);
  url.searchParams.set('presentation', nextState ? '1' : '0');
  window.history.replaceState({}, '', url.toString());
}

(function initPresentation() {
  var params = new URLSearchParams(window.location.search);
  var urlParam = params.get('presentation');
  var stored = null;
  try { stored = sessionStorage.getItem('ibm_lab_presentation'); } catch (e) {}
  var shouldEnable = urlParam === '1' || (urlParam !== '0' && stored === '1');
  if (shouldEnable) {
    document.body.classList.add('presentation-mode');
    document.addEventListener('DOMContentLoaded', function() {
      applyPresentationState(true);
    });
  }
})();

/* ---- Lifecycle, ResizeObserver, Collapsibles & Keyboard Shortcuts ---- */
document.addEventListener('DOMContentLoaded', function() {
  syncChromeMetrics();
  window.addEventListener('resize', syncChromeMetrics, { passive: true });

  if (typeof ResizeObserver !== 'undefined') {
    var ro = new ResizeObserver(syncChromeMetrics);
    var bar = document.getElementById('guardrailBar');
    var header = document.querySelector('.unified-header');
    if (bar) ro.observe(bar);
    if (header) ro.observe(header);
  }

  document.querySelectorAll('.collapsible-toggle').forEach(function(btn) {
    btn.addEventListener('click', function() {
      var expanded = this.getAttribute('aria-expanded') === 'true';
      var targetId = this.getAttribute('aria-controls');
      var target   = document.getElementById(targetId);
      if (!target) return;
      if (expanded) {
        this.setAttribute('aria-expanded', 'false');
        target.hidden = true;
        this.textContent = this.textContent.replace('▼', '▶');
      } else {
        this.setAttribute('aria-expanded', 'true');
        target.hidden = false;
        this.textContent = this.textContent.replace('▶', '▼');
      }
    });
  });

  /* Global Keyboard Shortcuts (Presentation View & Navigation) */
  document.addEventListener('keydown', function(e) {
    var tag = (e.target && e.target.tagName) ? e.target.tagName.toLowerCase() : '';
    if (tag === 'input' || tag === 'textarea' || tag === 'select') return;

    if (e.key === 'p' || e.key === 'P') {
      togglePresentation();
    } else if (e.key === 'Escape') {
      var lightbox = document.getElementById('lightboxOverlay');
      if (lightbox && !lightbox.hidden) {
        if (typeof closeLightbox === 'function') closeLightbox();
        return;
      }
      if (document.body.classList.contains('presentation-mode')) {
        togglePresentation();
      }
    }
  });
});
