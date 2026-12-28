---
name: sequential-visual-storytelling
description: >-
  Use whenever static multi-panel visual narratives are being planned, scripted, laid out, mocked up (HTML/SVG), adapted across formats, or critiqued, in any language - "make a comic strip about...", "our swipe carousel loses people", "captions just repeat the drawings", "pacing feels flat", "adapt this strip for vertical mobile scrolling", "how detailed should the characters be", "fix the jump between panels". Covers transition distance and gutter bridges, interdependent word-picture pairing, visual abstraction and masking, panel geometry, borders and bleeds for rhythm and climax, format pacing (horizontal strips, square swipe carousels, vertical scroll), and emotional staging across cuts. Not for AI video preproduction (video-continuity-and-storyboarding), spoken slide decks (presentation-design), sourced data posters (editorial-infographics), UI onboarding flows (teaching-interfaces), single charts (chart-design), or website page grids (layout-structure).
---

# Sequential visual storytelling

A multi-panel visual story works in the gaps between frames and in the split of labor between words and drawings. Left unguided, a model lays out identical boxes from start to finish, writes captions that narrate what each drawing already shows, drops unbridged jumps across time or place, crowds small frames with hyper-detailed backgrounds, or turns a three-step safety sticker into a chatty comic. This skill sets transition distance, word-picture roles, visual abstraction, and panel rhythm before anything is inked or coded.

## When to use

- Planning, scripting, laying out, or mocking up (HTML/inline SVG) static multi-panel narratives: comic strips, illustrated product stories, narrative social swipe carousels, vertical mobile scroll strips, visual essays, and illustrated step-by-step manuals.
- Adapting a visual story across formats (horizontal strip, square swipe carousel, vertical phone scroll) without losing rhythm or payoff.
- Choosing visual fidelity and abstraction levels for characters versus objects and settings.
- Critiquing or tightening an existing panel sequence whose pacing feels flat, captions feel repetitive, or cuts confuse readers.

## When not to use

- Urgent safety cards, emergency instructions, or brief operational checklists read under stress or at tiny physical sizes: decline the comic format and deliver a high-contrast numbered action list (adding stark pictograms only when physical space and viewing distance clearly support them), never characters or dialogue bubbles. Explain briefly why narrative setup, characters, and extra beats hurt speed or legibility here.
- Spoken presentations or timed slide decks: use `presentation-design` if installed.
- In-product onboarding flows, empty states, tours, or single annotated UI diagram cards: use `teaching-interfaces` if installed.
- Single quantitative charts or sparklines: use `chart-design` if installed.
- General web page grids, article layouts, or single-image multi-ratio crops: use `layout-structure` if installed.
- Multi-shot generative video preproduction bibles, frame chaining, and retry budgets: use `video-continuity-and-storyboarding` if installed.
- Single-spine sourced data posters or fact sheets: use `editorial-infographics` if installed.
- End-to-end customer service blueprints across touchpoints: use `journey-and-service-mapping` if installed.
- A short caption trim, single-beat polish, or an already-tight strip that lands cleanly: apply only the matching check, honor any strict word or format cap, and avoid padding or unnecessary rewrites.

Explicit user constraints, brand templates, or intentional deadpan style choices override any default below.

## Do not produce

- Captions or dialogue that narrate the exact physical action the drawing already depicts.
- Uniform rows or grids of identical box widths and borders from setup through climax (unless deadpan sameness is the deliberate joke).
- Unbridged scene-to-scene leaps across time, location, or causality without a clear visual or verbal bridge cue.
- Cluttered, overly detailed characters or noisy crowd backgrounds in small panels where silhouettes and posture must read at a glance.
- A multi-panel narrative comic with characters and speech bubbles for an emergency procedure or a quick routine sticker.
- Unrequested rewrites, added panels, or explanatory narration bolted onto a minimal or silent strip that already lands its beats cleanly.
- Invented policies, fees, hours, statistics, or guarantees absent from a supplied fact sheet; reserve brief visible placeholders strictly for unverified factual numbers or policy terms, never as a substitute for concrete rewritten story captions or dialogue.
- Preamble, framework lectures, or trailing commentary when the user asks for bare revised captions or a strict word-count output.

## Procedure

Scale the steps to the task. A guard refusal stops at step 1. A bare caption trim uses step 4 and the Output cap. A full script, adaptation, or HTML/SVG mockup runs every relevant step.

1. **Confirm a visual sequence fits.** If the reader needs instant scannable action under stress or three plain routine steps on a small surface, recommend against a comic, explain why narrative closure and character dialogue hurt scannability, and give a clean numbered list (with pictograms optional, space permitting). If reviewing a draft that already lands cleanly, affirm what works and suggest at most tiny optional checks.
2. **Lock facts and beat arc.** Preserve supplied facts verbatim and invent nothing. Distill the narrative to its essential beats (typically 3 to 6 panels as a starting point) with one unmistakable turning point or payoff.
3. **Choose transition distance (closure budget).** Pick the gap between each pair of panels intentionally: *action-to-action* as the workhorse for clear progression, *subject-to-subject* for reaction or counterpoint inside one scene, *moment-to-moment* only for brief suspense or a subtle expression beat, *scene-to-scene* only with an explicit time/place bridge, and *aspect-to-aspect* to establish mood without advancing time. Load [transitions and word-picture](references/transitions-and-word-picture.md).
4. **Divide work between words and pictures.** Give the drawing visible action, posture, expression, environment, and physical contrast; give words timing, internal thought, policy/stakes, or ironic tension that the drawing cannot show alone. Cut every phrase that merely describes the illustration.
5. **Calibrate visual abstraction.** Separate figure fidelity from object/environment fidelity. Use simpler, iconic figures when broad readers should project themselves into the role or read emotion instantly across small panels; use concrete, accurate detail for physical tools, gauges, or settings that readers must recognize—keeping nearby hands or figures simplified so focus stays on the target.
6. **Pace geometry, borders, and format.** Regulate perceived time through panel shape, border closure, and gutter spacing: narrower or tighter panels accelerate tension; wider or repeated quiet panels slow time; a single structural break (wider frame, tall vertical reveal, or borderless bleed) lands the climax. Adapt rhythm to the medium: shared left-to-right flow for horizontal strips, one complete beat plus a right-edge visual pull per card on square swipe carousels, and tall open gutters as silent pauses on vertical mobile scroll. Load [panel pacing and formats](references/panel-pacing-and-formats.md).
7. **Stage shifting power and emotion across cuts.** Vary eye-height (looking up, level, looking down), subject scale inside the frame, stable horizontals versus unstable diagonals, rounded versus sharp contours, and light/dark massing across consecutive panels so emotional shifts read even with the words covered. Keep screen direction and focal props consistent across cuts.
8. **Build clean self-contained HTML/SVG (when asked to mock up).** Give every panel or card an explicit `viewBox`, clipped frame edges (`clipPath`), clean simplified silhouettes with grounded scene cues, restrained color (neutrals plus one or two purposeful accents), legible horizontal type in safe zones, and zero overlapping or clipped text.

## Judgment calls

- **Transition mode.** Default: *action-to-action* inside a single event. Change to *subject-to-subject* for dialogue or reaction ping-pong, *moment-to-moment* only for a tense half-second beat, *aspect-to-aspect* for quiet atmosphere, or *scene-to-scene* only when paired with a clear bridge cue (time label, recurring prop, light shift, or brief anchor line).
- **Word-picture pairing.** Default: interdependent pairing where words and art each supply half the beat. Change to wordless or minimal-caption beats when framing, posture, and light carry the moment completely; allow brief literal overlap only for intentional comedic emphasis or accessibility alt-text.
- **Abstraction level.** Default: simplified, readable figures against grounded situational cues. Change to concrete, faithful rendering on hardware, gauges, or specific products while keeping human figures simplified ("masking") so operational details stay unmistakable.
- **Panel rhythm and climax.** Default: keep setup panels contained inside crisp borders and spend one distinct geometry change (wider panel, tall reveal, or borderless bleed) on the single climax or payoff. Change only when deliberate uniform framing serves a deadpan tone.
- **Format adaptation.** Default: redesign panel aspect ratios, eye path, and gutter timing for each container (horizontal strip, square swipe carousel, vertical scroll). Never stack shrunken horizontal rectangles down a phone screen.
- **Reviewing an existing strip.** Default: rank findings and a fix order strictly by structural impact first (broken chronology and unbridged jumps, redundant captions, flat panel cadence, visual clutter or wrong abstraction, then wording polish), and provide concrete, usable rewritten captions/dialogue grounded in the story beats (reserving bracketed placeholders only for missing factual policies or numbers). When a strip already works, say so plainly and keep changes minimal.

## Output

Deliver the requested artifact first—HTML/SVG page, beat sheet, format layout plan, ranked critique, or trimmed captions—with no preamble. Match requested panel counts, card counts, and strict word caps exactly (count words instead of estimating). When a prompt asks for ONLY revised captions or a bare answer, return nothing else. Otherwise end with at most two short notes only when a key assumption or production check matters.

## Quick checks

- Does this genuinely call for a multi-panel narrative (not an emergency card or plain checklist)?
- Cover the captions: do panel sizing, posture, eye-height, and scale still show where the turning point lands?
- Does every caption or speech bubble add meaning the drawing omits?
- Does every time or location jump carry an explicit bridge across the gutter?
- Are figure abstraction and object detail calibrated independently to the reader's goal?
- Is the geometry tailored to the medium (horizontal flow, square carousel right-edge pull, or vertical scroll gutter pauses) with one clear climax emphasis?
- For HTML/SVG builds: clean silhouettes, restrained palette, safe margins, and zero text overlap or clipping?
- Are supplied facts exact with zero invented claims, and are all length or output-only caps obeyed?

## References

- [references/transitions-and-word-picture.md](references/transitions-and-word-picture.md): load when choosing panel-to-panel transitions, bridging scene jumps, splitting word and picture duties, calibrating abstraction/masking, or checking visual continuity.
- [references/panel-pacing-and-formats.md](references/panel-pacing-and-formats.md): load when pacing panel sizes, borders and bleeds, adapting strips for horizontal, square swipe carousel, or vertical mobile scroll formats, staging power/emotion shifts, or coding clean HTML/SVG mockups.
