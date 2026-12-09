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
