### Job 1: 12 seasonal placements (alpine banner, dark-mode spec card, print flyer, responsive hero)
**Choice:** **Extract a transparent RGBA cutout layer** (ideally paired with an optional, separate shadow pass).

**Decisive reasons:**
- **Arbitrary background compositing:** A single bike needs to sit cleanly over busy photography (alpine trail banner), very dark UI surfaces (dark-mode spec card), and a print layout. An in-place edit keeps the light-gray sweep baked into the pixels, forcing separate re-edits for every background.
- **Independent scaling and positioning:** Responsive hero layouts require engineers to scale, crop, reposition, and layer the bike freely across breakpoints. That only works with a tightly bounded transparent asset decoupled from its original backdrop.
- **One master asset across 12 outputs:** Producing one clean RGBA master prevents repeating masking and placement work a dozen times and keeps bike appearance consistent across campaigns (with color-managed export derivatives for web vs. print—e.g., WebP/PNG for web, TIFF/PSD/PDF placement for CMYK print).
- **Control over halos and shadows:** A studio light-gray sweep will leave visible bright fringes on dark-mode cards and trail photos if not properly matted. Extracting a proper alpha channel lets you decontaminate/defringe fine edges (spokes, cables, derailleur, frame triangles) and drop the fixed studio shadow so each placement can get a context-matched shadow (e.g., CSS drop/contact shadow, alpine ground shadow, or none).

---

### Job 2: Scuffed rear tire sidewall & stray kickstand shadow on the main PDP photo
**Choice:** **Run a static in-place masked edit** (non-destructive local mask on the original studio image).

**Decisive reasons:**
- **Zero unnecessary cutout risk on delicate geometry:** Gravel bikes have thin spokes, brake cables, rotors, and narrow gaps through the frame. Extracting a full alpha cutout just to fix two localized flaws risks softened edges, missing spoke segments, or matting halos across the entire bike.
- **Preserves real studio lighting and sweep continuity:** Keeping the original canvas preserves the seamless light-gray gradient, natural floor bounce onto the matte-olive paint, authentic tire-to-floor contact shadows, ambient occlusion, and sensor grain—all of which are easy to make look pasted-on if rebuilt from a cutout.
- **Contained blast radius:** Masking strictly the scuffed sidewall and the stray kickstand shadow leaves the rest of the bicycle and sweep pixel-faithful, keeping exact color and texture accuracy for the flagship product photo.
- **Right match for a single fixed destination:** Because the background is never swapped and engineers are not floating the bike independently over varying layouts, paying the extra cost of full-perimeter extraction, edge decontamination, and shadow reconstruction adds no value here. (Removing a stray shadow also relies on neighboring floor pixels and gradients to blend seamlessly while keeping the legitimate contact shadows.)

---

### Practical sequencing tip
Do the **tire sidewall cleanup before extracting the Job 1 cutout** (or keep it on a shared non-destructive master layer). That way you fix the scuff once and both the PDP photo and all 12 seasonal placements inherit the clean tire, while the stray kickstand shadow is stripped out only on the PDP plate (and naturally excluded from the Job 1 cutout).
