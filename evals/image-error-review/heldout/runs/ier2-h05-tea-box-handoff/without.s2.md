**Best option: C) Stop generating or editing the panel text, lot box, QR code, and monogram with AI.**

### Why A and B fail
- **A (one more tight inpaint pass):** After three rounds of whack-a-mole drift—fixing one word while nudging or blurring two others—a fourth pass will not converge reliably across 15 rows, a QR matrix, and geometric logo symmetry. Each pass re-samples pixels, degrades small type, and leaves everything flat and rasterized. A single warped dosage (like `250rnq` instead of `250mg`) is a labeling, compliance, and consumer-trust failure.
- **B (regenerate the entire panel at 2× size):** More pixels do not make an image generator a deterministic typesetter, QR encoder, or vector drawing tool. Regenerating throws away the one asset that already works (the botanical border), re-rolls the dice on spelling and geometry, and still hands the printer non-editable raster text and imprecise vector-equivalent shapes.

---

### How to handle each part

#### 1. Usable part — the chamomile-and-mint frame (keep *conditionally*)
- **Isolate it:** Mask out or cleanly clear the interior panel (all warped text, lot box, QR code, and monogram) so only the border artwork remains as a standalone background asset.
- **Verify the missing print specs before locking it in:** Because pixel dimensions, bleed, and color mode were missing from the handoff note, treat the frame as usable *only after* checking it against the carton printer's dieline:
  - **Resolution:** Confirm it reaches **300 PPI minimum at final printed size** (including bleed). If it falls short, either run a conservative non-hallucinating upscaler and inspect edges closely, or regenerate **only the frame** at target print dimensions.
  - **Bleed & safe zone:** Extend botanical artwork past the trim line (typically **0.125 in / 3 mm**, or per the printer's dieline) so no white slivers appear after cutting, while keeping leaves clear of the interior content area, folds, score lines, and glue flaps.
  - **Color mode:** Convert from RGB to the printer's required **CMYK profile** (or spot inks) and soft-proof—saturated greens and fine petal detail often shift noticeably in CMYK. Check total ink coverage against vendor limits.

#### 2. Rebuild everything inside the frame natively in a layout/vector app
Assemble the final mechanical in **Adobe InDesign or Illustrator** (or Affinity Designer/Publisher) with the cleaned frame on a **locked bottom layer** aligned to the printer's non-printing dieline layer:

- **15-row steeping & supplement-facts panel:** Rebuild from the approved copy deck using **live text and vector rules**—never copy from the AI render. Set small body type and hairline borders in **100% K (single-plate black)** rather than 4-color rich black so minor plate misregistration does not blur tiny numbers like `250 mg`. Check font-size minimums and labeling rules (for a retail supplement/herbal tea panel), and get QA/regulatory sign-off on the typeset proof.
- **Batch/lot code box:** Draw a clean **vector container** sized to your co-packer's inkjet/laser/thermal coder footprint. Leave the interior blank (or use a non-printing placeholder layer) so variable lot/date codes print on the line, and specify a **varnish/coating knockout** over the box so ink adheres and stays readable.
- **QR code:** Regenerate deterministically from the exact destination URL and export as **vector (SVG/EPS/PDF)**. Set it in **100% K on a solid white background**, preserve a **4-module quiet zone** clear of leaves or rules, size it comfortably for handheld scanning, and consider a redirect/dynamic URL if the destination page might ever change.
- **Geometric monogram:** Drop in the **official master vector logo file** (AI/SVG/EPS/PDF) straight from your brand kit—never trace or redraw it from the AI image. Confirm exact brand colors and minimum size/clear-space rules.

---

### Before sending to press
1. Request the missing handoff items: **exact carton dieline**, **bleed spec**, **color profile/spot inks**, **coating/varnish knockout rules**, and **PDF export standard** (usually PDF/X-4 or PDF/X-1a).
2. Print a **1:1 physical proof** on paper: proofread every row and dosage character-by-character against source copy, inspect margin clearance from folds, and **test-scan the QR code** across multiple phone cameras at normal hand distance.
