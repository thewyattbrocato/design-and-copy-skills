Assume you are working at **full final working resolution in 16-bit** before archiving the master and exporting (do not upscale after compositing or adding grain).

### Step-by-step composite finishing checklist

1. **Match geometry and clean the cutout (before shadows)**
   - Align camera height, horizon line, base plane, and physical scale of the machine to the travertine counter; apply a subtle perspective warp if the lens angle differs slightly.
   - Remove **trapped neutral-sweep pockets** inside the cutout (gaps between the feet, beneath the drip tray and group head, around the steam wand, portafilter handle, and cup rails).
   - Confirm straight-alpha edge decontamination so no pale neutral halo appears against warm stone.

2. **Build a three-tier shadow stack beneath the machine (`Multiply`)**
   - Sample shadow color from existing shaded areas in the backdrop—never use pure neutral black (in warm morning light, shadow fill typically shifts slightly cooler, with warm stone bounce near contact).
   - **Contact AO crease:** tight `1–3 px` feather, high opacity strictly where the rubber feet/base touch the stone.
   - **Core under-shadow:** tighter soft shadow (`10–25 px` blur, medium opacity) tucked beneath the chassis overhang and drip tray.
   - **Directional cast shadow:** projected **toward camera-left** (away from the camera-right key light), progressively blurred and faded with distance using a gradient mask.
   - **Preserve travertine texture:** apply `Blend If` (split/feathered Underlying Layer highlight sliders) or luminosity masking so stone pores and pitting remain visible inside the shadows instead of turning flat.

3. **Relight and match dynamic range (clipped to the machine)**
   - **Black/white points (`Curves` / `Levels`):** match the deepest shadows and brightest highlights to the backdrop—lift crushed studio blacks slightly if the sunlit scene has soft morning bounce/haze.
   - **Directional modeling (masked `Curves` or `50% gray` `Soft Light` Dodge/Burn):** warm the **camera-right** planes and front right-facing bevels catching morning light; cool and deepen the **camera-left** planes facing away from the key. Keep brushed steel believable and neutral-metallic rather than washing it in an overall amber tint.
   - **Temporary QA checks (top of stack, hide before export):** toggle a **B&W luminance check** layer (`Color` fill or desaturate) and a **high-saturation check** layer to verify value floor, contrast, and chroma sit seamlessly inside the scene.

4. **Match brushed-steel reflections and counter sheen**
   - **Reflections *on* the steel (clipped):** knock back clinical, flat studio softbox reflections that conflict with the kitchen lighting. Add a blurred copy of the sunlit backdrop (`Soft Light`, `Overlay`, or `Screen`, starting around `10%–25%` opacity).
     - On **brushed steel**, stretch the reflection blur **directionally along the brush grain** (anisotropic Motion Blur), not uniformly.
     - On **mirror-chrome trim, gauges, and portafilter collar**, use a softer isotropic blur so crisp room shapes read accurately.
   - **Reflection *on* the travertine (conditional):** travertine is often honed/matte—if dead matte, skip it. If honed-satin or slightly polished, add a vertically flipped, softly blurred, gradient-masked base reflection at very low opacity that fades within a short distance of the feet.

5. **Match edge acuity, add directional light wrap, and soften optics**
   - **Edge softness:** soften cutout edges to match the backdrop's depth-of-field falloff (slightly softer on rear edges receding away from the focal plane).
   - **Directional light wrap:** clip a blurred copy of the bright **camera-right** backdrop, tightly masked to the right-facing (and backlit) silhouette rim (`Screen` or `Lighten`, `8%–20%` opacity starting point), keeping it tight so it reads as grazing sunlight, not haze.
   - **Specular bloom:** add subtle, restrained highlight bloom only where direct morning speculars kiss sharp chrome/steel corners on the right side.
   - **Optical micro-blur:** apply a barely perceptible `0.3–0.8 px` Gaussian or Lens Blur (plus slight chromatic-edge matching if the backdrop shows fringing) so the crisp studio photo shares the softer lens character of the AI scene.

6. **Unify the entire frame at the top of the stack**
   - **Global color grade:** one light adjustment across **both** subject and backdrop to align highlight rolloff and shadow tint.
   - **Single unified grain layer:** one non-destructive `50% gray` fill layer set to `Overlay` or `Soft Light` with monochrome (or very low-chroma) noise scaled and softened to match the backdrop's faint organic grain.
   - **Pre-export gate:** hide the temporary B&W and saturation QA layers, archive the lossless **16-bit master**, and derive every final channel export one-way from that master.

---

### Bottom-to-top layer stack (ready to build)

| Layer (top to bottom) | Scope / Clipping | Blend Mode | Purpose & key note |
| :--- | :--- | :--- | :--- |
| `[QA]` High-Sat / B&W Check | Unclipped (global) | Normal / Color | Temporary check only — **hide before export** |
| Unified Film Grain (`50% gray`) | Unclipped (global) | `Overlay` / `Soft Light` | Single noise floor matched to backdrop grain scale |
| Global Unifying Grade | Unclipped (global) | Normal | Light highlight/shadow tie-in across whole frame |
| Specular Rim Bloom | Clipped or rim-masked | `Screen` / `Linear Dodge` | Tiny grazing bloom on camera-right steel/chrome corners |
| Directional Light Wrap | Clipped to machine, edge-masked | `Screen` / `Lighten` | `8%–20%`, blurred bright camera-right backdrop along rim |
| Directional Relighting / D&B (`50% gray`) | Clipped to machine | `Soft Light` | Warm camera-right key; cool/deepen camera-left fill |
| Black/White Point & Color Curves | Clipped to machine | Normal | Match luminance floor and highlight rolloff (keep steel true) |
| Environmental Reflections (Backdrop copy) | Clipped to metal masks | `Soft Light` / `Overlay` / `Screen` | `10%–25%`; directional Motion Blur along brush grain |
| **Espresso Machine Cutout** (16-bit, clean alpha) | Base subject | Normal | Perspective-matched; `0.3–0.8 px` micro-blur; clean pockets |
| Cast Shadow (toward camera-left) | Unclipped (below subject) | `Multiply` | Tinted; progressive blur/fade; `Blend If` preserves stone |
| Core Under-Shadow | Unclipped (below subject) | `Multiply` | Tinted; `10–25 px` blur beneath overhangs/drip tray |
| Contact AO Crease | Unclipped (below subject) | `Multiply` | Tinted; tight `1–3 px` feather right under feet/base |
| Travertine Base Reflection *(if satin/polished)* | Unclipped (below shadows) | Normal / `Soft Light` | Vertically flipped, blurred, fast gradient fade, low opacity |
| **Travertine Kitchen Counter Backdrop** | Locked base | Normal | Unmodified approved plate |
