*Assumptions: flat geometric vector mark, light and dark surface grounds, high-frequency dispatch web app kept separate from low-frequency marketing video, and sound-off readability required across all surfaces.*

---

# Movement & Animation

Yardline Freight moves with the physics of a freight yard, not a consumer novelty app: heavy loads sliding straight along painted lanes and locking cleanly against a dock. Product designers and video editors share the same movement DNA, applied at two distinct speeds so brand character comes through in launch films without taxing dispatchers across an eight-hour shift.

## 1. Movement Thesis

Every animation across Yardline Freight follows four physical rules:

- **Acceleration and settle:** Fast initial engage, weighted deceleration, and a firm mechanical lock at rest. Everyday product UI settles with zero overshoot. Large expressive video moments may carry a single subtle, tightly damped seat (never a rubbery or repeating bounce).
- **Travel and axis discipline:** Movement tracks orthogonal horizontal and vertical lines—mirroring yard lanes, dock bays, and dispatch boards. Use the horizontal axis for route progress, handoffs, and lockup builds, and the vertical axis for stacked lists, sheets, and bay states. Avoid sweeping arcs, floating orbits, and diagonal flourishes.
- **Timing contrast:** Tight, clipped transitions during active work; deliberate, unhurried end-holds in video so routes, figures, and wordmarks lock long enough to read at a glance.
- **Accepted trade-off:** Committing to disciplined, zero-bounce arrivals makes the platform calm and legible during high-pressure dispatch shifts, at the deliberate cost of giving up the loud, elastic bounce and visual flash designed to stop scrolling in crowded social feeds.

### What Never Changes vs. What Flexes

| Shared invariants (identical everywhere) | Surface variables (tuned by format) |
| --- | --- |
| Orthogonal horizontal/vertical travel and straight edge masks | Duration and end-hold length |
| Crisp deceleration into a firm resting lock | Travel distance and pixel displacement |
| Two-beat anchor order: primary element locks before secondary copy | Stagger cadence and multi-layer mask choreography |

---

## 2. Two Speeds: Productive vs. Expressive

Frequency decides which mode applies. If a dispatcher triggers a surface dozens or hundreds of times a shift, it stays strictly in **Productive** mode.

| Mode | Where it lives | Starting behavior | Job |
| --- | --- | --- | --- |
| **Productive** | Dispatch web app: load boards, tables, filters, drawers, modals, status shifts, inline alerts, form states | ~100–250 ms (large panels up to ~300 ms max), short travel, zero overshoot, immediate input focus | Clarify state changes and preserve orientation without slowing throughput |
| **Expressive** | Launch reels, event bumpers, trade-show loops, marketing web heroes, rare first-run or milestone moments | ~400 ms–3.5 s depending on format, staged mark/wordmark beats, heavier weighted settle | Build a recognizable brand moment where attention is rare and unhurried |

**Hard operational rules for the dispatch app:**

- **Never copy expressive curves onto daily controls.** A 1+ second entrance curve on a dropdown, modal, or load drawer breaks rhythm over a full shift.
- **No blocking splash screens.** Returning dispatchers open directly into the active board or login field with immediate keyboard focus. Reserve multi-second logo builds strictly for marketing pages, release reels, and event screens—never place them in front of app entry.
- **Protect data density.** Live ETA, tender, and exception updates change in place (subtle highlight or crisp text swap) rather than sliding rows across the screen or re-animating unchanged table content.
- **Keep interactive feedback compact.** Hover, press, validation, loading, and skeleton states stay fast, quiet, and visually secondary to operational data; never add decorative brand flourishes to routine UI controls.

---

## 3. Scaling Across Surfaces

Never apply one fixed duration across a 20 px nav badge and a full-bleed reel. Scale timing sub-linearly as surface size grows—bigger screens earn slightly more travel and settle time, while small UI stays instant.

All durations below are starting bands to calibrate against mark complexity, frame rate, and viewing distance:

| Surface | Role / Mode | Starting duration | End-hold | Rules |
| --- | --- | --- | --- | --- |
| **Nav icons & header badges (16–32 px)** | Productive | Static by default; ~150–250 ms on state change | Stays resting | Zero idle loops, stroke traces, or multi-beat choreography. |
| **Web app panels, drawers & live updates** | Productive | ~100–250 ms (drawers/modals <= 300 ms) | Stays resting | Short orthogonal slide or crisp fade; focus moves immediately. Animate only composited transforms, opacity, and clip masks. |
| **In-app header accent / first-run welcome** | Light expressive | ~0.3–0.8 s | Stays resting | Non-blocking, plays once per context, never delays clicking or typing. |
| **Marketing hero & release cards** | Expressive | ~0.4–1.0 s | Stays resting | Single lane-mask or modular build cycle; ends on a complete static frame. |
| **Widescreen launch reels & bumpers (16:9)** | Expressive | **Openers:** hook within frames 0–0.3 s<br>**Outros / end cards:** ~1.5–3.5 s | ~0.5–1.0 s readable hold | Openers cut straight into content before drop-off. End cards resolve cleanly and hold the full lockup. |
| **Vertical social bumpers (9:16)** | Expressive | Same ~1.5–3.5 s end-card budget; immediate opener hook | ~0.5–1.0 s readable hold | Scale type and margins up for phone viewing distance; keep lockup and captions clear of platform UI chrome safe zones. |
| **Full event / trade-show openers** | Expressive | ~3.0–5.0 s | >= 1.0 s readable hold | Rare keynote or booth loop headers only. |

---

## 4. Mark & Lockup Choreography

Keep mark animation disciplined across web accents and video idents:

- **Pick one reveal archetype—never stack effects.**
  - *Default:* **Geometric lane-mask reveal**—solid symbol segments and typography emerge cleanly from straight orthogonal clip edges with zero distortion or blur.
  - *Alternative (only if the mark structure calls for it):* **Modular build-on** for multi-block marks (brief ~40–90 ms staggers in video from one shared baseline or axis), or **single-stroke draw-on** strictly for a continuous route line. Do not combine tracing, spinning, scaling, and bounce on the same lockup.
- **Stage symbol and wordmark on separate beats.** Establish the primary anchor (symbol) first, then resolve the wordmark from an adjacent straight mask edge after a clear offset (~100–180 ms in web accents; ~6–12 frames at 30 fps in video). Never bring both up from `scale(0.2); opacity: 0` on the exact same frame.
- **Protect mark geometry.** Lock aspect ratios (no squash or stretch). Rotate only if a mechanical cue requires a tiny pivot around the element's true center—never spin 360° or 720°.
- **End complete and sharp.** Never fade an outro bumper back out to a blank frame or leave partial opacity traps in web animations. The final resting frame must be crisp, full-contrast, and usable as the video thumbnail or static fallback.

---

## 5. Starting Timing & Curve Reference

Name motion roles by **purpose**, not appearance (use `panel-shift` or `ident-lockup`, never `fast` or `bouncy`), so teams can retune timing without renaming references across code and After Effects templates.

| Semantic role | Mode | Starting duration | Curve posture | Starting cubic-bezier |
| --- | --- | --- | --- | --- |
| `state-change` | Productive | 120–160 ms | Immediate engage, crisp zero-overshoot stop | `[0.2, 0, 0, 1]` |
| `panel-shift` | Productive | 180–260 ms | Controlled orthogonal travel, firm lock | `[0.2, 0, 0, 1]` |
| `accent-reveal` | Light expressive | 350–650 ms | Weighted deceleration into clean rest | `[0.16, 1, 0.3, 1]` |
| `ident-lockup` | Expressive | 600–900 ms per staged build (1.5–3.5 s total with hold) | Weighted freight settle, zero rubbery wobble | `[0.16, 1, 0.3, 1]` |

Keep a single shared source of truth between engineering and motion templates. Any campaign-specific departure (for example, an annual freight summit bumper) must be documented as a scoped override with an expiry date—never forked into core product defaults.

---

## 6. Accessibility, Sound & Delivery Standards

- **Reduced motion is mandatory.** Every web and in-app animation must honor `prefers-reduced-motion: reduce`, replacing sliding travel, wipes, and rotations with an instant state change or a brief opacity cross-fade (`<= 150 ms`) straight to the resting layout or finished lockup. Status, errors, and delays must always remain legible without motion.
- **Sound-off first.** Every video opener, launch reel, and social bumper must read completely while muted. When a video uses an optional audio cue (such as a dry mechanical latch or detent tap—not a bright consumer chime), align its single peak to the frame where the wordmark locks home. Keep web-app brand motion completely silent.
- **Ground polarity and clean mattes.** Deliver animated lockups for light grounds, dark grounds, and flat one-color contexts without baked-in drop shadows or gradients. Export on clean alpha transparency or an exact brand-surface matte matching adjacent footage so scene cuts never flash white. Always pair every video deliverable with a crisp resting poster frame.

### Off-Limits (Never Ship)

- Elastic overshoot, wobbling springs, or rubbery bounce on data, controls, or the mark.
- Neon glows, lens flares, heavy motion blur, or futuristic scanline effects.
- Full or double spins (360°–720°) on the logo or icons.
- Blocking splash screens ahead of the dispatch workspace or login.
- Symbol and wordmark racing in on the exact same beat, or clips ending on an empty frame.
- Blank-check transitions on all properties in CSS (animate only explicit transform, opacity, and clip properties).

---

## 7. Distinctiveness & Pre-Ship Checks

**Swap test:** Drop a rival logistics platform's logo and palette onto your animation before approving it. If nothing looks out of place, cut generic upward fades, bounces, or glows until the orthogonal lane travel, firm mechanical lock, and two-beat staging clearly belong to Yardline Freight. Do not cite brand-recall, trust, or recognition lifts unless backed by audience testing—recognition impact is **unknown** until tested; screen muted cuts with a small group of real dispatchers and freight buyers before locking a major brand refresh.

### Before Shipping

**Product designers & engineers**
- Routine UI stays within ~100–260 ms (drawers <= 300 ms) with zero overshoot and immediate focus.
- Returning dispatchers land directly in the board with no splash delay.
- Live table updates change in place without jostling surrounding rows.
- `prefers-reduced-motion` resolves immediately (or <= 150 ms fade) to the final state.
- Only explicit composited properties animate; resting marks adapt cleanly to light and dark surfaces.

**Video editors & motion designers**
- Openers show purposeful orthogonal movement by frame 0–0.3 s; end cards land within ~1.5–3.5 s including a ~0.5–1.0 s readable hold.
- Symbol locks before the wordmark on a separate beat using one reveal archetype.
- Vertical (9:16) cuts keep lockups and captions inside platform safe zones and legible at arm's length.
- Muted playback communicates the full story; any optional detent sound lands on the wordmark lock frame.
- Master exports cover light, dark, and one-color grounds with clean alpha/matte and a sharp final poster frame.

---

If you want to operationalize this next, I can turn Section 5 into cross-platform design tokens (with a spring-extension mapping for video/native) or build an SVG/CSS reveal spec once you share the mark's geometry.
