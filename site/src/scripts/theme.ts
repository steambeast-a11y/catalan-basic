// Light/dark toggle. Default follows the system; an explicit choice is remembered.
const KEY = 'catalan-basic:theme';
const root = document.documentElement;
const btn = document.querySelector<HTMLButtonElement>('#theme-toggle');
const mq = window.matchMedia('(prefers-color-scheme: dark)');
const isDark = () => (root.dataset.theme ? root.dataset.theme === 'dark' : mq.matches);
const sync = () => btn?.setAttribute('aria-checked', String(isDark()));
btn?.addEventListener('click', () => {
  const next = isDark() ? 'light' : 'dark';
  root.dataset.theme = next;
  try { localStorage.setItem(KEY, next); } catch { /* choice just won't persist */ }
  sync();
});
mq.addEventListener?.('change', sync);
sync();
document.documentElement.dataset.themeReady = '1';
