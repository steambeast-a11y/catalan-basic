#!/usr/bin/env python3
"""Generate dialogue audio from audio-lists/csv/*.csv with Azure AI Speech.

CSV columns:  file,kind,order,speaker_or_voice,gender,say,note
Rows with the same `file` form one clip, spoken in `order`; each speaker is looked up in
cast.json (one voice per name, throughout). Lines are joined with a pause between speakers,
edge silence trimmed, loudness normalised to -16 LUFS; the result is <out>/<file> (an .mp3).

Usage:  python3 tools/azure_tts.py --out out/ [--csv GLOB] [--only FILE ...] [--force] [--dry-run]
Needs ffmpeg on PATH and AZURE_SPEECH_KEY / AZURE_SPEECH_REGION (see .env.example).
Clips already in --out are skipped, so an interrupted run resumes; --force regenerates.
"""
import argparse, csv, glob, json, subprocess, sys, tempfile, wave
from pathlib import Path
import azure_common as A

ROOT = A.ROOT
CAST = json.loads((ROOT / 'cast.json').read_text(encoding='utf-8'))['cast']
GAP_MS, LEAD_MS, TAIL_MS = 600, 200, 300


def sh(*cmd): subprocess.run(cmd, check=True, capture_output=True)


def to_wav(mp3, wav):   # decode, trim leading/trailing silence
    sh('ffmpeg', '-y', '-i', str(mp3), '-ar', '24000', '-ac', '1', '-af',
       'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse',
       str(wav))


def join(wavs, out_mp3):
    silence = lambda ms: b'\x00\x00' * (24000 * ms // 1000)
    pcm = silence(LEAD_MS)
    for i, p in enumerate(wavs):
        if i: pcm += silence(GAP_MS)
        with wave.open(str(p)) as f: pcm += f.readframes(f.getnframes())
    pcm += silence(TAIL_MS)
    raw = Path(out_mp3).with_suffix('.tmp.wav')
    with wave.open(str(raw), 'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(24000); f.writeframes(pcm)
    sh('ffmpeg', '-y', '-i', str(raw), '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '24000', '-b:a', '48k', str(out_mp3))
    raw.unlink()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--csv', default=str(ROOT / 'audio-lists/csv/*.csv'))
    ap.add_argument('--only', nargs='*')
    ap.add_argument('--force', action='store_true')
    ap.add_argument('--dry-run', action='store_true', help='check the CSVs against cast.json; no API calls')
    a = ap.parse_args()
    rows = [r for f in sorted(glob.glob(a.csv)) for r in csv.DictReader(open(f, encoding='utf-8'))]
    clips = {}
    for r in sorted(rows, key=lambda r: int(r['order'])): clips.setdefault(r['file'], []).append(r)
    if a.only: clips = {k: v for k, v in clips.items() if k in a.only}
    missing = {r['speaker_or_voice'] for v in clips.values() for r in v} - set(CAST)
    if missing: sys.exit(f'No voice in cast.json for: {sorted(missing)}')
    if a.dry_run:
        print(f'{len(clips)} clip(s), {sum(map(len, clips.values()))} line(s): all speakers have a voice.'); return
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    key, region = A.load_env()
    for name, lines in clips.items():
        if (out / name).exists() and (out / name).stat().st_size > 2000 and not a.force: continue
        with tempfile.TemporaryDirectory() as td:
            wavs = []
            for i, r in enumerate(lines):
                c = CAST[r['speaker_or_voice']]
                mp3, wav = Path(td, f'{i}.mp3'), Path(td, f'{i}.wav')
                note = (r.get('note') or '').strip()
                ipa = note[4:].strip() if note.startswith('ipa:') else None   # optional per-line IPA override
                mp3.write_bytes(A.speak(key, region, c['voice'], r['say'].strip(), c.get('rate'), ipa))
                to_wav(mp3, wav); wavs.append(wav)
            join(wavs, out / name)
        print('ok', name, f'{len(lines)} line(s)', flush=True)


if __name__ == '__main__':
    main()
