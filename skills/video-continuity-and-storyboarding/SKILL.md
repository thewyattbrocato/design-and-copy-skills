---
name: video-continuity-and-storyboarding
description: >-
  Use when planning, structuring, tightening or reviewing multi-shot generative video sequences before rendering - storyboards, shot lists, character or location locks, fixed room plates, screen-direction and eyeline continuity, prop and wardrobe state tracking, cut-on-action handoffs, frame-chaining versus independent cuts, and pre-generation retry budgets. Covers multi-clip coherence from brief to approved stills to batch run. Not for single-clip motion prompt syntax (video-shot-prompting), spoken narration or demo scripts (video-and-demo-scripting), customer experience maps (journey-and-service-mapping), slide decks (presentation-design), interactive interface transitions (ui-motion), or static brand marks (brand-identity).
---

# Video continuity and storyboarding

Generative video models carry no memory from one call to the next. Left unguided, a model writes shorthand like "same person as before", packs three beats into one long unstable clip, drops lighting and prop state between cuts, and launches full-resolution batches before approving a single still. This skill locks the visual world, tracks physical state across every edit, chooses where to chain frames versus cut independently, and puts cheap approval gates in front of generation spend.

## Do not produce

- Shorthand identity or prop references ("same character", "similar jacket", "the usual palette") instead of verbatim reusable descriptions and exact color anchors.
- Multi-beat 8-to-10-second clips that cram scene changes, several actions and stacked camera moves into one call when short 3-to-5-second single-beat clips cut cleanly.
- Blind frame chaining across hard location or time cuts (feeding an outdoor street tail into an indoor close-up produces morphing, not an edit).
- Unapproved full-resolution batch runs with no stills-first gate, no risk-weighted retry estimate, and no escalation rule after repeated drift.
- Invented room dimensions, brand names, equipment, prices or wardrobe details absent from the brief; mark missing specifics as explicit placeholders or labeled assumptions.
- Heavyweight multi-shot bibles, overhead axis maps, approval-gate boilerplate or cut sheets for a single standalone clip that has no cuts to match.
- Rigid continuity policing that flattens an intentional brief (deliberate jump cuts, beat-synced lighting snaps or disorienting axis flips).
- Unrequested column bloat, retry-risk commentary or walls of unfilled `[placeholder]` brackets dumped onto an existing compact table the user only asked to tighten or fix.

## When to use

- Turning a brief for a multi-shot AI video sequence (ad, explainer montage, mini-series, narrative reel, product vignette) into a locked preproduction plan and shot table.
- Building a reusable visual reference sheet (story bible) for recurring people, outfits, props, lighting and locations across multiple clips or sessions.
- Fixing a storyboard or continuity table with flipped screen direction, crossed eyelines, near-identical jump cuts, unmotivated lighting shifts or teleporting props.
- Choosing between one long run, blind last-frame chaining, start/end keyframe bridges and independent cuts.
- Setting up a stills-first approval workflow, cross-session room plates, retry budgeting or a stop-and-simplify escalation rule before batch generation.

## When not to use

- Single-clip camera verb choices, image-to-video motion-only rewrites, dialogue timing inside one clip or single-take edit syntax: `video-shot-prompting` if installed.
- Spoken narration, voiceover word-count budgets, two-column AV copy scripts or live demo fallback scripts: `video-and-demo-scripting` if installed.
- Customer service journeys, touchpoint blueprints or drop-off maps: `journey-and-service-mapping` if installed.
- Slide decks, talks and speaker readouts: `presentation-design` if installed.
- Interactive web or app transitions, durations and reduced motion: `ui-motion` if installed.
- Static vector logos, wordmarks and brand mark systems: `brand-identity` if installed.
- Generating individual still prompt phrasing or reviewing already-rendered pixels belongs to image prompting or media QA workflows outside this skill.

An explicit creative brief, house storyboard template or intentional stylistic device overrides every default below. When a single clip needs no continuity or a draft already locks its anchors and cuts cleanly, keep the prep lean and say so rather than rewriting or padding it.

## Missing facts

Never fabricate measurements, addresses, brand names, prices, equipment specs or props the brief omitted. Flag only the missing details that genuinely block consistency—using short, sparse placeholders such as `[wall color]` or `[hex]`—and label assumptions in one line; never scatter dozens of unfilled brackets across a compact table. If someone is present and one missing answer would reshape the whole sequence (target aspect ratio, total duration, intentional time jumps or required shot count), ask once with a stated default; otherwise proceed with the default and note it briefly.

## Procedure

Scale effort to the job. A standalone clip stops at step 1. A two-shot handoff needs steps 2 and 5. A multi-shot sequence or multi-session series runs every step.

1. **Right-size the prep.** Default: full continuity planning only when two or more clips share a person, prop, location, action or time window. Change to lean single-clip prep (aspect ratio, quiet overlay space, start/end loop match if looping, one quick test) for one standalone clip.
2. **Lock the visual bible.** Write compact, verbatim anchor blocks (roughly 25 to 40 words each as a starting point) for each recurring subject, wardrobe, key prop, fixed location layout and palette (3 to 5 color anchors with hex codes when provided). Mark every block "paste verbatim in every shot" because generators forget between calls. See [story bible and plates](references/story-bible-and-plates.md).
3. **Plan fixed plates and stills first.** Approve static reference stills before spending video credits: subject turnarounds or neutral poses, prop close-ups and clean architectural camera plates for every angle in a recurring room. Lock light direction, fixture height and color temperature on each plate. Check new session plates side by side against the master plate sheet.
4. **Slice the sequence into short, single-beat shots.** Default: 3 to 5 seconds per shot, one primary action and one simple camera move per clip, matching the target aspect ratio. For a new multi-shot plan, record each shot in a compact table with: ID, duration, framing/shot size, camera move, locked cast/location/prop refs, chaining mode (`independent`, `last-frame`, or `start/end`), outgoing state -> incoming state, and audio/Foley bridge. When polishing an existing table, keep the user's column layout and add only the minimum state or direction columns needed to resolve the contradictions.
5. **Check cuts, axis and physical state.** Across every cut: hold the 180-degree axis (consistent left/right placement and eyelines) unless a visible move or neutral cut crosses it; step camera angle by at least 30 degrees or change shot size decisively to avoid accidental jump cuts; hand off continuous motion with cut-on-action (outgoing pull matches incoming catch in direction and speed); track mutable states (wet/dry, open/closed, fill level, held vs. set down, fasteners). Waive specific rules only when the brief requests that disruption—and still lock unchanging anchors (body, kit, wardrobe, palette). See [cuts, chaining and states](references/cuts-chaining-and-states.md).
6. **Choose chaining per transition, not globally.** Default: `independent` across location or time cuts; `last-frame` only for brief physical continuations inside the same angle and lighting; `start/end` keyframe anchors only when bridging two known positions inside one short move (watch for middle-clip drift and subtle exposure shifts at stitch points).
7. **Gate spend and plan retries.** Move in order: brief and beat sheet -> locked bible -> shot table -> approved stills/plates -> low-cost pilot clips on the riskiest shots -> full batch. Flag higher-risk shots separately (hands, multi-person contact, liquid/cloth physics, transitions) instead of assigning flat retry counts. After two failed attempts showing the same drift, stop blind re-rolling and simplify the shot. See [gates and budgeting](references/gates-and-budgeting.md).

## Judgment calls

- **Clip duration.** Default: 3 to 5 seconds per clip, stitched in the edit. Change up to ~6 seconds when a single calm, unbroken action clearly needs breathing room; split anything past ~6 seconds that introduces a second beat.
- **Chaining mode.** Default: `independent` cuts anchored by shared reference stills and verbatim text blocks. Change to `last-frame` or `start/end` only where physical continuity across the cut is visually exposed and the room, light and angle stay fixed.
- **Rule waivers for style.** Default: protect axis, 30-degree separation, screen direction and constant light inside one continuous scene. Change when the brief explicitly calls for jagged energy, disorientation or beat-synced lighting flips; weigh cuts in practical editorial terms (beat sync, rhythm, viewer focus, readability) and keep unchanging identity, hardware layout and palette anchors locked even then.
- **Depth of preproduction.** Default: full bible + plate list + shot table + spend gate for 3+ connected clips or multi-session series. Change to a compact handoff card for 2-shot repairs, a lean trimmed table (matching supplied columns, no unrequested gates/retry blocks) when tightening an existing sheet, or a brief natural note for 1 standalone clip.
- **Reviewing a storyboard.** Order findings by cost and continuity impact (blocking errors before polish): missing verbatim locks and unapproved batch spend, unmotivated light/time breaks, overlong multi-beat shots, axis/30-degree breaks, prop state contradictions. State what works first and rewrite only what is broken.

## Output

Deliver the artifact asked for first (preproduction sheet, shot/continuity table, ranked critique, choice with reasoning, or cleaned handoff spec) with no preamble. Match requested counts, lengths, conciseness and clip totals exactly. When editing an existing table, keep cells tight, preserve supplied columns, and omit unrequested production commentary (retry estimates, approval gates, audio notes) or excessive blank placeholders. End with at most two short notes only when a missing fact or immediate gate matters.

## Quick checks

- Every recurring subject, outfit, prop and room carries a verbatim anchor block—no "same as before" or "similar".
- Missing dimensions, brands or colors stay visible placeholders, never invented facts.
- Shots average 3 to 5 seconds with one main action and one camera move each (unless justified otherwise).
- Every transition declares `independent`, `last-frame` or `start/end`—never blind chaining across a hard location cut.
- Adjacent cuts preserve axis, eyelines, 30-degree or shot-size change, lighting direction and mutable prop states—or explicitly cite a brief waiver.
- A stills-first approval gate and two-strike simplification rule stand before full-resolution batch generation.
- Single standalone clips get lean prep, not full series templates.

## References

- [references/story-bible-and-plates.md](references/story-bible-and-plates.md): load when drafting locked cast, prop, palette and location anchors, fixed camera plates, or multi-session consistency checks.
- [references/cuts-chaining-and-states.md](references/cuts-chaining-and-states.md): load when fixing screen direction, 180/30-degree issues, cut-on-action handoffs, prop state tracking, chaining modes or intentional-break waivers.
- [references/gates-and-budgeting.md](references/gates-and-budgeting.md): load when planning approval gates, pilot clips, retry risk tiers, two-strike escalation or right-sizing prep for a single clip.
