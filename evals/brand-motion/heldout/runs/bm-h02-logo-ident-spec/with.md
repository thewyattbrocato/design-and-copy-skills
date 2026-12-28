*Assumptions:* flat vector master logo with separate coin, bookmark, and bold sans wordmark layers; light, dark, and one-color grounds required; no supplied hex palette, typeface, or sonic logo; **30 fps** master timeline (Rec. 709), sound-off readable first.

---

## 1. Movement Thesis & Distinctiveness

**Physical reference:** A flat coin seating cleanly into a recessed slot, followed by a crisp printed bookmark sliding straight into place—editorial print clarity paired with measured weight, not hype-finance spectacle.

- **Acceleration & settle:** Firm departure with **zero-overshoot lock** (`cubic-bezier(0.16, 1.0, 0.30, 1.0)`). No elastic bounce, no spring wobble, no overshoot past 100%, no glows, flares, blurs, or 3D coin flips.
- **Travel & axis discipline:** Strictly orthogonal—vertical drop for the bookmark (page-insertion axis), centered radial matte for the coin, and horizontal wipe for the wordmark emerging from the symbol's right edge. Zero diagonal drift or multi-turn rotation.
- **Timing contrast:** Tight, staggered ~0.8–1.6 s build followed by a calm, completely still 0.5–1.0 s hold.
- **Accepted trade-off:** Quiet authority over loud scroll-stopping spectacle. On frantic social feeds, this restraint grabs less impulse attention than explosive coin bursts or kinetic bounces, trading flash for credibility across repeat episodes.

**Competitor-swap check:** Swap a rival finance brand onto generic "smooth fade + small bounce" rules and nothing breaks. Clearpenny resists a generic swap because the choreography depends directly on its own geometry: the coin boundary forms first (currency unit), the vertical bookmark drops straight into it (saving/reading), and the wordmark wipes past that vertical edge like printed text uncovered by a ribbon.

- **Invariants (never change):** zero-overshoot settle curve; coin → bookmark → wordmark beat separation (never simultaneous scale + fade); orthogonal mask axes.
- **Variables (flex by format):** total duration, hold length, overlay vs. full-slate ground, and horizontal-to-stacked lockup switch if phone legibility drops.
- **Recognition note:** Impact on brand recall or trust is **unknown** until tested; screen muted exports with a small group of real viewers (e.g., 5–10 newsletter readers) before locking a permanent sonic or pacing tweak.

**Scope boundary:** Keep these expressive curves and staged beats strictly inside low-frequency video idents and launch bumpers. Never reuse 1+ second curves or staggered reveals on web newsletter UI, player controls, buttons, or 16–32 px header marks (keep routine interface states at ~100–250 ms with zero flourish, and tiny marks static or a single <= 250 ms state change).

---

## 2. Reveal Archetype & Geometry Prep

**Single archetype:** **Geometric mask / clip reveal** staged as a **sequential kinetic lockup**—no stacked stroke tracing, shape morphs, or particle flourishes.

Clean the vector master before keyframing:

```text
logo_root                    (uniform scale only; aspect ratio locked)
├── symbol_group             (left anchor; transform-box: fill-box; transform-origin: center)
│   ├── coin_outer           (expanded flat fill; masked by circular iris coin_mask)
│   ├── coin_inner_detail    (optional rim/cutout parented flat to coin_outer; no independent drift)
│   └── bookmark_shape       (isolated layer above coin_outer; masked by bookmark_slot_mask)
├── wordmark_mask            (hard-edge rect matte flush to symbol right edge + clear-space gap)
├── wordmark_group           (bold sans wordmark paths as one unit; no per-letter scatter)
└── cta_group                (outro-only optional URL/handle below baseline; omitted on intros)
```

- **Mask hygiene:** Align `bookmark_slot_mask` to exact pixel boundaries so no 1 px fringe flashes before entry. If any inner line stays an unexpanded stroke rather than a fill, set `pathLength="1"`, `stroke-dasharray: 1`, intentional `stroke-linecap: butt`, and animate `stroke-dashoffset: 1 → 0`.
- **Integrity:** Never squash/stretch the coin or wordmark, and never run drop shadows, outer glows, bevels, or directional motion blur on the flat shapes.

---

## 3. Master Timing Curves & Frame-Rate Rule

| Role | Curve | Usage |
|---|---|---|
| **Primary lock (`ease-clear`)** | `cubic-bezier(0.16, 1.0, 0.30, 1.0)` | Coin matte/scale, bookmark drop, wordmark wipe, outro CTA |
| **Intro exit (`ease-exit`)** | `cubic-bezier(0.70, 0.0, 0.84, 0.0)` | Intro handoff exit only (never fade out outros) |
| **Soft cross-fade (`ease-fade`)** | `cubic-bezier(0.33, 1.0, 0.68, 1.0)` | Reduced-motion fallback and optional symbol handoff fade |

All frame numbers below use **30 fps** (`33.33 ms/frame`). For **24 fps** episode edits, convert from the millisecond values to the nearest frame; for **60 fps** clips, double the frame indices while holding exact millisecond durations.

---

## 4. Production Timelines (30 fps)

> Distances are expressed in `%` of element size with **1080p reference pixels** in parentheses (`1920×1080` for 16:9; `1080×1920` for 9:16). Multiply px values by 2 for 4K masters.

### A. 16:9 YouTube Intro — `1.80 s` (`54 f`)

Start motion on **frame 0** (never open on a blank plate). Prefer alpha-composited over live cold-open/establishing footage or an exact brand-surface matte matching the next shot.

| Beat | Layer(s) | Time (ms) | Frames | Keyframed Transform / Matte | Easing |
|---|---|---|---|---|---|
| 1. Coin settle | `coin_outer` + `coin_mask` | `0–367` | `f0–f11` | Radial matte `40% → 100%` diameter; `scale(0.94 → 1.00)`; `opacity: 1` from `f0` | `ease-clear` |
| 2. Bookmark seat | `bookmark_shape` | `167–500` | `f5–f15` | Inside `bookmark_slot_mask`: `translateY(-100% → 0%)` of bookmark height | `ease-clear` |
| 3. Wordmark wipe | `wordmark_group` + `wordmark_mask` | `400–967` | `f12–f29` | Rect mask width `0% → 100%` L→R; `translateX(-24 px → 0 px)` (~3% lockup width) | `ease-clear` |
| 4. Readable hold | Full lockup | `967–1533` | `f29–f46` | Completely static at `100%` opacity (`567 ms` hold; no idle pulse/zoom) | Hold |
| 5. Handoff exit | `wordmark_group`, `symbol_group` | `1533–1800` | `f46–f54` | Wordmark masks R→L (`100% → 0%`, `translateX(0 → -20 px)`) on `f46–f51`; symbol fades `100% → 0%` on `f48–f54` straight onto A-roll | `ease-exit` / `ease-fade` |

- **Optional audio sync peak:** `f29` (`967 ms`).

### B. 16:9 YouTube Outro — `2.60 s` (`78 f`)

Ends on the crisp, complete resting lockup—**never fade to black**.

| Beat | Layer(s) | Time (ms) | Frames | Keyframed Transform / Matte | Easing |
|---|---|---|---|---|---|
| 1. Coin settle | `coin_outer` + `coin_mask` | `0–467` | `f0–f14` | Radial matte `35% → 100%`; `scale(0.94 → 1.00)`; `opacity: 1` from `f0` | `ease-clear` |
| 2. Bookmark seat | `bookmark_shape` | `233–667` | `f7–f20` | Inside `bookmark_slot_mask`: `translateY(-100% → 0%)` | `ease-clear` |
| 3. Wordmark wipe | `wordmark_group` + `wordmark_mask` | `533–1233` | `f16–f37` | Rect mask width `0% → 100%` L→R; `translateX(-28 px → 0 px)` (~3.5% lockup width) | `ease-clear` |
| 4. Optional CTA | `cta_group` | `1100–1600` | `f33–f48` | Masked baseline rise `translateY(12 px → 0 px)`; `opacity: 0 → 1` (single short line, e.g., newsletter URL; omit on logo-only renders) | `ease-clear` |
| 5. Resting hold | Full lockup (+ CTA) | `1600–2600` | `f48–f78` | Completely static through final frame (`1.00 s` hold; `1.37 s` if CTA omitted) | Hold |

- **Optional audio sync peak:** `f37` (`1233 ms`).
- **YouTube end-screen extension:** Freeze `f78` as a static tail for 5–20 s as needed; reposition lockup into the upper-left/top-center safe band if end-screen video cards occupy the center.

### C. 9:16 Short-Clip Intro — `1.50 s` (`45 f`)

Timing scales **sub-linearly** (~17% tighter than 16:9, not resized proportionally). **Editorial note:** Do not delay a short clip's opening spoken hook with a full-screen card; composite transparently over live B-roll/hook footage or trigger right after the first hook sentence.

| Beat | Layer(s) | Time (ms) | Frames | Keyframed Transform / Matte | Easing |
|---|---|---|---|---|---|
| 1. Coin settle | `coin_outer` + `coin_mask` | `0–300` | `f0–f9` | Radial matte `45% → 100%`; `scale(0.94 → 1.00)`; `opacity: 1` | `ease-clear` |
| 2. Bookmark seat | `bookmark_shape` | `133–433` | `f4–f13` | Inside `bookmark_slot_mask`: `translateY(-100% → 0%)` | `ease-clear` |
| 3. Wordmark wipe | `wordmark_group` + `wordmark_mask` | `333–800` | `f10–f24` | Rect mask width `0% → 100%` L→R; `translateX(-20 px → 0 px)` (~2.6% lockup width) | `ease-clear` |
| 4. Readable hold | Full lockup | `800–1300` | `f24–f39` | Completely static (`500 ms` hold) | Hold |
| 5. Handoff exit | `wordmark_group`, `symbol_group` | `1300–1500` | `f39–f45` | Wordmark masks R→L (`f39–f43`); symbol fades `100% → 0%` (`f41–f45`) onto clip footage | `ease-exit` / `ease-fade` |

- **Optional audio sync peak:** `f24` (`800 ms`) — omit or duck under spoken hook VO.

### D. 9:16 Short-Clip Outro — `2.20 s` (`66 f`)

Loop-friendly close—do **not** fade to black before TikTok/Reels/Shorts auto-loop back to frame 0.

| Beat | Layer(s) | Time (ms) | Frames | Keyframed Transform / Matte | Easing |
|---|---|---|---|---|---|
| 1. Coin settle | `coin_outer` + `coin_mask` | `0–400` | `f0–f12` | Radial matte `35% → 100%`; `scale(0.94 → 1.00)`; `opacity: 1` | `ease-clear` |
| 2. Bookmark seat | `bookmark_shape` | `200–567` | `f6–f17` | Inside `bookmark_slot_mask`: `translateY(-100% → 0%)` | `ease-clear` |
| 3. Wordmark wipe | `wordmark_group` + `wordmark_mask` | `467–1033` | `f14–f31` | Rect mask width `0% → 100%` L→R; `translateX(-24 px → 0 px)` | `ease-clear` |
| 4. Optional CTA | `cta_group` | `933–1400` | `f28–f42` | Masked rise `translateY(10 px → 0 px)`; `opacity: 0 → 1` (≤ 3–4 words; omit if platform sticker overlaps) | `ease-clear` |
| 5. Resting hold | Full lockup (+ CTA) | `1400–2200` | `f42–f66` | Completely static through final frame (`800 ms` hold; `1.17 s` if CTA omitted) | Hold |

- **Optional audio sync peak:** `f31` (`1033 ms`).

---

## 5. Layout, Safe Zones & Phone Scaling

| Parameter | 16:9 YouTube (`1920×1080`) | 9:16 Shorts/Reels/TikTok (`1080×1920`) |
|---|---|---|
| **Safe-zone margins** | `10%` title-safe (`192 px` L/R, `108 px` T/B; box `1536×864`) | Conservative chrome union: **Top `220 px`, Bottom `420 px`, Left `64 px`, Right `140 px`** |
| **Centered slate box** | `x: 192–1728`, `y: 108–972`, optical center `(960, 540)` | Symmetric **`800×1280` (`x: 140–940`, `y: 220–1500`)**; optical center **`(540, 840)`** (~44% down to clear bottom captions) |
| **Lockup width** | `38–44%` of frame (`730–845 px`); `20–24%` when used as corner overlay | `70–74%` of frame (`756–800 px`)—enlarged for arm's-length phone viewing |
| **CTA floor (outro)** | Minimum `32 px` cap height below wordmark baseline | Minimum `42 px` cap height; max 1 short line |
| **Stacked fallback rule** | Not used (horizontal lockup only) | If rendered wordmark **x-height falls below `28 px`** inside the `800 px` column, switch to the stacked variant (symbol centered above wordmark; same coin → bookmark → left-to-right wordmark wipe timing) |

---

## 6. Audio Parity & Delivery Package

**Audio-logo sync:** Visuals read completely muted. If adding a sonic mark, use one dry, restrained hit (e.g., muted brass/ceramic tap or soft press thud—no risers, swoosh beds, or forced chimes) peaking on the single wordmark-lock frame noted in each timeline above. Never autoplay sound on web/newsletter embeds.

**Required masters (deliver both `16:9` and `9:16`, intro + outro):**
- **Three polarities** from one color-controlled master (no baked shadows or muddy gradients):
  1. **Light ground** (dark lockup on light brand matte)
  2. **Dark ground** (light lockup on dark brand matte)
  3. **One-color flat** (monochrome cutout for overlays over live footage)
- **Formats & matte discipline:**
  - *Transparent overlay masters:* **ProRes 4444** (straight alpha) for NLE timelines; **WebM (VP9 + alpha)** for web players.
  - *Opaque slate masters:* **ProRes 422 HQ** / **H.264** on an exact solid brand-surface matte matching adjacent episode cuts (no accidental white/black cut flashes).
- **Resting poster frame:** Crisp still export (`PNG` + vector `SVG`) taken from the completed hold (`16:9` Outro `f60`, `9:16` Outro `f54`)—never frame 0.
- **Reduced-motion & web/SVG fallback:**
  - Provide a static slate alternative (or `<= 150 ms` opacity cross-dissolve) for reduced-motion packs.
  - If exporting an inline SVG/CSS copy for web headers or newsletter pages: keep layers named as above, set `transform-box: fill-box; transform-origin: center`, animate only explicit composited properties (`transform`, `opacity`, `clip-path`, `stroke-dashoffset`—never `transition: all`), bind colors to `currentColor`/CSS variables, end with `animation-fill-mode: forwards`, and honor `@media (prefers-reduced-motion: reduce)` with a `<= 150 ms` fade straight onto the finished lockup.

---

## 7. Pre-Ship QA Checks

- **Frame 0:** Intro opens directly on visible coin motion—no blank leading frame.
- **Final frame:** Outro holds crisp full-contrast lockup through `f78` (16:9) / `f66` (9:16)—zero fade to black.
- **Beat separation:** Coin, bookmark, and wordmark read cleanly one after another with zero overshoot or bounce.
- **Safe-zone overlay:** Preview `9:16` exports behind real Shorts, Reels, and TikTok UI templates to confirm zero caption or right-rail occlusion.
- **Muted check:** Watch all four clips muted end-to-end on both desktop and phone; confirm full legibility without audio cues.
- **Color & alpha check:** Spot-check light, dark, one-color, and straight-alpha exports over busy B-roll for halo/fringe seams.

---

Provide your exact hex palette, font/SVG master, and whether you want a single sonic cue timestamped once audio is recorded, and these timelines drop straight into After Effects, Cavalry, Rive, or Remotion without re-timing.
