### Comparison of the Four Camera Moves

| Move Type | Camera Motion | Parallax / Depth Separation | What Happens to This Scene | Fit for Your Shot |
| :--- | :--- | :--- | :--- | :--- |
| **Truck / Lateral Tracking** | Physically slides sideways (left/right) parallel to the dock | **Strong lateral parallax** — objects shift at speeds inversely proportional to distance | Close pilings sweep rapidly across frame, the sloop drifts moderately, and the distant headland barely moves | **Best match** |
| **Pan / Tilt** | Pivots horizontally/vertically from a fixed point | **None** — all planes rotate together at the same angular rate | Everything sweeps across frame flatly together; pilings don't visibly glide past the sloop or reveal what sits behind them | Poor |
| **Optical Zoom** | Changes focal length from a fixed point | **None** — perspective stays locked; only the crop/magnification changes | Zooming out widens the view of the harbor and shrinks the sloop, flattening depth instead of moving past the pilings | Poor |
| **Dolly-In / Dolly-Out** | Physically moves forward/backward along the lens axis | **Radial parallax** — objects expand outward from or converge toward center | Moves through or away from the dock rather than sideways along it; pilings push toward the frame edges instead of sweeping horizontally past | Wrong axis |

---

### Best Move

**Truck / lateral tracking** (specifically, trucking parallel to the dock at a fixed height and focal length). Because the camera physically translates sideways rather than rotating or changing lens width, it creates true lateral parallax—the only move that makes immediate foreground pilings sweep rapidly past while keeping the midground sloop and far headland anchored in clear spatial depth.

---

### Why the Teammate's Prompt Breaks Down in a 5-Second Generated Clip

1. **Zero parallax:** Pan, tilt, and optical zoom are all stationary-camera actions. Combining them yields a flat, pivoting, widening view that cannot produce the layered foreground-to-background separation you want.
2. **Three competing axes in 5 seconds:** Asking a video generator to pan right, tilt down, and zoom out simultaneously leaves no room for any single move to read cleanly. Models tend to rush, oscillate, ignore one axis, or smear all three into an unnatural drift.
3. **Horizon and framing conflict:** Tilting down pushes the distant rocky headland out of the top of the frame while giving extra space to water/dock clutter—undermining the establishing composition. Meanwhile, zooming out shrinks the classic white sloop instead of showcasing it.
4. **Edge hallucinations and geometry warping:** Compound pan + zoom-out continuously exposes new pixels around the frame edges while shifting perspective scale. Over 5 seconds, generated clips frequently produce warping pilings, bending masts/rigging, drifting horizons, or unintentional drone-like pull-backs triggered by the vague phrase *"across the harbor."*

---

### Replacement Camera-Direction Sentence

> A smooth, level camera tracks laterally right parallel to the dock at a constant height and focal length, sweeping the weathered wooden pilings rapidly across the immediate foreground to create strong parallax against the gently floating white sloop in the midground and the distant rocky headland.
