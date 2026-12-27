---
name: video-shot-prompting
description: >-
  Use when writing, rewriting, diagnosing or choosing a prompt for a single generated video shot, in any language and
  at any length - "animate this still", "the camera keeps drifting", "it cuts halfway through", "text-to-video prompt",
  "bridge a start and end frame", "swap only the lighting in this clip", "speech sounds rushed", "dolly or zoom here".
  Covers text-to-video, image-to-video, first-to-last frame bridges and targeted single-clip edits: mode-matched prompt
  duties, one camera move and one bounded action, beat timing and speech budgets, camera mechanics and locked frames,
  positive-state phrasing, single-take cues, grounded audio and separating tool settings from prose. Not for interface
  transitions (ui-motion), presenting finished clips (showing-work), logos (brand-identity), campaign concepts
  (campaign-ideas), still-image generation, multi-shot storyboards or continuity bibles, or reviewing rendered clips.
---

# Video shot prompting

A single-shot video prompt works when it reads like brief, concrete direction to a camera operator: what changes, how the camera moves, how long each beat takes, and what sounds occur. Left alone, drafts re-describe an anchor image until motion freezes, stack competing camera verbs until space warps, string two scenes together and trigger unwanted cuts, pile up `no ...` prohibitions and quality buzzwords, stuff render parameters into prose, pack too many spoken words into a few seconds, or rewrite a prompt that was already ready to run.

## Do not produce

- Static appearance, wardrobe, or background recaps inside an image-to-video prompt when the supplied image already shows them.
- Stacked conflicting camera moves in one short clip (such as panning while zooming and orbiting at once).
- Lists of negated prohibitions (`no blur`, `no wobble`, `no melting`, `don't move`) where a positive observable state belongs.
- Empty quality tag soup (`8k`, `masterpiece`, `hyperrealistic`, `photorealistic`) or vague modifiers (`dynamic`, `cinematic`, `epic tone`) in place of lighting, lens, and physical movement.
- Multi-scene narratives (`does X, then goes to Y`) or multi-location sequences packed into one single-shot prompt.
- Container and render settings (resolution, aspect ratio, frame rate, clip duration, seed, sampler, or reference attachments) mixed inside the prompt prose instead of listed as tool parameters.
- Promises that a pixel-generation model will render dense, crisp scrolling body text, exact logos, or frame-accurate hold timings from prose alone.
- A full rewrite, added camera moves, or extra flourish on a prompt that is already clean, focused, and ready to run.

## When not to use

- Interactive product UI transitions, hover or press states, modals, loading motion, or `prefers-reduced-motion`: `ui-motion`, if installed.
- Presenting finished video clips or demos on portfolio, launch, or case-study pages (playback, replay, slow-motion): `showing-work`, if installed.
- Instructional diagrams, help-center media, or deciding whether a still teaches better than video: `teaching-interfaces`, if installed.
- Static brand marks, logos, wordmarks, or SVG identity systems: `brand-identity`, if installed.
- High-level campaign or video concepts before deciding on shots: `campaign-ideas`, if installed.
- Checking factual accuracy or deceptive marketing openers: `honest-claims`, if installed. Reviewing UI screens: `design-critique`, if installed.
- Adjacent video jobs outside this skill: planning multi-shot sequences, storyboards, or cross-cut character/location continuity bibles; generating still anchor images or transparent assets; inspecting rendered video files for defects; or setting macro motion direction and aspect-ratio restacking for a whole edit. When a user asks for several connected scenes in one clip, explain briefly why to split them into separate shots and keep this skill focused on one shot at a time.

An explicit user instruction (such as intentional handheld shakiness, rapid energy, a specific lens feel, or a strict list of facts) beats every default here. Keep the underlying camera path coherent without sanitizing away the requested style.

## When facts are missing

Start from a silent-optional, natural-light, single continuous 4-to-6-second shot on a steady camera, and state any assumed framing or mode in one short line. When the user supplies a strict brief or fact list, stick to those facts: do not invent extra characters, props, spoken lines, logos, or camera stunts. Ask one brief question only when an unstated fact (such as whether they have a start frame or need dialogue) would change the mode and someone is present to answer.

## Pick the mode first

| Mode | What the model already sees | What the prompt owns | Leave out |
| --- | --- | --- | --- |
| **Text-to-video (T2V)** | Nothing (blank start) | Shot size, subject, setting, light, palette anchors, action beats, camera move, optional audio | Render specs, quality tag soup, multi-scene plots |
| **Image-to-video (I2V)** | Exact opening still | Subject motion, environmental reaction, tempo, camera state, optional audio; refer to subjects with plain nouns (`the vessel`, `the figure`) | Static recaps of color, texture, wardrobe, or unchanging lighting |
| **First-to-last frame** (or multi-keyframe waypoints) | Exact start and end stills (and any waypoints) | Only the physical bridge: trajectory, hinge/pivot order, lighting or state shift, tempo, camera state | Re-describing both stills, extra unrequested objects, sudden camera shifts |
| **Targeted single-clip edit** | Full source video | Exact localized change(s) tied to the named element, any natural secondary reaction (such as matching reflections or shadow softness), plus an explicit preservation clause | Rewriting the entire clip as a fresh T2V script |

Templates, target word-length ranges, and worked examples for all four modes live in [modes and templates](references/modes-and-templates.md).

## Core decisions, in order

Start at the decision the request touches, and **scale to the task**: a narrow question (choosing one camera move, checking one line, or reviewing a clean prompt) needs only the relevant step, without unrequested settings blocks, post-production reminders, or extra prompting tips.

1. **Lock the mode and trim decorative recaps.** In T2V, establish visual state before motion; in I2V and first-to-last frame mode, remove unchanged decorative descriptions so the prompt does not fight the anchor pixels, while keeping every explicit brief constraint (such as what must stay untouched, absent, or self-actuated) stated clearly in positive terms. In a targeted edit, state both what changes and what stays identical — including exact motion timing, cadence, and camera framing.
2. **Pull tool settings and deterministic graphics out of the prose.** Resolution, aspect ratio, frame rate, duration, seed, and reference-image attachments belong in tool or API parameters, not inside the prompt text. Dense readable text, crisp brand marks, charts, and frame-exact holds belong in post compositing or code-rendered motion; if text will overlay later, reserve clean uncluttered negative space.
3. **Budget one camera move and one bounded action per shot.** Use roughly 4 to 8 seconds as a starting point (4 to 6 seconds is the safest baseline when takes drift or cut). Give the clip one camera trajectory and one continuous subject action inside one location. When a prompt reads like two events or a second target ("does A, then moves to B"), split it into separate shots.
4. **Pick the exact camera verb and anchor stillness positively.** Separate physical translation (`dolly-in`/`push-in`, `dolly-out`, `truck`, `tracking`/`follow`, `orbit`/`arc`), which shifts foreground-to-background parallax, from fixed-pivot rotation (`pan`, `tilt`), and from optical focal-length change (`zoom`, which compresses or enlarges without shifting parallax, and `rack focus`). Real film cameras can combine moves, but generative video models are far more reliable when each clip commits to one primary move. Because models drift by default, reinforce a motionless frame positively (`locked on a tripod, stationary frame`). See [camera and timing](references/camera-and-timing.md).
5. **Pace motion in observable beats, not adjectives.** Replace vague modifiers and inner emotions with concrete physical cues, step or action counts, short pauses, or bracketed timestamp beats on longer clips. In T2V, anchor lighting with source direction and quality plus roughly 3 to 5 specific color anchors rather than mood slogans.
6. **Phrase states positively and lock the single take.** Rewrite `no ...` and `don't ...` lists into what *is* present (for example, `empty quiet hall` instead of `no bystanders`, `sharp focus across the foreground` instead of `no blur`), because many video models ignore negative prompts or treat negated nouns as cues. To prevent auto-cutting, state `single continuous unbroken shot` positively (if a specific model still inserts cuts, adding `no scene cuts` beside that positive lock is the one narrow exception some engines respond to).
7. **Ground audio and budget spoken lines.** For audio-capable models, describe concrete contact Foley and ambient room tone rather than generic soundtrack adjectives. Keep spoken dialogue clean over quiet ambient sound rather than competing with loud swelling music; add precise music cues in post. Budget dialogue at roughly 2 words per second as a starting point — about 10 to 16 words inside a 6-to-8-second clip, leaving brief breathing room at the start and end. When the user supplies an oversized script, count the words honestly, trim a single line to fit, and send the remaining points to separate shots or post overlays.
8. **Iterate one variable at a time.** When a take fails, isolate one culprit — action count, camera verb, clip duration, or combining multiple edits — rather than appending extra defensive clauses. See [troubleshooting and rewrites](references/troubleshooting-and-rewrites.md).

## Judgment calls

- **Prompt length.** Default: roughly 25 to 60 words for I2V, first-to-last frame, or targeted edits, and roughly 50 to 120 words for T2V (starting points, not hard caps). Change when a complex T2V lighting setup, timestamped beats, or quoted dialogue requires slightly more detail without repeating static anchors.
- **Clip duration.** Default: roughly 4 to 6 seconds for one simple action or a tight locked-off shot. Change to roughly 8 to 10 seconds only when the action or a short spoken line genuinely needs the extra runway, and pair it with explicit sequential beats or timestamps.
- **Camera stability vs. handheld energy.** Default: locked tripod or one slow, smooth steady move. Change when the brief explicitly asks for raw handheld, documentary sway, or urgent motion: preserve the requested texture and energy while anchoring one coherent primary direction with motivated shake instead of stacking competing moves.
- **First-to-last frame gap size.** Default: modest, physically continuous state changes between matching-resolution start and end frames on a stationary or gently moving camera. Change by shortening the clip or inserting an intermediate waypoint/keyframe when endpoints leap across a large pose, angle, or lighting jump and the middle morphs.
- **Multiple edits in one pass.** Default: one localized change per edit pass. Change when the user explicitly asks to combine two linked edits (such as swapping a prop and shifting the time of day); keep both tightly scoped, and note in one line to split into sequential single-variable passes if identity or motion drifts.
- **Music inside generation vs. post.** Default: omit music cues when speech clarity matters or the edit needs exact timing, using ambient tone and contact Foley only. Change when the user explicitly wants a standalone ambient cue with no dialogue and accepts approximate timing.
- **Already-clean prompt.** Default: say plainly up front that it is ready to run, name specifically what works, skip rewriting it, and offer at most one or two clearly labeled optional checks (such as checking whether their target tool expects an audio line). Change only when a genuine defect threatens motion, framing, or pacing.

## Common failures

- **I2V freezes or wobbles** -> re-describing static image details or conflicting camera verbs -> strip static recaps; leave one plain motion + camera state.
- **Unwanted cut mid-clip** -> two sequential events or targets, or missing single-take cue -> trim to one bounded action and add `single continuous unbroken shot`.
- **Camera slowly drifts** -> only wrote `don't pan` or omitted camera state -> reinforce positively (`locked tripod, stationary camera while only the subject moves`).
- **Warped geometry or muddled move** -> stacked verbs (`pan + zoom + orbit`) -> commit to one primary move matching the desired depth effect.
- **Mid-clip morphing in first/last frame** -> models anchor endpoints only; midpoint path is missing or jump is too big -> describe exact pivot/motion order, lock camera, or add a middle keyframe.
- **Rushed or garbled lip sync** -> too many words for the duration or loud competing music -> trim to roughly 2 words per second with breathing room; keep ambient audio quiet.
- **Edit alters identity or background** -> missing preservation clause or too many simultaneous edits -> state exact kept elements and split into single-variable passes.

## Output

Deliver the finished prompt, rewrite, choice, or critique first, with no preamble. Match any requested format, item count, or word limit, and count before replying. Include a short separate **Settings** block (resolution, aspect ratio, duration, frame rate, seed) *only* when writing or rewriting a full prompt whose request gives container settings or mixes them into prompt prose — skip it on narrow camera choices, short conceptual answers, or already-clean prompts that already separate settings. In a critique, open briefly with what already works, then list issues worst-first with a concrete fix. Add up to two short follow-up notes only when they carry actionable help not already stated; never contradict an explicit requirement in the brief, and omit them entirely when the answer is complete.

## Quick checks

- Does the prompt match its mode (no static recaps in I2V; transition-only in first-to-last frame; explicit preservation clause in targeted edits)?
- Are container parameters (resolution, aspect ratio, duration, frame rate, seed) kept outside the prompt text, and deterministic text/logos routed to post?
- Is there at most one primary camera move and one bounded action, paced in observable beats?
- Is the camera verb accurate for the requested depth effect (dolly/track for parallax, zoom for focal compression, pan/tilt for fixed pivot), with stillness reinforced positively?
- Are negated lists replaced by positive observable states, and is a single continuous shot stated clearly?
- Does any spoken line fit roughly 2 words per second with quiet ambient audio, and were word counts and requested item counts checked?
- Were explicit user style instructions honored (never sanitized away), and was an already-clean prompt left un-rewritten?

## References

Open only the reference file that matches the current request.

- [modes-and-templates.md](references/modes-and-templates.md): load when structuring a T2V, I2V, first-to-last frame, or targeted single-clip edit prompt, checking target length ranges, separating tool settings, or inspecting worked examples.
- [camera-and-timing.md](references/camera-and-timing.md): load when choosing between camera moves, framing and lens cues, beat timing or timestamp scripts, or spoken dialogue budgets.
- [troubleshooting-and-rewrites.md](references/troubleshooting-and-rewrites.md): load when diagnosing frozen I2V, camera drift, unwanted auto-cuts, mid-clip morphing, rushed lip sync, or rewriting buzzword- and negative-heavy prompts.
