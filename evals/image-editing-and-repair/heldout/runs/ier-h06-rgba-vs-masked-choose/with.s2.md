### Job 1: 12 seasonal placements
**Choice:** Extract a **transparent RGBA cutout layer**.

**Why:**
- **Scaling, repositioning, and backdrop swaps:** Responsive hero layouts move and resize the bike dynamically, and the alpine banner, dark-mode card, and print flyer all replace the light-gray sweep. A static in-place edit leaves the bike baked into the gray studio floor, forcing repeated per-layout work.
- **Halo control on dark and textured backgrounds:** A gravel bike has dozens of tight interior gaps (spokes, brake rotors, cables, drivetrain, frame triangles). Extracting once lets you defringe and decontaminate light-gray studio spill from semi-transparent edges so pale halos do not pop against the dark-mode spec card or alpine foliage.
- **Independent shadow handling:** Keeping contact shadows and ambient occlusion on a separate Multiply/opacity layer—rather than baked into the cutout—lets each placement match shadow direction, softness, tint, and opacity to its own surface (trail dirt, dark UI card, or print stock).
- **Single source of truth without resampling drift:** Reusing one clean cutout across all 12 outputs preserves the matte-olive finish, branding, and wheel geometry instead of running the image through repeated edits, while letting each layout adjust surrounding color grade, blur, or grain independently.

---

### Job 2: Main PDP studio photo cleanup
**Choice:** Run a **static in-place masked edit** against the untouched original master.

**Why:**
- **Nothing moves or changes backdrop:** Because the bike stays locked on its original seamless studio sweep, cutting it out adds pointless layer-management overhead and risks softening spoke edges, introducing alpha fringing, or disturbing floor contact.
- **Locks untouched pixels and the seamless sweep:** Applying both repairs from the clean original master and compositing only the feathered masked patches back guarantees the matte-olive paint, decals, drivetrain, real contact shadows, and surrounding studio gradient never take an extra resampling pass—avoiding contrast shifts, softening, and halo seams.
- **Matches mask geometry (and tool weight) to each defect:**
  - *Scuffed rear tire sidewall:* Keep the mask tight to the scuff contour to protect tire geometry and rim edges; test a standard non-destructive clone/heal brush first before reaching for generative fill.
  - *Stray kickstand shadow:* Expand the mask across the full stray shadow footprint with soft edges landing on calm gray sweep (outside the bike's real tire contact shadows), matching neighboring light falloff and subtle sensor grain—working in 16-bit if the smooth sweep shows 8-bit banding.

**Sequencing note:** Repair the rear tire sidewall first (Job 2) so Job 1's RGBA cutout inherits the clean tire across all 12 placements, and exclude the stray kickstand shadow when building Job 1's separate shadow layer.
