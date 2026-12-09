'use strict';
(() => {
  const root = document.documentElement;
  const key = 'finance-club-theme';
  const system = window.matchMedia('(prefers-color-scheme: dark)');
  let saved = null;
  try { saved = localStorage.getItem(key); } catch {}
  if (saved !== 'light' && saved !== 'dark') saved = null;
  const apply = theme => {
    root.dataset.theme = theme;
    root.style.colorScheme = theme;
    const button = document.querySelector('#theme-toggle');
    if (button) {
      button.hidden = false;
      button.setAttribute('aria-pressed', String(theme === 'dark'));
      button.title = theme === 'dark' ? 'Switch to light mode' : 'Switch to dark mode';
    }
  };
  apply(saved || (system.matches ? 'dark' : 'light'));
  document.addEventListener('DOMContentLoaded', () => {
    apply(root.dataset.theme);
    document.querySelector('#theme-toggle')?.addEventListener('click', () => {
      saved = root.dataset.theme === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem(key, saved); } catch {}
      apply(saved);
    });
  });
  system.addEventListener('change', event => {
    if (!saved) apply(event.matches ? 'dark' : 'light');
  });
  window.addEventListener('storage', event => {
    if (event.key !== key && event.key !== null) return;
    saved = event.newValue === 'dark' || event.newValue === 'light' ? event.newValue : null;
    apply(saved || (system.matches ? 'dark' : 'light'));
  });
})();
