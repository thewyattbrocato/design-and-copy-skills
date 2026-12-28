*Assumptions: 30 fps (`540` frames for 18.0 s, indices `0–539`), muted-first social delivery, and a clean restrained tone. Swap `30` for `60` if a clip relies on fast scrolling or heavy cursor motion.*

### Why live preview hid all three bugs

| Shipped MP4 defect | Why live browser preview hid it | Fix + gate that catches it |
|---|---|---|
| **1-frame white flash between scenes** | Display refresh / `requestAnimationFrame` hides or blends a single 16–33 ms gap; headless capture freezes the exact empty frame | Integer frame boundaries (`[start, end)`), persistent full-bleed background layer, no symmetric cross-fade opacity valley; inspect `cut - 1`, `cut`, `cut + 1` + per-frame `YDIF`/`YAVG` |
| **End card cut off mid-fade** | Preview can keep running past `18.0 s` or ignore audio length; headless capture stops strictly at frame `539` and ffmpeg `-shortest` can trim early | Settle final line opaque `1.5–3.0 s` (`45–90` frames) before `539`, pad/match audio instead of `-shortest`; verify `nb_read_frames`, duration, end-hold `YDIF ≈ 0`, and frame `539` |
| **Blank gray social thumbnail** | Preview shows settled DOM after fonts/CSS delays load; social crawlers grab frame `0` (or an unstyled/mid-fade keyframe) | Await fonts/images before frame `0`, put a fully composed resting frame at `f0`, export `poster.png`, encode `yuv420p`; inspect actual MP4 frame `0` + draft social embed |

---

### Stage 1: Pre-render QA (before headless capture starts)

#### 1. Lock an integer-frame shot sheet
Snap every cut, keyframe, and hold to exact integer frames (`frame / fps`), never decimal seconds that round differently between JS/CSS and ffmpeg. Example 18.0 s / 5-beat grid (`540` frames):

| Beat | Frames (s) | Role | Hold rule |
|---|---|---|---|
| 1. Hook / opener | `0–89` (3.0 s) | Already composed at `f0` (thumbnail-safe) | Resting frame at `f0`; readable muted |
| 2. Change 1 | `90–209` (4.0 s) | Entrance → still hold → exit/handoff | Entrance + exit never count as read time |
| 3. Change 2 | `210–329` (4.0 s) | Entrance → still hold → exit/handoff | One primary focal action; no idle wobble |
| 4. Outcome / proof | `330–449` (4.0 s) | Entrance → still hold | Keep text contrast high over any UI |
| 5. End card / CTA | `450–539` (3.0 s) | Settle by `f467`, **zero fade-out** | **`72` frames (2.4 s) pure still hold** `468–539` |

*Sum:* `90 + 120 + 120 + 120 + 90 = 540` frames. Seam frames: `90`, `210`, `330`, `450`. Check directions in a quick transition ledger before coding (consistent axis/momentum for linked steps, or deliberate hard cut snapped to the grid).

#### 2. Harden the HTML/CSS/SVG scene shell
- **Persistent stage ground:** Render a solid, full-bleed background element beneath all scenes for frames `0–539` so no DOM swap can fall through to browser default white or transparent black.
- **No gap frames or opacity valleys:** Drive visibility from deterministic half-open ranges (`start <= frame && frame < end`) with contiguous sums (`prevEnd === nextStart`). For cross-fades between opaque scenes, hold the outgoing scene at `100%` underneath while the incoming scene fades `0% → 100%` on top (or overlap wrappers by 1 frame at the seam).
- **Deterministic asset readiness:** Bundle fonts, images, and SVGs locally—no live network fetches during capture. Before capturing `f0`, await `document.fonts.ready`, image `.decode()`, and SVG render completion; seek animations explicitly by frame index rather than wall-clock timers or CSS `animation-delay`.
- **End-hold & audio contract:** Land the final line at `opacity: 1` no later than `totalFrames - 45` (1.5 s minimum; `totalFrames - 90` for 3 s). If muxing audio, avoid `-shortest` when audio is shorter than `18.0 s`—pad or trim audio explicitly to match `18.000 s`.
- **Safety & muted-first checks:**
  - Keep luminance/color changes strictly under **3 flashes per second** (space hard cuts well above `0.35 s`; extra caution on saturated red).
  - Put every essential release claim in concise on-screen text (with scrims/plates over busy UI), plus captions/transcript if voiceover carries meaning.
  - Pair any web embed with a static `prefers-reduced-motion: reduce` fallback and pause/stop controls if a clip auto-plays/loops past ~5 s.

#### 3. Automated pre-render gate (fail fast before ffmpeg)
Run in the capture script and abort on any failure:
1. All scene ranges are integers, contiguous (`0` → `540`), with zero gaps.
2. `endCardSettledFrame <= totalFrames - 45` (no trailing fade-out across final frame).
3. `document.fonts` reports loaded, all `<img>` elements decoded (`complete && naturalWidth > 0`), zero console/page errors.
4. Captured PNG/frame count equals **exactly `540`**.

---

### Stage 2: Post-export QA (run on `release.mp4`, never the preview)

#### 1. Automated container & signal check
Verify frame count, exact duration, stream parity, and social-safe `yuv420p` encoding:

```bash
ffprobe -v error -select_streams v:0 \
  -count_frames -show_entries stream=r_frame_rate,nb_read_frames,duration,pix_fmt,width,height \
  -of default=noprint_wrappers=1 release.mp4

ffprobe -v error -select_streams a:0 \
  -show_entries stream=duration \
  -of default=noprint_wrappers=1 release.mp4
```

*Pass criteria:* `r_frame_rate=30/1`, `nb_read_frames=540`, `duration=18.000000` (allow rounding tolerance only at microsecond level), `pix_fmt=yuv420p`, expected dimensions, and audio either absent or `>= 18.0 s`.

Then run a ~1-second luminance scan to catch flashes, blank `f0`, and unfinished end-card motion numerically:

```bash
ffmpeg -hide_banner -i release.mp4 \
  -vf "signalstats,metadata=mode=print:file=luma.txt" \
  -f null -
```

Parse `lavfi.signalstats.YAVG`, `YMIN`, `YMAX`, and `YDIF` per frame in a tiny script (note: TV-range `yuv420p` uses `16–235` luma):
- **Frame 0 non-blank:** Fail if `YMAX - YMIN` is near zero (flat gray/black/white canvas).
- **1-frame seam flash:** Flag any single frame where `YAVG` jumps sharply relative to both `f - 1` and `f + 1` (or consecutive high `YDIF` spikes spanning 1 frame). Also fail any rolling 30-frame window with more than 3 large luminance alternations.
- **End-hold lock:** Assert `YDIF ≈ 0` across the final hold (`f468–f539`). Any non-zero drift means a fade or animation is still running or clipped.

#### 2. Extract contact sheet & poster from the final MP4
Replace the seam indices below with your release's actual cut frames. Note `drawtext` sits **before** `select` so burned-in frame numbers reflect the original MP4 frame indices (not `0–19`):

```bash
ffmpeg -hide_banner -i release.mp4 \
  -vf "drawtext=text='f%{frame_num} (%{pts\:hms})':x=12:y=12:fontsize=24:fontcolor=white:box=1:boxcolor=black@0.75,select='eq(n,0)+eq(n,89)+eq(n,90)+eq(n,91)+eq(n,96)+eq(n,150)+eq(n,209)+eq(n,210)+eq(n,211)+eq(n,216)+eq(n,270)+eq(n,329)+eq(n,330)+eq(n,331)+eq(n,390)+eq(n,449)+eq(n,450)+eq(n,451)+eq(n,468)+eq(n,539)',scale=480:-1,tile=5x4" \
  -fps_mode vfr -frames:v 1 contact-sheet.png

ffmpeg -hide_banner -i release.mp4 \
  -vf "select='eq(n,0)'" -fps_mode vfr -frames:v 1 poster.png
```

*(On FFmpeg older than 5.1, replace `-fps_mode vfr` with `-vsync 0`. If your build lacks `libfreetype`, drop `drawtext` and read the `5×4` tiles left-to-right in the frame order above. Change `eq(n,0)` for `poster.png` to e.g. `eq(n,468)` if you prefer the end card/hero frame as an uploaded custom poster while still keeping `f0` non-blank.)*

#### 3. Two-minute human sign-off (on `contact-sheet.png` + `release.mp4`)
- **Frame 0 & `poster.png`:** Informative, brand-styled, fonts loaded, zero blank/gray or mid-fade state.
- **Cut seams (`cut - 1`, `cut`, `cut + 1`):** No 1-frame white/black flash, no unintended opacity dip, consistent eye-trace/direction.
- **Mid-motion frames (`f96`, `f216`):** No clipped layers, broken SVG masks, or smeared UI text.
- **Mid-hold frames (`f150`, `f270`, `f390`):** Clean contrast and safe margins for social platform UI overlays (especially mobile/vertical crops); no background wobble behind text.
- **End-hold start & final frame (`f468`, `f539`):** Final line complete, aligned, and fully opaque in both frames.
- **One muted 1× playback pass:** Watch `release.mp4` muted start-to-finish, reading every on-screen phrase aloud inside its still hold. Verify zero flashing/jitter.
- **Embed dry run:** Upload/paste into one private test surface (e.g., Slack DM or draft post) to confirm the rendered thumbnail matches `poster.png` / `f0` before publishing.

---

### Weekly 3-person release workflow (~10 minutes per release)

| Role | Owner | What they do | Ship blocker |
|---|---|---|---|
| **Builder** | Video/changelog author | Locks integer shot sheet, runs pre-render assertions + ffmpeg export, commits `release.mp4`, `poster.png`, `contact-sheet.png`, `luma.txt` | Missing artifacts or failed script exit code |
| **Automated Gate** | Single `make qa` / npm script | Runs Stage 1 assertions, `ffprobe`, `signalstats` check, and generates `contact-sheet.png` + `poster.png` | Any non-zero exit |
| **Reviewer** | Second teammate (never the Builder) | Checks `contact-sheet.png`, runs the muted 1× watch of `release.mp4`, tests thumbnail in a private draft, approves PR/release note | Unchecked box or any seam/hold/thumbnail defect |

*Third teammate stays free as rotating backup/publisher.* Attach `contact-sheet.png` directly to the weekly release ticket so approving a clip never depends on anyone opening a live preview—and if a build fails Stage 2, fix the timing/ground/encoding root cause rather than re-exporting blindly.
