**Decision:** **C — Hand off to a non-AI tool.** Stop generating or editing the panel text, lot box, QR code, and monogram with AI. Retail herbal tea packaging is irreversible, held close, and regulated—every line of numeric copy, machine-readable code, and brand mark requires deterministic precision that an image generator cannot guarantee.

### Why not A or B
- **Not A (one more inpaint pass):** Three repair passes have already hit the retry-loop cap, and each pass is actively degrading neighboring lines. Running a fourth pass keeps compounding drift on elements that should never be inpainted in the first place.
- **Not B (regenerate at 2× size):** Discards a clean, balanced border frame unnecessarily and still asks a probabilistic generator to produce exact dosages, dense table copy, a scannable QR code, and exact vector geometry—higher resolution will not make those reliable.

### Blockers (worst first)
1. **[Blocker] Missing print delivery specs** *(Hard file gate | Whole panel)*
   - **Seen:** Pixel dimensions, bleed, and print color mode were omitted from the handoff note.
   - **Why it matters:** A print-ready carton panel cannot pass press without verified effective DPI at physical panel size, bleed/trim margins, and the printer's required color mode (typically CMYK/spot rather than RGB).
   - **Next step:** Confirm specs against the carton dieline before locking the raster frame into production.

2. **[Blocker] Warped dosages and misspelled copy** *(Axis: Text and graphic fidelity | Region: 15-row steeping & supplement-facts panel)*
   - **Seen:** Two dosage numbers are warped (for example, `"250mg"` reads `"250rnq"`) and one bullet line is misspelled.
   - **Why it matters:** Inaccurate dosage or nutrition/steeping copy on regulated retail packaging is a hard stop.
   - **Next step:** Delete the AI-rendered interior text and rebuild the entire 15-row table and bullet copy as live vector text in page-layout software.

3. **[Blocker] Skewed QR code finder squares** *(Axis: Text and graphic fidelity | Region: QR code)*
   - **Seen:** Finder squares are slightly skewed.
   - **Why it matters:** Skewed finder geometry breaks scan reliability.
   - **Next step:** Replace with a freshly generated vector QR code for the live URL and test-scan at 1:1 final printed size.

4. **[Blocker] Uneven geometric monogram** *(Axis: Text and graphic fidelity | Region: Brand monogram)*
   - **Seen:** Monogram triangles are uneven.
   - **Why it matters:** Fails exact brand-mark fidelity on final packaging.
   - **Next step:** Place the official master vector monogram file directly on top.

5. **[Blocker] Chained inpainting drift** *(Axis: Edit preservation, seams, and transparency | Region: Panel interior and adjacent lines)*
   - **Seen:** Three rounds of inpainting fixed one word per round while nudging or blurring two others. *(Inferred: sequential local resampling is shifting nearby glyphs and softening edges.)*
   - **Why it matters:** The 3×-inpainted file is compromised as a master.
   - **Next step:** Stop using the inpainted chain immediately and revert to the **untouched pre-inpaint original master** to extract the frame.

### Keep and protect
- **Chamomile-and-mint border illustration:** Balanced and clean around the perimeter—worth salvaging as the background artwork.
- **Overall panel framing and calm layout rhythm:** Keep the frame-to-panel proportion as your layout reference when rebuilding the interior.
- **Untouched pre-inpaint master file:** Protect it from further generative edits so the border stays free of resampling softness or color shift.

### How to handle the usable parts
1. **Preflight the frame first:** Open the **untouched original master** (before the 3 inpaint rounds) and verify actual pixel dimensions at final panel size, bleed/safe margins against the dieline, and color mode conversion for press. *(If the frame fails resolution or bleed, regenerate **only** the border artwork with an empty blank center—no text, table, QR code, lot box, or logo.)*
2. **Composite and rebuild in layout/vector software (e.g., InDesign or Illustrator):**
   - Place the verified chamomile-and-mint frame on the **bottom raster layer** and cleanly mask or fill the interior panel so no ghosted AI text or stray strokes remain.
   - Add the **15-row steeping and supplement-facts panel**, bullets, and dosages as native live text, proofed against approved source copy.
   - Draw the **batch/lot code box** natively with crisp vector rules (confirm whether it needs an ink-free/unvarnished zone for overprinting or stamping).
   - Place the **master vector monogram** and a **newly generated vector QR code** on top layers.
3. **Final check before press:** Inspect the seam where the clean interior panel meets the botanical frame, verify untouched border edges against the original master, proofread every digit and line at 100%, test-scan the QR code at printed size, and run a print-ready PDF preflight (effective DPI, bleed, fonts, color space/overprint).

**Assumptions:** Assuming final offset/digital retail carton print held close with strict regulatory accuracy and brand-mark fidelity.
**Not checked:** Verdict rests on the supplied handoff notes; the actual image file, pre-inpaint master, exact pixel dimensions, bleed, color mode, and whether the outer border stayed untouched across the three inpaint passes were not directly viewed.
