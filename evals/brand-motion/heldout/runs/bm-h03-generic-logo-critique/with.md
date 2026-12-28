*Assumptions: flat vector coffee-bean mark + wordmark, used across light, dark, and one-color grounds, watched muted in feeds, with repeat customers placing daily orders on mobile.*

### What can be saved
- **The anchor-and-lockup pairing:** Using the bean mark as the visual lead with the wordmark underneath fits a clean sequential lockup once separated in time.
- **Separating video from app:** Creating different treatments for video and mobile is the right instinct—the proposed execution just breaks both channels.

---

### Critique (worst to least severe)

1. **4-second unskippable mobile ordering splash**
   Blocking every app open for 4 seconds directly fights what a mobile ordering app is for: repeat customers trying to reorder coffee, check pickup timing, and pay quickly. It slows daily throughput, feels sluggish even on fast hardware, and trains regulars to dread opening the app.

2. **Fabricated-sounding "35% brand recall" claim and adjective-only brief**
   **"Feels modern"** gives zero observable motion rules—anyone can slap bounce and glow onto anything and call it modern. **"Boosts brand recall by 35%"** has no source or audience test attached. Treat brand-recall impact as **unknown** until you test the actual asset with real customers on muted clips; do not pay a premium for an unverified percentage.

3. **5.5-second pre-roll length**
   5.5 seconds blows past the typical **~1.5–3.5 s** budget for video idents and social bumpers. Pre-rolls in particular should hook within the first **0–0.3 s** and hand straight into content; holding viewers in a logo sequence for 5.5 seconds wastes attention before the video even starts.

4. **Swap-test failure: bounce, neon cyan glow, and 720° spin**
   Put an energy-drink, esports, crypto, or SaaS-template icon into those same rules—heavy elastic bounce, neon cyan trail, two full rotations—and nothing feels wrong. For a specialty coffee roastery, those category clichés actively clash with a craft posture. Practically, a **720° spin** destroys silhouette legibility until the clip nearly ends, and a **neon cyan glow** breaks flat dark/light/one-color versatility (packaging, receipts, light backgrounds, monochrome stamps).

5. **Mark and wordmark competing on the same beat**
   Fading the wordmark up at the exact moment the bean drops, bounces, trails, and spins forces the eye to track two unrelated motions at once. Neither reads cleanly while the other is moving.

6. **Missing delivery, legibility, and accessibility requirements**
   The spec omits a readable **end-hold / resting poster frame** (so nothing confirms it won't cut or fade to blank), **sound-off readability**, **light / dark / one-color masters**, a **`prefers-reduced-motion` fallback**, and basic vector/CSS hygiene (grouped layers, centered transform origin, normalized stroke lengths if drawn, explicit animated properties instead of `transition: all`).

---

### What to change

#### 1. Replace "feels modern" with a movement thesis and explicit trade-off
Anchor Roastwell's motion in coffee craft instead of generic tech templates—for example: **weighted, deliberate deceleration with zero elastic bounce**.
- **Acceleration & settle:** Smooth, grounded arrival that locks firmly into place (zero or barely perceptible overshoot on large video surfaces only).
- **Travel & axis:** Short vertical/horizontal moves or in-place masked reveals—no multi-turn spins or floating trails.
- **Timing contrast:** Brisk entry, unhurried resting hold so the wordmark actually reads.
- **Accepted trade-off:** Calm, grounded motion feels trustworthy and holds up after hundreds of views, at the cost of feeling quieter and less flashy in loud, hyper-kinetic social feeds.

#### 2. Split product speed from brand expression
Never reuse a video ident inside the ordering flow, and never move a slowed-down splash back onto login or app entry.

| Surface | Recommended duration | Behavior |
|---|---|---|
| **Mobile ordering app launch** | **0 s** (omit blocking splash) | Land straight in the menu/reorder screen. If a genuine cold-start load needs brand presence, allow at most a **non-blocking ~0.5–1.0 s** reveal—never artificial wait time and never unskippable. |
| **In-app UI & header accents** | **~0.1–0.25 s** (controls) / **~0.3–0.8 s** (subtle header mark) | Keep everyday buttons, cart, and order status fast with zero overshoot. Static resting mark at 16–32 px. |
| **Video pre-roll / opener** | **Immediate hook (0–0.3 s)** | Move straight into content with a brief lower-third or quick cut—save full logo builds for outros. |
| **Video outro / end card & social bumpers** | **~1.5–3.5 s total** (including **~0.5–1.0 s** hold) | Full staged logo lockup, framed inside phone-safe zones for vertical video. |

#### 3. Stage the reveal in one archetype on separate beats
Pick **one** reveal approach that suits a flat bean + wordmark rather than stacking four effects—a **geometric mask / clip reveal** (or subtle **stroke draw-on** if the bean is monoline) paired with a **sequential lockup**:
- **Beat 1 — Bean anchor:** Clean masked rise or subtle draw-on into its resting position with at most a small, purposeful tilt (or 0° rotation). No elastic bounce, no neon glow trail—use Roastwell's actual palette or `currentColor`.
- **Beat 2 — Wordmark settle:** Offset slightly after the bean establishes itself, reveal the wordmark cleanly out from behind an invisible mask into final alignment.
- **Beat 3 — Readable hold:** Hold the complete, crisp lockup still for **~0.5–1.0 s** (never fade out to a blank frame).
- **Optional sound cue (video only):** Mark one frame where a single subtle cue lands (e.g., as the lockup settles), keeping the reveal completely legible muted and silent in the app.

#### 4. Lock the revised contractor deliverables
Ask for these before approving production:
- **Flat vector masters** in **light-ground, dark-ground, and one-color** variants (no baked-in glow or muddy gradients).
- **Clean geometry & code** (if SVG/CSS): separate named symbol/wordmark groups, `pathLength="1"` if stroked (`stroke-dasharray: 1`), `transform-box: fill-box; transform-origin: center;`, explicit composited properties (`transform`, `opacity`, `clip-path`, `stroke-dashoffset`) instead of `transition: all`, and `animation-fill-mode: forwards` so the final frame stays visible.
- **Resting poster frame** (static final lockup) plus clean **transparent alpha or exact brand-surface matte** for video so cuts don't flash white.
- **`prefers-reduced-motion` variant** that disables travel/rotation/stroke drawing and lands immediately (or via a `<= 150 ms` cross-fade) on the finished lockup.
- **Honest verification:** Remove the 35% recall claim from the brief and screen the muted ~2–3 s cut alongside a competitor's logo with a small group of customers before locking the final edit.

If you want to push back in writing, ask the contractor to re-quote a ~2–3 s outro/social ident plus a lightweight SVG/header mark—dropping the 4-second splash cuts scope and risk immediately.
