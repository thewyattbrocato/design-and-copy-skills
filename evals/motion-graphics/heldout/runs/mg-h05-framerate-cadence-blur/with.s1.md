*Assumptions: Deliverable A ships muted-first for web/sales embeds (16:9 or similar desktop-friendly framing); Deliverable B ships muted autoplay on Instagram (aspect ratio and audio TBD). Keep one locked timeline frame rate per export and snap every cut, hold, and keyframe to exact integer frames.*

| Deliverable | Frame rate (frame count) | Animation cadence | Motion blur |
|---|---|---|---|
| **A. Wholesale portal walkthrough (25 s)** | **60 fps** (1,500 frames) — fallback: **30 fps** (750 frames) | **On ones** (60 unique updates/sec) | **Off (0°) on UI/tables**; light only (up to ~90°–180°) on the fastest camera sweeps if needed |
| **B. Botanical roasting vignette (12 s, Instagram)** | **24 fps** (288 frames) | **On twos** (12 poses/sec); switch to **ones** only for fast arcs | **Off (0°)**; use 1–2 hand-drawn smear frames for fast moves instead |

---

### A. 25-second wholesale ordering portal walkthrough

- **Pick:** **60 fps, animated on ones, motion blur off (0°) on tables and text.**
  - **Why:** Dense pricing tables, filter states, cursor arcs, and zooms need maximum sharpness and fluid motion so eyes can track small numbers and pointer paths without stepping or eye strain.
  - **Blur rule:** Keep shutter blur at **0°** whenever pricing cells, filter labels, or body text are moving slowly or holding still. If a quick camera push between page regions looks noticeably stepped, apply light directional blur (roughly **90°–180°**, equivalent to **1/240–1/120 s** at 60 fps) strictly during the peak mid-move frames and drop back to **0°** before the shot settles.
- **Plain trade-offs:**
  - **File size & render cost:** 60 fps on ones doubles the frames to render and typically yields larger files than 30 fps. If hosting bandwidth or embed size is tight, dropping to **30 fps on ones** (750 frames) is a clean fallback—you still get sharp UI text, at the cost of slightly less silky fast cursor arcs and table scrolls.
  - **Sharpness vs. stepping:** Keeping motion blur off protects tiny prices from turning muddy, but very fast horizontal pans or whip-fast zooms will visibly step. Fix that by easing and pacing camera moves calmly rather than cranking up blur.
  - **Compression risk:** Dense pricing tables lose crispness under low-bitrate re-encoding if the background keeps moving. Keep camera zooms clean, capture/render the UI at **2× / 4K source resolution** for zoom headroom, and leave generous still holds on updated prices.
- **Quick guardrails for this piece:** Enlarge the cursor **1.5×–2×** on curved eased paths with a brief hover pause (~130–330 ms / 8–20 frames at 60 fps) before each click; replace sluggish real-time typing in search filters with brisk synthetic typing (~4–8 frames/char at 60 fps); hold cleanly on the final order view for ~1.5–3.0 s; and make sure core takeaways read muted with a crisp, non-blank frame 0.

---

### B. 12-second hand-illustrated botanical vignette (Instagram)

- **Pick:** **24 fps, animated on twos, motion blur off (0°).**
  - **Why:** 24 fps on twos (12 unique poses/sec) preserves the tactile, handmade feel of coffee botanical art instead of looking like slick vector software graphics. Turning off synthetic motion blur keeps ink, watercolor, or pencil edges crisp.
  - **Mixed cadence exception:** Drop briefly to **ones** only for very fast moments—like a quick cherry-to-bean tumble, snapping stems, or rising heat wisps—where twos would look choppy or strobe. Keep camera pushes/pans subtle and stepped to match the twos cadence; smooth 60 fps digital slides behind 12-pose artwork look pasted-on.
  - **Blur rule:** Use **0° shutter blur**. When a fast arc needs help bridging two poses, draw **1–2 intentional smear frames** or dry-brush motion lines so the silhouette stays graphic and hand-crafted.
- **Plain trade-offs:**
  - **Craft feel vs. smoothness:** Animating on twos cuts drawing/illustration workload roughly in half and gives organic warmth, but slow linear camera pans or silky crossfades will noticeably judder at 24 fps (and even more on twos). Favor gentle holds and stepped or very short moves over long drifting pans.
  - **Crisp edges vs. fast-move stepping:** Skipping digital blur avoids hazy, plastic-looking strokes, at the cost of having to actually draw smear frames or move onto ones for quick transitions.
  - **Instagram re-encoding:** Check the uploaded post directly after publishing—some placements target 30 fps and can occasionally add slight uneven cadence when re-encoding 24 fps footage. Keep the whole timeline locked at 24 fps during export, and inspect the live playback on a phone.
- **Quick guardrails for this piece:** Because a 12-second Instagram vignette loops past ~5 seconds and often starts muted, make frame 0 a finished, poster-worthy botanical frame (never blank), ensure the cherry-to-bean story reads visually without sound, and keep any roast-heat flashes or saturated red cherry-color shifts well below **3 flashes per second**.

*(Before locking exports, double-check target aspect ratios—e.g., 16:9 vs. 4:5/9:16—and inspect frame-exact stills extracted from the final rendered MP4s at frame 0, cut/transition boundaries, holds, and the final frame rather than relying on timeline preview alone.)*
