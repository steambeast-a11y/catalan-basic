// Self-marking exercises. Markup is rendered at build time; this only adds checking and feedback.
// One key per unit page: every unit numbers its exercises e1, e2, ... so a shared key would mix units up.
const KEY = `catalan-basic:progress:${location.pathname.replace(/\/+$/, '').split('/').pop()}`;

function loadProgress(): Record<string, boolean> {
  try { return JSON.parse(localStorage.getItem(KEY) || '{}'); } catch { return {}; }
}
function saveProgress(p: Record<string, boolean>) {
  try { localStorage.setItem(KEY, JSON.stringify(p)); } catch { /* storage unavailable: progress is simply not saved */ }
}

export function normalise(s: string): string {
  return s.normalize('NFC').toLowerCase().replace(/[‘’ʼ]/g, "'").replace(/[·•⋅]/g, '·').replace(/\s+/g, ' ').trim();
}
const stripAccents = (s: string) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').normalize('NFC');

const progress = loadProgress();
const scoreEl = document.querySelector<HTMLElement>('#score');
const graded = Array.from(document.querySelectorAll<HTMLElement>('.exercise[data-id]:not(.quick-check)'));

function updateScore() {
  if (!scoreEl) return;
  const ids = graded.map((g) => g.dataset.id!);
  const done = ids.filter((id) => progress[id]).length;
  scoreEl.textContent = `${done} of ${ids.length} correct`;
}

function show(ex: HTMLElement, ok: boolean, msg: string) {
  const fb = ex.querySelector<HTMLElement>('.feedback');
  if (!fb) return;
  fb.textContent = (ok ? 'Correct. ' : 'Not quite. ') + msg;
  fb.className = 'feedback ' + (ok ? 'ok' : 'bad');
  const id = ex.dataset.id!;
  if (ok) { progress[id] = true; saveProgress(progress); }
  updateScore();
}

function check(ex: HTMLElement) {
  const type = ex.dataset.type;
  const explain = ex.dataset.explain || '';
  if (type === 'choice') {
    const picked = ex.querySelector<HTMLInputElement>('input[type=radio]:checked');
    if (!picked) { show(ex, false, 'Choose an answer first.'); return; }
    const ok = Number(picked.value) === Number(ex.dataset.answer);
    show(ex, ok, ok ? explain : 'Try again, or listen again for a clue.');
  } else if (type === 'gap') {
    const input = ex.querySelector<HTMLInputElement>('input[type=text]')!;
    const answers: string[] = JSON.parse(ex.dataset.answers || '[]');
    const typed = normalise(input.value);
    if (!typed) { show(ex, false, 'Type your answer first.'); return; }
    const exact = answers.some((a) => normalise(a) === typed);
    const loose = answers.some((a) => stripAccents(normalise(a)) === stripAccents(typed));
    if (exact) show(ex, true, explain);
    else if (loose) show(ex, true, `${explain} Remember the accent: ${answers[0]}.`);
    else show(ex, false, 'Check the verb form and try again.');
  } else if (type === 'match') {
    const selects = Array.from(ex.querySelectorAll<HTMLSelectElement>('select'));
    if (selects.some((s) => !s.value)) { show(ex, false, 'Choose an answer for every row.'); return; }
    const wrong = selects.filter((s) => s.value !== s.dataset.correct);
    wrong.forEach((s) => s.setAttribute('aria-invalid', 'true'));
    selects.filter((s) => !wrong.includes(s)).forEach((s) => s.removeAttribute('aria-invalid'));
    const names = wrong.map((s) => s.dataset.label).join(', ');
    show(ex, wrong.length === 0, wrong.length === 0 ? explain : `Check: ${names}.`);
  }
}

for (const ex of document.querySelectorAll<HTMLElement>('.exercise[data-type]')) {
  ex.querySelector('button.check')?.addEventListener('click', () => check(ex));
  ex.querySelector('input[type=text]')?.addEventListener('keydown', (e) => {
    if ((e as KeyboardEvent).key === 'Enter') { e.preventDefault(); check(ex); }
  });
}
document.querySelector('#reset')?.addEventListener('click', () => {
  for (const k of Object.keys(progress)) delete progress[k];
  saveProgress(progress);
  document.querySelectorAll<HTMLElement>('.exercise').forEach((ex) => {
    ex.querySelectorAll<HTMLInputElement>('input[type=radio]').forEach((r) => (r.checked = false));
    ex.querySelectorAll<HTMLInputElement>('input[type=text]').forEach((i) => (i.value = ''));
    ex.querySelectorAll<HTMLSelectElement>('select').forEach((s) => { s.value = ''; s.removeAttribute('aria-invalid'); });
    const fb = ex.querySelector<HTMLElement>('.feedback'); if (fb) { fb.textContent = ''; fb.className = 'feedback'; }
  });
  updateScore();
});
// Restore previously correct answers' status line
graded.forEach((g) => { if (progress[g.dataset.id!]) { const fb = g.querySelector<HTMLElement>('.feedback'); if (fb) { fb.textContent = 'Completed earlier.'; fb.className = 'feedback ok'; } } });
updateScore();
document.documentElement.dataset.exercisesReady = '1';
