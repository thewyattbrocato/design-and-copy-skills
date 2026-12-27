Assume the source file isn't attached here, so confirm three visual details on the actual photo before locking masks: how much inner margin sits beside the ceramics, whether the linen runs edge-to-edge or terminates left of the bowls, and whether any cast shadow clips at the left border.

---

### 1. Keep Deterministic Work Out of Generative AI
- **Live DOM, never baked raster:** Render the dark-ink headline, supporting line, and CTA button as live HTML/CSS/SVG. Never ask an image model to typeset UI copy (preserves crisp vector scaling, accessibility, responsive reflow, hover states, and copy edits without re-exporting).
- **Legibility wash & grading:** If the plaster wall needs slightly more contrast under the copy, use a subtle CSS `linear-gradient` scrim in code or a masked Curves layer in post—not a flattened fill generated into the wall.
- **Native-scale compositing:** Place the original `1600 × 2000 px` photo at 1:1 scale with zero upscaling or resampling. Only synthesize the newly added margins.

---

### 2. Canvas Geometry & Placement Options

Maintain the native `2000 px` height so the ceramics stay pixel-sharp. Exact `21:9` at `2000 px` tall is `4666.67 px` wide → use **`4667 × 2000 px`** (or `4669 × 2001 px` for an exact integer `7:3` ratio; `4668 × 2000 px` if your pipeline requires even dimensions). Total horizontal expansion is **`3067 px`**.

| Layout option | Left pad | Original `1600 px` X-range | Right pad | Subject-plate center | Best when |
|---|---:|---:|---:|---:|---|
| **Tight-shot breathing room (recommended starting point)** | `2867 px` | `2867–4467 px` (`61.4%–95.7%`) | `200 px` | `3667 px` (`78.6%`) | Pitcher/bowls sit close to the original right edge and need crop margin (adjust right pad `150–300 px` after inspecting source padding) |
| **Flush right** | `3067 px` | `3067–4667 px` (`65.7%–100%`) | `0 px` | `3867 px` (`82.9%`, dead center of right third) | Original photo already has ample empty wall/table margin on the right |
| **Optional vertical headroom (`5250 × 2250 px`, exact `21:9`)** | `~3400 px` | `~3400–5000 px` | `~250 px` | `~4200 px` (`80.0%`) | Pitcher rim or bowl bases sit nearly flush with top/bottom borders (`+125 px` top and bottom, or asymmetric for nav-bar clearance; `3650 px` total width added, original kept 1:1 unscaled) |

```text
4667 × 2000 px (21:9 desktop master — recommended breathing-room layout)
┌────────────────────────────────────────────┬──────────────────────────┬───┐
│                                            │                          │   │
│  Region 1: Left outpaint (2867 px)         │  Locked original photo   │R3 │
│  Warm plaster wall (upper)                 │  1600 × 2000 px (1:1)    │200│
│  Quiet negative space for live DOM copy    │  Pitcher + 2 bowls       │px │
│  & CTA (x ≈ 6%–54%, WCAG-checked)          │  Top-right key light     │   │
│                                           ◄┤ Region 2: seam overlap │   │
│  Calm oak table / softened linen edge      │ (~40–80 px inside edge)  │   │
└────────────────────────────────────────────┴──────────────────────────┴───┘
0                                           2867                       4467 4667
```

---

### 3. Zone Map & Invariants

- **Region 1 — Left copy-zone expansion (`x = 0` to `2867 px`):** Synthesize continuous matte warm plaster wall (upper frame), straight level oak table surface (lower frame), natural continuation of any clipped cast-shadow tail falling left from the top-right key light, and gentle ambient falloff.
  - *Linen art direction:* If the linen ends near the bowls, let its fold terminate cleanly in the `~55–68%` transition zone and open the lower left into calm, flat-lit matte oak so wrinkles never fight body text. If the linen runs wall-to-wall, flatten it smoothly into broader, lower-contrast folds under the copy column.
  - *Lighting physics vs. dark ink:* True top-right inverse-square falloff across ~3000 px would turn the left wall too shadowy for dark ink. Target a **broad, diffused top-right key with generous ambient room fill**: keep luminance dropping gently and monotonically left-to-right (never brighter on the left than the right, never dropping into a dark corner vignette).
- **Region 2 — Seam & overlap band (`~40–80 px` inside the original left border; wider if needed to enclose a clipped shadow tail):** Overlap slightly *into* calm original wall/oak pixels—never end the mask flush at `x = 2867` (causes dark double-vignette bands) and never cross ceramic silhouettes, crisp pleats, or high-contrast edges.
- **Region 3 — Optional right breathing margin (`x = 4467` to `4667 px`, `200 px`):** Short continuation of warm plaster wall, oak plane, and bright top-right ambient edge falloff, with the same calm inward overlap band on the original right border.
- **Locked — Original ceramics & vignette (`1600 × 2000 px` interior):** Speckled stoneware pitcher (rim, spout, handle, wheel-thrown ridges, glaze sheen, iron speckle pattern, top-right specular highlights), both nesting bowls (proportions, spacing, foot shadows, contact occlusion), immediate linen weave/folds, original color balance, shallow depth of field, and sensor grain.
- **Nearby failure risks:**
  - Bowing/sagging oak table-to-wall horizon line across ~3000 px.
  - Clipped left-falling cast shadow from the pitcher/bowls stopping sharply at `x = 2867`.
  - Repeating blotches or stamped plaster tiling across the wide left span.
  - Dark seam band or 8-bit tonal banding on the smooth plaster sweep.

---

### 4. Tool-Specific Prompts

**A. Masked-fill / Generative Fill (Region 1 + Region 2 overlap — positive surfaces only; never write "no bowls/props")**
- *Left expansion mask:*
  > Continuous hand-troweled warm ivory-sand matte plaster wall filling the upper expanse, meeting a dead-level matte natural oak table surface across the lower expanse [if linen spans frame: with softly smoothed, low-contrast cream linen fabric extending calmly across the tabletop]. Broad, diffused top-right key lighting with generous ambient room fill creating a gentle, even, monotonic luminance fade across the plaster—softly light and open without dark corners. [If shadow clips left: soft diffused cast shadow tapering naturally to a faint penumbra on the table near the right mask edge.] Match the neighboring shallow depth of field, subtle plaster texture scale, color temperature, and fine natural photographic grain.
- *Optional right margin mask (Region 3):*
  > Continuous warm matte plaster wall and level oak table edge matching neighboring grain, subtle shallow depth of field, and soft bright ambient luminance consistent with a diffused light source just off the upper right.

**B. Instruction-based full-frame editor (single-stage or staged canvas expand)**
> Extend this 4:5 studio photograph asymmetrically to a 21:9 horizontal composition by expanding primarily to the left (and adding a narrow matching margin on the right). Continue the warm matte hand-troweled plaster wall, dead-level oak tabletop plane [and softly calm linen drape], and natural shallow depth-of-field falloff seamlessly across the left two-thirds as quiet, uncluttered negative space. Keep lighting physically consistent with the diffused top-right key light—open and airy with generous soft ambient room fill so the left plaster stays light-to-mid-warm without dark vignettes or invented spotlights—and let any left-falling cast shadow taper naturally. Keep the speckled stoneware pitcher, both nesting bowls, ceramic silhouettes, glaze highlights, iron speckles, linen folds beneath the pieces, color grade, and original camera scale completely identical to the source photo.

---

### 5. Execution Sequence, Layer Stack & Anti-Drift Controls

1. **Work in 16-bit/channel** (layered PSD/TIFF) to avoid 8-bit posterization/banding across ~3000 px of smooth plaster gradient.
2. **Stage the wide left span if single-pass output bends lines or tiles texture:**
   - Place the untouched `1600 × 2000` plate on the **locked top layer** of the `4667 × 2000` master canvas (plus optional `200 px` right margin in the same early pass).
   - **Stage 1:** Extend left `~1450 px` (active mask from `x ≈ 1417` to `~2927`, overlapping `~40–60 px` inside the original left border). Verify the table edge stays dead-straight and lock Stage 1.
   - **Stage 2:** Extend the remaining `~1417 px` left (active mask from `x = 0` to `~1477`, overlapping `~60 px` into Stage 1 only—**never** touching the original ceramic plate).
3. **Feather masks to optical edge sharpness:** Use wider soft feathering (`~30–60 px` starting point) across the soft-focus plaster wall, and tighter feathering (`~6–15 px` starting point) across the sharper foreground oak edge/grain so straight lines don't ghost.
4. **Match grain & optional left-side lift (non-destructive layers above the outpaint):**
   - Add a monochrome fine-grain layer (`Overlay` or `Soft Light`) over the generated expanse matched to the original's noise scale so AI plaster doesn't look smoother than the real studio photo.
   - Add a softly masked Curves/Exposure lift over the left copy zone *only* if contrast tests fail—keep it monotonic so it doesn't fight the top-right key light.
5. **Hidden UI preview guide layer:** Mock the actual dark-ink headline, subhead, CTA rectangle, header/nav bar, and crop guides (`16:9` / `16:10`) inside the PSD before approving the plate.
6. **Cap retries at 2–3 targeted attempts per pass.** Escalate technique instead of adding adjectives:
   - *Dark vertical seam or double vignette:* Expand overlap deeper into calm original wall/oak pixels, confirm 16-bit mode, and match grain across the seam.
   - *Bowed table horizon line:* Draw a locked straight horizontal guide, split into the two ~1450 px stages above, or clone/patch the straight oak edge deterministically before blending texture.
   - *Repeating plaster blotches or stray objects:* Strip negative words from the prompt, break up the fill span, or break periodicity using Healing Brush patches sampled from real plaster in the original photo.
   - *Pitcher/bowls softened or speckle altered:* Never accept a resampled center—re-enable the untouched original `1600 × 2000` layer on top and mask strictly out to the calm transition edge.

---

### 6. Pre-Handoff Verification

1. **Difference-blend check:** Set the untouched original `1600 × 2000` over the flattened composite inside the locked interior zone—must show pure black (zero pixel shift).
2. **Exposure-lift seam test:** Temporarily boost exposure `+1` to `+2` stops (or apply a steep contrast Curve) across the full `21:9` banner to expose faint vertical bands, double vignettes, or 8-bit plaster steps.
3. **25% zoom squint test:** Check for macro repeating plaster patterns across the left `2867 px`.
4. **100% detail audit:** Inspect pitcher spout/handle/speckles, bowl rims, foot shadows, cast-shadow tail taper, and straightness of the table horizon line end to end.
5. **WCAG contrast check:** Sample the **darkest** plaster/table patch sitting behind the dark-ink headline and CTA text (`>= 4.5:1` for body/CTA text, `>= 3:1` for large headline text ≥ 24 px or 18.66 px bold). If borderline, add a subtle warm-ivory CSS gradient wash behind the text column in the UI.
6. **Metadata / provenance:** Convert exports cleanly to sRGB (check whether Saffron & Stone requires preserving original EXIF/C2PA provenance or attaching updated Content Credentials for generative extensions rather than stripping silently).

---

### 7. Web Designer Export & Responsive Framing Handoff

- **Master archive:** Flattened + layered `4667 × 2000 px` (or `5250 × 2250 px`), 16-bit TIFF/PSD, **no baked text**.
- **Desktop `21:9` hero exports (sRGB, AVIF + WebP + JPEG fallback):** `2880 × 1234` (2× `1440 px`), `2560 × 1097`, `1920 × 823`, and `1440 × 617`.
- **Responsive crop protection (`object-fit: cover`):**
  - If a `21:9` hero narrows to `16:9` at `2000 px` height, visible width drops to `3556 px` (`1111 px` cropped). Default `object-position: center` slices `556 px` off *each* side—risking the pitcher/bowls on the right.
  - **Fix:** Set **`object-position: right center`** (keeps `100%` of the right margin and trims `1111 px` from the far-left open plaster, still leaving `1756 px` / `49.4%` open left of `x = 2867` for the copy container), or serve a dedicated `<picture>` `16:9` laptop derivative cropped left-trimmed from the locked master (`3556 × 2000` → exported at `1920 × 1080` / `2560 × 1440`).
- **Mobile (`< 768 px`):** Don't shrink the `21:9` desktop banner onto phones. Swap via `<picture>` to the **original untouched `4:5` studio photo** (exported at `800 × 1000` / `1200 × 1500`), stacked cleanly above or below the headline and CTA.
