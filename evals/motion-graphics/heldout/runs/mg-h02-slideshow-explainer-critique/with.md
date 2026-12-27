*Assumptions: 30 fps on ones (1,050 frames, indexed `0–1049`), muted-first web/social delivery, clean restrained tone suited to a financial tool for freelance photographers, tool-agnostic specs in frames/ms and curve shapes. (Confirm aspect ratio and whether voiceover exists before locking final text scaling.)*

---

## Ranked Audit & Concrete Replacements

### 1. Dead-stop → solid-white fade → opposite-side entry *(Highest impact)*
- **What's wrong:** Every cut brings motion to zero velocity, flashes to solid white for 0.4s (12f), and enters the next scene from the opposite side. That destroys momentum, turns the piece into separate slides, forces the viewer's gaze to whip across the frame to re-acquire every shot, and introduces harsh high-contrast luminance alternations (fatiguing over 35s even while staying under the 3 flashes/sec limit).
- **Replace with:**
  - **Lock one persistent stage background** (e.g., warm off-white `#F6F5F2`, full-bleed across `f0–f1049`) so no frame can ever drop to blank canvas white.
  - **Cut mid-motion (velocity match)** where sequential steps continue the same thought: accelerate the outgoing layer over **6–8 frames** (`cubic-bezier(0.55, 0, 1, 1)`) so velocity peaks on the cut frame; enter the incoming layer already moving along the **same axis and direction**, then decelerate smoothly over **12–16 frames**.
  - **Bridge with shared geometry (match cut)** or use an **intentional straight cut** (zero fade gap, snapped to the frame grid) for chapter shifts like moving from the client view to your payout dashboard.
  - **Keep eye-trace anchored:** place each new scene's focal element where the viewer's eye just rested. Never cross-fade two opaque scenes from `100→0` and `0→100` simultaneously (the midpoint dip exposes the ground behind them)—hold the outgoing layer opaque underneath or cut straight.

### 2. Uniform 1.2s (36f) linear card moves with tacked-on stops
- **What's wrong:** 36 frames of flat linear spacing makes every invoice card, badge, and caption travel like the same weightless plastic slab—too slow for UI, robotic through the middle plateau of the speed graph, and missing physical hierarchy. Moving everything with one preset blurs what matters.
- **Replace with:** Separate **timing** (frame count) from **spacing** (curve shape) by role and mass, stagger trailing parts by **2–5 frames**, move structured cards on **straight rails** (save gentle arcs for the demo cursor), and keep overshoot near zero for financial clarity:

| Alderpay element (weight class) | Duration @ 30 fps | Curve / spacing profile | Settle & stagger |
|---|---|---|---|
| **Heavy / anchor** (main invoice frame, payout summary slab) | **12–16f** (400–533 ms) | Rapid acceleration into strong deceleration (steep ease-in on drops; strong ease-out on rail slides) | Tight 2–4f damped settle or clean stop + subtle contact-shadow tighten; zero rubbery bounce |
| **Medium / standard graphic** (line-item cards, payment sheet, headline lockups) | **12–16f** (400–533 ms) | Strong ease-out (`cubic-bezier(0.22, 1, 0.36, 1)`)—fast entry, confident landing, trimmed tail (no 15f creep on the last 2 px) | Clean stop; stagger sequential cards **3–4f** apart |
| **Light / thin** ("Due today" tag, "Arrives next day" chip, receipt slip) | **8–12f** (267–400 ms) | Brisk friction ease-out | Smooth glide to rest; offset **3–5f** behind parent card |
| **Micro / UI signal** ("Sent" pill, "Paid" check, click press, status dot) | **1–4f** (33–133 ms) | Near-instant snap or crisp 2–3f rise | Zero float; optional 4–5f ring ripple on click |

### 3. Starved 0.5s (15f) reading holds
- **What's wrong:** Out of every `1.2s move + 0.5s hold + 0.4s white fade` cycle (`2.1s` / 63f), only **23.8% (0.5s)** is readable hold time—never count entrance moves or exit wipes toward reading time. Viewers can't finish a caption *and* scan invoice line items in half a second, which is why the video feels exhausting.
- **Replace with:** Budget every beat as `entrance + clean still hold + exit`.
  - **Read-aloud gate:** read every on-screen caption aloud once at a natural pace during the **still hold only**; if you run out of frames, extend the hold or cut words.
  - **Orientation dwell:** hold **0.8–1.5s (24–45f)** on a newly shown UI screen before any cursor starts moving.
  - **End/result hold:** hold the final state fully opaque for at least **1.5–3.0s (45–90f)** (the shot sheet below holds **4.03s** on the end lockup).
  - **Purposeful stillness:** insert a **0.4–1.0s (12–30f)** quiet pause right before a key reveal (e.g., payout landing) so the change pops cleanly against stillness.

### 4. Four corner icons bobbing continuously
- **What's wrong:** Idle looping wobble behind captions and invoice figures breaks the one-focal-action-per-beat rule, pulls peripheral vision away from numbers, and destroys the contrast that makes purposeful motion feel crisp.
- **Replace with:** **Remove all corner bobbing during holds.** Either delete the decorative corner icons outright (cleaner editorial feel for photographers) or let them settle into static, low-contrast framing elements on arrival and stay **0 px motion** through every readable hold.

### 5. Off-grid decimal cut times (`4.37s`, `11.82s`)
- **What's wrong:** At 30 fps, `4.37s = 131.1 frames` and `11.82s = 354.6 frames`—neither lands on an integer frame. Outgoing end and incoming start can round differently across renderers and encoders, causing 1-frame empty/white flashes, duplicate frames, or half-blended seams.
- **Replace with:** Author all cuts and keyframes strictly as **integer frames** (`frame / 30`). Snap the examples cleanly to half-second beats:
  - `4.37s` (`131.1f`) → **`f135` (`4.50s`)** (or `f131` = `4.367s` if locked to a hard audio hit)
  - `11.82s` (`354.6f`) → **`f360` (`12.00s`)** (or `f355` = `11.833s` if locked to audio)

### 6. Demo choreography, blur posture, and delivery gaps *(Preventive fixes)*
- **Motion blur:** At **30 fps on ones**, keep shutter **off or minimal (`0°–90°`)** on invoice text, totals, and slow UI so numbers stay razor sharp; use **180° shutter** only on brisk transitional sweeps or camera pushes.
- **If showing UI interaction:** render/capture UI at **2× resolution** (e.g., 4K for 1080p) so zoomed crops stay sharp; enlarge cursor **1.5×–2×** on **curved eased paths**; add a **4–10f** pre-click hover dwell and **3–5f** press (`85–90%` scale) synced with the state change; compress typing to **2–4f/char** with zero typos; zoom smoothly with comfortable margin rather than cropping tightly.
- **Safety & muted-first:** No blank or white frame `0` (start immediately on an informative poster frame). Keep every core claim legible in on-screen text with audio muted (add captions/transcript if VO exists). For web auto-play past ~5s, include a **pause/stop control** and ship a **static `prefers-reduced-motion` fallback** still.

---

## Replacement 35s Shot Sheet & Transition Ledger (1,050 frames @ 30 fps)

Persistent full-bleed stage ground: `#F6F5F2` across frames `0–1049`. Frame ranges are half-open `[start, end)` so zero frames overlap into gaps or double-count.

| Beat & frames (`s`) | Focal action (1 per beat) | Timing & spacing | Clean still hold | Seam out & vector | Muted on-screen copy |
|---|---|---|---|---|---|
| **1. Hook** `[0–135)` (`0.00–4.50s`, **135f**) | Frame 0 opens on settled hero invoice card (non-blank poster). At `f12`, `"Due today"` tag slips onto card corner (`f12–f22`). | Light tag: **10f** ease-out; headline visible from `f0`. | **`f22–f127` = 105f (3.50s)** | `f127–f135` (8f) accelerates **`-y`** → **velocity-matched cut** at `f135` | *"Stop chasing shoot invoices."* |
| **2. Build** `[135–360)` (`4.50–12.00s`, **225f**) | Camera pushes gently to line items (`f176–f194`), 1.75× cursor adds package (`f194–f224`), 3 line items cascade (`f224–f244`), total snaps (`f247–f250`). | Lead-in **14f** (`-y`); dwell **27f** (0.90s); 6f hover + 4f press; cards **12f** ease-out staggered **4f**; total **3f** snap. | **`f250–f352` = 102f (3.40s)** | `f352–f360` (8f) accelerates **`+x`** → **velocity-matched cut** at `f360` | *"Itemize a wedding shoot in seconds."* |
| **3. Send** `[360–540)` (`12.00–18.00s`, **180f**) | Curved cursor glides to **Send** (`f401–f423`), hovers, clicks; `"Sent"` micro-pill snaps in (`f433–f436`). | Lead-in **14f** (`+x`); dwell **27f** (0.90s); 6f hover + 4f press; pill **3f** snap. | **`f436–f532` = 96f (3.20s)** | `f532–f540` (8f) `"Sent"` pill scales **`+scale`** → **match cut** at `f540` | *"Send once. Know when it's opened."* |
| **4. Client Pays** `[540–735)` (`18.00–24.50s`, **195f**) | Pill morphs into client pay sheet header; cursor presses **Pay $2,400** (`f584–f616`); check snaps + ring ripple (`f616–f621`). | Lead-in **16f**; dwell **28f** (0.93s); 6f hover + 4f press; check **3f** + ring settle. | **`f621–f735` = 114f (3.80s)** | **Intentional straight cut** at `f735` (no fade, locked ground) | *"Clients pay in one tap."* |
| **5. Payout** `[735–900)` (`24.50–30.00s`, **165f**) | Brief stillness (`f735–f756`), then paid summary row locks in (`f756–f770`) + `"Arrives next day"` tag slips in (`f773–f783`). | Pre-payoff stillness **21f** (0.70s); row **14f** tight anchor settle; tag **10f** staggered **3f**. | **`f783–f900` = 117f (3.90s)** | **Intentional straight cut** at `f900` (center anchor) | *"Paid straight to your bank."* |
| **6. Lockup** `[900–1050)` (`30.00–35.00s`, **150f**) | Alderpay mark + headline settle centered (`f900–f914`); URL/CTA glides in (`f917–f929`). | Mark **14f** ease-out; CTA **12f** staggered **3f**. | **`f929–f1050` = 121f (4.03s)** | End hold through `f1049` (no fade-out) | *"Alderpay · alderpay.com"* |

**Total:** `135 + 225 + 180 + 195 + 165 + 150 = 1,050 frames (35.00s)`.

---

## Export QA Gate (run on the rendered MP4/WebM, not preview)

1. **Pre-render:** Confirm integer frame cuts, persistent `#F6F5F2` layer across `0–1049`, and local/awaited font & SVG readiness before capturing `f0`.
2. **Post-export contact sheet:** Extract and inspect from the **final exported file**:
   - `f0` (poster legibility, fonts loaded, no blank/white flash)
   - Every seam trio (`cut - 1`, `cut`, `cut + 1`): `134/135/136`, `359/360/361`, `539/540/541`, `734/735/736`, `899/900/901` (zero white gaps, zero opacity dips, direction/anchor aligned)
   - Mid-motion frames (no clipped masks or smeared UI numbers) & mid-hold frames (contrast, safe margins, zero moving corner clutter)
   - Final resting frame `f1049` (fully opaque, crisp)
3. **Muted 1× playthrough:** Watch start to finish without sound and read every caption aloud inside its still hold.
