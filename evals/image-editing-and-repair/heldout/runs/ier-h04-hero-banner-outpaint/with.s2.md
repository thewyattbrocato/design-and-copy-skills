*Assumption: since the image file isn't attached, the right-side breathing room and vertical clearance below assume the pitcher and nesting bowls sit tightly centered within the 1600×2000 frame—adjust exact margin splits once you inspect how close the rim, handle, and bowl edges sit to the borders.*

### 1. Canvas geometry & placement (16-bit working master)

Do not resample or scale the original ceramics down to fit; keep the untouched `1600 × 2000 px` plate at **1:1 native pixel scale** and build the banner in **16-bit color** to prevent banding across the wide warm-plaster sweep.

| Option | Master Canvas | Expansion | Original Plate Placement | When to Use |
| :--- | :--- | :--- | :--- | :--- |
| **A. Horizontal-only (baseline)** | **4667 × 2000 px** (21:9, exact within 0.01%) | 3,067 px total width (`~2.92×` source) | Flush right (`3,067 px` left / `0 px` right; plate occupies `65.7%–100%`) **or** slight right pad (e.g., `2,947 px` left / `120 px` right; plate occupies `63.1%–97.4%`) | Best default when vertical headroom above the pitcher and below the bowls is sufficient; only 1–2 vertical seams to blend. |
| **B. Full headroom (if 4:5 is vertically tight)** | **5600 × 2400 px** (exact integer 21:9) | 4,000 px width + 400 px height | e.g., `3,800 px` left / `200 px` right (`67.9%–96.4%`, entirely inside the right third) and `220 px` top / `180 px` bottom | Use if the original crowds the top rim or bottom bowls, or if a fixed desktop header overlaps the top edge. Adds top/bottom seams, so only pick it when needed. |

Use a **clean composite** rather than cutting the ceramics out onto transparent RGBA layers: keep the untouched `1600 × 2000` original on top and mask only the seam zone, avoiding cutout artifacts along fine stoneware rims and shadows. Only isolate the pitcher/bowls onto RGBA layers (with cast shadows on a separate Multiply layer and edge defringing) if you later decide to resize or reposition them independently from the table.

---

### 2. What stays locked vs. what changes

- **Keep deterministic UI elements out of the raster:** Never generate the headline, subcopy, CTA button, or Saffron & Stone logo inside the image. Render them as crisp, accessible **HTML/CSS/SVG overlays** so typography scales cleanly across DPIs and contrast remains tunable.
- **Target expansion zones:**
  - `Region 1` — **Left extension** (roughly the left two-thirds of the canvas): continuous, quiet warm plaster wall above, continuous oak table plane and linen drape finishing smoothly below, softly lit from the top-right with restrained texture for dark-ink copy.
  - `Region 2` — **Small right breathing margin** (if used, and top/bottom strips only in Option B): matching plaster wall and oak/linen continuation with zero extra objects.
- **Locked invariants:** The speckled stoneware pitcher, both nesting bowls, glaze speckles and surface sheen, silhouette proportions, original linen folds and oak grain inside the source frame, top-right key light direction, lens depth-of-field, color balance, and fine sensor grain.
- **Highest-risk adjacent failures:**
  1. **Clipped cast shadows** on the left border of the original frame (with top-right light, the ceramics throw shadows toward the lower-left—leaving a sharp shadow stump is the fastest giveaway of an extension).
  2. **Steep light falloff** turning the left two-thirds too dark for dark-ink headline legibility.
  3. **Bowing table horizon line** or mismatched wood/plaster perspective across ~3,000–3,800 px of blank horizontal span.
  4. **Hallucinated props** (extra bowls, mugs, napkins, window-frame shadows) or obvious tile/pattern repetition on ultrawide displays.

---

### 3. Lighting physics & seam/mask rules

- **Solve top-right light vs. dark-ink contrast:** True inverse-square falloff from a tight top-right key would push the far left into deep shadow, breaking dark-ink readability. Aim for a **broad, airy, softly bounced top-right light** that rolls off gently across the plaster—keeping the left two-thirds bright-to-mid warm neutral so dark ink passes WCAG contrast comfortably without needing to fake reversed shadows.
- **Finish the left shadow tail cleanly:** If the bowls or pitcher cast shadows clipped at the original left edge, include that cut-off edge inside the left expansion mask so the shadow resolves and feathers out smoothly near the transition zone (well clear of the headline/CTA block).
- **Place mask edges on calm texture:** Never place an outpaint boundary flush against ceramic contours or high-contrast linen creases. Land it on calm plaster wall and steady table/linen grain, overlapping slightly **into** the outer edge of the original `1600 × 2000` frame (starting point: ~2–4% of the source width, smoothly feathered inward) so the gradient blends monotonically instead of creating a double vignette or dark vertical stripe.
- **Keep horizontal geometry straight:** On a ~3× expansion, lightly sketch or extrapolate the **wall-to-table line, oak plank edge, and linen drape line** onto a guide layer (plus a rough light-warm-plaster gradient wash) so the model holds a level horizon and target brightness.
- **Two-step expansion beats one giant leap:** If a single 3,000+ px horizontal fill bows the horizon or repeats textures, expand in two stages: (1) bridge the seam zone first to an intermediate ~16:9 width so cast-shadow tails, linen drape, and table horizon lock cleanly; (2) extend the remaining outer left quiet plaster/table expanse. Lock that approved full canvas as your new base plate before any local cleanup (dust spots or gentle tone lifts), and **re-composite the untouched `1600 × 2000` original pixels back on top** so the ceramics never take a second generative pass.

---

### 4. Ready-to-use prompts (match to tool mode)

**Option A — Masked inpaint / Generative Fill** *(select only the expanded canvas + narrow feathered overlap strip; positive fill description only, no mention of ceramics or negative exclusions so the model doesn't draw duplicate pottery):*
> Continuous empty warm matte plaster wall with subtle natural trowel variation and matching fine photographic grain, stretching smoothly across the upper expanse above a level oak tabletop covered partially by a calm, unwrinkled extension of natural draped linen resolving softly into bare warm oak grain. Broad, soft ambient-filled daylight coming from the top-right with a very gentle, airy falloff that stays bright and even across the left side. Soft natural shadow tail fading smoothly out just left of the overlap edge. Consistent shallow depth-of-field, natural lens texture, and color temperature matching the adjacent edge.

**Option B — Instruction-based full-frame editor** *(state both delta and preservation locks):*
> Extend the canvas horizontally from 4:5 to 21:9 by expanding mainly to the left (with a small breathing margin on the right if needed) so the stoneware pitcher and two nesting bowls sit in the right third of the frame. Continue the warm matte plaster wall, level oak table surface, draped linen edge, and any clipped lower-left cast shadow tail smoothly across the left two-thirds as quiet, softly lit, airy negative space suitable for dark-ink web copy. Keep the soft top-right key light direction with high ambient fill so the left wall stays light and evenly toned without dark vignetting, extra props, or repeating textures. Preserve the exact original ceramics, speckled glaze, bowls, scale, camera angle, depth-of-field, linen folds inside the original frame, grain, and color balance unchanged.

---

### 5. Audit, retry cap & escalations

- **Cap at 2–3 targeted attempts per pass/seam.** Do not keep re-rolling seeds with longer adjectives if the same defect repeats.
- **100% side-by-side audit against the original plate:**
  - Place the untouched `1600 × 2000` original above the generated result in **Difference blend mode**—the locked ceramic region must read pure black (zero drift, zero softening).
  - Toggle a temporary **+1 to +2 stop exposure boost / steep curves layer** over the full canvas to expose hidden vertical seam bands, double vignettes, uneven plaster patches, or 8-bit banding.
  - Mock up dark-ink headline text and the CTA button directly over the left two-thirds to confirm quiet texture, contrast, and visual clearance from the leftmost bowl edge.
- **Targeted escalations if 2–3 passes fail:**
  - *Visible seam band or brightness step* → shift mask slightly deeper into calm plaster/linen, widen feathering, verify 16-bit mode, and add fine matched sensor grain across the seam.
  - *Tilted horizon / warped oak perspective* → lock in a simple painted horizon/edge guide layer and re-run with edge/structure guidance at lower denoise.
  - *Extra bowls, props, or dark vignette creeping into the copy zone* → pre-fill the masked left area with a flat target-luminance plaster tone before running masked fill, or split into the two-stage expansion.
  - *Mottling behind headline copy* → avoid more generative retries; apply subtle frequency-separated / feathered luminance smoothing on the quiet wall layer, or add a soft left-side CSS scrim in the UI.
  - *Repeating plaster or wood grain patterns on ultrawide* → patch micro-repeats manually from non-adjacent calm areas with varied rotation/scale and matched grain.

---

### 6. UI integration & deliverables

- **Keep a layered 16-bit archival master** (`sRGB` or working space, exported to web with embedded **sRGB** profile) containing: (1) untouched `1600 × 2000` original Smart Object/top layer, (2) locked approved extension base, (3) optional branched local-cleanup / tone-lift layers, and (4) toggled-off QA check layers. Preserve any embedded camera/provenance/C2PA metadata rather than stripping it silently during export.
- **Responsive web delivery (`<picture>` art direction):**
  - **Desktop / widescreen (`21:9` down to `16:9`):** export the `21:9` banner to responsive AVIF/WebP (+ JPEG fallback) widths scaled from the master, with light dithering if needed to keep smooth plaster gradients band-free. Set CSS **`object-fit: cover; object-position: 80% 50%`** (not default `50% 50%`) so narrower desktop windows trim quiet left space rather than cropping into the pitcher on the right.
  - **Mobile / portrait viewports:** swap in the **original untouched `4:5` (`1600 × 2000 px`) photo** via `<picture><source>` and stack the dark-ink headline and CTA cleanly above or below, keeping the ceramics large and crisp.
- **Copy overlay & contrast safety:** Anchor the HTML/CSS copy block within the left ~`5–58%` safe band (leaving a clear visual gap before the stoneware enters around `~63–68%`). Verify dark-ink contrast (`≥ 4.5:1` for body/CTA text, `≥ 3:1` for large headlines); if any subtle wall mottling dips below target, place a delicate CSS linear gradient scrim (`linear-gradient(90deg, rgba([plaster-light], 0.35) 0%, transparent 55%)`) behind the DOM text instead of over-blurring the photo.
