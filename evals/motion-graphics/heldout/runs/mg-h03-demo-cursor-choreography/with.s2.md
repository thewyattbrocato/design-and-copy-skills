Assumptions: **30 fps on ones** (**600 integer frames**, `f0–f599`; double frame counts for 60 fps), muted-first mobile playback, restrained B2B/warehouse tone (no bounce or overshoot), tool-agnostic specs. **Prerequisite:** re-capture or vector-render Kestrel at **2× / 4K (3840×2160)** for a 1080p export—do not zoom directly into the raw 1080p recording, or zoomed labels will turn soft.

---

### Frame-locked shot sheet (`30 fps`, `600 f` = `20.00 s`)

Every interval is half-open `[start, end)` on integer frames. Seconds are `frame / 30` rounded to 2 decimals.

| Beat & frames (`time`) | Focal action | Timing & spacing | Clean still hold | Seam out | Muted-first caption (high-contrast plate) |
|---|---|---|---|---|---|
| **1. Orientation**<br>`f0–f45` (`0.00–1.50 s`, `45 f`) | Full Kestrel dashboard at `1.0×` (Frame 0 fully rendered, poster-grade; no fade from black). | Static opening; cursor parked off the focal path. | **45 f** (`1.50 s`) | Continuous push into search bar | `Update stock in seconds` |
| **2. Search focus**<br>`f45–f111` (`1.50–3.70 s`, `66 f`) | `f45–f69`: Camera push `1.0× → 1.70×` to search bar.<br>`f69–f87`: Cursor arc to bar.<br>`f87–f96`: Hover dwell.<br>`f96–f100`: Click press + focus ring.<br>`f100–f111`: Focus settle. | Camera: **24 f**, smooth ease-out.<br>Cursor: **18 f**, gentle Bezier arc, ease-out.<br>Click: **4 f** micro-signal (`100% → 88% → 100%` + ripple). | **9 f** hover + **11 f** focus settle (`0.67 s` combined pre-type calm) | Locked camera; caret ready | `1. Search SKU` |
| **3. Type `'BRK-408'`**<br>`f111–f195` (`3.70–6.50 s`, `84 f`) | `f111–f132`: Type `'BRK-408'` (7 chars, no typo).<br>`f132–f147`: Table filters to single row `BRK-408` (qty `14`).<br>`f147–f195`: Result read hold. | Typing: **21 f** (`0.70 s`, **3 f/char**).<br>Filter collapse: **15 f**, light ease-out. | **48 f** (`1.60 s`) on `BRK-408` \| `14` | Continuous pan right along same row | `1. Search SKU` *(clears to let row breathe or swaps to `BRK-408: 14 on hand`)* |
| **4. Open Adjust Stock**<br>`f195–f309` (`6.50–10.30 s`, `114 f`) | `f195–f219`: Camera pan to frame `14` + `'Adjust Stock'` (`1.70× → 1.75×`).<br>`f219–f243`: Cursor arc to button.<br>`f243–f252`: Hover dwell.<br>`f252–f256`: Click press.<br>`f256–f273`: Modal opens.<br>`f273–f309`: Modal orientation hold. | Camera: **24 f**, calm ease-in-out.<br>Cursor: **24 f** curved arc (wider travel = longer timing).<br>Click: **4 f** (`88%` + ripple).<br>Modal: **17 f** ease-out, zero bounce; backdrop dims smoothly (no black flash). | **36 f** (`1.20 s`) on modal showing `BRK-408` & `14` | Locked camera push into modal controls | `2. Open Adjust Stock` |
| **5. Change `14 → 22`**<br>`f309–f438` (`10.30–14.60 s`, `129 f`) | `f309–f327`: Camera push `1.75× → 1.95×` framing SKU header, qty field, and `'Save'`.<br>`f327–f345`: Cursor arc to qty input.<br>`f345–f353`: Hover dwell.<br>`f353–f357`: Click (focus + highlight `'14'`).<br>`f357–f381`: Hold `'14'` selected.<br>`f381–f389`: Type `'22'`.<br>`f389–f438`: Updated value hold. | Camera: **18 f**, ease-out.<br>Cursor: **18 f**, curved arc.<br>Click: **4 f**.<br>Typing: **8 f** (`0.27 s`, **4 f/char**). | **24 f** (`0.80 s`) before-state (`14`) + **49 f** (`1.63 s`) after-state (`22`) | Cursor travels down/right to `'Save'` | `3. Update qty: 14 → 22` |
| **6. Save & confirm**<br>`f438–f516` (`14.60–17.20 s`, `78 f`) | `f438–f459`: Cursor arc to `'Save'`.<br>`f459–f468`: Hover dwell.<br>`f468–f472`: Click press.<br>`f472–f480`: Button confirms (`Saved` check, no flash/spinner).<br>`f480–f504`: Modal closes (`f480–f494`) as camera releases `1.95× → 1.45×` keeping `BRK-408` centered.<br>`f504–f516`: Confirmation toast enters. | Cursor: **21 f**, curved arc.<br>Click: **4 f** (`86%` + ripple).<br>State swap: **8 f** micro-signal.<br>Modal/camera release: **14 f** / **24 f** matched ease-out.<br>Toast: **12 f** light ease-out. | **9 f** hover dwell (`0.30 s`) before click | Settles directly into end hold (zero exit wipe) | `4. Save` |
| **7. End hold**<br>`f516–f600` (`17.20–20.00 s`, `84 f`) | Final state: updated row `BRK-408` \| **`22`** + confirmation toast fully opaque, cursor resting clear of text/badges. | Completely still (zero idle drift, zero fade-out). | **84 f** (`2.80 s`) — **9.3×** longer than the old `0.3 s` (`9 f`) cutoff | Clean hard end / loop restart | `Saved: BRK-408 is now 22` |

**Total:** `45 + 66 + 84 + 114 + 129 + 78 + 84 = 600 frames` (`20.00 s`).

---

### Sub-system choreography rules

#### Cursor (fixes straight-line zipping & instant clicks)
- **Scale & visibility:** Enlarge pointer to **1.75×** (1.5×–2.0× range) with a subtle contrast shadow/halo so it tracks cleanly on small phone screens.
- **Paths & weight:** Replace straight linear jumps with gentle **curved Bezier arcs**. Scale duration to distance (`18 f` short move, `21 f` medium, `24 f` cross-row) using **asymmetric ease-out** (quick start, confident landing, no drifting 15-frame creep tail).
- **Pre-click hover & press:** Dwell **8–9 f (267–300 ms)** on every target so Kestrel's hover state renders before clicking. Animate tactile press over **4 f (133 ms)**—compress cursor scale to **86–88%** with a subtle expanding ring (`1–4 f` snap start, quick clean fade)—synced to the exact frame the UI state switches (focus ring, modal trigger, save confirmation).
- **Resting posture:** Move cursor out of the way of `BRK-408`, `14`/`22`, and the toast during reading holds; zero idle wobble.

#### Camera zoom (fixes unreadable phone labels)
- **Zoom progression:** `1.0×` (orientation) → **`1.70×`** (search bar) → **`1.75×`** (row + `Adjust Stock`) → **`1.95×`** (modal qty + `Save`) → **`1.45×`** (updated row + toast). **Do not pull back to `1.0×` at the end**—on phones, `1.45×` keeps the updated `22` count and confirmation banner legible.
- **Margins & framing:** Leave generous visual breathing room around active controls (never crop inputs flush to the edge). Keep key UI inside center safe margins if delivering `4:5` or `9:16` so feed UI overlays do not cover the toast or row.
- **One focal action at a time:** Sequence camera moves *before* cursor arcs in Beats 2, 4, and 5—never pan, move the cursor, and pop a notification in opposite corners simultaneously. The single intentional overlap is Beat 6 (`f480–f504`), where modal dismissal and camera release share one outward vector, and the toast waits until the camera lands (`f504`).
- **Motion blur posture:** Keep shutter angle **off or minimal (`0°–90°`)** on slow UI zooms and text so fine inventory labels stay sharp. Use up to `180°` only if you speed up a long pan where stepping appears.

#### Typing (fixes the 6-second typo take)
- **Cut raw typing entirely:** Replace the 6-second raw clip + typo with crisp synthetic or speed-ramped typing (`2–4 f/char` range at 30 fps):
  - **`'BRK-408'`** (7 chars): **3 f/char** = **21 f (`0.70 s`)**, uniform rhythm (**~8.6× faster** than raw).
  - **`'22'`** (2 chars): **4 f/char** = **8 f (`0.27 s`)**, replacing highlighted **`'14'`** cleanly (slightly slower per char so the two-digit swap reads on mobile).
- **Caret & shortcuts:** Hold the caret solid while typing; resume gentle blink only during idle holds. If the real workflow uses `Ctrl+A` / `⌘A` to select `'14'`, flash a small shortcut badge briefly for ~12 f without covering the number.

#### Holds (fixes rushed states & the `0.3 s` end cutoff)
- **Total pure still hold time:** **262 f (`8.73 s`)** across the 20-second clip—never count entrance animations, camera moves, or exit wipes toward reading time:
  - Orientation overview: **`45 f` (`1.50 s`)**
  - Filtered SKU row (`BRK-408` | `14`): **`48 f` (`1.60 s`)**
  - Modal orientation (`14` shown): **`36 f` (`1.20 s`)**
  - Before-state (`14` highlighted): **`24 f` (`0.80 s`)**
  - After-state (`22` entered): **`49 f` (`1.63 s`)**
  - Final confirmation + updated row (`22`): **`84 f` (`2.80 s`)**
- **Check aloud:** Read each muted-first caption aloud once at natural speed during its hold; if you run out of frames, trim words before cutting hold time.

#### Distinct weight classes (avoid one shared preset)
- **Micro signals** (clicks, button state swap): `4–8 f`, near-instant snap.
- **Light UI elements** (row collapse, toast): `12–15 f`, brisk ease-out.
- **Pointer arcs** (cursor travel): `18–24 f`, distance-scaled curved ease-out.
- **Medium containers & camera moves** (modal, zooms): `17–24 f`, confident ease-out / ease-in-out with zero bounce.

---

### Continuity, safety & export QA

- **Continuity / ground:** Keep one solid, persistent Kestrel stage ground across `f0–f599` (no fade-to-white/black gaps). Eye-trace flows cleanly left-to-right then center-down: search bar → `BRK-408` row → `'Adjust Stock'` → qty input → `'Save'` → updated row `22` + toast.
- **Safety & muted-first:** Stay strictly below 3 flashes/sec (avoid saturated red alert flashes). Provide a visible pause/stop control if auto-looped past ~5 s. Pair the web embed with a static `prefers-reduced-motion` fallback showing the end confirmation state and a non-blank poster frame (either `f0` clean overview or `f599` saved confirmation).
- **Post-export QA (inspect the rendered MP4, not live preview):** Extract frame-exact stills or a contact sheet from the exported file at `f0` (poster/fonts loaded), `f120` (mid-typing sharpness), `f273` (modal open contrast & margins), `f389` (qty `22` legibility), `f479–f481` and `f503–f505` (seam boundaries—zero 1-frame gaps or flashes), and `f599` (fully opaque final state). Watch once muted at `1×` on an actual phone.

---

If you want this translated into tool-specific keyframes (After Effects, Screen Studio, Remotion, etc.), let me know your **target aspect ratio** (`16:9`, `4:5`, or `9:16`), whether you prefer **60 fps** (double all frame counts above for extra-smooth cursor arcs), and whether voiceover/audio will accompany it.
