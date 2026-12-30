# Timing, condensation, and line breaks

All numeric targets below are industry starting ranges. An explicit broadcaster, platform, or client spec always overrides them.

## Core timing metrics

Measure every cue directly instead of estimating by eye:

- **Duration (s):** `out_time - in_time`
- **Character count:** visible characters on all lines of the cue combined, excluding formatting tags. Note whether line breaks are included; near strict caps, leave **~0.5–1.0 CPS headroom** so every cue passes under *both* newline-excluded and newline-included counts, and keep numeral style consistent across cues (for example, `"40-gram"` matching `"Bay 3's"` rather than mixing `"forty-gram"`).
- **Reading speed (CPS):** `characters / duration_seconds`
  - Starting ceiling for general adult video: **17–20 CPS** (roughly 140–180 words per minute).
  - Starting ceiling for dense technical, instructional, or children's video: **13–16 CPS** (roughly 125–150 words per minute).
  - Very short cues (for example, `"Wait."` or `"No."`) may appear slightly below minimum character pace without feeling rushed; do not stretch a one-word exclamation across four seconds.
- **Line length (CPL):** characters on the longest single line.
  - 16:9 landscape standard subtitles: **37–42 characters per line** (some European broadcast specs use 37; streaming often uses 42).
  - Vertical portrait sentence captions: **18–28 characters per line** (roughly 3–5 words).
  - Vertical portrait graphic 1–3 word punchy captions: **~10–16 characters per line**, single line preferred.
- **Cue duration:**
  - Starting minimum: **0.83–1.0 s** (roughly 20–24 frames at 24 fps) so viewers register the cue instead of seeing a flicker.
  - Starting maximum: **6.0–7.0 s** so viewers do not re-read finished text involuntarily. Break longer thoughts into two cues.
- **Gap between consecutive cues:**
  - Starting minimum: **~2 frames** (~67 ms at 30 fps, ~83 ms at 24 fps). A brief blank signals that new text has arrived.
  - Exception: some platforms chain cues flush (0 ms gap) for continuous speech; when the client requires zero-gap cues, keep them flush without overlapping. Never allow unintended overlaps between two single-speaker cues.

## Quick reference table (at 20 CPS max)

| Duration | Max chars (at 17 CPS) | Max chars (at 20 CPS) |
|---|---|---|
| 1.0 s | 17 | 20 |
| 1.5 s | 25 | 30 |
| 2.0 s | 34 | 40 |
| 2.5 s | 42 | 50 |
| 3.0 s | 51 | 60 |
| 4.0 s | 68 | 80 |

## Condensing without distortion

When spoken dialogue exceeds the CPS budget, follow this order so you never cut substance before trimming bloat:

1. **Extend `out_time` first (when safe), not the next cue's onset:** if trailing silence follows a cue before the next utterance or shot cut, extend `out_time` by 0.2–0.5 s to buy reading room without changing a word. Keep each cue's `in_time` anchored close to actual speech onset (do not drift a new cue half a second or a full second late after the speaker begins, which breaks lip/audio sync).
2. **Strip filler and false starts:** remove `"um"`, `"uh"`, `"you know"`, `"like"`, `"I mean"`, stutters, and throat-clearing (`"so basically what I'm trying to say is"` → cut to the point).
3. **Tighten wordy phrasing:** replace padded phrases with direct equivalents (`"in order to"` → `"to"`, `"at this point in time"` → `"now"`, `"make a decision"` → `"decide"`).
4. **Never drop protected facts:** keep numbers, decimals, dates, units, percentages, model/version IDs, negations (`"not"`, `"never"`, `"except"`, `"unless"`), caveats, and proper nouns exact. If a technical sentence still slightly exceeds 17 CPS after removing all filler, split it cleanly or note the trade-off rather than falsifying the statement.
5. **Respect verbatim mandates:** legal, regulatory, educational-assessment, and explicit verbatim briefs forbid paraphrasing. Flag the CPS overrun as an editorial note instead of silently rewriting.

## Linguistic line-break priority

Break two-line cues where natural phrasing pauses, never just at the exact character midpoint. From strongest break point to worst:

1. After sentence-ending punctuation (`.`, `?`, `!`).
2. After a comma, semicolon, colon, or dash.
3. Before a conjunction (`and`, `but`, `or`, `so`, `because`, `which`, `that`).
4. Before a preposition (`in`, `on`, `at`, `for`, `with`, `from`, `over`, `under`).
5. Between a long subject phrase and its predicate verb.

**Never break between:**
- An article or determiner and its noun (`the` / `backup`, `every` / `node`).
- An adjective and the noun it modifies (`green` / `status`).
- A preposition and its object (`into` / `staging`).
- An auxiliary/modal verb and the main verb (`will` / `deploy`, `should not` / `skip`).
- A negation and the verb/adjective it negates (`not` / `supported`).
- A person's title/first name and last name (`Dr. Elena` / `Vance`).
- A number and its unit (`450` / `ms`, `12` / `GB`).

**Visual shape:** when grammar gives two equally clean break points, prefer balanced lines or a slightly shorter top line over a wider bottom line. If symmetry forces a bad grammatical split, choose the good grammatical split every time.

## Shot-change snapping rules

Scene cuts reset the viewer's visual attention. A caption crossing a cut slightly early or late triggers involuntary re-reading and looks sloppy.

Use frame-equivalent times (at 24 fps, 1 frame ≈ 42 ms, 2 frames ≈ 83 ms; at 30 fps, 1 frame ≈ 33 ms, 2 frames ≈ 67 ms):

- **Speech ends near a cut:** end the cue at least **2 frames before** the cut (`cut - 2 frames`) rather than spilling 2–6 frames into the next shot. If the gap between speech end and cut is tiny (less than ~0.5 s), snapping cleanly to `cut - 2 frames` avoids flicker.
- **Speech starts just after a cut:** snap cue `in_time` **onto the cut** when speech begins within roughly 1–6 frames (up to ~0.25 s) after the cut, so text and new picture land together.
- **Speech starts well before a cut and lingers barely past it:** pull `out_time` back to `cut - 2 frames` if the cue remains under the CPS ceiling and readable (~>=0.85 s).
- **Speech starts just before a cut (straddle < 0.5 s before cut):** delay `in_time` to start cleanly **on the cut** so the viewer does not see a 3-frame flash right before the image changes.
- **Speech genuinely spans a cut (>=0.5 s / ~12 frames at 24 fps on both sides):** either keep the cue cleanly across the cut with a comfortable hold of at least ~0.5 s on both shots (prefer extending a slightly shorter post-cut tail to ~12 frames / 500 ms when silence allows, rather than leaving an awkward 3–8 frame linger), or split into two separate cues aligned to the cut boundary if each half forms a readable phrase >=0.85 s.
- **Chained cues around a cut:** end cue N at `cut - 2 frames` and start cue N+1 on the cut (`cut`), maintaining the clean 2-frame gap right across the visual transition.

## Reporting timing changes, QA triage, and silent cards

- **Side-by-side timing diff:** after snapping cuts or re-timing cues, state the frame rate and snapping rule once up front, then show a compact cue-by-cue summary with **original vs. updated timestamps**, final duration, visible character count / CPS (noting newline-counting rule when a cue sits near the ceiling), and the rule applied (e.g., `-2f cut snap`, `cut onset`, `trailing-hold extend`).
- **Three-way QA triage:** when reviewing flags from a junior producer or automated linter, label each flag clearly:
  - **Fix** — genuine defect (overlap, wrong millisecond separator, flash cue, dropped negation/number/unit); apply the minimal targeted fix.
  - **Reject** — false positive (already spec-compliant, such as a justified top-lane placement over a locked lower graphic, a valid minimum duration near a cut, or a platform-approved 0 ms gap); leave untouched.
  - **Modify** — real symptom paired with an invalid proposed fix (for example, a genuine CPS spike on a verbatim-mandated cue where paraphrasing is forbidden); document the overrun, explain why the proposed edit cannot be applied, and request timing room or a waiver/escalation.
- **Minimal-diff discipline:** never touch compliant lines, formatting, or cue text just to satisfy personal preference. Report any **unflagged critical defect** you spot (such as a dropped negation, flipped unit, or wrong decimal) at the top.
- **Silent, audio-free signage loops:** when a silent screen carries 100% of the message with zero audio track (lab benchtop monitor, lobby display, kiosk loop), design **1-fact-per-card graphic signage** (short scannable title + clear step indicator + concise rule, never 2-line speech-style subtitle blocks). Do not repeat a headline word-for-word inside its body line, keep safety conditions paired directly with their rule (`DO NOT ... IF ...` or condition first), and keep essential phrases together on the same line.

## Format syntax reminders

- **SRT (`.srt`):**
  - No header line.
  - Sequential integers starting at `1`, blank line between cues.
  - Millisecond separator is a **comma**: `00:02:18,120 --> 00:02:20,480`.
- **WebVTT (`.vtt`):**
  - First line is `WEBVTT`, followed by a blank line.
  - Millisecond separator is a **dot**: `00:02:18.120 --> 00:02:20.480`.
  - Escape literal `<`, `>`, and `&` inside cue text as `&lt;`, `&gt;`, and `&amp;` (`&lt; 500 ms`), because unescaped `<` opens a WebVTT cue tag.
  - Optional cue identifiers (`1` or `cue-01`) and positioning settings (`line:85% align:center`) are valid; keep them clean and supported by web players.
