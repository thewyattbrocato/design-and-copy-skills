# Clearpenny — Intro & Outro Ident Production Motion Spec

**Version:** 1.0 (build-ready, pending final brand-kit tokens listed in §8)  
**Motion Concept:** *Drop, Slot, Settle* — calm, tactile flat-geometric mechanics tied to the brand's two jobs: a coin settling decisively onto a surface (personal finance clarity) and a bookmark seating cleanly into place (worth keeping/referencing). Zero 3D tilt, bounce, glow, or drop shadows.

---

## 1. Master Baseline & Relative Units

| Parameter | Specification |
| --- | --- |
| **Authoring Timebase** | **30 fps progressive** (`1 f = 33.33 ms`). Express durations in seconds in code/RIGs so re-rendering to **23.976 / 24 fps**, **29.97 fps**, or **59.94 / 60 fps** requires no manual retiming. Avoid optical-flow frame blending across frame rates. |
| **16:9 Master Canvas** | **3840 × 2160 (4K UHD)** vector master (1080p coordinates below × 2 for 4K). Color space: **Rec. 709 (1-1-1)**. |
| **9:16 Master Canvas** | **1080 × 1920** (Reels / TikTok / YouTube Shorts). Vector layers **Continuously Rasterized**. |
| **Scale Unit (`H`)** | Rendered height of the coin-and-bookmark symbol inside the active canvas. All travel distances scale with `H` so 16:9, 9:16, and 4K feel identical. |
| **Motion Blur** | **Off (`0°`)** by default for crisp flat geometric edges. Max `45°–90°` shutter angle only if the coin drop shows noticeable stepping at 24 fps. |
| **Rest Alignment** | Final resting position snaps to whole even pixel coordinates to avoid half-pixel softening on 1080p downscales. |

### Easing Curves

| Token | CSS `cubic-bezier` | Behavior / Peak | Use |
| --- | --- | --- | --- |
| **`Ease Detent`** | `(0.34, 1.32, 0.64, 1)` | Swift travel, **`+3.4%` overshoot** at `t ≈ 0.68`, settles flat | Intro coin/bookmark seat |
| **`Ease Soft Detent`** | `(0.34, 1.18, 0.64, 1)` | Restrained **`+1.0%` overshoot** at `t ≈ 0.75` | Outro coin seat |
| **`Ease Settle`** | `(0.16, 1, 0.3, 1)` | Fast start, long zero-overshoot brake | Outro bookmark, CTA line |
| **`Ease Mask Wipe`** | `(0.22, 1, 0.36, 1)` | Crisp reveal, zero overshoot | Wordmark reveal |
| **`Ease Sheen`** | `(0.65, 0, 0.35, 1)` | Symmetrical S-curve | Optional single coin light-band |
| **`Ease Exit`** | `(0.7, 0, 0.84, 0)` | Clean acceleration out | Outro/intro fade & retract |

*(AE Graph Editor starting points: `Ease Settle` ≈ Out 35% / In 85%; `Ease Exit` ≈ Out 70% / In 15%; convert cubic-bezier coordinates directly if building in Remotion/Rive.)*

---

## 2. Choreography & Frame Timings (30 fps)

### 2A. Intro Full — `2.50 s` (`75 f`)
*Primary opener for 16:9 YouTube episodes (after a cold open) and standalone 9:16 series openers.*

| Beat | Time (s) | Frames | Property / Action | Easing |
| --- | --- | --- | --- | --- |
| Lead-in | `0.00–0.13` | `f00–f04` | Clean solid BG (or `alpha = 0`). Prevents first-frame codec clip. | Hold |
| Coin drop | `0.13–0.50` | `f04–f15` | `ΔY: -0.36 H → 0`; `Scale: 92% → 100%`; `Opacity: 0 → 100%` over `f04–f07` (`3 f`). Straight vertical drop (`0°` rot) if coin has a fixed notch/cutout; `-8° → 0°` only if coin is rotationally symmetric. | `Ease Detent` |
| Bookmark seat | `0.33–0.77` | `f10–f23` | `ΔY: -0.42 H → 0` inside slot-matched vertical matte (overlaps coin tail by `5 f`). No horizontal drift. | `Ease Detent` (or `Ease Soft Detent` if stacked seam feels tight) |
| Wordmark reveal | `0.50–1.03` | `f15–f31` | Starts on coin-seat frame `f15`. Translates `ΔX: -0.50 H → 0` out of an invisible vertical matte placed on the symbol/wordmark seam edge; `Opacity: 0 → 100%` over `f15–f21` (`6 f`). Keep vector kerning locked. | `Ease Mask Wipe` |
| Clarity sheen *(optional)* | `0.90–1.17` | `f27–f35` | Single flat 45° band (`10–14%` tint/white, hard edge or `≤ 3 px` feather), clipped strictly to coin fill, travels bottom-left → top-right. Run once only. | `Ease Sheen` |
| Legible hold | `1.03–1.97` | `f31–f59` | Full lockup visible (`0.93 s` / `28 f`). Pure static poster frame **`f35–f59`** (`0.80 s` / `24 f`) usable for freeze-frames. | Hold |
| Exit — **A (Solid BG)** | `1.97–2.50` | `f59–f75` | Wordmark retracts left behind seam matte (`f59–f67`); coin + bookmark `Scale: 100% → 96%` & `Opacity: 100% → 0%` (`f62–f71`). Clean BG tail `f71–f75` (`4 f`). | `Ease Exit` |
| Exit — **B (Alpha Overlay)** | `1.97–2.50` | `f59–f75` | Entire lockup `ΔY: 0 → -0.10 H` & `Opacity: 100% → 0%` (`f59–f71`). Transparent tail `f71–f75` (`4 f`). | `Ease Exit` |

### 2B. Intro Micro Cutdown — `1.20 s` (`36 f`)
*Default stamp for 9:16 Shorts / Reels / TikTok so hook speech is never delayed.*

| Beat | Time (s) | Frames | Action | Easing |
| --- | --- | --- | --- | --- |
| Lead-in | `0.00–0.07` | `f00–f02` | Transparent (`alpha = 0`) or solid BG. | Hold |
| Coin drop | `0.07–0.30` | `f02–f09` | `ΔY: -0.36 H → 0`; `Scale: 92% → 100%`; `Opacity: 0 → 100%` (`f02–f04`). | `Ease Detent` |
| Bookmark seat | `0.17–0.43` | `f05–f13` | `ΔY: -0.42 H → 0` inside slot matte. | `Ease Detent` |
| Wordmark reveal | `0.30–0.57` | `f09–f17` | `ΔX: -0.45 H → 0` out of seam matte; `Opacity: 0 → 100%` (`f09–f13`). No sheen wipe. | `Ease Mask Wipe` |
| Static hold | `0.57–0.97` | `f17–f29` | Full lockup static (`0.40 s` / `12 f`). | Hold |
| Exit | `0.97–1.20` | `f29–f36` | `ΔY: 0 → -0.08 H` & `Opacity: 100% → 0%` (`f29–f34`), `2 f` blank tail — **or** hard-cut out at `f29` straight onto speech. | `Ease Exit` |

### 2C. Outro Ident — Three Modular Modes

**Mode 1: Standard Stamp (16:9 default) — `3.50 s` (`105 f`)**

| Beat | Time (s) | Frames | Action | Easing |
| --- | --- | --- | --- | --- |
| Lead-in | `0.00–0.13` | `f00–f04` | Clean BG or transparent overlay. | Hold |
| Coin drop | `0.13–0.53` | `f04–f16` | `ΔY: -0.28 H → 0`; `Scale: 94% → 100%`; `Opacity: 0 → 100%` (`f04–f07`). | `Ease Soft Detent` |
| Bookmark seat | `0.30–0.67` | `f09–f20` | `ΔY: -0.32 H → 0` inside slot matte. | `Ease Settle` |
| Wordmark reveal | `0.43–0.90` | `f13–f27` | `ΔX: -0.45 H → 0` out of seam matte; `Opacity: 0 → 100%` (`f13–f19`). | `Ease Mask Wipe` |
| CTA line *(optional)* | `0.73–1.20` | `f22–f36` | Single short line (`≤ 44 chars`, e.g., newsletter URL / podcast handle); `ΔY: +16 px → 0` (@ 1080p) & `Opacity: 0 → 100%`. | `Ease Settle` |
| Clarity sheen *(optional)* | `0.90–1.20` | `f27–f36` | Single flat 45° band clipped to coin. | `Ease Sheen` |
| Static hold | `1.20–2.90` | `f36–f87` | Full read hold (`1.70 s` / `51 f`). Static loop reference point at `f45`. | Hold |
| Fade & tail | `2.90–3.50` | `f87–f105` | Lockup + CTA `Opacity: 100% → 0%` (`f87–f99`, audio hits `-∞ dB` by `f100`). Clean BG/alpha tail `f99–f105` (`6 f`). | `Ease Exit` |

- **Mode 2: 9:16 Outro Cutdown — `3.00 s` (`90 f`):** Identical `f00–f36` assembly; shorten hold to **`f36–f72` (`1.20 s` / `36 f`)**; fade `f72–f84` (`12 f`); tail `f84–f90` (`6 f`).
- **Mode 3: 16:9 YouTube End-Screen Plate — `10.0–20.0 s` (`300–600 f`, default `15.0 s` / `450 f`):** Identical `f00–f36` assembly positioned in the upper band (see §3); extend static hold to `duration − 18 f`; `12 f` fade + `6 f` clean tail. Toggle YouTube card guide boxes **OFF** on render.

---

## 3. Framing, Sizing & Safe-Zone Coordinates

### 16:9 YouTube (`1920 × 1080` shown; **×2 all pixels for `3840 × 2160` master**)

- **Title-safe (`90%`):** `X: 96–1824 px`, `Y: 54–1026 px`
- **Player scrub-bar keep-out:** `Y: 990–1080 px` (avoid placing CTA text here)
- **Centered Intro / Outro Stamp Lockup:** Horizontal SVG lockup scaled to **`38%` of frame width (`730 px` @ 1080p)**, centered at **`(960, 540)`**. Derive `H` directly from the resulting symbol height (typically `~120–135 px` @ 1080p). Optional CTA line centered at `Y = 650 px`, cap height `≤ 55%` of wordmark cap height.
- **Extended End-Screen Layout:**
  - Lockup at **`75%` of intro size (`548 px` wide)**, centered at **`(960, 235)`**
  - Optional tagline / URL: centered at **`Y = 340 px`**, max width `720 px`
  - **Reserved YouTube Element Keep-Outs (no baked artwork inside):**
    - Next Video Card (16:9): `X: 160–760 px`, `Y: 460–798 px` (`600 × 338 px`)
    - Playlist / Best Card (16:9): `X: 1160–1760 px`, `Y: 460–798 px` (`600 × 338 px`)
    - Subscribe Circle (optional): center **`(960, 629)`**, radius `110 px` (`220 × 220 px` clearance → `90 px` gap to each side card)

### 9:16 Short Clips (`1080 × 1920` — Unified Reels / TikTok / Shorts Safe Box)

- **Top UI keep-out:** `Y: 0–260 px` (status bar, feed tabs, search)
- **Bottom UI keep-out:** `Y: 1440–1920 px` (handle, 2–3 line caption, audio marquee, Shorts buttons)
- **Right icon-rail keep-out:** `X: 920–1080 px` (`160 px` margin for like/comment/share/save icons)
- **Left edge margin:** `X: 0–80 px`
- **Unified Safe Rectangle:** `X: 80–920 px`, `Y: 260–1440 px` (`840 × 1180 px`)

| 9:16 Placement | Lockup Width | Center `(X, Y)` | Bounds & Clearance Notes |
| --- | --- | --- | --- |
| **Full-frame Intro / Outro (horizontal logo, default)** | `720 px` (`66.7%`) | `(540, 840)` | `X: 180–900 px` — optically centered with **`180 px` right clearance** (clears `160 px` rail) and `~508 px+` clear above/below inside safe zone. |
| **Outro CTA line** | max `700 px` | `(540, 980)` | `X: 190–890 px`; well above typical `1440 px` bottom UI and lower caption bands. |
| **Micro Intro Alpha Stamp (over talking head)** | `480 px` (`44.4%`) | `(540, 340)` | `X: 300–780 px`; clears top `260 px` chrome, sits above head/eyes and avoids burned-in captions around `Y: 1120–1360 px`. |
| **Optional Stacked Variant** *(only if brand kit supplies an approved vertical SVG)* | symbol `H ≈ 220 px`, wordmark `620 px` | `(540, 820)` | Doubles symbol legibility on phones; do not invent unofficially from the horizontal lockup. |

---

## 4. Layer Stack & Parametric Rigging

Build **one master project** (After Effects `.mogrt` / Essential Graphics or Remotion component) with layers ordered top-to-bottom:

1. `01_GUIDES_REF` — Non-rendering guide layer (safe zones, right rail, end-screen slots).
2. `02_FX_SHEEN` — Flat 45° band (`10–14%` tint/white), track-matted to `08_COIN`.
3. `03_TAGLINE_CTA` — Editable companion-sans text (`Regular 400` or `Medium 500`, `≥ 28 px` @ 1080p / `≥ 32 px` @ 9:16, `tabular-nums` if numbers present; hidden on Intro).
4. `04_MASK_WORDMARK` — Invisible vertical crop rect aligned to symbol/wordmark seam (`Alpha Matte` for `05_WORDMARK`).
5. `05_WORDMARK` — Outlined SVG vector, anchor at left-center.
6. `06_MASK_BOOKMARK` — Slot-matched alpha matte clipping bookmark travel so it never protrudes past the coin edge.
7. `07_BOOKMARK` — Outlined SVG vector, anchor at base/seat edge.
8. `08_COIN` — Outlined SVG vector, anchor at exact geometric center *(set z-order above/behind `07_BOOKMARK` to match the final SVG overlap)*.
9. `09_BG_SOLID` — Solid `bg.canvas` (toggled OFF for alpha exports).
10. `10_AUDIO_STEMS` — Separate `SFX_Coin`, `SFX_Paper`, `Music_Mnemonic` buses.

**Exposed Editor Controls (6 only — lock everything else):**
1. `Theme` (`Light` / `Dark` / `Alpha-Light` / `Alpha-Dark`)
2. `Variant` (`Intro Full 2.5s` / `Intro Micro 1.2s` / `Outro Stamp 3.5s` / `Outro Short 3.0s` / `Outro End-Screen`)
3. `CTA Text` (string, hard cap `≤ 44 chars`)
4. `Show Sheen` (boolean; ON for Intro Full & Outro, OFF for Micro)
5. `End-Screen Duration` (slider `10–20 s`, End-Screen mode only)
6. `Safe Guides` (guide-only toggle, auto-OFF on export)

---

## 5. Theme Tokens & Accessibility

Replace placeholder roles with approved brand values before final export:

| Role Token | Light Theme *(default editorial)* | Dark Theme *(OLED / evening)* | Alpha Overlay |
| --- | --- | --- | --- |
| `bg.canvas` | Warm off-white paper neutral | Lifted charcoal neutral *(avoid pure `#000` to prevent 8-bit H.264 banding)* | Transparent (`alpha = 0`) |
| `fg.wordmark` | High-contrast dark ink | Paper white / off-white | Dark-ink *(bright footage)* or Light *(dark footage)* |
| `brand.coin` / `brand.bookmark` | Brand flat fills | Same hue; adjust luminance only if contrast dips on dark BG | Same flat fills *(no drop shadow; optional soft subtle scrim layer if placed over busy footage)* |
| `fx.sheen` | White `10–14%` | White `10–12%` | White `10–12%` (light variant only if visible) |
| `fg.cta` | Secondary ink neutral | Muted light neutral | Matches `fg.wordmark` |

**Accessibility Checks:**
- **Contrast:** `fg.cta` `≥ 4.5:1` vs `bg.canvas`; graphic marks/wordmark `≥ 3:1` vs `bg.canvas` in both Light and Dark themes.
- **Color-blind separation:** Coin vs bookmark edges must remain distinct via **luminance difference or a clean gap/knockout seam** (verify under deuteranopia & protanopia preview), not hue alone.
- **Flash safety:** Single low-contrast sheen pass only; zero strobing (`< 3 flashes/sec` per WCAG 2.3.1).
- **Reduced-motion fallback:** Provide static PNG/SVG poster frames matching `f35` (intro) and `f45` (outro) for web embeds.

---

## 6. Sound Design & Loudness Spec

*Shared sonic mnemonic usable across both YouTube video and audio-only podcast feeds — organic and calm, avoiding cash-register clichés or harsh risers.*

| Cue | Timing (Intro Full / Outro) | Sound Character |
| --- | --- | --- |
| Anticipation air | `f04–f14` (Intro) | Subtle filtered air sweep (`-26 dB`, HPF `> 120 Hz`) |
| **Coin seat** | **`f15`** (Intro) / **`f16`** (Outro) | Warm muted ceramic or matte-metal token tap (`1.2–2.2 kHz`, `~90 ms` decay, centered mono) |
| **Bookmark seat** | **`f17–f23`** (Intro) / **`f13–f20`** (Outro) | Soft card-stock / paper-slip click (`3–6 kHz` gentle texture) |
| **Tonal resolve** | `f15–f63` (Intro) / `f16–f80` (Outro) | Felt piano / Rhodes / muted marimba: 2-note interval (Intro), 2–3 note cadence resolving to root (Outro), fading cleanly to `-∞ dB` by `f72` (Intro) / `f100` (Outro) |
| Intro Micro (`1.20 s`) | `f09` | Single muted coin tap + 1-note soft chime; fast decay so hook speech lands cleanly |

| Audio Delivery Parameter | Target |
| --- | --- |
| **Video Integrated Loudness** | **`-14 LUFS`** (`±1 LU`) for YouTube, Shorts, Reels, TikTok |
| **Podcast Audio-Only Stem** | **`-16 LUFS`** stereo companion WAV for podcast RSS episodes |
| **True Peak Ceiling** | **`≤ -1.0 dBTP`** (prevents AAC/Opus clipping) |
| **Format** | **`48 kHz / 24-bit PCM WAV`** (stereo; phase correlation `≥ +0.7` for phone mono playback) |
| **Overlay VO Rule** | Under talking-head speech (Alpha Stamp), duck SFX/music to **`-22 to -24 LUFS`** (`~10 dB` below VO) |

---

## 7. Deliverables & Naming Convention

**Filename pattern:**  
`clearpenny_ident_[intro|outro]_[full|micro|stamp|short|endscreen]_[16x9|9x16]_[light|dark|alpha-light|alpha-dark]_[fps]_[v1.0].[ext]`  
*Example:* `clearpenny_ident_intro_full_16x9_light_30fps_v1.0.mov`

| Deliverable | Codec / Format | Resolution & Color | Notes |
| --- | --- | --- | --- |
| **Solid BG Edit Masters** | Apple **ProRes 422 HQ** (`.mov`), 48 kHz / 24-bit PCM | `3840×2160` (16:9), `1080×1920` (9:16), **Rec. 709** | Intro Full, Outro Stamp, Outro Short, End-Screen `15 s` (Light & Dark) |
| **Alpha Overlay Masters** | Apple **ProRes 4444** (`.mov`), **Straight (Unmultiplied) Alpha**, 12-bit | `3840×2160` (16:9), `1080×1920` (9:16), **Rec. 709** | Prevents halo fringing over live footage (Alpha-Light & Alpha-Dark) |
| **Review / Web Previews** | H.264 High@L5.1 MP4 (`yuv420p`), `35–45 Mbps` (4K) / `16–20 Mbps` (1080p), AAC 320 kbps | Matching aspect, **Rec. 709** | Approval/web only — never use as edit master |
| **Static Poster Frames** | 24-bit PNG (solid + transparent) & SVG | `3840×2160` & `1080×1920`, sRGB | From `f35` (Intro) / `f45` (Outro); covers thumbnails & reduced-motion fallback |
| **Audio Stems** | PCM WAV `48 kHz / 24-bit` | Stereo + mono-checked | `Full Mix (-14 LUFS)`, `Podcast Mix (-16 LUFS)`, `SFX Only`, `Music Only` |
| **Source Archive** | Collected `.aep` + `.mogrt` (or Remotion repo) | Vector assets + README | Fonts, outlined SVGs, version changelog |

*(Add native **23.976/24 fps** or **60 fps** re-renders only if the episode editing timeline uses those frame rates.)*

---

## 8. Open Brand Inputs & Pre-Delivery QA Checklist

### Inputs Needed Before Animation Kickoff
1. **Outlined SVG logo** specifying layer overlap (bookmark *behind*, *in front of*, or *knocked out* of coin) and whether the coin shape is rotationally symmetric.
2. **Exact brand colors** (hex + Rec. 709 values for Light & Dark themes) and **companion sans font** + license for the optional CTA line.
3. **Approved wordmark casing & CTA copy** (e.g., `Clearpenny` vs `clearpenny`, newsletter URL, podcast handle).
4. **Episode edit frame rate(s)** (`23.976/24`, `29.97/30`, or `59.94/60 fps`).
5. **Sonic sign-off** on using the muted coin/paper mnemonic across both video and audio-only podcast feeds.

### Pre-Delivery QA
- [ ] Straight-alpha ProRes 4444 tested over `#808080` mid-grey, `#111`, and busy footage — zero edge halo.
- [ ] `Rec. 709 (1-1-1)` tags match visually across QuickTime, Premiere/DaVinci, and an unlisted YouTube upload (no gamma shift).
- [ ] 9:16 exports viewed on a real phone with mock/unlisted Reels, TikTok, and Shorts UI overlays — zero occlusion of logo or CTA.
- [ ] YouTube End-Screen `15 s` plate tested in YouTube Studio draft — Side Cards and Subscribe circle fit inside reserved slots without overlapping text.
- [ ] All SVG rest frames sit cleanly on whole pixels at 1080p and 4K with `01_GUIDES_REF` off.
- [ ] Loudness meter verified: `-14 LUFS` (±1) video / `-16 LUFS` podcast, `≤ -1.0 dBTP`, mono phase correlation `≥ +0.7`.
- [ ] Deuteranopia/protanopia check confirms coin and bookmark read as distinct shapes without relying on hue.
- [ ] First and last frames (`f00`, `f74`/`f104`) inspected for clean start/end with no stray sheen pixels or audio pops.
