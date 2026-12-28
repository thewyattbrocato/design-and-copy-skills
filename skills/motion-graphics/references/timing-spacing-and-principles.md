# Timing, spacing, and animation principles

Load this when tuning frame counts, curve graphs, physical weight, or classical animation principles for motion graphics. Every number below is a starting point to test visually at target fps, not a rigid rule.

## Timing vs. spacing

Timing and spacing are two separate controls:

- **Timing** is total frame count (duration): how long an action takes from start pose to settled pose. More frames read as heavier, calmer, or longer travel; fewer frames read as lighter, faster, or snappier.
- **Spacing** is where the object sits on each individual frame along that duration. Even spacing (linear) feels mechanical or robotic; clustered spacing near the start or end creates acceleration, deceleration, snap, and physical weight.

Changing duration alone cannot fix lifeless linear spacing, and pasting one default symmetric ease onto every layer makes heavy, light, and instantaneous elements look like the same weightless plastic.

## Reading value graphs vs. speed graphs

- **Speed graph (rate of change over time):** Use to sculpt acceleration peaks and smooth landings—a sharp early peak with a long gentle tail gives a crisp snap-in; a flat middle plateau creates mechanical travel.
- **Value graph (exact property value over time):** Use when controlling exact coordinates, anticipations (dipping slightly below the start value), or damped overshoots (crossing briefly past the target value before settling).

## Weight classes (starting points at 30 fps)

| Material / role | Starting timing | Spacing / curve profile | Settle behavior |
|---|---|---|---|
| **Heavy / solid object** (hardware, dense block, anchor slab) | Roughly 10 to 16 frames for drop/arrival; brief impact | Accelerates rapidly into contact (steep ease-in / gravity curve), abrupt deceleration on hit | Minimal or zero bounce; very tight damped settle (2 to 4 frames) or subtle contact reaction (shadow compress, tiny micro-shake on surface) |
| **Medium / standard graphic** (card, panel, title lockup) | Roughly 12 to 18 frames | Strong ease-out (fast entry, confident landing) | Clean stop; optional tiny 2–3% damped settle only in lively brand styles |
| **Light / thin object** (sheet, tag, sticker, slip) | Roughly 8 to 14 frames | Brisk push with friction-like ease-out deceleration | Smooth glide to rest; may carry brief follow-through or slight secondary tilt/overlap |
| **Micro / electronic signal** (indicator lamp, cursor click, status switch) | Roughly 1 to 4 frames (30 to 130 ms) | Near-instant snap or crisp 2-frame rise with brief glow settle | Zero float; slow 15+ frame ramps make lights and switches feel sluggish |

## Adapting classical animation principles to motion graphics

Use only the principles that match the brief's tone. Keep exaggeration, squash, and bounce at zero for technical, editorial, or serious pieces.

- **Staging:** Direct the eye to one focal action per beat. Silhouette clarity and visual contrast carry the read before movement even starts; hide or hold secondary layers still while the primary subject acts.
- **Pose-to-pose blocking:** Lock the key resting frames (start composition, apex, readable hold frame, exit pose) before polishing curves or secondary details. If the frozen keyframes do not read cleanly, better easing will not save them.
- **Anticipation:** A brief, subtle preparation opposite the main direction (about 2 to 5 frames) signals imminent force—useful before a bold launch or dramatic reveal, unnecessary on quiet informational moves.
- **Overshoot and damped settle:** Crossing slightly past the destination and returning once communicates elasticity or momentum. Keep amplitude small (roughly 2% to 6% on geometric graphics) and damping fast so it feels intentional rather than rubbery.
- **Follow-through and overlapping action:** Connected parts should not all start and stop on the exact same frame. Offset trailing details (shadow, caption line, secondary badge) by roughly 2 to 5 frames so motion cascades naturally without muddying the read.
- **Arcs vs. rails:** Organic objects, thrown items, and free-moving pointers look natural on gentle curves; drawers, data bars, grid cards, and mechanical tracks belong on clean straight rails.
- **Squash and stretch (volume preserved):** Only for playful or illustrative graphics—when stretching along velocity, compress the perpendicular axis proportionally so area stays constant; never distort legible typography or precise UI chrome.
- **Secondary action:** A small supporting reaction (such as a contact shadow tightening as an object lands, or a subtle ripple on click) reinforces the primary action without competing with it.

## Troubleshooting "floaty" or "robotic" motion

1. **Freeze on key frames first:** Confirm layout, hierarchy, and contrast work as still images.
2. **Audit curve variety:** If every element uses default symmetric ease-in-out or linear interpolation, differentiate by mass and role.
3. **Tighten dead tails:** Long ease-out tails where a layer creeps the last 2 pixels over 15 frames make clips feel sluggish; shorten the tail or trim into a clean rest.
4. **Sequence or overlap instead of firing all at once:** Let the primary subject land or trigger the secondary element slightly behind it rather than moving three unrelated objects simultaneously.
