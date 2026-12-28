**Decision:** **C — Hand off to a non-AI tool.** Stop generating or editing the 15-row panel text, bullet copy, batch/lot code box, QR code, and geometric monogram with AI. Retail print packaging is irreversible and held at arm's length, so exact copy, regulated numeric figures, scannable codes, and vector brand marks require deterministic layout/vector tools—not further generative passes.

### Why not A or B
- **Not A (one more tight inpaint pass):** You are already at three rounds (past the practical 2–3 pass cap) and seeing active edit drift—each round fixes one word while nudging or blurring two others. Another pass keeps degrading neighbors and cannot guarantee exact glyphs, scan reliability, or geometric precision.
- **Not B (regenerate from scratch at 2×):** Doubling pixel size does not solve deterministic fidelity in an image generator; dosage digits, table alignment, QR finder geometry, and exact monogram triangles will still risk subtle errors, while discarding a border frame that already works.

### Findings (worst first)
1. **[Blocker] Missing print-delivery specs** *(Axis: File / delivery gate | Region: Whole file)*
   - **Seen:** Actual pixel dimensions, bleed, and print color mode were not included in the handoff note.
   - **Why it matters:** Print packaging cannot be cleared or safely salvaged until resolution at physical carton size, trim/bleed coverage, and color mode match the printer's dieline.
   - **Next step:** Verify the raw file's pixel dimensions, aspect ratio, bleed, safe margins, and color mode against the dieline before placing the frame into press layout.

2. **[Blocker] Warped dosage numbers and misspelled bullet** *(Axis: Text and graphic fidelity | Region: 15-row steeping & supplement-facts panel)*
   - **Seen:** Two dosage numbers are warped (e.g., `"250mg"` reads `"250rnq"`), and one bullet line is misspelled.
   - **Why it matters:** Fatal accuracy and regulatory/trust defects on close-range retail packaging.
   - **Next step:** Rebuild the entire 15-row table, bullets, and batch/lot code box as live editable text, crisp rules, and printer-ready variable/blank lot space in page-layout or vector software (e.g., InDesign or Illustrator). Re-proof every line and unit against approved source copy, not just the flagged spots.

3. **[Blocker] Skewed QR code finder squares** *(Axis: Text and graphic fidelity | Region: QR code)*
   - **Seen:** Finder squares are slightly skewed.
   - **Why it matters:** Distorted finder patterns break or degrade scanning, failing a functional packaging requirement.
   - **Next step:** Generate a fresh deterministic vector QR code linking to the exact site URL and test-scan it at actual printed size on a proof.

4. **[Blocker] Uneven monogram triangles** *(Axis: Text and graphic fidelity | Region: Geometric monogram)*
   - **Seen:** Monogram triangles are uneven.
   - **Why it matters:** Brand-mark distortion is unacceptable on final retail packaging.
   - **Next step:** Place the official master vector monogram file rather than any rasterized AI approximation.

5. **[Blocker] Multi-round inpaint drift** *(Axis: Edit preservation, seams, and transparency | Region: Panel interior and adjacent text)*
   - **Seen:** Three rounds of inpainting each cleaned one word while nudging or blurring two others.
   - **Inferred:** Chained local generative passes are resampling and destabilizing neighboring glyphs and edges.
   - **Next step:** Halt inpainting immediately and do not treat the 3-pass file as the master if an earlier, untouched pre-inpaint version exists.

### Keep and protect
- **Illustrated chamomile-and-mint frame:** Keep the balanced botanical border illustration, its clean edge rhythm, and overall framing—do not regenerate or paint over it during cleanup.

### How to handle the usable parts
1. **Pick the cleanest master and verify print specs:** Start from the untouched original image (before the three inpaint rounds) if available, and confirm its pixel dimensions, bleed allowance, safe margins, and color mode against the carton dieline before reusing the frame. If it falls short on print resolution or bleed, fix or re-export the frame layer alone—not the text or marks.
2. **Isolate the border cleanly:** In an image editor, mask or clear out the entire AI-rendered interior (table, bullets, lot box, QR code, monogram) so no warped glyph fragments or soft inpaint halos remain behind the new layout. Leave a clean seam margin where the interior background meets the botanical border.
3. **Assemble and proof deterministically:** Place the cleared botanical frame as the background raster layer in page-layout software, convert/soft-proof for the printer's color space, and layer real typeset copy (15-row panel + bullets + lot box), a freshly generated vector QR code, and the official master vector monogram on top. Inspect a 100% press proof—checking every dosage number/unit, border seam, trim/bleed margin, and a live phone scan of the QR code—before release.

**Assumptions:** Final output is an irreversible, close-viewing retail carton side panel with strict print and regulated-label accuracy requirements.
**Not checked:** This decision rests on the supplied handoff and inspection notes; the image file itself (including untouched border pixels, actual dimensions, bleed, color mode, and the remaining panel rows) was not directly viewed.
