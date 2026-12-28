# Preproduction gates, retry budgeting and simplification

Use this reference when deciding how much prep a project deserves, sequencing approval checks before batch generation, estimating retry spend or handling shots that repeatedly drift.

## Right-sizing prep by project size

Match preproduction weight to continuity risk—never bury a small clip under a feature-film package:

- **1 standalone clip (no cuts):** skip the story bible, overhead axis map, beat sheet, approval-gate boilerplate and cut table. In a few plain lines, lock only what matters for that clip: target aspect ratio, visual/palette cue, quiet space and contrast if text sits over it, and one quick test clip. If it loops seamlessly, keep motion steady with no one-off events and match start and end frames directly so the loop neither jumps nor plays backward.
- **2 connected shots (one handoff):** write shared anchor blocks for whatever appears in both shots, the `Out state -> In state` cut handoff, angle/shot-size shift, chaining mode and sound bridge.
- **3+ shots or multi-session series:** run the full gated sequence below before spending batch credits.

## Gated workflow (stop-and-check before moving forward)

Never jump from a rough paragraph straight to full-resolution batch video generation. Advance only when the current gate passes:

1. **Gate 1 — Brief & timed beat sheet.** Confirm total length, aspect ratio, audience/purpose, shot count (default 3–5s per shot), intentional time jumps or style waivers and missing-fact placeholders.
   - *Pass check:* every beat fits cleanly into one 3–5s slot with one main action; no unprovided facts invented.
2. **Gate 2 — Locked visual bible.** Finalize verbatim anchor blocks (subjects, wardrobe, props, palette, rooms) and static reference descriptions.
   - *Pass check:* zero shorthand phrases ("same as before", "similar", "matching colors").
3. **Gate 3 — Shot & continuity table.** Complete ID, duration, framing, camera move, refs, chaining mode (`independent` / `last-frame` / `start/end`), `Out state -> In state` and audio bridge.
   - *Pass check:* zero unresolved axis flips, near-identical accidental jump cuts, unmotivated lighting jumps or prop state contradictions (except logged intentional waivers).
4. **Gate 4 — Approved stills and camera plates.** Generate all clean room plates, character/prop references and shot start/end keyframes at final aspect ratio.
   - *Pass check:* compare stills side by side as one contact sheet—light direction, color temperature, room geometry, outfits, proportions and overlay safe zones all agree before animating a single frame.
5. **Gate 5 — Risk-weighted pilot run.** Test the 2–3 highest-risk shots first at draft/lower resolution before running easy establishing shots or full-resolution finals.
   - *Pass check:* verify motion stays grounded, identity holds from frame 0 to end, and cuts stitch cleanly at draft cost.
6. **Gate 6 — Full batch & final stitch.** Generate remaining shots from approved stills, re-checking each clip against adjacent frames before upscaling or finalizing.

## Risk-weighted retry budgeting

Do not multiply total shots by one flat retry guess and approve the bill blindly. Tag each shot by drift risk before estimating total calls (starting multipliers only—adjust from your own engine's hit rate):

- **Low risk (~1–2 calls):** locked static establishing shot, ambient texture, simple object rotation, empty room plate.
- **Medium risk (~2–3 calls):** single subject walking or turning, controlled camera push-in, single-hand object pickup, simple cut-on-action.
- **High risk (~3–5+ calls):** intricate hand/finger manipulation, two-person contact or handoff, liquid/pouring/cloth physics, fast tracking moves, exact `start/end` bridges, readable text or logos in motion.

Estimate pilot spend + high-risk allowance separately so you see where credits go *before* clicking generate all. Where possible, draft at lower resolution or shorter previews first, then upscale/re-render only approved winners.

## Two-strike escalation rule

If a shot fails or drifts the same way **twice**, stop blind re-rolling. Repeating identical prompts rarely fixes a structural shot problem; step down the simplification ladder instead:

1. **Shorten the shot:** trim from 6s to 3–4s so less drift accumulates.
2. **Split the beat:** break a two-action clip into two single-beat clips joined by a clean cut or cutaway.
3. **Remove competing camera motion:** switch from moving/orbiting camera to a locked tripod or one gentle directional push.
4. **Anchor tighter:** replace `independent` text-only generation with an approved still plate (`last-frame` or `start/end` if physically continuous), or frame wider/closer to hide unstable contact points (such as intricate fingers or tiny logos).
5. **Replace with a cutaway or detail insert:** convey the beat through a reaction, shadow, sound cue or settled end-state prop shot instead of wrestling a broken complex interaction.

Document which simplification worked so later shots in the same sequence avoid hitting the same wall.
