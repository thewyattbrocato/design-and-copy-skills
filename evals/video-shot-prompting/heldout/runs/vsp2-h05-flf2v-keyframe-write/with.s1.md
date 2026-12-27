**Transition prompt**

> Single continuous unbroken shot, locked stationary camera on a tripod. The box base and the key beside it stay motionless. Lifting on its own through empty air, the lid swings smoothly upward on its rear hinges at an even pace, easing open to about 60 degrees. As it clears the rim, a soft warm amber glow builds inside, lighting the resting songbird and the lid's underside. Quiet room tone and a faint hinge creak only.

**Settings** (outside prompt prose)
- `mode`: first-to-last frame (`first_frame`: closed box still; `last_frame`: 60°-open glowing still)
- `duration`: `5s` (keep both stills at identical pixel dimensions and aspect ratio; omit the audio line if your model is silent-only)

**If the middle starts morphing**
1. **Verify exact frame alignment:** Confirm both stills have identical pixel dimensions, crop, and framing—even a slight shift in the box or key forces geometry to warp mid-clip.
2. **Shorten the duration first:** Try a single-variable retry at `3s–4s` (if your tool allows) so there are fewer interpolated frames where the model has to invent in-between shapes.
3. **Split through a midpoint keyframe:** Create one intermediate still with the lid open around 25–30° and a faint sliver of amber light, then generate two shorter bridges (closed → 30°, 30° → 60°) and join them in editing.
