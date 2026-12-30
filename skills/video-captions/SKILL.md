---
name: video-captions
description: >-
  Use whenever timed video captions, subtitles, or on-screen video text are written, formatted, audited, styled or timed, in any words - "clean up this SRT", "my Reels captions get cut off by the buttons", "make these subtitles accessible", "check these WebVTT cues", "keep captions off the lower third", "this transcript runs too fast to read": closed captions (.vtt, .srt), open burned-in captions, SDH speaker IDs and non-speech audio cues, reading speed (CPS/WPM), line width and linguistic line breaks, cue duration and gaps, shot-change snapping, vertical portrait and landscape 16:9 safe zones, contrast plates, and on-screen callouts over video. Not for writing spoken scripts, FFmpeg or Whisper CLI commands, translation, static page typography, or in-product onboarding copy.
---

# Video captions

Captions make speech and essential audio readable at the speed of the picture without covering what the viewer needs to see. Match the delivery format to the platform, keep timing and line breaks gentle on the eye, protect contrast and safe zones, and preserve every fact, number, and negation.

## Do not produce

Skip these common defaults unless the brief explicitly asks for them by name.

- Raw auto-transcript dumps: 3- or 4-line blocks, stray punctuation, unedited filler pushing reading speed past a comfortable pace, or missing capitalization and speaker changes.
- Word-by-word bouncing, flashing, or rainbow-highlighted karaoke captions on calm tutorials, interviews, documentaries, technical demos, or B2B explainers.
- Unbacked thin white text floating directly over bright, busy, or high-contrast moving footage.
- Burned-in full verbatim transcripts stacked over dense slides, code editors, or paragraphs of on-screen text.
- Vertical captions tucked into the bottom strip, right button rail, or top header chrome where social apps draw handles, descriptions, and icons.
- Cues that straddle a scene cut by a few frames or flash briefly across a shot boundary.
- Invented dialogue, altered technical terms, softened negations ("not" dropped), or altered numbers when condensing fast speech.

## When to use

- Cleaning up, re-breaking, re-timing, or validating `.srt` or `.vtt` caption files.
- Adding SDH (subtitles for the deaf and hard of hearing) speaker labels and non-speech sound descriptions.
- Condensing fast speech into readable cues while keeping meaning, numbers, and names intact.
- Aligning caption in/out timestamps to shot changes and edit boundaries.
- Choosing between closed sidecar captions and burned-in open captions for a distribution surface.
- Auditing or mocking up caption placement, safe zones (16:9, vertical portrait, 1:1), contrast treatments, or lower-third coexistence.
- Deciding what short on-screen video text adds value versus duplicating narration.

## When not to use

- Static typography on articles, web pages, slides, or documents: use `typesetting` if installed.
- Layout grids for webpages, dashboards, or static graphics: use `layout-structure` if installed.
- In-product teaching overlays, help articles, onboarding tours, or choosing whether to use a clip at all: use `teaching-interfaces` if installed.
- Embedding a finished demo clip on a launch or portfolio page (poster frame, play controls, reduced-motion fallback): use `showing-work` if installed.
- Dense written prose or non-video alt text and notices: use `plain-language-and-accessible-copy` if installed.
- Tightening written copy meant to be read silently: use `editing-and-cutting` if installed.
- Interface animations, transitions, and CSS motion curves: use `ui-motion` if installed.
- Spoken video scripting, shot lists, editing rhythm, speech-to-text tool setup (Whisper, FFmpeg), and translation/localization idioms: outside this skill.

An explicit user instruction, publisher spec, or platform ingest rule beats every default below. If a supplied `.srt` or `.vtt` file already meets reading speed, line-length, break, duration, gap, and accessibility basics, say so clearly and leave it alone (at most one or two minor optional notes). Do not rewrite clean work just to show activity.

## Missing facts

Start from these defaults and state them in one short line when relevant: general adult audience, closed WebVTT for web/player distribution (burned-in only when the platform strips sidecar tracks), 16:9 landscape unless vertical/social is named, 24–30 fps timeline for frame-gap math, English reading-speed baselines. Ask only when a real decision depends on it and someone can answer; otherwise proceed and state your assumption.

Deliver what was asked for first: a fixed `.srt`/`.vtt` gets the fixed file (with a compact original-vs-updated table when timing changes), an audit gets severity-ranked findings with exact cue numbers and timestamps, a layout request gets the clean visual mockup or spec, and a narrow single-surface mode-choice question gets a direct recommendation with practical trade-offs — without dumping unrequested CSS or formula sheets. When a brief covers **multiple delivery surfaces or an ambient/large-screen display**, provide concrete baseline specs per surface (mode, reading speed/CPL, distance-scaled sizing, safe clearance, glare/contrast, and motion limits) so production can execute directly. When pushing back on a stakeholder request (such as burning a full script on screen), open with a concise, forward-ready executive summary that validates their real goal, checks actual pacing math before suggesting cuts, and includes one concrete illustrative example.

## Procedure

Scale to the ask: a narrow single-surface mode-choice question stops after step 1 with practical trade-offs; a multi-surface or signage delivery brief includes concrete baseline specs per surface (steps 1, 2, 7, 8); a clean-file check verifies and approves rather than rewriting; a layout mockup focuses on steps 7–8.

1. **Pick the caption mode.** Default to toggleable closed captions (`.vtt` or `.srt`) on web players, docs, LMSs, and video platforms that accept sidecar tracks (easy to edit, localize, search, and toggle without re-rendering video). Use burned-in open captions when distribution strips sidecars (native autoplay social feeds) or when the brief explicitly asks for styled graphic captions.
2. **Audit or calculate timing first.** For every cue, compute duration (`out - in`), visible character count (excluding formatting tags; note both newline-excluded and newline-included counts near strict caps), and reading speed (`chars / duration` in CPS). Leave roughly **0.5–1.0 CPS headroom** below any strict ceiling so cues stay compliant under both newline-excluded and newline-included counters. Check minimum and maximum cue durations, overlaps, and inter-cue gaps. See [timing and breaks](references/timing-and-breaks.md).
3. **Preserve clean inputs; condense only when over budget.** When adding SDH or adjusting timecodes around cuts on an existing approved file, keep original spoken phrasing, line breaks, and dialogue onset timestamps verbatim unless a cue genuinely overlaps or breaks readability (never rewrite approved text during a timing-only pass). In QA triage, label each flag **Fix** (real defect), **Reject** (false positive; leave untouched), or **Modify** (real symptom paired with an invalid proposed fix, such as paraphrasing a verbatim-mandated line). If speech runs faster than the target CPS, tighten filler words, false starts, and redundant echoes first — never trim natural reactions to pay for redundant on-camera speaker labels. Never remove negations, quantities, units, conditions, proper nouns, or technical terms. When extending timing for breathing room, extend `out_time` into trailing silence — never push the *next* cue's `in_time` far past when the speaker starts talking.
4. **Cap lines and break at grammar.** Maximum two lines per cue for standard subtitles (one line is fine for short utterances). Break at punctuation or clause boundaries first, keeping articles, prepositions, auxiliaries, and modifiers glued to the words they govern, and never split a person's full name. Aim for balanced or slightly bottom-heavy lines.
5. **Snap cues to shot changes.** When cut timecodes are supplied, state the snapping rule once up front and avoid straddling a cut by only a few frames or leaving a tiny gap right before or after a cut. End cues slightly before the cut or start cleanly on the cut; if speech genuinely bridges a cut, carry enough readable duration on both sides or adjust within natural speech rhythm. Present timing edits with original and updated timestamps side by side. See [timing and breaks](references/timing-and-breaks.md).
6. **Add SDH cues accurately and with restraint.** Use the lightest clear speaker attribution: leave established visible solo speakers unlabeled, use `- ` dialogue dashes for two speakers sharing one cue, and add explicit text labels (including an explicit off-screen tag, never italics alone) for off-screen voices, entrances, or ambiguous framing. Label meaningful non-speech audio (source, location or distance, music mood/instrumentation/stops, reactions, and meaning-reversing tone such as `[sarcastic]`) in a consistent bracketed style — keep concrete detail instead of flattening sounds into vague tags or adding spoilers. Skip noises that are plainly visible and add no meaning (routine footsteps shown on screen). Preserve exact spelling and punctuation conventions. See [SDH and accessibility](references/sdh-and-accessibility.md).
7. **Protect legibility and safe zones.** Ensure strong contrast against every frame (target at least 4.5:1 via a semi-opaque backing plate or bold weight with crisp outline plus subtle shadow). Keep captions clear of platform chrome, speaker mouths/eyes, lower thirds, and essential UI controls. When a lower third shares the frame with captions, prefer keeping captions anchored in their expected lower safe lane and placing the compact lower third cleanly in a separate non-overlapping lane above or beside them; shift captions to the top-safe band only when a locked lower third, code bar, or speaker chin occupies the bottom lane. See [safe zones and styling](references/safe-zones-and-styling.md).
8. **Respect explicit creative styles and motion limits.** If the brief explicitly requests short 1–3 word high-energy social captions, center-lower placement, or a specific brand highlight color, deliver that full creative craft faithfully: bold display sizing, beat-synced pacing, a clean visual safe-zone diagram distinguishing organic vs. paid-ad bottom chrome when relevant, and crisp contrast — never flatten it into timid broadcast subtitles. Keep `prefers-reduced-motion` accurate (it protects DOM/HTML overlays only, never burned-in MP4 pixels) so baked-in motion stays restrained and non-flashing (< 3 Hz). When auditing CSS/specs, rank findings by severity (critical, major, minor) and verify every drop-in CSS fix renders cleanly without conflicting wrap or box rules.
9. **Double-check outputs mechanically.** Before replying, re-verify sequential cue numbering, valid timestamp syntax (comma `,` milliseconds in `.srt`, dot `.` milliseconds in `.vtt`, `WEBVTT` header in `.vtt`), WebVTT entity escaping (`&lt;`, `&gt;`, `&amp;` for literal `<`, `>`, `&` inside cue text), consistent numeral formatting across cues, strictly increasing times with no accidental overlaps, computed CPS/CPL values (with ~0.5–1.0 CPS headroom), and intact facts.

## Judgment calls

- **Closed vs. open captions.** Default to closed sidecar tracks (`.vtt`/`.srt`) so viewers can toggle, resize, restyle, search, localize, and fix typos in plain text without re-rendering video — keeping dense screens uncluttered. For technical embeds, also mention pairing copyable text/snippets below the player when viewers need to read or copy commands directly. Change to burned-in open captions when the target feed drops sidecars, is primarily watched muted on autoplay, or the brief explicitly specifies stylized graphic captions (keeping a clean sidecar version for web/docs).
- **Line width and word count.** Default starting caps: about 37–42 characters per line for 16:9 standard captions; about 18–28 characters per line (roughly 3–5 words) for vertical portrait sentence captions; up to about 12–16 characters per line when the brief calls for large 1–3 word punchy social captions. Change when a platform or broadcast spec publishes tighter limits.
- **Reading speed.** Default starting ceilings: about 17–20 CPS for general adult content (~140–180 WPM) and about 13–16 CPS for children's, dense technical, or second-language instructional video. Change when a client spec sets a firmer cap or when short, common exclamations briefly spike higher without hurting readability.
- **On-screen text vs. full transcript vs. silent visual signage.** Default to keeping on-screen graphics brief (keywords, numbers, section labels) so spoken narration and visuals complement each other instead of competing; leave verbatim speech to toggleable captions. Change when there is **no audio track** (silent kiosks, benchtop loops, ambient monitors): treat the piece as **graphic signage cards** (one self-contained fact per card with a scannable title, clear visual step number, bold condition-first safety callout, and generous hold time) rather than 2-line speech-style subtitle blocks—and never repeat headlines verbatim inside body lines.
- **Line balance.** Default to balanced or bottom-heavy two-line blocks (slightly shorter top line, slightly longer bottom line) so the eye lands near the focal point with a short sweep. Change when keeping a syntactic unit intact requires a top-heavy split — grammar always beats visual pyramid symmetry.
- **Speaker ID format.** Default to the lightest clear attribution hierarchy: **unlabeled** for an established, visible solo on-camera speaker; **leading hyphens (`- `)** for two speakers in the same cue (one speaker per line, 2 characters instead of verbose prefixes); and **explicit text labels** (`NAME:`, `[Name]`, or `NAME (off-screen):` / `[Name, off-screen]` — never italics alone for off-screen speech) only when a voice is off-screen, enters/returns, or cannot be disambiguated by lips. Count all label characters inside CPS; never mix competing label formats for the same role, and switch redundant on-camera prefixes off before cutting spoken words. Change to persistent speaker labels only when a broadcaster or house spec requires them.
- **HTML layout/preview builds.** When asked to build a caption safe-zone or layout sheet in HTML, keep it self-contained and fit the entire showcase cleanly inside a **1280×800** viewport (`height: 800px` flex/grid column budget: header + 2-up frames + spec strip + footer with `>= 12 px` gaps and zero vertical overflow or overlapping bottom rows/pills). Use realistic mock video frames (not blank gray boxes), place the "collision" caption visibly across a bright unbacked patch as well as overlapping chrome, keep coordinate labels clear of status badges, and make contrast immediately readable.

## Common failures

- **Using `.srt` dots, `.vtt` commas, or raw `<` in WebVTT** → `.srt` uses `00:01:42,250 --> 00:01:44,500`; `.vtt` starts with `WEBVTT`, uses `00:01:42.250 --> 00:01:44.500`, and escapes literal `<`, `>`, `&` in cue text as `&lt;`, `&gt;`, `&amp;` so `< 500 ms` does not open a tag.
- **Splitting tight grammatical pairs** → moving `"to"`/`"the"`/`"not"`/`"has"` to the next line breaks reading flow; pull the small word down with its phrase or push the phrase back.
- **Eyeballing CPS and missing spikes** → a 68-character cue lasting 2.4 s runs at 28.3 CPS; actually divide characters by seconds.
- **Treating every noise as SDH** → `[camera clicks]` during a shutter close-up adds clutter; describe off-screen or mood-changing audio (`[siren wails in distance]`, `[tense synth swells]`).
- **Covering faces or lower thirds** → reserve separate non-overlapping lanes (keeping captions in their predictable lower safe zone whenever the lower third can sit cleanly above them, or lifting captions to top-safe only when the bottom lane is locked).
- **Over-labeling on-camera speakers or flattening meaning-reversing tone** → repeating `NAME:` on established solo lines inflates CPS and crowds out natural phrasing (use unlabeled solo lines and `- ` dual-speaker dashes; reserve explicit labels for off-screen/ambiguous voices); vague `[dryly]` obscures sarcasm when `[sarcastic]` is what reverses meaning.
- **Stripping per-surface specs from multi-channel briefs or over-engineering simple questions** → narrow single-surface mode choices stay concise, whereas multi-channel/signage briefs need distance-scaled size, CPS/CPL, clearance, and glare specs per surface; approve compliant `.vtt` files plainly; preserve faithful dialogue and onset timestamps during SDH; honor explicit 1–3 word dynamic-caption briefs inside safe zones.

## Quick checks

- Mode matches the surface (closed `.vtt`/`.srt` for players/docs; burned-in open only when needed or requested).
- Valid header and timestamp format (`.srt` comma vs `.vtt` dot), sequential numbering, zero unintended overlaps.
- Reading speed calculated (not guessed): within target CPS (~17–20 general; ~13–16 dense/young), no filler bloat, no dropped numbers, units, or negations.
- Max 2 lines per cue; line lengths inside aspect-ratio bounds; breaks respect grammar and keep full names intact.
- Duration roughly 0.85–1.0 s min to 6–7 s max (single-word beats may sit near 0.83 s); small clean gap (~2 frames, ~67–83 ms) between sequential cues unless the platform requires zero-gap chaining.
- Cues snap cleanly away from supplied shot-change timecodes instead of flashing or straddling by a few frames.
- SDH labels are consistent, concise, and cover off-screen speakers and meaningful non-speech sounds without describing visually obvious action.
- Contrast meets ~4.5:1 over bright/busy frames; vertical portrait overlays clear top, bottom, left, and right app UI zones; lower thirds never collide with captions.
- Explicit style briefs are honored safely; already-clean files are approved without gratuitous rewrites.

## References

- [timing-and-breaks.md](references/timing-and-breaks.md): load when fixing, condensing, or auditing `.srt`/`.vtt` cues; CPS/WPM formulas, duration and frame-gap defaults, syntactic line-break priority, and shot-change snapping rules.
- [sdh-and-accessibility.md](references/sdh-and-accessibility.md): load when adding speaker labels, non-speech audio cues, or checking accessibility expectations (sync, accuracy, completeness, placement, and music/sound wording).
- [safe-zones-and-styling.md](references/safe-zones-and-styling.md): load when designing, auditing, or mocking up 16:9 or vertical portrait visual caption placement, contrast backing plates, outline/shadow recipes, lower-third coexistence, or HTML preview sheets.
