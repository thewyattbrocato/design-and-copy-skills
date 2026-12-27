**Stop running prompt retries and switch to deterministic, manual retouching now.**

### Why 6–8 more retries will waste time (and hurt the photo)

1. **Text prompts are the wrong control surface for rigid repeating geometry.** A herringbone bond has strict interlocking phase, straight converging mortar joints, and a crisp curb edge. Generative fill optimizes for *plausible-looking texture*, not pixel-accurate perspective geometry. Tweak phrasing 6–8 more times and you will mostly trade one failure mode for another—exactly what just happened between Attempts 1 and 2 (better upper mortar in exchange for an invented curb stain and softened bricks).
2. **You are paying twice with progressive degradation.** Each extra fill risks softening or altering neighboring pixels, shifting grain, and introducing artifacts you then have to fix (like removing the dark stain Attempt 2 hallucinated). Two attempts with shifting defects is the stopping signal, not the halfway point.
3. **For a masonry client, the pattern *is* the product.** Ironwood Masonry's audience (architects, GCs, homeowners, and peers in the trade) spots wavy mortar, broken herringbone alignment, muddy edges, and stray stains immediately. Real brick pixels copied from the same photo are both sharper and more faithful to the actual installation.
4. **Everything you need already exists inches away.** Most of the defect area is recoverable by relighting (the cast shadow) or rebuilding from real, perspective-matched donor bricks on the same courtyard plane. That converges predictably in one pass instead of gambling across 6–8 prompts.

---

### Concrete next move

1. **Reset to the untouched original layer.**
   Keep the original as your base so you stop stacking softness and hallucinations. Only keep Attempt 2 hidden in a folder if a tiny sliver of its upper mortar ends up useful later—do not build directly on top of it.

2. **Split the job: *relight* the cast shadow instead of regenerating it.**
   The herringbone bricks and mortar inside a cast shadow are usually still sharp and intact—just darker and cooler (blue skylight) than the sunlit pavers.
   - Mask the shadow tightly (feathered slightly at the penumbra) and lift exposure/midtones with **Curves or Levels**, warming the color cast slightly (a touch of yellow/red) to match adjacent sunlit bricks.
   - If the orange cone threw warm **bounce light** onto the curb or nearby pavers, neutralize it with a masked **Hue/Saturation** or **Color-blend-mode** adjustment instead of replacing the pixels.
   - Only clone or patch the deepest contact-shadow pixels directly beneath the cone base if detail is truly crushed.

3. **Rebuild the curb edge and cone footprint with real donor bricks.**
   Work on a new retouching layer above the original:
   - **Lock the curb edge first.** Copy a clean segment of the curb from nearby along the same plane, align it with **Distort/Perspective** (or **Vanishing Point**), and feather only the seam where it joins the untouched curb.
   - **Drop in a repeating herringbone unit.** Copy a clean cluster of identically oriented bricks from the same depth/perspective band and lighting falloff. Align the mortar joints straight into the surrounding grid across all edges using subtle **Distort/Warp** or Vanishing Point so there are no kinks or phase shifts.
   - **Break up clone repeats.** Swap in one or two alternate brick faces or nudge tone slightly on repeated bricks so the eye doesn't catch twin chips or stains.

4. **Match light, sharpness, and grain across the seam.**
   - Use a gentle masked **Curves / dodge-and-burn** pass to blend natural sun falloff across the courtyard.
   - Match local focus and sensor noise at **100% zoom** (light sharpening if transform resampling softened a patch, or a subtle monochrome noise layer to keep the patch from looking plasticky).

5. **Run a quick QA check before delivery.**
   Toggle the retouch layers on and off at both **100% zoom** and **fit-to-screen**. Confirm:
   - Every mortar line crosses the seam straight with no wave, kink, or broken herringbone rhythm.
   - The curb edge is continuous with zero invented stains or dark halos.
   - Sharpness, color, and grain match surrounding bricks, with no lingering orange spill.
   - No obvious duplicate brick marks stand out from a normal viewing distance.

*(Only exception where AI still earns a seat: after the curb and herringbone geometry are locked manually, you can use a tiny, tightly masked heal/remove pass—or a single targeted fill—purely to blend a stubborn seam or scuff, never to draw the bond or curb itself. If the cone hides too much of the foreground plane to source clean donor bricks in perspective, stop retouching with prompts and either switch to a grid/geometry-guided rebuild or flag the shot for a reshoot.)*
