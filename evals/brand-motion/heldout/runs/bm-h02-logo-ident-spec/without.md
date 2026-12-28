# Clearpenny — Production Motion Specification (Intro & Outro Idents)

**Version:** 1.0  
**Scope:** Video Intro, Transition Stinger, and Outro Idents for **16:9 YouTube episodes** and **9:16 vertical clips** (Shorts, Reels, TikTok), plus audio-only sonic-mark reuse for the podcast feed.  
**Logo assumption:** Horizontal primary lockup — flat geometric **coin-and-bookmark symbol** (left) + **bold sans wordmark** (right).

---

## 1. Motion Direction & Principles

- **Personality:** Editorial precision and tactile stationery — calm, crisp, trustworthy. Built to feel like a well-printed masthead meeting a physical coin resting cleanly on felt.
- **Core Mechanic (*Seat & Reveal*):** The coin registers in place, the bookmark seats flush along its slot axis while maintaining negative-space separation, a transient hairline marks the split, and the wordmark unmasks crisply rightward off that edge.
- **Flat Vector Discipline:** Keep all edges razor-sharp. **Zero** gradients, drop shadows, bevels, glows, fake 3D coin flips, lens flares, particle bursts, or squash-and-stretch.
- **Motion Blur:** **OFF** by default (preserves geometric crispness at both 1080p and mobile feed sizes).
- **Overshoot:** **0%** on all transforms. Critically damped settles only — authoritative, never bouncy.

---

## 2. Deliverables Matrix & Technical Specs

**Primary Master Frame Rate:** `30 fps` (`33.33 ms/frame`), progressive.  
**Frame Rate Adaptation:**
- **60 fps timelines:** Multiply every frame value below by `2×` (exact).
- **24 / 23.976 fps timelines:** Multiply by `0.8×` and round to nearest frame (note exact adjusted totals below).

| Asset ID | Aspect | Master Res | Duration (30 fps) | 24 fps Eq. | Bg / Alpha | Purpose |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `intro-full` | 16:9 | `3840×2160` (scale `1920×1080`) | `2.40 s` (`72 f`) | `58 f` (`2.42 s`) | Opaque (Light & Dark) | Full YouTube episode intro |
| `intro-short` | 9:16 | `1080×1920` (`2160×3840` opt.) | `1.20 s` (`36 f`) | `29 f` (`1.21 s`) | Opaque (Light & Dark) | Fast Shorts/Reels/TikTok hook bumper |
| `intro-stinger` | 16:9 & 9:16 | Match above | `1.50 s` (`45 f`) | `36 f` (`1.50 s`) | Straight Alpha (RGB+A) | Cut-covering overlay after cold open |
| `outro-endscreen` | 16:9 | `3840×2160` (scale `1920×1080`) | `6.00 s` (`180 f`)* | `144 f` (`6.00 s`) | Opaque (Light & Dark) | YouTube End Screen slate |
| `outro-short` | 9:16 | `1080×1920` | `2.40 s` (`72 f`) | `58 f` (`2.42 s`) | Opaque (Light & Dark) | Vertical clip sign-off + CTA token |
| `outro-close` | 16:9 & 9:16 | Match above | `2.00 s` (`60 f`) | `48 f` (`2.00 s`) | Opaque (Light & Dark) | Non-End-Screen platforms / promos |
| `bug-corner` | 16:9 & 9:16 | `400×400` symbol module | Loopable static | — | Straight Alpha (RGB+A) | Persistent corner watermark (`85–90%` opacity) |
| `stills` | 16:9 & 9:16 | Master res + `SVG` | Static | — | Opaque + Alpha PNG | Reduced-motion fallback & decks |

*\*`outro-endscreen` meets YouTube’s `5 s` minimum End Screen duration out of the box. Editors may freeze-frame `f179` (with optional ambient audio bed) to extend up to `20 s` without re-rendering.*

### Export & Source Formats
- **Opaque Masters:** Apple ProRes 422 HQ (`.mov`), **Rec.709** (`gamma 2.4`, NCLC `1-1-1` tagged), 48 kHz / 24-bit PCM stereo embedded.
- **Alpha Overlays (`intro-stinger`, `bug-corner`):** Apple ProRes 4444 (`.mov`), **Straight (Unmultiplied)** alpha, RGB+A, no background layer.
- **Review / Direct-Upload Proxy:** H.264 (`.mp4`), High Profile, `yuv420p`, CRF `16–18` (or VBR 2-pass `25–35 Mbps` 4K / `12–16 Mbps` 1080p), AAC `320 kbps`.
- **Audio Stems:** Standalone `48 kHz / 24-bit .wav` — (1) Full Mix, (2) Dry SFX Only, (3) Music/Tone Tail Only (where applicable).
- **Source Package:** Collected After Effects `.aep` (or Rive / Cavalry / Remotion equivalent) + clean master layered `.svg` with unflattened vectors.

---

## 3. Brand Tokens & Layer Preparation

Replace placeholders with Clearpenny’s finalized brand system; **do not substitute unapproved colors or fonts.**

### Color Role Tokens (Export both Light & Dark themes)
| Token | Role | Contrast / Separation Rule |
| :--- | :--- | :--- |
| `bg_primary` | Solid flat background plate | Solid fill (optional paper grain toggle `≤ 1.5%` opacity; **OFF** for alpha exports) |
| `fg_wordmark` | Bold sans wordmark + CTA text | `≥ 4.5:1` vs. `bg_primary` (target `≥ 7:1` for mobile downscaling) |
| `symbol_coin` | Flat geometric coin fill | `≥ 3:1` vs. `bg_primary` |
| `symbol_bookmark` | Flat geometric bookmark fill | `≥ 3:1` vs. `bg_primary`; must stay distinct from `symbol_coin` in 1-color knockouts via negative-space gap |
| `accent_rule` | Transient reveal hairline (`2 px` @ 1080p / `4 px` @ 4K) | `symbol_bookmark` or `fg_wordmark` at `25%` opacity (renders to `0%` opacity on final lockup) |
| `bg_card_well` *(opt.)* | Subtle End Screen slot well (default **OFF**) | `±3%` luminance delta from `bg_primary` |

### Required Vector Hierarchy
Import straight from the master brand `.svg` (never re-typeset the wordmark; preserve exact optical kerning):

```text
LOCKUP_ROOT              (Null / transform root; center-left baseline or optical center)
├── SYMBOL_GROUP         (Null; anchor = optical center of coin + bookmark combined)
│   ├── COIN_BASE        (Vector; anchor = geometric center of coin disc)
│   ├── COIN_INNER       (Optional internal mark/rim; parented rigidly to COIN_BASE)
│   ├── SYMBOL_CUTOUT    (Track matte / negative-space cutout protecting coin–bookmark gap)
│   └── BOOKMARK_SHAPE   (Vector; anchor = top-center edge where bookmark seats)
├── DIVIDER_RULE         (2 px/4 px vector bar; anchor = center; X = matte left edge)
├── WORDMARK_MATTE       (Hard-edged rect, 0 px feather; left edge aligned to DIVIDER_RULE)
├── WORDMARK_GROUP       (Null; masked by WORDMARK_MATTE)
│   └── WORDMARK_FILL    (All wordmark glyphs as single crisp compound/group, 0 stroke)
├── CTA_GROUP            (Outro only; live font from brand family or verified outlined vector)
└── BG_PLATE             (Full-bleed solid; excluded from alpha renders)
```

> **Gap Rule:** `SYMBOL_CUTOUT` must move in lockstep with `BOOKMARK_SHAPE` whenever the two shapes cross or overlap during `intro` / `outro` beats so the negative-space channel never collapses into mud.

---

## 4. Scaling Unit (`U`), Layouts & Safe Zones

Express all travel distances as multiples of **`U` = rendered height of the symbol (`SYMBOL_GROUP`)** so motion reads identically at `1080p`, `4K`, and `9:16`.

### 4.1 16:9 Landscape (`1920×1080` ref. — multiply coordinates by `2×` for 4K)
- **Title-Safe Margin:** `10%` (`x: 192..1728`, `y: 108..972`).
- **Intro Hero Lockup:**
  - Anchor / Optical Center: `(960, 540)` (adjust `±4–6 px` Y visually if ascenders/descenders shift weight).
  - Target Height: **`U = 130 px`** (`12%` of canvas height; `260 px` @ 4K).
  - **Width Clamp:** If `lockupWidth > 845 px` (`44%` of canvas width), scale lockup proportionally down until `lockupWidth = 845 px` and update `U` to the resulting symbol height.
- **Outro YouTube End Screen Layout (`1920×1080`):**
  - Clear edge buffer: `140 px` L/R (`> YouTube ~5%` edge safe), bottom `≥ 230 px` clear of hover scrubber.

```text
+-------------------------------------------------------------------+ 0
|                       [Header: Lockup]                            | y=150..234 (U ≈ 84 px)
|                        center (960,192)                           |
|                                                                   |
|   +--------------------+    .--.    +--------------------+        | y=368
|   |   Video / Playlist |   (Sub )   |   Video / Playlist |        |
|   |    576 x 324 px    |   (260 )   |    576 x 324 px    |        |   Subscribe center
|   |    x: 140..716     |    '--'    |    x: 1204..1780   |        |   (960, 530)
|   +--------------------+            +--------------------+        | y=692
|                                                                   |
|              [CTA / Newsletter URL  center (960,816)]             | y=790..842
|                    (keep bottom 238 px clear)                     |
+-------------------------------------------------------------------+ 1080
0   140                716  830  1090 1204              1780     1920
```

- *Alternative 2-card End Screen (no Subscribe circle):* Two `640×360 px` cards at `x: 224..864` and `x: 1056..1696`, `y: 360..720` (`192 px` center gap).
- **Important:** Place End Screen slot rectangles on a **non-rendering guide layer** (`GUIDE_END_SCREEN`) so editors do not bake floating boxes behind YouTube's actual elements. Only enable `bg_card_well` if explicitly approved.

### 4.2 9:16 Vertical (`1080×1920`)
Designed for the **worst-case UI union** across YouTube Shorts, Instagram Reels, and TikTok:
- Top clear: **`220 px`** (status / audio bar)
- Bottom clear: **`420 px`** (handle, caption, subscribe CTA, scrubber)
- Right clear: **`160 px`** (like / comment / share rail)
- Left clear: **`64 px`** (edge cushion)

```text
+-------------------------------+ 0
|        TOP UI CLEAR           | 0..220 px
|-------------------------------| 220
|                               |
|                               |
|    +---------------------+    | y≈760–840 (40–44% down)
|    |  Clearpenny Lockup  |    | x centered at 540, width ≤ 734 px
|    |  (173 px L/R safe)  |    | (clears 160 px right rail symmetrically)
|    +---------------------+    |
|     [Outro 2-line CTA]        | y=900..1020 (Outro only)
|                               |
|-------------------------------| 1500
|       BOTTOM UI CLEAR         | 1500..1920 px
+-------------------------------+ 1920
0   173        540        907  1080  (right rail starts at x=920)
```

- **Horizontal Lockup Policy:** Keep the horizontal lockup (symbol left, wordmark right) in 9:16 whenever width allows crisp legibility — target `lockupWidth = 68%` (`734 px`, leaving `173 px` left/right margins and clearing the `160 px` right rail while staying visually centered at `x = 540`).
- **Stacked Fallback (Conditional):** Only create a stacked 9:16 variant if Clearpenny’s brand guidelines explicitly permit vertical stacking *and* the horizontal wordmark cap-height drops below **`24 px` at `1080×1920`** (fails mobile thumbnail legibility).
- **Outro 9:16 Layout:** Lockup center `(540, 760)` (`width ≤ 648 px` / `60%`); max 2-line CTA block centered `(540, 960)` (`36–40 px`, medium/semibold sans, e.g., Line 1: `[Podcast · Newsletter]`, Line 2: `[clearpenny.com]`).

---

## 5. Easing Curves & Timing Tokens

| Token | Use | Cubic-Bezier | After Effects Equivalent (Speed / Influence) |
| :--- | :--- | :--- | :--- |
| `ease-settle` | Hero arrivals, wordmark unmask, bookmark seat, center glide | `(0.16, 1.00, 0.30, 1.00)` | Out: `0 / 16%` · In: `0 / 85%` |
| `ease-snap` | Coin opacity/scale pop, divider draw, quick 9:16 beats | `(0.22, 1.00, 0.36, 1.00)` | Out: `0 / 22%` · In: `0 / 75%` |
| `ease-exit` | Divider retract, stinger wipe-out, `outro-close` tuck | `(0.70, 0.00, 0.84, 0.00)` | Out: `0 / 70%` · In: `0 / 16%` |
| `linear` | Subtle alpha fades *only* (never spatial motion) | `(0.00, 0.00, 1.00, 1.00)` | Linear |

---

## 6. Frame-by-Frame Choreography (`30 fps` Primary)

### 6.1 `intro-full` — 16:9 YouTube Episode (`0–72 f` · `0.00–2.40 s`)
No blank lead-in frames; action starts on **`f0`**.

```text
Frames:  0      10     20     30     40     50     60     72
Coin:    [======f0-18======]
Bkmrk:        [=======f8-28=======]
Rule:               [=16-24=][24-30][==30-40==]
Wordmk:               [========f18-42========]
Center:               [======f18-38======]
Hold:                                        [========f42-72========]
Audio:   ^puff    ^slide     ^COIN TAP  ^chord-end
```

| Frames | Time (s) | Layer | Property | From → To | Easing | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `0–8` | `0.00–0.27` | `COIN_BASE` | Opacity | `0% → 100%` | `ease-snap` | Fast readable mass by `f6` (`200 ms`) |
| `0–18` | `0.00–0.60` | `COIN_BASE` | Scale | `0.86 → 1.00` | `ease-settle` | Optional `Rotate: -15° → 0°` *only* if interior coin detail has clear orientation; otherwise `0°` |
| `8–14` | `0.27–0.47` | `BOOKMARK_SHAPE` | Opacity | `0% → 100%` | `ease-snap` | Enters through clipped slot matte above final rest |
| `8–28` | `0.27–0.93` | `BOOKMARK_SHAPE` | Position Y | `-0.35U → 0` | `ease-settle` | `SYMBOL_CUTOUT` moves identically to preserve clean gap |
| `16–24` | `0.53–0.80` | `DIVIDER_RULE` | Scale Y / Opacity | `0% → 100%` (`h = 1.15U`) | `ease-snap` | Draws symmetrically outward from lockup midline |
| `18–38` | `0.60–1.27` | `LOCKUP_ROOT` | Position X | `+0.35U* → 0` | `ease-settle` | *Recommended:* counter-shifts symbol from near-center to final left slot as wordmark reveals (tune exact `+X` so `SYMBOL_GROUP` alone is optically centered at `f0–18`) |
| `18–42` | `0.60–1.40` | `WORDMARK_FILL` | Position X (masked) | `-0.28U → 0` | `ease-settle` | `100%` opacity; hard-cropped out of `WORDMARK_MATTE` left edge (no soft fade, no stretch) |
| `30–40` | `1.00–1.33` | `DIVIDER_RULE` | Opacity | `100% → 0%` | `ease-exit` | Clears completely before hold — final mark stays pure |
| `42–72` | `1.40–2.40` | All layers | Static Hold | — | — | `1.00 s` rock-steady read; ready for hard cut to episode |

### 6.2 `intro-short` — 9:16 Vertical Clips (`0–36 f` · `0.00–1.20 s`)
No `DIVIDER_RULE` and no `LOCKUP_ROOT` center shift — stays anchored at final `(540, 840)` coordinates from `f0` for maximum phone-scale clarity.

| Frames | Time (s) | Layer | Property | From → To | Easing |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `0–5` | `0.00–0.17` | `COIN_BASE` | Opacity | `0% → 100%` | `ease-snap` |
| `0–10` | `0.00–0.33` | `COIN_BASE` | Scale | `0.90 → 1.00` | `ease-snap` |
| `3–14` | `0.10–0.47` | `BOOKMARK_SHAPE` | Position Y / Opacity | `-0.25U → 0` / `0 → 100%` | `ease-snap` |
| `8–20` | `0.27–0.67` | `WORDMARK_FILL` | Position X (masked) | `-0.20U → 0` | `ease-settle` |
| `20–36` | `0.67–1.20` | All layers | Static Hold | — | Hard-cut tail |

### 6.3 `intro-stinger` — Alpha Transition Overlay (`0–45 f` · `0.00–1.50 s`)
Exported ProRes 4444 (Straight Alpha) for cutting between cold open and episode body.

| Frames | Time (s) | Layer | Action |
| :--- | :--- | :--- | :--- |
| `0–10` | `0.00–0.33` | `WIPE_PANEL` (`bg_primary`) | Flat rectangular wipe enters L→R (`16:9`) or B→T (`9:16`), `ease-settle` |
| **`12–28`** | **`0.40–0.93`** | **Cut-Cover Window** | **`100%` opaque full-frame coverage.** Place underlying timeline edit cut inside `f12–28` (target midpoint **`f18`**). |
| `8–30` | `0.27–1.00` | `LOCKUP_ROOT` | Plays compressed `intro-short` timing centered on `WIPE_PANEL` (hold `f20–30`) |
| `30–45` | `1.00–1.50` | `WIPE_PANEL` + `LOCKUP_ROOT` | Flat wipe exits in the same travel direction (trailing edge sweeps clear to `0%` alpha at `f45`), `ease-exit` |

### 6.4 `outro-endscreen` — 16:9 YouTube (`0–180 f` · `0.00–6.00 s`)
Assembles directly inside the compact header slot (`y = 192`, `U ≈ 84 px`) so End Screen elements never collide with a moving hero logo.

| Frames | Time (s) | Layer | Property | From → To | Easing | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `0–12` | `0.00–0.40` | `BG_PLATE` | Wipe / Cut | Flat wipe-in *or* hard cut | `ease-snap` | Provide hard-cut option in AE comp toggle |
| `0–14` | `0.00–0.47` | `COIN_BASE` | Scale / Opacity | `0.90 → 1.00` / `0 → 100%` | `ease-snap` | Header lockup slot `(960, 192)` |
| `4–18` | `0.13–0.60` | `BOOKMARK_SHAPE` | Position Y / Opacity | `-0.28U → 0` / `0 → 100%` | `ease-settle` | Syncs with resolving audio cadence |
| `8–28` | `0.27–0.93` | `WORDMARK_FILL` | Position X (masked) | `-0.24U → 0` | `ease-settle` | Hard matte reveal |
| `20–36` | `0.67–1.20` | `CTA_GROUP` | Position Y / Opacity | `+16 px → 0` / `0 → 100%` | `ease-settle` | URL / newsletter line at `(960, 816)`; optional `bg_card_well` fades `0 → 100%` |
| `36–180` | `1.20–6.00` | All layers | Static Hold | — | — | **No fade-out at `f180`** so YouTube End Screen cards stay active through final frame; extendable to `20 s` via `f179` freeze |

### 6.5 `outro-short` — 9:16 Vertical Clips (`0–72 f` · `0.00–2.40 s`)
- `0–10 f`: `BG_PLATE` bottom-up flat wipe (`ease-snap`) or hard cut.
- `4–14 f`: `COIN_BASE` (`scale 0.90 → 1.00`, `opacity 0 → 100%`, `ease-snap`) at lockup center `(540, 760)`.
- `8–20 f`: `BOOKMARK_SHAPE` (`y: -0.25U → 0`, `opacity 0 → 100%`, `ease-settle`).
- `12–26 f`: `WORDMARK_FILL` (`x: -0.22U → 0`, `ease-settle`).
- `20–34 f`: `CTA_GROUP` (2-line max, `y = 900..1020`, `y: +16 px → 0`, `opacity 0 → 100%`, `ease-settle`).
- `34–72 f`: Static hold (`1.27 s`).  
  *Retention note:* For Shorts edited to loop seamlessly back to frame `0`, skip `outro-short` and keep `bug-corner` subtle over the last `2–3 s` instead.

### 6.6 `outro-close` — Non-End-Screen Platforms (`0–60 f` · `0.00–2.00 s`)
- `0–28 f`: Centered lockup assembles (same timing as `outro-endscreen` header, scaled to hero size `U`).
- `28–48 f`: Static hold (`0.67 s`).
- `48–60 f`: Clean tuck exit — `LOCKUP_ROOT` `scale 1.00 → 0.96`, `opacity 100% → 0%` (`ease-exit`). Optional variant: bookmark slides downward off coin while `BG_PLATE` holds.

---

## 7. Corner Watermark (`bug-corner`)

- Reuse `SYMBOL_GROUP` alone (no wordmark) at `~48–56 px` tall (`1080p`) / `~72 px` (`9:16`), exported static Straight Alpha + optional `10 f` fade-in/out.
- Placement: `16:9` bottom-right (`x = 1808, y = 968`, inside `10%` margin clear of YouTube watermark slot); `9:16` top-left (`x = 96, y = 256`, clears top chrome + right rail). Set opacity `85–90%` in edit.

---

## 8. Sound Design & Sonic Logo Spec

**Palette:** Warm, dry, acoustic-minimal — paper, wood, felt, soft plucked harmonic. **Avoid:** metallic cash-register rings, slot-machine clinks, synth risers, sub-bass booms, long hall reverbs.

| Cue / Frame (30 fps) | Asset | Sonic Element | Character & Envelope |
| :--- | :--- | :--- | :--- |
| `f0–6` (`0.00–0.20 s`) | `intro-full` | Muted air/wood transient | Soft damped onset (`-24 dBFS` peak), high-passed `120 Hz` |
| `f10–14` (`0.33–0.47 s`) | `intro-full` | Dry cardstock slide | Subtle tactile brush (`~120 ms`), low volume |
| **`f27–29` (`0.90–0.97 s`)** | **`intro-full`** | **Signature coin-on-felt tap** | **Single crisp damped tap:** fundamental `300–500 Hz`, transient `1.8–3.2 kHz`, tail `< 180 ms` |
| `f20–42` (`0.67–1.40 s`) | `intro-full` | 2-note resolving interval | Warm muted marimba / soft Rhodes, ascending major 6th or 5th, dry room (`< 250 ms` decay) |
| `f13` (`0.43 s`) | `intro-short` | Condensed slide + coin tap | Single-note gentle harmonic tag; full tail finishes `≤ 0.9 s` |
| `f26–30` (`0.87–1.00 s`) | `outro-endscreen` | Inverted 2-note cadence | Descending 5th resolving to root; decays cleanly by `f90` (`3.0 s`), leaving `f90–180` silent (or optional `-28 dBFS` warm loopable bed stem) |

### Mix & Delivery Standards
- **Integrated Loudness:** **`-14 LUFS`** on full YouTube/social mixes; **`-18 LUFS`** on standalone SFX/music stems so editors can lay them under `-16 LUFS` podcast dialogue / `-14 LUFS` YouTube VO cleanly.
- **True Peak Ceiling:** **`≤ -1.0 dBTP`**.
- **High-Pass Filter:** `80–100 Hz` (`12 dB/oct`) on SFX so tiny phone speakers never buzz.
- **Mono Compatibility:** Verify full mix folded to mono — zero phase cancellation on the coin tap or harmonic interval.
- **Podcast Reuse:** Deliver the `intro-full` sonic mark (`1.40 s`) and `outro` sting (`2.40 s`) as standalone `.wav` stems for audio-only episodes.

---

## 9. Quality, Accessibility & Anti-Patterns

- **Photosensitivity:** Zero flashing, zero luminance alternation `> 3 Hz`. Flat background swaps are single transitions only.
- **Small-Screen Legibility Test:** Render & inspect `intro-full` and `outro-short` scaled down to **`320 px` wide** — wordmark counters and bookmark notch must stay readable without mushing.
- **Alpha Hygiene:** Inspect ProRes 4444 overlays over `#000000`, `#FFFFFF`, and high-contrast B-roll to confirm zero dark/white edge fringing.
- **Color Check:** Confirm exported `.mp4` and `.mov` match reference swatch luminance inside QuickTime Player, Chrome, and Premiere/Resolve (no gamma washout).

**Do Not Do:**
- Do **not** flip the coin in 3D, add metallic shine sweeps, or wobble the bookmark.
- Do **not** animate wordmark letters individually (breaks editorial authority).
- Do **not** add blank padding frames before `f0` on any intro.
- Do **not** bake End Screen card outlines onto the default `outro-endscreen` master.
- Do **not** bake a fade-to-black at the end of `outro-endscreen`.

---

## 10. File Naming & Pre-Flight QA

### Filename Schema
`clearpenny_[asset]_[aspect]_[res]_[fps]_[theme]_[mix|sfx|alpha]_v[NN].[ext]`

Examples:
- `clearpenny_intro-full_16x9_4k_30fps_light_mix_v01.mov`
- `clearpenny_intro-short_9x16_1080x1920_30fps_dark_mix_v01.mov`
- `clearpenny_intro-stinger_16x9_4k_30fps_dark_alpha_v01.mov`
- `clearpenny_outro-endscreen_16x9_4k_30fps_light_sfx_v01.wav`
- `clearpenny_still-lockup_9x16_1080x1920_light_alpha_v01.png`

### Pre-Flight Sign-Off Checklist
- [ ] Frame counts match exact table values (`72 / 36 / 45 / 180 / 72 / 60 f` @ `30 fps`).
- [ ] First visible movement begins on **`f0`** (`intro-full` & `intro-short`); no dead lead frames.
- [ ] Negative-space gap between `COIN_BASE` and `BOOKMARK_SHAPE` holds crisp across every intermediate frame.
- [ ] `DIVIDER_RULE` reaches `0%` opacity before static hold begins.
- [ ] `outro-endscreen` tested with live mock YouTube End Screen cards (no overlaps, clear bottom scrubber band).
- [ ] `9:16` exports verified behind Shorts, Reels, and TikTok UI overlay templates.
- [ ] Alpha exports verified straight/unmultiplied over dark, light, and noisy footage; `bug-corner` clear of UI chrome.
- [ ] Audio passes `-14 LUFS` / `≤ -1.0 dBTP` / mono fold-down check; SFX coin tap hits cleanly on bookmark seat (`f27–29` / `f13`).
- [ ] Rec.709 `1-1-1` tags checked on QuickTime + YouTube unlisted test upload.

---

## 11. Open Inputs Required Before Animation Begins

1. **Master Vector Logo:** Final `.svg` / `.ai` / `.eps` with clean coin/bookmark separation, confirmed font file (or outlined wordmark), and policy on whether a stacked 9:16 lockup is permitted.
2. **Brand Palette Values:** Final hex/RGB tokens for Light and Dark themes (plus which theme serves as primary).
3. **Show Timeline Frame Rate:** Confirm whether episodes edit at `24`, `29.97`, `30`, or `60 fps`.
4. **Outro CTA Copy & Destination:** Exact phrasing, newsletter/podcast URL, and social handle for `outro-endscreen` and `outro-short`.
5. **Sonic Sign-Off:** Confirm the dry acoustic tactile palette (coin-on-felt + muted 2-note cadence) or provide an existing podcast theme stem to derive the sonic tag from.
