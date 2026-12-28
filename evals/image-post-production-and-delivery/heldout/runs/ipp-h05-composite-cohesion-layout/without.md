Here is a step-by-step finishing checklist ordered the way a retoucher actually works (from geometry to final camera cohesion), tailored to putting **crisp neutral-sweep brushed steel** onto a **softer, warm camera-right sunlit AI travertine backdrop**.

### 1. Geometry, Scale & Contact
- **Perspective & horizon:** Match the machine’s base plane and top deck to the counter’s vanishing lines (subtle Free Transform / Perspective warp if the studio camera height differs from the AI scene).
- **Scale & placement:** Verify realistic height against surrounding cues (counter depth, backsplash, faucet/outlets) and confirm all feet sit squarely on one plane—avoid landing awkwardly across grout lines or beveled edges.

### 2. Cutout Edge Cleanup
- **Kill sweep fringing:** Remove bright/neutral-sweep edge halos (1–2 px inward mask shift, `Defringe` / `Remove White Matte`, or clipped edge-color paint-in along the perimeter).
- **Edge acuity:** Keep hard chassis edges cleanly anti-aliased with a hairline feather (0.3–1 px) so they match the backdrop’s lens softness instead of looking razor-cut.

### 3. Shadow Stack (Below Subject)
Build three separate shadow layers rather than one blurry drop shadow, sampling the **shadow hue** from the backdrop’s darkest crevice (never pure `#000`):
1. **Contact shadow (AO):** Tight, dark, `Multiply` right under feet, rubber pads, and drip-tray base (2–6 px blur) to physically lock the machine to the stone.
2. **Directional cast shadow:** Projected **camera-left** (away from camera-right sun), matching the angle, length, and color of existing shadows in the backdrop. Use a graduated blur—sharpest near the feet, progressively softer moving left (`Multiply`; slightly cooler/softer in the far penumbra).
3. **Ambient grounding shadow:** Wide, low-opacity soft pool (`Multiply`, 10–20%) tucked under/behind the machine to anchor its visual mass.

### 4. Subtle Travertine Reflection (Below Subject)
- Duplicate and vertically flip the lower front of the machine onto the counter plane, perspective-skewed to the surface, with a fast vertical fade mask.
- Match the stone’s finish:
  - **Honed/matte travertine:** Heavily blurred, very faint tint/reflection (5–12% opacity, `Normal` or `Soft Light`).
  - **Polished travertine:** Slightly crisper blurred mirror fade (15–25%).
- Use `Blend If` (underlying layer) or light texture masking so stone pores and veining break up the reflection.

### 5. Steel Reflections & Bounce Color (Biggest Tell on Metal)
Neutral studio-sweep reflections give the composite away immediately—brushed steel reflects *the room*:
- **Warm travertine bounce:** Clipped `Soft Light` or `Color` layer painting soft warm beige/amber bounce upward onto the lower chassis, underside of the grouphead, and drip-tray bevels.
- **Room/window reflection cue:** Place a heavily blurred, stretched copy of the bright camera-right backdrop area onto the steel (`Screen` / `Soft Light`, low opacity), **stretched along the brushed-grain direction** (anisotropic, not mirror-sharp).
- **Negative fill:** Gently deepen camera-left vertical panels so the steel doesn’t read flatly lit from both sides.

### 6. Light Direction, Contrast & White Balance
- **Black/white point match:** Clipped `Curves` or `Levels` layer matching the machine’s deepest shadow floor and highlight ceiling to the AI plate (lift crushed studio blacks if the morning shadows sit slightly open).
- **Directional relighting:** Dodge/warm the camera-right face and bevels toward the morning sun; burn/slightly cool the camera-left shadow side to match ambient interior fill.
- **Selective warmth (don’t turn steel brass):** Shift **highlights** warm to match the sunlight color, while leaving shaded steel relatively neutral-cool so it reads as real stainless/brushed steel reflecting warm light—not tinted orange overall.

### 7. Light Wrap & Sunlit Rim
- **Restrained light wrap:** Clipped `Screen` / `Linear Dodge` layer (5–15% opacity) painting the bright sunlit backdrop color only where bright background sits behind the **camera-right and top** edges (2–8 px blur) so morning light kisses the silhouette.
- **Specular edge glints:** Add small, directional chamfer highlights on the camera-right steel edges, plus a subtle wide soft glow/halation if the AI plate has visible sunlit bloom.

### 8. Lens Falloff & Micro-Sharpness
- **Match softness down (don’t sharpen the AI plate):** Compare at 100–200% zoom against a stone/prop edge at the **same depth plane**. Apply a tiny `Lens Blur` / `Gaussian Blur` (0.3–1.0 px as needed) to knock off studio-lens razor crispness.
- **Depth falloff:** If the back corner of the machine recedes into softer focus, paint slightly stronger blur onto the rear/far plane while keeping the front grouphead sharper.
- **Edge aberration:** Add faint chromatic aberration only if high-contrast edges in the backdrop exhibit it.

### 9. Organic Grain Match
- Add a clipped `50% Gray` layer (`Overlay` or `Soft Light`, monochrome + whisper of color noise if visible in the plate) with `Gaussian/Film Grain` matched in **size and softness** to the AI backdrop.
- Use `Blend If` so grain sits primarily in midtones and shadows (fainter in bright specular highlights).

### 10. Global Unifying Pass & Export QA
- Put one very gentle shared grade above everything (tiny unifying `Curves`/LUT, matched vignette if the plate has one, and a faint full-canvas micro-grain pass) so subject and backdrop share one "sensor."
- **Quick QA checks before export:**
  - **Grayscale (`Luminosity`) check:** Confirm value range, shadow density, and camera-right-to-left falloff match with color turned off.
  - **Saturation check:** Ensure steel midtones aren’t dead-gray or over-warmed relative to the stone.
  - **Flip canvas horizontally:** Spot crooked perspective, wrong shadow angles, or floating feet instantly.
  - **25% + 100–200% zoom:** 25% checks scale, light direction, and silhouette; 100–200% checks halos, contact gap, reflection grain alignment, and noise mismatch.
  - **Export:** Keep a layered Smart Object master (PSD/TIFF); flatten final export in target profile (typically embedded `sRGB` for web/digital).

---

**Layer Stack Summary (Bottom → Top)**
1. AI travertine backdrop
2. Contact shadow + directional cast shadow + ambient shadow (`Multiply`)
3. Stone reflection (flipped/blurred/masked to pores)
4. Brushed-steel machine cutout (Smart Object, cleaned mask + matched lens blur)
5. Clipped adjustments: travertine bounce & directional window reflection → `Curves`/white balance/relighting → light wrap & rim glints → matched grain layer
6. Unclipped global grade + faint unifying grain → hidden QA check layers (`Luminosity`, `Saturation`)
