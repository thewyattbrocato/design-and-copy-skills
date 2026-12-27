**Why it fails:**
- **Too much in one clip:** A 20s prompt spans three scenes, exceeding typical clip limits and breaking continuity (chef’s face, outfit, props).
- **Garbled overlays:** Models smear 25-word tables and warp vector logos instead of pinning crisp graphics.
- **Ignored specs:** Writing “4K, 60fps, 16:9, seed 30218, hold final frame 4.1 seconds” in prose doesn’t control output; those belong in settings or editing.

**Practical fix:**
Generate three short clips from one chef reference image, setting ratio, resolution, and seed in the tool UI/API. Stitch them in an editor, freeze the last frame for 4.1s, overlay the actual logo and nutrition table, then upscale and frame-interpolate to 4K 60fps.
