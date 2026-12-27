### Comparison of the Four Camera Moves

| Move Type | Physical Camera Motion | Depth / Parallax Effect | Fit for This Shot |
| :--- | :--- | :--- | :--- |
| **Truck / lateral tracking** | Translates sideways along the horizontal axis (e.g., slider, dolly track, or gimbal), parallel to the dock | **Strong lateral parallax.** Close pilings sweep rapidly across the frame, the midground sloop drifts more slowly, and the distant headland barely shifts—revealing what sits behind each piling. | **Best fit.** Matches both the physical path ("glide sideways parallel to the dock") and the layered depth reveal. |
| **Pan / tilt** | Stays rooted on a fixed pivot and rotates left/right (pan) or up/down (tilt) | **No parallax** (pure rotation from one viewpoint). The pilings, sloop, and headland stay locked in the same relative overlap and slide together like a flat mural. | **Poor fit.** Changes where the lens points without moving past the pilings or creating separation. |
| **Optical zoom** | Stays fixed in place while the lens focal length narrows or widens | **No parallax.** Uniformly magnifies or shrinks the existing 2D view, changing field of view without revealing hidden space behind the pilings. | **Poor fit.** Flattens/scales the harbor instead of delivering 3D depth. |
| **Dolly-in / out** | Translates forward or backward along the lens axis (Z-axis) | **Real depth (radial) parallax.** Foreground pilings scale in size much faster than the distant headland as perspective shifts—unlike zoom—but move outward/inward toward the frame edges rather than gliding across it. | **Wrong axis.** Gives genuine depth, but moves perpendicular to the dock instead of sweeping sideways past the pilings. |

---

### Best Move

**Truck / lateral tracking** (parallel to the dock, trucking right or left at a fixed height and focal length). Because the camera physically moves past the pilings instead of pivoting or changing focal length, a steady, comfortable glide produces rapid motion in the immediate foreground while keeping the sloop poised and readable in the midground against a nearly steady headland.

---

### Why the Teammate's Prompt Breaks Down in a 5-Second Generated Clip

The prompt—*"pan right while tilting down and zooming out across the harbor"*—fails on both cinematography and AI-video reliability:

1. **Zero parallax:** Every instruction in the sentence keeps the camera rooted at one point in space. Even if executed cleanly, rotating and widening the lens cannot make the close wooden pilings sweep independently past the sloop and headland to reveal real depth.
2. **Too many competing moves for 5 seconds:** Layering three simultaneous axes (`pan` + `tilt` + `zoom`) leaves too little time for any of them to settle cleanly. Video generators typically rush and jerk through the motion, fight between instructions, or silently drop one or two moves.
3. **Conflicting framing:** Panning right pushes the sloop toward the left edge, tilting down risks cropping off the rocky headland while filling the bottom with extra water or dock planks, and zooming out shrinks the sloop right when an establishing shot should feature it.
4. **Morphing and stability artifacts:** Asking a model to simultaneously rotate horizontally, drop vertically, change focal length, and invent newly revealed harbor areas behind the pilings is a common trigger for bending vertical pilings, warping hulls, and mushy horizon lines.
5. **Missing subject and spatial anchors:** *"Across the harbor"* omits the foreground/midground/background layering, distance from the dock, and locked lens—leaving the generator to guess a generic wide sweep or drone shot instead of gliding close past the pilings.

---

### Replacement Camera-Direction Sentence

> The camera smoothly trucks right along a level path parallel to the dock at a steady pace and constant focal length, sending the weathered wooden pilings sweeping rapidly across the immediate foreground to create strong parallax against the classic white sloop in the midground and the distant rocky headland.
