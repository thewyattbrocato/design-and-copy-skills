*Defaults assumed: 30 fps on ones, muted-first web/social delivery, calm restrained tone suited to invoicing/finance.*

---

## Ranked Audit & Concrete Replacements

### 1. Stop → 0.5s hold → 0.4s white fade → opposite-side entry *(Critical — primary cause of both "slide deck" feel and fatigue)*
- **What's wrong:** Every cut brings motion to a dead halt, wipes the whole frame to solid white (12 frames of high-contrast luminance reset), and enters from the opposite edge. The viewer's eye loses its spatial anchor and has to whip across the frame to re-scan every scene from scratch—the exact mechanics of a slideshow with harsh crossfades. Repeated white dips also risk zero-opacity overlap valleys and blank seam frames.
- **Replacement:**
  - **Lock one persistent stage background** (solid full-bleed layer) across frames `0–1049` so no transition can ever fall through to canvas white.
  - **Cut mid-motion or on a shared anchor** instead of stopping and fading:
    - *Velocity-matched cut:* Accelerate the outgoing element over **4–8 frames** (`133–267 ms`) right into the cut so exit velocity is non-zero; start the incoming scene already traveling along the **same axis and direction** (never reversed) and ease out to rest.
    - *Shared carrier / match cut:* Keep one recognizable shape anchored across the seam—e.g., Alderpay's `"Send"` button or `"Paid"` pill stays locked in position and expands straight into the next scene's card header.
    - *Intentional straight cut:* For tonal or perspective shifts (photographer view → client view → final CTA), snap directly on an integer frame with **zero fade gap**.
  - **Preserve eye-trace:** Place the next beat's focal point in the same screen region where the viewer's gaze just landed. (If you ever do cross-fade two opaque layers, hold the outgoing layer at 100% underneath while the incoming layer fades in over it.)

### 2. Identical 1.2s (36f) linear interpolation on every card *(Critical — primary cause of "stiff, mechanical, sluggish")*
- **What's wrong:** Constant per-frame spacing (linear) produces a flat plateau on the speed graph—motion reads robotic and weightless. Applying the same **36-frame (1.2s)** duration to every layer treats heavy invoice panels, light tags, captions, and status dots as identical plastic slabs, and 1.2s is roughly **2–3× too slow** for UI cards. *(Note also: saying cards move linearly and "ease to a complete stop" flags a broken tail curve or flat travel capped by a sudden brake.)*
- **Replacement:** Separate **timing** (total frame count) from **spacing** (speed/value graph shape) by physical weight and role at **30 fps**:

| Role / Alderpay example | Duration (30 fps) | Spacing / curve profile | Settle & overlap |
|---|---|---|---|
| **Heavy / anchor** (main app window, full invoice sheet) | **10–16f** (0.33–0.53s) | Steep acceleration into place (ease-in), abrupt deceleration | Zero bounce; optional 2–4f shadow compress |
| **Medium / standard** (line-item card, feature panel, title lockup) | **12–18f** (0.40–0.60s) | Strong ease-out (`cubic-bezier(0.22, 1, 0.36, 1)` style: fast entry, confident landing) | Clean stop; keep overshoot **0%** (or max 2–3% damped only if playful) |
| **Light / thin** (client tag, receipt slip, caption line) | **8–14f** (0.27–0.47s) | Brisk friction-like ease-out glide | Trail primary card by **2–5f** (staggered follow-through) |
| **Micro / signal** (`Paid` dot, status toggle, button click) | **1–4f** (0.03–0.13s) | Near-instant snap; click presses to ~85–90% scale over 3–5f | Zero float, zero 36f ramp |
| **Lead-out into cut** (outgoing scene before velocity-matched cut) | **4–8f** (0.13–0.27s) | Tight ease-in (`cubic-bezier(0.64, 0, 0.78, 0)` style) | Cut at peak speed—never coast to zero |

- Keep UI cards, drawers, and rows on **straight rails** (not floaty arcs); reserve gentle **curved arcs** only for a demo pointer. Trim dead ease-out tails where a card creeps the final 2 pixels over 10–15 frames. Zero squash-and-stretch on typography or UI chrome.

### 3. Four continuously bobbing corner icons *(High — drains attention and drives visual exhaustion)*
- **What's wrong:** Four decorative icons bobbing throughout readable holds split attention five ways (4 corners + center UI/caption), violate **one focal action per beat**, and read like template filler.
- **Replacement:** **Delete the idle bob completely.** Either drop the decorative corner icons outright or render them as **static, low-contrast framing marks** kept cleanly inside safe margins. If you want them to enter at all, let them settle once during the opening or closing lockup (2–5f stagger) and stop at dead zero velocity before any caption or invoice figure is read.

### 4. 0.5s (15f) holds *(High — forces viewers to sprint-read)*
- **What's wrong:** You are spending **1.6s** per cycle on motion + white gap (`1.2s` linear slide + `0.4s` white fade) and only **0.5s** on stillness—just **~24%** of that `2.1s` entrance+hold+exit window. Fifteen frames is barely enough to register a frame, never mind read a caption *and* scan an invoice UI muted on a phone.
- **Replacement:** Treat every beat as `entrance + clean still hold + exit`—never count wipes or slides toward reading time. Reclaim frames from the 36f entrances and 12f white fades:
  - **Caption + invoice UI read:** **2.0–3.5s** (`60–105f`) clean still hold. *Read-aloud test:* speak every on-screen word aloud at a natural pace during the still hold only; if you run out of frames, extend the hold or cut words.
  - **Pre-action orientation dwell** (before a demo cursor moves): **0.8–1.5s** (`24–45f`).
  - **Purposeful stillness** before a key reveal (e.g., `"Paid"` confirmation): **0.4–1.0s** (`12–30f`) of dead stillness creates sharper contrast than constant movement.
  - **Final CTA / end hold:** **1.5–3.0s** (`45–90f`) minimum, fully opaque and settled.
  - Trim scene count to **4–6 crisp beats** across 35s rather than squeezing extra slides in.

### 5. Off-grid decimal cut times: `4.37s`, `11.82s` *(Medium-High — seam flashes and rounding drift)*
- **What's wrong:** At 30 fps (`1 frame = 0.0333s`), decimal timestamps land *between* integer frames:
  - `4.37s × 30 = 131.1 frames` (falls between `f131 = 4.367s` and `f132 = 4.400s`).
  - `11.82s × 30 = 354.6 frames` (falls between `f354 = 11.800s` and `f355 = 11.833s`).
  Outgoing ends and incoming starts can round differently at render/encode time, emitting 1-frame white/empty gaps, double-exposed overlap frames, or audio drift that live preview often hides.
- **Replacement:** Express every cut, keyframe, and duration strictly as **integer frame indices** (`frame / 30`). Snap total runtime cleanly to **`1,050 frames` (`35.000s`, frames `0–1049`)**. Example clean snaps: `4.37s` → **`f131` (`4.367s`)**, **`f132` (`4.400s`)**, or **`f135` (`4.500s`)**; `11.82s` → **`f354` (`11.800s`)**, **`f355` (`11.833s`)**, or **`f360` (`12.000s`)**.

### 6. Cadence, motion blur, and UI-demo details *(Medium — keeps small invoice text sharp)*
- **Frame rate:** Keep **30 fps on ones** as a balanced web/social baseline (one consistent fps across the timeline). Switch to **60 fps on ones** only if dense cursor sweeps/scrolls dominate and larger file sizes are acceptable.
- **Motion blur:** Keep **off or minimal (0°–90°)** on slow invoice screens, line items, and dollar amounts so text stays crisp. Turn on **~180° shutter** only during brief fast positional sweeps (`4–8f` lead-outs) if stepping appears.
- **If showing product walkthrough steps:** Render/capture UI at **2× / 4K** headroom, enlarge pointer **1.5×–2×** on curved eased paths, pause **4–10f** (`130–330 ms`) on hover before a **3–5f** click press, zoom smoothly into active controls with comfortable margin, and compress typing to **2–4f/char** (no real-time typing or typos).

### 7. Safety, silent-first delivery, and export QA *(Lower rank than redesign, mandatory before ship)*
- **Frame 0 / poster:** Never start on solid white or mid-fade (produces a blank social thumbnail). Start `f0` on an informative, styled composition, and supply a matching poster frame.
- **Flash safety:** Removing the 0.4s white resets fixes luminance fatigue; also verify zero transitions exceed **3 flashes per second**, with extra caution on **saturated red** (e.g., overdue-invoice alerts).
- **Muted-first & web controls:** Keep core value claims, numbers, and CTA readable on screen with strong contrast (never audio-only), add captions/transcript if VO exists, provide a **pause/stop control** (required for auto-playing embeds past ~5s), and ship a static **`prefers-reduced-motion: reduce`** still fallback.
- **Post-export verification (not live preview):** Run deterministic font/image/SVG readiness checks before capturing `f0`, then extract stills or a contact sheet via `ffmpeg` from the **final rendered MP4** and inspect: `f0`/poster, **`cut - 1`, `cut`, `cut + 1`** at every seam, mid-motion, mid-hold, and `f1049`. Watch once muted at 1× speed reading every title aloud.

---

## Illustrative 35s Replacement Blueprint (`30 fps`, `1,050 frames`)

*(Illustrative 6-beat structure using your snapped anchor times `f135` and `f360`—plug in your actual copy/screens. Persistent full-bleed stage ground runs `f0–f1049` with zero corner bobbing.)*

| Beat & frames | Time (`s`) | Dur. | Focal action (1 per beat) | Timing & spacing | Clean still hold | Seam out & vector |
|---|---|---|---|---|---|---|
| **1. Hook** `0–135` | `0.000–4.500` | `135f` | Frame-0 hero invoice problem (poster-safe) | `f0–f12` settle (`12f` ease-out); badge trails `f3–f13` (`10f`) | `f13–f129` (`116f` / `3.87s`) | Lead-out `f129–f135` (`6f` ease-in **`-y`**) → velocity-matched cut |
| **2. Build invoice** `135–360` | `4.500–12.000` | `225f` | Auto-fill wedding shoot package & total | `f135–f149` card glides **`-y`** (`14f` ease-out); caption `f139–f151`; dwell `f151–f178` (`27f`); arc/hover/click/fill `f178–f244` (`66f`: `16f` arc + `6f` hover + `4f` press + `40f` fill) | `f244–f354` (`110f` / `3.67s`) | Push `f354–f360` (`6f` **`+scale`**) into `Send` button → match cut |
| **3. Send & track** `360–540` | `12.000–18.000` | `180f` | `Send` button becomes `Sent → Viewed` bar | `f360–f374` settle (`14f` ease-out); caption `f364–f374`; dwell `f374–f404` (`30f`); dot snap `f404–f408` (`4f`) | `f408–f540` (`132f` / `4.40s`) | Holds steady → intentional straight cut (perspective shift) |
| **4. Client pays** `540–735` | `18.000–24.500` | `195f` | Client clicks `Pay now` → `Paid` stamp | `f540–f554` card settles (`14f` ease-out); dwell `f554–f584` (`30f`); cursor/click `f584–f614` (`30f`: `18f` arc + `8f` hover + `4f` press); `Paid` snap `f614–f618` (`4f`) | `f618–f729` (`111f` / `3.70s`) | Push `f729–f735` (`6f` **`+scale`**) into `Paid` pill → match cut |
| **5. Instant payout** `735–915` | `24.500–30.500` | `180f` | `Paid` pill expands to payout summary | `f735–f749` header settles (`14f`); caption `f739–f751`; purposeful stillness `f751–f769` (`18f`); deposit card `f769–f781` (`12f` heavy settle) | `f781–f915` (`134f` / `4.47s`) | Holds steady → intentional straight cut (to CTA) |
| **6. Lockup & CTA** `915–1050` | `30.500–35.000` | `135f` | Alderpay wordmark + URL + call to action | `f915–f929` lockup settles (`14f` ease-out); CTA trails `f920–f932` (`12f`) | `f932–f1050` (`118f` / `3.93s`) | Fully opaque end hold through `f1049` (no fade-out) |

**Sum check:** `135 + 225 + 180 + 195 + 180 + 135 = 1,050 frames = 35.000s`.

**Transition Ledger Check:**
- `f135`: `-y` out → `-y` in (continuous vertical flow, zero reversal)
- `f360`: `+scale` out → `+scale` settle in (shared `Send` button anchor)
- `f540`: still → hard cut (photographer-to-client chapter pivot, zero white gap)
- `f735`: `+scale` out → `+scale` settle in (shared `Paid` pill anchor)
- `f915`: still → hard cut (clean CTA pivot, zero white gap)

If you want this mapped to your exact scenes, share the target aspect ratio (e.g., 16:9 vs. 9:16), whether VO/music drives the cuts, and your current scene list/copy.
