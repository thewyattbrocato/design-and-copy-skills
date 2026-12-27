### Transition Prompt

> Locked-off static camera. Starting still for a brief beat, the hinged lid of the closed lacquered chestnut music box begins to lift smoothly on its own along its rear hinges, pivoting steadily upward to rest open at about 60 degrees with no hand or outside object entering the frame. As the gap widens, a soft warm amber glow rises from within the interior, illuminating the tiny resting porcelain songbird—which stays completely rigid and motionless—and spilling gentle warm light onto the raised inner lid and nearby pale linen against the cool twilight room. The music box base, dresser grain, and small brass winding key remain completely untouched and fixed in their exact positions throughout the full 5-second ease-in, steady rise, and soft settle.

*(Optional negative prompt, if your tool has a separate field: `hand, fingers, arm, warping, melting, flickering, moving key, animated bird, camera movement, zoom, pan, extra hinges, overshoot`.)*

---

### 3 Tips If the Middle Starts Morphing

1. **Insert a midpoint frame:** Generate one in-between still with the lid open around 25–30° (dim amber just peeking out), then stitch two shorter transitions (closed → 30° → 60°) so the model doesn't have to hallucinate the hidden interior all at once.
2. **Audit still-to-still alignment:** Overlay the first and last frames at 50% opacity; even slight differences in camera angle, linen folds, or the key's position force mid-clip warping as the model reconciles them.
3. **Cut prompt clutter and lower motion:** Remove extra texture/re-styling words so the model only animates the hinge arc and light shift, describe the songbird explicitly as a *rigid porcelain figurine* (so it doesn't try to blink or flap), and dial down motion/camera-strength settings if available.
