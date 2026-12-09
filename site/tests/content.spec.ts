import { test, expect } from '@playwright/test';
import { readdirSync, readFileSync, existsSync } from 'node:fs';

// Data integrity for every built unit. Reads the unit JSON directly, so it runs once (chromium project), not per browser.
const dir = 'src/data';
const units = readdirSync(dir).filter((f) => /^unit-\d+\.json$/.test(f)).sort().map((f) => ({ f, u: JSON.parse(readFileSync(`${dir}/${f}`, 'utf8')) }));
const blocksOf = (u: any) => [...(u.vocabularyExtras ?? []), ...u.pronunciation.blocks];
const audioOk = (name: string) => existsSync(`public/audio/${name}`);

test.beforeEach(({}, info) => { test.skip(info.project.name !== 'chromium', 'data checks need only run once'); });

test('all 12 units are built', () => {
  expect(units.map((x) => x.u.number)).toEqual([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]);
});

for (const { f, u } of units) {
  test(`${f}: structure, timings and audio files`, () => {
    const mins = Object.values(u.minutes).reduce((a: number, b: any) => a + b, 0) as number;
    expect(mins, 'about an hour').toBeGreaterThanOrEqual(50);
    expect(mins).toBeLessThanOrEqual(70);
    expect(u.dialogues).toHaveLength(3);
    for (const d of u.dialogues) {
      expect(audioOk(d.audio), d.audio).toBe(true);
      expect(d.check.options).toHaveLength(3);
      expect(d.check.answer).toBeGreaterThanOrEqual(0);
      expect(d.check.answer).toBeLessThan(3);
    }
    expect(u.vocabulary.length).toBeGreaterThanOrEqual(14);
    expect(u.vocabulary.length).toBeLessThanOrEqual(20);
    expect(audioOk(u.vocabularyAudio)).toBe(true);
    for (const v of u.vocabulary) { expect(audioOk(v.audio), v.audio).toBe(true); expect(v.example, v.ca).toBeTruthy(); }
    expect(u.culture.paragraphs).toHaveLength(3);
    expect(u.culture.imageAlt.length).toBeGreaterThan(20);
    expect(u.grammar.blocks.length).toBeGreaterThan(2);
  });

  test(`${f}: every clickable slice has a sensible start and end inside its audio`, () => {
    for (const b of blocksOf(u)) {
      if (b.type === 'phrases') { for (const t of b.items) expect(audioOk(t.audio), t.audio).toBe(true); continue; }
      if (!['grid', 'table', 'list'].includes(b.type)) continue;
      expect(audioOk(b.audio), b.audio).toBe(true);
      const at = b.type === 'grid' ? [2, 3] : b.type === 'table' ? [3, 4] : [2, 3];
      let prevEnd = -1;
      for (const it of b.items) {
        const [s, e] = [it[at[0]], it[at[1]]];
        expect(typeof s === 'number' && typeof e === 'number', `${b.id}: times set`).toBe(true);
        expect(e, `${b.id} ${it[0]} is not empty`).toBeGreaterThan(s + 0.2);
        expect(s, `${b.id} ${it[0]} starts after the previous item starts`).toBeGreaterThanOrEqual(prevEnd - 0.5);
        prevEnd = e;
      }
    }
  });

  test(`${f}: ten exercises with valid answers`, () => {
    expect(u.exercises).toHaveLength(10);
    expect(new Set(u.exercises.map((e: any) => e.id)).size).toBe(10);
    for (const e of u.exercises) {
      if (e.type !== 'match') expect(e.explain, e.id).toBeTruthy();
      if (e.type === 'choice') { expect(e.options.length).toBeGreaterThanOrEqual(2); expect(e.answer).toBeLessThan(e.options.length); expect(new Set(e.options).size).toBe(e.options.length); }
      if (e.type === 'gap') expect(e.answers.length).toBeGreaterThan(0);
      if (e.type === 'match') expect(new Set(e.pairs.map((p: string[]) => p[1])).size, `${e.id} right-hand items are distinct`).toBe(e.pairs.length);
      if (e.audio) expect(audioOk(e.audio), e.audio).toBe(true);
    }
    expect(u.exercises.some((e: any) => e.audio), 'has a listening exercise').toBe(true);
  });
}
