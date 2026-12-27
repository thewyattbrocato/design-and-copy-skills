**Best move: Truck / lateral tracking** — sliding the camera body sideways parallel to the dock is the only move among the four that sweeps the immediate foreground pilings laterally across the frame while producing strong left-to-right parallax against the sloop and distant headland.

### Move comparison

| Move | Physical mechanism | Parallax / depth effect | Fit for this shot |
| --- | --- | --- | --- |
| **Truck / lateral tracking** | Camera body translates sideways parallel to the dock | **Strong lateral parallax:** near pilings sweep rapidly across frame, midground sloop drifts slowly, distant headland barely shifts | **Best fit** — matches the sideways dock-parallel glide and creates layered depth separation |
| **Pan / tilt** | Camera stays planted and rotates horizontally or vertically on a fixed pivot | **No parallax:** every depth plane swings together like a flat rotating backdrop | Poor — scans the harbor without moving pilings past the sloop or headland |
| **Optical zoom** | Camera stays planted while lens focal length widens or tightens | **No parallax:** scales the whole frame uniformly and flattens/compresses depth between planes | Poor — `zoom out` widens the view optically without sliding past foreground objects |
| **Dolly-in / dolly-out** | Camera body travels forward or backward along the lens axis | **Strong radial parallax:** objects expand outward or recede around center frame | Wrong axis — builds depth, but moves toward/away from the water instead of sideways along the dock |

### Why the teammate's prompt breaks down in a 5-second clip

*"pan right while tilting down and zooming out across the harbor."*

- **Zero parallax on every verb:** `pan`, `tilt`, and `zoom out` all keep the camera body planted in one spot. None of them translate the camera sideways, so the pilings cannot sweep independently past the sloop and headland to reveal depth.
- **Three competing axes in 5 seconds:** Combining horizontal rotation (`pan right`), vertical rotation (`tilt down`), and focal-length change (`zoom out`) splits the model's attention across three conflicting camera paths in a short clip. That commonly produces warped vertical lines (pilings, mast), a drifting horizon, mushy pacing, or a model collapsing arbitrarily to just one move.
- **Unanchored framing shift (`across the harbor`):** Tilting downward while widening out gives no stable endpoint for the frame, risking cropped or vanishing headland geometry and mid-clip drift or unwanted auto-cuts.
- **Missing trajectory, height, pace, and single-take cue:** Nothing specifies a dock-parallel path, level camera height, steady speed, or a continuous unbroken take.

### Replacement camera-direction sentence

> A smooth, eye-level camera trucks right at a steady pace parallel to the dock in a single continuous unbroken shot, passing close to the weathered wooden pilings so they sweep rapidly across the foreground, revealing strong depth parallax against the gently floating white sloop in the midground and the distant rocky headland.
