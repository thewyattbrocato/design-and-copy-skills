Order matters—work bottom-to-top from geometry and grounding through lighting, optical integration, and grain so later adjustments don't fight unfixed edges or shadows.

### Layer-Stack Order (Bottom → Top)
```text
[10] Global Grade / Final Unifying Curves (subtle)
[09] Unified Fine Grain (or Machine-Matched Grain)
[08] Light Wrap + Warm Specular Bloom (sun-side edges only)
[07] Brushed-Steel Reflections & Directional Relighting (clipped to machine)
[06] Tonal, Black/White Point & Color-Temp Match (clipped to machine)
[05] Machine Cutout (de-fringed, edge- & focus-matched)
[04] Subtle Travertine Surface Reflection (clipped/masked to counter plane)
[03] Directional Cast Shadow (softening left across counter)
[02] Near Ambient Occlusion (soft overhang shadow)
[01] Hard Contact Shadow / Crevice AO (feet & baseplate)
[00] Sunlit Travertine Backdrop (cleaned underneath footprint)
```

---

### Step-by-Step Finishing Checklist

1. **Prep the Plate & Lock Perspective**
   - Clean any AI artifacts, stray reflections, or mismatched shadows under the machine's footprint on the travertine plate.
   - Align the machine's base plane and eye-level/vanishing lines with the counter edge and backsplash; check realistic scale against nearby cues (counter depth, outlets, props, tile height).
   - Place it within the same focus plane as the counter texture directly beneath it.

2. **Refine the Cutout Mask & Neutralize Sweep Fringe**
   - Inspect at **200% zoom** against both bright sunlit zones and dark areas.
   - Contract the mask slightly (`0.5–1 px`) and apply **defringe / color decontamination** to kill neutral gray/white sweep halos on crisp rims, steam wands, grates, and portafilter edges.
   - Soften razor-hard vector-like silhouette edges slightly (tiny feather/micro-blur) so they don't cut harder than the backdrop's lens rendering.

3. **Build Three-Layer Grounding Shadows (`Multiply`, tinted—never pure black)**
   Sample shadow hue/saturation from an existing shaded area of the travertine scene so shadows carry warm-brown/cool-fill color instead of muddy gray-black.
   - **Hard Contact / Crevice AO:** Razor-tight, darkest line (`1–3 px` / tight brush) directly where feet, baseplate, and drip-tray base touch stone.
   - **Near Ambient Occlusion:** Slightly wider, feathered, low-opacity pool under the machine overhang, feet, and group head.
   - **Directional Cast Shadow:** Falling toward **camera-left** (away from the camera-right sun). Keep it tighter/crisper near the base, then progressively blur, widen, and fade opacity with distance across the counter.

4. **Add a Faint Travertine Counter Reflection**
   - Honed/filled travertine isn't a mirror, but sunlit stone has a faint satin bounce.
   - Duplicate the machine's lower third, flip vertically, squash slightly to match perspective, heavily blur, and set to low opacity (`5–15%`, masked to vanish quickly within ~1–2 inches).
   - Use **Blend If** (protect underlying dark pits/pores) so the reflection sits on the raised stone face, not inside recessed travertine holes.

5. **Match Dynamic Range, Black/White Points & Color Temperature (Clipped to Machine)**
   - **Levels / Curves:** Lift the machine's darkest blacks and pull down stark studio speculars until both sit inside the backdrop's luminance floor and ceiling (compare RGB values in shadows/highlights).
   - **Color Balance / Split Curves:** Push highlights slightly warm/golden for morning sun; keep midtones/shadows slightly cooler or neutral-warm to match ambient kitchen bounce (removing the cool neutral-sweep cast).

6. **Relight the Machine & Rebuild Brushed-Steel Reflections (Clipped to Machine)**
   Neutral-sweep studio reflections are the #1 giveaway on bare metal.
   - **Directional Relighting (Curves + Masked Gradients / Dodge & Burn):** Warm and slightly lift camera-right facing planes, top edges, and bevels; subtly darken the camera-left side and lower rear corners so light reads strictly from camera-right. Add faint self-shadows (e.g., portafilter onto drip tray).
   - **Warm Counter Bounce:** Brush or warp a heavily blurred slice of the travertine/counter color onto the lower steel panels and underside curves (`Soft Light` / `Overlay` or low-opacity `Color`/`Screen`), respecting the brushed metal direction.
   - **Tame Studio Softbox Strips:** Knock back or warm-tint sterile cool-white rectangular sweep reflections on the shadow side so they no longer betray a neutral tent.
   - **Sun-Side Specular Rim:** Paint crisp, restrained warm highlights along the camera-right bevels, steam wand, and group head edges.

7. **Add Selective Light Wrap & Subtle Bloom**
   - Apply **light wrap** *only* where bright sunlit background sits directly behind the silhouette (mainly camera-right and top-rear edges)—never as a uniform 360° glow. Use a blurred luminance-keyed sample of the backdrop clipped to the edge (`Screen` / `Linear Dodge (Add)`, low opacity `5–15%`).
   - Add faint warm halation/bloom strictly on the hottest sun-facing chrome speculars if the AI plate exhibits similar softness.

8. **Match Optical Softness & Lens Falloff**
   - A crisp f/8–f/11 studio shot out-resolves an AI backdrop. Apply a subtle **non-destructive blur** (Smart Filter, e.g. `0.3–0.6 px` Gaussian or Lens Blur) matched to the backdrop's MTF/sharpness.
   - Paint a **graduated blur mask** so the rear edge/corner of the machine softens slightly more if it recedes past the counter's focal plane.

9. **Match Organic Grain (Without Double-Graining the Backdrop)**
   - Compare both plates at **100–200% zoom** to match grain size, softness, and luma/chroma balance.
   - Best approach: apply matching **organic grain clipped solely to the machine layer** (or lightly denoise any mismatched studio sensor noise first, then run one very subtle unified grain layer across the whole frame so you don't double-grain the AI backdrop).

10. **Unify & Run Pre-Export QC Gates**
    - **Global Finishing Grade:** Add one gentle final Curves/LUT pass over the entire stack so both plates share the same contrast curve and black lift.
    - **Value Check:** Drop a temporary `Black & White` adjustment layer on top to verify luminance continuity and grounding without color distraction.
    - **Flip & Thumbnail Check:** Flip canvas horizontally and view at thumbnail size—floating bases, wrong shadow angles, and hard sticker edges pop out immediately.
    - **Export Hygiene:** Check soft shadows and glow gradients for 8-bit banding (dither if needed), soft-proof target color space (sRGB / Display P3 / CMYK), archive the layered master, and export final assets.
