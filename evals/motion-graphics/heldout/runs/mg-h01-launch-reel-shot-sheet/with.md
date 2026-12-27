**Assumptions & global spec:** 24.000 s (`720` frames, indices `f0–f719`) · **30 fps on ones** · muted-first web/social delivery · warm, restrained hardware tone · master **16:9 (1920×1080)** with social crop deliverables (**4:5** and **9:16**) · persistent full-bleed stage ground **`#F4F3EE`** underneath every scene wrapper across `f0–f719` · **0° motion blur** on UI, numerals, and typography; **180° shutter equivalent** only on non-text carrier sweeps (`f88–f109`, `f208–f215`, `f496–f513`) · tool-agnostic integer-frame specs (`frame / 30`).

*Palette tokens (proposed; replace with brand tokens if locked):* Stage `#F4F3EE` · Dusk/night glass `#1A252B` · Ink `#1E2421` · Muted ink `#56615B` · Sage LED/accent `#3A7D5C` · Frost-blue alert `#7CC4E0` (no saturated red). Use `tabular-nums` for every temperature, humidity, and clock readout.

---

### 1. Beat-by-beat shot sheet

All cut points use half-open integer-frame ranges `[start, end)` summing to exactly `720` frames (`24.000 s`). Never express cuts as rounded decimals in code—compute time strictly as `frame / 30`.

| Beat & time / frames | Focal action | Timing & spacing | Hold | Seam out | On-screen text / muted read |
|---|---|---|---|---|---|
| **1. Hook & twilight chill**<br>`0.00–3.20 s`<br>`f0–f95` (96 f) | Opening poster-ready frame of greenhouse sill + sensor stake + live pill; dusk tint sweeps behind glass as readout ticks `64°F → 34°F` | `f0` fully opaque (no fade-in). Tint scrim + readout tick: `18 f` (`f48–f65`), smooth ease-out (`f50–f63` tick, `2 f` settle). Lead-out push: `8 f` (`f88–f95`), ease-in `+scale` | `48 f` (`1.60 s`) opening hold (`f0–f47`) + `22 f` (`0.73 s`) chilled hold (`f66–f87`); **no exit frames counted** | **Velocity-matched push-in** (`f95 → f96`, peak `+scale` speed) + headline fades `f88–f91` so no blurred text crosses the cut | `Know before the frost hits.`<br>`Wireless greenhouse sensor kit`<br>Chip: `64°F · 62% RH` → `34°F` |
| **2. Hardware reveal & mount**<br>`3.20–7.20 s`<br>`f96–f215` (120 f) | Sensor body seats downward onto its mounting stake/collar; LED snaps on; two callout tags lock to sensor vents | Lead-in settle: `14 f` (`f96–f109`, ease-out). Stillness: `4 f` (`f110–f113`). Heavy drop: `14 f` (`f114–f127`, steep ease-in) + `3 f` tight damped settle (`f128–f130`, `0%` bounce). Micro LED snap: `3 f` (`f131–f133`). Light tags on rails: `11 f` each, `3 f` stagger (`f134–f147`) | `60 f` (`2.00 s`) clean still hold (`f148–f207`); LED stays solid (no pulsing), tags dead still | **Geometric match cut**: readout pill expands `+scale` (`f208–f215`, `8 f`, ease-in) directly into Beat 3's phone header card; headline fades `f208–f211` | `Wireless greenhouse sensor kit.`<br>Tags: `Temperature` · `Humidity`<br>Pill: `64°F · 62% RH` |
| **3. Live readings on phone**<br>`7.20–12.00 s`<br>`f216–f359` (144 f) | Phone UI opens around matched pill; enlarged touch ring taps `Humidity` tab; camera zooms smoothly into live curve | Match-cut settle: `12 f` (`f216–f227`, medium ease-out). Orientation dwell: `28 f` (`f228–f255`). Touch arc: `16 f` (`f256–f271`, curved Bezier). Pre-click dwell: `6 f` (`f272–f277`). Press + ripple: `4 f` (`f278–f281`, `2 f` tab snap). Zoom: `16 f` (`f282–f297`, blur **OFF**). Chart draw finishes `f303` (`18 f`, starts `f286`) | `56 f` (`1.87 s`) clean still hold (`f304–f359`) on zoomed readout + curve; zero clutter or wobble | **Intentional straight cut** at `f360` (chapter/tonal shift to night slate; zero fade gap; exact phone X/Y center preserved) | `Live readings on your phone.`<br>Phone UI: `Greenhouse` · `Temp` / `Humidity` tabs · `64°F` / `62% RH` |
| **4. Frost alert payoff**<br>`12.00–16.80 s`<br>`f360–f503` (144 f) | Calm night lock screen holds still, then `Frost Alert` notification drops cleanly onto upper-third banner rail | Purposeful stillness: `20 f` (`f360–f379`, `04:12` dim lock screen). Micro status dot snap: `4 f` (`f380–f383`, frost-blue `#7CC4E0`). Banner drop: `12 f` (`f384–f395`, fast ease-out) + `4 f` damped settle (`f396–f399`, `2%` overshoot, zero bounce after). Border + inline threshold tick: `14 f` (`f400–f413`) | `82 f` (`2.73 s`) clean still hold (`f414–f495`); no phone shake, no blinking dot | **Velocity-matched pull-back** (`f496–f503`, `8 f`, ease-in, `-scale` + gentle `+x` toward Beat 5 right slot); headline fades `f496–f499` | `Alerts before frost arrives.`<br>Banner: `Bramble · Frost Alert` / `Greenhouse hit 34°F` / `Humidity 78% · Tap to check` |
| **5. Kit & phone summary**<br>`16.80–20.40 s`<br>`f504–f611` (108 f) | Linen stage wipes rightward over solid night plate, uncovering sensor stake (left) paired with morning phone screen (right); 3 feature chips stagger in | Lead-in settle: `14 f` (`f504–f517`); `#F4F3EE` wipe covers `100%`-opaque `#1A252B` over `f504–f513` (`10 f`). Headline: `f508–f517` (`10 f`). Three light chips on horizontal rails: `10 f` each, `3 f` stagger (`f518–f533`) | `78 f` (`2.60 s`) clean still hold (`f534–f611`) with static sensor, phone (`48°F · 65% RH`), headline, and chips | **Intentional straight cut** at `f612` onto same locked `#F4F3EE` ground; eye-trace rests dead center between sensor and phone | `Everything in one kit.`<br>Chips: `Temperature` · `Humidity` · `Frost alerts` |
| **6. End card & CTA**<br>`20.40–24.00 s`<br>`f612–f719` (108 f) | **Bramble** wordmark + mark, tagline, and matte-green CTA pill assemble dead center and hold fully opaque to end | Wordmark `14px → 0`: `12 f` (`f612–f623`, medium ease-out). Tagline `10px → 0`: `12 f` (`f620–f631`, `8 f` stagger). CTA + URL (`scale 0.96 → 1.0`): `14 f` (`f626–f639`, `6 f` stagger) | `80 f` (`2.67 s`) **fully opaque static end hold** (`f640–f719`); no fade-out, no shimmer | **End hold** (matches resting static fallback / loop stop frame at `f719`) | `Bramble`<br>`Wireless climate sensor kit for home greenhouses`<br>CTA: `Shop the kit` · `[URL]` |

---

### 2. Disjoint sub-beat keyframe breakdown (for direct timeline coding)

Every phase inside each beat is listed as non-overlapping frame ranges (overlapping sub-layers noted explicitly):

- **Beat 1 (`96 f`):** `f0–f47` (`48 f`) opening hold → `f48–f65` (`18 f`) dusk scrim sweep (numeral tick `f50–f63`, `2 f` settle `f64–f65`) → `f66–f87` (`22 f`) chilled hold → `f88–f95` (`8 f`) camera push `1.00 → 1.18` (headline opacity `1 → 0` on `f88–f91`).
- **Beat 2 (`120 f`):** `f96–f109` (`14 f`) push-in settle → `f110–f113` (`4 f`) mount stillness → `f114–f127` (`14 f`) sensor drop → `f128–f130` (`3 f`) damped settle + contact-shadow compress → `f131–f133` (`3 f`) LED snap `#3A7D5C` → `f134–f147` (`14 f`) headline + tags (`Temperature` `f134–f144`, `Humidity` `f137–f147`) → `f148–f207` (`60 f`) still hold → `f208–f215` (`8 f`) pill lead-out `scale 1.00 → 1.65` (headline opacity `1 → 0` on `f208–f211`).
- **Beat 3 (`144 f`):** `f216–f227` (`12 f`) pill-to-header settle + bezel arrival (headline enters `f218–f227`) → `f228–f255` (`28 f`) orientation dwell → `f256–f271` (`16 f`) curved touch-ring path → `f272–f277` (`6 f`) pre-click dwell → `f278–f281` (`4 f`) press compression (`scale 0.92 → 1.0`; tab indicator snaps `f279–f280`; ripple ends `f283`) → `f282–f297` (`16 f`) zoom `1.00 → 1.22` (sub-layer: chart line draws `f286–f303`, `18 f`) → `f298–f303` (`6 f`) chart finish + `62% RH` lock → `f304–f359` (`56 f`) still hold.
- **Beat 4 (`144 f`):** `f360–f379` (`20 f`) night stillness (`04:12`, headline live at `f360`) → `f380–f383` (`4 f`) frost-blue status dot snap → `f384–f395` (`12 f`) banner drop (`-28px → 0`) → `f396–f399` (`4 f`) `2%` damped settle → `f400–f413` (`14 f`) border (`f400–f403`) + inline threshold tick (`f404–f413`) → `f414–f495` (`82 f`) still hold → `f496–f503` (`8 f`) pull-back `1.00 → 0.86` + `+x` glide (headline opacity `1 → 0` on `f496–f499`).
- **Beat 5 (`108 f`):** `f504–f517` (`14 f`) phone settle to right-third (`scale 0.78`) + `#F4F3EE` wipe left→right (`f504–f513`, `10 f`) + headline (`f508–f517`) → `f518–f533` (`16 f`) staggered chips (`Temperature` `f518–f527`, `Humidity` `f521–f530`, `Frost alerts` `f524–f533`) → `f534–f611` (`78 f`) still hold.
- **Beat 6 (`108 f`):** `f612–f619` (`8 f`) wordmark starts (finishes `f623`, `12 f` total) → `f620–f625` (`6 f`) tagline starts (finishes `f631`, `12 f` total) → `f626–f639` (`14 f`) CTA + URL land → `f640–f719` (`80 f`) static opaque end hold.

---

### 3. Transition & direction ledger

| Seam (frame) | Outgoing action & vector | Cut type | Incoming action & vector | Visual anchor / ground |
|---|---|---|---|---|
| **1 → 2 (`f96`)** | Camera accelerates inward (`+scale`, `1.00 → 1.18`, `f88–f95`) | Mid-curve velocity match | Tight benchtop shot continues `+scale` settle (`ease-out`, `f96–f109`) | Center sensor unit · persistent `#F4F3EE` |
| **2 → 3 (`f216`)** | Readout pill accelerates outward (`+scale`, `1.00 → 1.65`, `f208–f215`) | Geometric match cut | Pill locks as phone header card (`ease-out`, `f216–f227`) | Same card center X/Y · persistent `#F4F3EE` |
| **3 → 4 (`f360`)** | Zoomed phone screen holds still (`f304–f359`) | Intentional straight cut (tonal shift) | Lock screen (`#1A252B`, `scale 1.0`) snaps in; alert banner lands at Beat 3 card Y-band (`~38%` height) | Locked phone centerline · `#1A252B` full-bleed plate |
| **4 → 5 (`f504`)** | Phone accelerates outward + right (`-scale` / `+x`, `f496–f503`) | Velocity-matched pull-back + directional wipe | Phone settles right-third; `#F4F3EE` wipes left→right (`f504–f513`) over **100%-opaque** `#1A252B` | Right-third phone · returns to `#F4F3EE` |
| **5 → 6 (`f612`)** | Sensor (left) + phone (right) hold still (`f534–f611`) | Intentional straight cut | **Bramble** wordmark resolves dead center (`-y`, `14px → 0`) | Center gap between Beat 5 items · locked `#F4F3EE` |

**Zero opacity valleys:** Never fade an outgoing opaque layer down simultaneously with an incoming layer. Every cross-state wipe (`f504–f513`) keeps the outgoing layer at `100%` opacity underneath.

---

### 4. Weight-class motion tokens (do not reuse one curve)

| Weight class | Elements in this clip | Starting timing (30 fps) | Spacing / curve profile | Settle behavior |
|---|---|---|---|---|
| **Heavy / solid** | Sensor housing seating on stake (`f114–f130`) | `14 f` travel + `3 f` settle | Steep gravity ease-in `cubic-bezier(0.55, 0.05, 0.90, 0.25)` | Abrupt stop, contact shadow compresses `1.0 → 0.88`; `0%` bounce |
| **Medium / panel & lockup** | Headlines, phone bezel settle, alert banner drop (`f384–f399`), wordmark, CTA | `12–16 f` | Confident ease-out `cubic-bezier(0.16, 1.0, 0.30, 1.0)` | Clean stop on UI/type. Alert banner only: `2%` damped overshoot (`4 f`) |
| **Light / tag & slip** | `Temperature`/`Humidity` callouts (`f134–f147`), Beat 5 chips (`f518–f533`) | `10–11 f` on straight rails | Brisk friction ease-out `cubic-bezier(0.22, 1.0, 0.36, 1.0)` | Zero overshoot; `3 f` cascade stagger |
| **Micro / electronic** | LED snap (`f131–f133`), `Humidity` tab highlight (`f279–f280`), touch press (`f278–f281`), status dot (`f380–f383`) | `2–4 f` (`67–133 ms`) | Near-instant linear or step snap | Zero float; steady static state after snap |
| **Camera / carrier** | Beat 1→2 push, Beat 2→3 pill lead-out, Beat 3 zoom, Beat 4→5 pull-back | Lead-out `8 f`; lead-in `12–16 f` | Lead-out ease-in `cubic-bezier(0.45, 0.0, 1.0, 0.65)` · Lead-in ease-out `cubic-bezier(0.0, 0.45, 0.25, 1.0)` | Motion blur `180°` on non-text carrier sweeps only; **`0°` on Beat 3 UI zoom** |

---

### 5. Product-demo, safety & muted-first rules

- **Beat 3 phone choreography:** Render/capture phone assets at **≥2× resolution** (`4K`/vector) so the `1.22×` zoom stays sharp. Use an enlarged **1.6× circular touch indicator** (no desktop arrow cursor on a mobile UI) moving along a curved cubic Bezier arc. Include `28 f` orientation dwell (`0.93 s`), `6 f` pre-click dwell, `4 f` press compression (`0.92×`) + ring, and generous margin around active controls. No typing scenes.
- **No idle clutter:** Ban floating particles, bobbing icons, pulsing LED rings, or vibrating phone graphics during every reading hold (`f0–f47`, `f66–f87`, `f148–f207`, `f304–f359`, `f414–f495`, `f534–f611`, `f640–f719`).
- **Flash safety (WCAG 2.3.1 / ITU-R BT.1702):** `0` flashes/sec (maximum one gradual dark-slate transition entering Beat 4 at `f360` and leaving via rightward wipe at `f504–f513`, spaced `4.8 s` apart). Zero saturated red flashing.
- **Loop & reduced motion (WCAG 2.2.2):** Because the clip is `24 s` (`> 5 s`), homepage hero embeds **must ship a visible pause/play control** and swap to a **static poster image** when `prefers-reduced-motion: reduce` is active.
- **Muted-first & optional audio:** Every claim, readout, and CTA lives on screen with ≥4.5:1 contrast scrims/plates. If an optional soundbed is added later, snap subtle foley hits **on or `1 f` ahead of** `f127` (hardware seat), `f279` (tab tap), `f384` (calm single chime), and `f612` (resolve)—never putting exclusive claims in audio or voiceover.

---

### 6. Deliverables & placeholders to confirm before render

| Deliverable | Spec | Notes |
|---|---|---|
| **Homepage hero master** | MP4 (H.264, `yuv420p`, BT.709, faststart) + WebM (VP9), `1920×1080`, `30 fps`, `720 f` (`24.000 s`), muted stream or silent-safe | Keep safe margins inside central `60%` width so headline & phone never clip |
| **Social feed cutdown 4:5** | MP4 (H.264), `1080×1350`, `30 fps`, `720 f` | Reframe sensor/phone stacked cleanly or centered inside feed crop |
| **Social vertical 9:16** | MP4 (H.264), `1080×1920`, `30 fps`, `720 f` | Clear top `14%` and bottom `20%` for platform chrome; keep phone UI + titles centered |
| **Poster / thumbnail frame** | PNG/WebP, `1920×1080` (and crop matches) | Export directly from **`f0`** (composed greenhouse hook frame) — never blank/black |
| **Reduced-motion fallback** | PNG/WebP, `1920×1080` | Export from **`f719`** (or Beat 5 `f560` kit overview + visible play button if paired on hero) |
| **Captions / transcript** | N/A while music/SFX-only; `.srt` + `.txt` required if VO is added | Re-audit muted readability if VO script changes copy |

**Confirm before final render (placeholders used above so no claims are invented):**
- Final hardware CAD/illustration silhouette (sensor housing, mounting stake, LED position).
- Final sample app UI strings & values (`64°F`, `62% RH`, `34°F`, `78%`, `48°F`, `65% RH`, `04:12`, default frost-alert wording).
- Brand lockup SVG, exact hex palette, licensed font files, final CTA label (`Shop the kit`), and destination URL (`[URL]`).

---

### 7. Pre-render & post-export QA gate

**Pre-render checks (code renderer)**
1. **Frame-grid audit:** Assert beat boundaries equal `[0, 96, 216, 360, 504, 612, 720]` integer frames; total duration `720 / 30 === 24.0 s`.
2. **Persistent ground check:** Full-bleed `#F4F3EE` layer renders behind all scene containers across `f0–f719`.
3. **Deterministic asset loading:** Bundle fonts, SVGs, and raster images locally; await `document.fonts.ready` and image decode **before** capturing `f0` (zero live network fetches during export).
4. **End-hold buffer:** Confirm `f640–f719` (`80 f`, `2.67 s`) stays 100% opaque and static.

**Post-export inspection (on the rendered MP4/WebM, not live preview)**
1. Extract frame-exact stills via `ffmpeg` into a labeled contact sheet covering:
   - **Start / poster:** `f0` (fonts loaded, informed thumbnail, zero unstyled flash)
   - **Every cut boundary (`cut - 1`, `cut`, `cut + 1`):** `f95/96/97`, `f215/216/217`, `f359/360/361`, `f503/504/505`, `f611/612/613` (zero 1-frame white/black gaps, zero opacity valleys, intact vectors and eye-trace)
   - **Mid-motion:** `f56`, `f121`, `f264`, `f290`, `f390`, `f508` (no clipped masks, razor-sharp Beat 3 zoomed UI text)
   - **Mid-hold:** `f24`, `f175`, `f330`, `f455`, `f572` (contrast, safe-area margins for 4:5 / 9:16 overlays, zero stray clutter)
   - **Final frame:** `f719` (fully opaque, settled, matches reduced-motion still)
2. **1× muted playback check:** Watch the exported file start-to-finish muted at `1×`; confirm every line of on-screen text can be read aloud comfortably inside its clean still hold with zero jitter or rapid flashing.
