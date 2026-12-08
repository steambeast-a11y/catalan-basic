#!/usr/bin/env python3
"""Fill in start/end times for every sprite block of a unit from its audio file.

Each sprite clip is its items spoken in order with ~0.6 s of silence between them (the TTS kit's pause). We find
the silences with ffmpeg and cut the clip into one slice per item, padded a little so words are not clipped.

Usage: python3 tools/sprite_times.py 2        (after the audio is generated and copied to site/public/audio/)
"""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEAD, TAIL = 0.05, 0.12


def slices(mp3, count):
    out = subprocess.run(['ffmpeg', '-i', str(mp3), '-af', 'silencedetect=noise=-45dB:d=0.35', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', out)]
    ends = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', out)]
    m = re.search(r'Duration: (\d+):(\d+):([0-9.]+)', out)
    duration = int(m.group(2)) * 60 + float(m.group(3))
    if len(starts) != count - 1 or len(ends) != count - 1:
        sys.exit(f'{mp3.name}: expected {count - 1} gaps for {count} items, found {len(starts)}. '
                 'Listen to the clip: an item may contain a long pause, or two items run together.')
    result, prev = [], 0.0
    for i in range(count):
        end = starts[i] if i < count - 1 else duration
        result.append((round(max(prev - LEAD, 0), 2), round(end + TAIL, 2)))
        if i < count - 1:
            prev = ends[i]
    return result


def main(n):
    path = ROOT / 'site/src/data' / f'unit-{n:02d}.json'
    unit = json.loads(path.read_text(encoding='utf-8'))
    blocks = list(unit.get('vocabularyExtras', [])) + list(unit['pronunciation']['blocks'])
    for b in blocks:
        if b['type'] not in ('grid', 'table', 'list'):
            continue
        times = slices(ROOT / 'site/public/audio' / b['audio'], len(b['items']))
        for item, (s, e) in zip(b['items'], times):
            if b['type'] == 'grid':
                item[2], item[3] = s, e
            elif b['type'] == 'table':
                item[3], item[4] = s, e
            else:
                item[2], item[3] = s, e
        print(f"{b['id']}: {len(times)} slices, first {times[0]}, last {times[-1]}")
    path.write_text(json.dumps(unit, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main(int(sys.argv[1]))
