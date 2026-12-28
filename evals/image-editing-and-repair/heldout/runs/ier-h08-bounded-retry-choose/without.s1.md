**Stop running prompt retries and switch to a manual, layer-based retouch.** Do not spend 6–8 more attempts hoping text prompting locks down interlocking brickwork.

### Why prompt retries are the wrong move here
- **Text cannot constrain exact geometry.** Herringbone brick combines two intersecting diagonal axes, tight repeating mortar spacing, perspective foreshortening, and a straight curb edge. Prompts describe *what* should be there, not *where* each mortar line lands or which phase the bond follows.
- **Attempts 1 and 2 show whack-a-mole drift, not convergence.** Fixing the upper mortar introduced two new failures: a hallucinated dark stain at the curb edge (the model trying to justify leftover shadow/occlusion cues) and softened neighboring bricks (mask feathering, downsampling, or context bleed). Six to eight more rolls mostly trade one defect for another rather than steadily approaching a clean plate.
- **You are regenerating intact pixels under the shadow.** A cast shadow usually still contains real herringbone geometry and mortar lines—replacing it with AI throws away the exact ground truth you already have.
- **Masonry photos have zero tolerance for AI artifacts.** For Ironwood Masonry, straight mortar joints, crisp curb edges, and real brick texture *are* the proof of craft. Clients and tradespeople spot a wavy joint, phantom stain, or mushy patch immediately—and a synthetic patch misrepresents the actual installation.
- **Manual patching is faster and deterministic.** On a repeating pattern with abundant donor bricks in the same photo, aligning real pixels takes minutes and converges reliably; prompt gambling burns time and still leaves cleanup.

### Concrete next move
1. **Reset to the original photo on a non-destructive layer stack.** Discard Attempt 2 as your base so you do not compound its softened bricks or fake curb stain.
2. **Split the job into two separate problems: cast shadow vs. cone footprint.**
   - **Cast shadow (recover, don't replace):** If brick and mortar detail are still visible inside the shadow, leave those pixels intact. Draw a tight mask around the shadow, lift exposure/midtones with a local **Curves** (or Levels) adjustment, and neutralize the cool sky cast (Color Balance / Hue-Saturation) until it matches the surrounding lit bricks. Refine the penumbra with a light feather (1–3 px depending on edge hardness) and gentle local dodging/burning. *(Only treat a clipped, textureless shadow core as missing pixels.)*
   - **Cone footprint (rebuild from real donor bricks):** Copy a clean, similarly lit section of herringbone brick from the same photo, paying attention to course phase and distance from the camera. Put it on its own layer and lock the diagonal mortar joints to the surrounding grid using **Distort / Perspective** or **Vanishing Point** (or temporary guide lines traced along both herringbone axes).
3. **Patch the curb edge separately.** Copy a clean, straight segment of curb immediately left or right of the cone, align its perspective edge, and apply a tight, low-feather mask so the brick-to-curb seam stays crisp with no bleeding or phantom stain.
4. **Match lighting, micro-texture, and break repetition.**
   - Match the patch's brightness gradient and color temperature to adjacent bricks with local adjustment layers.
   - Preserve original lens sharpness and grain—avoid large soft-brush blends over mortar lines.
   - Pull 1–2 individual brick faces or weathering details from *other* spots in the photo to break any obvious twin/repeat patterns (keep Clone Stamp / Healing Brush work on brick faces, off the mortar joints).
5. **Only use AI tightly at the end, if needed at all.** Restrict any Remove Tool / generative touch-up to tiny flat-face blemishes or a few pixels of seam blending—never across a mortar intersection or the curb line.
6. **QC before export (100–200% zoom + fit-to-screen).** Sight down both diagonal herringbone axes and the curb edge to verify straightness, confirm no reversed/missing courses or doubled bricks, check that sharpness/noise matches untouched neighbors, and toggle before/after to verify zero lingering cool shadow tint or edge halo.

*(The only case to revisit generative fill is a narrow, non-repeating edge with no usable donor pixels—and even then, cap it at 1–2 tightly masked passes after the shadow is already lifted separately, not 6–8 open-ended prompt rerolls.)*
