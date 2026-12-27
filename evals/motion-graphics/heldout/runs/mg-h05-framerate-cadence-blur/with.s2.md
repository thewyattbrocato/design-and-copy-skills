Assuming 1080p MP4 exports, muted-first delivery, and one locked timeline frame rate per file.

### At a glance

| Deliverable | Frame rate (total frames) | Cadence | Motion blur |
|---|---|---|---|
| **(A) 25 s wholesale portal walkthrough** | **60 fps** (1,500 frames)<br>*Fallback: 30 fps (750 frames)* | **On ones** (60 unique frames/s) | **Off to minimal (0°–90°)** on UI & tables; up to **180°** only on fast camera pushes/transitions |
| **(B) 12 s hand-illustrated botanical vignette** | **24 fps** (288 frames) | **On twos** (12 poses/s; ~144 drawings), switching to **ones** only for fast arcs | **Off (0°)** synthetic blur; use drawn smear/stretch frames for fast moves instead |

---

### (A) 25-second wholesale ordering portal walkthrough

- **Frame rate — 60 fps** *(30 fps if file size is tight or the host caps playback at 30 fps)*
  - Dense pricing tables, search dropdowns, scrolling rows, and cursor arcs stay smooth and legible without stepping.
  - **Trade-off:** 60 fps doubles render work and produces larger files than 30 fps. If Oakhaven embeds this in a lightweight B2B landing page, email, or a platform that re-encodes to 30 fps anyway, **30 fps on ones** is the better balance—you lose a little cursor silkiness, gain smaller files, and still get crisp typography.
- **Cadence — On ones**
  - Every frame updates cursor position, scroll offset, and filter state cleanly.
  - **Trade-off:** Twos would make precise pointer movement and table scrolling feel choppy and buggy rather than stylistic; there is no practical upside to twos on software UI.
- **Motion blur — Off or minimal (0°–90°); selective ~180° on fast transitions only**
  - At 60 fps, a 180° shutter equals a 1/120 s exposure (1/60 s at 30 fps). Turning blur off keeps pricing digits, column headers, and filter chips razor sharp during gentle pans and scrolls. Limit ~180° blur to brief, fast camera pushes or scene wipes—never across text viewers are trying to read.
  - **Trade-off:** With blur off, very fast horizontal pans or whip zooms will visibly step/strobe. Rather than blurring the tables to hide it, keep camera moves moderate in speed and reserve brief blur purely for fast transition layers.
- **Practical watch-outs:** Snap every cut and hold to integer frames. Capture/render the UI at 2× target resolution (e.g., 4K/Retina source for 1080p) so zooms into pricing columns stay crisp, enlarge the cursor ~1.5×–2× on curved eased arcs with a brief pre-click hover dwell, and give each filtered result a clean still hold (no idle background drift).

---

### (B) 12-second hand-illustrated botanical vignette (Instagram)

- **Frame rate — 24 fps**
  - A 24 fps timeline divides cleanly into even two-frame holds (`24 ÷ 2 = 12 poses/s`), giving an organic, tactile feel that fits hand-inked botanical art.
  - **Trade-off:** 24 fps makes slow continuous linear pans, creeping zooms, or sharp digital text judder more noticeably than 30 or 60 fps. Keep camera moves gentle or locked off. Avoid putting 12 poses/s artwork inside a 30 fps timeline—30 doesn't divide evenly by 12, so drawings alternate between 2- and 3-frame holds and feel uneven.
- **Cadence — On twos (with ones only for fast arcs)**
  - Holding each drawing for 2 frames preserves hand-crafted charm and roughly halves illustration work compared to animating every frame on ones. Switch briefly to ones for any quick moment—a falling coffee cherry, brisk curl of roast steam, or sudden bean pop.
  - **Trade-off:** If you pair 12 poses/s botanicals with a smooth 24 fps or 60 fps digital camera move, text slide, or color wipe, the illustration looks pasted onto a separate layer. Step any camera drift, glow shift, or title transition to match the twos cadence (or keep it still).
- **Motion blur — Off (0°) synthetic blur**
  - Skip shutter-angle blur entirely. Preserve clean inked edges, silhouettes, and paper texture, using occasional hand-drawn smear or stretch frames where a fast motion needs extra speed.
  - **Trade-off:** Fast arcs without smear frames will look noticeably stepped. That reads as deliberate craft up to a point, but if a quick flip or drop feels jarring, add one smear frame or drop that beat to ones—synthetic blur will just turn fine linework mushy, especially once Instagram compresses the video.
- **Practical watch-outs:** Start on an informative frame 0 (never blank or mid-fade) for Instagram's cover thumbnail, and make sure any brand mark or tagline reads cleanly muted. Because the clip transforms coffee cherries into roasted beans, avoid flickering heat/fire light or saturated red flashing—keep luminance changes well under 3 flashes per second. Check the final exported MP4 frame-by-frame at frame 0, roast-transition boundaries, mid-motion, and end hold rather than trusting the editor preview alone.
