**Best move:** **Truck / lateral tracking** — specifically a lateral **truck right** parallel to the dock. It is the only move of the four that physically slides the camera sideways, separating the foreground pilings, midground sloop, and distant headland with strong lateral parallax.

### Four moves compared

| Move | Physical mechanism | Parallax / depth effect | Fit for this shot |
| --- | --- | --- | --- |
| **Truck / lateral tracking** | Camera body slides sideways parallel to the dock (truck = pure lateral move; tracking also covers following alongside a subject) | **Strong lateral parallax:** close pilings sweep rapidly across the frame, the midground sloop lags behind, and the far headland shifts minimally | **Best fit** — delivers the exact sideways glide and depth reveal |
| **Pan / tilt** | Camera body stays planted; head pivots horizontally (pan) or vertically (tilt) | **No parallax shift:** the scene rotates on a single flat plane rather than revealing space behind the pilings | Poor fit — cannot make close pilings glide past the sloop or headland |
| **Optical zoom** | Camera body stays planted; lens focal length changes | **No parallax shift:** enlarges or widens the whole frame and flattens/compresses depth planes together | Poor fit — widens the view mechanically without separating foreground from background |
| **Dolly-in / out** | Camera body moves physically forward or backward along the lens axis | **Strong forward/backward parallax:** foreground passes along the edges while background expands or recedes | Wrong axis — pushes into or pulls back from the harbor instead of gliding sideways along the dock |

### Why the teammate's prompt will break down in a 5-second clip

`"pan right while tilting down and zooming out across the harbor"`

1. **Three competing moves in one short take:** Generative video models are unreliable when asked to split a 5-second clip across simultaneous axes (horizontal rotation, vertical rotation, and focal-length change). Even though a physical rig can blend them, stacking three verbs typically produces warped geometry, bending or swimming dock pilings, or a muddled path rather than a clean shot.
2. **Wrong depth mechanics (zero parallax):** All three verbs (`pan`, `tilt`, `zoom`) keep the camera planted in one spot. None of them translates the camera body, so the prompt actively asks the model to flatten and pivot the harbor instead of sweeping the foreground pilings past the sloop and headland.
3. **Unanchored framing and missing single-take lock:** `"across the harbor"` gives no physical path, camera height, or foreground-to-background placement, leaving room for accidental drift, muddled distance cues, or mid-clip cuts instead of holding the dock pilings close across the frame.

### Replacement camera-direction sentence

> In a single continuous unbroken shot, the camera trucks steadily right parallel to the dock, passing close to the weathered wooden pilings with a level frame so the pilings sweep rapidly across the foreground while the classic white sloop floats gently in the midground and the rocky headland shifts only slightly in the far distance.
