**Best move: Truck (lateral tracking)** — sliding physically sideways parallel to the dock is the only move of the four that sweeps close foreground pilings rapidly across the frame while cleanly separating the midground sloop and distant headland through lateral parallax.

### Four move types compared

| Move | Physical mechanism | Parallax / depth effect | Fit for this shot |
| --- | --- | --- | --- |
| **Truck / lateral tracking** | Entire camera body slides sideways parallel to the dock | **Strong lateral parallax:** close objects sweep quickly across frame while mid and far layers shift more slowly | **Best match** — matches the sideways dock glide and maximizes piling-to-sloop-to-headland depth |
| **Pan / tilt** | Camera stays planted; head rotates horizontally (pan) or vertically (tilt) on a fixed pivot | **No parallax:** foreground, midground, and background turn together by angle rather than distance | Fails — sweeps across the harbor without revealing depth behind the pilings |
| **Optical zoom (in / out)** | Camera stays planted; lens focal length changes | **No parallax:** enlarges or widens uniformly and flattens depth planes instead of moving past objects | Fails — scales the whole frame rather than gliding past the foreground |
| **Dolly-in / dolly-out** | Entire camera body moves physically forward or backward through space | **Strong forward/backward parallax:** foreground passes the lens edges as the background expands or recedes | Wrong axis — moves toward or away from the sloop instead of gliding parallel to the dock |

### Why the teammate's prompt breaks down

`"pan right while tilting down and zooming out across the harbor."`

1. **Three competing axes stacked into 5 seconds:** Combining horizontal rotation (`pan right`), vertical rotation (`tilt down`), and focal-length change (`zoom out`) forces a generative video model to split attention across competing moves at once. In a short 5-second clip, stacked camera verbs commonly warp geometry, wobble straight dock lines, muddle the motion path, or trigger an unwanted mid-clip cut. Committing to one primary trajectory is far more reliable.
2. **Zero parallax physics:** Pan, tilt, and zoom all keep the camera body planted at one point in space. None of them move the lens past the pilings, so the pilings cannot sweep rapidly ahead of the sloop and rocky headland to reveal strong depth.
3. **Framing works against the brief:** `Tilting down` aims the view lower toward the water and away from the distant headland, and `"across the harbor"` gives no parallel-to-dock path, camera height, or steady pace.
4. **No single-take or level-horizon anchor:** Left unspecified, generative models default to drifting or cutting instead of holding a level horizon through one unbroken shot.

### Replacement camera-direction sentence

> In a single continuous unbroken shot, the camera makes a smooth, brisk lateral truck right parallel to the dock at dock height, holding a level horizon so the close weathered wooden pilings sweep rapidly across the immediate foreground while the white sloop drifts more slowly in the midground and the distant rocky headland shifts faintly behind it.

*Note: Direction defaults to right to match the teammate's draft; swap `right` for `left` if you want the dock revealed from the opposite side, and keep clip duration (`5s`) in your tool settings rather than inside the prompt text.*
