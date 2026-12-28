# Composite cohesion and optical finishing

Use this bottom-to-top finishing sequence when integrating a real photo or clean cutout onto a separate backdrop so the subject sits physically inside the scene rather than floating like a pasted sticker. Work at full working resolution before archiving the master.

## Step-by-step layer stack and finishing mechanics

1. **Perspective, horizon, scale, and inner-cutout audit:**
   - Align the subject's camera height, horizon line, and base plane with the supporting surface before building shadows (subtle perspective warp if lens angle differs slightly).
   - Inspect and clear any **trapped interior cutout pockets** (gaps under handles, bases, loops, or feet) that still carry old studio sweep tones, and verify straight-alpha edge decontamination.
2. **Three-tier grounded shadow stack (beneath the subject, `Multiply` blend mode):**
   - Never paint shadows in pure neutral black—sample the backdrop's existing shadow hue/temperature (typically slightly cool in warm daylight, or warm-tinted by bounce light).
   - **Layer A — Ambient-occlusion contact crease:** razor-tight (`1`–`3px` feather as a starting point), high-opacity dark crease directly where the object physically touches the surface so it never floats.
   - **Layer B — Core under-shadow:** tighter soft shadow immediately beneath overhanging edges (`10`–`25px` blur, medium opacity).
   - **Layer C — Directional cast shadow:** longer shadow projected away from the primary key light, progressively feathered and faded with distance from the contact point (gradient mask + increasing blur).
   - **Preserve underlying surface texture:** use luminosity blending (`Blend If` / underlying layer highlight protection) so surface grain, stone pores, or wood texture stay subtly visible inside the shadow instead of turning into flat opaque mud.
3. **Directional relighting, tonal range, and color-temperature matching (clipped to subject):**
   - **Black/white point and contrast:** match the subject's deepest shadows and specular highlights to the backdrop's dynamic range (lift crushed studio blacks if the backdrop has atmospheric haze or warm sunlit bounce).
   - **Directional modeling and color balance:** warm sunlit planes and cool/deepen the shadow-facing side with masked `Curves` or non-destructive `Dodge`/`Burn` (`50% gray` `Soft Light` layer) so lighting direction, self-shadowing, and ambient bounce match the scene while preserving authentic product-finish color truth (avoiding heavy global tint washes that turn neutral metals or whites muddy).
   - **Visual QA check layers:** temporarily toggle a **B&W luminance check** layer (desaturate/Color fill) and a high-saturation check layer on top of the stack to verify the subject's value floor and chroma sit seamlessly inside the scene.
4. **Material-specific environmental reflections and surface sheen:**
   - **Reflections *on* the subject:** tame flat neutral studio softbox reflections where they clash with the room, and map a softly blurred copy of the backdrop clipped to reflective faces (`Soft Light` or `Overlay`/`Screen` at subtle `10%`–`25%` opacity as a starting point). On anisotropic materials (such as brushed metal), stretch reflection blur along the brush-grain direction rather than using isotropic blur.
   - **Reflection *on* the supporting surface:** if the countertop, floor, or table has sheen, add a subtle, vertically flipped, softly blurred, gradient-masked reflection of the subject's base (`Low opacity`, masked to fade quickly with distance).
5. **Edge softness and directional light wrap:**
   - Match cutout edge acuity to the backdrop's optical depth of field at that distance (avoid razor-sharp studio edges against a soft focal plane).
   - **Directional light wrap:** on edges facing bright background illumination, clip a blurred copy of the bright backdrop masked tightly to the silhouette edge (`Screen` or `Lighten`, `8%`–`20%` opacity as a starting point) so ambient light wraps gently around the rim without turning into a hazy glow. Add delicate highlight bloom only where direct sunlit speculars graze sharp metal/glass edges.
6. **Optical acuity match and unifying global finish (top of stack):**
   - **Lens/micro-blur match:** if an ultra-crisp studio cutout sits inside a slightly softer generated or wide-aperture backdrop, apply a barely perceptible micro-blur (`0.3`–`0.8px` Gaussian or Lens Blur as a starting point) and subtle chromatic-edge match to the cutout so both layers share one lens character.
   - **Unifying color grade:** apply one light global grade layer across the entire composite (both subject and backdrop) to tie highlight rolloff and shadow tint together.
   - **Single unified grain pass:** add ONE non-destructive film-grain / sensor-noise layer at the very top (`50% gray` fill layer set to `Overlay` or `Soft Light`, monochrome or very low-chroma noise matched in scale and softness to the backdrop's grain) so both subject and scene share one continuous noise floor.

When handing off a compositing checklist to a retoucher, include a concise bottom-to-top layer-stack summary showing exact blend modes and clipping relationships so the sequence can be built straight into a layered file.
