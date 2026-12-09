# Brief for authoring one unit (Units 3 to 12)

You write ONE file: `tools/units/unitNN.py`. Do not edit any other file in the repo. Do not generate audio, run Playwright, touch `site/src`, git, or other units' files.

## Read first
1. `tools/units/unit02.py` – the template. Copy its structure exactly (DIALOGUES dict, UNIT dict, `build(UNIT, DIALOGUES)`).
2. `tools/unitlib.py` – what `build` does and the sprite block rules. `site/src/components/Block.astro` – the block types (`h3`, `p`, `ol`, `grammar-table`, `phrases`, `grid`, `table`, `list`) and the inline markup (`{{ca|text}}` = Catalan span, `**bold**`).
3. `docs/superpowers/specs/2026-12-08-catalan-basic-course-design.md`, lines 64-110 (story, cast, unit map, grammar pacing). Your unit's row is the contract for functions, grammar, lexis, pronunciation, culture.
4. `syllabus.txt` (repo root, 77 lines): the syllabus the course must cover. Make sure the items your unit row covers are really taught.
5. `site/src/data/course.ts` – your unit's title and goal. Use them verbatim for `title` and `goal`.
6. `tools/units/unit01.py` does not exist (Unit 1 is already JSON); `site/src/data/unit-01.json` shows Unit 1's content and `unit-02.json` Unit 2's. Read the previous unit's file if it exists (`tools/units/unit{NN-1}.py`) to continue its story and avoid repeating vocabulary.

## Hard rules
- **Language:** standard Central Catalan (IEC norms), informal *tu* everywhere, except Unit 5 where *vostè* is introduced for one formal phone call. Natural, short sentences. Adult beginner level (A1 rising to A2 by Unit 12). Include non-alcohol options whenever drinks appear.
- **Speakers in DIALOGUES are only `Alba`, `Marta`, `Jordi`** (three fixed voices). `Teacher` is only used automatically for word lists. No other speaking characters: if a waiter or shopkeeper is needed, one of the three plays that role, or the third person is described.
- **Grammar pacing:** teach only the grammar in your unit's row plus what earlier rows already taught. Dialogues may contain a few unexplained chunks, but then flag them in the intro ("Learn as set phrases (explained later): ...") like Unit 2 does. Grammar section: 1 main point, built slowly, examples taken from the unit's own dialogues, plain English, 3 to 6 blocks plus tables.
- **Structure per unit (about 60 minutes):** `minutes` must sum to 52-68 (dialogues ~15, vocabulary ~10, pronunciation ~8, grammar ~12, exercises ~12, culture ~3). 3 dialogues of 5 to 10 lines each, each with `translations` of the same length and a `check` question (3 options, `answer` index; vary which index is right). 14 to 18 vocabulary items with an example sentence each. `vocabularyExtras`: a `phrases` "Conversation tools" block (4-6 phrases; recurring turn-taking, asking for repetition, paraphrasing, self-correction items from the syllabus) and, where it fits, a `grid`/`list` (numbers, days, months, etc.). `pronunciation.blocks`: 2 or 3 sprite blocks (`table`, `list` or `grid`) for the unit row's pronunciation focus. Exactly 10 exercises `e1`..`e10` mixing `choice`, `gap`, `match`; one listening exercise (`'audio': 'unitNN-dX.mp3'`, X = the dialogue it uses). Gap-fill must have a single obvious answer (list alternatives in `answers` if needed). Every exercise has an `explain`.
- **Sprite blocks:** each item in `say` is spoken separately, so keep each item a single word or short phrase **without commas, dashes or full stops inside** (the slicer finds item boundaries by silence; a pause inside an item breaks it). `grid` items are `[label, name]` or `[label, name, '/IPA/']`; `table` items `[col1, col2, col3]`; `list` items `[word, description]`. `say` has one entry per item; use `'text|IPA'` only if the voice mispronounces a word.
- **Culture:** exactly 3 paragraphs, accurate and specific to Catalonia/Barcelona, no invented statistics, no claims you are unsure of (if unsure, say less and add a note in `reviewNotes`). Respectful, neutral on politics; present the language factually. `imageAlt` describes the picture in one sentence.
- **`imageScene`:** 3 to 6 sentences for an image generator: a concrete scene from this unit with the named characters (Alba, Marta, Jordi) doing something that shows the culture topic, in a specific Barcelona location. No legible text needed in the image, at most a couple of tiny hand-lettered signs.
- **`reviewNotes`:** a list of strings: every Catalan form, rule, cultural fact or IPA you are not fully sure of, so a native reviewer can check it. Be honest; do not leave it empty unless every item is a safe, common form.
- Keep the story going: Alba's life in Barcelona unfolds across the units in the order of the unit map; refer back to people and places from earlier units when natural.
- `UNIT` keys, exactly as in unit02.py: `number, slug ('unit-NN'), title, week, goal, objectives, minutes, story, dialogues, vocabulary, vocabularyExtras, pronunciation, grammar, exercises, culture, imageScene, reviewNotes`. Dialogue ids `d1 d2 d3`.

## Check your work (must all pass)
```
python3 tools/units/unitNN.py                      # writes site/src/data/unit-NN.json and the audio CSV; must print the line/clip counts
python3 tools/make_image_pack.py N                 # writes docs/image-prompts/unit-NN-culture*
cd catalan-tts-kit && python3 tools/azure_tts.py --out /tmp/x-NN --csv audio-lists/csv/unitNN.csv --dry-run
```
(`--dry-run` makes no network call.) Then re-read your whole file once as a Catalan teacher: spelling, accents, gender/number agreement, article choice (el/la/l'), apostrophes, that every `translations` entry matches its line, and that each exercise answer is actually correct and unambiguous.

## Final reply (short)
Report: file written, counts (dialogue lines, vocab, exercises, minutes total), the grammar point taught, and the top 3 things most worth a native reviewer's attention. Do not paste the file.
