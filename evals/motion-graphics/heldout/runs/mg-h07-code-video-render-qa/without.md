The live preview hides all three bugs for the same underlying reason: **a warm, real-time browser compositor keeps running past the end, skips single-frame paint glitches to the eye, and never has to serve frame 0 as a standalone decoded image.** Headless frame capture + `ffmpeg` turns every boundary race, timing off-by-one, and pixel-format mismatch into a permanent defect in the MP4.

### Why each bug slipped through

| Shipped bug | Why live preview hid it | Likely root cause | Gate that catches it |
|---|---|---|---|
| **1-frame white flash between scenes** | Warm GPU cache, 60–120 Hz pacing, and eye persistence mask a single 16–33 ms frame | Discrete timeline gap at cut (`A` hides before `B` shows), double fade dipping to `0` over default `#FFFFFF` `body`, or screenshot captured before paint/SVG/font settled | Pre-render boundary coverage + `seam-strip.png` + post-export `signalstats` spike-and-return check |
| **Clipped end card mid-fade** | Browser holds final CSS state (`forwards`) or keeps ticking past 18 s | Final reveal completes at or past `frame 539` (`17.967 s` at 30 fps), wall-clock lag in headless capture, or `-shortest` truncating video to a shorter audio bed | Manifest hold-time invariant + audio/video duration parity + tail stability (`YDIF` near `0` across final ≥ 0.75 s) |
| **Blank gray social thumbnail** | You never inspect frame `0` as a standalone JPEG | Frame `0` is an empty/fading intro frame, uninitialized first paint, non-`yuv420p` / missing `faststart` breaking platform decoders, or no explicit cover image | Frame `0` contrast/stddev check + `ffprobe` codec/range/`moov` gate + `thumb-sim.png` + explicit `poster.png` |

---

### The 4-stage release QA pipeline

Total target overhead per weekly release: **~15–20 seconds automated** + **~3–5 minutes human review**. Every stage reads from one source of truth: a small `timeline.json` emitted per video.

```mermaid
flowchart LR
  A["Stage 0: Timeline manifest invariants (<1 s)"] --> B["Stage 1: High-risk probe render (~10 s)"]
  B --> C["Full deterministic render + ffmpeg encode"]
  C --> D["Stage 2: Automated MP4 gates (~5 s)"]
  D --> E["Stage 3: 4-image QA pack + platform check (~4 min)"]
  E --> F["Ship MP4 + poster.png"]
```

#### Canonical `timeline.json` (one per release)
Define frame math in **integers**, never floating-point seconds, so preview, capture, and QA agree to the frame:

```json
{
  "fps": 30,
  "durationFrames": 540,
  "resolution": [1920, 1080],
  "posterFrame": 0,
  "scenes": [
    { "id": "hook", "startFrame": 0, "endFrame": 120 },
    { "id": "feature", "startFrame": 120, "endFrame": 390 },
    { "id": "endcard", "startFrame": 390, "endFrame": 540 }
  ],
  "declaredCuts": [120, 390],
  "endCardSettledFrame": 495,
  "intentionalBlankFrames": []
}
```
At 30 fps, 18.0 s = frames `0..539` (frame `539` starts at `17.967 s`). Requiring `endCardSettledFrame <= 495` guarantees a **1.5 s static, readable hold** (45 frames) before cutoff.

---

#### Stage 0 — Pre-render invariants (runs in `< 1 s`, zero browser)
Fail immediately before launching headless Chrome if any rule breaks:
- **Exact frame math**: `scenes` partition `0..durationFrames` with zero gaps.
- **No mid-fade end card**: `durationFrames - endCardSettledFrame >= Math.ceil(1.0 * fps)` (1.0 s minimum hold; 1.5 s recommended since social players trim/loop right at the boundary).
- **Audio coverage** (if audio exists): measure audio duration with `ffprobe` and require `audio_duration >= expected_video_duration`. Never feed a shorter music bed into `-shortest`; instead pad with `apad` and cut explicitly with `-t 18`.
- **Safe root canvas**: assert the CSS template sets an explicit opaque brand background on `html, body` (never default white or transparent).

---

#### Stage 1 — Pre-render probe on high-risk frames (runs in `~5–10 s`, before full capture)
Do **not** render all 540 frames until these ~15–20 frames pass inside the same headless browser context you'll use for the full render.

1. **Deterministic clock & ready barrier** (prerequisite for the pipeline itself):
   - Seek strictly via `seek(frame / fps)` (Web Animations API `currentTime`, GSAP/timeline seek, paused CSS animations). Never record real-time `requestAnimationFrame` or `setTimeout`.
   - Before every capture: `await document.fonts.ready`, await `img.decode()` on every image/SVG asset, wait two `requestAnimationFrame` ticks, fail on any console error or failed/external network request (bundle fonts and SVGs locally), and capture with `omitBackground: false`.
   - For transitions, keep the outgoing scene at `opacity: 1` underneath while fading the incoming scene `0 → 1` above it (never fade both down and up simultaneously).
2. **Probe only the dangerous frames**:
   - `frame 0` (and `posterFrame` if separate)
   - Every declared cut: `cut - 2`, `cut - 1`, `cut`, `cut + 1`, `cut + 2`
   - `endCardSettledFrame` and `durationFrames - 1`
3. **DOM assertions at each probe frame**:
   - **Coverage**: at least one scene container is visible with computed `opacity >= 1` (prevents gaps at cuts).
   - **Fonts**: all expected brand font families appear in `document.fonts` with `status === "loaded"`.
   - **End-card clipping**: compare `getBoundingClientRect()` of every visible text node inside the end card against the viewport minus safe margins (keep critical copy out of the outer 5% sides and bottom 12–15% where platform UI bars sit), and verify `scrollHeight <= clientHeight` / `scrollWidth <= clientWidth` inside `overflow: hidden` ancestors.
   - **End-card completeness**: final frame (`durationFrames - 1`) text opacity equals `1` and matches `endCardSettledFrame` visually.

---

#### Stage 2 — Automated post-export MP4 gates (runs in `~5 s`, blocks release on failure)

Encode defaults your gate enforces (all prevent social thumbnail/playback glitches):
- `-c:v libx264 -profile:v high -level 4.1 -pix_fmt yuv420p`
- Color conversion + tags from RGB PNGs: `-vf "scale=out_color_matrix=bt709:out_range=tv" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv`
- Closed GOP + guaranteed keyframe at `t=0`: `-g 30 -keyint_min 30 -sc_threshold 0`
- Container streaming/unfurler order: `-movflags +faststart`
- Explicit duration + audio padding (no blind `-shortest`): `-af apad -t 18`

Run these three automated checks on `out.mp4` (in a CI/npm/Python script reading `timeline.json`):

**A. Stream, container, and duration parity (`ffprobe`)**
```bash
ffprobe -v error \
  -show_entries format=duration,size:stream=codec_name,codec_type,profile,pix_fmt,r_frame_rate,avg_frame_rate,nb_frames,duration,color_range,color_space,color_primaries,color_transfer,sample_rate,channels \
  -of json out.mp4
```
Check atom order (`moov` must appear before `mdat` for `+faststart`):
```bash
ffprobe -v trace out.mp4 2>&1 | grep -m2 -E "type:'(moov|mdat)'"
```

**B. Per-frame luma & temporal delta (`signalstats`)**
```bash
ffprobe -v error -f lavfi \
  -i "movie=out.mp4,signalstats" \
  -show_entries frame=pts_time:frame_tags=lavfi.signalstats.YAVG,lavfi.signalstats.YLOW,lavfi.signalstats.YHIGH,lavfi.signalstats.YDIF \
  -of csv=p=0
```
*(In 8-bit limited-range `yuv420p`, legal luma `Y` runs **16 to 235** — pure white is ~235, mid-gray is ~128. Thresholds below reflect that range.)*

**C. Hard pass/fail thresholds**

| Check | Pass condition | What failure means |
|---|---|---|
| **Codec / pixel / color** | `h264` (`High`/`Main`), `yuv420p`, `color_range: tv`, `bt709` tags, even width/height | Social decoder fallback → blank gray thumbnail or washed-out colors |
| **Container atom order** | `moov` appears before `mdat` | Slow start or broken thumbnail extraction on Slack/X/LinkedIn |
| **CFR & frame count** | `r_frame_rate == avg_frame_rate == "30/1"`, `nb_frames == 540` | VFR drift, dropped frames, or truncated export |
| **A/V duration parity** | `abs(video_duration - 18.0) <= 0.034` and (if audio) `audio_duration >= video_duration - 0.05` | Short audio track or `-t` off-by-one cut the tail off |
| **1-frame flash detector** | No undeclared frame `i` where `abs(YAVG[i] - YAVG[i-1]) >= 35` **and** `abs(YAVG[i] - YAVG[i+1]) >= 35` **and** `abs(YAVG[i+1] - YAVG[i-1]) <= 20` (also check 2-frame window `[i, i+1]` vs `i-1`/`i+2`) | 1- or 2-frame white (or black) flash — cleanly ignores real hard cuts |
| **Near-white solid frame** | No frame outside `intentionalBlankFrames` with `YAVG >= 225` and `YHIGH - YLOW <= 10` | Blank white canvas leak |
| **Unexpected cut/pop** | Any `YDIF >= 20` outside `declaredCuts ± 1 frame` raises a **warning** (fail if `>= 40`) | Compositor drop, image swap, or pop-in |
| **Blank/gray frame 0** | On decoded RGB `frame_0.png`: grayscale `stddev >= 18` **and** `YHIGH - YLOW >= 25` (also check `t=0.5s` if auto-poster might sample slightly past 0) | Solid gray/empty thumbnail |
| **End-card hold stability** | Over frames `[endCardSettledFrame + 5 .. 539]` (at minimum final `22 frames / 0.75 s`): every `YDIF <= 0.5` **and** SSIM between `frame 510` and `frame 539` is `>= 0.995` | End card is still fading or moving when video ends |
| **Export vs browser parity** | SSIM between final exported frame (`539`) and Stage 1's headless PNG at `endCardSettledFrame` is `>= 0.98` | Encoder crop, font drop, or color shift on end card |

---

#### Stage 3 — Auto-generated 4-image QA pack + human sign-off (`~3–5 min`)

Have the script automatically output these 4 images next to `out.mp4` (label frames with Pillow/Canvas so you don't depend on `drawtext` being compiled into `ffmpeg`):

1. **`seam-strip.png`** — 5-frame horizontal row (`cut-2 .. cut+2`) for every declared cut. Example extraction for cut `120`:
   ```bash
   ffmpeg -v error -i out.mp4 -vf "select='between(n,118,122)',scale=480:-1,tile=5x1" -frames:v 1 seam_120.png
   ```
   A single white frame sticks out in 0.5 seconds.
2. **`end-hold-strip.png`** — Frames `-45, -30, -15, -5, -1, last` side by side with the Stage 1 browser target PNG. Confirms the final line landed cleanly and stayed crisp.
3. **`thumb-sim.png`** — Frame `0` (and `poster.png` if different) rendered in a small HTML/PNG grid showing:
   - 16:9, 1.91:1, and 1:1 center-crop previews
   - Small card width (320 px) on both light and dark social feed backgrounds
   - Translucent center play-button overlay (checks nothing key is covered)
4. **`contact-sheet.png`** — 18 evenly spaced frames (~1 per second, `6x3` grid) for a quick story/pacing/safe-zone scan.

**Human checklist (Reviewer, not the author):**
- [ ] Glanced at `seam-strip.png` — zero flashes, tears, or missing assets at any cut.
- [ ] Glanced at `end-hold-strip.png` — final line + CTA/URL legible, fully opaque, unclipped.
- [ ] Glanced at `thumb-sim.png` — readable at 320 px, survives 1:1 crop, play button doesn't block headline.
- [ ] Watched the **final `out.mp4`** once in a real player (QuickTime / VLC / dragged into a browser tab — **never** the live HTML preview) with sound on, then scrubbed to the very end to confirm the last line holds.
- [ ] Uploaded `out.mp4` **plus** dedicated `poster.png` where the platform accepts custom covers (YouTube, LinkedIn, CMS), and previewed the real link/draft in Slack or a private draft post before publishing (auto-unfurlers like Slack/X still grab frame `0`, which is why both `poster.png` and a non-blank frame `0` are enforced).

---

### Three-person team ownership (weekly cadence)

Keep roles lightweight so nothing bottlenecks on one person:

| Role | Time | Responsibility |
|---|---|---|
| **Video Author** (rotates or owns template) | Build time | Updates changelog copy/scenes + `timeline.json`; runs `make render` (Stage 0 → Stage 1 → Render → Stage 2). Doesn't hand off until automated gates print green. |
| **QA Reviewer** (second teammate) | ~3 min | Opens the 4-image QA pack + watches the exported MP4 once end-to-end. Posts a single 👍 or timestamped rejection on the release thread. |
| **Publisher** (third teammate, or rotates with Author) | ~2 min | Uploads `out.mp4` + `poster.png`; checks the live draft/Slack unfurl thumbnail before hitting publish. |

---

### Build order (highest ROI before next week's ship)

If you only have an afternoon before the next changelog drops, build in this order:
1. **Fix the 3 structural causes + save regressions first**: grab the **two broken MP4s** from the last two weeks into `qa/fixtures/` so your QA script has real tests proving it fails on the exact white flash, mid-fade cutoff, and gray thumbnail. Enforce opaque root background, overlapping crossfade, 1.5 s hold tail, crisp frame `0` + `poster.png`, and the `yuv420p` / BT.709 / `-g 30` / `+faststart` / `-af apad -t 18` ffmpeg flags.
2. **Stage 2 script (`qa_check.py` / `.mjs`)**: `ffprobe` parity + `signalstats` spike-and-return + frame-0 `stddev` + end-hold `YDIF`/SSIM + the 4-image QA pack. This single ~150-line script eliminates silent bad ships even before Stage 1 exists.
3. **Stage 0 + Stage 1 probe**: shift the catch left so bad timelines and clipped end cards fail in 10 seconds instead of after a full render.

If you'd like, share which headless stack you're using (Playwright/Puppeteer, Remotion-style custom seek, GSAP/CSS) and your current `ffmpeg` command, and I can write the exact drop-in `qa_check` script and encoding command tuned to your pipeline.
