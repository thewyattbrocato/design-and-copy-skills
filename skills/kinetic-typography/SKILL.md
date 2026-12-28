---
name: kinetic-typography
description: >-
  Use whenever on-screen text moves, appears or disappears on a clock - video titles, lower thirds, quote or lyric clips, social-reel callouts, timed captions, headline reveal animations, kinetic type, variable-font motion - in CSS, SVG, canvas, video editors or motion tools. Covers reading-speed and hold budgets, enter/hold/exit splits, split-text accessibility and shaping-safe scripts, mask and descender clearance, contrast over footage, 16×9/1×1/9×16 safe margins, and captions versus display titles. Not for static page typography (typesetting), picking fonts (typeface-selection), writing headlines (headlines-and-leads), app UI controls (ui-motion), logo marks (brand-identity), or teaching sequence choice (teaching-interfaces).
---

# Kinetic typography

Animated text has one job before style: every word must arrive, sit still long enough to be read, and leave without blocking what matters. Most broken kinetic type fails in the same ways: cues flash too fast, masks slice descenders, splits break screen readers or shaped scripts, bare light text vanishes over footage, and feed overlays bury captions.

## Do not produce

Skip these habits unless the brief explicitly asks for them and accepts the tradeoff:

- Text that starts invisible (`opacity: 0` or `scale(0)`) and stays blank if scripts pause, fail or print.
- Word-by-word or letter-by-letter animation on body paragraphs, FAQs, pricing tables, legal notices or dense instructions.
- Exit fades or wipes counted inside the reading hold.
- Bouncing, spinning, heavy blur, wide tracking sweeps, or pulsing shimmer stacked on the same headline.
- Character-splitting `<span>` loops without preserving the complete phrase for assistive technology, or any character split on Arabic, Indic or other connected scripts.
- Tight `overflow: hidden` masks (`line-height: 1.0` with no vertical cushion) that shear off descenders and diacritics.
- Bare thin white text over bright or busy footage with no scrim, plate or outline.
- Full verbatim voiceover mirrored as bouncing center titles on top of bottom subtitles.
- Auto-advancing financial, legal or policy disclosures that yank terms away before a reader finishes.

## When to use

- Timing title cards, lower thirds, callouts, quote clips, lyric frames or silent social reels so viewers can finish reading.
- Reviewing or fixing CSS, SVG, canvas or editor keyframes for animated headlines, captions or masked reveals.
- Choosing between whole-block, line, word and character choreography, or fixing screen-reader, wrapping and RTL failures from split text.
- Animating a variable-font axis (weight, width, optical size) alongside figures without shifting surrounding lines.
- Building one text placement system across widescreen (16×9), square (1×1) and vertical (9×16) crops with platform overlay chrome.
- Separating calm speech captions from sparse kinetic display titles.

## When not to use

- Static page text, body size, line height, measure or print layout: use `typesetting` if installed.
- Picking, pairing or licensing fonts and loading fallbacks: use `typeface-selection` if installed.
- Rewriting hooks, titles or headlines for punch: use `headlines-and-leads` if installed.
- Routine product UI feedback, buttons, menus, dialogs, loaders and interruptible state transitions: use `ui-motion` if installed.
- Static logos, wordmarks and brand identity marks: use `brand-identity` if installed.
- Deciding whether a still diagram beats a clip, or structuring onboarding lessons: use `teaching-interfaces` if installed.
- Scene-level video editing, multi-shot continuity, camera moves, cursor choreography, voiceover mixing or SRT generation tooling: outside this skill.

An explicit design system, broadcaster delivery spec or legal/platform guideline wins over every starting point below. If an existing animated title is readable, accessible, calm and respects reduced motion, leave it alone and say so.

## Missing facts

Assume these defaults and state them in one line when absent: adult audience, Latin script, sound may be off, phone-distance viewing for vertical video, desktop/laptop viewing for 16×9, CSS/web or frame-based timeline output, system `prefers-reduced-motion` honored. Ask once only when interactive and the answer changes the build (audience age, script/language, target aspect ratio, whether voiceover is present). Otherwise proceed and note your assumptions.

Deliver the requested output first with no preamble: a timing table gets exact timestamps and math; a CSS fix gets runnable code; a critique ranks real defects with fixes and reasons. Keep counts and length caps exact.

## Procedure

1. **Decide whether text should move at all.** Reference copy, terms, fees, FAQs and multi-sentence body text stay static and immediately readable. Reserve timed or kinetic entrances for titles, hooks, sparse callouts and intentional video/reel beats.
2. **Budget reading time from clean hold, not total duration.** Split every cue into **enter + clean readable hold + exit**. Count characters (including spaces) and words, check characters per second (CPS) and words per minute (WPM) against the clean hold alone, and read the line aloud once at a calm pace. See [reading speed and timing](references/reading-speed-and-timing.md).
3. **Pick the coarsest split unit that earns the beat.** Whole block first; line-by-line for editorial headlines; word-by-word for voice- or beat-synced hooks; character-by-character only for rare short Latin accents. Never split shaped/ligatured scripts by character.
4. **Animate one or two properties at a time.** Prefer clip-path/mask wipes, short vertical slides (`8px` to `24px` or ~0.25–0.6em), opacity, or one variable-font axis (with reserved bounds). Skip simultaneous rotate + scale-from-zero + blur + tracking sweeps.
5. **Protect accessibility, wrapping and initial paint.** Keep the full phrase readable to screen readers (`aria-label` on the wrapper or visually hidden text, visual fragments `aria-hidden="true"`). Never replace normal spaces with `&nbsp;` per character. Ensure the resting text renders legibly before JS runs or if animations stall, and pad masks for descenders and ascenders. See [splits, masks and access](references/splits-masks-and-access.md).
6. **Ensure contrast and spatial safety across formats.** Place text over a scrim, solid plate or quiet negative space meeting >= 4.5:1 for small text/captions and >= 3:1 for large display type. Keep one focal text zone at a time (plus calm bottom captions when speech needs them). Respect 16×9, 1×1 and 9×16 overlay safe zones. See [safe areas and captions](references/safe-areas-and-captions.md).
7. **Handle reduced motion and silent viewing.** Under `prefers-reduced-motion: reduce`, remove slides, stagger, variable-axis sweeps and clipping wipes; render legible static text (or a brief calm fade) while keeping readable cue timing intact. Ensure sound-off pieces stay completely understandable visually.
8. **Verify the final frames.** Check `t=0`, settled hold, mid-transition, end frame and reduced-motion output for orphaned single words, sheared descenders, font-fallback jumps, overlapping UI chrome and contrast dips over the brightest footage frame.

## Judgment calls

**Static versus animated.** Default: static text whenever a viewer came to scan, compare, copy or agree to terms (FAQs, pricing, errors, legal/fee notices, long paragraphs). Change to timed/kinetic motion when timing is part of the medium (video, reels, recorded talks, brief launch cards) or a single hero headline earns a restrained entrance.

**Split granularity.** Default: whole block or line-by-line (stagger ~60–120 ms per line). Change to word-by-word only for short beat-synced hooks or karaoke captions where reading order stays clear. Change to character-by-character only on isolated short non-shaped Latin display accents with verified screen-reader parity.

**Captions versus kinetic titles.** Default: keep speech captions calm, toggleable when the player allows, pinned in the lower safe zone, max two lines, no bounce. Never duplicate the entire spoken script as giant bouncing center text. Change only to pull out sparse keywords or key numbers (one zone at a time) when they add structure rather than repeating every word.

**Hold-time margin.** Default: start from published adult reading benchmarks (~17–20 CPS / ~160–180 WPM on clean hold, slower for children ~13–17 CPS), then add margin when text competes with moving footage, introduces unfamiliar names/URLs, appears on a phone glanced at quickly, or asks the viewer to act. Change only when a broadcaster spec sets a stricter ceiling.

**Transition mechanics.** Default: compositor-friendly `transform`, `opacity` and `clip-path`, with clean ease-out entrances (~200–400 ms) and slightly faster exits (~150–300 ms). Change to variable-font `font-variation-settings` only on short isolated elements with reserved layout bounds and a verified fallback font so lines below do not jump.

## Common failures

- **Total cue looks fine, hold is too short** → subtract enter and exit first; recompute CPS/WPM on clean hold only, cut words or extend the clip.
- **Descenders clipped (`g`, `y`, `p`, `j`, diacritics)** → raise line-height above 1.15–1.25 and add top/bottom padding inside the clip/overflow wrapper (using negative margin if layout spacing must match).
- **Arabic or ligatures break into isolated glyphs** → stop character splitting; animate whole block, line or logical-direction mask instead.
- **Text disappears or waits on JS at `t=0`** → render visible semantic HTML by default; apply entrance animation progressively (e.g., CSS `@starting-style`, progressive class, or safe animation trigger).
- **Variable-font weight/width pushes neighboring lines** → reserve fixed height/min-width, isolate on its own line or container, set `font-variant-numeric: tabular-nums` on animated/companion figures.
- **Lower third collides with vertical captions** → pick one zone per moment or reserve a stacked non-overlapping band strictly above the 9×16 bottom chrome zone.
- **Auto-advancing notice hides key terms** → remove auto-advance and bounce; render static scannable text with an explicit user control.

## Quick checks

- Does every cue report enter, clean hold and exit separately, with CPS/WPM calculated on clean hold only?
- Does the sequence meet the minimum readable hold floor (~0.83 s) and avoid flashing above 3 times/sec?
- Is there an intact accessible phrase (`aria-label` or `sr-only`), natural line wrapping on resize and zero per-character splitting of shaped scripts?
- Do masked boxes clear ascenders, descenders and diacritics with room to spare?
- Does contrast hold (>= 4.5:1 small/caption, >= 3:1 large display) against the brightest or busiest background frame?
- Do 9×16 layouts clear top headers, right-side action rails and bottom description/caption overlays?
- Are captions calm and separate from sparse kinetic emphasis—never duplicating full verbatim speech in bouncing type?
- Does `prefers-reduced-motion: reduce` deliver immediate, readable, full-contrast text?

## References

- [references/reading-speed-and-timing.md](references/reading-speed-and-timing.md): load when calculating cue lengths, enter/hold/exit splits, CPS/WPM checks, children vs. adult vs. display pacing, minimum/maximum holds, or silent-reel budgets.
- [references/splits-masks-and-access.md](references/splits-masks-and-access.md): load when writing or reviewing split-text DOM/JS, RTL/Arabic or shaped-script reveals, `clip-path`/`overflow: hidden` masks, variable-font motion, `tabular-nums`, font-loading fallbacks, or `prefers-reduced-motion` rules.
- [references/safe-areas-and-captions.md](references/safe-areas-and-captions.md): load when laying out 16×9, 1×1 and 9×16 formats, speaker lower thirds, title cards, contrast scrims/plates over footage, simultaneous text limits, or captions alongside narration.
