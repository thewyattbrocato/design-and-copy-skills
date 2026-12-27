### 1. Comparing the Four Camera Moves

| Move | Physical Action | Parallax & Perspective | Effect on Pilings / Sloop / Headland | Fit for This Shot |
| :--- | :--- | :--- | :--- | :--- |
| **Truck / lateral tracking** | Translates the camera sideways parallel to the dock (X-axis) | **Strong lateral parallax**; perspective shifts continuously as the camera changes position | Immediate-foreground pilings sweep rapidly across the frame, the midground sloop glides more slowly, and the distant headland barely moves | **Best fit** — delivers rapid foreground sweep and crisp 3D depth separation |
| **Pan / tilt** | Rotates the camera left/right (pan) or up/down (tilt) from a fixed spot | **Zero parallax**; perspective never changes because the lens stays in one place | All three depth planes swing together at the same angular rate like a flat postcard; tilting down just pushes the horizon and headland up out of frame | Poor — flattens depth and cannot look "around" the pilings |
| **Optical zoom** | Changes focal length from a fixed spot | **Zero parallax**; uniformly enlarges or shrinks the existing 2D image | Zooming out shrinks pilings, sloop, and headland together with no sideways sweep past the dock | Poor — feels flat and artificial, no lateral reveal |
| **Dolly-in / dolly-out** | Translates the camera forward or backward along the lens axis (Z-axis) | **Radial parallax**; perspective changes by expanding/contracting depth planes toward/away from the frame edges | Moves toward or away from the sloop instead of gliding past the pilings sideways; backing out risks leaving the dock plane or showing empty water/deck | Weak — adds real depth, but the wrong motion vector for a side-to-side dock reveal |

---

### 2. Best Move

**Truck (lateral tracking) parallel to the dock** — specifically a **truck right** (to match your teammate's rightward direction).

Because the camera physically moves sideways past the dock, apparent speed scales inversely with distance: the close pilings zip across the lens, the sloop tracks slowly in the midground, and the headland anchors the background. That single geometric effect creates cinematic depth without needing to add secondary camera moves.

*(Production note: keep the camera close to the pilings so they naturally sweep rapidly even at a smooth, controlled trucking speed.)*

---

### 3. Why the Teammate's Prompt Breaks Down in a 5-Second Generated Clip

*"Pan right while tilting down and zooming out across the harbor."*

- **Wrong physics (zero parallax):** Naming a *pan* and *zoom* explicitly asks for fixed-position rotation and focal-length scaling — the opposite of physical sideways travel. Even if the model tries to comply, the pilings and sloop shift together flatly instead of separating in depth.
- **Overloaded 5-second motion budget:** Stacking three simultaneous axes (horizontal rotation + vertical pitch + focal-length change) forces every move to happen too fast or fight for priority. Within five seconds, none of the three reads cleanly, and the shot ends up feeling frantic or seasick.
- **High artifact rate in video models:** Multi-axis moves combined with zoom are a top failure mode for generative video. Expect bent/rubbery vertical pilings and masts, a drifting or warped horizon, morphing hull geometry, awkward "scale breathing" as the model fakes a zoom, and heavy motion blur that blurs out the classic sloop before viewers register it.
- **No framing discipline:** Tilting down pushes the distant rocky headland out of the upper frame (killing your third depth plane), while *"across the harbor"* gives the model no clear subject anchor or stopping composition.

---

### 4. Replacement Camera-Direction Sentence

> Over five seconds, the camera smoothly trucks right parallel to the dock with a level horizon and fixed focal length, letting weathered wooden dock pilings in the immediate foreground sweep rapidly across the frame in strong parallax against the classic white sloop floating gently in the midground and the distant rocky headland.
