# Scrubbed media and performance

Load this when choosing a rendering medium for scroll-scrubbed visuals, fixing video scrub stutter or mobile tab crashes, or eliminating scroll-listener jank.

## Picking the right scrubbed medium

Use the lightest medium that delivers the visual change:

| Medium | Best fit | Main risk | Mobile and fallback posture |
|---|---|---|---|
| **DOM / SVG + CSS transforms** | Layered diagrams, callouts, masked cutaways, progress bars, typographic beats | Cannot show photorealistic 3D lighting changes | Runs natively on compositor; ideal default when artwork is vector or layered stills. |
| **`<canvas>` frame sequence (WebP/JPEG)** | Photorealistic rotations, hardware teardowns, crisp paused frames on exact details | Decoded RGBA bitmap memory grows fast if frames are too large or too numerous | Poster frame first; cap mobile resolution and frame count, or step down to 3–6 keyframe stills. |
| **All-intra / short-GOP `<video>`** | Long continuous photorealistic sequences where hardware decode saves RAM over bitmaps | Large file sizes, CDN byte-range/seek latency, mobile codec quirks | Strip audio, add `muted playsinline preload="auto"`, lower resolution/bitrate; fall back to stills on constrained devices. |
| **Standard play-button `<video>`** | Narrated demos, interviews, audio-bearing clips, continuous stories > ~5–8 s | Wrong if forced into scroll scrubbing | Native controls, clear poster frame, captions, no autoplay. |

## Why normal MP4 scrubbing stutters—and how to fix it

Standard web H.264/H.265 MP4 files use **inter-frame compression** with long **Groups of Pictures (GOP)**: only occasional frames are self-contained keyframes (**I-frames**), while intermediate **P-frames** and **B-frames** store differences relative to surrounding frames. When scroll code sets `video.currentTime` backward or to an arbitrary timestamp, the decoder must jump back to the preceding I-frame and decode every intervening frame before painting one frame—causing visible freezes, lag, and high CPU load.

When `<video>` scrubbing is truly the chosen path:
- **Re-encode with all-intra or very short GOP** (every frame an I-frame, or keyframes every few frames with no B-frames) so random and reverse seeks resolve immediately.
- **Strip the audio track completely** (`-an` during encoding) and include `muted` and `playsinline` attributes so browsers never block loading or trigger mobile fullscreen takeover.
- **Right-size resolution and frame rate.** Never ship a 4K stream for a viewport-sized stage; 720p–1080p desktop (and smaller on phones) at 24–30 fps keeps seek payload manageable.
- **Throttle and interpolate seeks safely.** Update `currentTime` inside `requestAnimationFrame` only when the target timestamp actually changed, and guard against calling seek while `readyState < 2` or while a seek is already in flight.

## Canvas frame-sequence memory and loading budgets

A browser decodes each loaded image into uncompressed RGBA pixels in memory regardless of how tiny the compressed PNG/WebP file is on disk:

`decoded bytes ≈ width × height × 4 × frame_count`

For example, 60 frames at `1280 × 720` consume roughly **220 MB** decoded; 150 frames at `1920 × 1080` consume over **1.2 GB**, which routinely forces mobile Safari and mid-range Android browsers to reload or crash the tab.

Keep sequences safe with concrete budgets (starting points):
- **Draw frame 0 immediately** as an ordinary `<img>` poster (or first canvas paint) so first contentful paint never waits for the sequence.
- **Use WebP or JPEG, never uncompressed PNG** unless alpha transparency is strictly required (and even then prefer lossy/compressed WebP with alpha).
- **Cap frame count and dimensions.** Roughly 30–90 frames sized to the rendered container (not 4K originals); serve smaller dimensions (e.g., `<= 720px` wide) or a stepped 4–6 still storyboard on mobile and cellular (`navigator.connection?.saveData`).
- **Avoid holding all decoded bitmaps in RAM at once on mobile.** Preload in priority waves (poster + coarse keyframe stride first, then fill in-between frames), use `createImageBitmap` with explicit `.close()` on evicted frames for long sequences, or drop to static beat images below a viewport/memory threshold.
- **Respect `devicePixelRatio` with a ceiling** (cap canvas backing scale around `1.5`–`2` max on phones) to avoid quadrupling pixel fill cost.

## Viewport stability and resize handling

- **Avoid `100vh` jump on mobile.** When mobile Safari or Chrome collapses and expands browser toolbars during scroll, `100vh` (or `100dvh` on a pinned stage) shifts element heights mid-beat, causing the sticky visual to jump and scroll-progress math to drift. Use `height: 100vh; height: 100svh;` on pinned stages so the stage stays locked to the stable small viewport height.
- **Preserve scroll position on resize.** Recompute section offsets via `ResizeObserver` (debounced) rather than polling layout metrics on every scroll tick, and avoid resetting the page's scroll position when orientation or viewport chrome changes.

## Main-thread hygiene

- **Animate compositor properties only:** `transform`, `opacity`, and `clip-path` (where composited). Never update `top`, `left`, `width`, `height`, or `margin` inside scroll or pointer handlers.
- **Never interleave layout reads and style writes in hot loops.** Reading `getBoundingClientRect()`, `offsetTop`, or `scrollHeight` on every `scroll` or `mousemove` event triggers synchronous layout thrashing. Cache geometry on load and resize, mark listeners `{ passive: true }`, and prefer CSS scroll-driven animations over JS scroll handlers whenever possible.
- **Clean up listeners and observers** when components unmount or when `prefers-reduced-motion` toggles on.
