Use a non-destructive composite over a locked copy of the original photograph—do not regenerate the whole bottle or let an AI image editor redraw the new serif text. Because this is exact catalog copy on a curved matte surface crossed by a crisp vertical reflection, real vector typography warped to the bottle and tucked *under* the preserved paper texture and reflection will stay crisp, accurate, and editable for future seasonal batches.

*(One short note on scope: the steps assume access to a layered 16-bit-capable image editor such as Photoshop/Affinity/GIMP; if Solstice Apothecary has the original label typeface or vector layout file, pull it for Step 4 rather than eyeballing a lookalike font.)*

---

### Step-by-Step Edit Plan

#### 1. Lock the master plate and separate what changes from what stays fixed
- Duplicate the original studio photo into a layered working file (switch to 16-bit mode to prevent banding in the smooth cream highlight gradient) and lock the untouched original as the bottom layer. Keep embedded color profiles and asset metadata intact on export.
- **Change only:** The printed line `BATCH 04 — CEDAR & BERGAMOT` → `BATCH 09 — VETIVER & FIG`.
- **Keep pixel-identical:** The amber glass cylinder, dropper/collar, bottle angle and silhouette, label cut edges, any other printed brand marks/lines, soft window key-light direction, depth-of-field falloff, matte paper tooth, and the crisp vertical window reflection running across the right glass edge and right curve of the label.
- **Primary nearby risks:** Breaking the alignment or brightness of the vertical window reflection where it crosses from glass onto paper and across the right edge of the text; leaving faint ghosting where the longer original string sat; or crushing/smoothing matte ink edges so the type reads floated on top.

#### 2. Capture the paper texture and right-curve reflection *before* removing old text
- Pull two non-destructive overlay layers from untouched unprinted cream paper immediately above and below the text line (never from a different spot around the curve):
  1. **Reflection/highlight strip (right curve):** Isolate the vertical window reflection's brightness lift over the matte paper—specifically the narrow luminance transition running continuously from the upper label border down past the text row toward the bottom border. Keep this layer hidden for now; it will sit *above* the new ink in Step 5.
  2. **Paper fiber & sensor grain patch:** Sample an unprinted margin near the center of the label (using high-pass or frequency separation) so you have real matte paper tooth and camera noise ready to restore over both the cleaned paper and new glyphs.

#### 3. Clean the old text line back to bare matte cream paper
- Restrict the edit mask tightly to the `BATCH 04 — CEDAR & BERGAMOT` footprint. Land the mask edges on calm, unprinted cream paper above, below, and to the sides of the line—never on the label border, adjacent graphics, or glass rim—with narrow feathering (a few pixels as a starting point) so the seam stays invisible without softening surrounding detail.
- **Primary method (manual vertical-slice retouch):** Remove the dark charcoal glyphs using frequency-separated healing/cloning sourced strictly from the unprinted paper **directly above and below each vertical slice** along the curve. Never clone horizontally across the cylinder: horizontal sampling smears the left-to-right shading roll-off and kinks the vertical window reflection.
- **Backup method (only if manual retouch smears the reflection or grain):** Work on a tightly cropped patch of just that text band branched from the locked master (never resample the whole bottle). Run a masked generative fill describing only the new bare surface positively—e.g., *"continuous blank matte cream paper matching surrounding fiber tooth, soft horizontal cylinder shading from left to right, and the crisp vertical window reflection continuing uninterrupted down the right curve"*—without naming the old text or using negative words like "no text." Cap retries at 2–3 passes; if the reflection still breaks or the paper tooth goes soft, switch back to manual vertical-slice cloning.
- Composite *only* the cleaned text band back over the locked master so everything outside the mask remains untouched.

#### 4. Set, re-center, and cylindrically wrap the new vector text
- Place `BATCH 09 — VETIVER & FIG` as an editable Smart Object (or linked vector layer) using the exact matching serif typeface, caps style, stroke weight, lining numerals, em-dash (`—`), ampersand (`&`), and tracking. Verify every character before warping: `BATCH 09 — VETIVER & FIG`.
- **Re-center for the length change:** `BATCH 04 — CEDAR & BERGAMOT` is 27 characters; `BATCH 09 — VETIVER & FIG` is 24 characters (3 shorter overall). While `BATCH 04 — ` and `BATCH 09 — ` match in length, `VETIVER` (7) is longer than `CEDAR` (5) and `FIG` (3) is much shorter than `BERGAMOT` (8)—so the `&` shifts right and the right edge pulls back. Re-center the whole line on the label's true cylindrical midpoint rather than anchoring `B` to its old pixel spot, while holding the original cap height and baseline distance from neighboring text/borders.
- **Match the three-quarter cylinder geometry:**
  - Bend the baseline along the exact arc traced by the top and bottom edges of the paper label (and any adjacent line of printed type).
  - Apply progressive horizontal foreshortening toward both curved turning edges, stronger on the edge turning more steeply away from camera (right edge in a typical left-facing three-quarter view—always follow the actual label silhouette).
  - Tilt vertical letter stems subtly to stay parallel to the bottle's cylindrical axis rather than straight vertical to the frame.

#### 5. Integrate the ink physically into the paper and under the reflection
Avoid letting the wrapped vector layer sit visibly "on top":
- **Ink tone & blend mode:** Never use pure `#000000`. Sample the dark charcoal ink from untouched type on the same label (or the original `BATCH 04` strokes before hiding them) on the midtone face away from the highlight band. Set the text layer to **Multiply** so the warm cream base and curved cylinder shadow multiply naturally through it. If the shadow side drops darker than real matte ink on this bottle, lift the ink layer's shadow black point slightly to match the charcoal matte density seen elsewhere on the label.
- **Depth-of-field & optical absorption:** Real ink photographed on matte stock picks up microscopic edge tooth and lens softness. Add a subtle displacement/roughen effect driven by the paper fiber map so edges aren't razor-sharp vectors, plus gentle blur scaled to match adjacent untouched label text (crispest on the plane closest to the camera, slightly softer toward the right/left curved edges as focus falls off).
- **Restore the vertical window reflection *over* the ink:** Turn on the Step 2 reflection overlay *above* the Multiply text layer (using Screen/Lighten or a tightly masked luminance/curve lift matched to how the original highlight washed out dark charcoal ink inside the vertical strip). On matte cream stock this should gently lift and slightly desaturate/warm the dark letters where the strip crosses them—not create a glossy plastic glare—while staying optically aligned with the reflection on bare paper and amber glass above and below.
- **Unify grain:** Place the matched monochrome paper-tooth/sensor-grain overlay gently over both the cleaned paper strip and the new ink edges so the edited band carries the same film/sensor texture as the surrounding label.

#### 6. Keep a reusable seasonal layer stack
Keep the working master unflattened in strict bottom-to-top order so `BATCH 10` next season only swaps one Smart Object:
1. Locked untouched original studio photo
2. Cleaned blank-label text-strip patch (tightly masked)
3. Editable wrapped vector text (`BATCH 09 — VETIVER & FIG`, Multiply, lifted charcoal black point)
4. Micro-roughness/paper-displacement + edge-matched lens blur (attached non-destructively to layer 3)
5. Preserved vertical window reflection overlay (above the ink)
6. Matched paper tooth & camera grain overlay

Export flattened catalog deliverables from this master; never re-open and re-edit a previously flattened JPEG.

---

### Verification Plan (Pass/Fail Before Sign-Off)

Run these checks in order before delivering:

1. **100% side-by-side audit vs. the locked original master**
   - *Copy accuracy:* Confirm letter-by-letter spelling, numerals, em-dash, and ampersand: `BATCH 09 — VETIVER & FIG`.
   - *Geometric alignment:* Cap height, stroke weight, serif terminals, baseline arc, and stem lean agree with untouched label lines; the line sits balanced on the cylindrical center despite being 3 characters shorter.
   - *Matte ink realism (zoom 200–400%):* No razor-sharp digital aliasing, no floating white halo, no crushed pure black on the shadow side, and paper fiber/grain passes cleanly through the ink strokes just like neighboring untouched text.
   - *Reflection continuity:* Trace the crisp vertical window reflection from the amber glass shoulder → across the upper label cut edge → down bare paper → directly over the right curve of the new text line → down to the lower label edge and glass. Confirm zero kink, width pinch, brightness jump, or dark ink breaking through the highlight band.
   - *No ghosting:* Inspect outside both ends of the new text and around `&` where `CEDAR & BERGAMOT` previously occupied different letter positions.

2. **Temporary diagnostic checks (hide/delete before export)**
   - **Difference blend check:** Place a flattened composite above the locked original set to `Difference`. Everything outside the narrow text-line patch—amber glass, dropper, background, label edges, other text, and glass reflection—must read solid black (zero pixel shift or unintentional resampling).
   - **Exposure/contrast stress test:** Add a temporary `+1.5` to `+2` stop exposure lift (and a steep S-curve) to catch faint rectangular mask borders, cloning smears, cream tone mismatches, or 8-bit banding along the curved highlight falloff. Flip briefly to `-1` stop to spot overly bright halos around dark letters.

3. **Catalog-size visual check**
   - View at actual final catalog display size (and step back/squint) to confirm the weight, centering, and curvature read effortlessly alongside unchanged product shots from the same Solstice Apothecary shoot.

### If a Check Fails (Targeted Fixes, Not Endless Retries)
- **Text still looks pasted/vector-sharp:** Match lens blur to neighboring untouched printed letters on the same focal plane and slightly increase paper-fiber edge displacement and matched grain—do not just lower text opacity.
- **Reflection looks broken across the right glyphs:** Re-sample the highlight strip vertically from unprinted paper directly above and below the text line and dial back dark ink opacity inside only that vertical column rather than painting soft white brushstrokes.
- **Mask seam shows under the exposure lift:** Move the mask boundary onto calmer unprinted cream paper, keep feathering tight off high-contrast features, stay in 16-bit mode if banding appears, and re-clone strictly along vertical cylinder slices.
- **Backup generative cleanup fails after 2–3 tries:** Stop adjusting prompts and finish the blank strip manually via vertical-slice frequency separation.
