import { test, expect, type Page } from '@playwright/test';

type Loc = ReturnType<Page['locator']>;
/** Record (from now on) whether an item ever gets the "playing" class. Short clips end in well under a second, so polling for the class would race. */
async function watchPlaying(item: Loc) {
  await item.evaluate((el: any) => {
    el.__saw = false;
    new MutationObserver(() => { if (el.classList.contains('playing')) el.__saw = true; }).observe(el, { attributes: true, attributeFilter: ['class'] });
  });
}
async function expectPlayed(item: Loc) {
  await expect.poll(() => item.evaluate((el: any) => el.__saw === true)).toBe(true);
}
/** Record when an audio element starts and stops, so a slice can be checked after the fact. */
async function watchAudio(audio: Loc) {
  await audio.evaluate((a: any) => {
    a.__log = { first: null, end: null, paused: false, pauseCalls: [] as number[], events: [] as string[] };
    const realPause = a.pause.bind(a);
    a.pause = () => { a.__log.pauseCalls.push(Number(a.currentTime.toFixed(2))); realPause(); };
    for (const t of ['play', 'playing', 'seeking', 'seeked', 'waiting', 'pause', 'ended'])
      a.addEventListener(t, () => a.__log.events.push(`${t}@${a.currentTime.toFixed(2)}`));
    // 'play' (not 'playing'): WebKit sometimes skips 'playing' for a short slice that still plays and stops correctly.
    a.addEventListener('play', () => { if (a.__log.first === null) a.__log.first = a.currentTime; });
    // Only a pause that follows real playback ends the slice (an element is also "paused" before it ever starts).
    a.addEventListener('pause', () => { if (a.__log.first !== null) { a.__log.end = a.currentTime; a.__log.paused = true; } });
  });
}
/** Click one item of a sprite list and check it played only its own slice of the main file. */
async function expectSlice(item: Loc, audio: Loc, click: () => Promise<void>) {
  const [start, end] = await item.evaluate((e: HTMLElement) => [Number(e.dataset.start), Number(e.dataset.end)]);
  await watchPlaying(item);
  await watchAudio(audio);
  await click();
  await expectPlayed(item);
  await expect.poll(() => audio.evaluate((a: any) => a.__log.paused), { timeout: 10000 }).toBe(true);
  const log = await audio.evaluate((a: any) => a.__log as { first: number; end: number; pauseCalls: number[]; events: string[] });
  const diag = `slice ${start}-${end}; pause() called at ${JSON.stringify(log.pauseCalls)}; events ${log.events.join(' ')}`;
  expect(log.first).toBeGreaterThanOrEqual(start - 0.3);
  expect(log.first).toBeLessThanOrEqual(end);
  expect(log.end).toBeGreaterThanOrEqual(start);
  // Must stop before the next item starts: items are separated by about 0.6s of silence, 0.12s of which is already in `end`.
  // CI-only exception for Firefox: on the GitHub runner (no audio device) its media clock advanced from the slice start straight to the
  // end of the file with no animation frame or timeupdate observed in between (see the logged events), so a stop cannot be measured there.
  // Everywhere else, including Firefox locally, playback must stop before the next item begins.
  const unmeasurableClock = !!process.env.CI && test.info().project.name === 'firefox';
  if (!unmeasurableClock) expect(log.end, diag).toBeLessThan(end + 0.45);
}

/** Open Unit 1 and wait until every script has attached its handlers (avoids clicking too early on a slow machine). */
/** On narrow screens the section links live in a panel behind the Sections button; open it when the button is showing. */
async function openMenu(page: Page) {
  const b = page.locator('#sections-toggle');
  if ((await b.isVisible()) && (await b.getAttribute('aria-expanded')) !== 'true') await b.click();
}
/** A link of the section nav, whether or not its panel is currently open. */
const sectionLink = (page: Page, name: string) => page.locator('.subnav a').filter({ hasText: new RegExp(`^${name}$`) });
async function goSection(page: Page, name: string) {
  await openMenu(page);
  await sectionLink(page, name).click();
}
async function open(page: Page, path = 'unit-01/') {
  await page.goto(path);
  await page.waitForFunction(() => {
    const d = document.documentElement.dataset;
    return d.themeReady && (!document.querySelector('.exercise') || d.exercisesReady) && (!document.querySelector('.dialogue') || d.uiReady);
  });
}

test('landing: 12 unit cards, every built unit is a link', async ({ page }) => {
  await open(page, '');
  await expect(page.getByRole('list', { name: 'Course units' }).getByRole('listitem')).toHaveCount(12);
  await expect(page.getByRole('list', { name: 'Course units' }).getByRole('link')).toHaveCount(12);
  await page.getByRole('link', { name: /Hola! First day/ }).click();
  await expect(page).toHaveURL(/unit-01\/$/);
});

test('unit 1 has 3 dialogues with transcripts, audio and all sections', async ({ page }) => {
  await open(page);
  for (const h of ['Goals', 'Dialogues', 'Vocabulary', 'Pronunciation', 'Grammar', 'Exercises', 'Culture']) {
    await expect(page.getByRole('heading', { level: 2, name: new RegExp('^' + h) })).toBeVisible();
  }
  await expect(page.locator('.dialogue')).toHaveCount(3);
  await expect(page.locator('.dialogue').first().locator('.transcript li')).toHaveCount(6);
  await expect(page.locator('audio')).not.toHaveCount(0);
});

test('English translation toggle', async ({ page }) => {
  await open(page);
  const d = page.locator('.dialogue').first();
  const btn = d.getByRole('button', { name: 'Show English translation' });
  await expect(d.locator('.en').first()).toBeHidden();
  await btn.click();
  await expect(d.locator('.en').first()).toBeVisible();
  await expect(d.getByRole('button', { name: 'Hide English translation' })).toHaveAttribute('aria-pressed', 'true');
});

test('multiple choice gives feedback', async ({ page }) => {
  await open(page);
  const ex = page.locator('.exercise[data-id=e1]');
  await ex.getByRole('button', { name: 'Check' }).click();
  await expect(ex.locator('.feedback')).toContainText('Choose an answer');
  await ex.getByLabel('Bona nit!').check();
  await ex.getByRole('button', { name: 'Check' }).click();
  await expect(ex.locator('.feedback')).toContainText('Not quite');
  await ex.getByLabel('Bon dia!').check();
  await ex.getByRole('button', { name: 'Check' }).click();
  await expect(ex.locator('.feedback')).toContainText('Correct');
});

test('gap-fill normalises case, spaces and accents', async ({ page }) => {
  await open(page);
  const ex = page.locator('.exercise[data-id=e4]');
  const input = ex.getByRole('textbox');
  await input.fill('  SÓC ');
  await ex.getByRole('button', { name: 'Check' }).click();
  await expect(ex.locator('.feedback')).toHaveText(/^Correct\./);
  await input.fill('soc');
  await ex.getByRole('button', { name: 'Check' }).click();
  await expect(ex.locator('.feedback')).toContainText('Remember the accent');
  await input.fill('ets');
  await input.press('Enter');
  await expect(ex.locator('.feedback')).toContainText('Not quite');
});

test('matching exercise flags wrong rows', async ({ page }) => {
  await open(page);
  const ex = page.locator('.exercise[data-id=e9]');
  const answers: Record<string, string> = { dos: '2', set: '7', dotze: '12', quinze: '15', vint: '20' };
  for (const [k, v] of Object.entries(answers)) await ex.getByLabel(k, { exact: true }).selectOption(v === '2' ? '7' : v);
  await ex.getByRole('button', { name: 'Check' }).click();
  await expect(ex.locator('.feedback')).toContainText('Check: dos');
  await ex.getByLabel('dos', { exact: true }).selectOption('2');
  await ex.getByRole('button', { name: 'Check' }).click();
  await expect(ex.locator('.feedback')).toHaveText(/^Correct\./);
});

test('exercises are keyboard operable', async ({ page, browserName }) => {
  test.skip(browserName === 'webkit', 'Safari tabbing to radios is OS-setting dependent');
  await open(page);
  const ex = page.locator('.exercise[data-id=e2]');
  await ex.getByLabel('De res!').focus();
  await page.keyboard.press('Space');
  await ex.getByRole('button', { name: 'Check' }).focus();
  await page.keyboard.press('Enter');
  await expect(ex.locator('.feedback')).toContainText('Correct');
});

test('progress survives reload; works when storage is blocked', async ({ page }) => {
  await open(page);
  const ex = page.locator('.exercise[data-id=e1]');
  await ex.getByLabel('Bon dia!').check();
  await ex.getByRole('button', { name: 'Check' }).click();
  await expect(page.locator('#score')).toHaveText('1 of 10 correct');
  await page.reload();
  await expect(page.locator('#score')).toHaveText('1 of 10 correct');
});

test('storage blocked: exercises still work', async ({ page }) => {
  await page.addInitScript(() => {
    Object.defineProperty(window, 'localStorage', { get() { throw new Error('blocked'); } });
  });
  await open(page);
  const ex = page.locator('.exercise[data-id=e1]');
  await ex.getByLabel('Bon dia!').check();
  await ex.getByRole('button', { name: 'Check' }).click();
  await expect(ex.locator('.feedback')).toContainText('Correct');
});

test('missing audio: note appears and transcript stays', async ({ page }) => {
  await page.route('**/audio/*.mp3', (r) => r.abort());
  await open(page);
  const d = page.locator('.dialogue').first();
  await d.locator('audio').evaluate((a: HTMLAudioElement) => a.load());
  await expect(d.locator('.audio-note')).toBeVisible();
  await expect(d.locator('.transcript li').first()).toBeVisible();
});

test('without JavaScript the unit is still readable', async ({ browser }) => {
  const ctx = await browser.newContext({ javaScriptEnabled: false, baseURL: 'http://localhost:4322/catalan-basic/' });
  const page = await ctx.newPage();
  await page.goto('unit-01/');
  await expect(page.locator('.transcript li').first()).toBeVisible();
  await ctx.close();
});

test('no timing or week references anywhere in the course chrome', async ({ page }) => {
  const timing = /\bhours?\b|\bminutes?\b|\d+ min\b|\bweeks?\b|\bweekly\b/i;
  for (const path of ['', 'about/', 'unit-01/', 'unit-02/']) {
    await open(page, path);
    const texts = path.startsWith('unit')
      ? await page.locator('h1, h2, h3, .badge, .lead').allInnerTexts()
      : [await page.locator('main').innerText()];
    for (const t of texts) expect(t, `${path}: ${t}`).not.toMatch(timing);
  }
});

test('dialogues are tabs: one visible at a time, arrow keys and audio pause', async ({ page }) => {
  await open(page);
  const tabs = page.getByRole('tab');
  await expect(tabs).toHaveCount(3);
  await expect(tabs.first()).toHaveAttribute('aria-selected', 'true');
  await expect(page.getByRole('tabpanel')).toHaveCount(1); // hidden panels are removed from the accessibility tree
  await expect(page.getByRole('tabpanel')).toHaveAccessibleName(/Dialogue 1/);
  await tabs.nth(1).click();
  await expect(page.getByRole('tabpanel')).toHaveAccessibleName(/Dialogue 2/);
  await expect(page.locator('#d1-panel')).toBeHidden();
  await tabs.nth(1).focus();
  await page.keyboard.press('ArrowRight');
  await expect(tabs.nth(2)).toHaveAttribute('aria-selected', 'true');
  await page.keyboard.press('ArrowRight'); // wraps
  await expect(tabs.first()).toHaveAttribute('aria-selected', 'true');
  await page.keyboard.press('End');
  await expect(tabs.nth(2)).toBeFocused();
  await page.keyboard.press('Home');
  await expect(tabs.first()).toBeFocused();
});

test('without JavaScript all three dialogues are visible', async ({ browser }) => {
  const ctx = await browser.newContext({ javaScriptEnabled: false, baseURL: 'http://localhost:4322/catalan-basic/' });
  const page = await ctx.newPage();
  await page.goto('unit-01/');
  await expect(page.locator('.dialogue:visible')).toHaveCount(3);
  await expect(page.getByRole('tab')).toHaveCount(0);
  await ctx.close();
});

test('theme toggle: switches, persists, no flash on reload', async ({ page }) => {
  await page.emulateMedia({ colorScheme: 'light' });
  await open(page);
  const toggle = page.getByRole('switch', { name: 'Dark mode' });
  await expect(toggle).toHaveAttribute('aria-checked', 'false');
  await toggle.click();
  await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark');
  await expect(toggle).toHaveAttribute('aria-checked', 'true');
  const bg = () => page.evaluate(() => getComputedStyle(document.body).backgroundColor);
  const dark = await bg();
  await page.reload();
  await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark');
  expect(await bg()).toBe(dark);
  await page.getByRole('switch', { name: 'Dark mode' }).click();
  await expect(page.locator('html')).toHaveAttribute('data-theme', 'light');
  expect(await bg()).not.toBe(dark);
});

test('theme follows the system when no choice is saved', async ({ page }) => {
  await page.emulateMedia({ colorScheme: 'dark' });
  await open(page, '');
  await expect(page.getByRole('switch', { name: 'Dark mode' })).toHaveAttribute('aria-checked', 'true');
});

test('sticky section bar stays visible and does not hide the target', async ({ page }) => {
  await open(page);
  await goSection(page, 'Exercises');
  const bar = page.locator('.subnav');
  await expect(sectionLink(page, 'Exercises')).toHaveAttribute('aria-current', 'location');
  const bb = (await bar.boundingBox())!;
  expect(bb.y).toBeGreaterThanOrEqual(0);
  expect(bb.y + bb.height).toBeLessThan(250);
  const h = (await page.getByRole('heading', { level: 2, name: /^Exercises/ }).boundingBox())!;
  // Not obscured: the heading's vertical middle is below the sticky bar (engines differ by a pixel or two at the very top edge).
  expect(h.y + h.height / 2).toBeGreaterThanOrEqual(bb.y + bb.height);
});

test('mobile header does not take over the screen', async ({ page }) => {
  await page.setViewportSize({ width: 360, height: 640 });
  await open(page);
  await page.evaluate(() => window.scrollTo(0, 1500));
  // The brand row and the section bar stick together at the top; together they must stay small.
  const bb = (await page.locator('.topbar').boundingBox())!;
  expect(bb.y).toBe(0);
  expect(bb.height).toBeLessThan(110);
  await expect(page.locator('a.brand')).toBeInViewport();
  await expect(page.locator('.subnav')).toBeInViewport();
});

test('vocabulary rows are individually clickable and play their own clip', async ({ page }) => {
  await open(page);
  const rows = page.locator('tr[data-audio]');
  await expect(rows).toHaveCount(17);
  await expect(page.getByRole('button', { name: 'Play hola' })).toBeVisible();
  const requested: string[] = [];
  page.on('request', (r) => { if (r.url().endsWith('.mp3')) requested.push(r.url().split('/').pop()!); });
  await watchPlaying(rows.nth(2));
  await rows.nth(2).locator('td').first().click(); // click the English cell, not the button
  await expectPlayed(rows.nth(2));
  await expect.poll(() => requested).toContain('unit01-v03.mp3');
  await watchPlaying(rows.nth(3));
  await rows.nth(3).getByRole('button').click();
  await expectPlayed(rows.nth(3));
  await expect(rows.nth(2)).not.toHaveClass(/playing/); // starting another word stops the first
});

test('conversation phrases are clickable', async ({ page }) => {
  await open(page);
  await expect(page.getByRole('button', { name: 'Play Pots repetir, si us plau?' })).toBeVisible();
  const first = page.locator('ul.tools li').first();
  await watchPlaying(first);
  await first.click();
  await expectPlayed(first);
});

test('alphabet letters are clickable and play a slice of the main file', async ({ page }) => {
  await open(page);
  const letters = page.locator('ul[data-sprite=alphabet] li[data-start]');
  await expect(letters).toHaveCount(26);
  await expectSlice(letters.nth(7), page.locator('[data-sprite-audio=alphabet] audio'), () => page.getByRole('button', { name: 'Play H hac' }).click());
});

for (const scheme of ['light', 'dark'] as const) {
  test(`axe passes with the ${scheme} theme forced`, async ({ page }) => {
    const { default: AxeBuilder } = await import('@axe-core/playwright');
    await open(page);
    await page.evaluate((t) => { document.documentElement.dataset.theme = t; }, scheme);
    const res = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag22aa']).analyze();
    expect(res.violations.map((v) => `${v.id}: ${v.nodes[0].target}`)).toEqual([]);
  });
}

test('numbers 0 to 20 are clickable and play a slice of the main file', async ({ page }) => {
  await open(page);
  const nums = page.locator('ul[data-sprite=numbers] li[data-start]');
  await expect(nums).toHaveCount(21);
  const audio = page.locator('[data-sprite-audio=numbers] audio');
  await expectSlice(nums.nth(6), audio, () => page.getByRole('button', { name: 'Play 6 sis' }).click());
  await expectSlice(nums.nth(7), audio, () => page.getByRole('button', { name: 'Play 7 set' }).click());
});

test('vowel rows are clickable and play a slice of the main file', async ({ page }) => {
  await open(page);
  const rows = page.locator('tbody[data-sprite=vowels] tr');
  await expect(rows).toHaveCount(7);
  const audio = page.locator('[data-sprite-audio=vowels] audio');
  await expectSlice(rows.nth(5), audio, () => page.getByRole('button', { name: 'Play porta' }).click());
  await expectSlice(rows.nth(1), audio, () => rows.nth(1).locator('td').nth(1).click()); // any cell in the row works
});

test('accessibility link lives in the footer, credits name the author', async ({ page }) => {
  await open(page, '');
  await expect(page.getByRole('navigation', { name: 'Main' }).getByRole('link', { name: 'Accessibility' })).toHaveCount(0);
  await expect(page.getByRole('contentinfo').getByRole('link', { name: 'Accessibility statement' })).toBeVisible();
  await expect(page.getByRole('contentinfo')).toContainText('Saimon Clark');
  await page.goto('about/');
  await expect(page.getByRole('main')).toContainText('Saimon Clark');
});

test('alphabet shows the standard IPA for each letter (g = ʒe, c = se)', async ({ page }) => {
  await open(page);
  const letters = page.locator('ul[data-sprite=alphabet] li');
  await expect(letters.nth(6)).toContainText('/ˈʒe/'); // G
  await expect(letters.nth(2)).toContainText('/ˈse/'); // C
  await expect(letters.nth(9)).toContainText('/ˈʒɔtə/'); // J
  await expect(page.getByRole('button', { name: 'Play G ge' })).toBeVisible();
});

test('rows show a speaker icon at the end instead of an arrow', async ({ page }) => {
  await open(page);
  for (const sel of ['tr[data-audio]', 'tbody[data-sprite=vowels] tr']) {
    const rows = page.locator(sel);
    const n = await rows.count();
    for (let i = 0; i < n; i++) {
      await expect(rows.nth(i).locator('td').last().locator('.spk svg')).toHaveCount(1);
      await expect(rows.nth(i)).not.toContainText('\u25b6');
    }
  }
  await expect(page.locator('ul.tools li').first().locator('> .spk svg')).toHaveCount(1);
  // the icon sits to the right of the word
  const word = (await page.getByRole('button', { name: 'Play hola' }).boundingBox())!;
  const icon = (await page.locator('tr[data-audio]').first().locator('.spk').boundingBox())!;
  expect(icon.x).toBeGreaterThan(word.x + word.width);
});

test('every clickable audio item has a speaker icon and a play button', async ({ page }) => {
  await open(page);
  const items = page.locator('[data-audio], [data-start]');
  const n = await items.count();
  expect(n).toBe(17 + 3 + 26 + 21 + 7 + 4); // vocab, phrases, letters, numbers, vowels, reduced
  for (let i = 0; i < n; i++) {
    await expect(items.nth(i).locator('.spk svg')).toHaveCount(1);
    await expect(items.nth(i).getByRole('button')).toHaveCount(1);
  }
});

test('reduced-vowel examples are clickable and play a slice of the main file', async ({ page }) => {
  await open(page);
  const items = page.locator('ul[data-sprite=reduced] li');
  await expect(items).toHaveCount(4);
  await expectSlice(items.nth(1), page.locator('[data-sprite-audio=reduced] audio'), () => page.getByRole('button', { name: 'Play companya' }).click());
});

test('Catalan words and phrases are not heavy bold', async ({ page }) => {
  await open(page);
  const weight = (loc: ReturnType<Page['locator']>) => loc.evaluate((e) => Number(getComputedStyle(e).fontWeight));
  expect(await weight(page.getByRole('button', { name: 'Com es diu hello en català?' }))).toBeLessThanOrEqual(500);
  expect(await weight(page.locator('ul.tools strong').first())).toBeLessThanOrEqual(500);
  expect(await weight(page.getByRole('button', { name: 'Play hola' }))).toBeLessThanOrEqual(500);
  expect(await weight(page.locator('tr[data-audio] th').first())).toBeLessThanOrEqual(500);
  expect(await weight(page.locator('strong').first())).toBeLessThanOrEqual(600);
});

test('jumping to a section does not make the page scroll by itself afterwards', async ({ page }) => {
  await open(page);
  await goSection(page, 'Culture');
  await expect(sectionLink(page, 'Culture')).toHaveAttribute('aria-current', 'location');
  const y1 = await page.evaluate(() => window.scrollY);
  await page.waitForTimeout(500);
  expect(await page.evaluate(() => window.scrollY)).toBe(y1);
  await goSection(page, 'Exercises');
  await expect(sectionLink(page, 'Exercises')).toHaveAttribute('aria-current', 'location');
  const y2 = await page.evaluate(() => window.scrollY);
  await page.waitForTimeout(500);
  expect(await page.evaluate(() => window.scrollY)).toBe(y2);
});

test('culture sits between goals and dialogues and has a 3:1 image slot', async ({ page }) => {
  await open(page);
  const heads = await page.locator('main h2').allInnerTexts();
  const names = heads.map((h) => h.replace(/\s*\(.*$/, ''));
  expect(names.slice(0, 3)).toEqual(['Goals', 'Culture', 'Dialogues']);
  const links = await page.locator('.subnav a').allInnerTexts();
  expect(links.slice(0, 3)).toEqual(['Goals', 'Culture', 'Dialogues']);
  const box = (await page.locator('.figure .banner').boundingBox())!;
  expect(box.width / box.height).toBeGreaterThan(2.95);
  expect(box.width / box.height).toBeLessThan(3.05);
});

test('header controls are borderless and big enough to hit', async ({ page }) => {
  await open(page);
  const nav = page.getByRole('navigation', { name: 'Main' });
  // On narrow unit pages All units and About live in the Sections panel instead (checked by the narrow-header test).
  const wide = !(await page.locator('#sections-toggle').isVisible());
  for (const loc of [...(wide ? [nav.getByRole('link', { name: 'All units' }), nav.getByRole('link', { name: 'About' })] : []), nav.getByRole('switch', { name: 'Dark mode' })]) {
    const b = (await loc.boundingBox())!;
    expect(b.height).toBeGreaterThanOrEqual(24); // WCAG 2.2 target size (minimum)
    const border = await loc.evaluate((e) => ['Top', 'Right', 'Bottom', 'Left'].map((k) => parseFloat((getComputedStyle(e) as any)[`border${k}Width`])));
    expect(border, 'no border').toEqual([0, 0, 0, 0]);
  }
});

test('header links underline on hover and not otherwise', async ({ page, browserName }) => {
  test.skip(test.info().project.use.hasTouch === true, 'no hover on touch devices');
  await open(page);
  const link = page.getByRole('navigation', { name: 'Main' }).getByRole('link', { name: 'About' });
  const underline = () => link.evaluate((e) => getComputedStyle(e).textDecorationLine);
  expect(await underline()).toBe('none');
  await link.hover();
  await expect.poll(underline).toBe('underline');
  await page.mouse.move(5, 400);
  await expect.poll(underline).toBe('none');
});

test('theme switch is a bare sun/moon slider: sun on the left, moon on the right, thumb under the active one', async ({ page }) => {
  await open(page);
  const sw = page.getByRole('switch', { name: 'Dark mode' });
  await page.emulateMedia({ colorScheme: 'light' });
  const pos = () => page.evaluate(() => {
    const r = (q: string) => document.querySelector(q)!.getBoundingClientRect();
    const sun = r('#theme-toggle .sun'), moon = r('#theme-toggle .moon'), thumb = r('#theme-toggle .thumb'), track = r('#theme-toggle .track');
    const mid = (x: DOMRect) => x.left + x.width / 2;
    return { sun: mid(sun), moon: mid(moon), thumb: mid(thumb), tl: track.left, tr: track.right, thl: thumb.left, thr: thumb.right };
  });
  if ((await sw.getAttribute('aria-checked')) === 'true') await sw.click();
  await expect(sw).toHaveAttribute('aria-checked', 'false');
  await page.waitForTimeout(250);
  let m = await pos();
  expect(m.sun).toBeLessThan(m.moon);
  expect(Math.abs(m.thumb - m.sun)).toBeLessThanOrEqual(3);     // light: thumb behind the sun
  await sw.click();
  await expect(sw).toHaveAttribute('aria-checked', 'true');
  await page.waitForTimeout(250);
  m = await pos();
  expect(Math.abs(m.thumb - m.moon)).toBeLessThanOrEqual(3);    // dark: thumb behind the moon
  expect(m.thl).toBeGreaterThanOrEqual(m.tl);
  expect(m.thr).toBeLessThanOrEqual(m.tr);
});

test('switch can be operated with the keyboard', async ({ page, browserName }) => {
  test.skip(browserName === 'webkit', 'Safari tabbing is OS-setting dependent');
  await open(page);
  const sw = page.getByRole('switch', { name: 'Dark mode' });
  await sw.focus();
  const before = await sw.getAttribute('aria-checked');
  await page.keyboard.press('Space');
  await expect(sw).not.toHaveAttribute('aria-checked', before!);
  await page.keyboard.press('Enter');
  await expect(sw).toHaveAttribute('aria-checked', before!);
});

test('clicking an earlier letter right after a later one still plays its own slice', async ({ page }) => {
  await open(page);
  const audio = page.locator('[data-sprite-audio=alphabet] audio');
  const letters = page.locator('ul[data-sprite=alphabet] li[data-start]');
  await expectSlice(letters.nth(25), audio, () => page.getByRole('button', { name: 'Play Z zeta' }).click()); // last letter
  await expectSlice(letters.nth(1), audio, () => page.getByRole('button', { name: 'Play B be' }).click());    // then an early one
});

test('unit 2 is built from the same template: sections, 3 dialogues, 17 clickable words', async ({ page }) => {
  await open(page, 'unit-02/');
  await expect(page.getByRole('heading', { level: 1 })).toContainText('Unit 2');
  for (const id of ['goals', 'culture', 'dialogues', 'vocabulary', 'pronunciation', 'grammar', 'exercises']) await expect(page.locator(`h2#${id}`)).toBeVisible();
  await expect(page.getByRole('tab')).toHaveCount(3);
  await expect(page.locator('tr[data-audio]')).toHaveCount(17);
  await expect(page.locator('.exercise, [data-exercise]').first()).toBeVisible();
});

test('unit 2 grammar: tenir table is complete and the pager links back to unit 1', async ({ page }) => {
  await open(page, 'unit-02/');
  const row = page.getByRole('table', { name: 'Present tense of tenir' }).getByRole('row');
  await expect(row).toHaveCount(7);
  await expect(page.getByRole('table', { name: 'Present tense of tenir' })).toContainText('tinc');
  await expect(page.locator('.pager').getByRole('link', { name: /Unit 1/ })).toBeVisible();
  await expect(page.locator('.pager').getByRole('link', { name: /Unit 3/ })).toBeVisible();
});

test('unit 2 open/closed vowel rows and names play slices of their main files', async ({ page }) => {
  await open(page, 'unit-02/');
  const rows = page.locator('tbody[data-sprite=eo] tr');
  await expect(rows).toHaveCount(8);
  await expectSlice(rows.nth(4), page.locator('[data-sprite-audio=eo] audio'), () => page.getByRole('button', { name: 'Play dona' }).click());
  const names = page.locator('ul[data-sprite=names] li');
  await expect(names).toHaveCount(8);
  await expectSlice(names.nth(1), page.locator('[data-sprite-audio=names] audio'), () => names.nth(1).click());
});

test('exercise progress is kept per unit: finishing one in unit 1 does not mark unit 2', async ({ page }) => {
  await open(page, 'unit-01/');
  await page.evaluate(() => localStorage.setItem('catalan-basic:progress:unit-01', JSON.stringify({ e1: true })));
  await open(page, 'unit-02/');
  await expect(page.locator('.exercise[data-id=e1] .feedback')).not.toContainText('Completed earlier');
  await page.goto('unit-01/');
  await expect(page.locator('.exercise[data-id=e1] .feedback')).toContainText('Completed earlier');
});

test('page is 1120px wide at most and the homepage shows 3 units per row on wide screens', async ({ page }) => {
  test.skip((page.viewportSize()?.width ?? 0) < 1200, 'needs a wide viewport');
  await open(page, '');
  const wrap = await page.locator('main .wrap').evaluate((e) => e.getBoundingClientRect().width);
  expect(wrap).toBeLessThanOrEqual(1120);
  const tops = await page.locator('ol[aria-label="Course units"] > li').evaluateAll((els) => els.map((e) => Math.round(e.getBoundingClientRect().top)));
  expect(tops.filter((t) => t === tops[0])).toHaveLength(3);
  await page.setViewportSize({ width: 1600, height: 900 });
  const w2 = await page.locator('header.site .wrap').evaluate((e) => e.getBoundingClientRect().width);
  expect(w2).toBe(1120);
});

test('section bar marks the current section with an underline only, and it follows the scroll', async ({ page }) => {
  await open(page);
  await openMenu(page);
  const nav = page.getByRole('navigation', { name: 'Sections of this unit' });
  const style = (name: string) => sectionLink(page, name).evaluate((e) => { const c = getComputedStyle(e); return { line: c.textDecorationLine, bg: c.backgroundColor, w: e.getBoundingClientRect().width }; });
  const current = nav.locator('a[aria-current="location"]');
  await expect(current).toHaveCount(1);
  const first = await current.innerText();
  const s1 = await style(first);
  expect(s1.line).toBe('underline');
  expect(s1.bg).toBe('rgba(0, 0, 0, 0)'); // no filled box
  await page.locator('#exercises').scrollIntoViewIfNeeded();
  await page.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight));
  await expect(current).toHaveText('Exercises');
  expect((await style('Exercises')).line).toBe('underline');
  await expect(sectionLink(page, first)).not.toHaveAttribute('aria-current', 'location'); // the old one is no longer current
  if (!test.info().project.use.hasTouch) expect((await style(first)).line).toBe('none');   // ...and lost its underline (touch keeps a hover state where it was tapped)
  await page.evaluate(() => window.scrollTo(0, 0));
  await expect(current).toHaveText(first);
});

test('WAVE alerts: no <noscript>, no two links in a row with the same destination, alt text short', async ({ page }) => {
  for (const path of ['', 'unit-02/', 'unit-05/', 'about/']) {
    await open(page, path);
    expect(await page.locator('noscript').count(), `${path} noscript`).toBe(0);
    const dup = await page.evaluate(() => {
      const links = [...document.querySelectorAll('a[href]')] as HTMLAnchorElement[];
      return links.filter((a, i) => i > 0 && links[i - 1].href === a.href).map((a) => a.textContent);
    });
    expect(dup, `${path} adjacent links to one URL`).toEqual([]);
    for (const img of await page.locator('main img[alt]:not([alt=""])').all()) expect((await img.getAttribute('alt'))!.length).toBeLessThanOrEqual(100);
  }
});


// Sections menu: below 40rem the section links sit behind a "Sections" button.
const NARROW = { width: 390, height: 800 };
test('sections button opens and closes the panel on narrow screens', async ({ page }) => {
  await page.setViewportSize(NARROW);
  await open(page);
  const btn = page.getByRole('button', { name: /^Sections/ });
  const panel = page.locator('#sections-panel');
  await expect(btn).toHaveAttribute('aria-expanded', 'false');
  await expect(panel).toBeHidden();
  await btn.click();
  await expect(btn).toHaveAttribute('aria-expanded', 'true');
  await expect(panel.getByRole('link')).toHaveText(['Goals', 'Culture', 'Dialogues', 'Vocabulary', 'Pronunciation', 'Grammar', 'Exercises', 'All units', 'About']);
  await btn.click();
  await expect(btn).toHaveAttribute('aria-expanded', 'false');
  await expect(panel).toBeHidden();
});

test('escape closes the sections panel and returns focus to the button', async ({ page }) => {
  await page.setViewportSize(NARROW);
  await open(page);
  const btn = page.getByRole('button', { name: /^Sections/ });
  await btn.click();
  await page.locator('#sections-panel a').first().focus();
  await page.keyboard.press('Escape');
  await expect(btn).toHaveAttribute('aria-expanded', 'false');
  await expect(btn).toBeFocused();
});

test('choosing a section closes the panel and lands below the bar', async ({ page }) => {
  await page.setViewportSize(NARROW);
  await open(page);
  await goSection(page, 'Exercises');
  await expect(page.locator('#sections-toggle')).toHaveAttribute('aria-expanded', 'false');
  await expect(sectionLink(page, 'Exercises')).toHaveAttribute('aria-current', 'location');
  const bar = (await page.locator('.subnav').boundingBox())!;
  const h = (await page.getByRole('heading', { level: 2, name: /^Exercises/ }).boundingBox())!;
  expect(h.y + h.height / 2).toBeGreaterThanOrEqual(bar.y + bar.height);
});

test('growing the window past 40rem resets the sections panel', async ({ page }) => {
  await page.setViewportSize(NARROW);
  await open(page);
  await page.locator('#sections-toggle').click();
  await page.setViewportSize({ width: 900, height: 800 });
  await expect(page.locator('#sections-toggle')).toBeHidden();
  await expect(page.locator('.subnav').getByRole('link', { name: 'Exercises' })).toBeVisible();
  await expect(page.locator('.subnav').getByRole('link', { name: 'About' })).toBeHidden();
});

test('wide screens keep the bar and show no Sections button', async ({ page }) => {
  await page.setViewportSize({ width: 1100, height: 800 });
  await open(page);
  await expect(page.locator('#sections-toggle')).toBeHidden();
  await expect(page.locator('.subnav').getByRole('link')).toHaveCount(7);
  await expect(page.locator('header.site').getByRole('link', { name: 'About' })).toBeVisible();
});

test('narrow header on a unit page keeps only the brand and the theme switch', async ({ page }) => {
  await page.setViewportSize(NARROW);
  await open(page);
  await expect(page.locator('header.site').getByRole('link', { name: 'About' })).toBeHidden();
  await expect(page.getByRole('switch', { name: 'Dark mode' })).toBeVisible();
});

test('without JavaScript the section bar still shows and there is no button', async ({ browser }) => {
  const ctx = await browser.newContext({ javaScriptEnabled: false, viewport: NARROW, baseURL: 'http://localhost:4322/catalan-basic/' });
  const page = await ctx.newPage();
  await page.goto('unit-01/');
  await expect(page.locator('#sections-toggle')).toBeHidden();
  await expect(page.locator('.subnav').getByRole('link', { name: 'Culture' })).toBeVisible();
  await ctx.close();
});

test('the Sections button shows the section being read', async ({ page }) => {
  await page.setViewportSize(NARROW);
  await open(page);
  const btn = page.locator('#sections-toggle');
  await expect(btn).toHaveText('Sections · Goals');
  await goSection(page, 'Culture');
  await expect(btn).toHaveText('Sections · Culture');
  await goSection(page, 'Exercises');
  await expect(btn).toHaveText('Sections · Exercises');
});

// Floating back-to-top button
for (const path of ['', 'unit-01/']) {
  test(`back to top button appears after scrolling and returns to the top: /${path}`, async ({ page }) => {
    await open(page, path);
    const btn = page.getByRole('button', { name: 'Back to top' });
    await expect(btn).toBeHidden();
    await page.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight));
    await expect(btn).toBeVisible();
    const box = (await btn.boundingBox())!;
    expect(box.width).toBeGreaterThanOrEqual(44);
    expect(box.height).toBeGreaterThanOrEqual(44);
    await btn.click();
    await expect.poll(() => page.evaluate(() => window.scrollY)).toBe(0);
    await expect(btn).toBeHidden();
    await expect(page.locator('a.brand')).toBeFocused(); // focus must not be lost when the button hides
  });
}

test('back to top button works from the keyboard', async ({ page }) => {
  await open(page);
  await page.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight));
  const btn = page.getByRole('button', { name: 'Back to top' });
  await expect(btn).toBeVisible();
  await btn.focus();
  await page.keyboard.press('Enter');
  await expect.poll(() => page.evaluate(() => window.scrollY)).toBe(0);
});

test('back to top button is not shown without JavaScript', async ({ browser }) => {
  const ctx = await browser.newContext({ javaScriptEnabled: false, baseURL: 'http://localhost:4322/catalan-basic/' });
  const page = await ctx.newPage();
  await page.goto('unit-01/');
  await expect(page.locator('#to-top')).toBeHidden();
  await ctx.close();
});
