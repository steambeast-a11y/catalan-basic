#!/usr/bin/env python3
"""Export each unit as plain text for the language-skills auditor (it skips the 'blocks' and 'exercises' keys of JSON, which hold most of our content).

    python3 tools/export_for_audit.py OUT_DIR
Writes OUT_DIR/unit-NN.md: one paragraph per learner-facing item, in reading order, Catalan with its English gloss.
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def plain(s):
    return re.sub(r'\*\*(.+?)\*\*', r'\1', re.sub(r'\{\{ca\|(.+?)\}\}', r'\1', str(s)))


def unit_text(n):
    u = json.loads((ROOT / f'site/src/data/unit-{n:02d}.json').read_text(encoding='utf-8'))
    P = []                                           # paragraphs
    add = lambda *a: P.append(' '.join(plain(x) for x in a if x not in (None, '')))
    add(f'UNIT {n}: {u["title"]}')
    add('Story (English):', u.get('story'))
    add('Objectives (English):', '; '.join(u.get('objectives', [])))
    lines = {}
    with open(ROOT / f'catalan-tts-kit/audio-lists/csv/unit{n:02d}.csv', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            if r['kind'] == 'dialogue':
                lines.setdefault(r['file'], []).append((r['speaker_or_voice'], r['say']))
    for d in u['dialogues']:
        add(f'DIALOGUE {d["id"]} "{d["title"]}". Setting (English):', d['setting'])
        for (who, say), en in zip(lines[d['audio']], d['translations']):
            add(f'{who}: {say}  [English gloss: {en}]')
        c = d['check']
        add(f'Comprehension check (English question): {c["question"]} Correct answer: {c["options"][c["answer"]]}. Other options (wrong on purpose): {"; ".join(o for i, o in enumerate(c["options"]) if i != c["answer"])}')
    for v in u['vocabulary']:
        add(f'VOCAB {v["ca"]} = {v["en"]}. Example: {v["example"]}')

    def block(b):
        t = b['type']
        if t == 'h3': add('HEADING (English):', b['text'])
        elif t == 'p': add('EXPLANATION (English, with Catalan examples):', b['text'])
        elif t == 'ol':
            for i in b['items']: add('EXPLANATION (English, with Catalan examples):', i)
        elif t == 'grammar-table':
            add(f'TABLE "{b["caption"]}" columns: {" | ".join(b["columns"])}')
            for r in b['rows']: add('ROW:', ' | '.join(r))
        elif t == 'phrases':
            add(f'PHRASES "{b["title"]}":', ' '.join(b.get('intro', [])))
            for i in b['items']: add(f'PHRASE {i["ca"]} = {i["en"]}')
        elif t in ('grid', 'table', 'list'):
            add(f'LIST "{b["title"]}" (English intro):', ' '.join(b.get('intro', [])), b.get('prompt'))
            for it in b['items']:
                cells = [c for c in it if isinstance(c, str)]
                add('ITEM:', ' | '.join(cells))
    for b in u.get('vocabularyExtras', []): block(b)
    for b in u['pronunciation']['blocks']: block(b)
    for b in u['grammar']['blocks']: block(b)
    for e in u['exercises']:
        if e['type'] == 'choice':
            add(f'EXERCISE {e["id"]} (choice). Prompt: {e["prompt"]} Correct: {e["options"][e["answer"]]}. Wrong on purpose: {"; ".join(o for i, o in enumerate(e["options"]) if i != e["answer"])}. Explanation: {e.get("explain", "")}')
        elif e['type'] == 'gap':
            add(f'EXERCISE {e["id"]} (gap-fill). Prompt: {e["prompt"]} Accepted answers: {"; ".join(e["answers"])}. Explanation: {e.get("explain", "")}')
        else:
            add(f'EXERCISE {e["id"]} (matching). Prompt: {e["prompt"]} Correct pairs: ' + '; '.join(f'{a} = {b}' for a, b in e['pairs']))
    add('CULTURE NOTE:', u['culture']['title'])
    for p in u['culture']['paragraphs']: add('CULTURE (English):', p)
    return '\n\n'.join(P) + '\n'


if __name__ == '__main__':
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for n in range(1, 13):
        (out / f'unit-{n:02d}.md').write_text(unit_text(n), encoding='utf-8')
    print('wrote', len(list(out.glob('unit-*.md'))), 'files to', out)
