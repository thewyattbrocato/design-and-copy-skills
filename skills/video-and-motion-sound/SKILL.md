---
name: video-and-motion-sound
description: >-
  Use whenever you plan, spot, layer, diagnose or specify sound design for video, animation or motion graphics, in any
  language and at any length - "sound spotting sheet for our 30-second promo", "animated demo feels floaty", "music is
  fighting the voiceover", "sound effects for this product reveal", "quiet pause sounds broken", "mix is muddy on phone
  speakers", "should I add music to this founder video". Covers audiovisual sync and perceived weight, rendered texture
  versus literal recordings, voice-first mix hierarchy, four-layer sound budgeting, off-screen space, engineered
  silence, music posture and restraint, muted-first delivery, loudness targets, and mono or small-speaker translation.
  Not for writing spoken scripts (video-and-demo-scripting), cutting picture (video-editing-and-pacing), subtitle
  timing or SDH formatting, animation curves (motion-graphics), app UI motion (ui-motion), songwriting, or DAW/FFmpeg
  syntax.
---

# Video and motion sound

Sound on screen tells the viewer how heavy an object is, how fast time moves, how large the room is, and how seriously to take the moment. Unguided audio fails in two opposite ways: flat visuals paired with tinny literal clicks and continuous music that fights narration, or cluttered walls of whooshes, risers, and bass drops that cheapen restraint and break on phone speakers. Build sound from the real materials and perspective on screen, protect the human voice, strip competing layers first, and leave working silence alone.

## Do not produce

- Wall-to-wall music competing with narration, dense walkthroughs, or sincere personal statements — or sneaky half-measures like a "barely audible warm pad" or slowed-down brand chime on a crisis apology.
- Pure digital-zero (`-inf dB`) dropouts used as dramatic silence (they sound like a broken stream or muted track).
- Decorative whooshes, risers, pops, or shimmer chimes pasted onto every cut, camera move, or title card.
- Flat, thin stock mouse clicks or oversized hall-reverb hits mismatched to clean UI or tactile physical footage.
- Stacked layers competing in the same moment and frequency register (busy rhythmic melody + bright SFX + voiceover).
- Crushed, brick-wall-limited masters chasing loudness (web platforms turn them down anyway, leaving flat fatigue).
- Unrequested boilerplate — empty `None` spotting columns, broadcast loudness tables, autoplay disclaimers, or assumption footers tacked onto creative briefs or strict-format answers.
- Extra micro-layers or optional tweaks pitched onto a restrained mix that already works cleanly.
- DAW plugin chains, FFmpeg flags, or Web Audio code syntax when sound direction was requested.

## When not to use

- **Writing spoken scripts or voiceover copy:** `video-and-demo-scripting` if installed.
- **Cutting picture, rough-cut pacing, paper edits, or J/L editorial assembly:** `video-editing-and-pacing` if installed. This skill designs sonic layers, materiality, sync, dynamics, and mix posture rather than editing picture structure.
- **Subtitle/caption timing, reading speed, line breaks, or SDH formatting:** outside this skill (handle timed text separately).
- **Visual animation timing, easing curves, frame grids, or cursor paths:** `motion-graphics` if installed.
- **Interactive app UI transitions or in-product system feedback:** `ui-motion` or `interface-behavior` if installed.
- **Single-clip AI video prompting or multi-shot visual continuity bibles:** `video-shot-prompting` or `video-continuity-and-storyboarding` if installed.
- **Static brand marks or original songwriting/score composition:** `brand-identity` or a composer brief.
- **Tool execution syntax** (Pro Tools, Premiere, Resolve, FFmpeg, Web Audio code): deliver tool-agnostic sound direction.

An explicit brief, house spec, format schema, or word/sentence limit beats every default here, except on listening safety and muted-first clarity where applicable. When the user specifies an exact table schema, closing rule, or word cap, obey it strictly and stop at the end of that format — append nothing afterward.

## Ground every decision in the footage first

Before prescribing a single sound, derive your palette from **this specific piece**: the physical materials and mechanisms on screen, camera framing (macro close-up vs. wide pull-back), spoken cadence and pauses, emotional stakes, and who is actually listening (and where). Never substitute generic checklist specs for footage-specific sonic craft.

Only load and apply delivery/loudness/autoplay rules when playback channel, loudness, phone/mono translation, muted-first social viewing, or pre-export QA is actually relevant to the request.

## Procedure

1. **Derive materiality and acoustic perspective from the picture.** Ground tactile sound in the real surfaces, mass, friction, and mechanisms on screen (rendered/heightened physical textures scaled to weight rather than raw thin recordings or generic sci-fi clicks; keep literal natural sound where documentary authenticity is the point). Match sonic proximity to camera framing: close, dry, detailed texture in macro shots; rolled-off highs and wider natural room reflections as the shot pulls back. See [spotting and layering](references/spotting-and-layering.md).
2. **Budget only the active layers and give each one job.** Use only the roles the piece actually needs — **Speech** (meaning and lead), **Synced Action / Foley** (weight, contact, and rhythmic spine), **Space / Ambience** (room acoustic, off-screen environment, and edit glue), and **Music** (arc and emotional frame). Keep at most two or three layers foregrounded at once; cut redundant layers before replacing anything.
3. **Lock transients to motion and shape horizontal continuity.** Align sharp contact attacks to exact impact or settle frames (within roughly ±1 frame at 24 to 30 fps; lead slow swells or gathers briefly before arrival). Let sounds hand off horizontally across cuts — decay tails, receding environmental layers, and shared room perspective — instead of stopping and restarting awkwardly at every timestamp.
4. **Engineer quiet contrast without dead zero.** Build silence by stepping down from denser sound or exiting a swell cleanly into a faint, living ambient floor (soft room air, receding tail, or distant environmental presence) so the quiet beat reads as deliberate focus rather than a playback glitch. Re-enter selectively with one crisp focal cue.
5. **Protect the voice and choose music posture deliberately.** When speech exists, clear space around it dynamically (arrangement sparsity, voice-triggered carving of both low-mid mud around ~180 to 400 Hz and speech presence ~1 to 4 kHz, smooth ducking, and roughly 15 to 20 dB of bed separation) rather than pushing voice louder. Pick matching emotional score, understated neutral counterpoint, or **zero music** explicitly — and justify why the rejected postures fail for *this* footage. See [voice, music, and silence](references/voice-music-and-silence.md).
6. **Guard sincere moments and already-working mixes.** On apologies, crisis updates, or high-trust single takes, cut music, transition whooshes, and upbeat brand chimes — and block half-measure compromises (quiet pads, somber chime remixes, awkward chime-shaped dead air, or suspicious-sounding splices right before key commitments). On a calm mix a stakeholder calls "sparse," affirm specifically what works, distinguish intentional minimalism from an unfinished mix, provide brief constructive alignment language, and verify only real technical checks without adding decorative layers.
7. **Translate for real playback when delivery is in scope.** Only when loudness, web/social delivery, phone/mono translation, muted-first viewing, or pre-export QA is asked or relevant: target clean dynamic headroom (roughly `-14` to `-15` LUFS integrated / `-1.0` to `-1.5` dBTP for web/social so non-boosting feeds stay competitive without crushing dynamics; `-23` LUFS / `-1.0` dBTP EU broadcast or `-24` LKFS / `-2.0` dBTP US broadcast), rebuild phase-canceling stereo effects into mono-safe width, pair sub-bass weight with `150–400 Hz` upper-bass harmonics for phone speakers, ensure muted-first feeds convey core meaning visually, and recommend a real-world phone/mono + private-upload check. See [delivery, loudness, and QA](references/delivery-loudness-and-qa.md).

Scale tightly to the ask. Load only the reference file(s) needed for the task at hand.

## Judgment calls

- **Heightened physical realism vs. raw literal vs. stylized synth.** Default: heightened tactile realism (real-world physical sources layered and sculpted for clear weight and material truth) for product films, motion graphics, and UI demos. Change to unvarnished literal sound for documentary proof, or subtle tonal abstraction only when visuals are purely geometric and brand-matched.
- **Music vs. calm counterpoint vs. no music.** Default: pick one clear posture and state why the alternatives hurt this piece. Default to sparse score that enters after speech settles and exits before key proof points; default to zero music on apologies, crisis updates, dense technical tutorials, or rich rhythmic Foley pieces.
- **Sound-led non-dialogue pacing.** Default: choreograph rhythm through changing inter-onset density, physical weight progression, stereo-width convergence, and acoustic room shifts — not a metronome drum loop or generic melody.
- **Stakeholder pushback & pre-export checks.** Default: when a restrained mix already holds together, protect it firmly without pitching optional replacement effects; give the producer concrete language (or a level-matched blind A/B listening check) to align stakeholders.
- **Output strictness.** Default: deliver in the exact structure requested (spotting table only when a spotting sheet is asked; clean prose/ranked fixes for critiques, choices, and explanations). Never add empty layer columns, unrequested delivery checklists, or trailing assumption paragraphs when the prompt sets a strict format or word cap.

## Output

Lead with the direct verdict, choice, or pushback in the first sentence, then go straight into the requested deliverable with zero filler preamble:

- **Spotting sheet / dual-mode plan:** exact requested table columns and row count, verified duration arithmetic summing to total runtime, and any requested closing note kept strictly within its sentence/word limit and strictly on topic.
- **Critique / polish / choice / explanation:** footage- and material-specific sound craft organized clearly by priority, act, or layer — concrete listening outcomes, zero template padding, zero unrequested broadcast/autoplay footers.

Match tone to the audience and avoid textbook jargon when plain acoustic language is clearer. Only add a brief inline assumption note if a missing fact genuinely changes a key call and no strict closing format forbids it.

## Quick checks

- Every cue is grounded in the specific materials, actions, camera perspective, and audience of the prompt — not generic placeholder labels.
- Exact requested table columns, row counts, duration sums, and word/sentence limits hold strictly, with nothing extra appended after a capped closing section.
- Active layers are budgeted cleanly (no empty unused columns, no more than 2–3 competing foreground layers, cuts prioritized before replacements).
- Voice clarity, music posture tradeoffs, quiet contrast (never dead digital zero), and half-measure restraint are addressed concretely wherever relevant.
- Loudness, mono/phone translation, and muted-first checks appear when delivery/playback is in scope — and stay out when off-brief.
- Zero DAW commands, plugin chains, FFmpeg flags, or code syntax.

## References

- [spotting and layering](references/spotting-and-layering.md): load for spotting sheets, tactile materiality, camera-scale acoustic perspective, off-screen space, and non-dialogue sound-led pacing.
- [voice, music, and silence](references/voice-music-and-silence.md): load for voice-vs-music separation, music posture tradeoffs, engineered quiet turns, sincere apology restraint, and stakeholder pushback on minimalist mixes.
- [delivery, loudness, and QA](references/delivery-loudness-and-qa.md): load **only** when the task involves web/social/broadcast loudness, phone or mono speaker translation, vocal finishing dynamics, muted-first social delivery, or pre-export QA.
