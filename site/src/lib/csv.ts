import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';

export interface ScriptLine { speaker: string; say: string }

function parseCsv(text: string): string[][] {
  const rows: string[][] = []; let row: string[] = []; let cur = ''; let q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) { if (c === '"' && text[i + 1] === '"') { cur += '"'; i++; } else if (c === '"') q = false; else cur += c; }
    else if (c === '"') q = true;
    else if (c === ',') { row.push(cur); cur = ''; }
    else if (c === '\n' || c === '\r') { if (c === '\r' && text[i + 1] === '\n') i++; row.push(cur); cur = ''; if (row.some(Boolean)) rows.push(row); row = []; }
    else cur += c;
  }
  if (cur || row.length) { row.push(cur); rows.push(row); }
  return rows;
}

/** Lines of one clip from the kit CSV, in `order`. The CSV is the source of truth for transcripts and audio. */
export function dialogueLines(csvFile: string, clip: string): ScriptLine[] {
  const path = resolve(process.cwd(), '..', 'catalan-tts-kit', 'audio-lists', 'csv', csvFile);
  const [head, ...rows] = parseCsv(readFileSync(path, 'utf-8'));
  const idx = (n: string) => head.indexOf(n);
  return rows
    .filter((r) => r[idx('file')] === clip)
    .sort((a, b) => Number(a[idx('order')]) - Number(b[idx('order')]))
    .map((r) => ({ speaker: r[idx('speaker_or_voice')], say: r[idx('say')] }));
}
