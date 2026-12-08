# Catalan Basic: 12-week course website, design

Date: 2026-12-08. Status: draft for approval.

## Intent and why

A free, open, 12-week beginner Catalan course for adult learners, delivered as a website. It follows the supplied syllabus (`syllabus.txt`: objectives, functional, grammatical and lexical content) and teaches Catalan of Barcelona (Central variety) through a continuous story set in a workplace and the bars and brewery taps where colleagues socialise. Culture of Catalonia and Barcelona is part of the lessons, not an add-on. Public and open: content, audio and images are intended for release under CC BY-NC.

Learners are English-speaking adults with no Catalan (my assumption). Target level is A1 reaching toward A2. The course is for self-study: each unit takes about 1 hour.

## Goals

- 12 units, one per week, each about 60 minutes.
- Each unit has up to 3 dialogues, vocabulary, pronunciation, grammar and exercises, plus a short culture note.
- Full coverage of the syllabus. Every functional, grammatical and lexical item maps to a unit (coverage matrix kept in the repo).
- Grammar is built slowly (see pacing).
- Audio for every dialogue and key vocabulary and pronunciation items, generated with `catalan-tts-kit` (Azure Speech, fixed voice per character).
- Images: one per unit on the landing page, plus images for dialogues and cultural items.
- Interactive, self-marking exercises that work by keyboard and screen reader. Progress is saved on the learner's device only.
- Accessibility: WCAG 2.2 AA, with automated checks that must pass in CI.
- Works in current Chrome, Edge, Firefox and Safari (desktop, iOS, Android).

## Non-goals

- No accounts, server, database, tracking or analytics.
- No Valencian or Balearic course. Those varieties are mentioned in culture notes only.
- No speech recognition or pronunciation scoring.
- Not a full A2 course. The imperfect and periphrastic past are only introduced.

## Anti-goals (failure even if it technically works)

- Audio or text with errors that a Catalan speaker would wince at, shipped without native review.
- Grammar delivered in a rush so that learners memorise tables they cannot use.
- Stereotyped or cartoonish culture. Alcohol as the only social setting.
- Exercises or audio that cannot be used without a mouse or without sound (every audio has a transcript).
- Audio or images published before licensing is checked.

## Constraints

- Cast is 3 recurring characters with fixed voices (Azure `ca-ES`: Joana, Enric, Alba; confirm by audition). Changing a voice later means regenerating all audio.
- Dialogue scripts are CSV in the kit's format (`file,kind,order,speaker_or_voice,gender,say,note`) and are the source of truth for both audio and on-page transcripts. English translations live in a separate file keyed by the same file and order.
- The Azure key is read from `catalan-tts-kit/.env` (not yet present in the folder; the user will supply it). It is never committed.
- The Azure free tier is rate limited (the generator spaces requests and retries).
- Hosting is GitHub Pages under the account `steambeast-a11y`. The URL will be `https://steambeast-a11y.github.io/<repo>/`, so the site needs a configured base path. Creating the repo and enabling Pages are outward-facing steps and need the user's go-ahead at the time.
- `ffmpeg` and Python 3 are needed for audio.
- Native Catalan review is needed. This is a gate before public release.

## Approaches considered

**Course structure**
- A. Story spine: the 3 characters live one story across 12 weeks. **Chosen** by the user. Cohesive, recycles vocabulary, gives the voices identity. Cost: topics are shaped by the story.
- B. Standalone topic units. Rejected: less cohesive.
- C. Syllabus-function-first units. Rejected: reads as a checklist. The syllabus is still tracked through the coverage matrix.

**Framework**
- Astro, static output. **Chosen.** Near-zero client JavaScript, good accessibility defaults, content collections for units, interactive exercises as small islands. Next.js static export (heavier than needed), Eleventy (more hand-written JS for exercises) and plain HTML (repeated layout) were rejected.

**Exercises**
- Interactive, self-marking in the browser. **Chosen.** Static answer reveal and printable worksheets were rejected for now. A print stylesheet is optional later.

**Hosting**
- GitHub Pages. **Chosen.** Netlify, Cloudflare Pages and own server were rejected.

## The story and cast (builder's proposal, to refine)

Setting: Barcelona. A newcomer starts work at a small company (a design and software studio in Poblenou; the builder may adjust the industry). Colleagues take them to bars, a vermuteria, a market and a craft-brewery taproom. Non-alcoholic options (cervesa sense alcohol, orxata, suc, cafè) appear throughout so nobody is excluded.

Three characters, one fixed voice each:
- **Alba**, the newcomer, new to the city (Azure voice Alba).
- **Marta**, a local colleague and team lead (voice Joana).
- **Jordi**, a colleague who knows every taproom in the city (voice Enric).

The old placeholder "Narrator F" in `cast.json` is dropped. Instructions and unit intros are read on the page, not voiced, unless the user wants a narrator.

Dialogue style: natural, short, 6 to 10 lines. Formal register (vostè) is touched once, in the phone and email unit. Learners are otherwise taught the informal *tu*.

## Unit map and grammar pacing

Each unit: 3 dialogues at most, about 12 to 18 vocabulary items, a pronunciation focus, one main grammar point, exercises, and a culture note.

| Wk | Unit (story beat) | Functions | Grammar | Lexis | Pronunciation | Culture |
|---|---|---|---|---|---|---|
| 1 | Hola! First day at the studio | greetings and leave-taking, introducing oneself and others, thanks | subject pronouns, present of *ser*, definite and indefinite articles (intro) | personal information, countries, numbers 0 to 20 | alphabet, 7 stressed vowels overview | Catalan and Spanish in Barcelona, greetings and *dos petons* |
| 2 | Qui és qui? Meeting the team | asking for and giving information about people, forms | *ser* and *tenir*, gender and number of nouns and adjectives, *què / qui / com* | professions, workplace, family basics | open and closed *e* and *o* | names, surnames, official forms (*DNI*, *NIE*) |
| 3 | On vius? Finding a flat in Gràcia | describing places, requesting information | *estar*, *hi ha*, prepositions of place, numbers 21 to 100 | home and address, rooms, furniture | final consonants, silent *r* | neighbourhoods of Barcelona, *barri* life |
| 4 | Un dia de feina | describing routine, telling time | present, regular verbs in *-ar*, adverbs of time, days and months | workplace, schedules | reduced vowels (unstressed *a, e*) | working hours, long lunch and *menú del dia* |
| 5 | El telèfon i els missatges | phone conversations, arranging a meeting, asking for repetition | present, *-re* and *-ir* verbs, demonstratives, *haver de* (obligation), interrogatives | phone phrases, emails, dates | reduced vowels (unstressed *o* to *u*), asking how to say or spell a word | formal and informal address, *vostè* and *tu* |
| 6 | Pel carrer i amb el metro | asking for and giving directions, requesting assistance | irregular present (*anar, fer, poder*), ordinals, prepositions of direction | city and transport, T-casual, signs | *l·l* and *ny*, *ll* | metro, Rodalies, Bicing, signage in Catalan |
| 7 | Anem a fer un vermut | ordering, asking and refusing permission, offering | *voler* and *poder*, possessives, conjunctions *i, ni, o* | bars, drinks, tapas | consonant clusters, stress and accents | vermut culture, *tapes*, tipping |
| 8 | Al mercat | shopping, expressing quantity and wishes | partitives, quantities, adverbs of quantity, numbers beyond 100, prices | food, market, clothes basics | *x, tx, ig*, voicing at word end | markets (Boqueria and neighbourhood markets), *pa amb tomàquet*, seasonal food |
| 9 | La cervesera artesana | recommending, expressing opinions, agreeing and disagreeing | direct-object pronouns (strong and weak forms, simplified), *perquè* and *però*, comparisons | craft beer and taproom vocabulary, adjectives of taste | intonation of questions and exclamations | craft beer scene, *cervesers*, local brewing and Catalan-language labels |
| 10 | Temps lliure i la universitat | hobbies, invitations, refusing, suggestions | indirect-object pronouns (intro), present of reflexives, imperative (intro, *tu* forms) | hobbies, sport, the university (campus, courses) | rhythm and sentence stress | universities, *castells*, football and *esport* |
| 11 | La festa major | congratulating, narrating a recent event | periphrastic past (*vaig + infinitive*), time expressions of the past | festivals, weather, clothing | sentence intonation in narrative | Sant Jordi, Festa Major de Gràcia, *correfocs*, *Castanyada* |
| 12 | Com ha anat? Looking back, looking ahead | paraphrasing, self-correcting, summary, farewells | imperfect (very light, mainly *era, tenia, hi havia*), review of all tenses | review, personal narrative | review, listening for reduced vowels | the Catalan language today, where to keep learning |

Syllabus coverage is checked in `docs/coverage.md` (to be created): every syllabus line points to the unit or units that teach it. Items still missing after drafting are placed explicitly. Turn taking, paraphrasing, asking for repetition and self-correction recur as short "Conversation tools" boxes across units.

## Unit page structure (target 60 minutes)

1. Intro and objectives (2 min).
2. Dialogues: up to 3, each with audio, transcript, translation toggle, comprehension check (15 min total).
3. Vocabulary: audio per word, example sentence, flashcard-style self-test (10 min).
4. Pronunciation: short explanation, minimal-pair listening, repeat-after-me audio (8 min).
5. Grammar: one concept, examples drawn from the unit's dialogues, short explanation in plain English (10 min).
6. Exercises: gap-fill, matching, multiple choice, listening, ordering. About 8 to 12 items, instant feedback (12 min).
7. Culture note with image (3 min).

All timings are estimates until a test learner has run through a unit.

## Site design

- Landing page: course title, short description, 12 unit cards in a grid (unit number, title, one-line goal, image, estimated time, local progress tick). Link to "About", "Accessibility statement", "Licence and credits".
- Unit pages at `/unit-01/` through `/unit-12/`, with previous and next links and an in-page contents list.
- Styling: modern CSS, no heavy UI framework, system font stack or one self-hosted variable font, light and dark themes, responsive down to 320 px, respects reduced motion.
- Accessibility specifics: semantic landmarks and headings, skip link, visible focus, contrast AA or better, `lang="ca"` on Catalan text, text alternatives for all images, transcripts for all audio, no autoplay, audio controls operable by keyboard, exercise feedback announced to screen readers (ARIA live regions), no time limits, forms with labels, 200 percent zoom and text spacing survive. An accessibility statement is published.
- Audio: MP3 (the kit's output, 24 kHz mono) through the native `<audio>` element, which plays in all target browsers.
- Images: generated with ChatGPT from prompts I write after the language content is final. Until then, the layout uses neutral placeholders with final alt text. Astro's image pipeline serves responsive WebP or AVIF. Style guide for consistency (one illustrative style, recurring character look, no real people or brands) is part of the prompt document.
- Content in Astro content collections: one folder per unit with structured data (vocab, grammar, exercises) and dialogue references.

## Quality checks (all must pass before publishing)

- Automated accessibility: axe-core and pa11y across every page, Lighthouse accessibility score of 100 and performance budget, HTML validation, link checking, in CI.
- Manual accessibility: keyboard-only run of every exercise type, screen reader spot checks (NVDA with Firefox and Chrome, VoiceOver with Safari), 200 percent zoom, high-contrast mode.
- Cross-browser: Playwright runs on Chromium, Firefox and WebKit, with manual checks on a real iPhone and Android if available.
- Language: dialogues, vocabulary, grammar notes and exercise answers reviewed by a native Catalan speaker, and audio listened to. I can do an automated consistency pass but it is not a substitute. No Catalan audit skill is installed here.
- Timing: one unit run through by a test learner to confirm about 60 minutes.

## Deployment plan (we work through these steps together)

Each step ends with something you can look at, and I stop for your approval before moving on.

0. **Approve this design.** Then I write the implementation plan.
1. **Foundations.** Create the Astro project in `catalan-basic/site`, base path and layout, accessibility tooling and CI config, local dev run. Decide the repo name (suggested `catalan-basic`, giving `https://steambeast-a11y.github.io/catalan-basic/`). *Choice:* repo name, public or private until launch.
2. **Voices and licensing.** Run the audition for the three characters, you listen and confirm, `cast.json` updated. Check Azure's terms for publishing generated audio under CC BY-NC before any bulk generation. *Choice:* which voice for each character, and speaking rate for learners.
3. **Unit 1 vertical slice.** Full Unit 1: dialogues (CSV and translations), vocabulary, pronunciation, grammar, exercises, audio, placeholder images, and the landing page. We review it end to end and fix the template before multiplying it. *Choice:* tone and difficulty, how much English the explanations use.
4. **Content batches.** Units 2 to 4, 5 to 8, 9 to 12, each batch written, generated and checked, with the coverage matrix updated. *Choice:* adjustments to the story and unit order.
5. **Image prompts.** For every unit tile, dialogue and culture item, a ChatGPT prompt with a shared style guide. You generate, I place images and write alt text. *Choice:* illustration style (for example, flat vector, watercolour, or linocut).
6. **Quality pass.** Automated and manual accessibility, cross-browser testing, native review of Catalan, timing check.
7. **Licensing gate.** Confirm that Azure's terms allow publishing the generated audio under CC BY-NC (the kit notes this was the reason for Azure), decide the licence text and credits for images. If this is not confirmed, the site launches without audio or private.
8. **Publish.** Push to `steambeast-a11y/<repo>`, enable Pages with a GitHub Actions workflow, verify the live site, and add the accessibility statement. Creating the repo, pushing and enabling Pages happen only with your explicit go-ahead.
9. **Afterwards (optional).** Print stylesheet, extra review units, additional dialogues.

## Builder's calls (marked as my decisions, not agreed with the user)

- **Syllabus is the contract, the unit map is not.** `syllabus.txt` is in the project folder. Every syllabus line must be taught somewhere. The unit order in the table may be reshuffled if the coverage matrix shows a gap. `docs/coverage.md` is built first, in step 1.
- **Imperfect and periphrastic past** stay at "introduced, recognised, lightly practised" because the syllabus lists them but the pacing is slow. Full control is not a goal.
- **Only 3 voices.** No fourth speaker. Shop, bar and street interactions are written so the third party is off-stage or reported (for example, a bartender's reply appears as text or is summarised), or one of the three characters plays the role (Jordi as a bartender friend, Marta as a stallholder cousin). If this feels forced in Unit 1, we revisit adding a minor voice.
- **Character names are final**: Alba, Marta, Jordi. If the audition changes the voice for a character, the voice changes, never the name.
- **Explanations** are in plain English with short examples from the dialogues. Revised after the Unit 1 review.
- **60 minutes is a target.** If a test learner needs 90, I cut content rather than change the claim.
- **Repo layout:** the whole `catalan-basic/` folder is the repo (`site/`, `docs/`, `catalan-tts-kit/`). `.env` and `out/` are gitignored. Pages deploys only the built `site/dist`.
- **Audio per batch:** Catalan text is reviewed before audio is generated, to avoid regenerating.
- **Licensing check moves earlier** to step 2, before heavy audio work. The site is built so audio is optional: every audio has a transcript and every exercise has a text path, so it degrades to a no-audio site if licensing fails.
- **User decisions (2026-12-08):** design approved. Azure licensing for CC BY-NC audio is confirmed by the user, so step 7 is only a record of that confirmation. Mobile checks use Playwright device emulation (iPhone and Android profiles, touch, small viewports) instead of real devices. Emulation does not replace real screen readers, so VoiceOver and TalkBack checks stay listed as deferred. Still open: native reviewer, repo name (default `catalan-basic`), and the `.env` file.
- **CI** runs axe, pa11y, Lighthouse, HTML and link checks, and Playwright on three engines. Checks that need real devices or screen readers are listed as deferred if no device is available.

## What is left to the builder

Visual design details, exercise component implementation, the exact vocabulary lists, dialogue wording, test tooling versions, and CI configuration.

## Open items needing the user

- The `.env` with the Azure key placed in `catalan-tts-kit/`.
- Repo name and visibility.
- Who will do the native Catalan review, and when.
- Confirmation that audio licensing under CC BY-NC is acceptable under Azure's terms.
