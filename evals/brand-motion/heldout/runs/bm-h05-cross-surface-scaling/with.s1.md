*Assumptions: flat geometric vector mark, light and dark UI grounds, frequent studio/control workflows separated from rare launch media, and sound-off-first social viewing.*

Vespera’s instinct to unify movement across hardware-adjacent software and video is right, but copying a single 1.6-second sweeping reveal onto everything breaks both ends: it makes daily mixing controls feel sluggish and distracting, while leaving vertical launch reels without a fast hook or a readable end-hold.

## Movement Thesis & Trade-off

Ground Vespera’s motion in how a **calibrated studio monitor** behaves: fast transient attack, flat response, zero ringing.

- **Acceleration and settle:** Steep, immediate departure into a heavily damped, monotonic deceleration that locks onto its resting coordinate with **zero overshoot** (think a damped driver cone returning dead-stop—no rubbery bounce or ringing tail). Even on full-screen video, weight comes from a longer deceleration curve, not elastic rebound.
- **Travel and axis discipline:** Strictly orthogonal horizontal or vertical motion (`transform` and `clip-path` wipes aligned to the monitor baffle/meter grid). Replace curved sweeps, orbital arcs, glows, and multi-turn spins with short, straight-line mask reveals.
- **Timing contrast:** Crisp transient starts followed by completely still resting holds. Resting UI never pulses, breathes, or loops idly.
- **Honest trade-off:** Heavily damped, straight-line restraint feels dependable and non-fatiguing over 8-hour mixing sessions—at the cost of giving up loud, bouncy, attention-grabbing flair in crowded social feeds. On social, Vespera has to win attention through contrast, immediate frame-0 motion, and bold framing rather than elastic bounce.

## Polarity: Productive vs. Expressive

| Mode | Where it lives | Starting behavior | Goal |
|---|---|---|---|
| **Productive** | Toolbar badges, desktop panels, tabs, drawers, daily mobile app entry | Fast (~120–280 ms), short straight-line travel, zero overshoot | Confirm state changes cleanly without interrupting studio focus |
| **Expressive** | Rare first-run onboarding accent, product launch reels, 9:16 social bumpers | Deliberate (~0.7–3.0 s depending on format), staged mark-then-wordmark beats, dead-still end-hold | Build a recognizable brand moment in low-frequency viewing |

**Frequency rule:** Never copy a 1+ second expressive curve onto controls used dozens of times per session. Keep utility software purely productive and push full multi-second reveals out to marketing and release video.

## Invariants, Variables & Distinctiveness Check

- **Invariants (never change across surfaces):**
  1. Steep-attack, critically damped easing posture (front-loaded motion, clean quiet settle, zero overshoot).
  2. Orthogonal axis and directional mask reveal (horizontal/vertical only—no sweeps or spins).
  3. Transient-then-still rhythm (motion only marks change; zero idle drift).
- **Variables (scale sub-linearly with surface size and frequency):** Duration, travel distance, choreography beat count (1 beat vs. sequential mark → wordmark), and typography/margin scale.
- **Competitor-swap check:** Swap a consumer party-speaker or bass-heavy headphone logo onto these rules—it looks immediately wrong (too dry, flat, and disciplined, with no bounce, thump, or neon glow). *Brand-recognition or recall lift is unknown without testing; validate muted clips with a handful of real engineers or target buyers before claiming recall gains.*

## Four-Surface Scaling Blueprint

Duration scales **sub-linearly**—from 24 px to 1920 px (80× taller), active transitions grow roughly 4–9×, never 80× and never frozen flat at 1.6 s. All durations below are starting points to tune on real hardware.

| Surface | Mode | Total timing | Choreography & travel | Curve & reduced-motion fallback |
|---|---|---|---|---|
| **Tiny toolbar badge (24 px)** | Productive | Static by default; **~120–180 ms** state shift | Single beat: crisp opacity/fill swap or 1–2 px orthogonal clip; no stroke tracing or pulse loops | Same steep-attack settle, heavily compressed. Reduced motion: instant cut or `<= 120 ms` fade |
| **Desktop control panel** | Productive | **~180–280 ms** enter / **~140–200 ms** exit (optional rare header accent: **~300–500 ms**, non-blocking) | Single edge-anchored slide or `clip-path` mask (~8–24 px travel); controls interactive immediately | Longer deceleration tail for mass; `transform`, `opacity`, `clip-path` only (no `transition: all`). Reduced motion: 0 px travel, `<= 150 ms` fade |
| **Mobile app launch** | Productive default | **0 ms** on returning opens (omit splash); rare first-run only: **<= 0.7–1.0 s** non-blocking | Straight into live control UI. On first-run only, 2-beat axis mask: symbol settles first, wordmark clears a beat later | Zero blocking gate before trim/mute/input. Redirect full 1.6 s+ reels to marketing/store previews. Reduced motion: immediate landing on UI |
| **9:16 social bumper** | Expressive | Opener: **0–0.3 s** hook; Outro: **~2.0–3.0 s** total (**~0.6–1.0 s** end-hold) | Opener starts moving on frame 0 straight into footage. Outro stages symbol first (~0.4–0.6 s), wordmark ~0.2–0.35 s later; ends on complete lockup | Longest damped glide (still zero bounce). Scale type/margins for phone chrome safe zones. Mute-safe; reduced-motion/static end card |

### Surface-Specific Rules

1. **Tiny toolbar badge (24 px):** Hairlines and multi-beat reveals collapse below legibility at this size. Keep the badge quiet at rest and reserve movement strictly for status transitions (connected, standby, muted, clipping). Maintain clean light, dark, and single-color silhouettes.
2. **Desktop control panel:** Share the easing curve posture and orthogonal direction with the rest of the brand, not the duration. Avoid sweeping entire panels across the screen—short anchored travel preserves spatial orientation over meters and faders. If the brand mark itself ever carries a stroked accent, normalize path length (`pathLength="1"`) rather than guessing pixel dash lengths, and set transform origins to the element's own center.
3. **Mobile companion app launch:** Engineers open a companion app mid-session to adjust trim, switch inputs, or mute monitors. A 1.6-second splash wastes time before the app is actionable and hurts responsiveness on older devices. Launch straight to a ready control surface with immediate connection-state feedback; confine any branded reveal (`<= 1.0 s`, non-blocking, symbol before wordmark) to first-run onboarding.
4. **9:16 vertical social bumper:** Separate **openers** from **outros**:
   - **Opener:** Never open with a 1.6 s slow logo intro—viewers scroll past before content appears. Move on frame 0 (a crisp orthogonal baffle wipe into product footage or headline) and clear the way within 0.3 s.
   - **Outro / end card:** Use ~1.4–2.0 s for the two-beat build (symbol resolves first—via clean mask or tight ~40–90 ms modular stagger if multi-part—then wordmark enters on a separate beat so neither fights for attention), followed by a crisp **~0.6–1.0 s static end-hold** that also serves as the resting poster frame.
   - **Sound parity:** Every beat must read with audio muted. Pin one exact visual lockup frame (when the symbol hits full detent) as the optional sync point for a brief acoustic cue in video exports only—never autoplay chimes in the desktop or mobile apps.
   - **Vertical framing:** Increase lockup scale and typography for arm’s-length phone viewing, keeping marks and captions clear of platform chrome at the top, bottom, and right edge.

## Governance & Quick Checks

- **Single core, scoped overrides:** Keep core product durations and easing curves in shared motion definitions across desktop and mobile. Treat campaign-specific social bumper tweaks as scoped marketing overrides with an expiry—never fork core product motion rules for one launch.
- **Pre-ship check:** Confirm zero overshoot on UI, orthogonal paths only, explicit composited properties (no `transition: all`), light/dark/one-color parity, sound-off readability on video, and tested `prefers-reduced-motion` behavior across every animated surface.

*If you want to implement this next, share your preferred output format (W3C DTCG motion tokens or CSS/SVG guidance) and whether Vespera’s mark is monoline or solid geometric.*
