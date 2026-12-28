### 1. Twelve seasonal placements (alpine banner, dark-mode card, print flyer, responsive heroes)
**Choice:** Extract a **transparent RGBA cutout layer**.

**Why:**
- **Repositioning, scaling, and multi-backdrop reuse:** Engineers need to scale and move the bike independently in responsive heroes, and designers need to place it onto varied backdrops—including dark UI and print—without carrying the studio sweep or regenerating the scene for each placement.
- **No light-gray halos on dark or outdoor backgrounds:** Spokes, cables, rotors, and drivetrain gaps create dense interior cutouts where light-gray sweep spill clings to semi-transparent edges. Extracting once lets you defringe and color-decontaminate those edges cleanly so the bike won't glow against the dark-mode spec card or alpine banner.
- **Independent shadows:** Keeping cast shadows and contact ambient occlusion on a separate Multiply/opacity layer (rather than baked into the cutout) lets each placement adapt grounding and darkness to its own surface—including floating UI cards where a heavy studio shadow doesn't belong.
- **Consistent asset fidelity:** Reusing one locked cutout across all 12 placements keeps the bike's geometry, matte-olive finish, and small frame logos identical, instead of risking subtle drift or resampling softening across separate edits.

---

### 2. Tire sidewall scuff and stray kickstand shadow on the original studio photo
**Choice:** Run a **static in-place masked edit** branched from the untouched original master.

**Why:**
- **Everything stays anchored in place:** Neither the bike nor the seamless gray sweep is moving, resizing, or swapping backgrounds. Full RGBA layer decomposition would add needless cutout work and risk introducing edge halos or clipping crisp spoke and tire silhouettes on an image that already blends naturally.
- **Pixel-faithful untouched areas:** Branching from the original photo and compositing back only the repaired regions leaves the matte-olive paint, decals, wheel geometry, main contact shadow, and studio sweep untouched—avoiding the contrast shifts and softening caused by whole-image resampling.
- **Simple, well-bounded defect footprints:** The scuff takes a tight contour mask (or standard healing/cloning if it is minor—no generative pass needed) to protect adjacent tread, rim, and sidewall branding. The stray kickstand shadow sits on a calm, smooth sweep: mask its full shadow footprint while stopping clear of the bike's intended ground shadow, place the mask edge on clean sweep texture with a narrow feather, and match grain (working in 16-bit if smooth gradients show banding).
- **No chained degradation:** Because the two defects do not overlap, you can repair both in one pass or branch them independently from the clean original plate.

**Ordering note:** Run Job 2's tire repair first (leaving the sweep intact for the PDP master), then pull Job 1's RGBA cutout from that repaired plate—excluding the stray kickstand shadow—so the scuffed sidewall doesn't propagate into all 12 seasonal placements.
