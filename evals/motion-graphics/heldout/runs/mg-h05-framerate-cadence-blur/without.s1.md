Here are the concrete recommendations for each piece, followed by the plain-English trade-offs.

| Setting | (A) 25s Wholesale Portal Walkthrough | (B) 12s Botanical Roasting Vignette (Instagram) |
| :--- | :--- | :--- |
| **Frame rate** | **60 fps** *(30 fps fallback if Instagram-only or tightly bitrate-capped)* | **24 fps** *(30 fps fallback only if using slow, continuous camera pans)* |
| **Cadence** | **On ones** (60 unique frames/sec; static pauses are intentional reading holds) | **On twos** (12 unique drawings/sec, with brief shifts to **ones** for fast beats) |
| **Motion blur** | **Off globally** — optional very light blur *only* on fast cursor whips/zooms | **Off (no optical/digital blur)** — use hand-drawn smear frames or brush trails for fast motion |

---

### (A) 25s Wholesale Ordering Portal Walkthrough

- **Frame rate — 60 fps (1,500 frames total):**
  Cursor motion, scrolling, and dropdown filters match the native feel of standard 60 Hz screens, so dense pricing tables move with half the per-frame jump of 30 fps and stay much easier to track. Avoid 24 fps here—60 doesn't divide evenly by 24, so cursor moves and scrolls exhibit uneven `3-2` judder on typical monitors.
  - **Trade-offs:** Twice as many frames to render/encode as 30 fps (usually still quick for 2D vector UI), and a larger file. On platforms with strict bitrate caps (social feeds, email embeds, heavy Slack/LMS compression), 60 fps spreads the same bitrate across twice as many frames, which can *soften* small price digits. Because 60 divides cleanly by 30 (`2:1`), stepping down to **30 fps** is a painless fallback whenever delivery is capped at 30 fps or bitrate is tight.

- **Cadence — On ones:**
  Software should feel responsive. Animating UI on twos (effectively 30 fps inside a 60 fps export, or 15 fps inside a 30 fps export) makes the cursor look sluggish—like a lagging screen share—which undermines confidence in the ordering tool. When buyers need time to read a filtered table, use true **static holds** (stop moving), not twos.
  - **Trade-offs:** Zero artisanal styling and maximum frame-by-frame motion fidelity to render/keyframe. Every transition curve needs to be deliberate, because nothing is masked by lower cadence.

- **Motion blur — Off globally; optional subtle blur only on fast cursor travel:**
  Full-frame cinematic blur (180° shutter) smears thin table borders, row labels, and prices during scrolls, which makes numbers unreadable and triggers blocky H.264 compression artifacts around text. Leave tables, filters, and text completely sharp. If a cursor whips rapidly across a wide monitor and leaves distracting ghost arrows, add a light, short-shutter directional blur (roughly 90°–120° equivalent) *only* to the cursor layer during peak speed, snapping crisp on arrival.
  - **Trade-offs:** With zero blur anywhere, extremely fast sweeps or jumps can briefly "step" as separate cursor ghosts—though 60 fps minimizes this far better than 30 fps. Slightly easing or slowing big cursor moves usually fixes it without touching blur at all.

---

### (B) 12s Hand-Illustrated Botanical Vignette (Instagram)

- **Frame rate — 24 fps (288 output frames total):**
  24 fps is the standard container for hand-drawn animation on twos, giving warm, organic rhythm and playing cleanly on websites, decks, and other social channels if Oakhaven reuses the clip later. Skip 60 fps—it fights the handmade feel and adds pointless work.
  - **Trade-offs (Instagram caveat):** Instagram accepts 24 fps, but some feed/Reels transcodes output at 30 fps by duplicating one frame out of every four. For a vignette on twos, that turns even 2-frame holds (83 ms) into slightly uneven alternating 2-frame and 3-frame holds (67 ms / 100 ms). On a locked-off botanical composition, viewers barely notice; on a slow, steady camera pan or zoom, it can look subtly hitchy. Keep the camera static (or move it gently inside editorial cuts)—or export at **30 fps** if smooth continuous panning is central to the storyboard.

- **Cadence — On twos (144 unique drawings total):**
  Holding each drawing for 2 frames at 24 fps (12 drawings/sec) gives the unmistakable tactile, hand-crafted charm suited to artisanal coffee—lively and warm without looking choppy. It also cuts illustration labor in half compared to full 24 fps on ones (**144 vs. 288 drawings**), and saves 20% over animating on twos at 30 fps (**144 vs. 180 drawings**), freeing budget for richer linework, color shifts from cherry red to roasted brown, and paper texture.
  - **Switch selectively:** Drop to **ones** briefly for snappy, high-velocity moments (a bean falling, a first-crack pop, or fast steam curls), and hold on **threes or stills** when resting on the finished cherry or bean. If you add subtle line boil (re-traced jitter on outlines), keep it on twos or threes so it breathes instead of buzzing.
  - **Trade-offs:** Twos can look jerky on fast arcs or sweeping pans; mixing in occasional ones or smear frames fixes those spots without redoing the whole piece.

- **Motion blur — Off (no digital/optical blur); use drawn smears instead:**
  Digital motion blur (directional or pixel/shutter blur plugins) clashes with ink lines and paper grain, turning crisp illustration into soft video—and on twos, a blurred frame sits frozen for 1/12 of a second, which reads as a smudge rather than speed. Communicate fast motion inside the same visual language using a 1–2 frame hand-drawn smear, stretched highlight, or dry-brush trail.
  - **Trade-offs:** Fast motion without smears or extra in-between frames can strobe. Drawn smears take a bit of extra artist judgment and frame planning, whereas a blur plugin is one click—but the plugin will noticeably cheapen the hand-illustrated look and fare worse under Instagram's mobile compression.

---

### Quick rule of thumb before export
- **Flip (A) from 60 → 30 fps** if it will *only* run on a 30 fps-capped feed or has a tight file-size ceiling where sharp table text matters more than silky cursor travel.
- **Flip (B) from 24 → 30 fps** only if you lock in a slow, continuous camera pan/zoom and want to prevent Instagram's 24→30 frame duplication from hitching (expect 36 extra drawings across 12 seconds if staying on twos).
- **Test the actual compressed upload** for both: check price legibility in (A) and check whether subtle paper grain or steam curls trigger blocky compression on (B).
