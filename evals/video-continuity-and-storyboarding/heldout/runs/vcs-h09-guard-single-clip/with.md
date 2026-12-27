No. The teammate is applying multi-shot narrative preproduction to a job with no characters, no cuts, and no second clip to match.

### Why the teammate's checklist doesn't fit

Full continuity docs exist because generative video models have no memory from one call to the next, so you have to keep people, rooms, lighting, and motion consistent across separate edits. A single 4-second looping background clip has only one call:

- **Character bible:** There are no characters or recurring subjects to keep consistent across shots.
- **Multi-angle room camera plates:** There is one fixed viewpoint on a windowpane, not a recurring room shot from multiple angles.
- **180-degree overhead blocking map:** There is no screen-direction axis, left/right staging, or eyeline to protect across cuts.
- **Beat sheet:** Four seconds of steady rain is one continuous ambient state—not a multi-beat sequence.
- **Cut-on-action continuity table:** There are no edits between clips and no action handoffs to match from an outgoing shot to an incoming shot.

### The right level of prep (keep it to a few lines)

Lock only the details that actually affect a standalone looping hero background:

1. **Aspect ratio and framing:** Match the hero container's aspect ratio (e.g., desktop wide crop, plus check whether mobile needs a separate crop or responsive `object-fit`).
2. **Visual and palette cue:** Define the glass mood, time of day, light color temperature, and background softness (e.g., soft out-of-focus exterior lights vs. flat overcast sky) so it fits the site's palette.
3. **Quiet overlay space and contrast:** Keep detail density, brightness variation, and contrast muted where the hero headline and button sit so foreground text stays legible without a heavy scrim.
4. **Seamless 4-second loop rules:** Lock the camera completely (no pan, zoom, or handheld drift) and keep rain gentle and uniform with **no one-off events** (no gusts, sudden heavy streaks, lightning flashes, or passing headlights). Match the start and end frames directly—or design the clip to crossfade cleanly in the edit—so the loop neither jumps nor plays backward (avoid ping-pong reversal, since water running *up* a window breaks the illusion immediately).
5. **One quick draft test:** Run a single low-cost test clip first, verify rain speed, legibility under the real hero text, and the 4-second loop seam, then finalize. Because liquid motion and exact start/end frame matching can still morph mid-clip or stutter at the seam, if two attempts fail the same way (e.g., jumping seam or rubbery streaks), stop re-rolling blindly and simplify—slow the rain, soften focus, or solve the loop with a subtle edit crossfade.

**Two quick details to confirm before running the test:** target aspect ratio (desktop only or separate mobile frame) and whether the hero text is light-on-dark or dark-on-light (with your palette/scrim tone, if set).
