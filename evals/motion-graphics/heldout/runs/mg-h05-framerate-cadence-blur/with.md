Assuming muted-first web/social delivery and a single locked frame rate across each export (confirm target aspect ratios—e.g., 16:9 vs. 9:16—before locking final framing):

| Deliverable | Frame rate | Cadence | Motion blur |
|---|---|---|---|
| **(A) 25 s wholesale portal walkthrough** | **60 fps** (1,500 frames) *(fallback: 30 fps / 750 frames if file size or platform cap is tight)* | **On ones** (new frame every tick) + dead-still holds during reads | **Off (0°)** on tables, text, and slow moves; **light ~180°** *only* on rapid camera sweeps/zooms |
| **(B) 12 s hand-illustrated botanical vignette** | **24 fps** (288 frames) | **On twos** (effective 12 poses/sec; 144 pose slots), dropping to **ones** only for fast arcs | **Off (0°)**; use **hand-drawn smear/stretch shapes** on fast moves instead of synthetic blur |

---

### (A) 25-second wholesale ordering portal walkthrough

- **Frame rate — 60 fps (with 30 fps as a practical fallback):**
  Dense pricing tables, filtered list updates, and sweeping cursor paths look noticeably smoother and less jittery at 60 fps, which helps small numerals and grid lines stay readable during movement.
  - *Trade-off:* 60 fps doubles render work and produces larger files than 30 fps. If the player, email embed, or social placement compresses down to 30 fps anyway—or bandwidth is tight—export cleanly at **30 fps on ones** (750 frames) instead of carrying extra frames viewers will never see.
- **Cadence — On ones (with clean still holds):**
  “On ones” means updating every single frame while something moves. Cursor arcs, dropdowns, and scrolling rows need continuous motion; holding every other frame makes software feel laggy, like a dropped screen recording. Once a filtered table or price readout settles, stop all motion—including ambient floating or pulsing—so viewers can read.
  - *Trade-off:* Continuous 60 fps exposes sloppy choreography immediately. Straight-line cursor jumps, slow real-time typing, or un-eased pans look harsh and robotic, so plan eased curved cursor paths (enlarged ~1.5x–2x), a brief hover pause before clicks (~130–330 ms / 8–20 frames at 60 fps), tactile click feedback, brisk compressed typing (~4–8 frames/char at 60 fps, or 2–4 at 30 fps), and a 1.5–3.0 s final hold.
- **Motion blur — Off (0°) on UI; optional ~180° only on fast transitions:**
  A 180° shutter exposes half of each frame (1/120 s at 60 fps, 1/60 s at 30 fps) to blend fast motion. Keep it **off** over pricing tables, filter chips, and labels—blur smudges thin numerals and decimal points. Only turn on light blur during fast camera pushes or repositioning sweeps, cutting back to sharp before text settles.
  - *Trade-off:* Without blur, very fast vertical or horizontal table scrolls can step or strobe slightly (more noticeable at 30 fps). Moderate scroll speed and gentle easing solve that better than smearing readable prices.

### (B) 12-second hand-illustrated botanical vignette (Instagram)

- **Frame rate — 24 fps:**
  24 fps is the classic film and illustration baseline, giving organic botanical transitions a warmer, less sterile rhythm than video-smooth 60 fps.
  - *Trade-off:* Slow linear camera pans and tiny sharp text can judder at 24 fps, so keep the camera locked off or very gentle. Also check how your chosen Instagram placement previews and re-encodes 24 fps; keep the master on a locked 24 fps integer-frame timeline rather than letting an encoder blend odd mid-frames automatically.
- **Cadence — On twos (selectively ones for fast arcs):**
  “On twos” holds each drawing for two frames, giving an effective **12 unique poses per second**. That slight rhythmic texture sells hand-drawn ink, paper grain, and artisanal coffee craft—and cuts drawing/production effort nearly in half compared with animating every frame. Shift to **ones** only for quick, fluid accents such as tumbling beans, curling roast smoke, or snapping stems.
  - *Trade-off:* Large, rapid sweeps can look choppy on twos if spacing isn't planned carefully. More importantly, **match any camera move or overlay text to the same cadence (or hold them still)**—sliding crisp digital typography or a smooth camera pan over 12 fps artwork makes the illustration look pasted on.
- **Motion blur — Off (0°), using hand-drawn smears instead:**
  Synthetic shutter blur (like a 180° / 1/48 s blur at 24 fps) softens crisp ink outlines and flattens paper texture into muddy smears, fighting the illustrated style. On fast moments—like cherries dropping into the roaster or beans snapping dark—draw intentional smear arcs, stretch shapes, or dry-brush motion lines directly in the artwork.
  - *Trade-off:* Drawn smears take a bit more frame-by-frame craft than flipping on a render blur toggle, and you have to avoid overly rapid full-frame camera moves that rely on blur to feel smooth.

---

### Shared watchouts before rendering

- **Integer-frame grid:** Snap every cut, zoom, and hold to whole frames (`frame / fps`) so encoders never leave 1-frame gaps or blended seams.
- **Source headroom & safe margins:** Capture or render portal UI at **2x / 4K** so zoomed pricing rows stay razor-sharp on phones; leave generous margins around Instagram overlays.
- **Muted-first, frame 0, and safety:** Open on an informative visual frame (never black/blank, since frame 0 often becomes the thumbnail), convey key facts without requiring audio, and avoid pulsing or flashing color shifts (keep luminance changes strictly under 3 flashes/sec—especially with **saturated red coffee cherries**, which carry higher photosensitive risk). If either piece embeds auto-playing past ~5 seconds on a web page, pair it with pause controls and a static reduced-motion still.
