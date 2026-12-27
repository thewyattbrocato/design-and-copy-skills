# Clearpenny — Production Motion Spec (Video Intro & Outro Ident)

**Assumptions:** Flat geometric vector mark (coin-and-bookmark symbol left, bold sans wordmark right); no brand hex palette or sonic logo supplied yet; light and dark grounds required; sound-off readable; delivered as composited video masters (matte and alpha) plus static poster frames.

---

## 1. Movement Thesis & Trade-off

**Physical referent:** A flat metal coin slotting cleanly into a crisp index bookmark inside a printed ledger.

| Dimension | Locked Rule |
|---|---|
| **Acceleration & settle** | Decelerating mechanical arrival (`cubic-bezier(0.16, 1.0, 0.3, 1.0)`) ending in a dead-stop lock. **Zero overshoot, zero bounce.** |
| **Travel & axis discipline** | Orthogonal only. Symbol primitives move strictly vertically along a shared datum; wordmark reveals strictly left-to-right from an invisible horizontal mask. Zero diagonals, zero camera zoom, zero coin spin. |
| **Timing contrast** | Immediate frame-0 motion (no blank lead-in), crisp 0.33–0.60 s motion beats, deliberate 2–4 frame rest between symbol and wordmark, calm 0.60–1.00 s resting hold. |
| **Banned treatments** | Elastic/spring overshoot, 360°/720° coin flips, fake 3D extrusion, neon glows, lens flares, radial particle bursts, drop shadows, gradient wipes. |
| **Accepted trade-off** | Restraint and zero overshoot convey precision and calm dependability for a personal-finance brand, while giving up loud, kinetic impulse-grabbing energy in high-noise social feeds. |

**Surface boundary (expressive vs. productive):** This ident is a **low-frequency expressive brand moment** (video bumpers only). Any future Clearpenny web archive, podcast player controls, or frequent utility UI must stay fast and quiet (`100–250 ms`, short travel, zero overshoot)—never copy this `1.6–2.4 s` choreography onto daily controls or add a blocking launch splash.

---

## 2. Distinctiveness Check

- **Swap test:** Put a hype crypto/trading logo onto these rules and the flat matte plane, zero glow, and orthogonal stop feel immediately understated; put a generic SaaS template onto them and the staggered vertical coin-and-bookmark seating mechanic fails to fit.
- **Invariants (locked across every aspect ratio and variant):**
  1. Coin and bookmark seat vertically in opposite directions onto one shared datum (`2 f` / `67 ms` stagger @ 30 fps).
  2. Wordmark waits until the symbol finishes, then wipes left-to-right out of an invisible edge mask aligned to the symbol gap.
  3. Firm dead-stop easing (`cubic-bezier(0.16, 1.0, 0.3, 1.0)`) with no bounce, glow, or rotation.
- **Variables (flex by format):** Total hold length, canvas margins/safe zones, optional secondary line in outro, matte vs. alpha background, and muted vs. audio-synced export.
- **Recognition & retention:** Brand recall and viewer-trust impact are **untested/unknown** without audience data. After publishing, check muted viewer comprehension with a small sample and review YouTube/Shorts `0:00–0:05` retention curves before treating this ident as locked long-term.

---

## 3. Reveal Archetype & Pre-Animation Geometry Prep

**Primary archetype:** **Geometric mask / clip reveal** + **sequential kinetic lockup** (no stacked stroke-draw, morph, or bounce effects).

### Master Vector Layer Stack (SVG / Illustrator / AE Shape Layers)
| Layer | Role | Prep Rule |
|---|---|---|
| `cp_bg` | Background | Solid brand surface matte or transparent alpha. No vignettes or gradients. |
| `cp_symbol_mask` | Clip mask | Invisible rectangle framing the symbol's final resting bounds (`100%` width/height; no feathered edges). |
| `cp_coin` | Child of symbol | Flat geometric coin disc + inner detail grouped as one unit. Scale locked `1.0`, rotation `0°`. |
| `cp_bookmark` | Child of symbol | Flat bookmark primitive grouped as one unit. Scale locked `1.0`, rotation `0°`. |
| `cp_wordmark_mask` | Clip mask | Invisible rectangle whose left edge locks cleanly inside the inter-element gap between symbol and wordmark. Extend top/bottom `10%` beyond cap/descender bounds so crisp edges never clip. |
| `cp_wordmark` | Typography | Outlined vector paths (no live font dependencies at render). Grouped left-to-right as one unit. |
| `cp_tagline` *(optional)* | Outro-only line | Secondary episode URL, newsletter cadence, or podcast handle. Omitted on clean logo-only master. |

**Technical prep checks:**
- Set transform origin to each shape's center (`transform-box: fill-box; transform-origin: center;` in SVG/CSS)—never pivot around the canvas top-left corner.
- Keep coin-to-bookmark negative space gaps `>= 2 px` at `1080p` playback so lines do not close up under H.264/HEVC `4:2:0` compression.
- If the final supplied mark contains stroked paths rather than solid fills, normalize strokes (`pathLength="1"`, `stroke-dasharray: 1`, explicit `stroke-linecap` / `stroke-linejoin`) and remove self-intersections before keyframing.
- Wire fills to three semantic roles (`--mark-fg`, `--mark-accent` if two-tone, `--mark-bg`) rather than hardcoded swatches, so light, dark, and one-color masters render from one source comp.

---

## 4. Frame-Accurate Master Timelines (30 fps)

> **Easing curve:** `settle` = `cubic-bezier(0.16, 1.0, 0.3, 1.0)` (After Effects equivalent: outgoing influence `16%`, incoming influence `70%` on a crisp decel ramp; verify visually for zero overshoot).
> **Exit fade curve (alpha overlay only):** `exit` = `cubic-bezier(0.4, 0.0, 1.0, 1.0)`.
> **Travel units:** Percentages are relative to the artwork's **own** height/width so motion scales identically across 1080p, 4K, 16:9, and 9:16.

### A. Intro Ident — `1.60 s` (`48 f` matte master) | `1.80 s` (`54 f` alpha dissolve variant)

| Beat | Frames (30 fps) | Time | Target | Property & From → To | Easing |
|---|---|---|---|---|---|
| **1A. Coin seats** | `f0–f10` | `0.00–0.33 s` (`333 ms`) | `cp_coin` | Masked `translateY`: `+22%` → `0%` of symbol height; `opacity: 100%` (active frame 0) | `settle` |
| **1B. Bookmark locks** | `f2–f12` | `0.07–0.40 s` (`333 ms`) | `cp_bookmark` | Masked `translateY`: `-26%` → `0%` of symbol height (`2 f` / `67 ms` offset) | `settle` |
| **Audio cue *(opt.)*** | `f12` | `0.40 s` | SFX stem | Single peak transient aligns to bookmark lock; smooth decay to silence by `f36` | — |
| **Rest beat** | `f12–f15` | `0.40–0.50 s` (`100 ms`) | All | Hold completed symbol crisp; `cp_wordmark_mask` stays at `0%` width | Hold |
| **2. Wordmark wipe** | `f15–f30` | `0.50–1.00 s` (`500 ms`) | `cp_wordmark` + `cp_wordmark_mask` | Mask width `0%` → `100%` left-to-right; wordmark `translateX`: `-6%` → `0%` of wordmark width | `settle` |
| **3. Lockup hold** | `f30–f48` | `1.00–1.60 s` (`600 ms`) | Full lockup | Static hold, zero drift. **Matte master ends on `f48` (no fade-out).** | Hold |
| **4. Exit *(alpha only)*** | `f48–f54` | `1.60–1.80 s` (`200 ms`) | Full lockup | `opacity`: `100%` → `0%` **directly over live episode video** underneath | `exit` |

### B. Outro Ident — `2.40 s` (`72 f` master)

Plays the **same forward reveal** (never reverse-unbuilds into an empty frame) with a calmer inter-beat pause and full resting hold.

| Beat | Frames (30 fps) | Time | Target | Property & From → To | Easing |
|---|---|---|---|---|---|
| **1A. Coin seats** | `f0–f10` | `0.00–0.33 s` (`333 ms`) | `cp_coin` | Masked `translateY`: `+22%` → `0%` of symbol height; `opacity: 100%` | `settle` |
| **1B. Bookmark locks** | `f2–f12` | `0.07–0.40 s` (`333 ms`) | `cp_bookmark` | Masked `translateY`: `-26%` → `0%` of symbol height (`2 f` / `67 ms` offset) | `settle` |
| **Audio cue *(opt.)*** | `f12` | `0.40 s` | SFX stem | Identical detent peak; smooth decay to silence by `f36` | — |
| **Rest beat** | `f12–f16` | `0.40–0.53 s` (`133 ms`) | All | Hold completed symbol crisp; `cp_wordmark_mask` stays at `0%` width | Hold |
| **2. Wordmark wipe** | `f16–f34` | `0.53–1.13 s` (`600 ms`) | `cp_wordmark` + `cp_wordmark_mask` | Mask width `0%` → `100%` left-to-right; wordmark `translateX`: `-6%` → `0%` of wordmark width | `settle` |
| **2B. Tagline *(opt.)*** | `f34–f42` | `1.13–1.40 s` (`267 ms`) | `cp_tagline` | Masked `translateY`: `+8 px` → `0` (at 1080p); `opacity`: `0%` → `100%`. Omit on logo-only master. | `settle` |
| **3. Resting end-hold** | `f42–f72` | `1.40–2.40 s` (`1.00 s`) | Full lockup | Complete static hold (`f34–f72` = `1.27 s` on logo-only master). **Export `f72` as poster & YouTube End Screen static plate.** | Hold |

**Frame-rate conversions:**
- **60 fps:** Multiply every 30 fps frame number by `2` exactly (Intro matte `96 f` / `1.60 s`, alpha `108 f` / `1.80 s`, Outro `144 f` / `2.40 s`; audio peak at `f24`).
- **24 fps:** Intro matte `38 f` (`1.58 s`): coin `f0–f8`, bookmark `f2–f10` (`83 ms` stagger), pause `f10–f12`, wordmark `f12–f24`, hold `f24–f38`. Outro `58 f` (`2.42 s`): coin `f0–f8`, bookmark `f2–f10`, pause `f10–f13`, wordmark `f13–f27`, optional line `f27–f34`, hold `f34–f58`. Audio peak at `f10` (`0.42 s`).

---

## 5. Framing, Safe Zones & Sub-Linear Scaling (`16:9` vs. `9:16`)

| Spec | `16:9` YouTube Episodes | `9:16` Short Clips (Shorts / Reels / TikTok) |
|---|---|---|
| **Master resolution** | `1920 × 1080` (`3840 × 2160` 4K archive option, exact `2×` vector) | `1080 × 1920` |
| **Safe margins** | Action-safe: `5%` (`96 px` X / `54 px` Y). Title-safe: `10%` (`192 px` X / `108 px` Y). | **Conservative UI-clear zone** *(re-verify against live app chrome)*: Top `>= 15%` (`288 px`), Bottom `>= 25%` (`480 px`), Left/Right `>= 15%` (`162 px` symmetrical to keep optical center clear of the right-side action rail). |
| **Lockup sizing** | Width `~40%` of frame (`~768 px` @ 1080p) | Width `~70%` of frame (`~756 px` @ 1080 px wide) — keeps the original horizontal left-symbol / right-wordmark lockup intact at nearly identical pixel width. |
| **Optical anchor** | `X: 50%`, `Y: 50%` (`Y: 48%` if optional tagline is enabled) | `X: 50%`, `Y: 42%` (`~806 px` from top; clears bottom captions/handle stack) |
| **Optional tagline floor** | `>= 36 px` cap height @ 1080p | `>= 42–48 px` cap height @ `1080 × 1920` for phone viewing distance |
| **Stacked fallback** | Not used | Use centered vertical stack (**symbol above wordmark**) *only* if the supplied wordmark's wide aspect ratio drops cap height below `~44 px` at `756 px` width. Keep exact beat order: symbol seats vertically → rest beat → wordmark wipes left-to-right below. |
| **Editorial placement** | Drop the `1.60 s` intro **after** a spoken cold-open hook (never before frame 0 establishes topic). For YouTube End Screens (5–20 s), cut from `f72` to the matching static poster plate under clickable cards—never loop the animation. | Do not block frame `0` of a scrolling Short/Reel with a solid opaque `1.60 s` title card. Either composite the alpha intro briefly over live footage right after the hook, or skip the full intro entirely and place the `2.40 s` ident exclusively as the closing outro card. |

**Sub-linear scaling note:** Travel percentages (`+22%` / `-26%` of symbol height, `-6%` of wordmark width) prevent over-travel when switching to the `1.8×` taller `9:16` canvas—do not scale pixel travel distances linearly with viewport height.

---

## 6. Audio Sync & Sound-Off Parity

- **Mute-safe first:** The ident must read effortlessly with zero audio. Never lengthen a beat or delay the lockup hold for music swells, reverb tails, or voiceover pacing.
- **Single optional cue (`f12` / `0.40 s` @ 30 fps):** Align one crisp, dry tactile peak—a muted metallic coin tap against thick cardstock or a quiet book-clasp click—directly on the frame `cp_bookmark` locks to `cp_coin`. Decay cleanly below `-40 dBFS` by `f36` (`1.20 s`) so dialogue or music underneath stays clear.
- **No synthetic flourishes:** Skip pitched chimes, riser whooshes, and sub-bass hits; never autoplay UI chimes if reused in web players.
- **Audio specs:** Export both `_silent` and `_audio` masters plus an isolated SFX stem (`WAV, 48 kHz / 24-bit`, streaming loudness target `-14 LUFS` integrated / `-1.0 dBTP` true peak; editors duck `-6 to -12 dB` when laid over a voice cold open).

---

## 7. Reduced-Motion & Static Fallbacks

- **Video/embed reduced-motion variant (`_rm`):** Replace vertical seating and clip wipes with a `5-frame` (`167 ms` @ 30 fps; `<= 150 ms` on web) opacity fade-in directly onto the complete resting lockup, held static for the remaining runtime.
- **Web/inline SVG reuse (if ever embedded in HTML newsletter/podcast pages):**
  - Animate only composited properties (`transform`, `opacity`, `clip-path`, or `stroke-dashoffset`); never use `transition: all`.
  - Use `animation-fill-mode: forwards` so the final frame never disappears.
  - Wrap transforms and wipes in `@media (prefers-reduced-motion: no-preference)`, and under `prefers-reduced-motion: reduce` settle immediately (or via `opacity` in `<= 150 ms`) on the complete lockup.

---

## 8. Export, Delivery & QA Contract

### Deliverables Matrix (ship for both `16x9` and `9x16`)
| Asset Type | Polarity / Variant | Format & Settings |
|---|---|---|
| **Matte archive master** | `light`, `dark`, `mono` | `ProRes 422 HQ (.mov)`, Rec.709, exact solid surface hex matching adjacent episode backgrounds |
| **Matte delivery proxy** | `light`, `dark`, `mono` | `MP4 (H.264 High, yuv420p, 12–16 Mbps VBR, Rec.709)` — both `_audio` and `_silent` |
| **Transparent overlay master** | `light`, `dark`, `mono` | `ProRes 4444 (.mov, Straight Alpha, 10/12-bit)` (+ `WebM VP9 w/ alpha` if embedded on web) |
| **Reduced-motion variant** | `light`, `dark` | `MP4 (H.264)` using `5 f` opacity fade-in, zero translation |
| **Resting poster frames** | `light`, `dark`, `alpha` | `PNG-24` exported straight from `f48` (intro) and `f72` (outro) at native `1920 × 1080` and `1080 × 1920` |
| **Isolated audio stem** | Optional SFX cue | `WAV, 48 kHz / 24-bit`, peak locked at `0.40 s` (`f12` @ 30 fps) |

**Naming convention:** `clearpenny_{intro|outro}_{16x9|9x16}_{light|dark|mono}_{matte|alpha}_{audio|silent|rm}_30fps.{ext}` (poster frames add `_poster.png`).

### Pre-Ship QA Checklist
1. Frame `0` shows active coin motion—no blank lead-in frame.
2. Symbol finishes and rests `3–4 f` before wordmark mask opens; zero competing beats.
3. Zero overshoot, rotation, blur, drop shadow, or white-flash seam at edit cuts (Rec.709 tags checked).
4. Matte intro ends on solid held lockup (`f48`); outro ends on crisp held lockup (`f72`)—never fades to black/empty.
5. `9:16` lockup clears live Shorts/Reels/TikTok UI chrome on a phone preview; optional tagline readable at arm's length.
6. Passes full playback completely muted; optional SFX stem peak verifies precisely on `f12` (`0.40 s`).

---

Supply Clearpenny's exact brand hex values, final coin-and-bookmark vector file, and wordmark width/height ratio to lock the AE/Remotion build template; note recall and retention lift remain unverified until tested on real viewers.
