# Catalan dialogue audio kit

Handover from the German Basic pipeline (`german-basic-pipeline/tools/azure_tts.py`). It turns CSV dialogue scripts into
one MP3 per dialogue using **Azure AI Speech** (licensed service). It is not the unofficial `edge-tts` library: the consumer
Edge voices could not be published under CC BY-NC, which is why the German course moved to Azure.

## Setup
1. Python 3 (standard library only) and `ffmpeg` on PATH.
2. Azure portal: create a **Speech** resource (free F0 tier works). Copy `.env.example` to `.env`, fill in the key and region. Never commit `.env`.

## Workflow
1. `python3 tools/azure_voices.py --audition out/auditions` lists the `ca-ES` voices and records each saying one line. Listen, pick one voice per character.
   (Check the catalogue: the voice names in `cast.json` are placeholders.)
2. Edit `cast.json`: one entry per speaker name used in the CSVs. Optional `rate` slows a voice (e.g. `-10%`).
3. Write dialogues as CSV in `audio-lists/csv/` (see `example.csv`):
   `file,kind,order,speaker_or_voice,gender,say,note`. Rows sharing `file` become one clip, in `order`. `kind`, `gender` and `note` are not used by the generator; keep them for your own records.
4. `python3 tools/azure_tts.py --out out/ --dry-run` checks every speaker has a voice. Then drop `--dry-run` to generate. Use `--only FILE` for one clip, `--force` to redo.

## What the generator does
Synthesises each line, trims edge silence, adds a 600 ms pause between speakers (`GAP_MS`), normalises to -16 LUFS, writes 24 kHz mono 48 kbps MP3. Requests are spaced 1.5 s apart and retried on HTTP 429 for the free tier.

## Lessons from the German project
- Fixed voice per character across the whole course; changing a voice later means regenerating everything.
- Keep the script CSV as the source of truth, and audio out of the content repo until licensing is settled.
- Have a Catalan speaker review the text and listen to the results (stress, `l·l`, Valencian/Balearic vs Central pronunciation). `example.csv` was written as a sample and has not been proofread.
- The German pipeline also had paced list clips (alphabet, paradigms) and gender-by-name voice switching for narrators; those are left out here. Ask for `paced_clips.py` / `name_gender()` in the original if needed.
