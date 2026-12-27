### Job 1: 12 seasonal placements (alpine trail banner, dark-mode spec card, print flyer, dynamic responsive heroes)

**Choice: Extract a transparent RGBA cutout layer.**

**Decisive reasons:**
- **One extraction serves arbitrary backgrounds and polarities.** A busy alpine trail photograph, a dark-mode UI card, and a print flyer cannot share a baked-in light-gray sweep. Extracting a single alpha-masked master once lets every layout composite the bike directly onto its own background without re-masking 12 times.
- **Required for dynamic scaling and repositioning.** Responsive hero layouts need engineers to resize, anchor, overlap, and shift the bike across breakpoints without dragging a rectangular studio backdrop or exposing hard edge seams.
- **Prevents halos across intricate bike geometry.** A gravel bike is packed with fine negative space—spokes, brake cables, derailleur cage, chain links, bottle cages, and handlebar drops. Only a dedicated cutout workflow with **soft anti-aliased alpha matting and color decontamination** removes light-gray studio spill from those semi-transparent edge pixels so they don't glow white on the dark-mode spec card or alpine backdrop.
- **Decouples shadows from the subject.** Baking the studio floor shadow into the asset makes it look wrong on rocky trails, dark UI cards, or shifted hero positions. A cutout lets each placement apply its own context-appropriate lighting and contact/elevation shadow (or none).
- **Guarantees product consistency with zero generative drift.** Reusing one pixel-accurate RGBA master prevents subtle variation in frame geometry, decals, matte-olive hue, tire tread, or drivetrain parts across 12 separate static edits.
- **Clean web and print handoff.** Export WebP/AVIF/PNG with alpha for web and responsive heroes, and place the transparent master into the print flyer layout to flatten cleanly into CMYK against the target flyer background at press export (remembering that final press formats/JPEGs don't carry live alpha).

---

### Job 2: Scuffed rear tire sidewall and stray kickstand shadow on the original seamless light-gray PDP photo

**Choice: Run a static in-place masked edit.**

**Decisive reasons:**
- **The background is already right—extraction only destroys real studio physics.** Because the final deliverable is the exact same light-gray sweep, cutting the bike out and re-placing it risks losing the sweep's natural brightness falloff, subtle vignette, fine sensor grain, real tire-to-floor contact shadows, and ambient gray bounce light along the matte-olive frame and rubber.
- **Tightly localized blast radius.** Both fixes affect tiny, isolated regions. Masking strictly around the scuffed sidewall and stray kickstand shadow keeps every other pixel—frame paint, decals, tread, rim logos, rotors, spokes, and color calibration—byte-for-byte faithful to the original studio shot.
- **Avoids introducing cutout defects on the closest-inspected image.** Shoppers zoom in most heavily on the main PDP photo. Forcing an unnecessary extraction across dozens of spokes and cables adds real risk of jagged anti-aliasing, eaten spoke segments, softened edges, or residual fringing for zero upside.
- **Matches local texture, gradient, and contact shadow cleanly.** In-place healing/retouching can rebuild the small patch of sweep under the stray kickstand shadow to match the surrounding gradient and noise while preserving the *real* tire contact shadow (keeping the bike grounded instead of floating). On the tire, localized masking preserves surrounding rubber micro-texture, curvature, and lighting.
- **Lighter, safer PDP delivery.** Keeping the image opaque avoids larger alpha-channel file payloads, premultiplied-alpha edge quirks in browsers, and any subtle mismatch between a transparent layer and a CSS background gray.

---

### Practical sequencing note

Do the **rear tire sidewall cleanup first** as non-destructive layers on the master file (keeping the original untouched underneath), then branch:
1. **PDP export (Job 2):** Flatten the opaque studio shot with both the scuff mask and the stray kickstand-shadow mask enabled.
2. **Seasonal cutout master (Job 1):** Extract the RGBA cutout from that *already-cleaned* master so the scuffed sidewall doesn't propagate into all 12 placements. Inspect the matte-olive and spoke edges over both pure black and pure white before delivery, and store the real ground contact shadow on a separate optional layer if any light-ground placement wants it.
