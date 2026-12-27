**Assumptions:** Flat vector logo (coin + bookmark symbol left, bold sans wordmark right), no supplied hex palette or audio logo yet, light/dark/one-color surfaces required, `30 fps` master timeline, sound-off readable by default.

---

## 1. Movement Thesis & Physics

**Physical referent:** A heavy coin dropping cleanly into a ledger slot, followed by a bookmark clasp seating onto a page edge — decisive mechanical alignment, zero wobble.

| Rule | Spec |
|---|---|
| **Acceleration & settle** | Fast immediate departure from frame 0, long weighted deceleration, **zero overshoot** (`y <= 1.0` strictly). |
| **Travel & axis discipline** | Two orthogonal axes only: **vertical downward** for the coin-and-bookmark symbol; **horizontal rightward** out of a hard vertical mask for the wordmark. No diagonals, no arcs, no scaling bounces. |
| **Timing contrast** | Tight symbol assembly (~0.6–0.8 s) paired with a crisp beat of separation before the wordmark wipes into a still, unhurried hold (0.6–1.0 s). |
| **Primary easing curve** | **`cubic-bezier(0.16, 1.0, 0.30, 1.0)`** (high initial velocity from frame 0, zero slope at rest, zero overshoot). Use in CSS/Motion/Rive as written; in After Effects graph editor, set ease-out with zero resting speed, ~70% incoming influence, and matching steep initial departure (`P1 = [0.16, 1.0]`, `P2 = [0.30, 1.0]`). |
| **Explicit trade-off** | This zero-overshoot, orthogonal posture communicates editorial calm and dependability, at the cost of lower grab-attention loudness inside chaotic, bounce-heavy vertical social feeds. |

**Do not add:** elastic bounce/overshoot, neon glows, lens flares, drop shadows, bevels, motion blur streaks, `360°–720°` coin flips, cash-register chimes, or simultaneous fade-and-scale of symbol + wordmark.

---

## 2. Distinctiveness & Surface Polarity

- **Competitor-swap check:** Put a loud day-trading app or comedy podcast mark onto these rules and the restraint immediately feels too quiet and ledger-like; put a generic fintech template mark on them and the coin-drop-to-bookmark-edge mask axis disappears because nothing aligns to those two shapes.
- **Invariants (never change):** (1) coin drops before bookmark seats, (2) symbol locks completely before the wordmark wipes right from the clear-space edge, (3) zero overshoot (`cubic-bezier(0.16, 1.0, 0.30, 1.0)`), (4) crisp resting lockup with zero fade-out to black.
- **Variables (may flex by format):** total duration (`1.80 s` intro vs. `2.80 s` outro), stagger gap (`5` vs. `7` frames), optional handle line on outro, matte vs. alpha export.
- **Recognition note:** Viewer recall and trust impact are **unknown** without testing — validate muted clips with a small sample of target readers/listeners before locking campaign variations.

| Mode | Surface | Rule |
|---|---|---|
| **Expressive (this spec)** | Video intro/outro idents, YouTube & short-form clips | `1.80–2.80 s` total, staged symbol → wordmark choreography, optional single audio detent. |
| **Productive (boundary)** | Newsletter site, web archive, player controls, signup forms | Keep UI transitions fast (`~100–250 ms`), short travel, silent, zero overshoot. Never paste the `1.8 s+` ident timing onto buttons, drawers, or frequent page loads. |

---

## 3. Geometry Prep & Reveal Archetype

**Chosen archetype:** **Geometric mask / clip reveal** paired with a **sequential kinetic lockup** (matches solid flat primitives without adding stroke-tracing or shape-morphing clutter).

- **Required vector layer separation (import as clean named groups before keyframing):**
  1. `matte_bg` — solid brand surface (omitted on alpha masters)
  2. `symbol_coin` — flat coin primitive only (locked proportions, no squash/stretch)
  3. `symbol_bookmark` — flat bookmark primitive (separate from coin so it moves on its own beat)
  4. `mask_symbol_slot` — invisible hard rectangular mask aligned to the symbol bounding box (clips coin & bookmark travel cleanly above/behind edges)
  5. `wordmark_text` — outlined bold sans wordmark grouped as one solid block (single horizontal pass, never per-letter bounce)
  6. `mask_wordmark_edge` — invisible hard vertical mask flush with the symbol's right clear-space boundary
  7. `optional_handle` — outro only, separate layer for newsletter URL / podcast handle
- **Vector / SVG reuse rules (if ported to web/Lottie):** Set `transform-box: fill-box; transform-origin: center;` before any transform; avoid `transition: all` (animate only `transform`, `opacity`, `clip-path`); bind fills to `currentColor` or `--mark-fg` / `--mark-bg` instead of hardcoded hex; keep animation ending with `forwards` on the resting lockup.
- **Detail floor:** Keep interior cutouts and the gap between coin and bookmark at **`>= 2 px` at 1080p** (`>= 4 px` at 4K) so H.264/AV1 mobile compression never fuses shapes.

---

## 4. Production Timeline (`30 fps` Master)

Measure travel in multiples of **`H`** (the rendered height of the **symbol** in that export) so motion feels identical across 16:9 and 9:16 without scaling pixel distances linearly.

*Frame-rate conversion:* `60 fps` doubles all frame indices (identical ms). `24 fps` multiplies frame indices by `0.8` rounded to the nearest frame (`1.80 s` ≈ `43 f`, `2.80 s` ≈ `67 f`).

### A. Intro Ident — `1.80 s` (`54 frames`, `F00–F53`)

*Starts moving on Frame 0 so viewers never hit a static pre-roll stall. Transitions directly into episode footage.*

| Beat | Layer | Keyframes (`30 fps`) | Time (`ms`) | Motion & Mask | Easing |
|---|---|---|---|---|---|
| **1. Coin seat** | `symbol_coin` | `F00 → F14` | `0 → 467` | Moves **down `0.45 × H`** into final Y inside `mask_symbol_slot`. Opacity `100%` on opaque mattes (`0 → 100%` over `F00–F03` on alpha overlays only). | `[0.16, 1.0, 0.30, 1.0]` |
| **2. Bookmark latch** | `symbol_bookmark` | `F05 → F19` | `167 → 633` | `5 f` (`167 ms`) offset. Moves **down `0.35 × H`** inside `mask_symbol_slot`, locking flush against `symbol_coin` at `F19`. | `[0.16, 1.0, 0.30, 1.0]` |
| **Audio cue** *(opt.)* | `sfx_detent` | **`F19`** | **`633`** | Single muted detent peak hits exact lock frame (see Section 6). | — |
| **3. Wordmark wipe** | `wordmark_text` | `F20 → F36` | `667 → 1,200` | Starts only after symbol locks. Moves **right `0.18 × H`** into final X from behind `mask_wordmark_edge` at `100%` opacity. | `[0.16, 1.0, 0.30, 1.0]` |
| **4. End-hold** | Full lockup | `F36–F53` (`18 f`) | `1,200 → 1,800` | Completely motionless resting lockup (`600 ms` hold). | Static |
| **Handoff out** | Episode cut | After `F53` | `1,800` | **Hard cut** directly onto Episode A-roll Frame 0 — or, using the alpha master, run an `8 f` (`267 ms`) solid brand-surface horizontal wipe revealing live footage. **Never fade to blank/black.** | Cut / `[0.70, 0.0, 0.84, 0.0]` |

### B. Outro Ident / End Card — `2.80 s` (`84 frames`, `F00–F83`)

*Slightly calmer cadence with a full `1.00 s` resting hold for end-card readability and optional handle/URL.*

| Beat | Layer | Keyframes (`30 fps`) | Time (`ms`) | Motion & Mask | Easing |
|---|---|---|---|---|---|
| **1. Coin seat** | `symbol_coin` | `F00 → F18` | `0 → 600` | Moves **down `0.45 × H`** into final Y inside `mask_symbol_slot` (`100%` opacity on matte; `0 → 100%` `F00–F03` on alpha). | `[0.16, 1.0, 0.30, 1.0]` |
| **2. Bookmark latch** | `symbol_bookmark` | `F07 → F25` | `233 → 833` | `7 f` (`233 ms`) offset. Moves **down `0.35 × H`** inside `mask_symbol_slot`, locking flush at `F25`. | `[0.16, 1.0, 0.30, 1.0]` |
| **Audio cue** *(opt.)* | `sfx_detent` | **`F25`** | **`833`** | Single muted detent peak hits exact lock frame; decays cleanly within `~200 ms`. | — |
| **Pause** | — | `F25 → F28` | `833 → 933` | `3 f` (`100 ms`) intentional breath before typography enters. | Hold |
| **3. Wordmark wipe** | `wordmark_text` | `F28 → F48` | `933 → 1,600` | Moves **right `0.18 × H`** from behind `mask_wordmark_edge` at `100%` opacity. | `[0.16, 1.0, 0.30, 1.0]` |
| **4. Handle line** *(opt.)* | `optional_handle` | `F40 → F53` | `1,333 → 1,767` | Only when editor enables URL/handle slot: slides **down `0.10 × H`** beneath wordmark through a tight mask clip. | `[0.16, 1.0, 0.30, 1.0]` |
| **5. End-hold** | Full lockup | `F54–F83` (`30 f`) | `1,800 → 2,800` | Completely motionless resting lockup (`1.00 s` hold; `1.20 s` from `F48` if handle is omitted). **Freeze-hold `F83`** if extending beneath YouTube end-screen cards. **Never fade out to blank.** | Static |

---

## 5. 16:9 vs. 9:16 Framing, Safe Zones & Scaling

Preserve the horizontal lockup (symbol left, wordmark right) in **both** aspect ratios unless a separately approved stacked logo master exists.

| Spec | `16:9` YouTube Master | `9:16` Shorts / Reels / TikTok Master |
|---|---|---|
| **Master / Delivery px** | `3840×2160` (4K) / `1920×1080` (HD), PAR `1.0` | `2160×3840` (4K) / `1080×1920` (HD), PAR `1.0` |
| **Lockup width** *(at 1080p)* | `760 px` (~`40%` of frame width; `1520 px` at 4K) | `720 px` (~`67%` of frame width; `1440 px` at 4K) — scaled up for phone viewing distance |
| **Lockup anchor center** *(at 1080p)* | `(960, 540)` dead center; on YouTube outro with end-screen cards, shift anchor up to `y = 400` or place cards clear of center lockup | `(540, 860)` — optically centered inside the `y = 250..1470` chrome-free vertical band |
| **Safe-zone margins** *(at 1080p)* | Action-safe: `96 px` L/R, `54 px` T/B (`5%`). Title-safe: `192 px` L/R, `108 px` T/B (`10%`). Outro: keep lockup clear of bottom `140 px` player scrub bar. | Top: `250 px` (status/search bar). Bottom: `450 px` (caption, handle, sound bar). Left: `64 px`. Right: `160 px` (action-button rail). A centered `720 px` lockup spans `x = 180..900`, leaving `180 px` clear on **both** sides. |
| **Travel scaling** | Use `× H` formulas above unchanged (`coin = 0.45 × H`, `bookmark = 0.35 × H`, `wordmark = 0.18 × H`). | Use **identical `× H` formulas** — do not enlarge travel distance to match `1920 px` canvas height. |
| **Corner bug / tiny badge** *(24–48 px)* | Drop all staggered motion; display static resting lockup or `150–200 ms` opacity fade. | Same — symbol-only static or crisp `150–200 ms` fade; zero mask choreography. |

---

## 6. Audio Cue & Sound-Off Parity

- **Mute-safe first:** Both idents must read cleanly with zero audio (social feeds and podcast previews start muted). Never gate pacing on audio tails.
- **Optional sonic cue:** One dry, tactile mechanical detent (soft muted coin-on-wood/brass tick + faint paper brush, `< 200 ms` tail, zero melodic fanfare, zero cash-register *cha-ching*).
  - Intro peak: **`F19` (`633 ms`)**.
  - Outro peak: **`F25` (`833 ms`)**.
- **Loudness & split stems:** Deliver video silent by default plus a separate synced **`48 kHz / 24-bit` WAV** stem aligned to `F00`. Normalize mixed bumper audio to **`-14 LUFS` integrated / `-1.0 dBTP` true peak** (or match host episode bed level; never autoplay on web embeds).

---

## 7. Export, Variants & Reduced Motion

Ship every variant for **both** Intro and Outro, **both** `16:9` and `9:16`, with zero baked-in shadows, gradients, or grain:

| Deliverable | Format / Codec | Notes |
|---|---|---|
| **Alpha overlay masters** | ProRes 4444 (`.mov`, Straight/Unmultiplied alpha, Rec. 709, 10-bit+) + WebM VP9 w/ alpha (preview/web) | Light-logo, dark-logo, and flat one-color (monochrome black & white) variants for dropping over A-roll or custom backgrounds. |
| **Opaque matte masters** | ProRes 422 HQ (`.mov`, Rec. 709) + H.264 `.mp4` (high bitrate, `yuv420p`) | Light-ground, dark-ground, and one-color variants using exact brand background hex so cuts never flash white. |
| **Resting poster frames** | PNG (`3840×2160` & `2160×3840`) | Exported from final hold frame (`Intro F53`, `Outro F83`) in light, dark, and one-color. Doubles as thumbnail & static fallback. |
| **Optional audio stem** | WAV (`48 kHz / 24-bit`) | Synced from `F00`, peak at `F19` (Intro) / `F25` (Outro); editors can mute/drop freely. |
| **Reduced-motion variant** | Static PNG or `150 ms` opacity cross-fade (`<= 150 ms`, zero translation/clip/mask movement) | Used whenever `prefers-reduced-motion: reduce` applies in web newsletter embeds, docs, or accessibility-friendly video players. |

**Naming convention:** `clearpenny_{intro|outro}_{16x9|9x16}_{light|dark|mono}_{alpha|matte|reduced}_{30fps|poster}.{ext}` (plus `clearpenny_{intro|outro}_sfx_detent_48k24b.wav`).

---

Supply the final brand hex values, outlined logo SVG/AI with separated coin/bookmark/wordmark layers, and preferred optional outro handle text to build the After Effects / Rive masters; test muted playback at phone scale on real clips before shipping.
