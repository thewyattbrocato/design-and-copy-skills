# Timing and easing

Load this when choosing numbers. These are starting points to test, not laws; the governing idea is as fast as it can be while still legible, and a feel test beats a table.

## Duration by size of change

| Change | Starting range |
|---|---|
| Hover and press feedback | 100 to 150 ms |
| Small local change (toggle, checkbox, small reveal, tooltip) | 150 to 250 ms |
| Medium (menu, toast, expanding panel, tab content) | 200 to 300 ms |
| Large travel or full-screen transition | 300 to 500 ms |
| Loader or deliberate demonstration | Can exceed 500 ms |

- Keep the total on any frequent path well under about 400 ms.
- Exits run about a fifth to a third shorter than entrances; people already know what is leaving.
- A complex curve (overshoot, long tail) needs a few tens of milliseconds more than a simple fade, or it reads as broken.
- Bigger distance and bigger area get more time; the same speed over a longer path means a longer duration.
- Shorter than about 100 ms often does not register as motion. That is fine for feedback you only need to feel.
- Durations on a small screen can stay the same or shrink slightly; do not scale up with the viewport.

## Easing by direction

| What is happening | Use |
|---|---|
| Arriving, appearing, entering | Ease-out: fast start, soft landing |
| Leaving, closing | Ease-in, or a quick fade |
| Moving between two on-screen positions | Ease-in-out |
| Continuous progress or an infinite loop | Linear |
| Following a finger or a thrown release | A spring or the gesture's own velocity |

Starting curves (cubic-bezier control points):

- Ease-out, gentle: `0.2, 0, 0, 1`
- Ease-out, stronger landing: `0.16, 1, 0.3, 1`
- Ease-in: `0.4, 0, 1, 1`
- Ease-in-out: `0.4, 0, 0.2, 1`

The browser's default `ease` is acceptable for small color changes and not a design decision for anything else.

Duration and easing are separate choices. The same 200 ms feels different with a linear, a soft ease-out and a springy curve; change the curve before you change the duration.

## Springs and two-phase gesture physics

- Use springs for drag release, sheets, and anything that tracks a finger; velocity carries over, so interruption is smooth.
- **Spatial vs. effects springs:** keep springs with subtle overshoot on spatial properties (position, scale, shape) only. For effects (color, opacity, shadow, elevation), stay critically damped with zero overshoot or use a clean ease-out curve so hues and opacity never flash past their target.
- **Specify and approximate springs cleanly:** express springs as stiffness, damping and mass, or as perceptual duration and bounce, and cap settle time inside the duration bands above. Where a web project has no JS spring runtime, approximate a damped spring with CSS `linear()` and place a standard cubic-bezier `transition-timing-function` ahead of it as a fallback.
- **Track phase (while pointer is down):** use a small movement deadzone (around 4 to 8 px) and lock to the dominant axis before committing so a horizontal swipe does not fight page scrolling; declare `touch-action` explicitly (`pan-y` for horizontal swipes, `none` for free drag). Follow the pointer one-to-one with transitions disabled, link companion visuals (such as scrim opacity or background scale) directly to drag progress, and apply progressive non-linear rubber-banding past bounds instead of a hard stop. Clip drag containers with `overflow: clip` rather than `overflow: hidden` so they do not silently become scroll containers.
- **Release phase (when pointer lifts):** inherit release velocity and project where the surface would coast to pick the nearest detent, snap point or dismiss threshold — a quick flick can dismiss before halfway, while a slow drag commits only past the threshold. Keep every settle interruptible if the person grabs the surface mid-flight.
- **Asymmetric press and long-press:** keep tap feedback crisp (around 80 to 120 ms press-in, 120 to 180 ms ease-out release). For hold-to-confirm gestures, pair a steady, deliberate fill ramp while held with a fast snap-back (around 120 to 180 ms) on early release.
- **Single-pointer and keyboard parity:** every drag, swipe or long-press needs an accessible tap, button or keyboard alternative so the action never depends on dragging.
- **Direct-manipulation predictability and immediacy:** keep some visible response inside ~70 to 100 ms of input even when the settle/release phase runs longer (a slow ease-in attack feels sluggish). Three failures make controls feel random beyond bad easing: **control ambiguity** (overlapping chords/taps firing inconsistently), **state overwhelm** (the same gesture doing different things across unclear hidden modes), and **unclear staging** (feedback buried under competing motion). Drive continuous motion from velocity/forces rather than rigid linear teleportation so paths arc naturally.
- Product-grade defaults: near critical damping, tiny or no overshoot. A spring with visible bounce is a brand choice and rarely belongs on frequent controls.

## Stagger arithmetic

Total delay = (items - 1) x offset, and the last item still has to finish its own motion.

- Offset about 20 to 40 ms per item.
- Cap the total delay at about 200 to 300 ms; for more items, shrink the offset or stagger only the first several and let the rest arrive together.
- Do not stagger lists people act on at once or update often.
- Entrances can stagger; exits should usually go together.

Example: ten items at 30 ms offset is 270 ms of delay plus 200 ms of motion, which is already near the limit; twenty items must shrink to about 10 to 15 ms or only the first eight stagger.

## Small touches

- Anticipation (a slight move the other way first) is spice for brand moments, not controls.
- Overshoot and squash read as soft, toy-like material; keep them tiny and off hit targets.
- A move along a slight arc looks placed for something flying to a destination; drawers, sheets and anything on a rail slide straight.
