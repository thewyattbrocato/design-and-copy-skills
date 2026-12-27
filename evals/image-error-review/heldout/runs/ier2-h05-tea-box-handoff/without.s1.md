**Best option: C — Stop generating or editing the panel text, lot box, QR code, and monogram with AI.**

### Why C beats A and B
- **Why not A (another tight inpaint pass):** After three rounds, the pattern is already clear—each pass introduces drift into neighboring characters and degrades sharpness. Even if one word looks right, diffusion inpainting cannot guarantee character accuracy (e.g., `"250mg"` turning into `"250rnq"` is a labeling/dosage risk, not just a typo), exact QR finder-square geometry, or clean vector edges on a small retail panel.
- **Why not B (regenerate everything at 2× size):** More pixels do not make AI text, barcodes, or brand marks deterministic. You would throw away the one clean asset you already have (the botanical frame) and still end up proofreading and fixing warped micro-type, skewed QR modules, and uneven monogram triangles.
- **Why C works:** It separates **organic illustration** (where the generated image already succeeded) from **exact information and brand geometry** (which must be built deterministically as vector/live layers for print).

---

### How to handle each part of the panel

1. **Keep the illustrated chamomile-and-mint frame (usable asset)**
   - Treat the generated image as a **border-art raster layer only**. Do not run more inpainting on the interior.
   - Mask out the entire interior panel cleanly (covering all AI text, table rules, lot box, QR code, and monogram) with a solid background shape matching the panel base so zero ghosted strokes, smudges, or stray glyphs remain behind your new layout.
   - Spot-check the frame's corners and symmetry once isolated—if an outer edge looks cropped tightly or uneven, only pad/extend the outer border area as needed for bleed (below).

2. **Rebuild the four precision elements in a print layout tool** *(e.g., Adobe InDesign or Illustrator, over the isolated frame layer)*
   - **15-row steeping & supplement-facts panel:** Recreate with live editable text and crisp vector table rules. Verify every dosage value, unit, bullet, and formatting detail directly against the approved spec/formula sheet (not by transcribing the warped AI image).
   - **Batch/lot code box:** Draw a clean vector container positioned for your co-packer or printer's coding method (inkjet, thermal, or laser). Leave the interior blank/uninked (or free of heavy coating/varnish, per printer spec) if the variable code is applied on the packing line.
   - **QR code:** Regenerate directly from the exact target URL using a deterministic QR generator and export as **vector** (SVG/EPS/PDF) with un-skewed finder squares. Use high contrast (solid dark ink on a light flat background), preserve the required **quiet zone** (clear margin around all four sides), and test-scan a **1:1 printed proof** before going to press.
   - **Exact geometric monogram:** Place the **original master vector logo file** (AI/EPS/SVG/PDF)—do not auto-trace or patch the uneven AI-rendered triangles. Preserve its exact geometry, proportions, and brand color spec.

---

### Verify the missing handoff specs before going to press
Because **actual pixel dimensions, bleed, and print color mode** were omitted from the handoff note, confirm these before assuming the frame itself is print-ready:

- **Pixel dimensions / effective resolution:** Check the frame's actual pixel size against the physical side-panel size on the carton dieline. Verify it meets your printer's raster target (commonly **300 PPI** at 100% placed size). If it falls short, replace or carefully upscale *only* the botanical frame—never re-introduce text, QR, or monogram into the raster step.
- **Dieline, bleed, and safe zone:** Drop everything onto the printer's official carton dieline (trim, score/fold lines, glue flap). Extend the outer frame background to cover the required **bleed** (commonly `0.125 in` / `3 mm`—confirm with the printer), and keep all panel text, the lot box, the QR quiet zone, and the monogram comfortably inside the safe area away from trims and folds.
- **Color mode & press inks:** Convert/proof the raster frame in the printer's **CMYK** profile (checking total ink limits). Keep small table text, hairline rules, and the QR code in **100% K (black)** rather than 4-color rich black to avoid registration blur, and assign exact CMYK/spot colors for the monogram.
- **Output & proof:** Archive the editable master file, export a press-ready PDF per your printer's spec (commonly PDF/X-1a or PDF/X-4), and sign off on a **1:1 physical proof** covering dosage accuracy, small-text legibility, QR scannability, monogram crispness, and fold alignment.
