Assumptions: **30 fps integer frame grid (540 frames, indexed `0`–`539` for 18.000 s exact)**, muted-first social/web delivery, and deterministic frame-by-frame capture. *(If you export at 60 fps for fast UI scrolling, double every frame count to `0`–`1079`.)*

---

### Why Live Preview Hid All Three Bugs

| Bug in shipped MP4 | Why live browser preview missed it | Root cause in HTML/CSS/SVG → ffmpeg |
|---|---|---|
| **1-frame white flash at cut** | Your eye and monitor refresh mask a 16–33 ms gap during live playback, or the browser composites past it. | Fractional cut timestamp rounded differently between outgoing end and incoming start, simultaneous opacity fade-out/fade-in dipping below 100%, or no solid background behind scene wrappers. |
| **End card cut off mid-fade** | Live playback keeps running past `18.0 s` or pauses on the settled DOM state after the transition finishes. | Entrance/fade counted toward reading time, wall-clock drift pushed the final tween past frame `539`, or total beat frames exceeded the render cap. |
| **Blank gray social thumbnail** | The browser continues painting after load and hides frame `0` as a still; cached fonts/SVGs appear right away. | Frame `0` captured before fonts/images/SVGs decoded, Scene 1 started at `opacity: 0` over an empty/gray wrapper, or no explicit `poster.png` was exported and attached. |

---

### Weekly QA Workflow (~5 Minutes of Human Time)

Run this as a four-stage gate on every changelog release. **Never publish straight from live preview.**

#### Stage 1: Lock the Shot Sheet on Integer Frames (Before Coding)

Represent every beat and cut as **integer frame numbers**, never decimal seconds. Drive both your animation renderer *and* your QA script from this single source of truth so cuts never drift out of sync.

Example 18 s / 540-frame structure (`30 fps`):

| Beat | Frames (`start`–`end`) | Duration | Entrance | Clean still hold | Seam out |
|---|---:|---:|---:|---:|---|
| 1. Hook / Title *(also thumbnail)* | `0`–`89` | 90 f (3.0 s) | `0` f *(already settled at f0)* | 90 f (3.0 s) | Straight or velocity-matched cut at `f90` |
| 2. Change 1 | `90`–`224` | 135 f (4.5 s) | 12 f (0.4 s) | 123 f (4.1 s) | Match cut / directional handoff at `f225` |
| 3. Change 2 | `225`–`359` | 135 f (4.5 s) | 12 f (0.4 s) | 123 f (4.1 s) | Match cut / directional handoff at `f360` |
| 4. Change 3 / Summary | `360`–`449` | 90 f (3.0 s) | 10 f (0.33 s) | 80 f (2.67 s) | Straight cut at `f450` |
| 5. End Card & CTA | `450`–`539` | 90 f (3.0 s) | 15 f (0.5 s) | **75 f (2.5 s)** | End hold (no exit fade) |

*Verify sum:* `90 + 135 + 135 + 90 + 90 = 540` frames (`18.000 s` exact).

Add a compact **transition ledger** row per seam (`f90`, `f225`, `f360`, `f450`) noting outgoing vector, cut type, incoming vector, and shared anchor/ground so you catch accidental opposing directions or lazy cross-fades to white before rendering.

---

#### Stage 2: Automated Pre-Render Gate (Before `ffmpeg` Encode)

Block the headless render if any check fails:

1. **Integer frame-grid & sum check:** Assert every `start`, `end`, `cut`, and keyframe is an integer (`frame / fps` only at paint time), there are zero gaps or accidental unmounts between consecutive beats, and total frames equal exactly `540` (`0`–`539`).
2. **Persistent full-bleed stage ground:** Confirm a solid, opaque background layer sits underneath *every* scene wrapper for frames `0`–`539`. Canvas white or `transparent` must never be reachable on any frame.
3. **Zero opacity valleys on cross-fades:** For any cross-dissolve, keep the outgoing scene at `100%` opacity underneath while the incoming scene fades `0% → 100%` over it (or overlap wrappers by 1 frame across a hard cut). Never fade both layers down and up simultaneously.
4. **Deterministic asset readiness:** Local-bundle fonts, SVGs, and images (zero live network fetches during capture). Explicitly `await document.fonts.ready` and wait for image/SVG decode before capturing frame `0`. Seek animation time deterministically to `frame / 30` instead of relying on real-time playback.
5. **Informative Frame 0 & poster export:** Design frame `0` fully composed and legible (never `opacity: 0`, blank, or mid-fade). Capture a dedicated `poster.png` from frame `0` (or your chosen hero resting frame) for social cover upload, `<video poster>`, `og:image`, and the static `prefers-reduced-motion: reduce` fallback on web embeds.
6. **End-hold buffer:** Assert the final end card completes its entrance at least **45–90 frames (1.5–3.0 s)** before frame `539` with no trailing fade-out, no clipping, and no competing idle wobble during the hold.
7. **Safety & silent-first check:**
   - No luminance/color flashing exceeding **3 flashes per second** (cuts spaced well above `0.35 s` / `11 frames` apart; avoid saturated red strobes).
   - Every core claim and CTA appears as readable on-screen text (muted-first), inside safe margins for your target aspect ratio overlays.
   - If the video auto-plays as a loop longer than ~5 s on your site, pair it with a visible pause/stop control.

---

#### Stage 3: Automated Post-Export Checks (Run on the Shipped `out.mp4`)

Run these three `ffmpeg`/`ffprobe` checks on the **final encoded MP4** (not the PNG sequence or preview):

**1. Verify exact frame count, rate, and duration:**
```bash
ffprobe -v error -select_streams v:0 -count_frames \
  -show_entries stream=nb_read_frames,r_frame_rate,avg_frame_rate,duration,width,height,pix_fmt \
  -of json out.mp4
```
*Pass criteria:* `nb_read_frames === 540`, `r_frame_rate === "30/1"`, `avg_frame_rate === "30/1"`, `duration === "18.000000"`, `pix_fmt === "yuv420p"` (widest social/browser decode compatibility; also ensure faststart/moov-at-front on export).

**2. Extract frame-exact stats to catch flashes, blank frame 0, and mid-fade cutoffs:**
```bash
ffmpeg -v error -i out.mp4 \
  -vf "signalstats,metadata=mode=print:file=qa/stats.txt" \
  -f null -
```
Parse `qa/stats.txt` with a small assertion script against three automated rules:
- **Blank/flat Frame 0:** Fail if frame `0` luma spread (`YMAX - YMIN`) is collapsed near `0` (catches solid gray, black, or white unstyled opening frames regardless of limited `16–235` vs. full `0–255` range).
- **1-frame flash spike:** Fail if any interior frame `n` shows a sharp `YAVG` spike/dip against *both* neighbors (`n - 1` and `n + 1`) — e.g., `abs(YAVG[n] - avg(YAVG[n-1], YAVG[n+1])) > 25` — **or** shows high `YDIF` on two consecutive frames (`n` and `n + 1`) for an unplanned beat.
- **Unsettled end card:** Fail if `YDIF` does not drop to near `0` (e.g., `> 0.5`) across the final hold window (`f465`–`f539`). That catches any fade, slide, or transition still running when the clip cuts off.

**3. Render a labeled contact sheet + full-res start/end stills:**
Generate the `select` indices dynamically from your shot sheet's `cuts[]` array so every seam gets `cut - 1`, `cut`, and `cut + 1`. For the example 540-frame shot sheet (20 frames → `5x4` grid):
```bash
ffmpeg -v error -y -i out.mp4 \
  -vf "select='eq(n\,0)+eq(n\,45)+eq(n\,89)+eq(n\,90)+eq(n\,91)+eq(n\,157)+eq(n\,224)+eq(n\,225)+eq(n\,226)+eq(n\,232)+eq(n\,292)+eq(n\,359)+eq(n\,360)+eq(n\,361)+eq(n\,405)+eq(n\,449)+eq(n\,450)+eq(n\,451)+eq(n\,495)+eq(n\,539)',scale=480:-2,tile=5x4:padding=8:margin=8:color=0x222222" \
  -frames:v 1 qa/contact-sheet.png

# Full-res stills for crispness, font, and thumbnail checks
ffmpeg -v error -y -i out.mp4 -vf "select='eq(n\,0)'" -frames:v 1 qa/frame-000.png
ffmpeg -v error -y -i out.mp4 -vf "select='eq(n\,539)'" -frames:v 1 qa/frame-539.png
```
*(Optionally insert `drawtext` before `scale` if `libfreetype` is available in your `ffmpeg` build to burn frame index `n` onto each tile; otherwise pair the sheet with the fixed frame-order legend.)*

---

#### Stage 4: 2-Minute Human Sign-Off (Before Publishing)

Open `qa/contact-sheet.png`, `qa/frame-000.png`, `qa/frame-539.png`, and `out.mp4`:

- **Frame 0 vs. `poster.png`:** Fonts loaded, crisp SVG, high contrast, immediately legible subject — zero gray/blank frame.
- **Every seam triplet (`cut - 1`, `cut`, `cut + 1`):** No 1-frame flash, no unintended opacity dip, direction and anchor continuity intact.
- **Mid-motion & mid-hold tiles** (e.g., `f232`, `f45`, `f157`, `f292`, `f405`, `f495`): No clipped layers, broken masks, fuzzy UI labels, or text overlapping platform UI safe zones.
- **Final resting frame (`f539`):** Final line complete, sharp, fully opaque, matching the end-hold tile (`f495`).
- **One 1x muted watch-through:** Read every on-screen phrase aloud once during its still hold (not during fades). If you run out of frames, trim words or extend the hold. Confirm zero rapid flashing or jitter.
- **Social composer preview:** Upload `out.mp4` *with* explicit `poster.png` where supported, and inspect the draft thumbnail before hitting post.

---

### Lightweight Ownership for a 3-Person Team

| Role | Weekly responsibility | Time |
|---|---|---:|
| **Author / Producer** | Locks copy, beat table, transition ledger, and `poster.png` selection; writes social post + captions/transcript (if audio exists). | ~1 min QA |
| **Pipeline Owner** | Maintains integer-frame config, persistent stage ground, asset-readiness gate, and runs Stages 2–3 automatically on export. | Automated |
| **Reviewer** *(not the author)* | Inspects `qa/contact-sheet.png` + `frame-000.png` + `frame-539.png`, runs the single 1x muted watch-through, checks draft social thumbnail, gives Go / No-Go. | ~2–3 min |

---

### Release Gate Checklist (Copy into Your Weekly PR / Issue)

- [ ] Shot sheet & cuts are integer frames summing to exactly `540` (`0`–`539` at 30 fps)
- [ ] Persistent solid background spans `f0`–`f539`; no simultaneous fade-out/fade-in opacity dips
- [ ] Local fonts/images/SVGs awaited before frame `0`; zero live network fetches during render
- [ ] `ffprobe` confirms `nb_read_frames = 540`, `30/1`, `18.000000 s`, `yuv420p`
- [ ] `signalstats` gate passed: non-blank frame `0`, zero 1-frame luma spikes, near-zero `YDIF` over `f465`–`f539`
- [ ] Contact sheet (`cut - 1`, `cut`, `cut + 1` at every seam) + `frame-000.png` + `frame-539.png` reviewed
- [ ] 1x muted watch-through comfortable to read aloud; flash limit (< 3/s) respected; safe margins clear
- [ ] `poster.png` exported and verified in social draft preview (and wired as reduced-motion fallback if embedded on web)
