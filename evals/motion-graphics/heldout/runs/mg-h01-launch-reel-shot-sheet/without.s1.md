# Bramble — 24s Launch Promo Shot Sheet (30 fps, Code-Rendered)

Built for **silent-by-default playback** (social feeds + homepage hero) and deterministic frame-by-frame code rendering (Remotion / Motion Canvas / WebGL / headless Chromium). All intervals use **half-open 0-indexed frame ranges `[start, end)`** where `frame 0 = 00:00.00`, `frame 719 = 00:23.97`, and total output is **exactly 720 frames**.

> **Placeholder & Honesty Guardrail:** No unverified product specs (price, battery life, wireless range, accuracy, IP rating, ratings, or "instant" latency) are baked in. Brand tokens, hardware assets, app UI visuals, and numeric readings below are **illustrative defaults** flagged for swap/confirmation in Section 8.

---

## 1. Master Spec

| Parameter | Spec |
| :--- | :--- |
| Duration | `24.00 s` exact |
| Frame rate | `30 fps` CFR (`0`–`719`, **720 frames total**) |
| Rhythm / cut grid | `120 BPM` (`1 beat = 15 frames / 0.50 s`; `1 bar = 60 frames / 2.00 s`; `12 bars` total). Calm half-time feel (`60 BPM` visual pulse) |
| Primary playback | **Muted by default** — every beat must communicate with audio off |
| Aspect ratios | **16:9** (`1920×1080` hero clean + captioned), **9:16** (`1080×1920` Reels/TikTok/Shorts), **4:5** (`1080×1350` social feed); optional **1:1** (`1080×1080`) derived from 4:5 |
| Color space | Render in sRGB; encode tagged **`bt709`**, limited TV range, `yuv420p` |
| Poster frame | Frame `0` (already composed at 100% — **never fade in from black**) |
| Layer contract | Pure function of `(frame, config)` — zero wall-clock CSS transitions, zero `Math.random()` |

---

## 2. Design Tokens & Motion Primitives

### Default Color Tokens *(swap with final Bramble brand guide)*

| Token | Hex | Role |
| :--- | :--- | :--- |
| `NIGHT_BG` | `#0F1F2E` | Beats 1 & 4 pre-dawn/night greenhouse base |
| `SLATE_BOTANICAL` | `#1A2E2A` | Beat 3 cool greenhouse backdrop under phone UI |
| `FROST_ICE` | `#9CE5F5` | Frost crystal mask, edge pulse, chill state |
| `AMBER_GROW` | `#F4B860` | Night grow-light warmth, sunrise rays, active accent |
| `SAGE_LEAF` | `#5DA372` | Healthy plants, "Safe" status pill (always paired with icon + text) |
| `ALERT_CORAL` | `#FF6B57` | Frost alert badge / threshold line breach (paired with snowflake icon + text) |
| `CREAM_CANVAS` | `#F6F3EC` | Beats 6 & 7 studio background |
| `INK_DARK` | `#15201D` | Primary copy on light surfaces (`>= 13:1` contrast) |
| `INK_LIGHT` | `#F8F9F7` | Primary copy on dark scrims (`>= 10:1` contrast) |

**Contrast rule:** All display captions on photography/video sit over a directional linear scrim (`rgba(15, 31, 46, 0.72)` → `transparent`) or frosted panel. Targets: `>= 4.5:1` for UI/body text, `>= 3:1` for display headlines. Never signal frost/safe status by color alone — always pair color with **icon + label**.

### Typography Scale Roles *(reference width `1080 px`; scale proportionally by canvas width)*

- **Display Headline:** Sans or warm grotesk, `600–700`, `72–84 px`, line-height `1.05`, tracking `-0.02em`, max 2 lines.
- **UI Numerals (temp/humidity):** `font-variant-numeric: tabular-nums` **required** (prevents horizontal jitter while numbers tick down).
- **Subhead / Pills / Banner Body:** `500`, `30–38 px`, line-height `1.2`.
- **Micro-label (`Illustrative UI`):** `500`, `20–22 px`, `70%` opacity.

### Named Motion Curves

| Name | Curve / Spring | Use |
| :--- | :--- | :--- |
| `EASE_OUT_EXPO` | `cubic-bezier(0.16, 1, 0.3, 1)` | Headline settles, card entrances, lockup rise |
| `EASE_IN_OUT_CUBIC` | `cubic-bezier(0.65, 0, 0.35, 1)` | Camera pushes, color shifts, wipes, layout reflow |
| `EASE_IN_CUBIC` | `cubic-bezier(0.32, 0, 0.67, 0)` | Clean exits before transition windows |
| `LINEAR` | `linear` | Ambient drift, frost creep, sparkline trace, dust motes |
| `SPRING_UI` | `stiffness: 320, damping: 26, mass: 0.9` | Phone notification banner drop, feature pills |
| `SPRING_SETTLE` | `stiffness: 180, damping: 22, mass: 1.0` | Micro device tilt rebound, product settle |

### Global Z-Order Stack

`z0` Background / environment → `z1` Midground plants / greenhouse glass → `z2` Atmosphere (frost shader, dew, sunbeams, seeded dust) → `z3` Product / kit (`KitGroup` persists across B6–B7) → `z4` Phone / UI overlay → `z5` Directional contrast scrim → `z6` Burned-in kinetic captions *(omitted in `hero_16x9_loop_clean`)* → `z7` Logo / CTA / `Illustrative UI` tag.

---

## 3. Master Timeline & Overlap Map

Every transition overlaps the **final `12–15 frames`** of the outgoing beat so the incoming beat owns full screen cleanly on its downbeat. Captions exit *before* transition overlap begins (except B1, which clears with T1).

```text
00s      03s      06s         10s           14.5s    17.5s    20.5s      24s
|---B1---|---B2---|-----B3----|------B4------|---B5---|---B6---|----B7----|
[0, 90)  [90,180) [180,300)   [300,435)      [435,525)[525,615)[615,720)
       \/       \/          \/             \/       \/       \/
     T1[78,90) T2[168,180) T3[286,300)   T4[420,435)T5[513,525)T6[603,615)
```

| Beat | Timeline Slot | Mounted Window | Dur (Beat / Mounted) | Transition Out | On-Screen Copy (Social / Captioned) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **B1** Hook | `[0, 90)` `00:00.00–00:03.00` | `[0, 90)` | `90 f / 90 f` | `T1 [78, 90)` 12 f | `Frost sneaks in overnight.` |
| **B2** Reveal | `[90, 180)` `00:03.00–00:06.00` | `[78, 180)` | `90 f / 102 f` | `T2 [168, 180)` 12 f | `Meet Bramble.` + `Wireless greenhouse climate sensors.` |
| **B3** Live UI | `[180, 300)` `00:06.00–00:10.00` | `[168, 300)` | `120 f / 132 f` | `T3 [286, 300)` 14 f | `Track temp & humidity live.` |
| **B4** Alert | `[300, 435)` `00:10.00–00:14.50` | `[286, 435)` | `135 f / 149 f` | `T4 [420, 435)` 15 f | `Frost alerts on your phone.` |
| **B5** Calm | `[435, 525)` `00:14.50–00:17.50` | `[420, 525)` | `90 f / 105 f` | `T5 [513, 525)` 12 f | `Protected greens. Calm mornings.` |
| **B6** Kit | `[525, 615)` `00:17.50–00:20.50` | `[513, 615)`* | `90 f / 102 f` | `T6 [603, 615)` 12 f | `Simple wireless greenhouse kit.` + 3 pills |
| **B7** End Card | `[615, 720)` `00:20.50–00:24.00` | `[603, 720)` | `105 f / 117 f` | Loop override `[702, 720)`** | Wordmark + descriptor + `[CTA]` + `[URL]` |

*\*`KitGroup` stays mounted continuously across `[513, 720)` to prevent any pop or double-render during T6.*  
*\*\*Loop override applies **only** to `hero_16x9_loop_clean`.*

---

## 4. Detailed Shot Sheet

### Beat 1 — Hook: The Unseen Drop
- **Slot / Mounted:** `[0, 90)` (`00:00.00–00:03.00`), 90 frames
- **Job:** Stop the scroll on Frame `0` with immediate dusk-vs-frost tension.
- **Visual & Camera Keyframes:**
  - `f=0` (**poster frame**): Fully lit night greenhouse interior (`NIGHT_BG` exterior, warm `AMBER_GROW` bounce on potted seedlings), glass frost border already seeded at `22%` inward spread so Frame `0` reads as cold immediately.
  - `[0, 90)`: Slow dolly push `scale 1.00 → 1.08` (`LINEAR`), subtle seeded frost crystal growth `22% → 58%` (`EASE_IN_OUT_CUBIC`, `SEED_FROST`).
  - `[0, 75)`: Diegetic minimal temperature pill (bottom-right of greenhouse glass, `tabular-nums`, illustrative) ticks `42°F → 36°F` (`LINEAR` interpolation, `Math.round` per frame). Thin downward triangle icon tinted `FROST_ICE`.
- **On-Screen Copy (`social` / `captioned`):**
  - Headline: **`Frost sneaks in overnight.`**
  - **Frame `0` visibility:** `opacity: 1.0` immediately (never `0` at start!), subtle micro-settle `y: 10 → 0 px` over `[0, 14)` (`EASE_OUT_EXPO`). Holds static `[14, 72)` (`1.93 s`). Fades/slides up with T1 `[72, 78)` (`EASE_IN_CUBIC`, `opacity 1 → 0`, `y: 0 → -12 px`).
- **Transition Out — `T1 [78, 90)` (12 f, `0.40 s`):** Camera push accelerates (`scale 1.08 → 1.24`, `EASE_IN_CUBIC`) toward the bench mount point with `blur 0 → 10 px` while B2 scales in from `0.94 → 1.00` (`blur 10 → 0 px`, `opacity 0 → 1`, `EASE_OUT_EXPO`).
- **Layout Notes:** `9:16` stacks glass pane edge-to-edge with headline at top third (`y≈260 px`). `4:5` places headline upper-left. `16:9 hero_clean` hides headline and leaves left 40% darker/calmer for web page H1 overlay.

---

### Beat 2 — Reveal: Meet Bramble
- **Slot / Mounted:** `[90, 180)` (`00:03.00–00:06.00`) | Mounted `[78, 180)` (102 frames)
- **Job:** Introduce the wireless sensor kit directly inside the greenhouse — zero cords, zero clutter.
- **Visual & Camera Keyframes:**
  - `[90, 180)`: Close 3/4 hero shot of primary Bramble sensor node (`[PRODUCT ASSET]`) mounted beside leafy greens — emphasize **no power cord**. Slow lateral parallax drift (`x: -10 → +10 px`, `LINEAR`). Soft background rack focus shows a subtle secondary node only if confirmed in kit (`[CONFIRM KIT CONTENTS]`).
  - `[120, 156)`: **Single wireless pulse cue** — 2 concentric rounded-stroke rings (`FROST_ICE`, `2 px`, `opacity 0.7 → 0`) radiate cleanly outward from the sensor top edge (`scale 0.8 → 2.6`, staggered `10 f`, `EASE_OUT_EXPO`), drifting softly toward an off-screen home direction.
- **On-Screen Copy (`social` / `captioned`):**
  - Headline: **`Meet Bramble.`** — enters `[92, 106)` (`y: 16 → 0`, `opacity 0 → 1`, `EASE_OUT_EXPO`).
  - Subhead: **`Wireless greenhouse climate sensors.`** — enters `[102, 114)`.
  - Both hold completely still `[114, 160)` (`1.53 s` full hold; headline visible `2.27 s`), exit `[160, 168)` (`opacity 1 → 0`, `EASE_IN_CUBIC`).
- **Transition Out — `T2 [168, 180)` (12 f, `0.40 s`):** Third signal ring scales rapidly (`0.6 → 22.0`, `EASE_IN_OUT_CUBIC`) acting as an **expanding radial clip-path wipe** that reveals B3's `SLATE_BOTANICAL` dashboard backdrop and centered phone shell directly out of the ring center.
- **Layout Notes:** Keep sensor centered inside safe box on all ratios; on `16:9` place sensor at right-center (`x≈60%`) so copy occupies left third (`x≈8–42%`).

---

### Beat 3 — Live Readings: Temperature & Humidity
- **Slot / Mounted:** `[180, 300)` (`00:06.00–00:10.00`) | Mounted `[168, 300)` (132 frames)
- **Job:** Make everyday monitoring concrete and instantly scannable on a phone screen.
- **Visual & Camera Keyframes:**
  - Background: Blurred greenhouse interior over `SLATE_BOTANICAL` scrim (`blur 14 px`).
  - Phone frame (`[APP UI — confirm visual system]`): Centered prominent device silhouette; enters slight lift `y: 28 → 0` (`[176, 198)`, `EASE_OUT_EXPO`).
  - **Metric Card 1 — Temperature (`[188, 224)`):** Spring-in (`SPRING_UI`). Shows thermometer icon + label `Temperature` + illustrative reading **`41°F`** (`tabular-nums`) + 12h mini sparkline tracing smoothly left-to-right (`stroke-dashoffset`, `LINEAR`, `[194, 240)`). Dotted horizontal line marks configurable threshold **`Frost alert · 36°F`**.
  - **Metric Card 2 — Humidity (`[204, 240)`):** Spring-in (`SPRING_UI`). Shows droplet icon + label `Humidity` + illustrative reading **`68% RH`** (`tabular-nums`) + soft sage curve.
  - **Build tension (`[248, 300)`):** Both cards hold legible while temperature ticks smoothly `41°F → 38°F → 36°F` (`f=265`, `f=282`, `f=298`) and the sparkline tip approaches the `36°F` dashed threshold line.
  - Micro-label pinned below phone (small, muted): `Illustrative UI`.
- **On-Screen Copy (`social` / `captioned`):**
  - Headline: **`Track temp & humidity live.`** — enters `[184, 198)` (`EASE_OUT_EXPO`), holds `[198, 278)` (**`2.67 s`**), exits `[278, 286)` (`EASE_IN_CUBIC`).
- **Transition Out — `T3 [286, 300)` (14 f, `0.47 s`):** Background ambient shifts `SLATE_BOTANICAL → NIGHT_BG` (`EASE_IN_OUT_CUBIC`); phone scales `1.00 → 1.08` and cross-morphs from open dashboard card view into dark lock-screen framing right as the sparkline tip touches `36°F` at `f=298`.
- **Layout Notes:** `9:16` places headline cleanly above phone (`y≈260 px`), phone fills central vertical band (`height ≈ 54%` of canvas, `Illustrative UI` above bottom safe zone). `16:9` puts phone on right-center (`x≈62%`), headline stacked left. `16:9 hero_clean` omits headline, shows phone + diegetic metrics cleanly.

---

### Beat 4 — Payoff: Frost Alert on Your Phone
- **Slot / Mounted:** `[300, 435)` (`00:10.00–00:14.50`) | Mounted `[286, 435)` (149 frames)
- **Job:** Deliver the single highest-value moment — impossible to miss even muted from arm's length.
- **Visual & Camera Keyframes:**
  - Background: Pre-dawn `NIGHT_BG` greenhouse glass with soft condensation bokeh (`SEED_DEW`).
  - Phone lock screen settles at center (`scale 1.08 → 1.00` by `f=312`). Time display muted (e.g., `4:18 AM` illustrative).
  - **`f=306` — Hero Frost Alert Notification Drop:** Banner slides down from top of lock screen (`SPRING_UI`) with a subtle tactile phone micro-tilt (`-1.5° → 0°`, `SPRING_SETTLE`, `[306, 326)`).
    - Banner content (`[CONFIRM ALERT COPY]`): Snowflake-thermometer badge (`ALERT_CORAL` tint + crisp white glyph) · Title: **`Frost alert · Greenhouse`** · Body: **`35°F — below your 36°F limit`** *(illustrative values)*.
  - **`[308, 344)` — Single Visual "Ring" Substitute (for muted feeds):** One soft translucent perimeter glow halo (`FROST_ICE` + `ALERT_CORAL` dual-stop, `opacity 0.65 → 0`, `scale 0.96 → 1.18`, `EASE_OUT_EXPO`) expands once behind the phone frame — visually communicates vibration/ping with zero sound.
  - **`[322, 360)`:** Optional subtle tap highlight ripple at `[360, 376)` on the banner — **stays strictly honest to a sensor kit**: opens compact alert readout card (`35°F · Trending down`), **no heater/vent auto-control implied**. Wait: hold calm readable alert state `[322, 418)` (**`3.20 s`**!).
- **On-Screen Copy (`social` / `captioned`):**
  - Headline: **`Frost alerts on your phone.`** — enters `[302, 316)` (`EASE_OUT_EXPO`), holds `[316, 412)` (**`3.20 s`**), exits `[412, 420)` (`EASE_IN_CUBIC`).
  - Micro-label: `Illustrative UI`.
- **Transition Out — `T4 [420, 435)` (15 f, `0.50 s`):** **Dawn-break feathered wipe** — soft linear mask sweeps bottom-to-top (`angle -8°`, feather `180 px`, `EASE_IN_OUT_CUBIC`), melting frost edges and flooding warm sunrise light of B5 over the pre-dawn phone screen.
- **Layout Notes:** Alert banner must remain **>= 110% of normal visual scale** (oversized UI legibility for mobile feed viewing). On `9:16`, keep phone + right edge completely left of `x = 930 px` so TikTok/Reels icons never obscure the banner.

---

### Beat 5 — Resolution: Morning Calm
- **Slot / Mounted:** `[435, 525)` (`00:14.50–00:17.50`) | Mounted `[420, 525)` (105 frames)
- **Job:** Connect sensor alerts back to the emotional outcome — healthy, protected plants at sunrise.
- **Visual & Camera Keyframes:**
  - Bright golden-hour greenhouse interior: angled warm sunbeams (`AMBER_GROW` soft additive gradient bars drifting slowly right `+24 px`, `LINEAR`), dew beading on healthy foliage (`SEED_DEW`), soft dust motes (`SEED_DUST`).
  - Bramble sensor rests calmly in midground lower-third (`f=435–525`, gentle zoom out `scale 1.04 → 1.00`, `EASE_OUT_EXPO`).
  - `[450, 513)`: Subtle frosted-glass corner status pill (top-right inside safe area): green check icon (`SAGE_LEAF`) + **`54°F · 62% RH · Safe`** *(illustrative values, `tabular-nums`)*.
- **On-Screen Copy (`social` / `captioned`):**
  - Headline: **`Protected greens. Calm mornings.`** — enters `[439, 453)` (`EASE_OUT_EXPO`), holds `[453, 505)` (`1.73 s` full hold; visible `2.47 s`), exits `[505, 513)` (`EASE_IN_CUBIC`).
- **Transition Out — `T5 [513, 525)` (12 f, `0.40 s`):** Smooth vertical matte dissolve + slight upward drift (`y: 0 → -20 px`, `opacity 1 → 0`) directly onto B6's clean `CREAM_CANVAS` (`#F6F3EC`) studio surface.
- **Layout Notes:** Ensure directional scrim behind white/cream headline (or switch to `INK_DARK` on a soft cream translucent wash if sunrise highlights are bright) so contrast holds `>= 4.5:1`.

---

### Beat 6 — Product Lineup: What's in the Kit
- **Slot / Mounted:** `[525, 615)` (`00:17.50–00:20.50`) | Mounted `[513, 615)` (`KitGroup` persists through `720`)
- **Job:** Show the physical product clearly on a clean canvas and reinforce the 3 core features.
- **Visual & Camera Keyframes:**
  - Clean `CREAM_CANVAS` (`#F6F3EC`) background with soft grounded contact shadow (`opacity 0.16`, `blur 28 px`).
  - `KitGroup` (`[PRODUCT ASSET — confirm exact box contents: sensor count, mount(s), optional bridge]`): centered 3/4 studio hero layout, enters `[517, 535)` (`scale 0.94 → 1.00`, `y: 16 → 0`, `EASE_OUT_EXPO`).
  - **Three staggered feature pills** (`SPRING_UI`, line icon + label, `INK_DARK` on subtle white elevated pill with `1 px` hairline border):
    - Pill 1 `[526, 538)`: Thermometer icon · **`Temperature`**
    - Pill 2 `[538, 550)`: Droplet icon · **`Humidity`**
    - Pill 3 `[550, 562)`: Snowflake-bell icon · **`Frost alerts`**
  - **All 3 pills fully settled and readable `[562, 603)`** (`41 f = 1.37 s`!).
- **On-Screen Copy (`social` / `captioned`):**
  - Headline: **`Simple wireless greenhouse kit.`** (`INK_DARK`) — enters `[529, 543)` (`EASE_OUT_EXPO`), holds `[543, 595)` (`1.73 s`), exits `[595, 603)` (`EASE_IN_CUBIC`).
- **Transition Out — `T6 [603, 615)` (12 f, `0.40 s`):** **Persistent layout reflow** (no hard cut):
  - Feature pills fade + drop subtly `[598, 608)` (`opacity 1 → 0`, `y: 0 → 8 px`).
  - `KitGroup` scales cleanly to `0.86` and glides up (`9:16` / `4:5`: `y: 0 → -150 px`) or right/left (`16:9`: `x: 0 → +260 px`, leaving left half clean for logo lockup) using `EASE_IN_OUT_CUBIC`.

---

### Beat 7 — Brand Lockup & CTA End Card
- **Slot / Mounted:** `[615, 720)` (`00:20.50–00:24.00`) | Mounted `[603, 720)` (117 frames)
- **Job:** Strong brand recall and crisp next step with generous static hold.
- **Visual & Camera Keyframes (`social` / `16:9 captioned`):**
  - `CREAM_CANVAS` persists seamlessly from B6 with repositioned `KitGroup` (`opacity 1.0`, static or subtle single edge glint `[666, 682)`).
  - `[615, 633)`: **Bramble logo + wordmark** (`[BRAND LOGO SVG]`) enters (`y: 12 → 0`, `opacity 0 → 1`, `EASE_OUT_EXPO`).
  - `[627, 645)`: One-line descriptor (`INK_DARK`, `78%` opacity): **`Wireless climate sensors for home greenhouses`**
  - `[635, 651)`: Solid pill CTA button (`[CONFIRM CTA — e.g. "Shop the kit" / "Learn more"]`, dark botanical fill + `INK_LIGHT` text) + clean URL directly underneath (`[CONFIRM URL]`).
  - **Full static hold:** **`[651, 720)` = 69 frames (`2.30 s`)** completely settled for screenshot/readability (wordmark legible from `f=623` = **`3.23 s`**).
- **Variant Override — `hero_16x9_loop_clean` ONLY:**
  - Omit CTA button and URL (live homepage HTML handles the CTA). Show `KitGroup` + wordmark calmly through `f=702`, then **`[702, 720)` (18 f, `0.60 s`, `EASE_IN_OUT_CUBIC`)** crossfade smoothly directly back to Beat 1's Frame `0` dusk greenhouse + frost composition so `f=719 → f=0` loops seamlessly with zero white flash!

---

## 5. Optional Unmute-Safe Audio Map *(decoupled — muted by default)*

All plot information lives visually on screen. Ship **stereo mix only on social/captioned variants**; strip audio completely (`-an`) from homepage hero web files to save bytes and guarantee frictionless autoplay.

- **Bed:** Soft warm minimalist ambient pulse at `120 BPM` (subtle plucked synth + warm pad), intro muted/gentle under B1, opens gently at B5 dawn (`f=435`), resolves cleanly on a held major chord tail at `f=635–720` (fade out `[690, 720)`).
- **Optional foley hits (integer-frame locked):** `f=120` soft wireless ping · `f=188 / 204` delicate UI card ticks · `f=306` gentle two-note chime + muffled haptic thump (frost alert) · `f=420` soft airy swell (dawn wipe) · `f=526 / 538 / 550` subtle soft clicks for 3 feature pills · `f=615` soft warm chord resolve.
- **Loudness target:** `-14 LUFS` integrated, `-1.0 dBTP` true peak, `48 kHz` AAC-LC `192 kbps` stereo.

---

## 6. Deliverables & Export Specification

### Safe-Zone Layout Box (keep all headlines, logos, CTAs & phone alert inside!)

| Canvas | Dimensions | Top | Bottom | Left | Right | Usable Safe Box |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **9:16** Reels/TikTok/Shorts | `1080×1920` | `220 px` | `380 px` | `72 px` | `150 px` | `858×1320 px` |
| **4:5** IG/LinkedIn Feed | `1080×1350` | `72 px` | `72 px` | `72 px` | `72 px` | `936×1206 px` |
| **16:9** Hero / Widescreen | `1920×1080` | `80 px` | `90 px` | `96 px` | `96 px` | `1728×910 px` |

*(For `hero_16x9_loop_clean`, reserve the **left 42%** as calm low-detail negative space if the homepage overlays its HTML `<h1>` + CTA on top of the video; adjust via `heroLayout` prop.)*

### File Matrix & Encoding Targets

| Deliverable File | Dimensions | Audio | Codec / Settings | Target Size |
| :--- | :--- | :--- | :--- | :--- |
| `bramble_master_{16x9,9x16,4x5}.mov` | per ratio | stereo WAV (or silent) | ProRes 422 HQ, `30 fps` CFR, `bt709` | archival |
| `bramble_social_9x16.mp4` | `1080×1920` | optional AAC `192k` | H.264 High `L4.2`, `yuv420p`, `-g 60`, `CRF 18–20`, `+faststart` | `10–25 MB` |
| `bramble_social_4x5.mp4` | `1080×1350` | optional AAC `192k` | same as above | `8–20 MB` |
| `bramble_promo_16x9_captioned.mp4` | `1920×1080` | optional AAC `192k` | same as above | `12–30 MB` |
| `bramble_hero_16x9_loop_clean.mp4` | `1920×1080` | **none (`-an`)** | H.264 High, `yuv420p`, `-g 60`, `CRF 23–25` (~`2–2.8 Mbps`), `+faststart` | **`4–7 MB`** |
| `bramble_hero_16x9_loop_clean.webm` | `1920×1080` | **none (`-an`)** | VP9 2-pass (`crf 32–36`, `b:v 0`), `30 fps` CFR | **`3–5 MB`** |
| `bramble_hero_poster.avif` / `.webp` / `.jpg` | `1920×1080` | — | Exported from **Frame `0`** | `< 180 KB` |
| `bramble_social_thumb_{9x16,4x5}.jpg` | per ratio | — | Exported from **Frame `0`** (alt option: **Frame `340`** alert peak) | `< 300 KB` |
| `bramble_promo_16x9.vtt` *(optional)* | — | — | Descriptive/caption track if unmuted audio is included | `< 2 KB` |

**Optional `1:1` (`1080×1080`):** Only render if a placement explicitly rejects `4:5`; derive from `4:5` layout with `64 px` outer margins.

**Homepage Embed Requirements:**
```html
<video autoplay muted loop playsinline preload="metadata" poster="bramble_hero_poster.webp" aria-label="Bramble wireless greenhouse sensor detecting temperature, humidity, and frost alerts">
  <source src="bramble_hero_16x9_loop_clean.webm" type="video/webm" />
  <source src="bramble_hero_16x9_loop_clean.mp4" type="video/mp4" />
</video>
```
Pair with a `@media (prefers-reduced-motion: reduce)` rule (or JS check) that pauses or swaps directly to `bramble_hero_poster.webp`.

---

## 7. Code-Render Determinism Contract & Props Schema

1. **Frame purity:** Every visual property derives solely from `frame` (`0–719`) and `config`. No `Date.now()`, `requestAnimationFrame` delta accumulation, CSS transitions, or `Math.random()`.
2. **Fixed PRNG seeds:** `SEED_FROST = 1042`, `SEED_DEW = 2077`, `SEED_DUST = 3091`.
3. **Preload gate:** Await `document.fonts.ready` + all SVG/PNG/image decodes before capturing Frame `0`.
4. **Numeric stability:** `font-variant-numeric: tabular-nums` on every animated temperature, humidity, and clock readout.

```ts
export interface BramblePromoConfig {
  variant: "social" | "captioned" | "hero_clean";
  aspectRatio: "16:9" | "9:16" | "4:5" | "1:1";
  heroLayout?: "centered" | "copy_left"; // applies to hero_clean 16:9
  tempUnit: "F" | "C";
  demo: {
    tempStart: number;      // e.g. 42 (F) or 6 (C) — illustrative
    tempMid: number;        // e.g. 41 (F) or 5 (C)
    tempThreshold: number;  // e.g. 36 (F) or 2 (C)
    tempAlert: number;      // e.g. 35 (F) or 1.5 (C)
    tempMorning: number;    // e.g. 54 (F) or 12 (C)
    humidityLive: number;   // e.g. 68 (%)
    humidityMorning: number;// e.g. 62 (%)
    showIllustrativeBadge: boolean; // default true
  };
  copy: {
    alertTitle: string;     // confirm: "Frost alert · Greenhouse"
    ctaLabel: string;       // confirm before final render
    displayUrl: string;     // confirm before final render
  };
  assets: {
    logoSvgPath: string;
    kitAssets: string[];    // sensor node(s), mount(s), optional bridge
    brandColors: Record<string, string>;
    fontFamily: string;
  };
}
```

---

## 8. QA Frame Spot-Checks & Pre-Render Confirmations

### Exact Frames to Screenshot & Verify Before Final Delivery
- **Frame `0`** — Poster/hook is fully lit, headline legible immediately, frost already visible.
- **Frame `84`** (`T1` mid) — Push-in zoom targets mount cleanly; zero hard black/pop frame.
- **Frame `135`** — Wireless pulse rings radiate cleanly from sensor; no accidental wire visible.
- **Frame `174`** (`T2` mid) — Radial wipe aligns cleanly with B3 phone center.
- **Frame `252`** — Temp + humidity cards sharp, `tabular-nums` aligned, sparkline clear.
- **Frame `293`** (`T3` mid) — Smooth shift from `SLATE_BOTANICAL` to `NIGHT_BG`.
- **Frame `340`** — Frost alert peak legible on a phone viewed at ~50% brightness; outside `9:16` right-rail UI zone.
- **Frame `427`** (`T4` mid) — Dawn wipe feathered cleanly, no banding.
- **Frame `480`** — Morning calm readable; contrast on `Safe` badge & headline >= 4.5:1.
- **Frame `568`** — Kit + all 3 feature pills fully settled inside safe box.
- **Frame `609`** (`T6` mid) — `KitGroup` glides smoothly with **zero double-render/opacity pop**.
- **Frame `660`** — End card completely settled (`2.30 s` total static hold `[651, 720)`).
- **Frame `719` → `0`** — On `hero_16x9_loop_clean`, verify loop seam dissolves cleanly with no white flash; confirm `ffprobe` reports **`720` frames** and **0 audio streams** on hero outputs.

### Items Product / Brand Team Must Supply Before Final Render
- [ ] Approved **logo SVG**, **color tokens**, and **licensed webfont files** (`.woff2`/`.ttf`).
- [ ] **Sensor hardware assets** (3D/GLB, transparent renders, or vector art) + **exact kit contents** (sensor count, mount style, hub/bridge if included).
- [ ] **Real app UI screenshots or Figma specs** (plus default °F vs °C for launch market).
- [ ] Final **alert banner wording**, **CTA label**, **URL**, and confirmation whether to omit price (omitted by default).
- [ ] Confirm **whether optional unmute-safe audio** should be produced for social variants.
- [ ] Confirm **no unverified specs** are requested for overlay — or supply verified test specs if any should replace the 3 feature pills.
