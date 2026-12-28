*Assumptions: 30 fps frame grid (`18.0 s = 540` exact integer frames, `0–539`), muted-first social delivery. If you render at 60 fps, double every frame index.*

## Why Your Three Bugs Slip Past Live Preview

| Export bug | Typical headless-browser → `ffmpeg` cause | Gate that catches it |
|---|---|---|
| **1-frame white flash at cut** | Fractional cut time (rounding gap between outgoing end and incoming start), zero-opacity overlap valley during a crossfade, or unmounted DOM exposing default white `body` before repaint | Pre-render stage/grid check + post-export `cut - 1 / cut / cut + 1` check + `signalstats` luma spike scan |
| **Clipped end card (mid-fade)** | Browser preview lets the final frame sit after `18 s`, while capture hard-stops at frame `539` (or mismatched `-framerate`/`-r`/`-t` trims the tail), and no opaque end-hold buffer was budgeted | Pre-render end-hold math (`settled` by `f465–f495`) + `ffprobe` frame-count check + `f539` inspection |
| **Blank gray social thumbnail** | Social scrapers grab frame `0` (or an early keyframe) while frame `0` is still fading in from empty/transparent, waiting on fonts/SVGs, or encoding unflattened alpha to gray in YUV | Pre-render ready-gate & non-blank frame `0` + dedicated `poster.png` + `f0` inspection |

---

## Stage 1: Pre-Render QA (Before Capturing Frames)

Lock these in code and config so the same three regressions cannot reach `ffmpeg`.

### 1. Shot-sheet & frame-grid lock
- **Integer frames only:** Express every cut, entrance, hold, and exit as integer frame numbers (`frame / 30`), never decimal seconds. Verify beat durations sum to **exactly `540`** (frame indices `0–539`).
- **End-hold buffer:** Budget **1.5–2.5 s (`45–75` frames)** where the end card sits **100% opaque and completely still** before frame `539` (e.g., final line settles by `f480` / `16.0 s`, holding `f480–f539`). Never count an exit fade toward reading time.
- **No competing fade-outs:** Confirm each beat includes `entrance + clean still hold + exit`, and pause any idle floating/pulsing behind readable text during holds.
- **Transition ledger:** Before rendering, fill one row per seam to prevent accidental direction reversals and opacity valleys:

| Seam (frame) | Outgoing action & vector | Cut type | Incoming action & vector | Ground / anchor |
|---|---|---|---|---|
| Beat 1 → 2 (`f120`) | Accelerates up (`-y`), exits mid-curve | Velocity match or straight cut | Enters up (`-y`) to hold | Locked stage bg |
| Beat 2 → 3 (`f270`) | Pill/card holds position | Match cut | Morphs into next container | Shared X/Y anchor |
| Beat 3 → 4 (`f420`) | Clears or holds steady | Hard cut (no fade gap) | End card settles by `f480`, holds to `f539` | Locked stage bg |

### 2. Persistent stage & seam rules
- **Locked full-bleed background:** Render a solid opaque background layer on `html, body, #stage` covering frames `0–539` beneath every scene wrapper. Transparent canvases or default white `body` backgrounds must never be reachable on any frame.
- **No zero-opacity overlap valleys:** When cross-dissolving two opaque scenes, keep the outgoing scene at **`opacity: 1` underneath** while the incoming scene fades `0 → 1` on top (or overlap wrappers by 1 frame on hard cuts). Fading both simultaneously dips combined opacity at the midpoint and flashes the ground behind them.

### 3. Deterministic headless-capture readiness
- **Wait before frame `0`:** Gate capture on `await document.fonts.ready`, every `<img>.decode()`, and all inline/external SVGs loaded. Bundle local fonts and assets—no live network fetches during capture.
- **Frame-stepped timeline, not wall-clock:** Drive animations deterministically from frame index `f` (`t = f / 30`) rather than `requestAnimationFrame` or real-time CSS transitions. Capture exactly `f = 0` through `f = 539` (`540` frames total).
- **Wait for compositor paint on scene swaps:** After updating state to frame `f` (especially across cuts or SVG swaps), wait for paint settle (e.g., two `requestAnimationFrame` ticks) before screenshotting.

### 4. Frame `0`, safety, and silent-first checks
- **Informative frame `0`:** Start directly on a composed, legible visual (zero fade-in from blank, gray, black, or unstyled text). Also design one settled frame to double as a crisp `poster.png` (and keep it on hand as the static fallback if embedded on a site with `prefers-reduced-motion: reduce`).
- **Silent-first text:** Every changelog claim, feature name, and CTA must read cleanly muted on mobile-sized screens, with comfortable contrast scrims and safe margins. Include captions + transcript if voiceover carries meaning.
- **Flash safety (WCAG 2.3.1 / ITU-R BT.1702 ceiling):** Keep luminance/color transitions strictly below **3 flashes per second**, avoid large high-contrast full-frame strobes, and treat saturated red transitions with extra caution.
- **Web playback control:** If this 18 s video auto-plays or loops on a docs/changelog page (> ~5 s), include a visible pause/stop control.

### 5. `ffmpeg` export guardrails
- Match input and output frame rate explicitly (`-framerate 30` and `-r 30`), start at `-start_number 0`, flatten frames onto an opaque background (no dangling alpha channel), and avoid `-t` or `-shortest` truncating frame `539`:

```bash
ffmpeg -y -framerate 30 -start_number 0 -i frames/f%04d.png \
  -c:v libx264 -r 30 -pix_fmt yuv420p -movflags +faststart \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  release.mp4
```

---

## Stage 2: Post-Export QA (On the Final Shipped MP4 Only)

Never sign off on the browser preview or intermediate PNGs. Run this sequence directly on `release.mp4`.

### Step A: Automated checks (~15 seconds, scriptable)

1. **Stream & exact frame-count check (`ffprobe`):**
   ```bash
   ffprobe -v error -count_frames -select_streams v:0 \
     -show_entries stream=codec_name,width,height,pix_fmt,r_frame_rate,avg_frame_rate,nb_read_frames,duration \
     -of default=noprint_wrappers=1 release.mp4
   ```
   **Pass criteria:** `nb_read_frames=540`, `duration=18.000000` (exact to frame grid), `r_frame_rate=30/1`, `avg_frame_rate=30/1`, `pix_fmt=yuv420p`.

2. **1-frame flash / spike scan (`signalstats`):**
   ```bash
   ffmpeg -i release.mp4 \
     -vf "signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=luma.txt" \
     -f null -
   ```
   Check `luma.txt` (0–255 average frame luma) with a quick threshold script:
   - **Flag any single-frame spike:** frame `n` jumps sharply from both `n - 1` and `n + 1` (e.g., `|Y[n] - Y[n-1]| > 40` and `|Y[n] - Y[n+1]| > 40`) → catches 1-frame white/black flashes even between unlogged cuts.
   - **Flag blank frame `0`:** `YAVG[0]` unexpectedly flat/mid-gray or drastically different from `f15` without an intentional intro design.
   - **Flag strobe risk:** more than 3 large luminance reversals in any 30-frame (1-second) window.

3. **Extract frame-exact contact sheet** (example for cuts at `f120`, `f270`, `f420` — swap in your shot sheet's cut frames):
   ```bash
   ffmpeg -y -i release.mp4 \
     -vf "drawtext=text='f%{n}':x=12:y=12:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.75,select='eq(n\,0)+eq(n\,60)+eq(n\,119)+eq(n\,120)+eq(n\,121)+eq(n\,126)+eq(n\,195)+eq(n\,269)+eq(n\,270)+eq(n\,271)+eq(n\,345)+eq(n\,419)+eq(n\,420)+eq(n\,421)+eq(n\,495)+eq(n\,539)',scale=480:-1,tile=4x4:padding=8:color=0x222222" \
     -fps_mode vfr -frames:v 1 qa_contact_sheet.png
   ```
   *(If your `ffmpeg` build lacks `libfreetype`, omit `drawtext=...,` and read the 4×4 grid left-to-right, top-to-bottom in the exact order listed above.)*

   This 16-tile sheet puts every failure mode in one image:
   - **Row 1:** `f0` (thumbnail/opening), `f60` (Beat 1 hold), `f119 / f120` (Cut 1 − 1, Cut 1)
   - **Row 2:** `f121` (Cut 1 + 1), `f126` (Beat 2 mid-motion), `f195` (Beat 2 hold), `f269` (Cut 2 − 1)
   - **Row 3:** `f270 / f271` (Cut 2, Cut 2 + 1), `f345` (Beat 3 hold), `f419` (Cut 3 − 1)
   - **Row 4:** `f420 / f421` (Cut 3, Cut 3 + 1), `f495` (end-card mid-hold), `f539` (final frame)

4. **Generate the dedicated social poster still:**
   ```bash
   ffmpeg -y -i release.mp4 -vf "select='eq(n\,495)'" -frames:v 1 poster.png
   ```
   *(Or use `eq(n\,0)` if frame `0` is your designed cover—either way, verify both `f0` and `poster.png` are clean.)*

### Step B: Human inspection (~2 minutes)

- **Inspect `qa_contact_sheet.png`:**
  - `f0` and `poster.png`: styled, sharp, fonts loaded, zero gray/black/white void.
  - Every `cut - 1 / cut / cut + 1` triad: zero 1-frame white/black flash, zero opacity dip, direction and anchor continuity intact.
  - Mid-motion (`f126`, etc.): no clipped layers, broken SVG masks, or smeared UI text.
  - Mid-hold (`f60`, `f195`, `f345`, `f495`): crisp contrast, clean safe margins, no distracting background wobble.
  - `f539` vs. `f495`: visually identical **fully opaque** end card (nothing mid-fade or cropped).
- **One muted 1× playback pass:** Watch `release.mp4` once start-to-finish with sound **off**. Read every on-screen phrase aloud comfortably during its hold—if you get cut off, shorten the copy or extend the hold. Watch for jitter or strobing.
- **Social thumbnail dry run:** Upload `poster.png` explicitly wherever the platform supports custom covers. For feeds that auto-scrape frames, paste the link/video into a private Slack DM or draft post to verify the rendered thumbnail before publishing.

---

## Weekly 3-Person Team Workflow (~5 Min Human Time)

Split ownership so one pair of eyes never both renders and approves the same file:

1. **Person 1 — Author / Motion (Pre-render):** Locks the shot sheet to `540` integer frames, fills the transition ledger, confirms `f480–f539` end hold and non-blank `f0`.
2. **Person 2 — Pipeline Owner (Render + Automated Gate):** Runs headless capture → `ffmpeg` → `ffprobe` → `luma.txt` spike check → `qa_contact_sheet.png` + `poster.png`. Drops the MP4, contact sheet, poster, and `ffprobe` summary in the release thread. (Automate this in one npm/Makefile target so it takes one command.)
3. **Person 3 — Release Reviewer (Human Gate + Publish):** Does the 2-minute contact-sheet + muted 1× playback review and private draft thumbnail check, then signs off or kicks it back.

**Stop-ship blockers (fix before posting, leaving the working timeline intact):**
- Any `nb_read_frames ≠ 540` or `pix_fmt ≠ yuv420p`
- Any 1-frame flash/dip in `luma.txt` or `cut ± 1`
- `f539` not identical in opacity/layout to the settled end-card hold
- Blank, gray, or unstyled `f0` / `poster.png`
- Any >3 flashes/sec violation or unreadable muted title

---

## Copy-Paste Weekly Release Sign-Off

```markdown
### Changelog Video QA — vX.Y.Z (`release.mp4`)
- [ ] Pre-render: shot sheet locked to 540 integer frames (30 fps), cuts at f___ / f___ / f___
- [ ] Pre-render: solid full-bleed stage background active f0–f539; no simultaneous crossfade dip
- [ ] Pre-render: fonts/SVGs/images awaited before f0; deterministic frame-stepped capture
- [ ] Automated: `ffprobe` shows `nb_read_frames=540`, `duration=18.000000`, `30/1`, `yuv420p`
- [ ] Automated: `signalstats` luma scan clean (no 1-frame spike, <3 flashes/sec)
- [ ] Sheet: `f0` & `poster.png` crisp, styled, non-blank (static fallback saved)
- [ ] Sheet: every `cut-1 / cut / cut+1` clean (no flash, no broken mask, axis consistent)
- [ ] Sheet: `f495` and `f539` match at 100% opacity (end card settled 1.5–2.5 s)
- [ ] Playback: 1× muted watch passed; every title readable aloud during holds
- [ ] Social: custom `poster.png` uploaded / private draft thumbnail verified
- [ ] Web embed (if used): pause control (>5 s) + `prefers-reduced-motion` still wired
Reviewer: @___  |  Status: SHIP / HOLD (reason: ___)
```
