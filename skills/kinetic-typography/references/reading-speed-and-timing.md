# Reading speed and timing

Load this reference when sizing cue durations, auditing fast text, splitting a sequence into enter/hold/exit phases, or balancing silent clips and audience reading speeds. All numbers below are starting points grounded in public broadcast and streaming readability norms, not rigid laws; stricter client or broadcaster delivery specs always override them.

## Core formula: clean hold only

Never divide text length by total cue duration. A viewer cannot comfortably read text while it is sliding in from behind a mask, dissolving away, or popping letter-by-letter.

```
total_cue_duration = enter + clean_hold + exit
CPS = characters_including_spaces_and_punctuation / clean_hold_seconds
WPM = (word_count / clean_hold_seconds) * 60
```

- **Enter:** typically `0.20–0.40 s` for titles and callouts (`0.10–0.25 s` for crisp UI-adjacent cards or beat cuts). For staggered line or word reveals, count the stagger tail separately—clean hold starts only when the *final* word needed for meaning has settled.
- **Exit:** typically `0.15–0.30 s` (slightly faster than entrance, or a clean cut on beat). Exit never counts as reading time.
- **Minimum cue floor:** about `0.83 s` (roughly 5/6 of a second) even for a one- or two-word card or short caption. Under half a second registers as a flash or glitch rather than a readable statement.
- **Maximum single-cue hold (captions/running text):** about `7.0 s` before splitting or refreshing so viewers joining late are not stuck reading stale lines. Static end cards with URLs or calls to action may stay longer when intentional.
- **Gap between consecutive cues:** leave either a crisp `0.08–0.15 s` visual breath (or a deliberate beat cut) so the eye registers that text changed rather than flickering inside the same spot.

## Starting-point reading speed bands

| Context / audience | Starting CPS (chars/sec) | Starting WPM (words/min) | Typical line cap | Notes |
|---|---:|---:|---:|---|
| Adult captions / running subtitles (Latin) | Up to ~17–20 CPS | ~160–180 WPM | ~37–42 chars/line, max 2 lines | Upper ceiling for calm bottom-zone speech; aim lower (~15–17 CPS) when visuals are busy |
| Children's content (early/mid readers) | ~13–17 CPS | ~120–160 WPM | ~32–38 chars/line, max 2 lines | Prefer simpler vocabulary, natural phrase breaks and extra hold on unfamiliar nouns |
| Display titles / kinetic hooks over motion | ~10–15 CPS | ~100–140 WPM | 1–2 short lines (2–7 words) | Moving backgrounds, decorative fonts and phone glances slow recognition |
| Unfamiliar names, role titles, URLs, numbers | ~8–12 CPS (plus +0.5–1.0 s buffer) | — | 1–2 lines | Readers cannot predict proper nouns or web addresses from context; never rush them |
| CJK / non-Latin scripts | Varies by script density | Check local spec | Shorter char counts per line | Syllabic/logographic scripts pack more meaning per glyph; typical adult CJK caps sit around 4–12 chars/sec depending on script—verify native readability |

## When to slow down further

Add **20–40% extra clean hold** (or cut words) whenever any of these apply:

- **Sound is off** and the text carries 100% of the message.
- **Competing motion** runs behind or beside the text (footage cuts, UI demos, pans, graphs).
- **Phone viewing** while scrolling or in bright glare.
- **Viewer must remember or act** (brand name, URL, promo code, date, price, step instruction).
- **High cognitive load** (technical jargon, negations, comparisons, unfamiliar proper nouns).

**Sanity check:** read the line aloud once at a calm, unhurried pace after the last word lands. If you finish speaking before the hold ends with zero breath left—or have to rush—the cue is too short.

## Fitting tight total runtimes (e.g., 10–15 s silent loops)

When a fixed runtime leaves too little hold for the requested copy, do not speed up reading to squeeze every word in. Fix the budget in this order:

1. **Cut words** inside each beat (replace clauses with 2–5 punchy words).
2. **Merge or drop redundant beats** (3 strong beats beat 5 flashed ones).
3. **Trim enter/exit slightly** (e.g., crisp 0.15–0.20 s cuts instead of sluggish 0.50 s fades) to give time back to clean hold.
4. **Flag the shortfall explicitly** to the producer if all beats and a readable URL end card still exceed comfortable reading speed inside the fixed duration.

## Worked example (invented)

A 12-second silent clinic reminder clip needs three beats:
- Beat 1: `"Spring checkups open now"` (24 chars, 4 words)
  - Enter `0.25 s` + Hold `2.35 s` + Exit `0.20 s` = `2.80 s` (`0.00–2.80 s`).
  - Speed on hold: `24 / 2.35 = 10.2 CPS`, `(4 / 2.35) * 60 = 102 WPM`. Comfortable.
- Beat 2: `"Evening and weekend slots"` (25 chars, 4 words)
  - Enter `0.25 s` + Hold `2.65 s` + Exit `0.20 s` = `3.10 s` (`2.90–6.00 s`, `0.10 s` breath).
  - Speed on hold: `25 / 2.65 = 9.4 CPS`, `91 WPM`. Comfortable.
- Beat 3 (end card): `"Book at oakridge.example"` (24 chars, 3 words + URL)
  - Enter `0.30 s` + Hold `5.20 s` + Exit `0.00 s` (holds clean on loop/poster) = `5.50 s` (`6.10–11.60 s`, plus `0.40 s` clean end frame before loop).
  - Speed on hold: `24 / 5.20 = 4.6 CPS`—ample room to read and recall an unfamiliar domain.

Notice that shortening transitions and giving the URL the longest hold keeps the whole 12-second loop calm and readable without sound.

## Line breaks and orphans

- Break lines at **natural linguistic boundaries** (between phrases, before conjunctions/prepositions, keeping articles with their nouns, numbers with their units, and names together).
- Aim for **visually balanced two-line blocks** (avoid a 38-char top line over a single orphaned 4-char word).
- Keep short titles on one line whenever they fit inside the safe area at comfortable reading size.
- Use CSS `text-wrap: balance` on multi-line display titles when supported, and verify final rendered frames manually—automatic balancing does not always respect phrase meaning in narrow vertical frames.
- For legal, fee, privacy or critical decision notices inside a product UI: **never assign an auto-advancing timer**. Let the reader dismiss or continue on their own clock (aligned with WCAG timing-control principles: moving, blinking or auto-updating content over ~5 seconds needs pause/stop/hide controls, and binding terms must stay open until acknowledged).
