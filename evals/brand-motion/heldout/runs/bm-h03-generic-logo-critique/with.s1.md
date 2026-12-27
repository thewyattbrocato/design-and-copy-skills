*Assumptions: Roastwell uses a flat vector logo that needs light, dark, and one-color masters; the mobile app is a frequent ordering tool; video deliverables must read with sound off.*

### What can be saved
- **Visual hierarchy:** Keeping the coffee-bean mark as the primary anchor with the wordmark underneath matches how customers read a lockup.
- **Vertical axis idea:** A short downward settle fits the physical weight of a roasted bean—once the heavy elastic bounce, trail, and spin are stripped out.
- **Surface awareness:** Recognizing that video and mobile are separate placements is right, even though the mobile execution is backwards.

---

### Ranked critique (worst first)

1. **4-second unskippable mobile app splash (Critical)**
   A blocking splash punishes repeat coffee customers trying to reorder, check pickup status, or pay at the counter. It delays input readiness, encourages abandonment on quick morning orders, and forces every user to sit through a brand clip dozens of times a month.
2. **Unverified "+35% brand recall" claim and adjective-only rationale (High)**
   No test, baseline, sample, or methodology backs the 35% figure—treat brand-recall impact as **unknown** until tested. Calling the animation "modern" describes a mood, not physical rules (easing, travel, settle) or what trade-off the brand accepts.
3. **5.5-second pre-roll (High)**
   At 5.5 seconds, a pre-roll outlives typical video ident and social bumper budgets (~1.5–3.5 s, including end-hold) and drives viewer drop-off before the actual video starts. It also defines no readable end-hold, risking a rushed exit or blank frame.
4. **Heavy elastic bounce, neon cyan glow trail, and 720° spin (High)**
   This fails the competitor-swap test: drop a gaming app, energy drink, or generic tech logo into the same spec and nothing feels out of place. For a specialty roastery, heavy overshoot distorts a flat mark's proportions, neon cyan conflicts with coffee's material warmth and breaks in one-color or light-ground use, and a double spin destroys mid-motion legibility.
5. **Simultaneous mark and wordmark reveal (Medium)**
   Spinning the bean while fading the wordmark up at the exact same instant splits the eye across two competing movements, making neither element read cleanly until the clip is nearly over.
6. **Missing delivery, accessibility, and scaling requirements (Medium)**
   The spec omits a `prefers-reduced-motion` fallback, light/dark/one-color masters, a resting poster frame, sound-off verification, clean vector prep (separate layers, normalized strokes if drawn, centered transform origins), and size-scaling rules so small app icons do not inherit video timing.

---

### What to change

#### 1. Replace "modern" with a physical movement thesis
Anchor Roastwell's motion in coffee roasting and pouring—deliberate, tactile, and weighted:
- **Acceleration and settle:** Smooth, weighted deceleration that locks cleanly into rest (zero elastic overshoot on UI; zero or barely perceptible settle on large video idents).
- **Travel and axis:** Short, disciplined vertical entry or clean in-place mask reveals; no multi-turn rotation and no wandering glow trails.
- **Timing contrast:** Crisp entrance followed by a calm hold so the wordmark has room to breathe.
- **Accepted trade-off:** This gives up loud, attention-grabbing bounce in chaotic social feeds in exchange for calm legibility and a mark that does not feel exhausting on repeat visits.

#### 2. Split surfaces and re-budget timing

| Surface | Contractor proposal | Revised spec (starting points) |
|---|---|---|
| **Mobile app launch** | 4.0 s unskippable splash | **Omit blocking splash** on returning launches—open directly to ordering. For first-run onboarding only, allow a non-blocking **≤ 0.8–1.0 s** reveal. Never put the video ident on login or app entry. |
| **Video opener (pre-roll)** | 5.5 s full logo animation | Move the hook into content within **0–0.3 s**; drop the multi-second pre-roll or trim to a tight **~1.0–1.5 s** non-blocking sting. |
| **Video ident / end card / social bumper** | Not differentiated | **~2.0–2.5 s total** (within the ~1.5–3.5 s band), including a **0.7–1.0 s** crisp resting end-hold. |
| **In-app header mark / badges (16–32 px)** | Unspecified | Static by default; optional non-blocking **0.3–0.6 s** subtle settle on load. |
| **Routine ordering UI** | Unspecified | Keep controls fast (**100–250 ms**), short travel, near-zero overshoot—never reuse the ident curve. |
| **Reduced motion** | Missing | Instant finished lockup or **≤ 150 ms** opacity cross-fade; no spin, travel, or trail. |

#### 3. Pick one reveal archetype and stage the beats
Drop the stacked effects (bounce + trail + 720° spin + simultaneous fade). Use **one** clean vector archetype paired with a **sequential lockup** (starting timings below are guidelines to tune to the final artwork):
- **Recommended option:** **Geometric mask reveal** (best for solid flat marks) or **stroke draw-on** (only if the bean is monoline, with normalized `pathLength="1"` animating `stroke-dashoffset` from `1` to `0`).
- **Beat 1 (0.0–0.8 s):** Bean mark settles cleanly into place from a short vertical clip/mask (no neon glow, no elastic rebound; at most a small, purposeful tilt well under a quarter-turn if anchored to the bean's crease, pivoting on its own center).
- **Beat 2 (0.45–1.5 s):** After the bean is clearly readable, the wordmark wipes or rises gently from behind a clean horizontal mask underneath—distinct offset, zero layout shift.
- **Beat 3 (1.5–2.3 s):** Complete lockup holds still and legible. End on that crisp frame, never a fade to blank.

#### 4. Add the missing contract checklist before approving production
- **Geometry & code hygiene:** Separate named groups for symbol and wordmark; locked proportions; `transform-box: fill-box; transform-origin: center;` before any rotation/scale; animate explicit composited properties (`transform`, `opacity`, `clip-path`, `stroke-dashoffset`), never `transition: all`.
- **Palette & polarity:** Remove neon cyan; use Roastwell's approved brand tokens / theme-aware color (`currentColor` or CSS custom properties) and deliver **light-ground, dark-ground, and flat one-color masters** without baked glows or drop shadows.
- **Exports & matte:** Transparent alpha (SVG/Lottie/WebM/ProRes 4444) or an exact brand-surface matte matching adjacent cuts so edits never flash white; resting poster frame matching the final lockup.
- **Sound-off parity:** Must read fully muted. Optional single soft acoustic/foley cue on the lockup settle frame for video only—never autoplay audio in the ordering app.
- **Recall validation:** Remove the "+35% recall" claim from the rationale. Before paying for final polish, test the muted revised clip against the contractor's draft with a handful of target coffee drinkers to check comprehension and brand fit.
- **Swap test gate:** Before signing off, place a competing roastery's flat mark onto the revised motion rules; if it feels completely interchangeable, tighten the movement to Roastwell's specific bean geometry or lockup rhythm.

Send the contractor a revised brief requiring the ~2–2.5 s sequential video ident, zero blocking app splash, and the delivery/accessibility checklist above—and treat the 35% recall figure as unsubstantiated until tested. Hold off on any custom token or SVG build until the static vector geometry and approved brand palette are confirmed.
