Start at **full target working resolution in 16-bit** (before any downscaling or export). Build bottom-to-top so the espresso machine shares the travertine scene's geometry, lighting direction, reflections, lens falloff, and noise floor.

### Composite finishing checklist

1. **Align geometry and clean trapped sweep pockets**
   - Match the machine's camera height, horizon line, scale, and base plane to the counter (apply subtle perspective warp if the lens angle differs slightly).
   - Clear **interior cutout pockets** that still carry neutral studio sweep tone (behind the portafilter handle, under the feet/drip tray lip, around the steam wand and group head) and confirm straight-alpha edge decontamination so no pale fringe survives against warm stone.

2. **Build a three-tier grounded shadow stack (beneath the machine, `Multiply`)**
   - Never use pure neutral black—sample the backdrop's existing shadow hue (typically slightly cool in warm morning sun, with faint warm travertine bounce near the base).
   - **Layer A — AO contact crease:** razor-tight (`1–3px` feather, high opacity) dark seam directly where feet/base meet the travertine so the machine stops floating.
   - **Layer B — Core under-shadow:** tighter soft shadow (`10–25px` blur, medium opacity) tucked beneath overhanging surfaces (body base, group head, portafilter).
   - **Layer C — Directional cast shadow:** projected **camera-left** (away from the camera-right morning key light), progressively feathered and faded with distance using a gradient mask plus increasing blur.
   - **Preserve travertine texture:** use `Blend If` (Underlying Layer highlight protection) so stone pores and veining show subtly through all three shadow layers instead of turning into flat mud.

3. **Match tonal range and directional lighting (clipped to machine)**
   - Match black/white point and contrast to the backdrop's dynamic range—lift crushed studio blacks slightly if sunlit haze/bounce raises the counter's shadow floor.
   - Use masked `Curves` or non-destructive `Dodge`/`Burn` (`50% gray`, `Soft Light`) to **warm camera-right sunlit planes**, **cool/deepen camera-left shadow faces**, and tuck subtle warm bounce along the underside facing the travertine. Avoid a heavy global color-tint wash that turns brushed steel muddy or overly brassy.

4. **Add material-specific reflections**
   - **On the brushed steel:** dial back stark neutral studio softbox streaks that clash with the kitchen, then clip a softly blurred copy of the backdrop to reflective metal panels (`Soft Light`, `Overlay`, or `Screen` at `10%–25%` starting opacity). Because brushed steel is **anisotropic**, stretch that reflection blur **along the brush-grain direction** rather than using isotropic blur.
   - **On the travertine counter:** if the stone is honed/sealed with any sheen, add a subtle, vertically flipped, softly blurred, gradient-masked reflection of the machine base (low opacity, fading fast with distance). Keep it faint or omit if the travertine is raw matte.

5. **Soften edges and add camera-right light wrap**
   - Match cutout silhouette edge acuity to the backdrop's optical depth of field at the counter plane—remove razor-sharp studio crispness.
   - Clip a blurred copy of the bright backdrop (`Screen` or `Lighten`, `8%–20%` starting opacity) masked tightly to the rim—strongest along **camera-right** and sunlit top edges—so warm morning light wraps gently without a hazy halo. Add delicate highlight bloom only where direct sun grazes sharp steel edges.

6. **Match lens character, grade globally, and unify grain (top of stack)**
   - **Micro-blur / lens match:** apply a barely perceptible `0.3–0.8px` Gaussian or Lens Blur (starting point) and subtle chromatic-edge match to the cutout so it shares the softer AI backdrop's optics.
   - **One light global grade:** apply a single subtle adjustment across both machine and backdrop to align highlight rolloff and shadow tint.
   - **One unified grain layer:** add a single non-destructive `50% gray` fill layer (`Overlay` or `Soft Light`) with monochrome or very low-chroma noise matched in scale and softness to the backdrop's faint organic grain.

7. **Run temporary QA checks before locking the master**
   - Toggle a temporary **B&W luminance check** (desaturate/`Color` fill) and a **high-saturation check** at the top of the stack to confirm the machine's value floor and chroma sit inside the scene.
   - Inspect seams, steel reflections, and contact creases at **100% zoom**. Turn off both QA layers and save the **lossless layered 16-bit master** before deriving flattened final exports.

---

### Bottom-to-top layer stack

| Order | Layer | Clipped to | Blend mode | Key starting settings |
| :--- | :--- | :--- | :--- | :--- |
| Top *(QA)* | B&W luminance + high-saturation checks | None (global) | `Color` / Adj. | Temporary only — hide before export |
| 12 | Unified grain (`50% gray` fill) | None (global) | `Overlay` or `Soft Light` | Monochrome / low-chroma; match backdrop scale |
| 11 | Global unifying grade | None (global) | `Normal` (Adj.) | Light highlight rolloff & shadow-tint tie |
| 10 | Specular edge bloom *(optional)* | Machine | `Screen` | Sun-grazing steel edges only; very subtle |
| 9 | Directional light wrap (blurred backdrop) | Machine | `Screen` or `Lighten` | `8%–20%`; masked tight to camera-right/top rim |
| 8 | Environmental steel reflection (blurred backdrop) | Machine | `Soft Light` / `Overlay` / `Screen` | `10%–25%`; directional blur along brush grain |
| 7 | Directional relight (`50% gray` D&B + masked `Curves`) | Machine | `Soft Light` / `Normal` | Warm camera-right, cool/deepen camera-left, base bounce |
| 6 | Black/white point match (`Levels`/`Curves`) | Machine | `Normal` (Luminosity) | Match scene dynamic range; lift crushed blacks |
| 5 | **Espresso machine cutout** (clean alpha + pockets) | — | `Normal` | `0.3–0.8px` micro-blur + edge-acuity/CA match |
| 4 | Counter sheen reflection *(if honed/sealed)* | None | `Normal` or `Screen` | Vertically flipped base, blurred, low opacity, gradient fade |
| 3 | Shadow C — Directional cast (to camera-left) | None | `Multiply` | Backdrop shadow hue; increasing blur/fade; `Blend If` |
| 2 | Shadow B — Core under-shadow | None | `Multiply` | `10–25px` blur, medium opacity; `Blend If` |
| 1 | Shadow A — AO contact crease | None | `Multiply` | `1–3px` feather, high opacity; `Blend If` |
| Base | Sunlit travertine kitchen counter backdrop | — | `Normal` | Approved 16-bit working-resolution plate |
