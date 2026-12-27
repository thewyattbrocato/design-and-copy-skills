**Why it fails:**
- **Too much in one clip:** Three scenes over 20 seconds strain clip limits and break continuity, morphing the chef and props.
- **Garbled overlays:** Video models distort exact vector logos and dense text; a pinned 25-word table blurs and shimmers.
- **Ignored specs:** Putting “4K, 60fps, 16:9, seed 30218, hold 4.1s” in prose won’t control resolution, fps, ratio, seed, or exact timing.

**Practical fix:**
Generate three short clips (market, van, plating) from one chef reference image. Set aspect ratio, resolution, fps, and seed in tool controls. Edit them together: add a 4.1s freeze frame, upscale and interpolate if needed, and overlay real logo and table graphics.
