**Assumptions:** 24.0 s = **720 integer frames (`f000`–`f719`) at 30 fps on ones**, muted-first web/social delivery, calm restrained hardware tone (warm stone `#F4F3EE` stage, greenhouse slate `#18241E` ink, sage `#2E7D5B` active status, terracotta/amber `#C85A2B` frost accent—no saturated flashing red), master **16:9 (1920×1080)** with center-safe layout for **4:5 (1080×1350)** and **9:16 (1080×1920)**. Sample UI readings (`°F`, `"North Bay"`, timestamps) are illustrative; replace `[launch URL]` and localize units before export.

---

## Global Render Specs

- **Frame grid:** Express every cut and keyframe as an exact integer frame (`frame / 30`). Never use decimal seconds.
- **Persistent stage ground:** Mount a full-bleed solid `#F4F3EE` layer behind all scenes for `f000`–`f719` so no cut can expose transparent black or canvas white.
- **Cadence & motion blur:** **30 fps on ones** throughout. Keep motion blur **off (`0°`)** on all UI screens, digits, typography, status dots, and Beat 4's zoom so labels stay razor sharp. Optional `180°` directional blur is allowed *only* on the Beat 1→2 vertical sweep (`f088`–`f104`) and Beat 2→3 scale push (`f195`–`f210`) if your renderer supports subframe accumulation.
- **UI source headroom:** Render/export phone UI components as crisp SVG/vector or ≥2× raster (`2160×3840` equivalent) so Beat 4's `1.45×` zoom stays sharp.

---

## Beat-by-Beat Shot Sheet (`f000`–`f719`, 24.000 s)

| Beat & Range | Duration | Focal Action (1 primary lead) | Internal Timing, Weight & Spacing | Clean Still Hold | Seam Out | On-Screen Text (Muted Read) |
|---|---|---|---|---|---|---|
| **1 — Frost Hook**<br>`f000–f095`<br>`0.00–3.20 s` | 96 f<br>(3.20 s) | Greenhouse pane card cools overnight as the temperature readout steps down `39°F → 33°F`. | **`f000–f023` (24 f / 0.80 s):** Frame 0 opens **100% opaque & settled** (no fade-in).<br>**`f024–f041` (18 f / 0.60 s):** Light-weight readout steps down 1°F every 3 f (`38` at `f024`, `37` at `f027`, `36` at `f030`, `35` at `f033`, `34` at `f036`, `33` at `f039–f041`) while frost hairline draws up the pane edge (`cubic-bezier(0.45, 0, 0.55, 1)`); tint shifts calmly to muted slate-blue `#4B6E84`.<br>**`f088–f095` (8 f / 0.27 s):** Lead-out accelerates card + text upward (`Δy = -140 px`, `cubic-bezier(0.64, 0, 0.78, 0)`). | **`f042–f087`**<br>46 f (1.53 s)<br>*(+24 f opening hold = 70 f readable)* | Mid-curve velocity match (`-y`, peak speed at `f095`) | **Frost sneaks in overnight.**<br>`33°F · 4:12 AM` *(starts `39°F`)* |
| **2 — Hardware Reveal**<br>`f096–f203`<br>`3.20–6.80 s` | 108 f<br>(3.60 s) | Bramble wireless sensor pod + bridge hub land on shelf line, status LED lights up, title resolves. | **`f096–f110` (15 f / 0.50 s):** *Heavy hardware* enters from `+140 px` below continuing `-y` velocity (`cubic-bezier(0.16, 1, 0.3, 1)`), 3 f tight damped settle (`f107–f110`, max `+2 px`, zero rubbery bounce); contact shadow tightens `f106–f110` (4 f lag).<br>**`f111–f113` (3 f / 0.10 s):** *Micro signal* — sage LED `#2E7D5B` snaps on (`f111–f112` rise, solid at `f113`, zero pulsing).<br>**`f114–f129` (16 f / 0.53 s):** *Medium graphic* — headline `f114–f127` + sub-line `f116–f129` (2 f stagger) glide `+16 px → 0` on straight vertical rail (`cubic-bezier(0.22, 1, 0.36, 1)`).<br>**`f195–f203` (9 f / 0.30 s):** Lead-out camera pushes inward (`scale 1.00 → 1.12`, `cubic-bezier(0.55, 0, 1, 0.45)`) centered on sensor face. | **`f130–f194`**<br>65 f (2.17 s)<br>*(steady LED, zero bob)* | Geometric match cut (`+scale`, sensor face center locked) | **Meet Bramble.**<br>Wireless sensor kit for home greenhouses. |
| **3 — Live Metrics**<br>`f204–f323`<br>`6.80–10.80 s` | 120 f<br>(4.00 s) | Sensor face expands into phone dashboard card showing live temperature and humidity. | **`f204–f217` (14 f / 0.47 s):** Dashboard card finishes expanding (`scale 0.88 → 1.00`, `cubic-bezier(0.16, 1, 0.3, 1)`), zero bounce; headline glides `+14 px → 0` (`f206–f217`, 12 f, `cubic-bezier(0.22, 1, 0.36, 1)`).<br>**`f218–f241` (24 f / 0.80 s):** Orientation dwell on clean settled UI (`68°F`, `64% RH`, unfilled base rails).<br>**`f242–f254` (13 f / 0.43 s):** *Light graphics* — Temp bar fills `f242–f251` (10 f); Humidity bar starts 3 f later `f245–f254` (10 f), both `cubic-bezier(0.22, 1, 0.36, 1)`.<br>**`f255–f256` (2 f / 0.07 s):** `"Live"` dot snaps to `#2E7D5B` (no pulsing).<br>**`f316–f323` (8 f / 0.27 s):** Lead-out pushes inward (`scale 1.00 → 1.08`) translating toward the `"Frost alert"` row (`cubic-bezier(0.55, 0, 1, 0.45)`). | **`f257–f315`**<br>59 f (1.97 s) | Continuous camera push-in (`+scale`, slight `-y` eye-trace lock) | **Temperature & humidity, live.**<br>UI: `North Bay · 68°F · 64% RH · Live` |
| **4 — Set Frost Alert**<br>`f324–f479`<br>`10.80–16.00 s` | 156 f<br>(5.20 s) | Zoomed phone demo: enlarged touch reticle lowers frost threshold `40°F → 35°F` and toggles alert ON. | **`f324–f335` (12 f / 0.40 s):** Zoom settles `1.08 → 1.45×` with ≥12% margin around `"Frost alert"` row (`cubic-bezier(0.22, 1, 0.36, 1)`); top caption settles `f324–f335`.<br>**`f336–f359` (24 f / 0.80 s):** Orientation dwell (100% still before reticle appears).<br>**`f360–f377` (18 f / 0.60 s):** Reticle (`48 px` ring @ 1080p, ~1.8× native tap size, white stroke + dark shadow halo) arcs along a quadratic Bézier curve to `"40°F"` chip (`cubic-bezier(0.4, 0, 0.2, 1)`).<br>**`f378–f383` (6 f / 0.20 s):** Pre-tap dwell; chip focus ring snaps ON (`f378–f379`).<br>**`f384–f388` (5 f / 0.17 s):** Press compression `100% → 86%` (`f384–f386`) → `100%` (`f387–f388`); single ripple `scale 1.0 → 1.6`, `opacity 0.5 → 0` (`f384–f393`).<br>**`f389–f400` (12 f / 0.40 s):** Brisk synthetic step (4 f/step): `38°F` (`f389–f392`), `36°F` (`f393–f396`), `35°F` (`f397–f400`). Focus ring drops `f401–f402`.<br>**`f401–f409` (9 f / 0.30 s):** Short curved arc right to toggle.<br>**`f410–f414` (5 f / 0.17 s):** Pre-tap dwell.<br>**`f415–f419` (5 f / 0.17 s):** Press compression + **toggle snaps ON** over 3 f (`f415–f417`, track `#2E7D5B`, zero bounce) + ripple (`f415–f424`).<br>**`f420–f425` (6 f / 0.20 s):** Reticle fades `1 → 0`. | **`f426–f479`**<br>54 f (1.80 s)<br>*(also serves as stillness contrast before Beat 5)* | Intentional straight cut (chapter shift to overnight proof) | **Set your frost limit once.**<br>UI: `Frost alert · Below 35°F · ON` |
| **5 — Overnight Proof**<br>`f480–f611`<br>`16.00–20.40 s` | 132 f<br>(4.40 s) | Overnight lock screen receives a frost push notification (`34°F · 68% RH`). | **`f480–f497` (18 f / 0.60 s):** Opaque dark slate wrapper (`#18241E`) covers full stage (persistent `#F4F3EE` remains underneath); **purposeful stillness** on `3:40 AM` lock screen + faint static greenhouse outline.<br>**`f498–f511` (14 f / 0.47 s):** *Medium graphic* — notification banner drops from upper bezel (`Δy = -88 px → 0`, `cubic-bezier(0.16, 1, 0.3, 1)`, subtle 2% damped settle `f508–f511`, zero shake); `#C85A2B` frost icon badge snaps on (`f509–f510`, 2 f).<br>**`f512–f525` (14 f / 0.47 s):** Supporting headline (offset *after* banner lands) rises `+14 px → 0` on straight rail (`cubic-bezier(0.22, 1, 0.36, 1)`). | **`f526–f611`**<br>86 f (2.87 s)<br>*(zero shimmer, pulse, or vibration)* | Intentional straight cut (chapter return to daylight lockup) | Lock screen: `3:40 AM`<br>Notification: **Bramble · Frost alert** / `North Bay dropped to 34°F · 68% RH`<br>Headline: **Alerts before plants freeze.** |
| **6 — End Card Lockup**<br>`f612–f719`<br>`20.40–24.00 s` | 108 f<br>(3.60 s) | Product kit silhouette, brand wordmark, core trio spec line, and CTA pill resolve into final hold. | **`f612–f624` (13 f / 0.43 s):** Compact sensor pod + hub silhouette glides `+12 px → 0` (`cubic-bezier(0.22, 1, 0.36, 1)`).<br>**`f615–f628` (14 f):** Wordmark + tagline (+3 f cascade).<br>**`f618–f631` (14 f):** Spec line (+3 f cascade).<br>**`f621–f632` (12 f):** CTA pill (+3 f cascade).<br>All elements hit 100% opacity, velocity = 0 by `f632`. | **`f633–f719`**<br>87 f (**2.90 s**)<br>*(no fade-out)* | Final opaque resting frame *(loop only via user control or clean reset to `f000`)* | **Bramble**<br>Know before frost hits.<br>`Temperature · Humidity · Frost alerts`<br>CTA: `Shop Bramble · [launch URL]` |

**Timing sum check:** `96 + 108 + 120 + 156 + 132 + 108 = 720` frames = `24.000 s` exactly.

---

## Weight & Curve Summary (Do Not Share One Preset)

| Role | Timing (frames / ms) | Curve / Spacing | Settle |
|---|---|---|---|
| **Heavy / solid hardware** (Beat 2 pod & hub) | 15 f (500 ms) + 4 f shadow lag | `cubic-bezier(0.16, 1, 0.3, 1)` | 3 f tight damped settle (`≤2 px`) |
| **Medium graphics** (cards, banner, titles) | 12–16 f (400–533 ms) | `cubic-bezier(0.22, 1, 0.36, 1)` (titles/rails); `(0.16, 1, 0.3, 1)` (banner/morph) | 0% bounce on text; ≤2% damped settle on banner only |
| **Light graphics** (bars, hairline, frost tick) | 10–18 f (333–600 ms) | `cubic-bezier(0.22, 1, 0.36, 1)` / `(0.45, 0, 0.55, 1)` | Clean stop, 3 f stagger |
| **Micro / electronic signals** (LEDs, `"Live"`, toggle, focus ring, alert dot) | 2–3 f (67–100 ms) | Crisp step or short linear/ease-out snap | Zero float, zero idle pulse |
| **Outgoing lead-outs** (Beats 1–3) | 8–9 f (267–300 ms) | `(0.64, 0, 0.78, 0)` translate; `(0.55, 0, 1, 0.45)` zoom | Peak velocity right at cut frame |
| **Touch reticle** (Beat 4) | 9–18 f travel; 5–6 f dwell; 5 f press | Quadratic Bézier arc, `cubic-bezier(0.4, 0, 0.2, 1)` | Compress to `86%` on tap, single expanding ring |

---

## Transition & Direction Ledger

| Seam (frame) | Outgoing Action & Vector | Cut Type | Incoming Action & Vector | Anchor / Ground |
|---|---|---|---|---|
| `f095 → f096` (1→2) | Card + headline accelerate up (`-y`) | Mid-curve velocity match | Hardware pod + hub glide up (`-y`) to shelf | Persistent `#F4F3EE` stage |
| `f203 → f204` (2→3) | Camera pushes into sensor face (`+scale`) | Geometric match cut | Sensor circle morphs into dashboard card (`+scale`) | Center `(cx, cy)` bounds lock |
| `f323 → f324` (3→4) | Camera pushes toward `"Frost alert"` (`+scale`, slight `-y`) | Continuous push-in | Zoom settles cleanly to `1.45×` with ≥12% margin | Eye-trace locked to `"Frost alert"` row |
| `f479 → f480` (4→5) | Still hold (`f426–f479`) | Intentional straight cut | Calm dark `#18241E` lock screen (`3:40 AM`) | Center vertical phone spine; `#F4F3EE` underneath |
| `f611 → f612` (5→6) | Still hold (`f526–f611`) | Intentional straight cut | Daylight `#F4F3EE` brand lockup cascades in | Center `(cx, cy)` alignment |

---

## Deliverables & Safety Spec

1. **Video exports (30 fps on ones, H.264 `yuv420p` MP4; add WebM VP9/AV1 for homepage hero):**
   - `bramble-launch-16x9.mp4` (`1920×1080`) — homepage hero master.
   - `bramble-launch-4x5.mp4` (`1080×1350`) — feed social variant (re-centered safe grid, ≥8% outer margin).
   - `bramble-launch-9x16.mp4` (`1080×1920`) — Reels/Shorts/TikTok variant (keep all text, phone UI, and CTA clear of top 14%, bottom 22%, and right 12% platform overlays).
2. **Poster frames & reduced-motion fallback:**
   - Export `poster-16x9.png` (and matching social covers) from **`f000`** for homepage hero continuity (zero jump on play); optionally use **`f633`** as the social share cover. Never ship a black/white or mid-fade frame.
   - Serve a static PNG/WebP (`f633` lockup or `f000` composite) under `prefers-reduced-motion: reduce`, with an optional manual play trigger.
3. **Controls & accessibility (mandatory for >5 s autoplay):**
   - Embed homepage hero as `<video muted playsinline>` with a **visible pause/stop/play control**.
   - **Muted-first parity:** Every core claim appears in high-contrast on-screen text (verify **≥4.5:1** contrast for body/UI labels and **≥3:1** for large display/icons; keep `#C85A2B` as icon/badge fill or darken if placing small white text on it). Ship a minimal `.srt`/`.vtt` description track and plain-text transcript summarizing the on-screen copy (and full captions if an optional audio/VO track is ever added).
   - **Optional audio:** Story is 100% self-sufficient silent. If adding sound later, place quiet subtle foley (`f384`/`f415` tap, `f498` muted chime) on or 1 frame *ahead of* the visual transient.
4. **Flash safety:** Zero strobe effects, zero pulsing borders, zero saturated red flashes. The clip contains only **2** calm chapter luminance shifts (`f480` light→dark, `f612` dark→light), separated by **4.4 s**—well below the 3 flashes/second ceiling.

---

## Pre-Render & Post-Export QA Checklist

**Pre-render (code pipeline):**
- [ ] Every beat boundary, keyframe, and total duration (`720`) resolves to an exact integer frame (`frame / 30`).
- [ ] Persistent full-bleed `#F4F3EE` stage wrapper is mounted across `f000`–`f719`.
- [ ] Await bundled local fonts (`document.fonts.ready`), decoded images, and SVGs before capturing `f000` (no live network fetches during render).
- [ ] Confirm Beat 4 source UI assets are vector or ≥2× raster and `f633–f719` holds fully opaque with zero fade-out.

**Post-export (inspect frames extracted directly from each rendered MP4/WebM, e.g., via `ffmpeg` contact sheet):**
- [ ] **Frame 0 / poster (`f000`):** Fonts loaded, layout settled, crisp thumbnail match, zero blank flash.
- [ ] **Every seam triplet (`cut - 1`, `cut`, `cut + 1`):**
  - `f095, f096, f097` · `f203, f204, f205` · `f323, f324, f325` · `f479, f480, f481` · `f611, f612, f613`
  - Zero 1-frame white/black gaps, zero opacity dips, clean vector/anchor continuity.
- [ ] **Mid-motion frames:** `f033`, `f102`, `f210`, `f368`, `f386`, `f416`, `f504` — no clipped layers, broken masks, or blurred digits.
- [ ] **Mid-hold frames:** `f064`, `f160`, `f286`, `f452`, `f564` — sharp contrast, safe-margin clearance across 16:9 / 4:5 / 9:16, zero stray moving clutter.
- [ ] **End frame (`f719`):** Complete, crisp, opaque lockup matching `[launch URL]` populated cleanly.
- [ ] **Muted 1× watch-through:** Read every headline aloud inside its still hold without running out of frames, and confirm zero flashing, flicker, or stepping.
