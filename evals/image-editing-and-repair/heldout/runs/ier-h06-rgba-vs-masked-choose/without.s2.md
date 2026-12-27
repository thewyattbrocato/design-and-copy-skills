### Job 1 — 12 seasonal placements  
**Choice:** Extract a **transparent RGBA cutout layer**.

**Decisive reasons:**
1. **Arbitrary, changing backgrounds:** The asset must composite cleanly onto photography (alpine trail banner), dark UI (dark-mode spec card), print layouts (flyer), and varied hero backgrounds. A baked-in light-gray sweep either traps the bike in a visible rectangle or forces 12 repetitive background-replacement edits.
2. **Runtime layout control for engineers:** Dynamic responsive heroes need independent scaling, repositioning, cropping, and z-layering (e.g., placing headlines behind the wheels or overlapping UI cards across breakpoints). That requires an isolated foreground object with a real alpha channel.
3. **One source of truth across 12 outputs:** Producing one carefully matted cutout guarantees identical frame geometry, matte-olive finish, decals, and drivetrain details across every placement. Separate per-placement masked edits multiply labor and introduce visual drift across campaigns.
4. **Decoupled, context-matched shadows:** Keeping the studio sweep shadow off the RGBA layer lets each placement add an appropriate grounding shadow (directional sunlight on the alpine trail, subtle dark-surface drop on the dark-mode card, clean print shadow on the flyer) instead of dragging a light-gray floor shadow where it doesn't belong.

**Practical production note:** A gravel bike's spokes, cables, brake rotors, and tire knobs are full of semi-transparent edge pixels. Against the original light-gray sweep, even slight edge contamination will glow as a gray halo on the dark-mode spec card—so de-fringe/color-decontaminate those edge pixels rather than using a simple threshold mask. For the print flyer, export from the lossless master into a print-appropriate space (e.g., layered TIFF/PSD or PDF/X-4 with CMYK conversion and preserved alpha/clipping path) rather than handing print a raw sRGB PNG.

---

### Job 2 — Scuffed rear tire sidewall & stray kickstand shadow on the main PDP  
**Choice:** Run a **static in-place masked edit** (non-destructively on retouch layers over the original master, flattened for PDP export).

**Decisive reasons:**
1. **The existing background is already the final deliverable:** The PDP needs the exact seamless light-gray sweep as shot—including its lens falloff, paper grain, ambient bounce light, and authentic wheel-to-floor contact shadows. Extracting and re-compositing the bike onto a gray backdrop only risks making the photo look pasted-in.
2. **Zero extraction risk on fragile silhouette detail:** Avoiding a full cutout sidesteps haloing, dropped/broken spokes, chewed-up cable edges, and soft matting around the tread—defects you don't need to risk when the background isn't changing.
3. **Minimum blast radius and product accuracy:** Masking only the sidewall scuff and the stray kickstand shadow leaves every other pixel—matte-olive paint texture, welds, logos, drivetrain, and true studio color—unchanged from the camera capture. That fidelity matters most on a primary PDP.
4. **Preserves the real grounding shadow and sweep continuity:** You only need to heal the unwanted kickstand shadow into the surrounding sweep gradient and noise profile while leaving the natural shadows under the tires and bottom bracket untouched.
5. **Simpler QA:** You only have to verify two small local regions (before/after blink check on the sidewall and floor) instead of auditing every spoke gap and contour around the whole bike.

---

### Sequencing Recommendation  
Do **Job 2 first**, then extract **Job 1** from the cleaned master. That way the scuffed rear tire is repaired once instead of appearing across all 12 seasonal placements (or being retouched twice), and removing the stray kickstand shadow up front makes it cleaner to isolate the tires and lower frame during the cutout pass.
