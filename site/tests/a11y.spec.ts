import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

const pages = ['', ...Array.from({ length: 12 }, (_, i) => `unit-${String(i + 1).padStart(2, '0')}/`), 'about/', 'accessibility/'];
for (const p of pages) {
  test(`axe WCAG 2.2 AA: /${p}`, async ({ page }) => {
    await page.goto(p);
    const res = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']).analyze();
    expect(res.violations.map((v) => `${v.id}: ${v.nodes[0].target}`)).toEqual([]);
  });
  test(`no horizontal overflow at 320px: /${p}`, async ({ page }) => {
    await page.setViewportSize({ width: 320, height: 640 });
    await page.goto(p);
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    expect(overflow).toBeLessThanOrEqual(0);
  });
}
for (const p of pages) {
  test(`axe in dark mode: /${p}`, async ({ page }) => {
    await page.emulateMedia({ colorScheme: 'dark' });
    await page.goto(p);
    const res = await new AxeBuilder({ page }).withTags(['wcag2aa']).analyze();
    expect(res.violations.map((v) => `${p} ${v.id}: ${v.nodes[0].target}`)).toEqual([]);
  });
}

// Sections menu, panel open on a phone-sized screen.
for (const scheme of ['light', 'dark'] as const) {
  test(`axe with the sections panel open (${scheme})`, async ({ page }) => {
    await page.emulateMedia({ colorScheme: scheme });
    await page.setViewportSize({ width: 390, height: 800 });
    await page.goto('unit-01/');
    await page.locator('#sections-toggle').click();
    await expect(page.locator('#sections-panel')).toBeVisible();
    const res = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']).analyze();
    expect(res.violations.map((v) => `${v.id}: ${v.nodes[0].target}`)).toEqual([]);
  });
}
test('sections panel open: no horizontal overflow at 320px and every link reachable on a short screen', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 300 });
  await page.goto('unit-01/');
  await page.locator('#sections-toggle').click();
  expect(await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth)).toBeLessThanOrEqual(0);
  const about = page.locator('#sections-panel').getByRole('link', { name: 'About' });
  await about.scrollIntoViewIfNeeded();
  const [r, vh] = await about.evaluate((e) => [e.getBoundingClientRect(), window.innerHeight] as const);
  expect(r.bottom).toBeLessThanOrEqual(vh);
  expect(r.top).toBeGreaterThanOrEqual(0);
});

// Back-to-top button visible.
for (const scheme of ['light', 'dark'] as const) {
  test(`axe with the back-to-top button showing (${scheme})`, async ({ page }) => {
    await page.emulateMedia({ colorScheme: scheme });
    await page.goto('unit-01/');
    // Scroll past one screen, to the Culture section (no form controls under the sticky bar there).
    await page.evaluate(() => window.scrollTo(0, Math.max(window.innerHeight + 50, (document.getElementById('culture') as HTMLElement).offsetTop - 100)));
    await expect(page.getByRole('button', { name: 'Back to top' })).toBeVisible();
    const res = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']).analyze();
    expect(res.violations.map((v) => `${v.id}: ${v.nodes[0].target}`)).toEqual([]);
  });
}
