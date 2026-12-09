# Sections menu for narrow screens: design

Status: approved in conversation on 2026-12-09 ("use a Sections button, go with your suggestions"). Implementation is on hold until the Catalan language audit has finished.

## Why
On phones the section links (Goals, Culture, Dialogues, ...) sit in a second sticky bar that scrolls sideways. Readers cannot tell that more links are hidden past the edge, and the bar permanently uses a strip of the screen.

## Goals
- On narrow screens, replace the sideways-scrolling bar with a labelled **Sections** button that opens a panel of links.
- The button shows the section being read ("Sections · Culture"), so the reader still sees where they are without opening it.
- Keep the wide-screen bar exactly as it is (sticky, red underline following the scroll).
- Keyboard and screen-reader operable; WCAG 2.2 AA; no page-level reflow at 320px or 400% zoom.

## Non-goals
- No change to wide screens (above 40rem), the homepage, About or Accessibility pages.
- No bare hamburger icon: a visible word is clearer for adult learners.
- No header redesign on wide screens: about 8 sections plus All units, About and the theme switch do not fit one row at 1120px.

## Approaches considered
1. **Burger on narrow screens only (chosen).** Smallest change, wide layout untouched.
2. All links in the header on every width. Wraps or crowds at 1120px; rejected.
3. Keep the scrolling bar and add a fade or arrow cue. Cheaper, but still spends a permanent strip of screen; rejected.

## Decisions
- Breakpoint: `max-width: 40rem`, the same one the header already uses.
- One `nav.subnav` stays in the DOM (same links, same `aria-label="Sections of this unit"`); on narrow it becomes the panel. No duplicate section links.
- On unit pages at narrow width, **All units** and **About** move into the panel (below a divider) and are hidden from the header row, which then holds the brand and the theme switch. This is my call, taken from the suggestion; other pages keep the current header because it already fits.
- Without JavaScript the button is hidden (`needs-js`) and the current scrolling bar remains, so nothing is lost.
- Panel is an overlay under the sticky bar with `max-height` and its own scroll, so short screens still reach every link.

## Left to the builder
Exact spacing, the "·" separator styling, and the animation (none is fine; honour `prefers-reduced-motion` if one is added).
