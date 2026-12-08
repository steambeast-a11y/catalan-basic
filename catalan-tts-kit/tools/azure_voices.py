#!/usr/bin/env python3
"""List the Azure voices for a locale and (optionally) record an audition clip for each.

Usage:  python3 tools/azure_voices.py                       # list ca-ES voices
        python3 tools/azure_voices.py --locale ca-ES --audition out/auditions
Use it to choose voices before filling in cast.json: check the catalogue rather than trusting this kit's defaults.
"""
import argparse, re
from pathlib import Path
import json
import azure_common as A

LINE = 'Bon dia! Em dic Marta. Sóc de Girona. I vostè, com es diu?'

ap = argparse.ArgumentParser()
ap.add_argument('--locale', default='ca-ES')
ap.add_argument('--audition', metavar='DIR', help='write one MP3 per voice reading --line')
ap.add_argument('--line', default=LINE)
a = ap.parse_args()
key, region = A.load_env()
cat = json.loads(A.request(f'https://{region}.tts.speech.microsoft.com/cognitiveservices/voices/list', key))
voices = sorted((v for v in cat if v['Locale'] == a.locale), key=lambda v: (v['Gender'], v['ShortName']))
for v in voices:
    print(f"{v['ShortName']:40} {v['Gender']:7} {v.get('Status', '')}")
if a.audition:
    out = Path(a.audition); out.mkdir(parents=True, exist_ok=True)
    for v in voices:
        (out / (re.sub(r'[^A-Za-z0-9_.-]+', '_', v['ShortName']) + '.mp3')).write_bytes(A.speak(key, region, v['ShortName'], a.line))
    print('auditions ->', out)
