**Why it fails:**
- **Three scenes:** One 20-second prompt spanning market, van, and kitchen triggers unwanted cuts, morphing, and drifting chef identity.
- **Text and logo:** Pixel models garble dense 25-word text and warp exact vector logos.
- **Settings in prose:** `4K, 60fps, 16:9, seed 30218` belong in tool parameters, and prompts cannot guarantee a frame-exact 4.1-second hold.

**Fix:**
Generate three separate 4 to 6 second shots (one location and action each), leaving clean corner space. Set resolution, fps, aspect ratio, duration, and seed in tool settings, using matched start frames for continuity. In post, stitch the clips, hold the final frame 4.1 seconds, and composite the logo and nutrition table.
