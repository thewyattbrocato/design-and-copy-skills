**No — reject the high-energy reel proposal.** A post-storm outage summary covering restoration figures and billing-credit steps is dense informational and regulatory-adjacent communication for frustrated customers who want facts, accountability, and clear instructions. High-energy motion actively undermines credibility and makes numbers and steps harder to read, pause, or screenshot.

Use a **calm, static-first annotated sequence** with frame-snapped straight cuts, locked typography, and generous still holds instead.

### What to push back on (and replace with)

| Contractor proposal | Why it fails here | Do this instead |
|---|---|---|
| **Whip pans** | Disorients viewers, smears text and numbers, adds motion discomfort, and signals hype after a disruptive event. | **Frame-snapped straight cuts** between chapters, and gentle straight-rail horizontal movement only when advancing along the timeline. |
| **Kinetic overshoot titles** | Elastic bounce reads playful/promotional and undercuts utility authority. | **Zero overshoot.** Confident ease-out arrival that stops cleanly (12–18 frames at 30 fps) — or crisp static chapter plates. |
| **Camera push-ins on every stat** | Forces eyes to re-focus on moving numerals and makes pausing/screenshotting unreliable. | **Locked static frames.** Put one primary metric group on screen per beat; create emphasis with a brief **0.4–1.0 s still beat** before a key figure or a restrained color/rule highlight. |
| **Fast rhythmic cuts** | Starves reading time; people watching muted on a phone miss dates, totals, and eligibility rules. | **Explicit reading holds** budgeted as `entrance + clean still hold + exit` (exit wipes never count as reading time). Read every on-screen phrase aloud once during its still hold to verify pace. |

*Note on the contractor’s goal ("keep viewers engaged"):* For a public-service update, retention comes from **tight copy, one focal item per beat, consistent eye-trace, and zero fluff** — not kinetic spectacle.

---

### Recommended production direction

*Assumptions (adjust once confirmed): **30 fps on ones** (3,600 integer frames total), **16:9** primary web/YouTube master with caption-safe margins, **muted-first** delivery, calm utility brand tone.*

- **Cadence & motion blur:** **30 fps on ones** for crisp vector text and modest file sizes. Keep **motion blur off or minimal (0°–90°)** on typography, data bars, timelines, and UI steps so numerals never smear.
- **Timing & spacing (no single shared curve):** Vary frame counts and easing by element role instead of pasting one linear or auto-ease preset everywhere:
  - Heavy/anchor elements (chapter plates, summary cards): **12–18 frames**, confident ease-out, zero bounce.
  - Light/linear elements (timeline markers, progress bars, rule underlines): **8–14 frames**, smooth straight-rail deceleration (no arcs or squash-and-stretch on text/charts).
  - Micro signals (status dot, step check, click state): **1–4 frames**, crisp snap — no sluggish ramps.
- **Purposeful stillness:** Zero ambient floating icons, pulsing badges, or drifting textures behind readable text. Use a **persistent full-bleed background stage** spanning frames `0–3599` so cuts never flash white or black.

---

### Proposed 2:00 shot sheet (30 fps / 3,600 integer frames)

Replace bracketed items with verified outage data before locking. Every cut lands on an exact integer frame (`frame / 30`).

| Beat & time | Integer frames | Focal action (1 per beat) | Timing & spacing | Clean still hold | Seam out | Muted-first on-screen text |
|---|---|---|---|---|---|---|
| **1. Summary opener** (`0:00–0:08`) | `f0–f239` (240 f) | Frame 0 opens immediately readable (no fade from black); subtle rule settles beneath headline. | Static headline at `f0`; rule draws `f0–f14` (ease-out). | ~7.5 s (`226 f`) | Straight cut at `f240` | `[Storm Name] Outage Summary` · `[Date range]` · `[X]` restored · Billing-credit steps included |
| **2. Outage timeline** (`0:08–0:32`) | `f240–f959` (720 f) | Horizontal timeline builds left-to-right across 3 sub-beats (240 f each): Storm impact → Restoration waves → Current/final status. | Rail/marker glides `12–15 f` per step (straight rail, ease-out, zero overshoot). | ~7.5 s per milestone (`~225 f` each) | Straight cut at `f960` | Exact timestamps, peak outages (`[X]`), key milestones, `[All/99%]` restored timestamp |
| **3. Restoration numbers** (`0:32–0:54`) | `f960–f1619` (660 f) | 3 locked metric cards (220 f each): Total restored → Crew/avg restoration time → Remaining pockets/follow-up. | `15 f` calm stillness before hero figure; bar/card settles `12–14 f` (ease-out). | ~6.4 s per card (`~191 f` each) | Intentional hard cut at `f1620` (chapter shift) | Large static figures + clear units, comparison baseline if used, plain exception note |
| **4. Billing-credit rules** (`0:54–1:08`) | `f1620–f2039` (420 f) | Single eligibility card summarizing who qualifies, automatic vs. requested credit, and bill-cycle timing. | Plate resolves `14 f` (ease-out); zero motion after. | ~13.5 s (`406 f`) | Straight cut at `f2040` | Eligibility threshold (e.g. `[>X hrs]`), credit amount/timing, automatic vs. claim required |
| **5. Billing-credit steps** (`1:08–1:44`) | `f2040–f3119` (1,080 f) | 3 sequential step frames (`360 f` / 12 s each) walking through updated submission/verification flow (see portal note below if using screen capture). | Per step: `12–16 f` transition (or choreographed click/zoom) with steady end pose. | ~8–11 s per step (read-aloud checked) | Straight cut at `f3120` | Numbered Step 1 / 2 / 3 titles, exact field/button names, confirmation cue |
| **6. Help & next steps** (`1:44–2:00`) | `f3120–f3599` (480 f) | Final locked contact card (URL, phone, outage map, escalation window) held fully opaque to frame `3599`. | Card settles `14 f` (ease-out); **never fades out**. | ~15.5 s (`466 f`) | End hold (no truncation) | `[portal URL]` · `[phone]` · `[outage map link]` · Save/transcript note |

*(If Step 5 uses an **actual billing-portal screen walkthrough** instead of static step cards: capture source UI at **2×/4K** so zoomed text stays sharp; dwell **0.8–1.5 s** on entry before moving; enlarge the cursor **1.5×–2×** on a gentle curved eased path; dwell **4–10 f** on hover then animate a **3–5 f** click press; zoom smoothly with comfortable margin around active fields; speed-ramp typing to **2–4 f/char** instead of real-time; one focal action at a time; hold **1.5–3.0 s** minimum on the confirmation state.)*

---

### Transition & continuity ledger (why it won't feel like a clunky slideshow)

| Seam | Outgoing | Cut type | Incoming | Anchor / persistent ground |
|---|---|---|---|---|
| Beat 1 → 2 (`f240`) | Held summary plate | Frame-snapped straight cut | Timeline rail enters left-to-right | Shared persistent background + locked top-left chapter bar |
| Inside Beat 2 | Previous milestone active | Consistent left-to-right rail advance (no reversal) | Next milestone highlights; prior stays muted on rail | Shared horizontal axis |
| Beat 2 → 3 (`f960`) | Timeline held | Intentional straight cut | First metric card locked in same upper-center safe zone | Locked header bar & background |
| Beat 3 → 4 (`f1620`) | Final metric card held | Intentional hard cut (chapter shift) | Billing-credit rules plate | Shared margin grid |
| Beat 4 → 5 (`f2040`) | Rules plate held | Straight cut | Step 1 aligns with top-left eye-trace | Persistent 1–2–3 step indicator rail |
| Beat 5 → 6 (`f3120`) | Step 3 confirmation held | Straight cut | Contact & links card held to `f3599` | No fade-to-black dip |

*(If the contractor uses any short cross-dissolve, keep the outgoing layer at 100% opacity underneath while the incoming layer fades in over it — fading both simultaneously exposes a midpoint dip against the background.)*

---

### Safety, accessibility, and muted-first deliverables

Require these in the contractor's scope alongside the MP4:
- **Flash safety:** Stay strictly below **3 flashes per second** (avoid large high-contrast luminance flips and saturated red warning strobes — storm/alert badges should be static or smoothly transitioned). *(WCAG 2.3.1 / ITU-R BT.1702 baseline; verify local broadcast rules if airing on TV.)*
- **Pause/stop controls:** Any auto-playing embed lasting past ~5 s must include visible pause/stop/hide controls (do not auto-loop silently without controls).
- **Muted-first parity:** Every essential fact, date, number, eligibility rule, and step must be legible with audio off. Deliver **synchronized captions (SRT/VTT)** plus a **plain-text transcript** for copy/pasting URLs and numbers.
- **Poster / Frame 0:** Open directly on the informative Beat 1 summary card — never black, white, or mid-fade — and export a matching static poster image.
- **Reduced-motion fallback:** Export a static summary graphic (matching key numbers + billing-credit steps) for `prefers-reduced-motion: reduce` users and quick scanning on mobile.

---

### Export QA gate (before publishing)

Do **not** approve from a live NLE/browser preview alone. Have the contractor export the final MP4 and inspect frame-exact stills (e.g., via an `ffmpeg` contact sheet) from the rendered file:
1. **Frame 0 & poster:** Fonts fully loaded, crisp, zero blank or unstyled flash.
2. **Every cut (`cut − 1`, `cut`, `cut + 1`):** No 1-frame white/black gap, zero opacity dip, consistent stage ground and header alignment.
3. **Mid-motion frames:** No clipped masks or blurred numbers/UI labels.
4. **Mid-hold frames:** High contrast, safe margins clear of caption bars and mobile player UI, zero stray background wobble.
5. **Final resting frame (`f3599`):** Complete, opaque contact card — never truncated mid-fade.
6. **Muted 1× playback pass:** Watch once with sound off and read every on-screen phrase aloud during its hold.

---

### Four quick details to confirm with your contractor before locking
1. **Aspect ratio & channels:** 16:9 web/YouTube only, or do you also need a native 9:16 vertical cutdown (not a zoomed crop)?
2. **Billing-credit format:** Static annotated 3-step cards, or a staged walkthrough of the actual online portal?
3. **Audio:** Will there be a voiceover track, or music-only/silent (muted-first on-screen text is required either way)?
4. **Brand rules & deliverables:** Existing Meridian Grid typography/color palette, plus confirmation they will deliver the poster frame, static fallback, SRT captions, and transcript.
