# Sections Menu Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** On narrow screens, replace the sideways-scrolling section bar with a labelled "Sections" button that opens a panel, and show the current section in the button.

**Architecture:** The existing `nav.subnav` in `site/src/pages/[unit].astro` gains a button as its first child and becomes the panel below 40rem. CSS does the layout; `site/src/scripts/ui.ts` toggles `aria-expanded`/`.open` and the existing scrollspy also writes the current section name into the button. Wide screens are untouched.

**Tech Stack:** Astro 5, plain CSS in `site/src/styles/global.css`, TypeScript in `site/src/scripts/ui.ts`, Playwright (5 projects; `android` and `iphone` are the narrow ones).

**Spec:** `docs/superpowers/specs/2026-12-09-sections-menu-design.md`

**Start only after the Catalan audit has finished** (the user asked to hold implementation until then).

## Global Constraints

- Breakpoint `max-width: 40rem`; above it nothing changes.
- Nav keeps `aria-label="Sections of this unit"`; section link text stays Goals, Culture, Dialogues, Vocabulary, Pronunciation, Grammar, Exercises (existing tests rely on it).
- Button: `<button type="button" id="sections-toggle" class="sections-btn needs-js" aria-expanded="false" aria-controls="sections-panel">`; visible text `Sections`, then ` · <current>` once a section is known.
- The `ul` inside the nav gets `id="sections-panel"`.
- Without JS (`html:not(.js)`) the button is hidden and the current scrolling bar shows.
- Touch targets at least 2.75rem tall (existing `.subnav a` rule); focus ring visible; colours from existing CSS variables; works in light and dark.
- WCAG 2.2 AA; axe must stay clean on all 15 pages in light and dark; no horizontal overflow at 320px.
- No timing or week wording anywhere; no `<noscript>` element; no new adjacent duplicate links (WAVE tests exist).

## Review Focus

- Panel open while the page scrolls or rotates: it must stay usable; closing on `resize` above 40rem avoids a stuck-open state. Test: open at 390px, resize to 900px, panel state resets and the wide bar shows.
- Escape with focus inside the panel closes it and returns focus to the button.
- Choosing a link closes the panel and the target section lands below the sticky bar (not hidden under it).
- Short landscape phone (height under 32rem): every link reachable by scrolling the panel.
- 320px width and 200% text size: no horizontal page scroll, button label wraps or truncates without clipping.

---

### Task 1: Button, panel and toggle behaviour

**Files:**
- Modify: `site/src/pages/[unit].astro:28-38` (nav markup)
- Modify: `site/src/styles/global.css` (after the `.subnav` rules, ~line 124, and inside the existing `@media (max-width: 40rem), (max-height: 32rem)` block)
- Modify: `site/src/scripts/ui.ts` (new block before the scrollspy block, ~line 69)
- Test: `site/tests/site.spec.ts` (new tests near the existing subnav tests, ~line 240)

**Interfaces:**
- Produces: `#sections-toggle` (button), `#sections-panel` (the `ul`), class `open` on `nav.subnav` when expanded; `data-label` span `#sections-current` inside the button for Task 2.

- [ ] **Step 1: Write failing tests** in `site.spec.ts`, narrow projects only (`test.skip(!isNarrow)` using the helper already used for mobile checks):
  - `sections button toggles the panel`: at a unit page, button named `Sections` has `aria-expanded=false` and `#sections-panel` is not visible; click makes it `true` and the 7 section links plus `All units` and `About` visible.
  - `escape closes the panel and returns focus`: open, press Escape, expect `aria-expanded=false` and the button focused.
  - `choosing a link closes the panel and lands below the bar`: click `Exercises`; panel closed; `#exercises` heading top is at or below the sticky bar bottom.
  - `resize above 40rem resets the panel`: open, `setViewportSize(900x800)`, expect the button hidden and all section links visible in the bar.
  - `wide screens show the bar and no button` (non-narrow projects): button not visible; section links visible.
  - `no-JS shows the scrolling bar`: context with `javaScriptEnabled:false`; button hidden, links visible.
- [ ] **Step 2: Run** `cd site && npx playwright test site.spec.ts -g "sections" --project=iphone` and confirm they fail (no button).
- [ ] **Step 3: Markup.** In the nav add the button as first child and `id="sections-panel"` on the `ul`; append two `<li class="only-narrow">` after the sections (`All units` → `${base}#units`, `About` → `${base}about/`), the first carrying the divider class `sep`.
- [ ] **Step 4: CSS.** Below 40rem and with `html.js`: `.subnav` is the sticky bar showing only the button (full width, left aligned, min-height 2.75rem, chevron via CSS border, no box other than a 1px `--line` border); `.subnav:not(.open) #sections-panel{display:none}`; the open panel is `position:absolute; left:0; right:0; top:100%; background:var(--bg); border-bottom:1px solid var(--line); max-height:calc(100dvh - 3.5rem); overflow-y:auto; flex-direction:column` with full-width links. `.only-narrow` is `display:none` above 40rem. `body:has(.subnav) header.site li:has(> .hbtn){display:none}` inside the narrow query so the header row keeps brand + switch. `html:not(.js) .sections-btn` is covered by `.needs-js`.
- [ ] **Step 5: Script.** In `ui.ts` add `setupSectionsMenu()`: toggle `.open` and `aria-expanded` on button click; close on Escape (focus the button), on any link click inside the panel, and on `matchMedia('(min-width: 40.01rem)')` change; guard when the button is absent.
- [ ] **Step 6: Run** the new tests on `iphone`, `android`, `chromium` until they pass.
- [ ] **Step 7: Commit** `git add site/src site/tests && git commit -m "Sections button replaces the scrolling bar on narrow screens"` (with the attribution line).

### Task 2: Show the current section in the button

**Files:**
- Modify: `site/src/pages/[unit].astro` (button gets `<span id="sections-current"></span>`)
- Modify: `site/src/scripts/ui.ts` scrollspy `update()` (~line 82-93)
- Test: `site/tests/site.spec.ts`

**Interfaces:**
- Consumes: `#sections-toggle`, `#sections-current` from Task 1.
- Produces: button text `Sections · <Link text>` of the link currently marked `aria-current="location"`.

- [ ] **Step 1: Write failing test** `button shows the current section` (narrow): scroll to `#culture`, expect button text `Sections · Culture`; scroll to `#exercises`, expect `Sections · Exercises`; at page top expect `Sections · Goals`.
- [ ] **Step 2: Run** it on `iphone`; expect FAIL.
- [ ] **Step 3: Implement**: in `update()`, after choosing `current`, set `#sections-current` textContent to `' · ' + current.a.textContent` when it changed. Keep the visible text as the accessible name (no separate `aria-label`).
- [ ] **Step 4: Run** the test on all five projects; the existing scrollspy tests (~lines 242-260, 388-394) must still pass.
- [ ] **Step 5: Commit** `Show the current section in the Sections button`.

### Task 3: Accessibility, regression and release check

**Files:**
- Modify: `site/tests/a11y.spec.ts` (add an open-panel axe case)
- Modify: `site/tests/site.spec.ts` (reflow test)

- [ ] **Step 1: Add tests**: axe with the panel **open** on Unit 1 at iPhone width, light and dark (zero violations); `no horizontal overflow at 320px with the panel open` (`scrollWidth <= clientWidth`); short landscape (`667x320`): last panel link `About` can be scrolled into view and clicked.
- [ ] **Step 2: Fix** any failures in CSS only (spacing, `max-height`, contrast).
- [ ] **Step 3: Run the full suite** `cd site && npx playwright test`; expected: all pass except the intentional skips (was 479 passed, 156 skipped before this work; new tests add to the passed count).
- [ ] **Step 4: Look at it**: screenshots of Unit 1 at 390px closed, open, and dark mode; check nothing overlaps the sticky bar and the underline follows the scroll on wide screens.
- [ ] **Step 5: Commit** `Accessibility and reflow tests for the Sections menu`, then ask the user before pushing.
