Live browser previews hide these three bugs because real-time playback forgives blank gaps during frame swaps, lingers after the last animation keyframe, and uses Chrome’s own color/decoding path. A headless-browser → `ffmpeg` pipeline enforces exact frame indices, strict stream metadata, and rigid player/thumbnail decoding.

Here is a lightweight **3-gate QA workflow (~2–3 minutes per weekly release)** built for a three-person team so none of these bugs can ship again.

---

### How the 3 Bugs Map to the Gates

| Failure Seen | Usual Root Cause | Gate 1 (Pre-Render) | Gate 2 (Post-Export Script) | Gate 3 (60s Human Review) |
| :--- | :--- | :--- | :--- | :--- |
| **1-frame white flash** | Default white `<html>`/`<body>` peeks through during a 1-frame scene gap, linear crossfade dip, unloaded asset/font, or unpaused CSS animation | Explicit opaque root BG, `>=1` frame overlap on cuts, `document.fonts.ready` + `img.decode()` barrier, dry-run cut-boundary frames | Per-frame `signalstats` spike detector catches 1–2 frame outliers (works on light or dark themes) | Inspect `cuts-strip.png` (`cut-1`, `cut`, `cut+1` per transition) |
| **Clipped end card** | Off-by-one frame count (`0..539`), animation finishes at `18.0s` with zero hold, `ffmpeg -shortest` cuts video to shorter audio, or input FPS defaults to `25` | Fixed `1.5–2.0s` settled hold before final frame; virtual-clock stepping only (no `rAF`/`Date.now()` drift) | `ffprobe` verifies exact `duration`/`nb_frames`/audio length; `freezedetect` (or ROI diff) checks final hold | Inspect `end-compare.png` (hold start vs. final frame) + safe zones |
| **Blank gray thumbnail** | Empty/fading frame `0`, non-`yuv420p` pixel format, odd dims, missing `+faststart` (`moov` at end of file), or no keyframe at frame `0` | Frame `0` must be a complete hero frame (never blank slate or fade-in from gray); export matching `poster.png` | `ffprobe` checks `h264`/`yuv420p`/even dims/`bt709`/CFR; Python verifies `moov < mdat`; `YLOW–YHIGH` spread rejects flat frame `0` | Check `frame0.png` at ~160px wide + QuickTime/Safari play + draft social preview |

---

### Gate 1: Pre-Render Guardrails & Smoke Test (~15s automated)

Lock these invariants into the template and capture script before rendering all frames (assuming **18.0s @ 30fps = 540 frames, indices `0..539`**):

1. **Drive everything from a deterministic frame clock.**
   - Compute `t = frameIndex / fps` and seek animations explicitly (Web Animations API `anim.currentTime = t * 1000` or pure JS state from `t`). Ban wall-clock timers, `Date.now()`, and unsynchronized CSS transitions during capture.
2. **Eliminate white-gap opportunities.**
   - Paint an explicit opaque brand color on `html`, `body`, and the root `#stage` container (never rely on browser default white), and capture with `omitBackground: false`.
   - Enforce **zero-gap scene handoffs**: either mount Scene B underneath Scene A before Scene A fades out, or assert that every frame `0..539` has at least one active opaque background layer.
   - Use inclusive/continuous math (`t >= start && t < end`) with shared cut constants so two adjacent scenes can never miss a frame due to rounding.
3. **Wait for paint & assets deterministically.**
   - Before frame `0`, await `document.fonts.ready` and `img.decode()` for every image/SVG asset.
   - After seeking each frame `i`, flush layout/paint (e.g., two `requestAnimationFrame` ticks) before taking the screenshot.
4. **Budget a mandatory end-hold (and safe zones).**
   - Finish the final text fade/motion by **`16.0s` (frame `480`)** — leaving **`1.5–2.0s` (`45–60` frames)** fully settled at `opacity: 1` before frame `539` (`17.967s`).
   - Run a DOM check asserting the final card’s bounding box stays inside the viewport and social-safe margins (no `overflow` clipping, no bottom-edge text covered by player scrubbers).
5. **Make frame `0` thumbnail-ready *and* emit a poster.**
   - Require frame `0` to be an immediately legible, on-brand opening composition (no fade-from-blank, no solid gray/black lead-in).
   - Still export a dedicated `poster.png` (exact video dimensions) for platforms/CMSes that let you upload a custom cover image, because some scrapers read `og:image`/cover uploads while others decode frame `0`.
6. **Run a 5–10 second keyframe smoke capture before the full render.**
   - Capture only frame `0`, every declared scene boundary (`cut - 1`, `cut`, `cut + 1`), the end-card settle frame (`480`), and the final frame (`539`). Abort before rendering all 540 frames if any boundary is missing assets, blank, or overflowing.

---

### Gate 2: Post-Export Automated Verification (~15s automated)

#### A. Pin the `ffmpeg` Encode Contract
Most social thumbnail/truncation bugs vanish if the encode step explicitly sets input framerate, pixel format, GOP, color tags, `+faststart`, and avoids `-shortest` truncating video to a short audio track:

```bash
ffmpeg -y \
  -framerate 30 -i frames/%04d.png \
  -i audio.wav \
  -af "apad" -frames:v 540 -t 18 \
  -c:v libx264 -profile:v high -level 4.1 -pix_fmt yuv420p \
  -r 30 -g 30 -keyint_min 30 -sc_threshold 0 \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv \
  -c:a aac -b:a 192k -ar 48000 \
  -movflags +faststart \
  out.mp4
```

*Key points:* `-framerate 30` precedes `-i` (prevents ffmpeg’s 25fps image-sequence default); `-g 30 -sc_threshold 0` guarantees an I-frame at frame `0` and every 1s for fast social decoding; `-af apad` + `-t 18` replaces `-shortest` so short audio never clips the end card.

#### B. Run Automated Checks on `out.mp4` (fail with non-zero exit)
Wrap these checks into one script (e.g., `scripts/verify_video.py` invoked via `npm run video:qa`):

1. **Container, stream & duration contract (`ffprobe`)**
   ```bash
   ffprobe -v error -print_format json -show_format -show_streams out.mp4 > qa-out/probe.json
   ```
   Assert:
   - Video: `codec_name == "h264"`, `pix_fmt == "yuv420p"`, even `width`/`height`, `r_frame_rate == avg_frame_rate == "30/1"`, `nb_frames == "540"`, `duration` within `18.00 ± 0.05s`.
   - Color: `color_range == "tv"` (limited range), `bt709` tags present.
   - Audio (if present): `codec_name == "aac"`, `sample_rate == "48000"`, `abs(audio_duration - video_duration) <= 0.1`.

2. **`+faststart` atom order check (stdlib Python, no extra tools)**
   Read top-level MP4 boxes (`4-byte size` + `4-byte type`, handling `size == 1` 64-bit extended headers) and assert `moov` byte offset `< mdat` byte offset. This prevents social transcoder timeouts and blank thumbnails.

3. **Frame-level stats dump (`signalstats`) — catches white flashes & flat frame `0`**
   ```bash
   ffmpeg -v error -i out.mp4 \
     -vf "signalstats,metadata=mode=print:file=qa-out/stats.txt" \
     -f null -
   ```
   Parse per-frame `YAVG`, `YLOW` (10th pct), `YHIGH` (90th pct), and `SATAVG` from `qa-out/stats.txt` and fail on:
   - **1–2 frame flash / spike (works on both light and dark themes):** for every frame `i`, fail if `|YAVG[i] - YAVG[i-1]| > 25` **and** `|YAVG[i] - YAVG[i+1]| > 25` while `|YAVG[i-1] - YAVG[i+1]| < 12` (the signal spiked sharply and snapped right back). Also fail 2-frame spikes by comparing `i` and `i+1` against `i-1` and `i+2`. *(If Trellis uses a dark theme, add a hard ceiling too, e.g., fail any frame with `YAVG > 235`.)*
   - **Blank / flat gray frame `0`:** on frame `0`, assert `(YHIGH - YLOW) >= 20` (10th–90th percentile luma spread—ignores a single stray pixel) *or* `SATAVG >= 6`. For an even stronger check, assert frame `0` SSIM against `poster.png` is above your baseline (e.g., `>= 0.90`).

4. **End-card hold check (no mid-fade cutoff)**
   - **If the end card is static:** run `freezedetect` across the tail (do *not* pass `-v error`, or it silences the output; `-sseof` must precede `-i`):
     ```bash
     ffmpeg -sseof -2.0 -i out.mp4 -vf "freezedetect=n=0.003:d=1.0" -f null - 2> qa-out/freeze.log
     ```
     Assert `qa-out/freeze.log` contains a `freeze_start` and a hold lasting `>= 1.0s` (or extending to EOF).
   - **If the end card has subtle ambient motion:** crop the final-line bounding box from `frame 495` (`16.5s`) and `frame 539` (`17.97s`) and assert their `ssim` >= `0.98` (or mean absolute pixel difference `< 2`).

#### C. Auto-Generate the 3 Visual Review Artifacts
Produce these inside `qa-out/` every run so the reviewer never has to scrub blindly:

```bash
# 1. Exact frame 0 (what most social scrapers grab)
ffmpeg -v error -i out.mp4 -vf "select='eq(n,0)'" -frames:v 1 qa-out/frame0.png

# 2. Full 18-second overview (6x3 = 18 frames, ~1 per second)
ffmpeg -v error -i out.mp4 -vf "fps=1,scale=320:-2,tile=6x3:padding=4:margin=4" -frames:v 1 qa-out/contact-sheet.png

# 3. End-card hold start (frame 495 = 16.5s) vs final frame (frame 539)
ffmpeg -v error -i out.mp4 -vf "select='eq(n,495)+eq(n,539)',scale=640:-2,tile=2x1:padding=8" -fps_mode passthrough -frames:v 1 qa-out/end-compare.png

# 4. Scene-cut boundary strip (example for cuts at frames 120, 270, 420)
ffmpeg -v error -i out.mp4 \
  -vf "select='between(n,119,121)+between(n,269,271)+between(n,419,421)',scale=480:-2,tile=3x3:padding=4:margin=4" \
  -fps_mode passthrough -frames:v 1 qa-out/cuts-strip.png
```

---

### Gate 3: 60-Second Human Sign-Off (Rotating Reviewer)

With only three people, rotate a single rule: **the author never signs off on their own weekly video** (assign Reviewer weekly, with the third person as backup). After Gate 2 passes, the Reviewer runs this 5-item check:

1. **Thumbnail glance (`frame0.png`):** shrink or squint to ~160px wide — readable hook, on-brand contrast, no awkward mid-fade or half-drawn SVG.
2. **Cut glance (`cuts-strip.png`):** check every row (`cut-1 | cut | cut+1`) for stray flashes, font fallback swaps (FOUT), double-rendered text, or `z-index` pops.
3. **End-card glance (`end-compare.png`):** left and right frames match at full opacity, final line is unclipped and clear of bottom player chrome/UI overlays.
4. **One real playback outside Chrome:** play `out.mp4` once **with sound** in QuickTime or Safari (catches H.264 color shifts, audio drift, and first-frame decoder quirks that Chrome masks).
5. **Social draft preview:** drop the MP4 (and `poster.png` if the platform supports it) into a private Slack DM or draft X/LinkedIn composer to confirm the rendered thumbnail before hitting publish.

---

### Keeping It Low-Friction for a 3-Person Team

- **One command to ship:** chain everything into `npm run video:release` (`smoke` → `render` → `encode` → `verify` → open `qa-out/`), posting the 4 PNGs and `qa-report.json` pass/fail summary straight to your release channel for the Reviewer’s 👍.
- **Keep a tiny `qa-fixtures/` folder:** save the two broken MP4s you already hit. Whenever you tweak thresholds or ffmpeg flags, run `verify` against them once and confirm it **fails** on both.
- **What to skip:** no multi-device lab, no frame-by-frame manual scrubbing, and no manual checklist beyond those 5 human checks. If a glitch ever escapes into a shipped promo, add one automated assertion to Gate 2 rather than adding another human bullet.

If you share your exact stack (Playwright vs. Puppeteer, FPS/resolution, light vs. dark brand background, and whether you run bash/Node/Python), I can write the drop-in `verify_video` script and smoke-test snippet tuned to your pipeline.
