Single continuous unbroken shot. Locked tripod mount, stationary frame. In an empty, undisturbed frame, the box stays still as its hinged lid lifts smoothly on its own, pivoting along the rear hinge to about 60 degrees. As it rises, soft warm amber light gradually brightens inside, illuminating the interior around the resting songbird. The winding key stays motionless in the same spot. Quiet room tone and a faint hinge whisper only.

**Settings (outside the prompt)**
- `mode`: first-to-last frame
- `duration`: `5s`
- `start_frame` / `end_frame`: your two approved stills

**If the middle starts morphing**
1. **Verify exact frame parity.** Confirm both stills share identical pixel dimensions, aspect ratio, and framing—even a tiny crop or scale offset forces the model to warp the box and key between endpoints.
2. **Insert a midpoint keyframe.** If your tool supports waypoints, add one approved middle still with the lid open roughly 25–30 degrees and a faint amber glow beginning, splitting one big reveal into two smaller bridges.
3. **Shorten the duration first.** Try 3–4 seconds in tool settings (changing one variable per retry) so interpolation has less slack to drift, instead of adding `no morphing` to the prompt.
