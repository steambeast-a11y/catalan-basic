// Translation toggles and audio error handling. Everything works without this script (transcripts are visible, audio controls are native).
document.querySelectorAll<HTMLButtonElement>('.toggle-en').forEach((btn) => {
  btn.addEventListener('click', () => {
    const list = btn.closest('.dialogue')?.querySelector('.transcript');
    if (!list) return;
    const hidden = list.classList.toggle('hide-en');
    btn.setAttribute('aria-pressed', String(!hidden));
    btn.textContent = hidden ? 'Show English translation' : 'Hide English translation';
  });
});
document.addEventListener('error', (e) => {
  const t = e.target;
  if (t instanceof HTMLAudioElement) {
    const note = t.parentElement?.querySelector<HTMLElement>('.audio-note');
    if (note) note.hidden = false;
  }
}, true);

// Dialogue tabs (WAI-ARIA tabs pattern, automatic activation). Without JS the panels simply stay stacked.
document.querySelectorAll<HTMLElement>('[data-tabs]').forEach((root, g) => {
  const panels = Array.from(root.querySelectorAll<HTMLElement>(':scope > .dialogue'));
  if (panels.length < 2) return;
  const list = document.createElement('div');
  list.setAttribute('role', 'tablist');
  list.setAttribute('aria-label', root.dataset.label || 'Tabs');
  list.className = 'tablist';
  const tabs = panels.map((panel, i) => {
    const heading = panel.querySelector('h3')!;
    const tab = document.createElement('button');
    tab.type = 'button';
    tab.id = `tab-${g}-${i}`;
    tab.className = 'tab';
    tab.setAttribute('role', 'tab');
    tab.setAttribute('aria-controls', panel.id || (panel.id = `panel-${g}-${i}`));
    const title = heading.querySelector('span[lang]');
    tab.append(`Dialogue ${i + 1}`);
    if (title) { const t = document.createElement('span'); t.lang = 'ca'; t.className = 'tab-title'; t.textContent = title.textContent; tab.append(t); }
    panel.setAttribute('role', 'tabpanel');
    panel.setAttribute('aria-labelledby', tab.id);
    panel.tabIndex = 0;
    list.append(tab);
    return tab;
  });
  const select = (n: number, focus = false) => {
    tabs.forEach((t, i) => {
      const on = i === n;
      t.setAttribute('aria-selected', String(on));
      t.tabIndex = on ? 0 : -1;
      if (!on) panels[i].querySelectorAll('audio').forEach((a) => a.pause());
      panels[i].hidden = !on;
    });
    if (focus) tabs[n].focus();
  };
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => select(i));
    t.addEventListener('keydown', (e) => {
      const k = e.key; let n = -1;
      if (k === 'ArrowRight') n = (i + 1) % tabs.length;
      else if (k === 'ArrowLeft') n = (i - 1 + tabs.length) % tabs.length;
      else if (k === 'Home') n = 0;
      else if (k === 'End') n = tabs.length - 1;
      if (n >= 0) { e.preventDefault(); select(n, true); }
    });
  });
  root.before(list);
  select(0);
});

// Sections menu (narrow screens): the button shows or hides the panel of section links. A disclosure, so focus stays on the button when it opens.
const sectionsBtn = document.getElementById('sections-toggle') as HTMLButtonElement | null;
const sectionsNav = sectionsBtn?.closest<HTMLElement>('.subnav') ?? null;
if (sectionsBtn && sectionsNav) {
  const setOpen = (open: boolean, refocus = false) => {
    sectionsNav.classList.toggle('open', open);
    sectionsBtn.setAttribute('aria-expanded', String(open));
    if (!open && refocus) sectionsBtn.focus();
  };
  const isOpen = () => sectionsBtn.getAttribute('aria-expanded') === 'true';
  sectionsBtn.addEventListener('click', () => setOpen(!isOpen()));
  sectionsNav.addEventListener('keydown', (e) => { if (e.key === 'Escape' && isOpen()) { e.stopPropagation(); setOpen(false, true); } });
  sectionsNav.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => setOpen(false)));
  document.addEventListener('click', (e) => { if (isOpen() && !sectionsNav.contains(e.target as Node)) setOpen(false); });
  window.matchMedia('(min-width: 40.01rem)').addEventListener('change', (e) => { if (e.matches) setOpen(false); });
}

// Mark the section currently in view in the sticky section bar (scroll position, so it also works for the last sections and on small screens).
const subnavLinks = Array.from(document.querySelectorAll<HTMLAnchorElement>('.subnav a'));
if (subnavLinks.length) {
  const targets = subnavLinks.map((a) => ({ a, el: document.getElementById(a.hash.slice(1)) })).filter((t): t is { a: HTMLAnchorElement; el: HTMLElement } => !!t.el);
  let ticking = false;
  const sectionLabel = document.getElementById('sections-current');
  /** Scroll only the bar sideways so the current link is visible. Never scrollIntoView(): it would also scroll the page (scroll-padding) and fight the reader. */
  const revealInBar = (a: HTMLElement) => {
    const bar = a.closest('ul');
    if (!bar || bar.scrollWidth <= bar.clientWidth) return;
    const r = a.getBoundingClientRect(), b = bar.getBoundingClientRect();
    if (r.left < b.left || r.right > b.right) bar.scrollLeft += r.left - b.left - (b.width - r.width) / 2;
  };
  const update = () => {
    ticking = false;
    const line = Math.max(160, window.innerHeight * 0.3);
    const atBottom = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2;
    let current = targets[0];
    for (const t of targets) if (t.el.getBoundingClientRect().top <= line) current = t;
    if (atBottom) current = targets[targets.length - 1];
    for (const t of targets) {
      if (t === current) { if (t.a.getAttribute('aria-current') !== 'location') { t.a.setAttribute('aria-current', 'location'); revealInBar(t.a); if (sectionLabel) sectionLabel.textContent = ' · ' + (t.a.textContent ?? ''); } }
      else t.a.removeAttribute('aria-current');
    }
  };
  const request = () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
  window.addEventListener('scroll', request, { passive: true });
  window.addEventListener('resize', request);
  window.addEventListener('hashchange', request);
  window.addEventListener('scrollend', request);
  window.addEventListener('load', request);
  subnavLinks.forEach((a) => a.addEventListener('click', () => { request(); setTimeout(request, 150); }));
  update();
}

// Click-to-hear: vocabulary rows and phrases play their own clip; alphabet letters play a slice of the main alphabet file.
const status = document.querySelector<HTMLElement>('#audio-status');
const clipCache = new Map<string, HTMLAudioElement>();
let nowPlaying: HTMLElement | null = null;
const base = (document.querySelector('link[rel=icon]') as HTMLLinkElement | null)?.getAttribute('href')?.replace(/favicon\.svg$/, '') ?? '/';

function stopAllClips() {
  clipCache.forEach((a) => a.pause());
  nowPlaying?.classList.remove('playing');
  nowPlaying = null;
}
const SPEAKER = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" focusable="false"><path d="M11 5 6 9H3v6h3l5 4z" fill="currentColor"/><path d="M15.5 8.5a5 5 0 0 1 0 7"/><path d="M18.5 5.5a9 9 0 0 1 0 13"/></svg>';
function wordButton(item: HTMLElement, label: string): HTMLButtonElement | null {
  const w = item.querySelector<HTMLElement>('.w');
  if (!w) return null;
  const btn = document.createElement('button');
  btn.type = 'button';
  btn.className = 'word-btn';
  btn.setAttribute('aria-label', `Play ${label}`);
  btn.append(...Array.from(w.childNodes));
  w.replaceChildren(btn);
  addSpeaker(item);
  return btn;
}
/** Speaker icon at the end of a clickable item (decorative: the whole item and its button both play the clip). */
function addSpeaker(item: HTMLElement) {
  const icon = document.createElement('span');
  icon.className = 'spk';
  icon.setAttribute('aria-hidden', 'true');
  icon.innerHTML = SPEAKER;
  if (item.tagName === 'TR') item.lastElementChild?.prepend(icon); // floated right inside the last cell
  else item.append(icon);
}

document.querySelectorAll<HTMLElement>('[data-audio]').forEach((item) => {
  const file = item.dataset.audio!;
  const label = item.querySelector('.w')?.textContent?.trim() || 'audio';
  if (!wordButton(item, label)) return;
  item.addEventListener('click', () => {
    let a = clipCache.get(file);
    if (!a) {
      a = new Audio(`${base}audio/${file}`);
      a.addEventListener('ended', () => item.classList.remove('playing'));
      a.addEventListener('error', () => { item.classList.remove('playing'); if (status) status.textContent = `Audio for ${label} is not available.`; });
      clipCache.set(file, a);
    }
    document.querySelectorAll<HTMLAudioElement>('audio').forEach((m) => m.pause());
    stopAllClips();
    a.currentTime = 0;
    nowPlaying = item; item.classList.add('playing');
    a.play().catch(() => item.classList.remove('playing'));
  });
});

// Sprite lists: each item plays a slice [data-start, data-end] of the list's main audio file (alphabet, numbers).
document.querySelectorAll<HTMLElement>('[data-sprite]').forEach((list) => {
  const audio = document.querySelector<HTMLAudioElement>(`[data-sprite-audio="${list.dataset.sprite}"] audio`);
  if (!audio) return;
  let stopAt = Infinity;
  const clear = () => list.querySelectorAll('.playing').forEach((e) => e.classList.remove('playing'));
  // 'timeupdate' only fires a few times a second (less when the browser is busy), so a slice could run on into the next item.
  // While a slice plays we also check every animation frame; 'timeupdate' stays as the fallback for background tabs.
  let sliceId = 0;
  const stopIfDone = () => { if (audio.currentTime >= stopAt) { stopAt = Infinity; audio.pause(); return true; } return false; };
  const watch = (id: number) => { if (id !== sliceId || stopAt === Infinity || stopIfDone()) return; requestAnimationFrame(() => watch(id)); };
  audio.addEventListener('timeupdate', stopIfDone);
  audio.addEventListener('ended', () => { stopAt = Infinity; clear(); });
  audio.addEventListener('pause', clear);
  list.querySelectorAll<HTMLElement>('[data-start]').forEach((li) => {
    if (li.tagName === 'TR' || !li.dataset.letter) {
      wordButton(li, li.querySelector('.w')?.textContent?.trim() || 'audio'); // table rows keep their cells
    } else {
      const label = li.dataset.letter!;
      const name = li.querySelector('.w')?.textContent?.trim() || label;
      const btn = document.createElement('button');
      btn.type = 'button'; btn.className = 'word-btn letter-btn';
      btn.setAttribute('aria-label', `Play ${label} ${name}`);
      const b = document.createElement('b'); b.setAttribute('aria-hidden', 'true'); b.textContent = label;
      const n = document.createElement('span'); n.lang = 'ca'; n.textContent = name;
      btn.append(b, ' ', n);
      li.querySelectorAll(':scope > b, :scope > .w').forEach((e) => e.remove());
      li.prepend(btn); // keep any extra info (e.g. IPA) outside the button
      addSpeaker(li);
    }
    li.addEventListener('click', () => {
      stopAllClips();
      document.querySelectorAll<HTMLAudioElement>('audio').forEach((m) => { if (m !== audio) m.pause(); });
      const start = Number(li.dataset.start), end = Number(li.dataset.end);
      const go = () => {
        const id = ++sliceId;
        audio.currentTime = start; stopAt = end;
        clear(); li.classList.add('playing');
        audio.play().catch(() => li.classList.remove('playing'));
        watch(id);
      };
      if (audio.readyState >= 1) go();
      else { audio.addEventListener('loadedmetadata', go, { once: true }); audio.load(); }
    });
  });
});
document.documentElement.dataset.uiReady = '1';
