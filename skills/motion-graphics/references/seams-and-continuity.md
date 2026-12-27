# Seams and scene continuity

Load this when designing multi-scene motion graphics, replacing "slide deck with fades" cuts, matching motion across boundaries, or debugging seam flashes.

## Why motion videos feel like slide decks

A sequence breaks into separate slides whenever every scene:
1. Eases all the way to zero velocity and pauses awkwardly,
2. Fades to a blank white/black gap, and
3. Brings the next scene in from zero velocity along an unrelated or opposing direction.

The eye loses its anchor on every cut and has to re-scan the entire frame from scratch.

## Carrying momentum across cuts (cutting mid-curve)

When Scene B continues Scene A's visual flow, cut while motion is actively traveling rather than after it stops:

- **Outgoing shot (lead-out):** Accelerate the outgoing element or camera over roughly 4 to 8 frames leading right into the cut frame, so exit velocity is clearly non-zero at the cut.
- **Cut on peak velocity:** Place the frame-exact cut where speed is highest (the steepest part of the curve). The eye bridges high-speed motion seamlessly across a scene swap.
- **Incoming shot (lead-in):** Begin Scene B already moving at a matching speed and angle, then decelerate smoothly (ease-out) into the readable hold frame.
- **Do not reverse momentum:** If Scene A exits right or pushes inward (scale up), Scene B should arrive continuing rightward or pushing inward—not bouncing back leftward or pulling out unless a deliberate contrast beat calls for it.

## Match cuts and eye-trace continuity

- **Eye-trace:** Track where the viewer's gaze ends in Scene A (for example, a highlighted button, card corner, or focal badge) and place Scene B's opening focal point in that same screen region so the gaze does not whip across the canvas.
- **Shared carrier geometry (match cut):** Let one recognizable shape—a card frame, badge, circle, or horizontal rule—stay locked in position or expand smoothly from Scene A into Scene B's container. Keep position and bounding-box alignment tight across the cut frame so the handoff does not visibly jump.
- **Editorial priority order:** When technical continuity competes with clarity, preserve story, rhythm, and eye-trace ahead of fancy 3D camera acrobatics.

## Transition and direction ledger

Before animating a multi-scene piece, map every cut in a compact ledger so momentum and axes stay coherent:

| Seam (frame) | Outgoing action & vector | Cut type | Incoming action & vector | Visual anchor / ground |
|---|---|---|---|---|
| Beat 1 → 2 (f90) | Card accelerates up (`-y`) | Mid-curve velocity match | Next view glides up (`-y`) to hold | Shared `#F5F5F2` stage |
| Beat 2 → 3 (f210) | Status pill expands (`+scale`) | Geometric match cut | Pill morphs into summary header | Center-top alignment |
| Beat 3 → 4 (f330) | Holds steady | Intentional hard cut | Final lockup resolves in place | Locked background |

Checking the ledger immediately exposes direction reversals, repeated gimmicks, and unmotivated fades.

## When a straight cut beats a flashy transition

Not every seam needs a whip pan or zoom-through:
- Use an **intentional straight cut** (snapped to the frame grid, zero fade gap) for chapter shifts, tonal pivots, serious/technical material, or crisp rhythmic beats synced to audio.
- Reserve **cross-dissolves** for gentle passage of time or mood transitions—never as a lazy default between every card.

## Preventing 1-frame white, black, or empty seam flashes

Empty flashes at cuts are among the most common code-rendered and timeline export bugs:

1. **Lock a persistent stage background:** Place a solid, full-bleed background layer behind all scenes for the entire timeline duration so no frame can ever fall through to canvas white or transparent black.
2. **Snap every cut to integer frames:** Avoid decimal cut seconds that round differently between outgoing end and incoming start; express cut points as exact frame indices (`frame / fps`).
3. **Eliminate zero-opacity overlap valleys:** When cross-fading two opaque layers, fading both from 0% to 100% simultaneously dips combined opacity at the midpoint, exposing the ground behind them. Keep the outgoing layer at 100% underneath while the incoming layer fades in over it, or overlap scene wrappers by 1 frame on the cut boundary.
4. **Verify boundary frames on the exported file:** Inspect `cut - 1`, `cut`, and `cut + 1` in the rendered video—never assume a live preview caught a single-frame gap.
