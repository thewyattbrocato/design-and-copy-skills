**Assumptions:** 30 fps on ones (600 integer frames: `0–599`, `20.00 s` exact), muted-first phone playback, clean operational B2B tone (zero playful bounce/whip pans), tool-agnostic specs. *(If file size allows and ultra-smooth cursor glide matters more than render weight, double every frame count for 60 fps / `1,200` frames; keep 30 fps if targeting compact social embeds.)*

---

### Frame-Aligned Shot Sheet (`30 fps`, `600 frames`)

One continuous stage with **no crossfades, no white/black gaps, and one focal action per sub-beat** (camera and pointer moves stay separated so phone viewers never track two targets at once).

| Beat | Time & Frames (dur.) | Zoom & Framing | Choreography (Timing & Spacing) | Clean Still Hold | Muted On-Screen Text |
|---|---|---|---|---|---|
| **1. Establish** | `0.00–1.20 s`<br>`f0–f35` (`36 f`) | **1.0×** full Kestrel view (non-blank poster frame) | Loaded, settled inventory screen. Cursor parked still in lower-right margin; zero idle wobble or pulsing. | **36 f** (`1.20 s`) orientation dwell | *(Optional top pill)* `Update stock in seconds` |
| **2. Search & Type `'BRK-408'`** | `1.20–5.60 s`<br>`f36–f167` (`132 f`) | **1.0× → 2.1×** SKU search bar (~15% margin) | `f36–59` (`24 f`): camera push (`cubic-bezier(0.42, 0, 0.18, 1)`).<br>`f60–65` (`6 f`): micro-settle.<br>`f66–85` (`20 f`): cursor Bezier arc to search bar (`cubic-bezier(0.22, 1, 0.36, 1)`).<br>`f86–91` (`6 f`): hover dwell.<br>`f92–95` (`4 f`): click press (`87%` scale; ring `f92–99`; focus border snaps `2 f`).<br>`f96–104` (`9 f`): pre-type breath, cursor shifts clear of text.<br>`f105–125` (`21 f`): synthetic type **`BRK-408`** at **`3 f/char`** (zero typos).<br>`f126–131` (`6 f`): filtered row snaps in (ease-out, zero bounce). | **36 f** (`1.20 s`)<br>`f132–167` | `1. Find SKU` |
| **3. Locate Row & Click `'Adjust Stock'`** | `5.60–9.60 s`<br>`f168–f287` (`120 f`) | **2.1× → 1.9×** `BRK-408` row (`14` + `'Adjust Stock'`) | `f168–187` (`20 f`): camera pan/ease to center SKU, qty `14`, and button (`cubic-bezier(0.42, 0, 0.18, 1)`).<br>`f188–215` (`28 f`): read row hold.<br>`f216–237` (`22 f`): cursor Bezier arc down-right to button (`cubic-bezier(0.22, 1, 0.36, 1)`).<br>`f238–244` (`7 f`): hover dwell.<br>`f245–248` (`4 f`): click press (`87%` scale; ring `f245–252`; active state `2 f`).<br>`f249–262` (`14 f`): modal/drawer enters (`cubic-bezier(0.16, 1, 0.3, 1)`, no bounce). | **28 f** (`0.93 s`) pre-click row<br>+ **25 f** (`0.83 s`)<br>`f263–287` modal | `2. Open Adjust Stock` |
| **4. Change Qty `14 → 22`** | `9.60–13.60 s`<br>`f288–f407` (`120 f`) | **1.9× → 2.2×** qty field + label + `'Save'` button | `f288–305` (`18 f`): camera push (`cubic-bezier(0.42, 0, 0.18, 1)`).<br>`f306–320` (`15 f`): anchor eye on `14`.<br>`f321–336` (`16 f`): cursor short Bezier arc to input.<br>`f337–342` (`6 f`): hover dwell.<br>`f343–346` (`4 f`): click focus (`87%` scale; ring `f343–350`).<br>`f347–361` (`15 f`): select-all highlight on `14` (optional `⌘A`/`Ctrl+A` badge).<br>`f362–370` (`9 f`): clean overtype **`22`** (`2` replaces `14` at `f362`, second `2` at `f366`). | **37 f** (`1.23 s`)<br>`f371–407` *(shows `22` / `+8` delta)* | `3. Set 14 → 22` |
| **5. Click `'Save'` & Reveal Result** | `13.60–17.00 s`<br>`f408–f509` (`102 f`) | **2.2× → 1.35×** updated `BRK-408` row + toast zone | `f408–425` (`18 f`): cursor Bezier arc to `'Save'`.<br>`f426–445` (`20 f`): **purposeful stillness** / hover dwell (`0.67 s` contrast before commit).<br>`f446–449` (`4 f`): click press (`87%` scale; ring `f446–453`).<br>`f450–455` (`6 f`): brief button check/saved snap (cut real server latency).<br>`f456–469` (`14 f`): modal exits (`cubic-bezier(0.32, 0, 0.67, 0)`).<br>`f470–495` (`26 f`): camera pulls back (`cubic-bezier(0.42, 0, 0.18, 1)`); cursor fades/parks off-row (`f470–480`).<br>`f496–509` (`14 f`): toast slides in (`10 f` ease-out + `4 f` settle); `22` chip holds subtle accent tint (single transition). | *(Hand-off straight into Beat 6)* | `4. Save update` |
| **6. Confirmation Hold** | `17.00–20.00 s`<br>`f510–f599` (`90 f`) | **1.35×** locked result view (`BRK-408 · 22` + toast) | Zero camera movement, zero idle drift, full opacity right through `f599`—no fade-to-black eating reading time. | **90 f** (`3.00 s`)<br>`f510–599` | *(App toast)* `Saved — BRK-408: 14 → 22` |

**Total check:** `36 + 132 + 120 + 120 + 102 + 90 = 600 f` (`20.00 s`).

---

### Core Choreography Specs

#### 1. Cursor
- **Scale & contrast:** Enlarge **1.75×** (1.5×–2× range) with a subtle dark/light halo + drop shadow so it tracks effortlessly on phones over Kestrel's neutral surfaces.
- **Paths:** Gentle quadratic/cubic Bezier arcs (**10–18% perpendicular bow** off the straight chord)—never linear point-to-point zips, never exaggerated loops.
- **Weight & curves:** Lighter than the camera—`16–22 f` travel (`0.53–0.73 s`), scaled by distance, using asymmetric ease-out (`cubic-bezier(0.22, 1, 0.36, 1)`) for confident landings with zero dead trailing creep.
- **Hover & click confirmation:** Dwell **`6–7 f` (`200–233 ms`)** so the native hover state registers before every routine click (`20 f / 0.67 s` before `'Save'`). Press for **`4 f` (`133 ms`)**: scale down to **87%** on frames 0–1, rebound to **100%** on frames 2–3, paired with a subtle expanding ring fading over **`8 f` (`267 ms`)** and a **`2 f` UI state snap** on the exact press frame.
- **Parking during reads:** Step off the active text area before typing begins and park/fade out during the `f470–480` pullback so the pointer never covers `BRK-408` or `22`.

#### 2. Camera Zoom & Source Headroom
- **Fix the blurry-on-phone root cause first:** A raw **1080p** capture zoomed to **2.1×–2.2×** will soften UI labels into mush on phones. **Re-capture at 2× HiDPI / 4K (`3840×2160`)** (or `1280×720` browser viewport at 2× Retina) so zoomed labels stay razor sharp. *(If you are locked to the existing 1080p file, cap zoom at ~`1.4×–1.5×` and composite crisp vector callouts over the SKU field and quantity readout.)*
- **Weight & curves:** Heavier than the cursor—`18–26 f` (`0.60–0.87 s`), symmetric damped ease-in-out (`cubic-bezier(0.42, 0, 0.18, 1)`), **zero overshoot or bounce**.
- **Framing & safe margins:** Leave **~12–18% breathing room** around every zoomed target—keep the SKU label, current qty `14`, and `'Adjust Stock'` visible together in Beat 3, and the qty field label + `'Save'` together in Beat 4. Keep active UI and step captions inside the mobile-safe central region (clear of player scrubbers and social-app side icons).
- **Motion blur posture:** **0° (off)** on all holds, typing, click frames, and small labels so UI type stays crisp. Optional **`90°` light blur** only during the brisk camera moves (`f36–59`, `f470–495`), never higher.

#### 3. Typing (`'BRK-408'` and `14 → 22`)
- **Drop the 6-second real-time capture and the typo.** Replace with clean synthetic or speed-ramped frames.
- **`'BRK-408'` (`f105–125`, `21 f` / `0.70 s`):** Uniform **`3 f/char`** (`100 ms/char`): `B` `f105`, `R` `f108`, `K` `f111`, `-` `f114`, `4` `f117`, `0` `f120`, `8` `f123` (held through `f125`).
- **`14 → 22` (`f347–370`, `24 f` / `0.80 s`):** Select-all highlight on `14` (`15 f`, optional `⌘A` / `Ctrl+A` shortcut chip) followed by overtype `2` (`f362`, held `4 f`) → `22` (`f366`, held `5 f`). Don't click a `+` stepper eight times—that wastes frames and adds repetitive jitter.

#### 4. Holds & Continuity
- **Budget:** Every key beat = *move/action + clean still hold*; camera travel never counts toward reading time.
  - Opening layout dwell: **`1.20 s`** (target `0.8–1.5 s`).
  - Post-search SKU hold: **`1.20 s`**.
  - Pre-click row read / modal open: **`0.93 s`** + **`0.83 s`**.
  - Post-type `'22'` verify hold: **`1.23 s`**.
  - Pre-Save purposeful stillness: **`0.67 s`** (target `0.4–1.0 s`).
  - Final confirmation hold: **`3.00 s`** (target `1.5–3.0 s`; replaces the current `0.3 s` abrupt cut).
- **Eye-trace handoffs:** Persistent locked Kestrel background across `f0–f599` (eliminates any 1-frame empty seam on modal close). Each transition pulls the eye directly along the last resting spot: search bar → filtered row below → `'Adjust Stock'` → centered modal input → `'Save'` below input → updated row + toast at `1.35×`.

---

### Safety, Silent Delivery & Render QA

- **Flash safety & controls:** Zero strobe cuts and no saturated red flashes (single subtle neutral/accent tint on the updated `22` row stays well below 3 flashes/sec). Provide a visible pause/stop control if auto-playing on the web (clip > 5 s).
- **Poster & reduced-motion fallback:** Frame `0` opens cleanly on loaded Kestrel UI (or export a dedicated poster from `f550` showing `BRK-408 · 22` + confirmation toast). Serve that settled still (`f550`) for `prefers-reduced-motion: reduce`.
- **Pre-render checks:** Confirm integer-frame timestamps summing to `600`, persistent full-bleed background behind modal/table layers (`f0–f599`), and local/decoded fonts ready before capturing `f0`.
- **Post-export MP4/WebM checks** *(inspect stills extracted from the rendered file, not live preview)*: `f0` (loaded fonts, no blank flash), `f92`/`f95` (search press + focus snap), `f105–f125` (`BRK-408` legibility), `f245`/`f250` (modal entry), `f362`/`f366`/`f371` (`14 → 2 → 22`), `f446`/`f456` (Save press + modal exit with zero gap), `f483` (mid-pullback sharpness), and `f510`/`f550`/`f599` (end hold legibility + mobile safe margins), plus one 1× muted watch-through verifying every caption reads comfortably during its still hold.

*(If you want this dialed in for a specific delivery format, share target aspect ratio—9:16 vs. 1:1 vs. 16:9—and whether you can re-capture Kestrel at 2×/4K or must work from the existing 1080p file.)*
