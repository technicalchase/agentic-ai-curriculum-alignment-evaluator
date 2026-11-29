/* app.js — IBM SkillsBuild AI Experiential Learning Lab */

/* ---- Presentation Mode ---- */
function togglePresentation() {
  var body = document.body;
  var isPresentation = body.classList.toggle('presentation-mode');
  var btn = document.getElementById('presentationBtn');
  if (btn) {
    btn.textContent = isPresentation ? '⛶ Exit Presentation View' : '⛶ Enter Presentation View';
  }
  // Persist in URL param without full reload
  var url = new URL(window.location.href);
  url.searchParams.set('presentation', isPresentation ? '1' : '0');
  window.history.replaceState({}, '', url.toString());
}

/* Initialise presentation mode from URL on load */
(function() {
  var params = new URLSearchParams(window.location.search);
  if (params.get('presentation') === '1') {
    document.body.classList.add('presentation-mode');
  }
})();

/* ---- Collapsible toggle ---- */
document.addEventListener('DOMContentLoaded', function() {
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
});

/* ---- Keyboard shortcut: Escape closes lightbox ---- */
/* (also handled inline in visual_frameworks.html — harmless double binding) */
