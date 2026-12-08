# Catalan Basic

Free 12-week beginner Catalan course for adults (Astro site in `site/`, audio scripts in `catalan-tts-kit/`).
Design: `docs/superpowers/specs/`. Plan: `docs/superpowers/plans/`.

## Run
    cd site && npm install && npm run dev      # http://localhost:4321/catalan-basic/
    npm test                                     # builds, serves on :4322, runs Playwright (axe, behaviour, 3 engines + 2 phone profiles)

## Add audio for a unit
    cd catalan-tts-kit && python3 tools/azure_tts.py --out out/unitNN --csv 'audio-lists/csv/unitNN.csv'
    cp out/unitNN/*.mp3 ../site/public/audio/
Needs `catalan-tts-kit/.env` (never committed) and `ffmpeg`.

## Status
Units 1 and 2 built. Units 2 to 12 are built one at a time, each on approval.
Node note: Astro 5 is pinned because the installed Node (22.22.1) is below Astro 7's minimum.

## Forcing a pronunciation
In a dialogue CSV, put `ipa:<IPA>` in the `note` column to make Azure say that line with the given IPA
(for example `ipa:ˈʒe` for the letter name *ge*). Used for the alphabet; IPA from
https://en.wikipedia.org/wiki/Catalan_orthography (Standard Catalan, IEC).
