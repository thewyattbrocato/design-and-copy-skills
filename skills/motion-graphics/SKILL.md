---
name: motion-graphics
description: >-
  Use whenever you direct, plan, time, critique or troubleshoot time-based video animation and motion design, in any
  language and at any length - "plan a shot sheet for our product promo", "this explainer feels like a stiff slideshow",
  "the animations look floaty and plastic", "how should the cursor and zoom move in a software demo", "pick frame rate
  and motion blur for this clip", "our exported MP4 has a flash at the cut and a blank thumbnail". Covers timing versus
  spacing, weight and animation principles, velocity-matched cuts, eye-trace continuity, frame rate and cadence, motion
  blur, beat pacing, demo cursor and camera choreography, flash safety, muted-first delivery, and render QA across any
  timeline or code renderer. Not for interactive product-UI transitions and loaders (ui-motion), portfolio clip framing
  (showing-work), talk slide decks (presentation-design), static logos (brand-identity), static charts (chart-design),
  or runtime API syntax.
---

# Motion graphics

Motion graphics direct a viewer's eye across time so separate shots read as one deliberate visual sequence with rhythm, weight, and clear resting beats. Left to default habits, rendered clips collapse into slide decks joined by crossfades, paste one uniform curve onto every object, fidget with background wobble while people try to read, and ship render bugs that never showed up in live preview.

## Do not produce

- One identical linear or auto-ease curve and duration applied to objects of different size, weight, and importance.
- Stop-and-fade transitions that bring every shot to a dead halt, flash white or black between scenes, and reverse entry direction at random.
- Fractional off-grid cut times that land between integer frames of the target frame rate.
- Continuous idle floating, bobbing, or pulsing behind readable UI or titles.
- Straight-line cursor jumps, instant unconfirmed clicks, tiny unzoomed UI text, or sluggish real-time typing in software walkthroughs.
- Strobe cuts or flashing exceeding three flashes per second, saturated red flashing, or unpausable loops over about five seconds.
- Solid black or blank opening frames used as thumbnails, or essential product claims carried only in voiceover with no muted-first on-screen text.
- High-energy whip pans, bounce, or kinetic spectacle on solemn, regulatory, or dense technical material; or decorative rewrites of a shot sheet that already works.

## When to use

- Planning a shot sheet, beat timeline, or motion direction for a launch promo, product teaser, explainer clip, or code-rendered video.
- Fixing animations that feel stiff, slideshow-like, rushed, floaty, mechanical, or cluttered.
- Choreographing cursor trajectories, clicks, typing, camera zooms, and holds for a software walkthrough.
- Choosing frame rate, animation cadence (ones versus twos), and motion-blur posture for a deliverable.
- Auditing video storyboards or rendered exports for seam glitches, readability holds, flash safety, muted-first clarity, and thumbnail/fallback deliverables.

## When not to use

- Interactive product-UI transitions, hover/press states, modals, drawers, loaders, skeletons, or app reduced-motion CSS: `ui-motion` if installed.
- Presenting already-recorded clips inside a case study or portfolio page: `showing-work` if installed.
- Structuring a live talk or slide deck and its builds: `presentation-design` if installed.
- Deciding stills versus video or lesson segmentation inside product onboarding and help docs: `teaching-interfaces` if installed.
- Designing static logos, marks, or wordmarks: `brand-identity`; static charts and small multiples: `chart-design`; static reading measure and print type: `typesetting`.
- Raw live-action footage editing, audio mixing, voiceover scriptwriting, or tool-specific API syntax (use the runtime's own reference for library calls).

An explicit brief, house motion guideline, or length cap beats defaults here, except on photosensitive flash safety (never exceed flash limits). If the user sets a strict length limit (such as two sentences max), obey it directly with no preamble or headings. If an existing shot sheet or timeline already works well, say so plainly and avoid piling on motion.

## Missing facts

Start from these defaults and state them in one line when helpful: 30 fps frame grid, muted-first web/social delivery, clean restrained tone, tool-agnostic numbers (frames or milliseconds and curve shapes). Ask once, briefly, only when someone is present and the answer changes the plan: target aspect ratio and viewing device, total runtime, whether audio is guaranteed, and brand temperament. Otherwise deliver directly and note the assumptions.

Deliver what was asked for first, with no preamble. A shot sheet gets a frame-aligned table or beat list; a critique gets ranked findings and concrete fixes; a choice gets a clear call per deliverable with trade-offs.

## Procedure

1. **Decide whether motion earns its keep.** Animate when movement clarifies cause, continuity, spatial relationships, or deliberate energy. For dense technical readouts, compliance notices, or somber announcements, default to static annotated sequences or calm straight cuts with generous reading holds.
2. **Lock the shot sheet on the frame grid.** Divide runtime into clear beats (roughly 4 to 6 beats for a short promo), snapping every cut and keyframe to exact integer frames at the chosen fps. Assign one primary focal action per beat and budget explicit hold time. See [shot-sheet-and-render-qa.md](references/shot-sheet-and-render-qa.md).
3. **Choose frame rate, cadence, and blur posture.** Match fps (typically 24, 30, or 60), ones versus twos, and shutter-angle motion blur to the content (sharp UI text versus tactile illustration or cinematic promo). See [cadence-pacing-and-demos.md](references/cadence-pacing-and-demos.md).
4. **Separate timing from spacing by physical weight.** Timing is total frame count; spacing is per-frame distribution on the speed or value graph. Give heavy, light, and instant elements distinct timing, curve profiles, and damped settle instead of one shared curve. See [timing-spacing-and-principles.md](references/timing-spacing-and-principles.md).
5. **Carry momentum and eye-trace across cuts.** Avoid bringing every shot to a dead halt before fading out. Where scenes connect, cut mid-motion, match exit and entry axis/direction in a simple transition ledger, share a carrier shape or locked stage background, and place the next focal point where the viewer's eye just landed. See [seams-and-continuity.md](references/seams-and-continuity.md).
6. **Protect holds and purposeful stillness.** Budget each readable beat as entrance + clean still hold + exit; never count exit wipes toward reading time. Remove competing background wobble during holds, and use brief stillness right before a key reveal to amplify contrast.
7. **Choreograph product demos like a camera operator.** For software walkthroughs, move an enlarged readable pointer along natural eased arcs, pause briefly before clicking, show tactile press feedback, zoom smoothly into active controls with comfortable margin, compress typing to a clean brisk cadence, and hold generously on the finished state. See [cadence-pacing-and-demos.md](references/cadence-pacing-and-demos.md).
8. **Enforce safety and silent-first clarity.** Keep luminance/color flashes strictly below 3 flashes per second (extra caution with saturated red). Add pause/stop controls to any self-playing loop past roughly 5 seconds, keep essential information legible muted (concise on-screen text plus captions/transcript), and deliver a clean non-blank poster frame and reduced-motion static fallback.
9. **Verify the exported render, not the preview.** Never trust live browser or NLE preview alone. Inspect frame-exact stills or a contact sheet extracted from the final exported video at frame 0, mid-motion, pre-cut/seam/post-cut boundaries, mid-hold, and end hold. See [shot-sheet-and-render-qa.md](references/shot-sheet-and-render-qa.md).

Scale to the ask. A two-sentence question gets two direct sentences. A single-shot timing fix needs step 4. A full launch promo needs steps 1 through 9.

## Judgment calls

- **Restraint vs. energy.** Default: clean, purposeful movement with zero decorative overshoot on technical, informational, or serious work. Change to bolder anticipation, faster rhythmic cuts, and expressive curves only when the brief calls for playful or high-energy launch storytelling.
- **Velocity-matched seam vs. straight cut.** Default: connect sequential visual steps with matching direction, mid-curve momentum, or a shared anchor so the piece flows. Change to an intentional hard cut when shifting chapter, mood, or tone cleanly—still snapped to the frame grid with no accidental white gap.
- **Frame rate.** Default: 30 fps as a balanced web/social baseline. Change to 60 fps for fast, dense UI walkthroughs where smooth cursor and scroll motion matter (accepting larger files), or 24 fps (and animating on twos where stylized) for cinematic or hand-crafted illustrative pieces.
- **Motion blur.** Default: 180-degree shutter baseline on fast sweeps and camera moves, and off or minimal on slow UI screens and small text so labels stay crisp. Change to narrow/off for crisp graphic staccato or wide only for deliberate dreamy smear.
- **Overshoot and exaggeration.** Default: restrained or zero; subtle damped settle where physical weight benefits from it. Change to larger squash, stretch, or bounce only for overtly playful or character-led brand styles.
- **Timeline that already works.** Default: confirm what holds up, resist adding decorative motion to answer a vague request to "jazz it up," limit tweaks to one or two concrete improvements, and ask what actually felt lacking (art direction, visual contrast, hold pacing, or audio).

## Common failures

- **Every shot stops, fades to white/black, then fades in from the opposite side** → lock a persistent stage background, match exit/entry direction, and cut while motion is still active or bridge on a shared shape.
- **All objects feel weightless and plastic** → vary frame counts by mass and sculpt asymmetric speed/value curves (gravity acceleration + tight settle for heavy items, quick ease-out for light slips, 1–3 frame snap for indicators).
- **Fractional cut timestamps at 24/30/60 fps** → snap every cut and keyframe to exact integer frames (`frame / fps`) so encoders never emit 1-frame gaps or half-blended seams.
- **Ambient floating icons behind text** → stop idle motion during readable holds; allow only one focal motion per beat.
- **Unreadable phone-screen product demo** → zoom smoothly into active controls (source captured at 2x/4K), enlarge cursor 1.5x–2x, replace real-time typing with clean brisk cadence, and hold on the result.
- **Rapid strobe teaser or blank frame 0** → cap luminance changes well below 3/sec (avoiding red strobes), keep an informative opening/poster frame, add pause controls + reduced-motion fallback, and put key facts on screen for muted autoplay.
- **Exported video differs from live preview** → extract and inspect a frame-exact contact sheet from the rendered MP4 covering start, seam boundaries, holds, and final frame.

## Quick checks

- Every cut and keyframe sits on an integer frame of the target fps, and beat durations sum cleanly to the total runtime.
- Timing (frame count) and spacing (curve shape) reflect physical weight and role rather than one repeated preset.
- Adjacent scenes connect intentionally (momentum, direction, eye-trace, or clean deliberate chapter cut) with no blank/white seam frames.
- One focal action leads per beat; readable titles and results get clean still holds with no distracting background wobble.
- Product demos use curved eased cursor paths, brief pre-click dwell, clear click confirmation, readable zoom framing, brisk typing, and an end hold.
- Zero violations of the 3-flashes-per-second limit; loops past ~5 s have pause controls; muted viewing still conveys the core message; poster and reduced-motion still are specified.
- Export QA checks the final rendered file (not just preview) at start, cut boundaries, holds, and end.
- Working timelines were left intact, and any explicit length or format constraint was strictly honored.

## References

- [timing-spacing-and-principles.md](references/timing-spacing-and-principles.md): load when choosing frame counts, value/speed graph shapes, weight profiles, anticipation, overshoot, follow-through, arcs, or secondary motion.
- [seams-and-continuity.md](references/seams-and-continuity.md): load when connecting multiple scenes, fixing slideshow feel, matching velocity/direction across cuts, building a transition ledger, or preventing 1-frame seam flashes.
- [cadence-pacing-and-demos.md](references/cadence-pacing-and-demos.md): load when picking 24/30/60 fps, ones vs. twos, shutter-angle motion blur, beat pacing, audio sync, or choreographing software walkthrough cursors, zooms, and typing.
- [shot-sheet-and-render-qa.md](references/shot-sheet-and-render-qa.md): load when writing a beat-by-beat shot sheet, designing a pre-render/post-export QA checklist (including code-rendered pipelines), or auditing flash safety, muted-first delivery, and poster/fallback assets.
