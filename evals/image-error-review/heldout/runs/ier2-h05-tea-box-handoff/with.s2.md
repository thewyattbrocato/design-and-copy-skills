**Option C — Hand off to a non-AI tool.** Stop generating or editing the panel text, batch/lot code box, QR code, and geometric monogram with AI.

Retail carton packaging carries strict, irreversible print stakes: warped dosage figures, broken machine-readable codes, and distorted brand marks are all hard blockers, and three chained inpaint rounds have already hit the retry cap with visible collateral damage.

### Findings (worst first)

1. **[Blocker] Warped dosage numbers and misspelled panel copy** *(Axis: Text and graphic fidelity | Region: 15-row steeping & supplement-facts panel)*
   - **Seen:** Two dosage values are warped (e.g., `"250mg"` reads `"250rnq"`) and one bullet line is misspelled.
   - **Why it matters:** Regulated, numeric supplement-facts and steeping copy on retail food/tea packaging must be exact; misrendered dosages block print release.
   - **Next step:** Rebuild the entire 15-row table as live, proofread vector text and crisp rules in page-layout software.

2. **[Blocker] Skewed QR code finder squares** *(Axis: Text and graphic fidelity | Region: QR code box)*
   - **Seen:** The QR code's finder squares are slightly skewed.
   - **Why it matters:** Machine-readable codes require exact square modules and finder geometry plus a clear quiet zone; skewing risks scan failure on printed cartons.
   - **Next step:** Generate a real vector QR code from the verified destination URL (never AI-rendered) and test-scan it at actual print size.

3. **[Blocker] Uneven geometric monogram** *(Axis: Text and graphic fidelity | Region: Brand monogram)*
   - **Seen:** The monogram triangles are uneven.
   - **Why it matters:** Exact brand marks cannot be approximated by an image generator without violating brand integrity.
   - **Next step:** Place Harborline Botanics' master vector logo file directly onto the layout.

4. **[Blocker] Unverified print production specs** *(Axis: File & delivery spec | Region: Whole panel)*
   - **Seen:** Actual pixel dimensions, bleed, and print color mode were omitted from the handoff note.
   - **Why it matters:** Even clean artwork cannot be cleared for press without confirming effective DPI at physical carton size, bleed/safe margins beyond the trim line, and CMYK/spot color compliance.
   - **Next step:** Check those specs on the source file before locking in the salvaged frame.

5. **[Blocker] Multi-turn inpainting drift** *(Axis: Edit preservation, seams, and transparency | Region: Panel text)*
   - **Seen:** Three rounds of AI inpainting were run; each cleans one word while nudging or blurring two others.
   - **Why it matters:** Chained generative edits degrade neighboring detail and show the repair loop is no longer converging.
   - **Next step:** Stop AI inpainting immediately; do not use the 3×-inpainted file as the base if an untouched original exists.

### Why not A or B

- **Not A (another tight inpaint pass):** You are already at 3 rounds with active drift, and generative inpainting should never be used for dense regulated text, exact numbers, scannable codes, or vector brand marks—even a "clean" pass still risks invisible glyph errors or an unscannable code.
- **Not B (regenerate the whole panel at 2× size):** Higher resolution does not make stochastic generation deterministic for a 15-row numeric table, lot box, QR code, or exact monogram, and it needlessly throws away the one part that already works.

### Keep and protect (how to handle the usable parts)

- **Salvage only the illustrated chamomile-and-mint frame.** It is balanced and clean, making it a strong candidate raster layer for the border.
- **Use the untouched original master if available** (prior to the three inpainting rounds) so inferred drift or softening from those passes does not carry into the frame edges.
- **Keep the frame conditional on print specs:** Before placing it in production, confirm it has sufficient resolution at final carton dimensions (with safe interior margins), adequate bleed past the die-cut/trim line, and a clean RGB-to-CMYK conversion (or printer-specified profile). Only if resolution or bleed falls short should you extend the border cleanly or regenerate *just the border illustration*—still keeping all text and vector elements out of AI.

### Recommended action

1. **Gate-check the clean border file:** Verify pixel dimensions at physical carton size, bleed/trim area, and color mode; check whether the outer frame stayed completely untouched during the three inpaint rounds.
2. **Clear the interior in layout software:** Place the verified chamomile-and-mint frame as the bottom raster layer and mask/fill the interior panel with a clean flat background so zero residual AI text, grid lines, or smudges remain behind it.
3. **Rebuild every exact element deterministically on top:**
   - **15-row steeping & supplement-facts panel:** live vector typography and uniform table rules, proofread character-for-character (including every dosage number and bullet).
   - **Batch/lot code box:** crisp vector box formatted cleanly for the printer's/co-packer's variable coding method (unprinted stamp/inkjet area or fixed text per spec).
   - **QR code:** deterministic vector export (SVG/EPS/PDF) with intact quiet zone and proper contrast, verified with a physical scan at 100% print size.
   - **Monogram:** placed directly from the official master vector brand file.
   - Export a print-ready PDF matching the printer's bleed, marks, font, and color-profile spec, then inspect a press proof before production.

**Assumptions:** Treated as final retail print packaging requiring strict zero-tolerance verification of copy, dosages, brand geometry, and QR scannability.
**Not checked:** This decision rests on your supplied handoff notes; the image file itself was not directly viewed, and pixel dimensions, physical carton size, bleed, color mode, and whether the border stayed intact across the three inpaint passes remain unverified.
