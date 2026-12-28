# Clearpenny — Production Motion Spec (Intro & Outro Idents)

Covers **16:9 YouTube episodes** and **9:16 short clips** (YouTube Shorts, Instagram Reels, TikTok) built from one modular vector rig.

---

## 1. Motion Direction & Brand Feel

- **Tone:** Calm, crisp, trustworthy personal finance — warm editorial print meets disciplined digital precision. Not flashy fintech, not stiff legacy bank.
- **Physical metaphor:** A stamped coin settling flush while a bookmark tucks neatly into a ledger. Clean, deliberate, zero bounce.
- **Rules of restraint:** Flat 2D vector geometry only. Zero overshoot, zero squash-and-stretch (never distort the bookmark V-notch with `Scale Y`), zero 3D extrusions, drop shadows, glows, flares, or particles. Keep **motion blur OFF** at 30 fps; control travel distances instead so bold sans verticals stay razor sharp.

---

## 2. Inputs Required Before Build (`[TBD]`)

No brand book, vector file, or audio stem was supplied. Confirm these before final render — do not lock placeholders:

| Input | Required Format / Notes |
| --- | --- |
| Master logo | Layered `.ai` / `.svg` with discrete coin, bookmark, and wordmark paths (both live-type and outlined) |
| Palette | Approved Light Plate (`BG`, symbol, wordmark, accent/hairline), Dark Plate, and mono/reversed variants — placeholder working values only: Light `#F7F5F0` / Ink `#14181A`, Dark `#111618` / Ink `#F4F1EA` (`[TBD]`) |
| Contrast check | `≥ 4.5:1` for tagline/URL/CTA text; `≥ 3.0:1` for wordmark and symbol |
| Typography | Exact bold sans wordmark font + secondary UI/tagline font (with commercial/broadcast license) |
| Copy & handles | Optional intro descriptor, outro CTA (platform-neutral — avoid "link in bio" for multi-platform reuse), canonical URL/handle |
| Stacked lockup approval | Optional vertical arrangement for 9:16 — **default to horizontal lockup** unless brand approves stacked |
| Audio | Custom sonic mnemonic or licensed stems (see §8) |

---

## 3. Deliverable Matrix & Technical Specs

**Frame-rate standard:** `30 fps` progressive (`1 f = 33.33 ms`) across all masters. *(If an episode timeline is `23.976` or `29.97 fps`, conform/drop at source vector rate — never frame-blend or optical-flow flat vectors.)*  
**Color pipeline:** `16 bpc` working depth inside After Effects (prevents matte/alpha banding); output Rec. 709 (`1-1-1` / `1-13-1` tagged consistently — verify no QuickTime gamma shift).

| Deliverable | Aspect | Master / Delivery Res | Length (`@30 fps`) | Variants Needed |
| --- | --- | --- | --- | --- |
| **Intro — Full Plate** | 16:9 | `3840×2160` / `1920×1080` | `3.00 s` (`90 f`) | Light, Dark |
| **Intro — Overlay Sting** | 16:9 | `3840×2160` / `1920×1080` | `1.80 s` (`54 f`) | Transparent Alpha (for cold opens / B-roll) |
| **Intro — Tight / Sting** | 9:16 | `2160×3840` / `1080×1920` | `1.80 s` (`54 f`) | Light, Dark, Transparent Alpha |
| **Outro — End Screen** | 16:9 | `3840×2160` / `1920×1080` | `12.00 s` (`360 f`) | Light, Dark *(no End Screen UI baked in)* |
| **Outro — Short Tag** | 16:9 | `3840×2160` / `1920×1080` | `2.50 s` (`75 f`) | Light, Dark, Alpha *(when no YT cards are used)* |
| **Outro — End Card** | 9:16 | `2160×3840` / `1080×1920` | `4.00 s` (`120 f`) | Light, Dark |

**Encoding & containers:**
- **Alpha overlays:** `Apple ProRes 4444` (`.mov`), **Straight (Unmatted)** alpha, 12-bit.
- **Opaque edit masters:** `Apple ProRes 422 HQ` (`.mov`), Rec. 709, PCM `48 kHz / 24-bit` stereo.
- **Audio sidecars:** Separate `48 kHz / 24-bit` WAV stems (`SFX_Full`, `Mnemonic_Only`, `Outro_Bed`).
- **Newsletter bonus (optional):** Export `2×` crisp GIF or animated WebP (`≤ 600 px` wide, `≤ 1.5 MB`) from the 16:9 Light Intro — never ship heavy MP4 embeds in email.

---

## 4. Asset Prep & Rigging Architecture

Convert AI/SVG layers to native vector Shape Layers (`Continuously Rasterize` ON where scaling, verified against track mattes). Snap straight edges to whole pixels at 1080p/4K.

| Layer Name | Contents | Anchor Point | Parenting / Matte Rule |
| --- | --- | --- | --- |
| `SYM_GROUP_NULL` | Empty transform controller for symbol + wordmark matte | Optical center of symbol | Drives horizontal center→left shift (16:9 Full Intro) |
| `SYM_COIN_OUTER` | Outer coin disc/circle | Geometric center | Parented to `SYM_GROUP_NULL` |
| `SYM_COIN_INNER` | Inner rim/stroke ring *(if present in logo)* | Geometric center | Parented to `SYM_COIN_OUTER` |
| `SYM_COIN_MARK` | Center glyph/cutout *(if present in logo)* | Geometric center | Parented to `SYM_COIN_OUTER` |
| `SYM_BOOKMARK` | Bookmark ribbon + V-notch shape | **Top-edge center** | Masked by `BOOKMARK_MATTE` (static rect aligned to bookmark's resting top edge); parented to `SYM_GROUP_NULL` |
| `WORDMARK_ALL` | Outlined bold sans wordmark (exact optical kerning — no live tracking animation) | Left-center vertical midline | Parented to `SYM_GROUP_NULL`; revealed via `WORDMARK_MATTE` |
| `WORDMARK_MATTE` | Invisible rect spanning wordmark zone, left edge flush to symbol's right edge + clearance gap | Left edge | Parented to `SYM_GROUP_NULL` *(crucial so matte travels with symbol during shift!)* |
| `DIVIDER_LINE` | Thin hairline rule (`2 px` @ 1080p, 9:16 outro only) | Center | Unparented |
| `TAGLINE` / `CTA_TEXT` / `URL_HANDLE` | Editable live-text layers (MOGRT-exposed) | Left (16:9 subtitle) or Center (outros) | Unparented |
| `GUIDE_SAFE_ZONES` | Platform UI overlays & YT card slots | N/A | Set as **Guide Layer** (non-rendering) |
| `BG_PLATE` | Solid fill (`Light` / `Dark`) or hidden (`Alpha`) | Canvas center | Optional 2–3% subtle static paper grain *only* if flat plate bands in H.264 |

> **Alpha overlay readability note:** If composited over busy footage, allow an optional flat `35–55%` dark/light soft-edged full-frame tint plate *behind* the sting (`Opacity 0 → 45% → 0` matching the sting), never a hard drop shadow around the mark.

---

## 5. Motion Tokens & Scale Units

Define travel relative to **`U` = coin outer diameter** so keyframes scale proportionally across 4K, 1080p, 9:16, and corner bugs.

| Token | Use | CSS / Rive / Lottie `cubic-bezier` | After Effects Graph Editor Equivalent |
| --- | --- | --- | --- |
| `CP_SETTLE` | Primary entrances (coin, bookmark, wordmark, text lifts) | `(0.16, 1.00, 0.30, 1.00)` | Fast launch, zero overshoot: Value Graph matching bezier, **or** Speed Graph with steep outgoing slope + incoming `Speed = 0`, `Influence = 70%` |
| `CP_SHIFT` | Lateral reposition (symbol center→left move) | `(0.65, 0.00, 0.35, 1.00)` | Exact match: `Out Speed = 0, Infl = 65%` / `In Speed = 0, Infl = 65%` |
| `CP_EXIT` | Self-contained wipe/fade exits (optional) | `(0.70, 0.00, 0.84, 0.00)` | Exact match: `Out Speed = 0, Infl = 70%` / steep incoming exit, `Infl = 16%` |
| `CP_LINEAR` | Quick opacity fades (`4–8 f`) & alpha tails | `(0.00, 0.00, 1.00, 1.00)` | Linear keyframes |

*Verify zero unintended overshoot:* In AE, set **Spatial Interpolation to Linear** on all position keyframes so curves never arc between points.

---

## 6. Layout & Safe Zones

Never letterbox or crop 16:9 into 9:16. Build **two dedicated master comps** sharing the same animation module.

### 16:9 Intro (`1920×1080`, `2×` for 4K)
- **Title-safe inset:** `10%` (`X: 192–1728 px`, `Y: 108–972 px`).
- **Lockup size:** Horizontal lockup width = `32–38%` of frame (`614–730 px` @ 1080p; `1228–1460 px` @ 4K).
- **Optical placement:** Horizontally centered (`X = 960 px`), slightly above mathematical center (`Y = 524 px`, `~48.5%`).
- **Optional subtitle:** Centered beneath lockup baseline, gap `≈ 0.35U`, width ≤ lockup width.

### 16:9 YouTube Outro End Screen (`1920×1080`, `2×` for 4K)
Keep the interactive card zones **empty or framed with ultra-subtle `1.5 px` hairline/5%-tint guides only**. Never bake fake thumbnails, play icons, or fake red Subscribe buttons.

```text
+-------------------------------------------------------------------+ 0
|                   [ Clearpenny  (960, 195) ]                      | ~18%
|                       max w: 520 px                               |
|                                                                   |
|    +------------------+     (  SUB  )     +------------------+    | 360
|    |  YT Video Card 1 |     (260 px )     |  YT Video Card 2 |    |
|    |   576 × 324 px   |     (960,522)     |   576 × 324 px   |    |
|    |  X: 192 .. 768   |   62px  |  62px   |  X: 1152 .. 1728 |    | 684
|    +------------------+                   +------------------+    |
|                                                                   |
|                 clearpenny.com  ·  [TBD handle]                   | 820
|  [  Clear of YouTube bottom scrubber / player controls  ]         | 972..1080
+-------------------------------------------------------------------+ 1080
```
*Note: `576 × 324 px` is exact 16:9. Verify card placement once inside YouTube Studio on the first live upload.*

### 9:16 Short Clips (`1080×1920`, `2×` for 4K)
**Unified safe box** clearing YouTube Shorts, Instagram Reels, and TikTok chrome simultaneously:
- **Top exclusion:** `0–250 px` (`~13%`) — tabs, search, back controls
- **Bottom exclusion:** `1400–1920 px` (`520 px`, `~27%`) — handle, caption, audio ticker, progress bar
- **Right exclusion:** `900–1080 px` (`180 px`, `~17%`) — like/comment/share/save icon rail
- **Left margin:** `0–80 px` minimum (`~7.5%`)

```text
+--------------------------------------+ 0
|       [ TOP UI EXCLUSION 250px ]     |
+---+-----------------------------+----+ 250
|   |                             |    |
|   |   [ Clearpenny Lockup ]     | R  | Intro: centered (540, 860), max w 720px
|   |      (Y ~ 660 outro)        | I  | Outro: lockup Y=660, w<=680px
| L |                             | G  |
|   |        ------------         | H  | Y=770  (120px hairline divider)
| 8 |   [ Platform-neutral CTA ]  | T  | Y=830..930
| 0 |    clearpenny.com / [TBD]   |    | Y=965..1020
|   |                             | 180|
+---+-----------------------------+----+ 1400
|     [ BOTTOM UI EXCLUSION 520px ]    |
|      handle · caption · audio        |
+--------------------------------------+ 1920
```
- **Lockup geometry:** Keep horizontal lockup (`width ≤ 720 px`, centered at `X = 540 px` → spans `X: 180–900 px`, preserving both symmetry and the full `180 px` right rail). *Fallback:* shift center left to `X = 490 px` only if a specific platform campaign adds oversized right-side badges.
- **Mobile readability floor:** Wordmark cap height `≥ 48 px` at `1080w` (`≥ 96 px` at `2160w`), CTA `≥ 42 px` medium/semibold, URL `≥ 34 px`. If the supplied horizontal wordmark drops below legible height at `720 px` wide, request an **approved stacked lockup** (symbol centered above wordmark, symbol width `≈ 260–300 px`, vertical gap `≈ 0.35U`).

---

## 7. Frame-by-Frame Choreography Beat Sheets (`30 fps`)

**Frame convention:** 0-indexed boundaries (`f00` = `0.00 s`; `f90` = end boundary of a `90`-frame clip playing frames `0..89`).

### A. Intro — 16:9 Full Plate (`3.00 s` / `90 f`)

| Frames | Time (s) | Dur | Layer / Property | Keyframe Values & Easing |
| --- | --- | --- | --- | --- |
| `f00–f04` | `0.00–0.13` | `4 f` | All layers | Clean plate lead-in *(protects against encoder/autoplay first-frame trim)* |
| `f04–f22` | `0.13–0.73` | `18 f` | `SYM_COIN_OUTER` | `Scale: 86% → 100%`, `Pos Y: -0.18U → 0` (`CP_SETTLE`). `Rotation: -8° → 0°` *only if coin has an asymmetric inner mark; else `0°`*. `Opacity: 0 → 100%` (`f04–f10`, `CP_LINEAR`). Symbol starts optically centered on canvas. |
| `f06–f22` | `0.20–0.73` | `16 f` | `SYM_COIN_INNER` *(if present)* | `Trim Paths End: 0% → 100%` (`CP_SETTLE`) |
| `f10–f28` | `0.33–0.93` | `18 f` | `SYM_BOOKMARK` | Masked by `BOOKMARK_MATTE`. `Pos Y: -0.45U → 0` into flush locked seat (`CP_SETTLE`). `Opacity: 100%` throughout. |
| `f20–f40` | `0.67–1.33` | `20 f` | `SYM_GROUP_NULL` | `Pos X: center_offset → final_lockup_X` (`CP_SHIFT`). Matte moves with null. |
| `f22–f44` | `0.73–1.47` | `22 f` | `WORDMARK_ALL` | Slides out from behind `WORDMARK_MATTE`: `Local Pos X: -0.28 × wordmark_w → 0` (`CP_SETTLE`) + subtle matte edge sweep left→right matching wordmark width (`CP_SETTLE`). Short travel keeps verticals judder-free. |
| `f36–f50` | `1.20–1.67` | `14 f` | `TAGLINE` *(optional)* | `Pos Y: +0.12U → 0`, `Opacity: 0 → 100%` (`CP_SETTLE`) |
| `f50–f78` | `1.67–2.60` | `28 f` | All layers | **Static read hold** *(wordmark alone motionless `f44–f78` = `1.13 s`)* |
| `f78–f90` | `2.60–3.00` | `12 f` | Ending handle | **Default (`Hold`):** static through `f90` for editor cut or `8–12 f` cross-dissolve. **Optional (`Self-Exit`):** `Opacity: 100% → 0%` (`f78–f88`, `CP_EXIT`) + `2 f` clean plate. |

*Audio sync:* Soft paper brush `f04–f20` → subtle metallic coin tick at `f22` → warm bookmark lock + 2-note mnemonic attack at `f28` (tail decays naturally under hold).

### B. Intro — 9:16 Tight & 16:9 Overlay Sting (`1.80 s` / `54 f`)

Skip the center→left detour: assemble **directly in final lockup X/Y** so the brand reads immediately without losing retention. Omit `TAGLINE`.

| Frames | Time (s) | Dur | Layer / Property | Keyframe Values & Easing |
| --- | --- | --- | --- | --- |
| `f00–f02` | `0.00–0.07` | `2 f` | All layers | Clean plate or transparent lead-in |
| `f02–f14` | `0.07–0.47` | `12 f` | `SYM_COIN_OUTER` | `Scale: 88% → 100%`, `Pos Y: -0.14U → 0` (`CP_SETTLE`); `Opacity: 0 → 100%` (`f02–f06`, `CP_LINEAR`) |
| `f05–f17` | `0.17–0.57` | `12 f` | `SYM_BOOKMARK` | Masked by `BOOKMARK_MATTE`. `Pos Y: -0.45U → 0` (`CP_SETTLE`) |
| `f10–f24` | `0.33–0.80` | `14 f` | `WORDMARK_ALL` | `Local Pos X: -0.22 × wordmark_w → 0` inside `WORDMARK_MATTE` (`CP_SETTLE`) |
| `f24–f46` | `0.80–1.53` | `22 f` | All layers | **Static read hold** (`0.73 s`; `1.00 s` on hard-cut solid plate) |
| `f46–f54` | `1.53–1.80` | `8 f` | Ending | **Alpha Sting:** `Opacity: 100% → 0%` (`f46–f52`, `CP_LINEAR`) + `2 f` clear tail. **Solid Plate:** hold static to `f54`. |

*Audio sync:* Coin tick `f14`, mnemonic attack `f17` (tight decay by `f50`).

### C. Outro — 16:9 YouTube End Screen (`12.00 s` / `360 f`)

| Frames | Time (s) | Dur | Layer / Property | Keyframe Values & Easing |
| --- | --- | --- | --- | --- |
| `f00–f02` | `0.00–0.07` | `2 f` | `BG_PLATE` | Hard cut in *(or editor adds `10 f` dissolve from final episode frame)* |
| `f02–f18` | `0.07–0.60` | `16 f` | `SYM_COIN_OUTER` | Build directly in upper header `(960, 195)`: `Scale: 88% → 100%`, `Pos Y: -0.14U → 0` (`CP_SETTLE`) |
| `f08–f24` | `0.27–0.80` | `16 f` | `SYM_BOOKMARK` | `Pos Y: -0.45U → 0` inside `BOOKMARK_MATTE` (`CP_SETTLE`) |
| `f14–f34` | `0.47–1.13` | `20 f` | `WORDMARK_ALL` | `Local Pos X: -0.25 × wordmark_w → 0` inside `WORDMARK_MATTE` (`CP_SETTLE`) |
| `f26–f42` | `0.87–1.40` | `16 f` | Card zone frames *(optional)* | Subtle `1.5 px` hairline/5%-tint outlines around YT slots: `Opacity: 0 → 100%` (`CP_LINEAR`). Keep interior empty. |
| `f30–f44` | `1.00–1.47` | `14 f` | `URL_HANDLE` | `Pos Y: +12 px → 0` @ 1080p, `Opacity: 0 → 100%` (`CP_SETTLE`) |
| `f44–f340` | `1.47–11.33` | `296 f` | All layers | **Calm static hold** (`9.87 s`). No looping bounce or fake progress bar competing with YouTube's scrubber. |
| `f340–f356` | `11.33–11.87` | `16 f` | Master fade | `Opacity: 100% → 0%` to plate/black (`CP_LINEAR`) |
| `f356–f360` | `11.87–12.00` | `4 f` | End tail | Clean dark/plate hold; audio at `-∞` by `f358` |

*16:9 Short Tag Variant (`2.50 s` / `75 f` — no end-screen cards):* Use the same centered lockup build (`f02–f34`), static hold `f34–f65` (`1.03 s`), linear fade `f65–f75`.

### D. Outro — 9:16 End Card (`4.00 s` / `120 f`)

| Frames | Time (s) | Dur | Layer / Property | Keyframe Values & Easing |
| --- | --- | --- | --- | --- |
| `f00–f02` | `0.00–0.07` | `2 f` | `BG_PLATE` | Clean cut in |
| `f02–f14` | `0.07–0.47` | `12 f` | `SYM_COIN_OUTER` | `Scale: 88% → 100%`, `Pos Y: -0.14U → 0` (`CP_SETTLE`) |
| `f05–f17` | `0.17–0.57` | `12 f` | `SYM_BOOKMARK` | `Pos Y: -0.45U → 0` inside `BOOKMARK_MATTE` (`CP_SETTLE`) |
| `f10–f26` | `0.33–0.87` | `16 f` | `WORDMARK_ALL` | `Local Pos X: -0.22 × wordmark_w → 0` inside `WORDMARK_MATTE` (`CP_SETTLE`) |
| `f18–f28` | `0.60–0.93` | `10 f` | `DIVIDER_LINE` | Center-out reveal: `Scale X: 0% → 100%` (`CP_SETTLE`) |
| `f20–f32` | `0.67–1.07` | `12 f` | `CTA_TEXT` | `Pos Y: +16 px → 0` @ 1080w, `Opacity: 0 → 100%` (`CP_SETTLE`) |
| `f26–f38` | `0.87–1.27` | `12 f` | `URL_HANDLE` | `Pos Y: +10 px → 0` @ 1080w, `Opacity: 0 → 100%` (`CP_SETTLE`) |
| `f38–f108` | `1.27–3.60` | `70 f` | All layers | **Static read hold** (`2.33 s`) |
| `f108–f120` | `3.60–4.00` | `12 f` | Ending | **Default:** hold static for clean cut. **Optional:** `Opacity: 100% → 0%` (`f108–f118`) + `2 f` tail. |

*Looping-clip tip:* When optimizing a Short/Reel for seamless replay, drop the `4 s` end card and leave only the `1.8 s` sting (or a silent corner watermark) instead.

---

## 8. Audio & Sonic Identity Spec

- **Character:** Warm, tactile, dry-room editorial — *no* cash-register jingle, *no* synth riser, *no* corporate ukulele.
- **Layers (delivered as separate `48 kHz / 24-bit` WAV stems):**
  1. **Brush / Foley Pre-roll:** Soft paper/linen slide (`-24 dBFS` peak), high-passed at `180 Hz`.
  2. **Detent Tick:** Muted brushed-metal or ceramic tap synced to coin settle (`f22` on 16:9 Full; `f14` on 9:16 Tight). Gently roll off above `6 kHz` so it never sounds shrill on phone speakers.
  3. **Sonic Mnemonic:** 2-note ascending warm interval (felt piano, soft marimba, or muted electric tine — e.g., root → fifth or add9 resolve). Natural decay `1.0–1.4 s` (shorter `0.9 s` edit for 9:16 sting).
  4. **Outro Bed (16:9 `12 s`):** Minimalist warm sustained chord or light pulse at low density so spoken host wrap-up stays intelligible; duck bed `-10` to `-12 dB` under voiceover; fade `f310–f356`.
- **Loudness targets:** `-14 LUFS` integrated / `-1.0 dBTP` true peak (YouTube / Shorts delivery). Audio-only podcast editors targeting `-16 LUFS` pull the bumper stem `-2 dB`. Ensure fundamentals carry cleanly between `300 Hz–3 kHz` for phone-speaker playback.

---

## 9. Template Controls & File Naming

Expose these parameters in a Premiere **Essential Graphics (`.mogrt`)** template *(and DaVinci Fusion Macro equivalent)* so editors never reopen After Effects:

1. `Theme` dropdown: `Light Plate` / `Dark Plate` / `Transparent Alpha`
2. `Alpha Backing Scrim` toggle + opacity slider (`0–65%`, default `0%`)
3. `Show Tagline` toggle + `Tagline Text` (16:9 Intro)
4. `CTA Text` & `URL / Handle Text` (9:16 Outro, 16:9 Outro footer)
5. `Show Card Zone Guides` toggle (16:9 Outro — default **ON** inside timeline preview? No: default **OFF** on export!)
6. `Exit Style` dropdown: `Hold for Cut / Dissolve` / `Self-Fade Out`
7. `Audio Stem` dropdown: `Full Mix` / `SFX Only` / `Mute`

**Naming convention:**
```text
CP_<Type>_<Aspect>_<Res>_<FPS>_<Theme>_<Variant>_v01.<ext>
```
Examples:
- `CP_Intro_16x9_4K_30fps_Light_Hold_v01.mov`
- `CP_Intro_9x16_1080x1920_30fps_Alpha_Sting_v01.mov`
- `CP_Outro_16x9_4K_30fps_Dark_EndScreen_v01.mov`
- `CP_Outro_9x16_1080x1920_30fps_Light_EndCard_v01.mov`
- `CP_Audio_Intro_16x9_Mnemonic_48k24b_v01.wav`

---

## 10. QA & Sign-Off Checklist

- [ ] **Exact frame counts & beats:** `90 f`, `54 f`, `360 f`, `75 f`, `120 f` match beat sheets with zero drift at `30 fps`.
- [ ] **Vector & matte hygiene:** Bookmark V-notch keeps true angle on every frame; no letter edge bleeds across `WORDMARK_MATTE` or overlaps the coin during `SYM_GROUP_NULL` shift; no judder on bold verticals.
- [ ] **Alpha cleanliness:** Test Straight-alpha `.mov` over `#808080` gray, bright daylight B-roll, and dark studio footage — zero white/black edge fringing.
- [ ] **Color & gamma parity:** Compare master plate hex values in After Effects, QuickTime, Chrome, YouTube Studio private upload, and iOS Photos — zero washed-out blacks.
- [ ] **Live safe-zone verification:** Overlay real Shorts, Reels, and TikTok UI screenshots on 9:16 exports; test actual YouTube Studio End Screen widgets over 16:9 Outro.
- [ ] **Phone-scale legibility:** Play 9:16 at actual phone width (`~390 pt`); coin-bookmark notch remains distinguishable, CTA/URL crisp without squinting.
- [ ] **Audio checks:** Mono fold-down check (no phase cancellation), iPhone speaker check at 40% volume, `-14 LUFS / -1.0 dBTP` verified, zero click/pop on `f00` or final frame.
- [ ] **First-frame safety:** Solid plate / clean alpha on `f00` so platforms grabbing frame 0 never show a clipped mid-transition frame.

---

*Next step to kick off production:* send the layered logo `.ai`/`.svg`, finalized hex palette, font files, exact CTA/handle copy, and approve whether 9:16 uses the default horizontal lockup or a stacked variant.
