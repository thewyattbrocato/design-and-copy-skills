Use a **blank-plate + warped-typography composite** rather than letting generative AI redraw the full bottle or synthesize serif lettering. Diffusion tends to garble small serif numerals/punctuation, soften amber glass, and flatten specular glare; placing real vector type beneath the bottle’s preserved shading and window reflection produces print-accurate edges and gives Solstice a reusable master for future batches.

*(Assumes access to the highest-resolution uncropped original photo—ideally in 16-bit to prevent banding on curved gradients—and the label’s original serif typeface, or a close visual match against the existing glyphs.)*

---

## 1. Edit Scope and Locked Elements

- **Target change:** Replace only `BATCH 04 — CEDAR & BERGAMOT` (27 characters) with `BATCH 09 — VETIVER & FIG` (24 characters, with narrower letters such as `I`, so the rendered line width will be noticeably shorter).
- **Must stay untouched:**
  - Bottle silhouette, dropper/pipette assembly, amber glass refraction, and surrounding surface/backdrop shadows.
  - Paper label borders, wrap curve, and any other printed copy or branding on the label.
  - The crisp vertical window reflection trajectory on the right curve—both on the glass above/below and where it crosses the label.
  - Soft window key-light direction, color temperature, lens depth-of-field falloff, and camera grain.
- **Top failure risks:** Breaking or dimming the right-curve window reflection where it crosses the letters; leaving ghost strokes or smeared grain at the ends of the wider old line; failing to foreshorten the three-quarter curve; or laying down pure flat black ink that ignores matte cream paper tooth.

---

## 2. Step-by-Step Edit Plan

### Step 1 — Lock the original master and set up non-destructive layers
1. Place the untouched full-resolution photograph as a locked bottom layer and keep the image’s working color profile and embedded metadata intact.
2. Branch every edit layer above that master—never run sequential full-frame resamples or flatten before verification.
3. Work in 16-bit mode if your editor supports it so smooth tonal transitions across the curved matte paper do not band.

### Step 2 — Clean only the old text strip to blank paper
1. On a new layer, mask or isolate a tight band covering `BATCH 04 — CEDAR & BERGAMOT` with a small margin on all sides. Land mask edges on calm cream paper—not flush against neighboring border rules, logos, or other lines of text.
2. Remove the old glyphs with **frequency separation** (preferred for curved paper) or directional healing/cloning:
   - Smooth out the dark charcoal shapes on the low-frequency tonal layer while following the cylinder’s vertical shading bands (never drag across the bright edge of the window reflection).
   - Rebuild continuous matte fiber texture on the high-frequency layer, sampling from nearby clean paper in the same tonal band so no repeating specks or blurred smudges appear—especially at the far ends where the shorter new string exposes empty paper.
3. **If manual healing struggles across the curving highlight transition:** use a tightly masked generative fill *strictly* for blanking that paper strip (feather a few pixels as a starting point). Describe only the underlying surface positively—never say "no text" or "remove letters":
   > `Continuous matte cream uncoated paper surface with fine fiber grain and smooth cylindrical shading gradient, including the crisp vertical soft-white window reflection continuing uninterrupted down the right curve, matching surrounding lens sharpness and exposure.`
   - Cap generative blank-plate attempts at **2–3 tries**. Composite only the blanked patch back over the locked master; discard any pass that shifts glass, edges, or neighboring text.

### Step 3 — Preserve the label shading and crisp window reflection
Before setting new type, capture the light that must pass *over* the ink so the letters sit inside the photograph rather than on top of it:
1. **Cylindrical shading map:** From the blanked cream-paper layer, isolate the gentle luminance falloff across the 3/4 wrap (darker toward the shadow side, brighter facing the window) so you can apply it softly above the text via **Multiply** or **Soft Light**.
2. **Right-curve window reflection overlay:** Duplicate the vertical window reflection band from the cleaned label (using a luminance mask or Blend-If slider so only the bright reflection values pass through, feathered just enough to avoid harsh keying steps). Place this layer **above** the typography on **Screen** or **Lighten**. Because matte paper still bounces soft window light off dark ink, the reflection should lift the right-side charcoal strokes subtly toward lighter gray-brown while staying aligned with the glass highlight above and below.
   - *Tip:* Before hiding the original master text, note how much lighter the original charcoal characters appear inside that crisp reflection strip—match that exact lift visually in Step 5.

### Step 4 — Typeset and cylinder-warp the new copy
1. Typeset `BATCH 09 — VETIVER & FIG` on a **non-destructive smart object / vector layer** (makes future seasonal swaps trivial without rebuilding the plate).
2. Match the original serif typeface, all-caps styling, stroke weight, tracking, optical kerning, numeral style (`09` matching `04` lining vs. old-style), em-dash length/spacing (`—`), and ampersand (`&`).
3. Confirm whether the label template is **centered** or **left-aligned**—because `VETIVER & FIG` is shorter than `CEDAR & BERGAMOT`, re-anchor accurately rather than artificially widening tracking to fill the old footprint.
4. Draw temporary guide curves tracing the label’s top and bottom paper edges and the bottle’s vertical walls, then warp the text object to the 3/4 cylinder:
   - Arc the baseline and capline smoothly to parallel the top/bottom label edges.
   - Apply **progressive horizontal foreshortening**: compress glyph widths and apparent tracking faster as the label curves away on the right (and slightly on the left edge if receding).
   - Keep vertical stems aligned parallel to the bottle’s sides and label edges so there is no subtle keystoning or tilt mismatch.

### Step 5 — Match ink physics, paper tooth, lens falloff, and grain
1. **Ink color and blend:** Sample dark charcoal from an untouched printed character in the *neutral midtone* region of the label (not pure `#000` and not inside the window reflection). Set the text layer to **Multiply** so subtle warm cream paper tone and fiber tooth read through the ink.
2. **Paper micro-displacement:** Apply a very subtle displacement map derived from the high-pass texture of the cleaned cream paper just enough to break clinical vector razor edges on uncoated stock—subtle enough that serif brackets stay crisp at catalog size.
3. **Optical sharpness and depth-of-field falloff:** Apply a slight overall softening matched to the sharpest untouched printed edges at 100% zoom, then paint a gentle masked increase in blur as the text rolls into the curving right edge (and far left, if softening there) to mirror the lens focal plane.
4. **Matched sensor grain:** Add fine luminance/color-matched camera grain clipped to the new ink strokes (and any healed blank patch) so the edit does not look unusually clean next to the surrounding paper.
5. **Dial in the reflection crossing:** Check which characters intersect the crisp vertical window reflection (after proper alignment/centering). Adjust the Step 3 reflection overlay opacity/Blend-If over those strokes so the highlight runs straight over ink and blank paper alike without punching a dark hole through the glare.

### Step 6 — Export from the layered template
- Keep the layered master file for future batch updates (swapping only the text smart object).
- Export the catalog derivative matching the original color profile and bit-depth requirements, preserving embedded metadata rather than stripping it silently.

---

## 3. Verification Plan

Review side-by-side against the untouched original master at **100% zoom** (and **200%** across the window reflection and healed margins), plus at **actual catalog display size**:

| Check | Method | Pass Criterion |
|---|---|---|
| **Strict locality (no drift)** | Duplicate flattened edit over the locked original master and set to **Difference** blend mode. | Everything outside the replaced text strip—amber glass, dropper cap, window reflection on the glass, paper borders, other copy, and background—reads **pure black**. |
| **Hidden seams & banding** | Toggle a temporary **+1 to +2 stop exposure lift** (or steep contrast curve) across the label. | Zero rectangular patch edges, repeated clone specks, residual ghost ink at the old 27-character outer ends, or 8-bit tonal banding on the curve. |
| **Reflection continuity** | Trace the vertical window reflection straight from glass above, across the label paper and crossing letters, to glass below at 200%. | Continuous line with no kink, gap, or opacity step; ink inside the stripe shows the same soft contrast lift as the original text did. |
| **Cylindrical geometry & copy** | Enable top/bottom label edge guides; proofread character by character. | Exact text **`BATCH 09 — VETIVER & FIG`** (correct `09`, `—`, `&`, spacing); arcs follow the bottle curve smoothly; stems stay parallel to bottle edges; progressive horizontal narrowing matches the 3/4 turn. |
| **Ink & lens realism** | Compare new serif edges and dark charcoal tone directly against untouched label print at 100%. | Warm charcoal (not `#000`), subtle matte paper texture visible inside strokes, matching edge softness/DOF falloff on the right curve, and matched sensor grain. |
| **Catalog glance test** | Zoom out to final catalog size (and briefly view horizontally flipped to reset your eye). | Text reads naturally wrapped around the cylinder with zero floating or flat-overlay feel. |

---

## 4. Troubleshooting and Escalation Rules

Diagnose and fix only the single failing layer instead of stacking global adjustments:

- **Generative blank-plate fill still smudges or bends the reflection after 2–3 tries** → Stop retrying prompts; switch to manual frequency separation plus directional cloning/patching along the cylinder’s luminance bands.
- **Text still punches too dark across the right curve** → Increase the Step 3 reflection overlay opacity/Blend-If contribution over those characters (or dial back ink density gently inside the reflection mask).
- **Text looks flat or "wrapped crookedly"** → Re-check the smart object’s baseline/capline arcs and right-side horizontal foreshortening against the label’s top/bottom paper edges rather than nudging individual letters.
- **Edges feel digital or sticker-sharp** → Match optical blur to untouched print, verify subtle paper-tooth displacement is active, and confirm grain sits inside the ink layer.
- **Faint halos at the ends of `CEDAR & BERGAMOT`** → Expand the blanking mask onto calm cream paper, feather slightly, and pull fresh non-repeating fiber texture along the same vertical shading zone.
