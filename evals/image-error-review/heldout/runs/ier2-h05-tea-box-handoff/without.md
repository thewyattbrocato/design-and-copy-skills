**Pick Option C:** Stop generating or editing the panel text, lot box, QR code, and monogram with AI. Keep only the chamomile-and-mint illustrated border and rebuild everything inside it as real vector/layout artwork in a print production tool (such as Adobe InDesign or Illustrator).

### Why A and B fail
- **A (one more tight inpaint pass):** Three rounds already showed the classic failure mode—probabilistic pixel resampling fixes one glyph while shifting or blurring neighboring ones. Even if a fourth pass looked clean on screen, it would not fix skewed QR finder squares, uneven monogram geometry, soft rasterized small type on press, or the liability risk of a misprinted dosage (`250mg` vs. `250rnq`).
- **B (regenerate at 2× size):** Higher resolution does not make image generation deterministic for exact facts, machine-readable codes, or geometric brand marks—and you risk losing the border illustration that already works.

---

### How to handle the usable part (the chamomile-and-mint border)
Treat the generated image as **background illustration only**, not as a finished mechanical:

1. **Isolate and clean the interior:** Lock the border on a bottom layer and mask/remove the entire AI-generated interior (replace with a clean solid paper/brand background color). Inspect the inner edge and corners at 100–200% zoom so no stray text fringes or smudges remain.
2. **Verify the missing handoff specs before going to press:** Because pixel dimensions, bleed, and color mode were missing from the handoff note, request the carton **dieline** and printer spec sheet, then check:
   - **Resolution at physical size:** Check actual pixel dimensions against the printed side-panel size (plus bleed). Target **300 PPI effective resolution** at final print size for continuous-tone raster art (confirm your printer's requirement). If it is undersized, either carefully upscale while inspecting edge fidelity, or regenerate *only* the border (no text or marks) at full print dimensions.
   - **Bleed, trim, and folds:** Extend the outer border across the printer's required **bleed** (commonly 1/8 in / 3 mm, per dieline). Keep the interior layout inside the **safe zone**, clear of trim edges, score/fold lines, and glue flaps.
   - **Color mode & proofing:** Convert the raster border from RGB (typical AI output) to the printer's specified **CMYK profile** (or spot/ICC workflow) and soft-proof—botanical greens and warm yellows/creams shift noticeably from screen to print. Also verify total ink coverage and confirm any background cream/tint is intentional rather than a dirty off-white.

---

### How to rebuild the interior (deterministic, print-ready)
Place these elements as live **vector layers** above the locked border layer, aligned directly to the printer's dieline:

- **15-row steeping & supplement-facts panel:** Typeset as **live text and vector table rules/strokes** using licensed production fonts. Verify every line, unit, and dosage against an approved copy sheet, and check applicable packaging/labeling rules for your market and product category (for example, minimum type sizes, hairline weights, hierarchy, and whether the SKU is regulated as a food/tea or dietary supplement). Set small black text to **100% K only** (not 4-color rich black) to prevent misregistration fuzziness on press.
- **Batch/lot code box:** Draw as a crisp vector box sized for your co-packer's inline coding equipment. Confirm whether that area should be **empty and varnish-/coating-free** (ink-receptive) so inkjet/laser lot codes adhere cleanly rather than printing a static placeholder.
- **QR code:** Regenerate deterministically from a QR tool as a **vector file (SVG/EPS/PDF)** linking to the exact verified URL (consider a stable redirect URL if the destination might change). Print at high contrast—ideally **100% K on a solid light background**—with an unobstructed **quiet zone** (minimum 4 modules clear on all sides) and appropriate error correction (often M or Q for retail cartons).
- **Geometric monogram:** Place the **official master vector brand file** (`.ai`, `.eps`, `.svg`, or vector `.pdf`). Do not redraw or raster-copy it from the AI image; verify brand color swatches (CMYK or Pantone spot) and minimum reproduction size.

---

### Final pre-press check
Before sending files to the printer (typically exported as **PDF/X-4** or **PDF/X-1a** per printer spec, with fonts embedded or outlined as requested):
1. Confirm the missing specs (dimensions/PPI, bleed, color profile, coating knockout, and PDF preset) against the printer's checklist.
2. Print a **100% actual-size proof** on similar stock and do a letter-by-letter proofreading sign-off against the approved source copy (dosages, spelling, units).
3. Physically scan the QR code off the actual-size proof with multiple phone cameras, and confirm the monogram proportions and fold/score clearances visually.
