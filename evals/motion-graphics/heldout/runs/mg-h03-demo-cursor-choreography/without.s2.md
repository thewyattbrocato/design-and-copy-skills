Here is a frame-accurate **20.00-second choreography plan** tailored for phone viewing (targeting **60 fps / 1,200 frames** so cursor arcs and camera zooms stay silky). Your five mechanical interactions are grouped into four clean user steps: **(1)** search `BRK-408`, **(2)** open `Adjust Stock`, **(3)** update quantity `14 → 22`, and **(4)** save and confirm.

---

### Raw Recording Fixes at a Glance

| Problem in Raw 1080p Clip | Choreography Fix |
|---|---|
| Cursor zips in straight lines & clicks instantly | Curved Bézier arcs (`0.60–0.85 s`), enlarged pointer (`1.5–2×`), `0.25 s` hover anticipation, and a `0.25 s` press/ripple/release click. |
| Labels unreadable on phones | Replace full-screen `1.00×` framing after the opener with **`1.85×–2.05×` active-zone crops** (`1.45×` payoff) centered on the active control and its label. |
| Typing takes 6 real-time seconds with a typo | Re-record/simulate clean input: **`0.70 s` for `BRK-408`** (humanized cadence, zero typo) and **`~0.12 s` select-all replacement** for `14 → 22`. |
| Ends `0.3 s` after confirmation appears | **`3.90 s` total confirmation visibility** (`0.90 s` calm pull-back + **`3.00 s` dead-still hold** on both the toast and the updated `22` row). |

> **Resolution warning:** If you zoom a **1080p raster recording** past `1.7×–2.0×`, text edges start to soften. If you can re-capture, record at **2× HiDPI / 4K (3840×2160)** or render the UI vector/DOM natively so `2.05×` stays razor sharp on phones. If locked to the existing 1080p file, cap peaks at `1.85×` and crop empty sidebars instead of pushing scale higher.

---

### Master 20.00-Second Timeline

All segments sum cleanly to **20.00 s** (zero gaps, zero unintended overlaps).

| Beat | Time (s) | Dur. | Camera Scale & Target | Cursor & Click Choreography | Typing / UI & Hold |
|---|---|---|---|---|---|
| **0. Establish** | `0.00–1.50` | `1.50 s` | `1.00×` locked (strip outer browser chrome) | Rests quietly in neutral lower-center whitespace; zero jitter. | **Opening hold (`1.50 s`).** Orients viewer to Kestrel's inventory table, search bar, and stock column. |
| **1. Focus Search** *(Step 1a)* | `1.50–3.40` | `1.90 s` | `1.00× → 1.85×` (`1.50–2.40`) targeting top toolbar + SKU search bar; then locked | Arcs up-left (`1.60–2.45`, starts `100 ms` after zoom so camera leads). Hover (`2.45–2.70`). Click (`2.70–2.95`). Nudges `45 px` down-right off text line (`2.95–3.40`). | Focus ring + blinking caret appear. **Pre-type hold (`0.45 s`)** so viewer confirms the field is active. |
| **2. Type `BRK-408` & Read Row** *(Step 1b)* | `3.40–6.70` | `3.30 s` | Locked at `1.85×` during typing; gentle reframe `1.85× → 1.95×` (`4.55–5.35`) to include SKU row, qty `14`, and `Adjust Stock` | Parked quietly beside the input (40% opacity or clear of text) through the hold. | **Type `BRK-408` (`3.40–4.10`, `0.70 s`).** Filter collapses table to `BRK-408` (`4.10–4.55`, `0.45 s`). **Comprehension hold (`5.35–6.70`, `1.35 s` dead-still).** |
| **3. Click `Adjust Stock`** *(Step 2)* | `6.70–10.00` | `3.30 s` | Locked at `1.95×` through click; gently pans/zooms `1.95× → 2.05×` (`8.10–8.95`) centered on the dialog | Arcs down-right to `Adjust Stock` (`6.70–7.40`, `0.70 s`). Hover (`7.40–7.65`). Click (`7.65–7.90`). | Modal/drawer slides in (`7.90–8.40`, `0.50 s`) showing current `14`, input, and `Save`. **Orientation hold (`8.95–10.00`, `1.05 s` dead-still).** |
| **4. Change Qty `14 → 22`** *(Step 3)* | `10.00–13.80` | `3.80 s` | Locked at `2.05×` (current `14`, input field, delta preview, and `Save` all visible) | Arcs to quantity input (`10.00–10.60`, `0.60 s`). Hover (`10.60–10.85`). Click/select-all (`10.85–11.20`). Shifts clear below-right of input (`11.20–11.75`). | `14` visibly highlights in blue (`11.20–11.75`, **`0.55 s` hold**). **Replace with `22` (`11.75–11.90`, `0.15 s`).** Preview delta settles (`+8`, `11.90–12.60`). **Verification hold (`12.60–13.80`, `1.20 s` dead-still).** |
| **5. Click `Save`** *(Step 4a)* | `13.80–16.10` | `2.30 s` | Locked at `2.05×` | Arcs to `Save` (`13.80–14.45`, `0.65 s`). Hover (`14.45–14.70`). Click (`14.70–14.95`). | Button spinner/saving state (`14.95–15.55`, `0.60 s`). Modal closes & table row flips `14 → 22` (`15.55–16.10`, `0.55 s`). |
| **6. Confirmation & Hold** *(Step 4b)* | `16.10–20.00` | `3.90 s` | Calm pull-back `2.05× → 1.45×` (`16.10–17.00`, `0.90 s`); **locked at `1.45×`** (`17.00–20.00`) | Parked/faded (`0–30%` opacity) in empty margin — never sitting over `22` or the toast. | Toast slides in (`16.10–16.45`: `"Stock updated · BRK-408: 14 → 22"`) + subtle green pulse on `22` cell. **Final dead-still hold (`17.00–20.00`, `3.00 s`).** |

*(Optional for auto-looping social feeds: add a gentle `0.30 s` crossfade to frame 0 at `19.70–20.00` while keeping the toast legible through `19.70`.)*

---

### 1. Cursor Choreography Rules

* **Pointer size & contrast:** Scale the cursor to **`1.5×–2.0×` desktop size** (`~28–36 px` on a 1080p base) using a dark fill, crisp `2 px` white border, and a soft drop shadow so it stays visible at phone scale without swallowing button labels. Anchor transforms on the tip hotspot.
* **Curved paths (no linear zips):** Use **quadratic or cubic Bézier paths** with a subtle perpendicular bow (`8%–16%` of travel distance). Alternate curve direction subtly so moves feel wrist-driven rather than robotic.
* **Travel timing & easing:** Long moves take **`650–850 ms`**; short moves inside the modal take **`550–650 ms`**. Use a confident launch with a long, critically damped settle — e.g., **`cubic-bezier(0.25, 0.90, 0.30, 1.00)`** — with **zero wobble/overshoot** (more trustworthy for B2B ops software).
* **Hover anticipation:** Always rest on the target for **`250 ms`** before pressing down so the button's hover fill/border registers on camera.
* **Click anatomy (`250 ms` total):**
  * **Press (`70 ms`):** Scale cursor `1.00× → 0.84×`; trigger button active/pressed visual state.
  * **Ripple (`300–350 ms`, non-blocking):** Expanding ring (`0 → 44 px`, restrained brand accent at `35% → 0%` opacity) radiating from the tip.
  * **Release (`100 ms`):** Scale cursor back `0.84× → 1.00×` while UI state transitions begin.
* **Smart parking:** Never leave the cursor blocking typed characters, the caret, the `22` cell, or the confirmation toast. Nudge `40–60 px` clear (or softly fade to `30%` opacity) during typing and holds.

---

### 2. Camera Zoom & Framing Rules

* **Never chase the cursor:** Pan/zoom only **four times** across the clip (Beats 1, 2, 3, and 6). Keep the camera locked during every hover, click, and typing burst.
* **Camera leads slightly:** On Beat 1, start the zoom **`100 ms` before** the cursor starts moving so the viewer's eye lands on the destination smoothly instead of chasing motion blur.
* **Zoom easing:** **`cubic-bezier(0.22, 1.00, 0.36, 1.00)`** over **`0.80–0.90 s`** for every reframe — smooth deceleration, zero bounce.
* **Phone legibility targets:**
  * Aim for active inputs, SKU labels, and stock numbers to span **`40%–65%` of viewport width** during focused beats (`1.85×–2.05×`).
  * On Beat 6, pull back to **`1.45×`** (not all the way to `1.00×`) so both the toast and the updated `BRK-408 · 22` row stay genuinely readable on a `~390 pt` phone screen.
* **Aspect ratio & safe zones:** Clamp camera edges to the app canvas so no blank gutters appear. If shipping to **9:16 or 4:5 feeds**, keep the active card centered inside the middle `65%` height band — clear of bottom captions/controls and right-side icon rails.

---

### 3. Typing Choreography (`'BRK-408'` and `'14' → '22'`)

Eliminate the typo entirely. Use **humanized micro-timing** (`~95–170 ms` between keys) rather than flat robotic spacing:

| Character | Timestamp | Delta from Previous | Note |
|---|---|---|---|
| *(Caret blinks)* | `2.95–3.40 s` | — | Pre-typing focus hold (`0.45 s`). |
| `B` | `3.40 s` | `0 ms` | Starts cleanly after focus settles. |
| `R` | `3.50 s` | `+100 ms` | Steady letter cadence. |
| `K` | `3.60 s` | `+100 ms` | Steady letter cadence. |
| `-` | `3.77 s` | `+170 ms` | Natural micro-pause before punctuation. |
| `4` | `3.90 s` | `+130 ms` | Slight shift to numeric row. |
| `0` | `4.00 s` | `+100 ms` | Quick finish. |
| `8` | `4.10 s` | `+100 ms` | **Total typing span: `0.70 s`** (~8.5× faster than raw `6 s`). |

* **Quantity change (`14 → 22`):** Avoid slow backspacing and avoid clicking a `+` stepper eight times. Select the full value `14` on click/focus, **hold the blue selection highlight for `0.55 s`** (`11.20–11.75`) so the viewer sees what is being overwritten, then type `2` (`11.75 s`) and `2` (`11.87 s`, `+120 ms`). Keep the caret solid while typing and blinking only while idle.
* **Show the delta:** If Kestrel's modal supports a helper label (e.g., `Current: 14 · Change: +8`), let it update during `11.90–12.60 s` — it dramatically speeds up comprehension on mobile.

---

### 4. Hold Summary & Phone Verification

* **Opening establish:** `1.50 s` (`0.00–1.50`)
* **Pre-click hover beats:** `0.25 s` before every click (`4× = 1.00 s`)
* **Post-filter SKU verification (`BRK-408`, stock `14`):** `1.35 s` dead-still
* **Modal orientation:** `1.05 s` dead-still
* **Highlight `14` before overwrite:** `0.55 s` dead-still
* **Post-entry `22` verification:** `1.20 s` dead-still (`1.90 s` total since typing finished)
* **Final confirmation payoff:** `3.90 s` toast visible (**`3.00 s` dead-still** after pull-back)

**Final export checks:**
1. Export at **60 fps** (H.264/MP4, crisp bitrate) and avoid relying on sound — phones autoplay muted.
2. Disable motion blur on holds and text; apply only faint directional blur (`~180°` shutter max) during fast cursor arcs if desired.
3. **Arm's-length phone test:** Play the exported clip on an actual phone (un-fullscreened inside a feed preview width) and confirm you can read `BRK-408`, `Adjust Stock`, `14`, `22`, `Save`, and the confirmation toast on the first watch without squinting or scrubbing back.
