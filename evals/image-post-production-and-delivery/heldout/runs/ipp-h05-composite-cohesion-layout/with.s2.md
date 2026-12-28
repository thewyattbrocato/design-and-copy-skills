Work in **16-bit** at **full final working resolution** before building any layer below (assuming 16-bit Adobe RGB for print+web, or Display P3 for digital-only)—never composite or add grain at draft size and upscale afterward. All pixel radii and opacities below are starting points; scale them to your canvas resolution.

### Step-by-step finishing checklist

1. **Perspective, scale, and cutout cleanup**
   - Match the machine's camera height, horizon line, and base plane to the travertine countertop before drawing shadows (apply a subtle perspective warp if the lens angle differs slightly).
   - Check the alpha mask at 100%+ zoom on both light and dark backing layers and run **straight-alpha edge decontamination** so no neutral studio halo clings to metallic edges.
   - Clear **trapped interior sweep pockets** that still show gray studio backdrop—under the feet/drip tray, behind the portafilter handle loop, between steam wand and housing, and under cup-warmer rails.

2. **Three-tier grounded shadow stack (below the machine, `Multiply`)**
   - Sample shadow hue/temperature from existing shadows in the travertine backdrop—**never use pure neutral black** (in warm daylight, shadows typically lean slightly cool with faint warm stone bounce right at the base).
   - **Layer A — Ambient-occlusion contact crease:** tight `1`–`3px` feather, high opacity, painted directly where the feet/base physically meet the stone so the machine never floats.
   - **Layer B — Core under-shadow:** tighter soft shadow beneath overhanging edges (drip tray lip, base recess), `10`–`25px` blur, medium opacity.
   - **Layer C — Directional cast shadow:** project **toward camera-left** (away from the camera-right morning light), using a gradient mask plus progressively increasing blur so it softens and fades with distance.
   - **Preserve stone pores:** apply **`Blend If`** (underlying-layer highlight protection) to the shadow layers so travertine texture and veins stay subtly visible inside the shadow instead of turning into flat opaque mud.

3. **Countertop reflection *(only if the travertine is sealed/honed-with-sheen; skip if dead matte)***
   - Place a vertically flipped, softly blurred copy of the machine's lower edge immediately under the base, faded sharply with a short gradient mask at very low opacity.

4. **Directional relighting, tonal range, and color matching (clipped to machine)**
   - **Black/white point:** match the machine's deepest shadows and bright speculars to the sunlit backdrop's dynamic range—lift crushed studio blacks slightly if the sunlit scene has warm bounce or haze.
   - **Directional modeling:** use masked `Curves` or a non-destructive `50% gray` `Soft Light` Dodge/Burn layer to **warm the camera-right sunlit planes**, add faint **warm travertine bounce** on lower undersides/bevels, and **cool/deepen the camera-left shadow side**. Avoid a heavy global yellow wash that turns neutral stainless steel muddy.
   - **QA check layers (hide before export):** temporarily place a **B&W luminance check** (Color fill/desaturate) and a **high-saturation check** at the top of the stack to verify the machine's value floor and chroma sit inside the scene's range.

5. **Anisotropic brushed-steel reflections (clipped to machine)**
   - Tone down flat, rectangular studio softbox reflections that betray the sweep shoot.
   - Map a softly blurred copy of the sunlit kitchen backdrop onto the steel panels (`Soft Light`, `Overlay`, or `Screen` at `10%`–`25%` opacity).
   - **Stretch the blur along the brush-grain direction** (Motion Blur aligned to the metal grain, not isotropic Gaussian blur) on brushed steel; keep isotropic blur only on polished mirror-chrome accents (e.g., group head, steam wand).

6. **Edge softness and camera-right light wrap**
   - Soften cutout mask edges slightly to match the backdrop's depth of field—especially along rear corners that sit further back in the softer falloff zone.
   - Clip a blurred copy of the bright camera-right backdrop tightly to the **camera-right silhouette rim** (`Screen` or `Lighten`, `8%`–`20%` opacity). Keep the camera-left shadow edge free of glow so it doesn't turn hazy.
   - Add delicate warm highlight bloom only where direct morning sun grazes sharp steel bevels.

7. **Optical acuity match and unified top-of-stack finish**
   - **Micro-blur / lens match:** apply a barely perceptible `0.3`–`0.8px` Gaussian or Lens Blur (and subtle chromatic-edge match if the backdrop shows slight fringing) to the crisp studio cutout so both elements share one lens character.
   - **Unifying color grade:** add one light global adjustment layer spanning **both** machine and backdrop to tie highlight rolloff and shadow tint together.
   - **Single unified grain layer:** add **one** non-destructive `50% gray` fill layer at the very top (`Overlay` or `Soft Light`), filled with monochrome or very low-chroma noise matched in scale and softness to the AI backdrop's organic grain.

---

### Bottom-to-top layered file stack

Build the working master in this exact order (toggle QA layers off before saving/exporting):

| Order (bottom → top) | Layer | Blend Mode | Clipping / Mask / Starting Settings |
|---|---|---|---|
| 1 | AI sunlit travertine backdrop | `Normal` | Unclipped, full working resolution |
| 2 | Base reflection *(if counter has sheen)* | `Normal` / `Soft Light` | Vertically flipped lower edge, soft blur, short fade mask, very low opacity |
| 3 | Cast shadow (Layer C) | `Multiply` | Tinted to backdrop shadow hue, projects **left**, progressive blur + gradient fade, `Blend If` preserves pores |
| 4 | Core under-shadow (Layer B) | `Multiply` | Same tinted hue, `10`–`25px` blur, medium opacity, `Blend If` preserves pores |
| 5 | Contact crease AO (Layer A) | `Multiply` | Same tinted hue, `1`–`3px` feather, high opacity at feet/base contact |
| 6 | Brushed-steel espresso machine (decontaminated cutout) | `Normal` | Perspective-matched, interior sweep holes cleared, `0.3`–`0.8px` micro-blur (+ DOF-matched edge feather) |
| 7 | Tonal match (`Curves` / `Levels`) | `Normal` | Clipped to layer 6; lifts studio blacks to scene floor |
| 8 | Directional relighting & bounce (Dodge/Burn) | `Soft Light` | Clipped to layer 6 (`50% gray` base); warm right/underside, cool/deepen left |
| 9 | Environmental reflections (blurred backdrop copy) | `Soft Light` / `Overlay` / `Screen` | Clipped to layer 6; `10%`–`25%`, directional blur aligned to steel brush grain |
| 10 | Directional light wrap (blurred bright backdrop copy) | `Screen` / `Lighten` | Clipped to layer 6; masked strictly to **camera-right** rim, `8%`–`20%` |
| 11 | Subtle specular bloom *(grazing sunlit bevels only)* | `Screen` / `Linear Dodge` | Clipped/masked to sunlit metal edges, low opacity |
| 12 | Unifying global color grade | `Normal` | **Unclipped** (spans machine + backdrop); light rolloff & shadow tie |
| 13 | Single unified grain (`50% gray` fill + noise) | `Overlay` / `Soft Light` | **Unclipped**; scale/softness matched to backdrop grain |
| 14 | *Temp QA:* B&W luminance + high-sat check layers | `Color` / adjustment | **Unclipped**; verify value/chroma at 100% zoom, then hide/delete |

**Before export:** inspect at 100% zoom with QA layers off, archive this full-resolution **lossless 16-bit layered master**, and derive all web/print exports one-way from that master (with proper color-profile conversion and metadata handling).
