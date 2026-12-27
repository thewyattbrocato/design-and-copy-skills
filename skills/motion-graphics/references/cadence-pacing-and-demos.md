# Cadence, pacing, motion blur, and product demos

Load this when choosing frame rate, animation cadence, shutter-angle motion blur, beat pacing, or choreographing cursor and camera movement for software walkthroughs. All figures are starting baselines to test visually.

## Frame rate and cadence (ones vs. twos)

| Deliverable type | Starting fps & cadence | Why | Trade-offs to watch |
|---|---|---|---|
| **Software UI walkthrough / dense text / smooth cursor** | **60 fps on ones** (or **30 fps on ones** when file size is tight) | Smooth pointer arcs, crisp small labels, clean scrolling with minimal judder | Larger file sizes and double render work at 60 fps; 30 fps is a solid middle ground for web/social |
| **General web launch promo / explainer** | **30 fps on ones** | Clean balance of crisp vector motion, smooth playback across browsers/feeds, modest file size | Very fast horizontal pans need controlled speed or light motion blur to avoid stepping |
| **Cinematic brand reel / title sequence** | **24 fps on ones** | Film cadence with natural texture and slightly richer blur feel | Slow linear pans and fine UI grids can judder at 24 fps; avoid for tiny interface text |
| **Hand-illustrated / tactile craft vignette** | **24 fps animated on twos** (effective 12 poses/sec, mixing ones only for fast arcs) | Preserves organic hand-crafted texture and deliberate charm | Keep camera pans matched to the cadence or subtle; mixing smooth 60 fps digital slides with 12 fps illustration looks pasted-on |

Snap every cut, hold, and keyframe to exact integer frames of the chosen fps, and keep one consistent timeline frame rate across the entire export.

## Motion blur and shutter angle

The classic **180-degree shutter baseline** exposes each frame for half its duration (equivalent to 1/48 s at 24 fps, 1/60 s at 30 fps, 1/120 s at 60 fps), blending fast moves so they do not strobe or step.

- **Turn motion blur on (about 180° baseline)** for fast positional sweeps, energetic transitions, and brisk camera pushes where stepping would look jarring.
- **Keep motion blur off or minimal (0° to ~90°)** for slow UI screens, small interface labels, pricing tables, and deliberate stylized animation on twos (where clean graphic silhouettes or intentional hand-drawn smear frames read better than synthetic blur).
- **Wider shutter (> 180°)** only for deliberate dreamy or heavy smear aesthetics; never on readable typography.

## Beat pacing, holds, and audio-visual sync

- **Four-part beat arc:** Scale *setup / anticipation → core action → reaction / confirmation → readable hold* to fit the clip, whether a 3-second highlight or a 45-second explainer.
- **Hold budget rule:** Total beat duration = entrance + **clean still hold** + exit. Never count an entrance wipe or exit fade toward reading time. As a quick check, read every on-screen phrase aloud once at a natural pace during the still hold—if you run out of frames before finishing, extend the hold or cut words.
- **Purposeful stillness:** Holding still for roughly 0.4 to 1.0 seconds right before a climax or hero reveal creates contrast that makes the next move feel faster and cleaner than nonstop motion.
- **Audio sync (when sound exists):** Land visual impacts and cuts right on (or 1 frame ahead of) audio transients rather than visibly late, while keeping the entire story self-sufficient with sound muted.

## Product-demo and pointer choreography

Raw full-screen recordings rarely read well on mobile feeds or embedded players. Stage or re-choreograph demos like a deliberate camera shoot:

1. **Source resolution headroom:** Capture or render UI at roughly 2x target resolution (for example Retina/4K source for a 1080p export) so zoomed-in interface text stays razor sharp.
2. **Orientation dwell:** Hold on a newly revealed screen for roughly 0.8 to 1.5 seconds before moving the cursor so viewers register the layout before action begins.
3. **Curved, eased pointer paths:** Move the cursor along gentle arcs with natural ease-out or ease-in-out rather than robotic straight linear jumps. Enlarge the cursor roughly 1.5x to 2x (with subtle contrast shadow or ring) so it tracks clearly on phones.
4. **Pre-click hover and tactile press:** Dwell briefly on the target control (roughly 4 to 10 frames / 130 to 330 ms) to trigger its hover state, then animate a crisp click press (brief scale compression to ~85–90% over 3 to 5 frames and/or subtle expanding ring) synced with the UI state change.
5. **Contextual camera zoom:** Push smoothly into the active control or form region (leaving comfortable visual margin around it—never cropping tight to the edge) so labels read effortlessly on mobile. Pan smoothly to adjacent related controls or zoom back out cleanly before major screen switches.
6. **Compressed, clean typing:** Never play sluggish real-time typing or typos. Replace with crisp synthetic or speed-ramped typing (roughly 2 to 4 frames per character at 30 fps, or ~4x–8x speedup) so text fills briskly while remaining legible. Show clean shortcut badges briefly if a hotkey triggers the step.
7. **One focal action at a time:** Do not move the cursor, pan the camera, and pop a notification in opposite corners simultaneously.
8. **Generous result hold:** After the final confirmation or outcome appears, hold cleanly for roughly 1.5 to 3.0 seconds (scaled to runtime) so viewers actually absorb what changed before the video ends or loops.
