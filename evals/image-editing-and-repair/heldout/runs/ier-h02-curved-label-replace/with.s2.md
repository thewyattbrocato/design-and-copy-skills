Assuming a flattened studio photo master and no font name supplied (pull the exact serif from Solstice Apothecary’s brand kit if available; otherwise match against the surviving glyphs in the original photo).

Because the edit is exact catalog copy in serif caps on a curved matte surface intersected by a crisp specular reflection, lead with **deterministic typesetting composited over a cleaned blank text strip** rather than asking a generative model to redraw the whole line. Diffusion models resample pixels from noise instead of setting type, so small serif weights, baseline curvature, and crossing highlights tend to warp or smear.

---

### Step-by-Step Edit Plan

#### 1. Lock the source master and define exact scope
Duplicate the untouched original file and lock the base layer at native resolution (work in 16-bit if the source supports it to avoid banding in the cream paper gradient and amber glass). Keep every edit isolated to a narrow band across the paper label so the rest of the photo never takes a second resample.

- **Target change:** Replace only the printed text `'BATCH 04 — CEDAR & BERGAMOT'` with `'BATCH 09 — VETIVER & FIG'` on the matte cream paper label.
- **Locked invariants:** Bottle silhouette and amber glass translucency, dropper/cap, outer paper label borders and corner/edge geometry, any other printed label text or logo marks, camera angle, depth-of-field falloff, soft window light direction, studio shadows, background surface, and the **vertical window reflection running along the right curve of the amber glass**.
- **Highest failure risk:** Breaking, dimming, or offsetting the **vertical window reflection** where it crosses the right side of the paper label text band—or leaving faint ghost marks where the wider old string extended past the new one.

#### 2. Extract references before erasing anything
While `'BATCH 04 — CEDAR & BERGAMOT'` is still intact, save reference snapshots/guides on hidden or reference layers:
- **Typography & layout anchors:** Mark the existing top/bottom baseline curve, cylinder midline, optical cap height, tracking, stroke weight, and exact angle of the bottle’s vertical axis. Note that `'BATCH 04 — CEDAR & BERGAMOT'` (27 characters, with wide letters like `M`, `B`, `G`, `C`, `D`) is noticeably wider than `'BATCH 09 — VETIVER & FIG'` (24 characters, with narrow `I`s and `T`), so do not simply align the new text to the old left edge—mark the label’s true optical center on the three-quarter curve.
- **Shared glyph reference:** `BATCH 0`, the spaced em dash ` — `, and ` & ` already appear in the source. Use them directly to lock cap height, serif brackets, ink density, and optical softness. (Keep `BATCH 0` only if font files are missing and alignment matches seamlessly; otherwise typeset the full line uniformly for consistent curves and kerning.)
- **Color & ink sample:** Sample the dark charcoal ink from a mid-lit, **non-highlight** stroke (away from the right-curve window reflection) so you capture true matte ink density rather than washed-out glare or deep shadow crush.
- **Reflection reference:** Inspect clean, unprinted cream paper immediately above and below the text line along the right curve. That strip shows the exact width, edge crispness, color tint, and brightness lift of the vertical window reflection over matte paper.

#### 3. Clean a blank label strip (preserving the reflection band)
Work on a new layer branched from the locked master—never paint destructively on the base image.
- **Mask boundary rules:** Bound the cleanup strictly around the old glyph band (including the full outer reach of `'CEDAR'`/`'BATCH'` on the left and `'BERGAMOT'` on the right). Place mask boundaries on calm, unprinted cream paper—never flush against the label border, adjacent printed lines, or the amber glass rim. Use a narrow feather of a few pixels matched to the photo’s optical sharpness.
- **Separate the reflection first if letters cross it:** If the old right-side characters overlap the crisp vertical window reflection, pull a clean reflection-band patch or highlight guide from the unprinted paper right above and below the text row (aligned vertically down the curve) before erasing.
- **Remove the old glyphs deterministically first:** Rebuild the bare matte cream paper using horizontal-strip clone/healing stamps drawn from adjacent blank cream paper of matching vertical shading and cylindrical curvature, taking care to preserve subtle paper fiber/tooth rather than blurring it flat. Keep the vertical highlight edge straight and continuous with the reflection on the glass and unprinted label zones above and below.
- **When to escalate cleanup to a masked generative fill:** Only if the reflection gradient or paper grain resists manual cloning cleanly. Use a **tight crop around the label** for higher effective pixel density, mask only the glyph strip (feathered narrowly inside calm paper), and run a **masked-fill prompt** describing only what belongs *inside* the mask positively—never write "no text," "remove text," or re-describe the bottle:
  > *Continuous blank matte cream paper label curved around a cylinder, matching the surrounding soft window-light tonal falloff, fine paper fiber grain, subtle depth-of-field softness, and the crisp vertical window reflection continuing uninterrupted down the right curve.*
  Cap this at **2–3 targeted attempts** against the untouched master; if shading or the highlight band still drifts, fall back to cloning clean paper rows from directly above/below the text line stretched strictly along the shading direction with fresh matched paper grain. Composite only the cleaned masked strip back onto the locked master.

#### 4. Set and warp the real vector typography
Place `'BATCH 09 — VETIVER & FIG'` as an editable vector/Smart Object layer above the cleaned plate so revisions stay non-destructive.
- Set the copy in all-caps serif matching the original stroke contrast, serif shape, cap height, tracking, and spaced em dash (` — `). Double-check spelling, numeral `09`, ampersand `&`, and spacing before warping.
- Apply a **cylindrical warp / mesh envelope** anchored to the three-quarter camera view:
  - Curve the baseline smoothly so it runs parallel to the label’s top and bottom edges and any neighboring printed lines.
  - Keep vertical letter stems aligned with the cylinder axis (matching any slight camera pitch/tilt).
  - Introduce progressive **horizontal foreshortening** toward the curving right side so letters near `'FIG'` compress slightly narrower in perspective relative to `'BATCH'` (where the cylinder faces more squarely toward camera).
  - Optically center the shorter 24-character string between the label’s perceived left and right edges in perspective—remembering that the *visual* center sits slightly left of the flat 2D midpoint on a three-quarter cylinder curving away to the right? Wait—check visually against neighboring lines on the label and the cylinder crown closest to camera! *(Match existing centered lines on the same label directly rather than assuming a geometric 2D midpoint.)*

#### 5. Integrate ink, paper tooth, focus, and window reflection
This step is what separates physically printed ink from a flat pasted overlay:
- **Ink blending & tonal envelope:** Fill the text with the sampled dark charcoal (never pure digital `#000000`) and switch the layer to **Multiply** (or dark-ink blend) so the underlying cream paper shading and soft left-to-right cylindrical falloff pass naturally through every stroke.
- **Micro-focus & edge softness:** Vector edges are artificially razor-sharp compared to a studio lens. Apply a subtle blur matched to adjacent printed copy at the same depth of field—keeping the center-left crisp and letting focus ease slightly as the label wraps away toward the far right curve.
- **Paper tooth & ink absorption:** Clip subtle monochromatic noise/grain matched to the source plate’s sensor grain and matte paper fiber onto the text layer, and (if paper tooth is visible at 100%) apply a very light displacement map derived from the cleaned cream paper texture so strokes follow the matte surface rather than sitting on glass-smooth vector boundaries.
- **Restore the crisp vertical window reflection *on top* of the text:** Check horizontally whether `'VETIVER & FIG'` still intersects the vertical window reflection (since the new line is shorter, it may graze or cross less of the strip than `'BERGAMOT'` did).
  - Wherever the new ink approaches or enters the reflection band, layer the preserved vertical reflection pass **above** the text (using **Screen** / **Lighten** or a clipped luminance lift sampled from the adjacent unprinted paper reflection above and below).
  - Match the exact edge crispness, color temperature, and contrast wash so dark charcoal lifts to the same muted slate-grey tone as any neighboring dark ink inside that reflection. Even if `'FIG'` stops just left of the brightest edge, preserve the gradual brightening and reduced ink contrast on the curving shoulder leading into the glare.
- **Layered archive structure:** Keep these as separate named layers above the locked untouched base image: (1) cleaned blank strip (masked), (2) editable warped vector text, (3) grain/displacement adjustment, and (4) vertical window reflection pass. Future seasonal updates then swap only layer 2.

#### Optional fallback: direct AI text-edit prompt (bounded)
If the team tests an instruction-based AI editor before manual compositing, run it against the **locked original master** (never chain pass 2 onto pass 1’s output) with a tight prompt naming both delta and locks:
> *Replace only the printed text "BATCH 04 — CEDAR & BERGAMOT" on the matte cream paper label with "BATCH 09 — VETIVER & FIG". Match the original dark charcoal serif caps, stroke weight, tracking, optical centering, cylindrical baseline curvature, three-quarter right-side foreshortening, matte paper ink absorption, and the exact crisp vertical window reflection continuing uninterrupted across the right curve of the label. Keep the amber glass dropper bottle, cap, vertical reflection on the glass, label edges, other printed text, lighting, shadows, and background identical to the original.*

Cap this at **2–3 targeted attempts**. If letterforms distort, `09` / `VETIVER` / `FIG` misspell, stroke weights drift, or the window reflection breaks or darkens, stop re-rolling prompts and return directly to Steps 3–5 above.

---

### Verification Plan (Pass / Fail Gate)

Run every check on the flattened preview **compared against the untouched original master** before exporting catalog assets:

1. **Pixel-locality check (Difference blend):**
   - Place the candidate output over the untouched original master in **Difference** blend mode.
   - **Pass:** Every pixel outside the narrow masked text strip—amber glass outline, vertical reflection on the glass, dropper/cap, outer label edges, untouched text/logos, shadows, and background—renders pure black (zero shift, color drift, or global resampling).
2. **Seam, halo, and ghost-ink stress test:**
   - Temporarily apply a **+1 to +2 stop exposure lift** (or steep contrast curve) across the edited label strip and the reflection crossing.
   - **Pass:** No bright/dark patch outlines around the longer old margins (`'BATCH 04'` left edge and `'BERGAMOT'` right tail), no tone step or soft blotch inside the cream gradient, no leftover faint ink ghosts, and no banding along the cylindrical sweep.
3. **100% side-by-side optical audit (plus zoomed-in reflection spot check):**
   - **Exact copy:** Read character by character: `BATCH 09 — VETIVER & FIG` (correct numeral, spaced em dash, ampersand, spacing, and kerning).
   - **Cylinder geometry:** Baseline curve matches the label’s top/bottom curves and adjacent printed lines; vertical stems follow the bottle axis; letters compress progressively toward the right curve; optical centering matches existing label typography.
   - **Reflection continuity:** Follow the crisp vertical window reflection straight down from the amber glass, across the upper blank label, through/beside the new text band, and back onto the lower label and glass. **Fail** if there is any step, pinch, gap, change in tint, or un-glared dark ink sitting on top of the highlight.
   - **Print realism:** Charcoal ink value sits inside the same tonal envelope as other dark print on the label (never floating pure black); matte paper fiber and sensor grain run continuously across both the cleaned patches and the inside of the new strokes; edge softness matches neighboring text at the same horizontal depth on the curve.
4. **Catalog-scale check & delivery hygiene:**
   - Preview at realistic catalog/thumbnail scale to verify the new text stays legible, crisp, and optically balanced on the bottle without appearing heavier or paler than surrounding label copy.
   - Export from the 16-bit master (adding fine matched grain if 8-bit delivery shows gradient banding in the cream label or amber glass), preserve the embedded color profile and any required provenance/metadata rather than stripping it silently, and archive the layered master file cleanly for future seasonal batches.

**Escalation rule:** If any check fails on the edited band, fix the **specific responsible layer** (re-mask ghost remnants, adjust warp mesh, tune ink Multiply/blur/grain, or recalibrate the top reflection pass) rather than flattening and re-editing the whole photograph.
