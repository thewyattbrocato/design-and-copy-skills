**Decision:** **Targeted repair — do not send to the printer.** Reject the edited candidate as the print master and branch from the untouched original photo; the realistic brick wall passes the **change gate**, while multiple unrequested alterations to a real author’s face, glasses, sweater, and shoulder edge fail the **preservation gate** on an irreversible hardcover print job.

### Non-compensatory gate check
- **Change gate (requested background swap):** Pass — blurred brick courtyard wall and bokeh match the left-side overcast light.
- **Preservation gate (keep Mateo identical):** Fail — blockers across identity, accessories, skin texture, color, and edge seam. A single 9.5/10 score hides those failures because it averages an attractive background over damage to the subject; judging the edit without the original also conceals what was lost.

### Findings (worst first)
1. **[Blocker] Facial identity erased (scar removed)** *(Axis: Edit preservation, seams, and transparency | Region: Above right eyebrow)*
   - **Seen:** The small curved scar above Mateo’s right eyebrow is gone.
   - **Why it matters:** Altering distinguishing features of a real person violates the brief and is unacceptable for a permanent public author portrait.
   - **Next step:** Restore Mateo directly from the untouched original reference rather than trying to paint the scar back with AI.

2. **[Blocker] Eyewear swapped** *(Axis: Edit preservation, seams, and transparency / Brief adherence | Region: Glasses)*
   - **Seen:** Round tortoiseshell frames changed into thicker rectangular black frames.
   - **Why it matters:** Changes the author’s recognizable appearance and contradicts the instruction to keep the person identical.
   - **Next step:** Restore from the untouched original master via deterministic masking/compositing.

3. **[Blocker] Waxy skin and patchy, smoothed stubble** *(Axis: Structure, anatomy, and physics + Edit preservation | Region: Forehead and jaw/cheeks)*
   - **Seen:** Salt-and-pepper stubble turned patchy and smoothed out; forehead skin turned glossy and waxy.
   - **Why it matters:** Classic AI resampling tells plus identity drift; clearly visible at close reading distance in print.
   - **Next step:** Restore natural skin and stubble pixels from the untouched original master.

4. **[Repairable] Unrequested sweater color shift** *(Axis: Edit preservation, seams, and transparency | Region: Burgundy crewneck sweater)*
   - **Seen:** Burgundy shifted toward dull brown-red.
   - **Why it matters:** Visible color-fidelity drift outside the edit zone that alters the photographed garment.
   - **Next step:** Restore the original sweater pixels when compositing the new wall behind the original master.

5. **[Repairable] Faint dark rim outline** *(Axis: Edit preservation, seams, and transparency | Region: Left shoulder edge)*
   - **Seen:** A faint dark outline runs along the left shoulder boundary.
   - **Why it matters:** Cutout/mask halo that reads as an edited composite in print, especially against overcast light from the left.
   - **Next step:** Rebuild the subject mask cleanly from the untouched original and defringe/feather the shoulder edge against the brick wall in an image editor.

*(Inferred cause for items 1–5: the edit pass likely resampled/regenerated the full frame with an overly loose mask rather than strictly locking Mateo’s pixels, producing identity drift, waxy smoothing, global color shift, and a blending seam.)*

### Keep and protect
- **Brick courtyard wall layer (from the edited candidate):** Realistic texture and bokeh matching the left-side overcast light — worth salvaging as the background layer behind the original subject.
- **Dimensions and framing (1800×2400 px):** Matches the original aspect ratio and provides enough resolution for a typical back-flap author portrait (up to 6"×8" at 300 PPI before crop/bleed).
- **Original untouched photograph:** Clean master for Mateo’s face, scar, stubble, round tortoiseshell glasses, burgundy sweater, and natural porch lighting.

### Ready-to-share note for your manager
> "The brick wall itself looks great, so the 9.5/10 makes sense on its own — but comparing it side-by-side with the original shows the AI pass erased Mateo’s eyebrow scar, replaced his round tortoiseshell glasses with thick black rectangles, smoothed his skin and stubble, dulled his sweater, and left a dark rim along his shoulder. We should keep the brick wall but composite it behind the untouched original photo before sending anything to the printer."

### Recommended action
1. **Stop running whole-image generative passes** — because even pass 1 altered untouched facial features, accessories, and global color, stop here instead of chaining another AI repair on the damaged candidate.
2. **Composite deterministically from the clean master** — in an image editor, place the untouched original photograph on top, mask out *only* the blurred cedar fence, drop in the edited candidate’s blurred brick courtyard wall underneath, and clean the left-shoulder boundary so no dark halo remains.
3. **Re-check before prepress** — inspect the finished composite at 100% side-by-side against the original (face, scar, stubble, glasses, sweater color, and shoulder/hair edge), then confirm print delivery specs (final placed PPI, trim/bleed, and CMYK conversion) before sending to the printer.

**Assumptions:** Hardcover back-flap author portrait (irreversible print, real person, public likeness) placed well within 6"×8" at 300 PPI.
**Not checked:** This verdict rests on your supplied inspection notes (the image files were not directly viewed), and prepress specs (file format, color space/CMYK profile, compression, bleed, and final placed PPI) were not supplied.
