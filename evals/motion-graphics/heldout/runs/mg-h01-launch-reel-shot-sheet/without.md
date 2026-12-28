# Bramble — 24-Second Launch Promo Shot Sheet

**Format:** Code-rendered (`render(frame)` pure function), **30 fps CFR**, **720 frames total** (`[0, 720)` half-open intervals, `00:00.00–00:24.00`).
**Narrative premise:** Muted-first product story — every beat is 100% legible without audio. Built for two outputs sharing one timeline: **Homepage Hero Loop** (`-hero-loop`, bridges `f719 → f000`) and **Social Feed** (`-social`, holds final card through `f719`).

> **Editorial convention:** Master beat boundaries partition `0–720` cleanly with no gaps. Transitions overlap those boundaries; component mount windows explicitly list the overlap so Remotion/Motion Canvas/Canvas timelines never drift.

---

## 1. Visual System & Motion Tokens

### Color Tokens (`BT.709`, sRGB-authored)
| Token | Hex | Role |
|---|---|---|
| `--bg-linen` | `#F4F1EA` | Daylight conservatory ground (Beats 1 start, 2, 3, 4, 6, 7) |
| `--bg-night` | `#102029` | Nocturnal frost tension ground (Beat 1 sky wash, Beat 5) |
| `--bg-pine` | `#17322A` | End card lockup ground (Beat 8) |
| `--ink-dark` | `#16241F` | Primary text on linen (~14.7:1 contrast) |
| `--ink-light` | `#F4F1EA` | Primary text on night/pine |
| `--ink-muted` | `#52635B` | Secondary labels / eyebrows on linen (>5.5:1) |
| `--accent-leaf` | `#3F8F5F` | Healthy status pill, temp readout, seedling |
| `--accent-mist` | `#3A7CA5` | Humidity line, mist ring, condensation tint |
| `--accent-rime` | `#7FD4FF` | Procedural frost branches, cold vignette tint |
| `--accent-alert` | `#E56B38` | Frost threshold line, alert badge, LED warning, CTA fill |
| `--surface-card` | `#FFFFFF` | Phone screen & telemetry cards |
| `--line-mullion` | `rgba(22,36,31,0.14)` | Glasshouse grid hairlines (`1.5px` at 1080p) |

### Typography
- **Display:** `Fraunces` SemiBold `600`, optical size `72`, tracking `-0.025em`, line-height `1.04` (short 3–5 word headlines).
- **UI / Telemetry:** `Inter` `500 / 600 / 700`, `font-variant-numeric: tabular-nums` on every counter, clock, and degree readout (prevents horizontal jitter while rolling).
- **Legibility floor (muted mobile viewing):** Headline `84px` (`16:9`) / `78px` (`9:16` & `4:5`); body/subhead `34px` (`16:9`) / `36px` (`9:16` & `4:5`); tiny chart labels never below `24px` (`16:9`) / `26px` (`9:16`).

### Deterministic Motion Tokens
Zero `Math.random()`, `Date.now()`, or CSS timers. Seed procedural frost/droplet PRNG with `Mulberry32(20260401)`.
- `EASE_OUT_EXPO`: `cubic-bezier(0.16, 1, 0.3, 1)` — crisp card/text settles
- `EASE_IN_OUT`: `cubic-bezier(0.65, 0, 0.35, 1)` — camera moves, chart scrub, color shifts
- `EASE_SHUTTER`: `cubic-bezier(0.22, 1, 0.36, 1)` — panel wipes
- `SPRING_DROP`: `{ mass: 1.0, stiffness: 220, damping: 20 }` — sensor puck landing
- `SPRING_POP`: `{ mass: 0.7, stiffness: 320, damping: 22 }` — UI chips & alert badge
- `SPRING_BUZZ`: damped horizontal oscillation `A·e^(-0.28·t)·sin(2.4·t)`, peak `±6px` (`16:9`) / `±8px` (`9:16`) over `12f`

### Z-Layer Stack
`z:0` background fill → `z:10` mullion/grid hairlines → `z:20` ambient condensation & frost-edge branches (max `12%` frame depth, opacity `≤ 0.78`) → `z:30` hero props (greenhouse frame, sensor puck, RF signal arcs, seedling) → `z:40` phone bezel & screen contents → `z:50` notification toast & tap ripple → `z:60` transition wipes/masks → `z:70` headlines, readouts, badges, CTA → `z:80` subtle static/low-chroma film grain (`opacity: 0.018`, optional — disable if it increases H.264 banding).

---

## 2. Layout & Safe Zones (One Codebase, Responsive Modes)

Do **not** center-crop `16:9` into vertical social formats. Switch layouts via `layoutMode`:

| Output | Resolution | Layout Mode | Active Safe Box | Rule |
|---|---|---|---|---|
| **Homepage Hero** | `1920×1080` (`16:9`) + `1280×720` mobile | `landscape` | `x: 120–1800`, `y: 90–990` | 2-column split: copy left `44%`, visual right `56%` (Beats 1–7); centered lockup (Beat 8) |
| **Social Vertical** | `1080×1920` (`9:16`) | `portrait` | `x: 72–920`, `y: 240–1540` | Clears top `240px`, bottom `380px`, right `160px` platform UI rails. Copy top `y: 280–540`, hero/phone centered `y: 600–1460` |
| **Social Feed** | `1080×1350` (`4:5`) | `feed` | `x: 80–1000`, `y: 96–1240` | Vertical stack tightened `~18%`: copy top `y: 120–360`, visual `y: 410–1160` |

> **If the homepage overlays HTML text on the hero:** pass a `heroOverlayKeepClear: true` flag to pin Beat 8's lockup or push key props into `x: 920–1800` and suppress baked-in copy only if web DOM supplies it. Default assumption in this sheet: **self-contained video with baked-in copy**.

---

## 3. Master Timeline & Transition Map

All frame intervals are half-open `[start, end)`. Total = `84 + 78 + 84 + 102 + 120 + 78 + 78 + 96 = 720f` (`24.00s`).

| Beat | Global Range | Duration | Timecode | Outgoing Transition |
|---|---|---|---|---|
| **1. Hook** | `[0, 84)` | `84f` (`2.80s`) | `00:00.00–00:02.80` | `T1 [78, 90)` `12f` vertical frost-melt wipe |
| **2. Reveal** | `[84, 162)` | `78f` (`2.60s`) | `00:02.80–00:05.40` | `T2 [154, 170)` `16f` world-space camera pull-back |
| **3. Wireless** | `[162, 246)` | `84f` (`2.80s`) | `00:05.40–00:08.20` | `T3 [236, 256)` `20f` RF-arc match push to phone |
| **4. Live Data** | `[246, 348)` | `102f` (`3.40s`) | `00:08.20–00:11.60` | `T4 [342, 358)` `16f` ambient linen→night shift + scrub |
| **5. Frost Alert** | `[348, 468)` | `120f` (`4.00s`) | `00:11.60–00:15.60` | `T5 [460, 476)` `16f` tap-ripple iris reveal |
| **6. Recovery** | `[468, 546)` | `78f` (`2.60s`) | `00:15.60–00:18.20` | `T6 [538, 554)` `16f` directional slide left |
| **7. Kit Summary** | `[546, 624)` | `78f` (`2.60s`) | `00:18.20–00:20.80` | `T7 [614, 632)` `18f` upward pine curtain wipe |
| **8. End Card** | `[624, 720)` | `96f` (`3.20s`) | `00:20.80–00:24.00` | `-social`: hold to `f719` · `-hero-loop`: `T8 [702, 720)` `18f` bridge to `f000` |

---

## 4. Beat-by-Beat Shot Sheet

### Beat 1 — Hook: The Silent Drop
- **Master range:** `[0, 84)` · `84f` (`2.80s`) · **Mount window:** `[0, 90)`
- **Purpose:** Instant muted thumb-stop at frame 0 — **no fade-from-black**.
- **On-screen copy:**
  - Headline: **`Frost hits at 2 AM.`** (visible at `f000` at `opacity: 1`, zero entrance blur)
  - Live stamp: `02:14 AM` · Temp counter ticking `42°F → 31°F` (`tabular-nums`, shifts `#16241F` → `#7FD4FF` tint as it drops under `36°F`)
- **Visual & Choreography:**
  - `f000`: Full legible composition already live — crisp glasshouse mullion frame (`<GreenhouseFrame />`) over cool dusk-slate gradient tinted toward `--bg-night`, condensation droplets shimmering (`±1px` vertical drift), headline + `42°F` counter locked in safe zone.
  - `f000–f068`: Temperature ticks down smoothly (`42→31°F`, `EASE_IN_OUT`, whole-degree step snaps so it reads like real telemetry). Procedural frost branches creep inward from frame corners (`progress: 0.15 → 0.85`, capped `12%` depth). Slight camera push `scale: 1.00 → 1.04`.
  - `f068–f078`: `10f` hold on `31°F` with subtle icy sheen pulsing once across glass mullions.
- **Readable hold:** `f000–f078` = **`78f` (`2.60s`)** static headline.
- **Transition out (`T1`, `f078–f090`, `12f`):** Upward condensation-melt wipe (`clip-path: inset(y% 0 0 0)` with `40px` feathered mist band in `--bg-linen` traveling bottom → top).

---

### Beat 2 — Reveal: Meet Bramble
- **Master range:** `[84, 162)` · `78f` (`2.60s`) · **Mount window:** `[78, 170)`
- **On-screen copy:**
  - Headline: **`Meet Bramble.`**
  - Subhead: **`Wireless climate sensor kit`**
- **Visual & Choreography:**
  - `f084–f098` (`14f`): `--bg-linen` fills frame cleanly as frost evaporates. `<SensorUnit />` (rounded-square pebble hardware icon/SVG — swap-ready slot for CAD/photo) drops `-60px → 0` onto a subtle cedar-line shelf using `SPRING_DROP`; small LED dot flips warm amber → `#3F8F5F` green at `f096`.
  - `f086–f098`: Headline + subhead rise `+18px → 0`, `opacity: 0 → 1` (`EASE_OUT_EXPO`).
  - `f100–f154`: Two soft concentric RF pulse rings emit from sensor (`scale: 0.6 → 2.2`, `opacity: 0.45 → 0`, `32f` period, staggered `16f`). Subtle floating settle on unit.
- **Readable hold:** `f098–f154` = **`56f` (`1.87s`)**.
- **Transition out (`T2`, `f154–f170`, `16f`):** Continuous world-space pull-back (`EASE_IN_OUT`). `<SensorUnit />` scales `1.0 → 0.56` and translates from hero center into the greenhouse-left schematic position while `<GreenhouseFrame />` lines draw outward around it (`stroke-dashoffset: 1 → 0`).

---

### Beat 3 — Feature 1: Wireless Setup
- **Master range:** `[162, 246)` · `84f` (`2.80s`) · **Mount window:** `[154, 256)`
- **On-screen copy:**
  - Headline: **`No wires. No guesswork.`**
  - Minimal schematic labels (`24–26px`): `Sensor` (below puck) · `Phone` (below handset icon)
- **Visual & Choreography:**
  - `f162–f176`: Headline settles (`+16px → 0`, `opacity: 0 → 1`, `EASE_OUT_EXPO`). Greenhouse cross-section holds left; minimal `<PhoneMockup />` silhouette fades/slides in right (`+40px → 0`).
  - `f174–f222`: Dashed Bezier RF arc draws from sensor inside greenhouse through the glass wall to the phone (`stroke-dashoffset` animated continuously), carrying 3 traveling signal dots spaced `14f` apart. Keep claims truthful — do **not** render unconfirmed range/frequency/battery numbers.
  - `f222–f236`: Connection tick badge (`#3F8F5F` check circle) pops onto phone edge via `SPRING_POP` (`f224`).
- **Readable hold:** `f176–f236` = **`60f` (`2.00s`)**.
- **Transition out (`T3`, `f236–f256`, `20f`):** Signal-follow match push (`EASE_IN_OUT`). Camera glides rightward along the RF arc; the small phone silhouette morphs/expands seamlessly (`scale: 0.42 → 1.0`) into the full hero `<PhoneMockup />` of Beat 4 while Beat 3 copy fades out (`f236–f246`).

---

### Beat 4 — Feature 2: Live Temp & Humidity
- **Master range:** `[246, 348)` · `102f` (`3.40s`) · **Mount window:** `[236, 354)`
- **On-screen copy:**
  - Headline: **`Live temp & humidity.`**
  - Inside `<PhoneMockup />`: header `Greenhouse · 12:00 PM`, green status pill `Optimal`, metric tiles **`68°F`** (`--accent-leaf`) and **`62%`** (`--accent-mist`), chart legend `Temp` / `Humidity` + dashed horizontal reference line labeled `Frost alert`.
- **Visual & Choreography:**
  - `f246–f258`: Headline enters (`+16px → 0`, `EASE_OUT_EXPO`); phone UI cards settle (`6f` stagger).
  - `f254–f314` (`60f`): Dual cubic-spline chart traces left-to-right from `08:00 AM` to `12:00 PM` (keeping future night portion faintly ghosted so the eye anticipates it), using physically consistent curves (temp warm/high midday, humidity moderate):
    - `08:00`: `54°F / 71%` → `10:00`: `61°F / 66%` → `12:00`: `68°F / 62%` (beat 4 endpoint).
  - `f258–f300`: Counters roll deterministically (`54 → 68°F`, `71 → 62%`).
  - `f314–f342`: Steady readable hold on live midday dashboard; subtle pulsing dot on live `12:00 PM` curve endpoint.
- **Readable hold:** `f258–f342` = **`84f` (`2.80s`)**.
- **Transition out (`T4`, `f342–f358`, `16f`):** **No cut.** Phone remains spatially locked. Background interpolates `--bg-linen → --bg-night` (`EASE_IN_OUT`); copy ink cross-fades `--ink-dark → --ink-light` (`f344–f354`); Beat 4 headline cross-fades out (`f342–f350`).

---

### Beat 5 — Payoff: Instant Frost Alert
- **Master range:** `[348, 468)` · `120f` (`4.00s`) · **Mount window:** `[342, 476)`
- **On-screen copy:**
  - Headline: **`Alerted before it freezes.`**
  - Phone header updates: `Greenhouse · 02:14 AM` · status pill turns `#E56B38` (`Frost Alert`)
  - Lock/in-app push notification card: **`Bramble · Frost Alert`** / **`Greenhouse hit 35°F · Check vents or cover`** (truthful — user acts; app alerts)
- **Visual & Choreography:**
  - `f352–f364`: New headline rises in `--ink-light` (`EASE_OUT_EXPO`).
  - `f348–f384` (`36f`): Chart scrubber advances monotonically across physically realistic evening drop (cooler air raises relative humidity!):
    - `12:00` (`68°F / 62%`) → `18:00` (`56°F / 68%`) → `23:00` (`42°F / 78%`) → **`02:14 AM` (`35°F / 84%`)**.
    - Frost branch overlay creeps onto outer viewport edges (`f350–f388`, max `12%` depth, `--accent-rime` low opacity).
  - `f382`: Temp curve crosses dashed **`36°F` alert line**. Threshold line flashes once (`#E56B38` glow `opacity: 0.3 → 1.0 → 0.7`, `10f`).
  - `f382–f398`: Push notification banner drops down inside top of `<PhoneMockup />` (`translateY: -110% → 0`, `SPRING_POP`), phone runs `SPRING_BUZZ` (`f382–f394`, peak `±6px`), status dot on small header puck flips `#E56B38`.
  - `f398–f460`: Calm, razor-sharp hold on the alert toast + crossing curve so muted viewers read every word effortlessly. At `f452–f460`, a soft pointer/touch circle approaches the alert card's button (`View`).
- **Readable hold:** Headline **`96f` (`3.20s`)**; Push notification **`62f` (`2.07s`)**.
- **Transition out (`T5`, `f460–f476`, `16f`):** Tap ripple at `f460` expands into a circular iris wipe in `--bg-linen` centered on the notification button (`scale: 0 → 2.6`, `EASE_SHUTTER`), washing frost cleanly off screen.

---

### Beat 6 — Resolution: Caught in Time
- **Master range:** `[468, 546)` · `78f` (`2.60s`) · **Mount window:** `[460, 554)`
- **On-screen copy:**
  - Headline: **`Caught in time.`**
  - Compact reading pill: **`06:45 AM · 44°F · 72%`** with green dot `Above threshold`
- **Visual & Choreography:**
  - `f468–f482`: Warm morning `--bg-linen` fully revealed; soft pale sunlight diagonal sweep (`opacity: 0.12`, `#FFF6DD`) angles across glasshouse lines. Headline rises (`EASE_OUT_EXPO`).
  - `f470–f508`: Minimal botanical seedling SVG gently lifts/unfurls (`rotate: -6° → 0°`, leaf scale `0.94 → 1.0`, `EASE_OUT_EXPO`) with a single dew droplet glinting briefly at `f496–f508`.
  - `f482–f538`: Reading pill holds steady next to/below seedling; subtle vertical tick confirms `35°F → 44°F` morning rise without implying the app heated the greenhouse automatically.
- **Readable hold:** `f482–f538` = **`56f` (`1.87s`)**.
- **Transition out (`T6`, `f538–f554`, `16f`):** Directional lateral slide left (`EASE_IN_OUT`). Beat 6 translates `x: 0 → -120px`, `opacity: 1 → 0`; Beat 7 enters from `+120px → 0`, `opacity: 0 → 1`.

---

### Beat 7 — Value Summary: The Kit
- **Master range:** `[546, 624)` · `78f` (`2.60s`) · **Mount window:** `[538, 632)`
- **On-screen copy:**
  - Headline: **`Every shift, on your phone.`**
  - 3 icon chips (placeholder labels confirmable pre-render): **`Temperature`** · **`Humidity`** · **`Frost Alerts`**
- **Visual & Choreography:**
  - `f546–f558`: Headline settles (`EASE_OUT_EXPO`) alongside simplified **kit silhouette** centered/right on subtle mullion grid (placeholder: 2 sensor pods + compact receiver — **confirm exact SKU hardware count before locking!**).
  - `f548`, `f552`, `f556`: Three rounded chips pop sequentially (`4f` stagger, `SPRING_POP`, fully settled by `f568`): thermometer icon (`#3F8F5F`), droplet icon (`#3A7CA5`), snowflake/bell icon (`#E56B38`).
  - `f568–f614`: Clean static hold on full kit + 3 capabilities.
- **Readable hold:** `f568–f614` = **`46f` (`1.53s`)** (full lockup including last chip).
- **Transition out (`T7`, `f614–f632`, `18f`):** Upward solid panel curtain in `--bg-pine` (`translateY: 100% → 0%`, `EASE_SHUTTER`).

---

### Beat 8 — End Card & Loop Bridge
- **Master range:** `[624, 720)` · `96f` (`3.20s`) · **Mount window:** `[614, 720)`
- **On-screen copy (centered across all aspect ratios):**
  - Wordmark lockup: **`Bramble`** (minimal leaf + signal-arc glyph above/left)
  - Subline: **`Wireless climate sensor kit for home greenhouses`**
  - CTA pill (`#E56B38` fill, `#FFFFFF` text): **`[CTA: e.g. Shop the kit]`**
  - Small URL line below pill: **`[URL placeholder]`**
- **Visual & Choreography:**
  - `f628–f646`: Wordmark + subline rise `+16px → 0`, `opacity: 0 → 1` (`EASE_OUT_EXPO`, mid-wipe).
  - `f638–f650`: CTA pill + URL fade/pop in (`SPRING_POP`). Fully settled at **`f650`**.
  - **Variant A — Social Master (`-social`):** Hold rock-steady `f650–f720` (**`70f` / `2.33s`**). No rewind flash on non-looping players.
  - **Variant B — Homepage Hero Loop (`-hero-loop`):**
    - Static hold `f650–f702` (**`52f` / `1.73s`**).
    - **Loop Bridge (`T8`, `f702–f720`, `18f`):** Lockup fades `opacity: 1 → 0` (`f702–f710`); ground cross-shifts `--bg-pine →` Beat 1 dusk-slate (`f704–f720`); Beat 1's exact `<GreenhouseFrame />`, `42°F`, `02:14 AM`, and headline `Frost hits at 2 AM.` fade in (`f710–f720`, `<1px` transform delta at `f719` vs `f000`).

---

## 5. Code-Renderable Component Manifest

| Component | Spec / Notes | Asset Mode |
|---|---|---|
| `<GreenhouseFrame />` | Clean geometric gable roof + vertical mullions, `1.5px` stroke (`--line-mullion` / light on dark), crisp `viewBox` per layout | Pure SVG |
| `<SensorUnit />` | Matte rounded-square/pebble body (`border-radius: 26%`), minimal vent slots, status LED (`#3F8F5F` normal / `#E56B38` alert) | SVG placeholder — **swap slot** for CAD/PNG render |
| `<PhoneMockup />` | Dark neutral bezel (`#11191D`), `52px` radius at 1080p, OS-agnostic (avoid iOS Dynamic Island unless required) | Pure SVG / DOM |
| `<ClimateChart />` | Deterministic cubic spline dataset (`08:00→06:45`), dual axes scaled visually (no overlapping curves), dashed `36°F` alert threshold | SVG path + `stroke-dashoffset` |
| `<FrostEdges />` | Seeded crystalline polylines (`Mulberry32(20260401)`), clamped to `≤ 12%` edge inset so center stays unobstructed | Procedural SVG/Canvas |
| `<Seedling />` | Minimal 2-leaf curved stem SVG with single animated dew highlight | Pure SVG |

---

## 6. Optional Audio Layer (Not Required for Comprehension)

Keep primary deliverables silent (`-an`). If an unmuted paid-social or launch-keynote cut is requested later, supply a separate `-audio` master using these cues:
- `f000–f084`: subtle airy wind + soft ticking pulse (`-22 dBFS`)
- `f084`: soft glass/ceramic chime as Bramble lands
- `f382`: crisp two-note marimba/woodblock ping synced to frost alert notification (`-14 dBFS`)
- `f468`: warm major triad swell resolving into quiet hold on `f650–f720`

---

## 7. Deliverables & Encoding Spec

| File | Resolution | Spec | Target Size / Notes |
|---|---|---|---|
| `bramble-launch-16x9-master-prores.mov` | `1920×1080` | ProRes 422 HQ, 10-bit, 30 fps CFR, `bt709`, `-an` | Archival master (both `-social` & `-hero-loop` variants) |
| `bramble-launch-16x9-hero-loop-24s-30fps.mp4` | `1920×1080` | H.264 High@L4.1, `yuv420p`, CRF 20–22, `-g 60`, `+faststart`, `-an`, `bt709` | **≤ 3.5 MB** desktop hero |
| `bramble-launch-720p-hero-loop-24s-30fps.mp4` | `1280×720` | Same flags, CRF 22 | **≤ 1.5 MB** mobile hero |
| `bramble-launch-16x9-hero-loop-24s-30fps.webm` | `1920×1080` | VP9/AV1 (`yuv420p`), `-an`, `bt709` | **≤ 2.0 MB** progressive enhancement before MP4 |
| `bramble-launch-9x16-social-24s-30fps.mp4` | `1080×1920` | H.264 High@L4.1, `yuv420p`, CRF 18, `-g 60`, `+faststart`, `bt709` | Reels / TikTok / Shorts (`-an`; add silent AAC only if ad validator requires it) |
| `bramble-launch-4x5-social-24s-30fps.mp4` | `1080×1350` | Same social H.264 spec | Instagram / Meta / LinkedIn feed |
| `bramble-launch-16x9-social-24s-30fps.mp4` | `1920×1080` | Same social H.264 spec | X / YouTube / launch post |
| `bramble-poster-{16x9,9x16,4x5}.{png,webp}` | Matching | Frame `f120` (calm Bramble reveal) lossless PNG + WebP `< 150 KB` | Hero `poster` attr + `prefers-reduced-motion` fallback |
| `bramble-endcard-{16x9,9x16,4x5}.png` | Matching | Frame `f676` (settled CTA card) | Paid social end-frame / thumbnail fallback |
| `bramble-launch-alt-transcript.txt` | Text | Plain-language beat captions & metrics | Screen-reader / `aria-label` / accessibility parity |

**Color-tag FFmpeg flags (required to prevent washed-out pine/linen on Safari & Instagram):**
`-pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart`

**Homepage `<video>` integration contract:**
`autoplay muted loop playsinline preload="metadata" poster="bramble-poster-16x9.webp"` plus CSS/JS swap to static poster image under `@media (prefers-reduced-motion: reduce)`.

### QA Sign-Off Checklist (Run Before Delivery)
- [ ] `ffprobe` confirms **exact 720 frames**, **`24.000s`**, **30/1 CFR**, `yuv420p`, `bt709` tags present.
- [ ] **Loop seam check:** Compare `f719` vs `f000` on `-hero-loop` — zero flash, `<1px` geometry shift.
- [ ] **9:16 chrome overlay test:** Superimpose Reels/TikTok UI mask; confirm zero clipped text or buttons.
- [ ] **Muted phone test:** Watch once at arm's length with audio off — confirm product, frost alert payoff, and CTA all register on first view.
- [ ] **Reduced-motion check:** Poster PNG/WebP renders cleanly without awkward mid-transition crop.
- [ ] **Safari / Chrome color match:** Verify `#17322A` pine and `#F4F1EA` linen match brand hex visually.

---

## 8. Items to Confirm Before Final Render

1. **Hardware silhouette & kit contents:** Supply final CAD/PNGs for `<SensorUnit />` (or approve minimal vector styling) and confirm exact kit count shown in Beat 7 (e.g., 1 vs 2 pods + receiver/hub).
2. **Temperature unit & alert threshold:** US `°F` (`36°F` threshold / `35°F` alert) shown by default — confirm if a `°C` localized render (`2°C` threshold / `1.5°C` alert) is also needed.
3. **Final end-card strings:** Exact CTA label (`Shop the kit`, `Pre-order`, `Learn more`) and display URL (`[URL placeholder]`).
4. **Homepage overlay mode:** Confirm whether the hero video owns all copy (default above) or if HTML text overlays the left side (`heroOverlayKeepClear: true`).
5. **Social `1:1` square (`1080×1080`):** Confirm whether needed in addition to `9:16`, `4:5`, and `16:9`.
