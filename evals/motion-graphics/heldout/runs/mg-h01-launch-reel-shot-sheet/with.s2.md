# Bramble — 24 s Launch Promo Shot Sheet (30 fps Code Render)

**Assumptions:** 30 fps on ones · `720` frames (`f0–f719` inclusive; half-open `[start, end)` beat ranges = `24.00 s` exact) · muted-first delivery · clean, restrained hardware-brand tone · one core timeline adapted to `16:9` hero (`1920×1080`), `4:5` feed (`1080×1350`), and `9:16` vertical (`1080×1920`). Flag before build only if aspect ratios, temperature unit (`°F`/`°C`), CTA URL, or brand temperament change.

---

## 1. Master Beat-by-Beat Shot Sheet

Every beat follows **`entrance + clean still hold + exit`**. Entrance wipes and exit lead-outs never count toward reading time. `1 f = 33.33 ms`.

| Beat & Time / Frames | Duration | Focal Action (1 primary per beat) | Timing & Spacing (curve / weight) | Clean Still Hold | Seam Out | On-Screen Text (muted read) |
|---|---|---|---|---|---|---|
| **1. Frost Hook**<br>`0.00–3.50 s`<br>`[f0, f105)` | `105 f` | Frame 0 opens complete on a dusk greenhouse glass pane; ambient readout drops `41°F → 34°F` and frost dot snaps on | Instrument sweep: `24 f` (`800 ms`), `cubic-bezier(0.32, 0, 0.2, 1)` · Micro frost dot: `3 f` (`100 ms`) snap | `f27–f97`<br>**`70 f` (`2.33 s`)** | `f97–f105` (`8 f`) lead-out push-in (`+scale`, `cubic-bezier(0.55, 0, 1, 1)`); cut mid-curve at `f105` | Eyebrow: `HOME GREENHOUSES`<br>Title: `Frost hits before you wake.`<br>Badge: `41°F → 34°F` |
| **2. Kit Reveal**<br>`3.50–7.20 s`<br>`[f105, f216)` | `111 f` | Bramble sensor + compact hub arrive as one grounded hardware kit; status LED wakes steady green | Heavy hardware: `14 f` (`467 ms`), steep ease-in/gravity stop `cubic-bezier(0.35, 0, 0.2, 1)`, `3 f` tight settle (`0%` bounce) · LED micro: `3 f` snap · Title medium: `12 f` ease-out | `f136–f208`<br>**`72 f` (`2.40 s`)** | `f208–f216` (`8 f`) bezel expands & drifts `-y` (`cubic-bezier(0.55, 0, 1, 1)`) into match cut | Title: `Meet Bramble.`<br>Sub: `Wireless sensors for home greenhouses.`<br>Tag: `No wires` |
| **3. Live Telemetry**<br>`7.20–11.40 s`<br>`[f216, f342)` | `126 f` | Sensor bezel morphs into the app card; Temperature curve draws first, then Humidity curve (sequential) | Match-cut card medium: `14 f` (`467 ms`), `cubic-bezier(0.16, 1, 0.3, 1)` · Each sparkline light: `16 f` (`533 ms`), `cubic-bezier(0.22, 1, 0.36, 1)` · Numerals: `4 f` snap | `f266–f342`<br>**`76 f` (`2.53 s`)** | No exit wipe; intentional straight cut at `f342` inside locked phone bezel (`day → night`) | Title: `Temp and humidity, at a glance.`<br>Card: `Greenhouse · Live` / `64°F` / `68%` |
| **4. Frost Alert Demo**<br>`11.40–16.80 s`<br>`[f342, f504)` | `162 f` | Calm night dwell → temp crosses `35°F` rail → amber alert banner drops → camera zooms → tap opens alert detail | Dwell: `24 f` still · Drop: `18 f` · Amber signal: `3 f` snap · Banner: `14 f` (`2%` damped settle) · Zoom: `18 f` (blur `0°`) · Arc reticle: `10 f` + `6 f` dwell + `4 f` press | `f342–f366` dwell (`24 f` / `0.80 s`)<br>`f436–f496` result<br>**`60 f` (`2.00 s`)** | `f496–f504` (`8 f`) card accelerates `-x` (`cubic-bezier(0.55, 0, 1, 1)`); cut mid-curve at `f504` | Title: `Frost alerts on your phone.`<br>Phone: `04:12 AM` / `37°F → 34°F` / `Frost Alert · 34°F` / `Greenhouse below 35°F` / `View reading` |
| **5. Kit + Phone Summary**<br>`16.80–20.20 s`<br>`[f504, f606)` | `102 f` | Phone slides into left slot; sensor + hub pair arrives right along same `-x` vector; 3 feature pills cascade | Rig `-x` settle: `14 f` (`467 ms`), `cubic-bezier(0.16, 1, 0.3, 1)` (`2 f` shadow settle) · Title: `12 f` · Pills light: `6 f` each, `3 f` stagger | `f530–f606`<br>**`76 f` (`2.53 s`)** | No exit wipe; intentional straight cut at `f606` on persistent `#121F1A` ground | Title: `Know before the freeze.`<br>Pills: `Temp` · `Humidity` · `Frost alerts` |
| **6. End Card / CTA**<br>`20.20–24.00 s`<br>`[f606, f720)` | `114 f` | Bramble wordmark + sensor glyph resolve cleanly with descriptor and CTA pill; zero fade-out | Lockup medium: `14 f` (`467 ms`), `cubic-bezier(0.16, 1, 0.3, 1)` · Descriptor light: `12 f` (`+8 f` offset) · CTA light: `10 f` (`+8 f` offset) | `f632–f720`<br>**`88 f` (`2.93 s`)**<br>(`f632–f719` incl.) | Hard loop seam `f719 → f0` on persistent `#121F1A` stage (no fade/black flash) | `Bramble`<br>`Wireless climate sensor kit for home greenhouses.`<br>CTA: `Learn more` · `[bramble-url]` |

**Frame sum:** `105 + 111 + 126 + 162 + 102 + 114 = 720 f` (`24.00 s`). Every hold passes a natural muted read-aloud check without clipping.

---

## 2. Sub-Cue Keyframe Spec (Implementation-Ready)

### Beat 1 — Frost Hook `[f0, f105)`
- **`f0` (opening frame, 100% opaque — never black/white/mid-fade):** Full-bleed `#121F1A` ground, subtle frosted greenhouse mullion silhouette, `HOME GREENHOUSES`, `Frost hits before you wake.`, and temperature badge `41°F` all fully legible for autoplay thumbnails.
- **`f0–f24` (`24 f`):** Readout/gauge sweeps `41°F → 34°F` (`tabular-nums`, integer ticks, `cubic-bezier(0.32, 0, 0.2, 1)`). Subtle cold glass rim gradient intensifies `opacity: 0.20 → 0.55` across the pane edge (not full-screen).
- **`f24–f27` (`3 f`):** Small frost indicator dot beside `34°F` snaps `#9CA8A1 → #7DD3FC` (`2 f` rise, `1 f` settle; holds static).
- **`f27–f97` (`70 f`):** Dead-still hold. Zero idle float, snow wobble, or pulsing.
- **`f97–f105` (`8 f`):** Whole Beat 1 foreground scales `1.00 → 1.08` (`cubic-bezier(0.55, 0, 1, 1)`), hitting peak inward velocity on `f105`.

### Beat 2 — Kit Reveal `[f105, f216)`
- **`f105–f119` (`14 f`):** Sensor + Hub rig enters continuing Beat 1's `+scale` direction: `scale: 0.94 → 1.00`, `translateY: -24 px → 0 px` onto a dark matte bench rail (`cubic-bezier(0.35, 0, 0.2, 1)`). Tight `3 f` damped settle `f116–f119` (`1 px` compress, `0%` bounce); contact shadow tightens `scaleX: 0.86 → 1.00`.
- **`f119–f122` (`3 f`):** Sensor status LED snaps `#2A3B34 → #34D399` (`2 f` rise, `1 f` glow settle, then solid steady — no blinking).
- **`f122–f134` (`12 f`):** `Meet Bramble.` + `Wireless sensors for home greenhouses.` rise `translateY: +16 px → 0 px`, `opacity: 0 → 1` (`cubic-bezier(0.16, 1, 0.3, 1)`).
- **`f126–f136` (`10 f`, `+4 f` overlap):** `No wires` pill enters `translateY: +10 px → 0 px`, `opacity: 0 → 1` (`cubic-bezier(0.22, 1, 0.36, 1)`).
- **`f136–f208` (`72 f`):** Dead-still hold.
- **`f208–f216` (`8 f`):** Rounded sensor housing bezel (carrier shape) expands & shifts up (`scale: 1.00 → 1.14`, `translateY: 0 → -24 px`, `cubic-bezier(0.55, 0, 1, 1)`). Surrounding text exits via `opacity: 1 → 0` over `f208–f214` (leaving `#121F1A` solid underneath — never exposing blank canvas).

### Beat 3 — Live Telemetry `[f216, f342)`
- **`f216–f230` (`14 f`):** Geometric match cut — rounded sensor face locks straight into the `#F4F5EE` day-mode phone/app card shell, continuing Beat 2's upward-inward vector (`scale: 0.88 → 1.00`, `translateY: +20 px → 0 px`, `cubic-bezier(0.16, 1, 0.3, 1)`). Header reads `Greenhouse · Live`.
- **`f220–f232` (`12 f`, `+4 f` overlap):** Title `Temp and humidity, at a glance.` rises `translateY: +12 px → 0 px` outside/above card frame (`cubic-bezier(0.16, 1, 0.3, 1)`).
- **`f232–f248` (`16 f`):** Temperature sparkline draws left→right (`stroke-dashoffset` / `pathLength: 0 → 1`, `cubic-bezier(0.22, 1, 0.36, 1)`). Numeral `64°F` (`tabular-nums`) snaps settled at `f244–f248` (`4 f`).
- **`f250–f266` (`16 f`, sequential — never parallel with temp):** Humidity sparkline draws left→right; numeral `68%` snaps settled at `f262–f266` (`4 f`).
- **`f266–f342` (`76 f`):** Dead-still hold. Zero animated cursors or background grain shimmer.

### Beat 4 — Frost Alert Phone Demo `[f342, f504)`
- **`f342` (hard cut, `0 f` gap):** Inside the **exact same locked phone bezel coordinates**, day card (`#F4F5EE`) switches to night card (`#192722`). Clock `04:12 AM`, temp `37°F`, calm dashed horizontal rail labeled `35°F Frost threshold`.
- **`f342–f366` (`24 f` / `0.80 s`):** Mandatory **orientation dwell & purposeful stillness** before the trigger. Nothing moves.
- **`f366–f384` (`18 f`):** Temp readout steps `37°F → 34°F` crossing the `35°F` rail (`cubic-bezier(0.32, 0, 0.2, 1)`).
- **`f384–f387` (`3 f`):** Threshold rail + indicator dot flip to warm amber `#F59E0B` (single state change — **no** pulsing, **no** red strobe).
- **`f386–f400` (`14 f`):** Push notification banner glides down inside top bezel (`translateY: -32 px → 0 px`, `cubic-bezier(0.16, 1, 0.3, 1)`, subtle `2%` damped settle `f397–f400`): **`Frost Alert · 34°F`** / `Greenhouse below 35°F` / button `View reading`. Outer stage title `Frost alerts on your phone.` settles `f386–f398` (`12 f`).
- **`f386–f404` (`18 f`):** Smooth contextual camera push-in (`scale: 1.00 → 1.18`, anchored toward top-center banner + `35°F` rail, preserving `≥12%` breathing margin around active UI, `cubic-bezier(0.22, 1, 0.36, 1)`, **motion blur OFF**).
- **`f404–f406` (`2 f`):** Micro-pause before touch reticle enters.
- **`f406–f416` (`10 f`):** Enlarged **`1.75×` touch-tap reticle** (translucent circle, `2 px` crisp ring + subtle shadow) enters from lower-right along a **quadratic Bézier arc** (control point offset `~40 px` below straight chord — never linear!) with ease-out deceleration (`cubic-bezier(0.25, 0.8, 0.25, 1)`).
- **`f416–f422` (`6 f` / `200 ms`):** Pre-tap hover/dwell directly over `View reading`; button darkens subtly (`10%`) on hover state.
- **`f422–f426` (`4 f`):** Tactile press — reticle scales `1.00 → 0.88 → 1.00` and banner compresses `1.00 → 0.96 → 1.00`. Single expanding ripple ring runs `f422–f432` (`10 f`, `scale: 0.6 → 2.2`, `opacity: 0.45 → 0`).
- **`f426–f436` (`10 f`):** Alert detail sheet opens (`translateY: +18 px → 0 px`, `cubic-bezier(0.16, 1, 0.3, 1)`) showing **`34°F · Frost risk · 04:12 AM`** + threshold curve. Reticle exits cleanly (`opacity: 1 → 0`, `f428–f436`).
- **`f436–f496` (`60 f` / `2.00 s`):** Dead-still result hold.
- **`f496–f504` (`8 f`):** Zoomed phone + title accelerate left (`translateX: 0 → -56 px`, `scale: 1.18 → 1.06`, `cubic-bezier(0.55, 0, 1, 1)`).

### Beat 5 — Kit + Phone Summary `[f504, f606)`
- **`f504–f518` (`14 f`):** Velocity-matched `-x` arrival. Phone card glides into left slot (`translateX: +48 px → 0 px`, `scale: 1.04 → 1.00`); Sensor + Hub rig glides into right slot along the same `-x` vector (`translateX: +72 px → 0 px`, `2 f` tight shadow settle `f516–f518`, `cubic-bezier(0.16, 1, 0.3, 1)`).
- **`f514–f526` (`12 f`):** Title `Know before the freeze.` slides `-x 18 px → 0 px` matching rig travel.
- **`f518–f530` (`12 f` total):** Three status pills slide `-x 12 px → 0 px` (`6 f` each, `3 f` stagger): `Temp` (`f518–f524`), `Humidity` (`f521–f527`), `Frost alerts` (`f524–f530`).
- **`f530–f606` (`76 f`):** Dead-still hold. **Poster export frame = `f568`.**

### Beat 6 — End Card / CTA `[f606, f720)`
- **`f606` (hard cut, `0 f` gap):** Solid `#121F1A` ground stays uninterrupted.
- **`f606–f620` (`14 f`):** `Bramble` wordmark + minimal sensor glyph lockup settles center (`translateY: +12 px → 0 px`, `opacity: 0 → 1` over `f606–f612`, `cubic-bezier(0.16, 1, 0.3, 1)`).
- **`f614–f626` (`12 f`, `+8 f` overlap):** `Wireless climate sensor kit for home greenhouses.` (`translateY: +8 px → 0 px`).
- **`f622–f632` (`10 f`, `+8 f` overlap):** CTA pill `Learn more` + small swap line `[bramble-url]` (`translateY: +6 px → 0 px`).
- **`f632–f720` (`88 f` / `2.93 s`, frames `f632–f719` incl.):** Fully opaque, settled, zero fade-out.

---

## 3. Transition & Direction Ledger

| Seam (frame / s) | Outgoing Action & Vector | Cut Type | Incoming Action & Vector | Visual Anchor / Ground | Shutter / Motion Blur |
|---|---|---|---|---|---|
| `f105` (`3.50 s`)<br>Beat 1 → 2 | Greenhouse frame pushes inward (`+scale`, `1.00 → 1.08`) | Mid-curve velocity match | Hardware rig enters pushing inward (`+scale`, `0.94 → 1.00`) | Persistent `#121F1A` ground; center horizon | `180°` (`1/60 s`) on `f97–f116` only |
| `f216` (`7.20 s`)<br>Beat 2 → 3 | Sensor bezel expands & climbs (`+scale`, `-y`) | Geometric match cut | Phone card morphs from bezel (`+scale`, `-y`) | Rounded center-frame container; `#121F1A` ground | `90°` light blur on `f208–f222`; `0°` on UI text |
| `f342` (`11.40 s`)<br>Beat 3 → 4 | Static daylight card | Intentional straight cut (`0 f` gap) | Static night-mode card (`04:12 AM`, `37°F`) | Identical locked phone bezel + center temp tile | `0°` (crisp hard swap) |
| `f504` (`16.80 s`)<br>Beat 4 → 5 | Zoomed phone accelerates left (`-x`) | Mid-curve velocity match | Phone + hardware rig decelerate left (`-x`) | Horizontal rail centerline; `#121F1A` ground | `180°` on background move `f496–f514`; `0°` on text |
| `f606` (`20.20 s`)<br>Beat 5 → 6 | Static kit + phone summary | Intentional straight cut (`0 f` gap) | Centered brand lockup resolves in place | Persistent `#121F1A` ground | `0°` |
| `f719 → f0` (loop)<br>Beat 6 → 1 | Fully opaque end card | Clean loop hard cut (`0 f` gap) | Informative Beat 1 dusk hook (`100%` opaque) | Persistent `#121F1A` ground (zero flash) | `0°` |

---

## 4. Weight Classes, Cadence & Demo Rules

### Weight & Spacing Separation (no shared preset curve)
| Role | Frame Count (`30 fps`) | Curve / Spacing Profile | Settle |
|---|---|---|---|
| **Heavy / solid hardware** (sensor + hub) | `14 f` (`467 ms`) | `cubic-bezier(0.35, 0, 0.2, 1)` (fast drop, firm hit) | `2–3 f` tight damped compress; `0%` bounce |
| **Medium graphic** (phone card, alert banner, titles, lockup) | `12–14 f` (`400–467 ms`) | `cubic-bezier(0.16, 1, 0.3, 1)` (snappy start, clean rest) | Clean stop (`2%` damped settle on Beat 4 banner only) |
| **Light graphic** (pills, descriptor, sparkline draws) | `6–16 f` (`200–533 ms`) | `cubic-bezier(0.22, 1, 0.36, 1)` | Smooth glide, `3–4 f` cascade stagger |
| **Micro / electronic signal** (LED, frost dot, amber flip, press) | `3–4 f` (`100–133 ms`) | Near-instant step / `2 f` rise + `1 f` settle | Zero float or slow fade |

### Cadence & Blur
- **30 fps on ones** consistently across all 720 frames (balanced crispness for vector/UI moves + modest web hero file weight).
- **Motion blur:** `0°` (off) on all readable UI screens, numerals, titles, sparklines, and holds. Optional `180°` shutter (`1/60 s`) strictly on Beat 1→2 push-in (`f97–f116`) and Beat 4→5 slide (`f496–f514`) only if stepping appears during review.
- **No typing in Beat 4.** If a later cut adds app naming/setup text input, animate synthetic typing at `2–4 f/char` (never real-time typing or typos).
- **Asset resolution headroom:** Render phone UI and sensor hardware at **≥2× target resolution** (`3840×2160` vector/raster equivalent for the `1920×1080` master) so the `1.18×` Beat 4 zoom stays razor sharp.
- **Optional future audio sync:** Promo is complete muted. If music/SFX are later layered, align impacts on Beat 2 landing (`f119`), Beat 4 amber flip (`f384`), tap press (`f422`), and end lockup (`f606`) on or **`1 f` ahead** of audio transients.

---

## 5. Palette, Safe Zones & Safety / Accessibility

### Color Roles (Persistent Ground — zero full-screen luminance inversions)
- **Persistent stage ground (`f0–f719`):** `#121F1A` (deep botanical slate, full-bleed bottom layer underneath all scene wrappers).
- **Day card surface:** `#F4F5EE` (warm cream; dark `#121F1A` text, `>13:1` contrast).
- **Night card surface:** `#192722` (slate green; `#F4F5EE` text, `>11:1` contrast).
- **Accents:** Healthy LED `#34D399` · Frost indicator `#7DD3FC` · Frost alert `#F59E0B` (amber — **never** saturated flashing red).
- **Typography minimum:** `tabular-nums` for every temperature/percentage readout; contrast `≥4.5:1` for body/labels and `≥3:1` for large display titles.

### Framing & Safe Zones
- **`16:9` Hero (`1920×1080`):** Keep all primary copy & active hardware/phone inside `x: 192–1728 px`, `y: 108–972 px` (`10%` outer margin). Side-by-side layout in Beat 5 uses left/right thirds.
- **`4:5` Feed (`1080×1350`):** Re-flow title above visual stack; keep critical elements inside `x: 80–1000 px`, `y: 120–1230 px`.
- **`9:16` Vertical (`1080×1920`):** Re-flow vertically; clear platform chrome (`top: 220 px`, `bottom: 340 px`, `right: 120 px` action-rail buffer). Core subject + copy stay inside `x: 90–960 px`, `y: 240–1540 px`.

### Safety & Muted-First Rules
- **Flash ceiling:** `0 flashes/s` (strictly below the `3 flashes/s` limit). Shortest cut spacing is `102 f` (`3.40 s`), well above `0.35 s`. Zero full-screen light↔dark flashes and zero saturated red transitions.
- **Pausable loop (homepage hero > 5 s):** Because `24 s > 5 s`, embed with a **visible, keyboard-focusable Play/Pause toggle** (and `muted`, `playsinline`, `loop`, `poster`).
- **Reduced-motion fallback:** When `prefers-reduced-motion: reduce` matches, **do not autoplay**; render `bramble-reduced-motion-16x9.png` (`f568` still) with an explicit click-to-play control.
- **Muted-first + captions:** Core message requires zero audio. Ship a plain-text transcript/`aria-label` summary for the homepage hero; if voiceover is ever added later, ship synced `.vtt` captions + full transcript.

---

## 6. Deliverables & Asset Swap Manifest

### Export Deliverables
| File | Format / Spec | Notes |
|---|---|---|
| `bramble-launch-16x9.mp4` | `1920×1080`, H.264 High, `yuv420p`, BT.709, `30 fps` CFR, `720 f`, `+faststart`, no audio track | Homepage hero & desktop/web social primary |
| `bramble-launch-16x9.webm` | `1920×1080`, VP9 (or AV1), `30 fps` CFR, `720 f`, no audio track | Lightweight web-hero source ahead of MP4 fallback |
| `bramble-launch-4x5.mp4` | `1080×1350`, H.264 `yuv420p`, BT.709, `30 fps` CFR, `720 f`, `+faststart` | Feed social primary (re-flowed layout) |
| `bramble-launch-9x16.mp4` | `1080×1920`, H.264 `yuv420p`, BT.709, `30 fps` CFR, `720 f`, `+faststart` | Reels / Shorts / TikTok (overlay-safe margins) |
| `bramble-poster-{16x9,4x5,9x16}.png` | Lossless PNG exported from **`f568`** (Beat 5 settled hold) | Shows kit + phone + `Temp · Humidity · Frost alerts` + `Know before the freeze.` |
| `bramble-reduced-motion-16x9.png` | Lossless PNG (may alias `bramble-poster-16x9.png`) | Static fallback for `prefers-reduced-motion: reduce` |
| `bramble-qa-contact-sheet.png` | Labeled 8×4 tile PNG extracted from rendered MP4 (see §7) | Proof of post-export visual QA |
| `bramble-captions.vtt` / `.txt` | Only required if VO/speech is added later; otherwise ship hero `aria-label` text summary | Muted-first accessibility |

### `[SWAP]` Tokens (Do Not Ship Placeholders or Invented Specs)
- `[bramble-url]` — verified destination URL on Beat 6 end card.
- Hardware renders/SVGs — final Bramble wireless sensor + Hub cutouts (`≥2×` scale) and official wordmark SVG.
- Local font files — bundled `.woff2`/`.ttf` loaded locally before frame capture.
- Sample telemetry (`64°F`, `68%`, `37°F → 34°F`, `35°F` frost threshold) — confirm with real app UI copy, locale (`°F`/`°C`), and alert wording. Deliberately omitted unverified specs (battery life, wireless range, price, IP rating, launch date).

---

## 7. Pre-Render & Post-Export QA Gate (Code-Rendered Pipeline)

### Pre-Render Assertions
1. **Integer frame grid:** Assert every beat boundary, sub-cue keyframe, and total length (`720`) are integer frame indices (`frame / 30`); no float rounding gaps.
2. **Persistent ground:** Confirm `#121F1A` full-bleed background layer renders underneath all scene containers for `f0–f719` inclusive.
3. **Deterministic asset readiness:** Block capture of `f0` until local fonts (`document.fonts.ready`), raster images, and SVGs have decoded; zero live network fetches during headless render.
4. **End-hold check:** Verify Beat 6 opacity === `1.0` across `f632–f719` (zero tail fade-out).

### Post-Export Inspection (on the rendered `.mp4`/`.webm`, never preview alone)
1. **Verify exact frame count & stream:**
   ```bash
   ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=r_frame_rate,nb_read_frames,pix_fmt,width,height bramble-launch-16x9.mp4
   ```
   Expect `30/1`, `720`, `yuv420p`, `1920`, `1080`.
2. **Extract 32-frame contact sheet (`8×4` exact grid)** covering `f0`, mid-motion (`12, 112, 223, 258, 395, 424, 512, 616`), mid-hold/dwell (`62, 172, 304, 354, 466, 568, 676`), every seam triplet (`cut-1, cut, cut+1`: `104–106, 215–217, 341–343, 503–505, 605–607`), and final frame (`719`):
   ```bash
   ffmpeg -i bramble-launch-16x9.mp4 -vf "select='eq(n\,0)+eq(n\,12)+eq(n\,62)+eq(n\,104)+eq(n\,105)+eq(n\,106)+eq(n\,112)+eq(n\,172)+eq(n\,215)+eq(n\,216)+eq(n\,217)+eq(n\,223)+eq(n\,258)+eq(n\,304)+eq(n\,341)+eq(n\,342)+eq(n\,343)+eq(n\,354)+eq(n\,395)+eq(n\,424)+eq(n\,466)+eq(n\,503)+eq(n\,504)+eq(n\,505)+eq(n\,512)+eq(n\,568)+eq(n\,605)+eq(n\,606)+eq(n\,607)+eq(n\,616)+eq(n\,676)+eq(n\,719)',scale=480:-1,tile=8x4" -fps_mode passthrough bramble-qa-contact-sheet.png
   ```
   Repeat per aspect ratio (`4x5`, `9x16`) adjusting `scale` to check vertical safe zones.
3. **Inspect checklist on the extracted sheet:**
   - `f0`: fonts loaded, complete opening image, zero blank/unstyled flash.
   - All 5 seam triplets (`cut-1`, `cut`, `cut+1`): zero 1-frame white/black gap, no opacity dip valley, matching vector/bezel alignment.
   - Mid-motion frames: zero clipped masks, sharp UI text during `f395` zoom, clean tap ripple at `f424`.
   - Mid-hold frames + `f568` poster + `f719` final frame: crisp contrast, `≥10%` safe margins (`9:16` overlays clear), zero stray animated wobble.
   - Watch each final MP4 **once muted at `1×`** start-to-finish (including loop wrap `f719 → f0`), reading every line aloud inside its hold and confirming zero rapid flashing or jitter.
