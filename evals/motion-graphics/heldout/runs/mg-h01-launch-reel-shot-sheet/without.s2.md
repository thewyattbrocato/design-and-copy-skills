# Bramble 24-Second Launch Promo — Beat-by-Beat Shot Sheet

## 1. Production Specs & Timeline Convention

| Parameter | Spec |
| --- | --- |
| **Format** | Code-rendered motion video (`fps = 30`, constant frame rate) |
| **Duration** | `24.000 s` exact = **`720` frames** |
| **Frame Convention** | **0-indexed, half-open `[start, end)`** — rendered frames `0` through `719` (`duration = end - start`, `t = frame / 30`) |
| **Playback Context** | Muted-by-default social feeds + looping homepage hero (zero voiceover dependency; 100% readable silently) |
| **Poster / First Frame** | **Frame `0` is fully composed at 100% opacity** (no fade from black) so autoplay starts cleanly and `poster.jpg` matches `f000` with zero flash |
| **Transition Rule** | Every scene cut overlaps symmetrically around `cutFrame`: `tStart = cut - D/2`, `tEnd = cut + D/2` (no gaps, max 2 scenes mounted on any frame) |
| **Determinism** | Every property is a pure function of `frame` (no CSS transitions, `Date.now()`, unseeded randomness, or unawaited font loads) |

> **Placeholders & illustrative values:** All sensor readings (`41°F`, `68°F`, `64% RH`, `35°F` threshold, `33°F`, `52°F / 61% RH`), kit hardware counts, URLs, CTA copy, and brand hex/font tokens are **demo defaults** to swap before final render. Do not ship unconfirmed product specs.

---

## 2. Master Timeline Overview

| Beat | Role | Nominal Slot `[in, out)` | Time (`s`) | Slot Length | Mounted Range `[mountIn, mountOut)` | On-Screen Copy (Muted-First) | Read Hold |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **B1** | Hook (stakes) | `[0, 75)` | `0.00 – 2.50` | `75f` (2.5s) | `[0, 81)` | **Frost hits at 3 a.m.** | `69f` (2.30s) |
| **B2** | Product reveal | `[75, 165)` | `2.50 – 5.50` | `90f` (3.0s) | `[69, 171)` | **Meet Bramble.** / Wireless greenhouse climate sensors. | `51f` (1.70s) |
| **B3** | Temperature | `[165, 255)` | `5.50 – 8.50` | `90f` (3.0s) | `[159, 260)` | **Live temperature.** | `42f` (1.40s) |
| **B4** | Humidity | `[255, 345)` | `8.50 – 11.50` | `90f` (3.0s) | `[250, 352)` | **Humidity at a glance.** | `41f` (1.37s) |
| **B5** | Frost alert (payoff) | `[345, 450)` | `11.50 – 15.00` | `105f` (3.5s) | `[338, 458)` | **Frost alerts on your phone.** + push alert banner | `51f` (1.70s) |
| **B6** | Morning relief | `[450, 540)` | `15.00 – 18.00` | `90f` (3.0s) | `[442, 546)` | **Catch the drop before sunrise.** | `53f` (1.77s) |
| **B7** | Wireless kit system | `[540, 630)` | `18.00 – 21.00` | `90f` (3.0s) | `[534, 636)` | **Wireless. Built for home greenhouses.** + 3 chips | `43f` (1.43s) |
| **B8** | End card / CTA | `[630, 720)` | `21.00 – 24.00` | `90f` (3.0s) | `[624, 720)` | **Watch your greenhouse, not the forecast.** + CTA | `57f` (1.90s)* |

*\*Hero loop variant dissolves `[708, 720)` back to `f000`, giving a `45f` (1.50s) static hold before wrap. Sum check: `75 + 90 + 90 + 90 + 105 + 90 + 90 + 90 = 720f`.*

---

## 3. Transition Schedule

| ID | Cuts | Cut Frame | Overlap Window `[tIn, tOut)` | Duration | Z-Order (Top Layer) | Transition Mechanics |
| --- | --- | --- | --- | --- | --- | --- |
| **T1** | B1 → B2 | `f075` | `[69, 81)` | `12f` (0.40s) | B1 over B2 | Frost glass push-through: B1 scales `1.08 → 2.40`, Gaussian blur `0 → 10px`, opacity `1 → 0` (`easeInCubic`), revealing sharp B2 greenhouse interior scaling `1.06 → 1.00` (`easeOutCubic`). |
| **T2** | B2 → B3 | `f165` | `[159, 171)` | `12f` (0.40s) | B3 over B2 | Signal-ring morph: concentric ring emitted from sensor expands and morphs `border-radius: 50% → 24px` into B3's centered metric card container while B2 background softens (blur `0 → 14px`, opacity `1 → 0.30`). |
| **T3** | B3 → B4 | `f255` | `[250, 260)` | `10f` (0.33s) | Shared card | Pinned card swap: card container stays locked in position; B3 temp content translates `0 → -48px X` and fades `1 → 0` (`easeInCubic`) while B4 humidity content enters `+48px X → 0` and fades `0 → 1` (`easeOutCubic`). Background tints `#EAF2EF → #E3F0F0`. |
| **T4** | B4 → B5 | `f345` | `[338, 352)` | `14f` (0.47s) | B5 over B4 | Temperature plunge + dock: background interpolates `#E3F0F0 → #0E1B24`; frost edge mask creeps inward; metric card scales `1.0 → 0.72` and docks inside phone bezel rising `+60px Y → 0` (spring `snap`). |
| **T5** | B5 → B6 | `f450` | `[442, 458)` | `16f` (0.53s) | B6 over B5 | Golden-hour diagonal light wipe: linear alpha mask angled `112°`, soft feather `80px`, sweeps left-to-right across full frame (`easeInOutCubic`), thawing night slate into warm morning greenhouse light. |
| **T6** | B6 → B7 | `f540` | `[534, 546)` | `12f` (0.40s) | B6 over B7 | Flatten to canvas: B6 scales `1.0 → 0.86`, rounds corners `0 → 24px`, fades `1 → 0` (`easeInCubic`), revealing B7's `#F6F3EC` parchment studio grid beneath. |
| **T7** | B7 → B8 | `f630` | `[624, 636)` | `12f` (0.40s) | B8 over B7 | Lift & dissolve: B7 kit diagram translates `0 → -24px Y` and fades `1 → 0` (`easeInCubic`); B8 end-card lockup scales `0.96 → 1.00` and fades `0 → 1` (`easeOutCubic`). |
| **T_LOOP** | B8 → B1 | `f720` | `[708, 720)` | `12f` (0.40s) | B1 copy over B8 | **Homepage hero loop variant only:** cross-dissolve B8 linearly into a frozen render of `f000` so `<video loop>` wraps seamlessly. Omit on social masters. |

---

## 4. Beat-by-Beat Shot Breakdown

All cues below use **global frame numbers (`f###`)**. Scene-local frame offset in code is `globalFrame - mountIn`.

### B1 — Hook: Cold Night Stakes | Slot `[0, 75)` · Mounted `[0, 81)`
- **Goal:** Stop the scroll muted in under 1 second; establish greenhouse + night frost danger.
- **Visual / Framing:** Dusk-to-blue-hour home greenhouse glasshouse silhouette (`#0E1B24` sky, muted warm plant silhouettes inside glass). Frost crystal SVG mask frames all 4 corners. Floating rounded thermometer chip sits opposite headline (`41°F` demo readout, `tabular-nums`).
- **Frame-by-Frame Action:**
  - `f000`: **Poster state.** Headline **`Frost hits at 3 a.m.`** at `100%` opacity. Frost mask at `35%` corner reach. Chip displays `41°F`.
  - `f000–f069`: Slow camera push-in `scale 1.00 → 1.08` (`easeInOutCubic`). Frost mask creeps `35% → 62%`.
  - Temperature steps (hard swaps, zero roll blur):
    - `f000–f017`: `41°F` (neutral light chip `#F7F9F8` border)
    - `f018–f035`: `38°F`
    - `f036–f053`: `35°F` (border shifts to frost ice `#93C5FD`)
    - `f054–f069`: `33°F` (chip border/accent shifts alert coral `#E05A47`, 2-cycle horizontal nudge `±2px` across `f054–f060`)
  - `f069–f081`: Execute **T1**.
- **Optional SFX (unmuted social only):** Low night wind bed fades in (`-24 dB`), crisp faint ice crackle at `f054`.

### B2 — Reveal: Bramble Wireless Sensor | Slot `[75, 165)` · Mounted `[69, 171)`
- **Goal:** Introduce brand name + category clearly by `t = 5.5s` even if viewers bounce early.
- **Visual / Framing:** Interior greenhouse cedar or aluminum beam, clean daylight-dusk transition feel, potted herbs softly out of focus behind. **Bramble wireless sensor node** mounted cleanly with zero wires visible.
- **Frame-by-Frame Action:**
  - `f069–f081`: Interior settles `scale 1.06 → 1.00` (`easeOutCubic`).
  - `f078–f092`: Headline **`Meet Bramble.`** rises `+20px Y → 0`, opacity `0 → 1` (`easeOutCubic`).
  - `f081–f099`: Wireless signal ring #1 expands from sensor status LED (`scale 0.4 → 2.6`, opacity `0.7 → 0`, `easeOutQuart`).
  - `f093–f107`: Subhead **`Wireless greenhouse climate sensors.`** rises `+14px Y → 0`, opacity `0 → 1` (`easeOutCubic`).
  - `f108–f158`: **Hold.** Subtle floating dust motes drift `≤ 12px` total; ring #2 fires `f115–f133`.
  - `f159–f171`: Ring #3 triggers **T2** into B3.
- **Optional SFX:** Soft warm acoustic chord swell at `f081`; faint clean ping for ring #1.

### B3 — Feature 1: Live Temperature | Slot `[165, 255)` · Mounted `[159, 260)`
- **Goal:** Show live temperature tracking in an instantly legible UI card.
- **Visual / Framing:** Warm sage tint `#EAF2EF` behind a clean white elevated metric card (`border-radius: 24px`). Card contains pill label `TEMP · GREENHOUSE 1` (with green live dot), large numeric readout (`68°F` demo), minimal 24h sparkline, and tiny muted footnote `Target: 55–75°F`.
- **Frame-by-Frame Action:**
  - `f159–f171`: Card lands via **T2** (`scale 0.92 → 1.00`, spring `snap`).
  - `f168–f182`: Headline **`Live temperature.`** rises `+16px Y → 0`, opacity `0 → 1`.
  - `f171–f207`: Sparkline draws left-to-right (`stroke-dashoffset: 100% → 0%`, `easeInOutCubic`); numeric value counts `61°F → 68°F` (`Math.round`, `tabular-nums`).
  - `f208–f249`: **Hold.** Live indicator dot pulses opacity `1.0 → 0.35 → 1.0` once (`24f` cycle).
  - `f250–f260`: Execute **T3** (card shell remains pinned).
- **Optional SFX:** Gentle UI tick on settle at `f207`.

### B4 — Feature 2: Humidity Balance | Slot `[255, 345)` · Mounted `[250, 352)`
- **Goal:** Prove humidity monitoring without jarring cut—card morph communicates one unified app.
- **Visual / Framing:** Same pinned card geometry over mist-teal background `#E3F0F0`. Faint translucent glass-droplet texture hugs outer frame corners and gradually clears. Card contains `HUMIDITY · GREENHOUSE 1`, droplet glyph, large `64%` (`RH`), semicircular arc gauge, and status chip `Balanced`.
- **Frame-by-Frame Action:**
  - `f250–f260`: Content slides in via **T3**. Headline swaps to **`Humidity at a glance.`** (`+12px Y → 0`, `10f`).
  - `f260–f296`: Arc gauge sweeps `0% → 64%` (`easeOutCubic`); numeric readout interpolates `48% → 64%` (`tabular-nums`). Corner condensation opacity fades `0.55 → 0.18`.
  - `f297–f337`: **Hold.** `Balanced` pill sits steady in botanical green `#2F6F4E`.
  - `f338–f352`: Execute **T4** (cool night plunge + card docks into phone).
- **Optional SFX:** Soft airy water-mist sweep `f260–f280`.

### B5 — Feature 3 (Hero Payoff): Frost Alert on Phone | Slot `[345, 450)` · Mounted `[338, 458)`
- **Goal:** Deliver the emotional payoff—the alert reaches your phone *before* plants freeze.
- **Visual / Framing:** Deep slate night backdrop `#0E1B24` with subtle creeping ice corners. Minimalist brand-neutral smartphone frame holds the docked Bramble temperature curve plunging beneath a dashed threshold line labeled `Frost alert · 35°F`.
- **Frame-by-Frame Action:**
  - `f338–f352`: Phone bezel settles into frame via **T4** (spring `snap`).
  - `f352–f381`: Curve animates downward across threshold:
    - `f352–f363`: `39°F → 37°F` (line neutral ice)
    - `f364–f375`: `36°F → 35°F` (crosses dashed line at `f374`)
    - `f376–f381`: `33°F` (sub-threshold segment switches to alert coral `#E05A47`)
  - `f372–f386`: Headline **`Frost alerts on your phone.`** fades up (`+16px Y → 0`, high-contrast `#F7F9F8`).
  - `f376–f390`: **Notification drop.** Banner slides from top edge inside phone screen (`-72px Y → 0`, spring `snap`) displaying:
    - App title: `Bramble · Now`
    - Primary: **`Frost Alert: 33°F in Greenhouse 1`**
    - Secondary: `Below 35°F threshold`
    - Simultaneously emit **1 visual haptic ripple ring** from phone bezel (`scale 1.00 → 1.12`, opacity `0.50 → 0`, `18f`, `easeOutQuart`) so muted viewers "feel" the alert buzz.
  - `f391–f441`: **Long hold (`1.70s`)** — completely steady except `±1.5%` ambient frost shimmer.
  - `f442–f458`: Execute **T5** (diagonal sunrise wipe).
- **Optional SFX:** Crisp two-note alert chime at `f376` (not piercing; muted-safe).

### B6 — Outcome: Morning Relief | Slot `[450, 540)` · Mounted `[442, 546)`
- **Goal:** Emotional release from dread to calm control.
- **Visual / Framing:** Warm sunrise greenhouse scene (`#F2B866` light shaft across healthy seedlings/herbs). Residual corner frost melts away. Clean floating status pill displays checkmark + **`52°F · 61% RH · All clear`**.
- **Frame-by-Frame Action:**
  - `f442–f458`: Scene sweeps in via **T5**; frost crystal overlay melts (`opacity 1.0 → 0.0`, `f458–f476`).
  - `f464–f480`: Floating status pill enters (`+16px Y → 0`, opacity `0 → 1`); checkmark SVG draws (`stroke-dashoffset`).
  - `f466–f480`: Headline **`Catch the drop before sunrise.`** rises (`+16px Y → 0`, opacity `0 → 1`).
  - `f481–f533`: **Hold.** Warm sun-ray gradient drifts subtly `+28px X` across glass panes.
  - `f534–f546`: Execute **T6**.
- **Optional SFX:** Warm guitar/synth pad resolves to major chord at `f450`.

### B7 — Kit System Overview | Slot `[540, 630)` · Mounted `[534, 636)`
- **Goal:** Show what the kit actually connects without inventing specs—clean system diagram.
- **Visual / Framing:** Light parchment studio canvas `#F6F3EC` with ultra-subtle dot grid (`4%` opacity). Isometric/flat diagram: **Sensor node(s)** (`[Confirm qty per kit]`) → *(dashed animated wireless arc; insert `[Hub/Bridge]` if required by final hardware)* → **Phone dashboard preview**.
- **Frame-by-Frame Action:**
  - `f534–f546`: Parchment canvas reveals via **T6**.
  - `f546–f574`: Staggered kit assembly (`6f` stagger, spring `snap`):
    - `f546`: Sensor node(s) pop (`scale 0.88 → 1.00`, opacity `0 → 1`)
    - `f552`: `[Optional hub/gateway]` slot pops if applicable (otherwise widen sensor-to-phone arc)
    - `f558`: Phone preview pops
    - `f564–f582`: Dashed wireless arc draws left-to-right (`stroke-dashoffset`)
  - `f550–f564`: Headline **`Wireless. Built for home greenhouses.`** rises (`+16px Y → 0`).
  - `f566–f580`: Three compact pill chips stagger in (`4f` apart): `Temperature` · `Humidity` · `Frost alerts` (14px clean outline icons).
  - `f581–f623`: **Hold.** Signal dot loops along wireless arc at `1 cycle / 30f`.
  - `f624–f636`: Execute **T7**.
- **Optional SFX:** Three faint woody/plucked ticks aligned to `f546 / f552 / f558`.

### B8 — End Card / CTA | Slot `[630, 720)` · Mounted `[624, 720)`
- **Goal:** Clean brand recall + clear next step on social; seamless loop exit on homepage hero.
- **Visual / Framing:** Centered parchment canvas `#F6F3EC` (dark variant optional if matching hero theme). **Bramble mark + wordmark**, tagline **`Watch your greenhouse, not the forecast.`**, primary pill button **`[CTA — e.g., Shop the Kit]`**, subtle URL **`[bramble-url]`**.
  - *Homepage hero variant:* Omit baked-in CTA button and URL if HTML page overlays interactive hero CTA elements; retain lockup + tagline centered or left-aligned inside safe grid.
- **Frame-by-Frame Action:**
  - `f624–f636`: Lockup fades/scales in via **T7** (`0.96 → 1.00`).
  - `f642–f656`: Tagline rises (`+14px Y → 0`, opacity `0 → 1`).
  - `f648–f662`: Social CTA button + URL rise (`+12px Y → 0`, opacity `0 → 1`).
  - `f663–f719`: **Static hold** (`57f` = `1.90s` on social). Optional single diagonal button sheen pass `f680–f696` (`opacity 0.25`).
  - **`f708–f719` (Hero Loop Variant only):** Execute **T_LOOP** cross-dissolve directly into `f000`.
- **Optional SFX:** Soft tail decay to silence at `f710` (avoid sudden cut at `f719` for looping audio).

---

## 5. Design Tokens & Motion Constants

```ts
export const TIMELINE = {
  fps: 30,
  totalFrames: 720, // 24.000s exact, frames 0..719 inclusive
  beats: {
    b1: { slot: [0, 75],     mount: [0, 81]   },
    b2: { slot: [75, 165],   mount: [69, 171] },
    b3: { slot: [165, 255],  mount: [159, 260]},
    b4: { slot: [255, 345],  mount: [250, 352]},
    b5: { slot: [345, 450],  mount: [338, 458]},
    b6: { slot: [450, 540],  mount: [442, 546]},
    b7: { slot: [540, 630],  mount: [534, 636]},
    b8: { slot: [630, 720],  mount: [624, 720]},
  },
  transitions: {
    t1:    { cut: 75,  range: [69, 81],   frames: 12 },
    t2:    { cut: 165, range: [159, 171], frames: 12 },
    t3:    { cut: 255, range: [250, 260], frames: 10 },
    t4:    { cut: 345, range: [338, 352], frames: 14 },
    t5:    { cut: 450, range: [442, 458], frames: 16 },
    t6:    { cut: 540, range: [534, 546], frames: 12 },
    t7:    { cut: 630, range: [624, 636], frames: 12 },
    tLoop: { cut: 720, range: [708, 720], frames: 12 }, // hero loop only
  },
  springSnap: { mass: 1, stiffness: 320, damping: 24 },
  easings: {
    in:    "cubic-bezier(0.32, 0, 0.67, 0)",    // easeInCubic
    out:   "cubic-bezier(0.33, 1, 0.68, 1)",    // easeOutCubic
    outQ:  "cubic-bezier(0.25, 1, 0.5, 1)",     // easeOutQuart (rings/ripples)
    inOut: "cubic-bezier(0.65, 0, 0.35, 1)",    // easeInOutCubic
  },
} as const;
```

- **Suggested Palette *(replace with official Bramble tokens)*:**
  - Night / Frost BG `#0E1B24` · Ice Accent `#93C5FD` · Alert Coral `#E05A47`
  - Botanical Green `#2F6F4E` · Sage BG `#EAF2EF` · Mist BG `#E3F0F0`
  - Parchment BG `#F6F3EC` · Sunrise Gold `#F2B866`
  - Ink Dark `#14211C` · Ink Muted `#4A5D55` · Ink Light `#F7F9F8`
  - Contrast gate: all text/background pairs must stay `≥ 4.5:1` WCAG AA.
- **Typography Rules:**
  - Display sans (e.g., Inter / Plus Jakarta Sans / DM Sans, weight `600–700`, tracking `-0.02em`).
  - **`font-variant-numeric: tabular-nums`** mandatory on every numeric temperature, humidity, and timestamp readout to stop frame-to-frame horizontal jitter.
  - Minimum font sizes at native export resolution:

| Aspect | Headline | Subhead / Banner | Chip / Footnote |
| --- | --- | --- | --- |
| `16:9` (`1920×1080`) | `72–88 px` | `32–38 px` | `22–26 px` |
| `1:1` (`1080×1080`) | `58–68 px` | `28–32 px` | `20–24 px` |
| `4:5` (`1080×1350`) | `64–76 px` | `30–34 px` | `22–26 px` |
| `9:16` (`1080×1920`) | `68–80 px` | `32–38 px` | `24–28 px` |

---

## 6. Responsive Layout & Safe Zones (Single Parametric Composition)

Do **not** center-crop one `16:9` render into vertical formats; reflow the two primary slots (`copySlot`, `visualSlot`) from one shared scene graph:

| Aspect Ratio | Canvas (`W×H`) | Safe Margins (`T / R / B / L`) | Layout Strategy |
| --- | --- | --- | --- |
| **`9:16`** (Reels / TikTok / Shorts) | `1080×1920` | `250 / 160 / 380 / 72 px` | Vertical stack: headline upper third, hero sensor/phone/kit centered, chips/status lower middle (above caption bar). |
| **`4:5`** (IG / LinkedIn / Meta feed + mobile hero) | `1080×1350` | `96 / 72 / 120 / 72 px` | Centered vertical stack; compact margin between headline and visual. |
| **`1:1`** (Square feed / X / carousels) | `1080×1080` | `80 / 80 / 80 / 80 px` | Tight vertical stack; reduce phone bezel height ~12% so chips never crowd. |
| **`16:9`** (Homepage hero desktop) | `1920×1080` | `96 / 120 / 140 / 120 px` | **Horizontal 2-column split:** copy left (cols 1–5), sensor/card/phone/kit right (cols 7–12). Reserve bottom/left breathing room if HTML overlays site CTA. |

---

## 7. Deliverables Matrix

| Deliverable | Dimensions | Codec / Container | Bitrate / Target Size | Audio | Special Flags |
| --- | --- | --- | --- | --- | --- |
| **Masters (archival, all 4 ratios)** | Native | ProRes 422 HQ `.mov` *(or H.264 CRF 14 fallback)* | Uncapped | Optional stem sep | `30fps` CFR, `bt709` |
| **Hero Loop — Primary** (`16:9`) | `1920×1080` | VP9 `.webm` (`libvpx-vp9`, CRF `32–34`, 2-pass) *(or SVT-AV1 CRF `30–34`)* | **≤ 3.5 MB** | **None (`-an`)** | Uses `T_LOOP`; omit baked CTA if HTML overlaid |
| **Hero Loop — Fallback** (`16:9`) | `1920×1080` | H.264 High `.mp4` (`yuv420p`, CRF `22–24`) | **≤ 5.0 MB** | **None (`-an`)** | `-movflags +faststart -g 60 -sc_threshold 0 -an` |
| **Hero Loop — Mobile** (`4:5` or `16:9` 720p) | `1080×1350` / `1280×720` | WebM + H.264 `.mp4` | **≤ 2.0–2.5 MB** | **None (`-an`)** | Same loop seam + faststart |
| **Hero Poster & Reduced-Motion Still** | `1920×1080` + `1080×1350` | `.webp` + `.jpg` fallback | **≤ 200 KB** | — | Captured from `f000` (zero jump into playback); swap to `f663` if static page expects branded lockup |
| **Social Feed — `9:16`, `4:5`, `1:1`** | Native | H.264 High `.mp4` (`yuv420p`, CRF `18–20` or `8–12 Mbps` 2-pass) | ~`20–35 MB` max | **Silent** + optional **SFX mix** (`AAC-LC`, `48 kHz`, `192 kbps`, `-14 LUFS`, `≤ -1.0 dBTP`) | `-r 30 -g 60 -movflags +faststart`, explicit Rec.709 color tags |
| **Platform Cover Stills** | `1080×1920`, `1080×1350`, `1080×1080` | `.jpg` / `.png` | — | — | Export **`f000`** (hook) and **`f415`** (phone frost alert payoff) |
| **Accessibility Captions** | — | `.vtt` + `.srt` | — | — | Descriptive captions mirroring on-screen text/alert cues for screen readers & unmuted feeds |

- **Color Tagging (mandatory for Chromium/Canvas → FFmpeg exports to prevent QuickTime gamma washout):**
  `-color_primaries bt709 -color_trc bt709 -colorspace bt709`
- **Homepage `<video>` integration flags:**
  `autoplay muted loop playsinline preload="metadata" poster="bramble-launch-poster_16x9_1920x1080.webp"` + swap to static `<img>` under `@media (prefers-reduced-motion: reduce)`.
- **File Naming Pattern:**
  `bramble-launch_{variant}_{aspect}_{WxH}_{fps}fps_{audio}_{v#}.{ext}`
  Example: `bramble-launch_social_9x16_1080x1920_30fps_silent_v1.mp4`

---

## 8. Confirm Before Build & Final QA Gates

**Inputs to confirm before final export:**
1. Brand assets: official Bramble logo/SVG mark, font files, exact hex palette, and product renders/photos (sensor node + whether a hub/bridge is part of the kit).
2. Kit copy & UI values: sensor quantity shown in B7, default frost-alert threshold (`35°F` vs `°C` market toggle), CTA label, and final destination URL.
3. Optional audio pass: confirm whether marketing wants the unmuted SFX/music social variant alongside the silent exports.

**Pass/Fail Engineering QA Checklist:**
- [ ] `ffprobe` confirms `r_frame_rate=30/1`, `nb_frames=720`, `duration=24.000000` on every export.
- [ ] `f000` renders headline, greenhouse silhouette, frost corners, and `41°F` chip at 100% opacity with webfonts loaded (`document.fonts.ready`).
- [ ] `bt709` metadata matches across Safari, Chrome, and QuickTime (no lifted blacks on `#0E1B24`).
- [ ] Zero horizontal digit jitter during numeric ramps (`tabular-nums` verified at 100% zoom).
- [ ] Safe-zone overlay pass on `9:16`, `4:5`, `1:1`, and `16:9` shows zero clipped text or cropped icons; readable at `375px` mobile preview width.
- [ ] Hero loop wrap check (`f715..f719 → f000..f005`) plays continuously with zero visible flash.
- [ ] Hero file budgets met (`≤ 3.5 MB` WebM, `≤ 5 MB` MP4, `≤ 200 KB` poster) and `-an` confirmed (`0` audio streams on hero files).
- [ ] All `[placeholder]` strings and illustrative thresholds replaced or signed off by product/brand.
