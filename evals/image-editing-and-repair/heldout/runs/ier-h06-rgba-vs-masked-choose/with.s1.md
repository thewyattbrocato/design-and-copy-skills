### 1. Twelve seasonal placements (alpine banner, dark-mode card, print flyer, responsive heroes)
**Choose: Extract a transparent RGBA cutout layer.**

- **Repositioning, scaling, and backdrop swaps:** Engineers need to scale and move the bike dynamically in responsive hero layouts, and designers are placing it onto completely different backgrounds (alpine trail, dark-mode UI, print layout). Keeping it baked into the light-gray sweep forces redundant per-placement cutouts and repeated resampling.
- **Separate shadow handling:** Place the bike’s cast shadow and contact occlusion on a separate Multiply/opacity layer instead of baking it into the bike cutout. A baked light-gray studio shadow clashes with alpine lighting angles and creates a muddy edge on the dark-mode spec card.
- **One-time edge decontamination across fine geometry:** Spokes, cables, brake rotors, and drivetrain teeth carry anti-aliased edge pixels that pick up the light-gray sweep. Extracting a single clean RGBA master lets you defringe that gray color spill once—preventing pale halos on the dark-mode card and dark alpine shadows without repeating cutout artifacts 12 times.
- **Independent placement matching:** Each placement can adjust color grading, ambient lighting, lens blur, and grain on the bike layer to match its destination (including print resolution/CMYK prep) without altering the background or chaining sequential whole-image resamples.

### 2. Scuffed rear tire sidewall and stray kickstand shadow in the original studio photo (PDP)
**Choose: Static in-place masked edit.**

- **Stationary frame avoids cutout risk:** The bike and seamless sweep are staying put. Splitting the bike into an RGBA layer adds overhead and risks introducing edge artifacts around thin spokes, tire knobs, cables, and drivetrain edges for two localized flaws that do not need a background change.
- **Pixel-faithful preservation of the untouched photo:** Work from the untouched original master—either in one consolidated pass for both non-overlapping regions or branched separately and composited back through feathered masks. The matte-olive frame finish, logos, real contact shadow, wheel geometry, and light-gray sweep outside the masks remain unchanged with no whole-canvas softening or color shift.
- **Matched mask geometry and simple-first repair:** Keep the rear tire scuff mask tight to the scuffed sidewall so rim edges, tread, and sidewall lettering stay locked (use standard non-destructive healing/cloning first if clean adjacent rubber texture exists). Cover the stray kickstand shadow’s full soft footprint without touching the bike’s real contact shadow, feather to match the sweep’s gradient falloff (working in 16-bit with matched grain if banding shows up), and if generative fill is needed, prompt positively for continuous light-gray seamless sweep rather than naming the shadow.
- **Fast seam check:** Compare at 100% side-by-side against the untouched master; a temporary Difference check confirms untouched areas stayed zero-shift, and a +1 to +2 stop exposure boost exposes any lingering shadow fringe or banding on the sweep.

If the 12 seasonal placements should also omit the rear tire scuff, run that sidewall cleanup on the master photo first and extract the RGBA bike cutout from the cleaned result so every placement inherits it without extra repair passes.
