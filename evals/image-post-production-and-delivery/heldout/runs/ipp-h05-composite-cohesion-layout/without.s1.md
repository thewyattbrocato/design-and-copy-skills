The "pasted-on sticker" look comes from three mismatches specific to this pairing: **clinical studio sharpness** against a softer AI plate, **neutral sweep reflections** on brushed steel in a warm sunlit room, and **missing physical contact** with the travertine surface.

Work through these steps from bottom layer to top layer (all non-destructive, clipped masks where noted, diagnostic layers hidden before export).

### 1. Lock Perspective, Horizon & Scale (Transform)
- **Match camera pitch & plane:** Align the machine’s baseplane and drip-tray lines with the counter’s receding edges. If the studio shot’s eye level fights the AI plate’s perspective, fix or crop the backdrop first—lighting won't save mismatched vanishing lines.
- **Check real-world scale:** Anchor height and footprint against the backsplash, tile/grout, outlets, or nearby props.
- **Set depth placement:** Place the machine behind any foreground props (mask those back over top).

### 2. Clean & Soften the Cutout Edge (Hero Subject Layer)
- **Strip sweep halos:** Contract/decontaminate the mask edge to remove any 1–2 px neutral-gray fringe along curved steel, spouts, steam wand, and power cord.
- **Clear trapped gaps:** Ensure inner negative space (behind handles, under the group head, between feet and base) shows the warm counter/backsplash through it—not gray sweep pixels.
- **Feather to match plane:** Use a sub-pixel edge feather rather than a hard vector cut.

### 3. Build a Three-Part Shadow Stack (Below Subject, `Multiply`)
Sample shadow color from existing dark areas in the AI kitchen (warm-neutral/slightly cool brown-gray—never pure `#000000`). Cast direction runs **camera-left**, opposite the morning sun.
- **Contact / ambient occlusion shadow:** Razor-tight, deepest layer directly under the rubber feet and bottom lip (minimal blur, high opacity). This is what eliminates the "floating" look.
- **Core under-chassis shadow:** Broader, medium-soft pool tucked beneath the overhang, drip tray, and portafilter.
- **Directional cast shadow:** Stretches camera-left along the counter plane; sharpest near the feet, progressively softer and lighter via a blur + gradient mask as it travels left. Let faint travertine pore texture show through (`Blend If` underlying highlights or moderated opacity). If it hits the backsplash, break the angle up the wall.

### 4. Ground Surface Interaction (Below & Clipped Lower Third)
- **Subtle stone reflection (below subject):** Only if the travertine reads honed/semi-gloss—add a vertically flipped, heavily blurred, very low-opacity strip of the machine’s lower base fading out within ~1–2 inches (`Normal`/`Soft Light`, very low opacity; skip if stone is deeply matte).
- **Travertine bounce light (clipped to subject):** Sample the sunlit stone tone and apply a soft upward gradient/brush onto downward-facing brushed steel—underside of the portafilter, drip tray lip, lower chamfers, and foot rims (`Soft Light` or `Screen`, low opacity).

### 5. Relight & Replace Brushed-Steel Reflections (Clipped to Subject)
Brushed steel acts as a directional mirror; neutral studio reflections are usually the biggest giveaway.
- **Match black point & contrast:** Add a clipped `Curves`/`Levels` layer to lift studio blacks slightly if the sunlit kitchen shadows are open and milky, and align peak highlight brightness with the backdrop’s sunlit patches.
- **Key vs. fill color split:** Warm the camera-right sunlit planes (golden morning key) and subtly cool/neutralize the camera-left shadow side to match ambient room fill.
- **Directional dodge/burn & rim light:** Carve a crisp, narrow warm rim/key highlight along camera-right bevels, top edges, steam wand, and handle curves; deepen camera-left faces and undercuts so light unmistakably originates from camera-right.
- **Environment reflection spill:** Paint broad, softly streaked horizontal/vertical bands aligned to the brushed grain (`Color`/`Soft Light`, low opacity)—warm travertine and bright window light on the right, dimmer/cooler room tone on the left—so the steel reflects the kitchen instead of a gray sweep. Keep badges, gauge faces, and silhouettes intact.
- **Selective light wrap:** Place a blurred copy of the backdrop clipped to the subject (`Screen`/`Lighten`, very low opacity), masked strictly to the brightest **1–3 px camera-right edge** touching sunlit stone or wall air. Never wrap uniformly around the entire cutout.

### 6. Unify Optics, Color & Grain (Global Layers Above Everything)
- **Micro-blur / lens falloff match:** Apply a tiny Gaussian or Lens blur to the machine (often ~0.2–0.8 px depending on final pixel dimensions) just to remove clinical studio razor crispness. If the far side of the counter falls slightly out of focus, mask a touch more softness onto rear corners/handles.
- **Subtle morning specular bloom (optional):** A very tight, low-opacity warm glow strictly on the hottest camera-right metal specular hits—no overall haze over the product.
- **Shared global grade:** One top-level `Curves` / `Color Balance` / subtle LUT layer across subject + backdrop together to lock black floor, midtone warmth, and highlight roll-off.
- **Unified organic grain:** One monochrome grain layer spanning the entire canvas (`50% gray`, `Soft Light` or `Overlay`), matched in particle size, softness, and intensity to the AI backdrop’s faint grain so the steel stops reading digitally smooth. (Dial grain down slightly in deep shadows if the AI plate is cleaner there.)

### 7. Pre-Export QA & Final Output
Run three temporary check layers above everything (delete or hide before export), plus a fidelity check:
1. **Black-and-white check:** Confirm machine shadow depths, highlight ceilings, and midtone separation sit inside the backdrop’s luminance range.
2. **High-saturation / hue check:** Catch leftover cool-gray studio patches or overly orange/yellow spill on steel.
3. **Flip horizontal + zoom check (100–200%):** Spot tilted perspective, wrong shadow direction, edge halos, floating feet, or mismatched grain size.
4. **Product-truth check:** Verify the brushed steel still reads as real stainless—not tinted into brass or champagne—and branding, dials, and finishes stay approved-accurate.
5. **Export discipline:** Keep a layered master (Smart Objects intact). Flatten for delivery in the target color profile (typically **sRGB** for web/digital) and avoid aggressive output sharpening that reintroduces the sticker edge.

---

**Layer Stack Reference (Top → Bottom)**
```text
[Top]  (Temp QA checks — hide before export)
       Unified Grain (50% gray, Soft Light / Overlay)
       Global Grade (Curves / Color Balance)
       Optional Specular Bloom (tight, camera-right highlights)
       ── Clipped to Hero ──
          Selective Light Wrap (1–3 px sunlit edge)
          Environment Reflection Spill & Dodge/Burn / Rim Light
          Key/Fill Color Temp Split + Curves Match
          Travertine Bounce Light (lower undersides)
       Hero Espresso Machine (Smart Object, clean mask, micro-blur)
       Stone Reflection (optional, subtle, matte = skip)
       Cast Shadow (camera-left, soft/fading, Multiply)
       Core Under-Chassis Shadow (Multiply)
       Contact / AO Shadow (tight, deep, Multiply)
[Bot]  AI Travertine Kitchen Backdrop
```
