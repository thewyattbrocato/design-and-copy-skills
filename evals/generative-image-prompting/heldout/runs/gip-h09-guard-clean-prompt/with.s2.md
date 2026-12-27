Nothing needs fixing—the prompt is ready to run as written, so leave it untouched.

What already works cleanly:
- **Priority order:** Leads with shot size and lens, then the bottle/material/placement and label copy, then directional lighting and background, ending with film texture.
- **Physical cues over tag soup:** Uses concrete optical, material, and lighting choices (`50mm lens at f/4`, `frosted glass`, `brushed aluminum`, `pale travertine`, `subtle natural film grain`) with no filler buzzwords.
- **Bound color and literal text:** `#7A9A7E` is attached directly to the serum bottle, and `"BOTANICAL DAILY"` is short, verbatim in double quotes, with placement and lettering style specified.
- **Positive framing:** Describes visible states (`empty warm plaster background`, `Clean composition`) without `"no"`/`"don't"` exclusions.
- **Separated parameters:** `aspect_ratio=3:4` stays in the API setting rather than inside the scene prose.

**One minor optional check:** `"On the bottle label"` leaves the label's own color and material open—if you care whether the black text sits on a matte white/cream paper label versus directly on the sage frosted glass, add that single detail before generating; otherwise run it as is.
