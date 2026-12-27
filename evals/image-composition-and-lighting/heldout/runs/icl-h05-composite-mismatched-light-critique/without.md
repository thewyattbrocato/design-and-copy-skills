A clean mask only solves the **silhouette**. The human eye reads a composite as fake whenever the object doesn't obey the scene's **lighting, tone, color, optics, and physical grounding**.

Here is every cue giving it away—and how to fix each one:

### 1. Light Direction & Hardness Mismatch
* **The clash:** The backpack has a **hard key light from the upper left**, creating crisp, tight shadows under the straps. The forest is lit by **soft, diffused overcast sky light from above and slightly right**.
* **Why it looks fake:** The light is coming from the wrong side *and* has the wrong quality (a small studio modifier vs. a giant overcast sky). Hard shadow edges don't exist in overcast lighting.
* **Fix:** If possible, horizontally flip the backpack so the brighter side roughly aligns with the right-hand sky light. Soften and lift the hard shadows beneath the straps (dodge/clone/heal or paint them down) and gently shade the left/bottom-left planes to match top-right overhead light.

### 2. Black Levels & Contrast (Atmospheric Mismatch)
* **The clash:** The studio shot has **punchy, deep blacks**, while the forest has **softened mid-distance contrast** and misty, overcast tonal range.
* **Why it looks fake:** Nothing in a misty, overcast scene hits pure black except the tightest crevices right next to the camera. Deep studio blacks make the pack "pop" off the background like a sticker.
* **Fix:** Lift the backpack's black point (using Levels/Curves) to match the darkest shadows at the same depth in the forest. Slightly compress its overall contrast and micro-contrast so it sits *inside* the scene's tonal range.

### 3. Color Temperature & Environmental Spill
* **The clash:** The backpack is balanced to **neutral 5600K daylight**, while the trail has **cool-blue sky light from above**, **warm amber haze in the distance**, and **damp-earth tones below**.
* **Why it looks fake:** Real objects act like sponges for surrounding color. A neutral 5600K object looks clinically isolated in a cool-top / warm-horizon / earthy-bottom environment.
* **Fix:**
  * Tint the **top-facing surfaces and highlights** slightly cool blue-cyan to match the overcast sky.
  * Add a subtle **warm amber rim/haze** along edges facing the background sunset glow.
  * Tint the **undersides and lower shadows** toward muted damp-earth/olive-brown to simulate ground bounce.

### 4. Sharpness, Depth of Field & Grain
* **The clash:** The backpack is **razor-sharp across every seam** (typical of a stopped-down studio lens), while the trail has softer optical rendering and atmospheric falloff.
* **Why it looks fake:** Mismatched acutance and noise floors immediately betray two different cameras/lenses.
* **Fix:** Slightly blur the backpack (often just a 0.3–1.0 px Gaussian or Lens Blur, plus subtle depth falloff toward its back edges) to match the sharpness of objects at the same focal plane in the trail photo. Match the background's **grain/noise** over the cutout.

### 5. Missing Grounding & Edge Integration
* **The clash:** Even with a perfect cutout edge, a pasted object has no physical interaction with the scene.
* **Why it looks fake:** Real objects block ambient light where they meet a surface and pick up subtle optical bleed around their edges.
* **Fix:**
  * **Contact shadow (ambient occlusion):** Paint a tight, dark, soft-edged shadow directly where the backpack meets the ground/surface, plus a wider, very soft, cool-tinted diffuse shadow falling slightly down-left.
  * **Light wrap:** Gently bleed the bright/warm background haze slightly over the silhouette edges (a few pixels at low opacity) so the cutout edge doesn't look razor-cut against the background.

---

**Quick diagnostic trick:** Convert the composite to **black and white** to match black levels, contrast, and light direction first, then check a **saturation map** (Hue/Saturation or Selective Color check layer) to make sure the olive canvas isn't more saturated than the damp-earth forest around it.
