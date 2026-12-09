"""Shared helpers for authoring a unit.

A unit is one Python file (tools/units/unitNN.py) defining UNIT (the site data) and DIALOGUES (the scripts).
`build(UNIT, DIALOGUES)` writes:
  site/src/data/unit-NN.json                     what the site renders (sprite times are null until sprite_times.py runs)
  catalan-tts-kit/audio-lists/csv/unitNN.csv     every audio clip: dialogues, per-word clips, the combined vocabulary clip, sprite clips
Sprite blocks (grid / table / list) carry a parallel `say` list: the text spoken for each item. `say` is not shipped to the site.
"""
import csv, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GENDER = {'Alba': 'F', 'Marta': 'F', 'Jordi': 'M', 'Teacher': 'F'}
SPRITE_TYPES = ('grid', 'table', 'list')


def _plain(s):
    return s.replace(' / ', ', ')


def build(unit, dialogues):
    n = f"{unit['number']:02d}"
    unit = json.loads(json.dumps(unit))          # work on a copy
    unit.pop('imageScene', None)                 # authoring-only: used by make_image_pack.py, not shipped to the site
    unit.pop('reviewNotes', None)                # authoring-only: questions for the native reviewer
    rows = []                                    # (file, kind, speaker, say, note)

    # dialogues: the CSV is the source of truth for transcripts (translations live in the unit JSON)
    for d in unit['dialogues']:
        d['audio'] = f"unit{n}-{d['id']}.mp3"
        for speaker, say in dialogues[d['id']]:
            rows.append((d['audio'], 'dialogue', speaker, say, ''))
        assert len(dialogues[d['id']]) == len(d['translations']), f"{d['id']}: lines and translations differ"

    # vocabulary: one clip per word plus one combined clip
    for i, v in enumerate(unit['vocabulary'], 1):
        v['audio'] = f"unit{n}-v{i:02d}.mp3"
        ipa = v.get('ipa')                        # optional IPA override for a word the voice mispronounces
        rows.append((v['audio'], 'vocab-word', 'Teacher', v.pop('say', _plain(v['ca'])), f'ipa:{ipa}' if ipa else ''))
    unit['vocabularyAudio'] = f"unit{n}-vocab.mp3"
    for v in unit['vocabulary']:
        ipa = v.pop('ipa', None)                  # not shipped to the site
        rows.append((unit['vocabularyAudio'], 'vocab', 'Teacher', _plain(v['ca']), f'ipa:{ipa}' if ipa else ''))

    blocks = list(unit.get('vocabularyExtras', [])) + list(unit['pronunciation']['blocks'])
    t = 0
    for b in blocks:
        if b['type'] == 'phrases':
            for item in b['items']:
                t += 1
                item['audio'] = f"unit{n}-t{t:02d}.mp3"
                rows.append((item['audio'], 'phrase', 'Teacher', item['ca'], ''))
        if b['type'] in SPRITE_TYPES:
            b['audio'] = f"unit{n}-{b['id']}.mp3"
            say = b.pop('say')
            assert len(say) == len(b['items']), f"block {b['id']}: say and items differ"
            for s in say:
                text, _, ipa = s.partition('|')
                rows.append((b['audio'], 'sprite', 'Teacher', text, f'ipa:{ipa}' if ipa else ''))
            for item in b['items']:               # sprite times are filled in by sprite_times.py once the audio exists
                if b['type'] == 'grid':
                    item[2:2] = [None, None]      # [label, name, start, end, ipa?]
                else:
                    item.extend([None, None])     # table: [a, b, c, start, end]; list: [word, desc, start, end]

    (ROOT / 'site/src/data' / f'unit-{n}.json').write_text(json.dumps(unit, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    csv_path = ROOT / 'catalan-tts-kit/audio-lists/csv' / f'unit{n}.csv'
    order = {}
    with open(csv_path, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow('file,kind,order,speaker_or_voice,gender,say,note'.split(','))
        for file, kind, speaker, say, note in rows:
            order[file] = order.get(file, 0) + 1
            w.writerow([file, kind, order[file], speaker, GENDER[speaker], say, note])
    print(f'unit {n}: {len(rows)} audio lines in {len(order)} clips -> {csv_path.name}')
