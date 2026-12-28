Your live preview keeps passing because browsers hide all three bugs: they hold or ease past the end of playback, decode frames opportunistically over a white default canvas, and never run through an MP4 muxer or social-platform thumbnailer. The fix is to **stop treating live playback as a sign-off gate** and instead run a fast (~8 minute) automated + human workflow backed by a single `timeline.json` source of truth.

*Examples below assume `18.0s` at `30 fps` (`540` frames, indexed `0000`–`0539`). Adjust constants if you ship at `60 fps`.*

---

### 1. Why the Live Preview Lied (and What Closes Each Gap)

| Recurring Bug | Likely Root Cause | Guardrail / Automated Check |
| --- | --- | --- |
| **1-frame white flash between scenes** | Frame gap where Scene A unmounts/`opacity: 0` before Scene B paints (exposing default white `<body>` canvas), async font/SVG decode lag during capture, or floating-point cut rounding. | Deterministic frame stepping + explicit non-white `html, body` matte + overlapping mounts. Post-export `signalstats` spike detector + cut-boundary contact sheet. |
| **Clipped end card (mid-fade cutoff)** | CSS `delay + duration` exceeds `18.0s`, wall-clock vs integer-frame rounding drops final frames, or `ffmpeg -shortest` truncates video to a shorter audio track. Live preview masks this by finishing/holding past `18.0s`. | Timeline assertion (`final_settle_frame <= TOTAL_FRAMES - hold_frames`) + `apad`/`atrim` instead of `-shortest` + post-export `YDIF` stillness check across the final ~1.0s. |
| **Blank gray social thumbnail** | Frame `0` is an empty/unpainted intro or mid-fade matte, `yuv444p`/10-bit/missing BT.709 tags confuse platform transcoders, missing `faststart` breaks header-only readers, or no explicit poster image is uploaded. | Non-blank Frame `0` assertion + locked `yuv420p`/BT.709/`faststart`/keyframe-0 encode flags + standalone `poster.jpg` + private draft/DM preview smoke test. |

---

### 2. Weekly Workflow Overview (~8 min total, 3 people)

```mermaid
flowchart LR
  A["Stage 0: Guardrails<br/>(one-time setup)"] --> B["Stage 1: Pre-Render QA<br/>DOM + PNG frames (~20s)"]
  B -->|fail: fix source| B
  B -->|pass| C["Encode MP4<br/>(locked ffmpeg recipe)"]
  C --> D["Stage 2: Post-Export QA<br/>ffprobe + decoded MP4 (~15s)"]
  D -->|fail: fix pipeline| B
  D -->|pass| E["Human Review<br/>MP4 + contact sheet (~2m)"]
  E --> F["Social Smoke Test<br/>poster + private DM (~2m)"]
  F --> G["Publish"]
```

---

### 3. Stage 0: Pipeline Guardrails (Set Once, Reuse Weekly)

1. **One shared `timeline.json`** read by both the HTML/CSS/SVG template and the QA script:
   ```json
   {
     "width": 1920,
     "height": 1080,
     "fps": 30,
     "duration_s": 18,
     "total_frames": 540,
     "scene_cuts": [120, 270, 420],
     "end_card_settle_frame": 495,
     "poster_frame": 0,
     "has_audio": true,
     "allowed_flash_frames": []
   }
   ```
   Every frame math check derives from `total_frames` (`duration_s * fps`), never wall-clock `Date.now()` or `setTimeout`.
2. **Deterministic capture (PNG sequence, not live screencasting):**
   - Expose a `seek(frameIndex)` function in the page that sets all JS/SVG/CSS animation times (`animation.pause(); animation.currentTime = (frame / fps) * 1000`).
   - Before screenshotting each frame: await `document.fonts.ready`, await image decode (`img.decode()`), then wait two `requestAnimationFrame` ticks for compositing to settle.
   - Force an explicit opaque `background` on `html, body` matching your base brand ground (never transparent or unset default white).
   - Keep outgoing and incoming scenes mounted with `>= 1` overlapping frame across every cut so no frame is ever uncovered.
3. **Locked `ffmpeg` export command** (saves you from color shifts, `-shortest` truncation, missing keyframes, and gray social previews):
   ```bash
   ffmpeg -y -framerate 30 -start_number 0 -i frames/%04d.png \
     -i audio.wav \
     -filter_complex "[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1[v];[1:a]apad,atrim=0:18,asetpts=PTS-STARTPTS[a]" \
     -map "[v]" -map "[a]" \
     -frames:v 540 \
     -c:v libx264 -profile:v high -level 4.1 -crf 18 -preset slow \
     -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv \
     -g 60 -keyint_min 60 -sc_threshold 0 \
     -c:a aac -b:a 192k -ar 48000 \
     -movflags +faststart \
     release.mp4
   ```
   - `scale=out_color_matrix=bt709:out_range=tv` ensures RGB PNGs are actually *converted* to BT.709 (merely tagging `-colorspace bt709` leaves ffmpeg's default BT.601 conversion and shifts brand colors).
   - `apad,atrim=0:18` pads short audio with silence and caps it exactly at `18.0s`, while `-frames:v 540` pins the video stream—eliminating `-shortest` cutoffs.
   - Omit `-i audio.wav`, the `[1:a]...` chain, and `-map "[a]"` / `-c:a ...` for silent exports.
   - Ensure `width` and `height` are even integers (required for `yuv420p`).

---

### 4. Stage 1: Pre-Render QA (HTML/CSS/SVG + Raw PNGs)

Run automatically **before** invoking `ffmpeg`. Fail fast so you don't waste cycles encoding broken frames.

**A. In-browser DOM & timeline audit (once per render, in Playwright/Puppeteer):**
- **Zero errors:** Fail on any `pageerror`, `console.error`, failed network request (`status >= 400`), or missing custom font (`document.fonts` status not `loaded`).
- **End-card budget:** Iterate `document.getAnimations()` (plus any SMIL/SVG timings) and verify `delay + duration <= (end_card_settle_frame / fps) * 1000`. That guarantees a minimum **1.5s readable hold** (`495..539` at 30 fps) before cutoff.
- **No uncovered cut frames:** Step to `cut - 1`, `cut`, `cut + 1` for every entry in `scene_cuts` and assert at least one opaque visible scene layer covers the viewport (`opacity > 0.99` on background or full-bleed parent).
- **Frame `0` / poster readiness:** At `frame = 0` (and `poster_frame` if different), assert the headline/primary visual element is visible (`opacity === 1`, bounding box non-zero inside viewport).

**B. Raw PNG sequence assertions (before encoding):**
- Exact file count `== 540` (`0000.png`–`0539.png`), zero missing indices, zero 0-byte files.
- All frames share identical dimensions (`1920x1080`) and have no transparent background pixels leaking through.
- **Thumbnail frame sanity (RGB `0–255`):** Check `frames/0000.png` luma standard deviation (e.g., reject if `stddev < 12` or `p90 - p10 < 20`) so a blank gray/black/white opener fails immediately.
- **Optional cheap white-gap check for light-mode designs:** If your brand canvas is already bright (say `~240`), a white gap won't jump far in brightness. Briefly check per-frame unique color count or byte size—a blank solid white frame collapses dramatically in compressed PNG size and color count compared to its neighbors.

---

### 5. Stage 2: Post-Export QA (On the Decoded MP4 Only)

Never trust source PNGs to vouch for the shipped MP4. Run these checks against `release.mp4` itself.

#### A. Container, stream & frame-count contract (`ffprobe`)
```bash
ffprobe -v error -select_streams v:0 -count_frames \
  -show_entries stream=codec_name,profile,pix_fmt,width,height,sample_aspect_ratio,r_frame_rate,avg_frame_rate,color_space,color_primaries,color_transfer,color_range,nb_read_frames,duration \
  -of default=noprint_wrappers=1 release.mp4

ffprobe -v trace release.mp4 2>&1 | grep -E "type:'(moov|mdat)' parent:'root'" | head -n 2
```
Pass criteria:
- `codec_name=h264`, `pix_fmt=yuv420p`, `sample_aspect_ratio=1:1`, even `width`/`height`
- `color_space`, `color_primaries`, `color_transfer` all `bt709`, `color_range=tv`
- `r_frame_rate == avg_frame_rate == 30/1` (constant frame rate, not VFR)
- `nb_read_frames == 540` (exact count from decoding, not container metadata)
- `moov` line appears **before** `mdat` (`+faststart` confirmed)
- If audio is present, check `select_streams a:0`: `codec_name=aac`, `sample_rate=48000`, duration within `±0.05s` of `18.0s`, and optionally verify loudness with `-af ebur128` (target roughly `-16` to `-14 LUFS`, true peak `<= -1 dBTP`).

#### B. Decoded-frame signal checks (`ffmpeg` `signalstats`)
```bash
ffmpeg -v error -i release.mp4 \
  -vf "signalstats,metadata=print:file=qa/stats.txt" \
  -f null -
```
*Note: `yuv420p` TV-range luma spans `16` (black) to `235` (white), not `0–255`. Calibrate thresholds accordingly.*

Parse `qa/stats.txt` (tiny file, ~540 entries) with a short Node/Python script:
1. **Flash / glitch detector (catches 1-frame and 2-frame flashes):**
   - For every frame `i` not in `allowed_flash_frames`, flag if `YAVG[i]` jumps sharply from *both* neighbors (e.g., `YAVG[i] - YAVG[i-1] >= 40` **and** `YAVG[i] - YAVG[i+1] >= 40`, or a bright spike `YHIGH[i] >= 225` where neighbors are `< 200`). Legitimate hard cuts from dark to light are *step* changes (`YAVG[i] ≈ YAVG[i+1]`), so they won't false-positive.
   - Also flag 2-frame excursions where `max(YAVG[i], YAVG[i+1])` spikes `>= 40` above both `YAVG[i-1]` and `YAVG[i+2]` while `|YAVG[i+2] - YAVG[i-1]| < 25`.
   - For light-mode videos, also flag any frame where `YHIGH[i] - YLOW[i] < 10` (nearly flat frame) while both neighbors have `YHIGH - YLOW >= 25`.
2. **End-card settle check (catches mid-fade cutoffs):**
   - Verify the last `1.0s` (frames `510..539`) has `YDIF < 0.5` on every frame (fully settled, nothing still fading in or cut off mid-fade out), **and** confirm `frame 539` is not blank (`YHIGH - YLOW >= 20`).
   - *If your end card has a subtle looping CTA pulse*, crop the check to the final headline/text bounding box instead of the whole frame.
3. **Thumbnail candidate & keyframe check:**
   - Extract `frame 0`, `frame 15` (`0.5s`), `frame 30` (`1.0s`), and the explicit poster image directly from `release.mp4`:
     ```bash
     ffmpeg -v error -i release.mp4 -vf "select='eq(n,0)+eq(n,15)+eq(n,30)+eq(n,539)'" \
       -fps_mode passthrough qa/spot_%02d.png
     ffmpeg -v error -i release.mp4 -vf "select='eq(n,0)'" -frames:v 1 -q:v 2 qa/poster.jpg
     ```
     *(Swap `eq(n,0)` for `poster_frame` if your best hero frame is slightly later—and note that some platforms still grab frame `0` if you don't upload `poster.jpg`, so check frame `0` regardless.)*
   - Reject `qa/spot_00.png` (frame `0`) and `qa/poster.jpg` if `YHIGH - YLOW < 20` or RGB luma `stddev < 12` (catches flat gray/solid placeholders). Also ensure `qa/poster.jpg` is `< 2 MB` and matches the video aspect ratio.

#### C. Auto-generated `qa/contact-sheet.png`
Use Playwright/HTML (already in your stack—avoids depending on ffmpeg's `drawtext`/`libfreetype` build) or Pillow to stitch **decoded frames extracted from `release.mp4`** into one labeled image with three rows:
- **Row 1 — Thumbnail candidates:** frames `0`, `1`, `15` (`0.5s`), `30` (`1.0s`), and `poster_frame`
- **Row 2 — Every scene boundary:** `cut - 2`, `cut - 1`, `cut`, `cut + 1`, `cut + 2` for each cut in `scene_cuts`
- **Row 3 — End-card hold & tail:** `end_card_settle_frame`, `N - 30`, `N - 15`, `N - 5`, `N - 2`, `N - 1`

This lets a human spot a 1-frame flash, a half-faded last line, or a weak thumbnail in **~10 seconds** without scrubbing a timeline.

---

### 6. Three-Person Release Checklist (Every Week)

| Owner | Time | Opens | Gate (must be green before handoff) |
| --- | --- | --- | --- |
| **1. Builder** | ~5 min *(mostly automated)* | Terminal + `qa/report.json` | Runs single command (`pre-render QA → capture → encode → post-export QA`). Fixes any red check before pinging anyone. |
| **2. Reviewer** *(second teammate, never live preview)* | ~2 min | `release.mp4`, `qa/contact-sheet.png`, `qa/poster.jpg` | Watches `release.mp4` once **with sound** and once **muted** (readability/captions). Scans all 3 rows of `contact-sheet.png`: clean cuts, fully settled end card, sharp non-gray opener/poster. |
| **3. Publisher** *(third teammate or builder)* | ~2 min | Target social platforms | Uploads `release.mp4` **plus explicit `poster.jpg`** wherever supported. Runs a private smoke test first (Slack/Discord self-DM, draft post, or platform previewer) to confirm thumbnail is non-gray, uncropped, and plays smoothly before publishing publicly. |

*Roles rotate freely when someone is out; the only hard rule is that Reviewer ≠ Builder and Reviewer never signs off from the browser preview.*

---

### 7. One-Time Calibration (Before Next Week's Release)

Run your new Stage 2 script once against the **two previously shipped broken MP4s** and confirm it fails red on all three defects:
1. White flash flagged in `stats.txt` (and visible in Row 2 of `contact-sheet.png`).
2. Clipped end card caught by `YDIF` stillness check (and visible in Row 3).
3. Blank gray thumbnail caught by Frame `0` `YHIGH - YLOW` / `stddev` check (and visible in Row 1).

Once both bad files fail red and one known-good export passes green, lock the thresholds and keep those two bad clips in a tiny `qa/fixtures/` folder so future tweaks to your QA script can't silently stop catching them.
