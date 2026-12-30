**No—do not ship one file with bouncy 42px burned-in captions or rely on CSS `prefers-reduced-motion` to make baked video safe.** Your creative lead has the right instinct on *authoring* from one source, but *exporting* one file breaks legibility, framing, and accessibility on every surface.

---

### Why the Proposed Plan Fails

1. **CSS `prefers-reduced-motion` cannot touch burned-in pixels.**  
   `@media (prefers-reduced-motion: reduce)` only affects DOM/CSS styling (and JS source selection). Once bouncy captions or aggressive camera zooms are baked into MP4 frames, the browser receives opaque pixels—it cannot stop the bounce, pause/hide the text, resize it, or alter contrast.
2. **42px burned-in captions are ungrounded—and too small at 16 ft in daylight.**  
   A 75" 16:9 screen is **65.4" × 36.8"** (166 × 93 cm). Viewed from **16 ft (192")**, assuming cap height ≈ 70% of em size:
   - **If 1080p:** 42px = 1.43" em / **~1.00" cap height** → **17.9 arcmin** (marginal indoors, washes out in daylight glare and for low-vision/moving lobby visitors; bounce makes it worse).
   - **If 4K (2160p):** 42px = 0.72" em / **~0.50" cap height** → **9.0 arcmin** (barely above 20/40 acuity—unreadable across an atrium).
   - Standard public-viewing signage (~1" cap height per 10 ft → **1.6" cap height**, ~28.6 arcmin) requires **65–76px at 1080p** or **130–152px at 4K** (~6–7% of frame height).
3. **Burned-in captions break the website accessibility archive.**  
   Open captions are invisible to screen readers, Braille displays, search/indexing, and copy-paste; cannot be toggled off, resized, or restyled (WCAG 1.4.4 / 1.4.12); and leave blind/deaf-blind visitors without a text alternative or audio description (WCAG 1.2.3 / 1.2.5 / 1.2.8).
4. **One 16:9 file fails on 9:16 social.**  
   - **Letterboxed:** 16:9 shrinks to **1080 × 608 px** (32% of screen height); 42px @ 1080p collapses to **~24px**.
   - **Center-cropped:** Only **31.6%** of horizontal width survives (`(9/16) ÷ (16/9)`), slicing eclipse diagrams and caption lines.
   - Bottom-positioned captions sit directly behind Reels/TikTok/Shorts UI overlays.
5. **Bouncing text + eclipse lighting creates motion and flash hazards.**  
   Kinetic text degrades reading speed and triggers vestibular discomfort (note: WCAG 2.3.3 covers interaction-triggered animation, while WCAG 2.2.2 requires a pause/stop/hide control for non-essential moving/blinking content > 5 s). Eclipse imagery (black totality ↔ bright corona / diamond ring) also risks violating **WCAG 2.3.1** (≤ 3 flashes/sec) if transitions aren't checked.

---

### Concrete Per-Surface Specs

Use **resolution-independent**, **static** (hard cut or ≤ 150 ms opacity fade—zero bounce, pop, or slide) captions across every surface. Use a high-x-height humanist sans-serif with unambiguous `I / l / 1` (e.g., **Atkinson Hyperlegible**, **Public Sans**, or **Source Sans 3**), Medium/SemiBold. This matters for safety notices like `ISO 12312-2`.

| Spec | (1) Lobby Atrium (75", 16 ft, bright daylight, unmuted/muted) | (2) Public Website Accessibility Archive | (3) Vertical 9:16 Social Teasers |
|---|---|---|---|
| **Aspect / Resolution** | 16:9 — **1920×1080** or **3840×2160** (match hardware decoder cap; 30 fps progressive) | 16:9 — **HLS/DASH** ladder (1080p/720p/480p) + downloadable **1080p MP4** (`faststart`) | 9:16 — **1080×1920**, re-laid out (not cropped); 30 fps progressive |
| **Runtime** | Full **90 s**, calm 0.5–1.0 s fade-to-black loop seam (no bright flash on reset) | Full **90 s** (plus extended AD cut if visual beats need more room) | **90 s** native (Reels/TikTok/Shorts) + optional **15–30 s** hook cutdown linking to the archive |
| **Caption Type** | **Open (burned-in)** — signage players often lack CC and lobby may be muted. Explicitly **disable player CC** to prevent double captions. | **Closed (`WebVTT`)** via `<track kind="captions">`. **Zero burned-in captions.** | **Clean + verified `.srt` sidecar** where editable native CC is supported (YouTube Shorts, LinkedIn, Facebook, X). **Open static captions** *only* where native CC is missing/unreliable (disable auto-captions). |
| **Caption Size & Lines** | **6–7% of frame height** (**65–76px @ 1080p** / **130–152px @ 4K**); max **2 lines**, **32–37 chars/line** | Styled via CSS `::cue` (default ~5% height / `clamp()`, user-scalable); max **2 lines**, **37–42 chars/line** | **54–64px** (~2.8–3.3% of 1920 height, tuned for phone arm's length); max **2 lines**, **20–28 chars/line** |
| **Reading Speed** | **12–15 CPS** (mid-loop glance + science terms); 1.2 s min / 6–7 s max cue | **15–17 CPS** (≤ 20 ceiling); 1.0 s min / 6–7 s max cue | **15–18 CPS**; 1.0 s min / 5–6 s max cue |
| **Safe Zone** | Inside **90% title-safe** (80% preferred for bottom edge so tall passersby/fixtures don't block) | Player-managed bottom margin above controls | **Clear top 15%** (~288 px), **bottom 22–25%** (~420–480 px), **right 14%** (~150 px) for handles/buttons |
| **Caption Box & Contrast** | `#F7F9FC` text on **95–100% opaque `#0B0E14`** box (no semi-transparent shadow!) | `#F7F9FC` on **`rgba(11,14,20,0.95)`** via `::cue`; customizable by user/OS | `#F7F9FC` on **95% opaque `#0B0E14`** box (rounded pill or bar, no bounce) |
| **Audio & Loudness** | **-16 to -18 LUFS** (-1.5 dBTP), tight range (LRA ≤ 6–8 LU) for reverberant lobby; music/SFX **≥ 20 dB below VO** | **-16 LUFS** (-1.0 to -1.5 dBTP); clean VO with **≥ 20 dB separation** (WCAG 1.4.7 target); optional **AD audio/video** | **-14 LUFS** (-1.0 dBTP); clear mobile-friendly mix, intelligible on phone speakers |
| **Motion Variants** | **Calm single version** (gentle pans, no zooms/shakes, ≤ 3 flashes/sec) | **Two renders**: Standard + **Reduced-Motion** (static compositions, 0.4–0.6 s opacity crossfades, no zooms/parallax) | Calm energetic pacing via cuts/visual callouts — **never** kinetic/shaking captions |
| **Accessibility Extras** | Works **muted & unmuted** (include concise cue tags like `[Music fades]`); optional **QR code** linking to mobile archive/transcript; static ISO 12312-2 safety card | **Full HTML transcript**, **`<track kind="descriptions">`**, **AD track/cut**, manual Motion & AD toggles, no autoplay | Alt text / descriptive post caption, static ISO 12312-2 safety card kept clear of UI chrome |
| **Delivery Codec** | H.264 MP4, 4:2:0, **15–25 Mbps (1080p) / 35–50 Mbps (4K)**, **1–2 s GOP** (30–60 frames for clean loops), AAC-LC 48 kHz 192–256 kbps | H.264 MP4 **8–12 Mbps** (plus optional AV1/VP9 HLS), AAC-LC 48 kHz 192 kbps | H.264 MP4 **10–15 Mbps** VBR 2-pass, `faststart`, AAC-LC 48 kHz 192 kbps |

> **Why 95–100% dark box opacity matters for a solar eclipse:**  
> Over a bright white corona/flare frame (`#FFFFFF`), `#F7F9FC` text on an **80% opaque** `#0B0E14` box drops to **~3.9:1 contrast** (fails WCAG AA 4.5:1). At **95% opacity**, it holds **~9.6:1** (clears AAA 7:1); at **100% solid**, **~18.3:1**.

> **Lobby daylight hardware note:** Check panel brightness and finish—a glossy 350-nit consumer TV will wash out in a bright atrium regardless of caption size. Target anti-glare commercial signage (typically **700+ nits** shaded daylight, **2,500+ nits** direct sun).

---

### Single-Source Workflow

Keep **one canonical authoring project** and branch **delivery exports**—so edits happen once and never drift.

```text
[1. Canonical Source Kit]
  • Modular motion project (After Effects / Resolve Fusion): 4K 16:9 + linked 9:16 comps
    with vector diagrams, shared timing markers, and a master "Motion Rig" toggle
    (Standard vs. Calm/Static Crossfade)
  • Accessibility-first VO script (describes key visuals naturally) + AD supplement beats
  • Separate 48 kHz / 24-bit WAV stems: VO.wav, AD.wav, M&E.wav
  • Single proofread caption master (canonical timings + semantic breaks, e.g., TTML/SRT)
  • Static style presets (font, 95–100% box, per-surface size & safe margins)
          │
          ▼
[2. One Pre-Export QA Gate]
  • Proofread science terms & ISO 12312-2 accuracy once
  • Check color-blind safety (don't encode umbra/penumbra by color alone—add labels/patterns)
  • Run flash-threshold check (PEAT or Harding FPA, ≤ 3 flashes/sec)
          │
          ▼
[3. Mezzanine Masters (archive forever, textless & caption-free)]
  • 16:9 4K ProRes 422 HQ (Standard + Calm/Reduced-Motion)
  • 9:16 1080×1920 (or 2160×3840) ProRes 422 HQ
  • Stems + master caption file + WebVTT descriptions
          │
          ▼
[4. Automated Branch Exports (Render Queue / AME / FFmpeg)]
  ├── fsh-eclipse-90s_lobby_16x9_calm_opencap_v01.mp4       (+ loop fade, -16/-18 LUFS)
  ├── fsh-eclipse-90s_web_16x9_std_clean_v01.mp4            (+ HLS, VTT captions/desc, transcript)
  ├── fsh-eclipse-90s_web_16x9_reduced_clean_v01.mp4        (+ optional _ad_ variant)
  ├── fsh-eclipse-90s_social_9x16_std_clean_v01.mp4         (+ verified .srt sidecar)
  └── fsh-eclipse-90s_social_9x16_std_opencap_v01.mp4       (only for non-SRT placements)
```

- **Line-break profiles from one transcript:** Export the 16:9 lobby (32–37 ch/line), web VTT (37–42 ch/line), and 9:16 social (20–28 ch/line) caption files from the **same** timecoded master using a caption tool (e.g., Subtitle Edit, Closed Caption Creator, or Resolve/Premiere caption tracks) so wording and sync never diverge.
- **Change control:** Fixing a scientific label or typo updates the source once, then re-renders only the affected branch.

---

### Using `prefers-reduced-motion` Correctly on the Web

Use the media query to **select the calm video source**, **suppress autoplay/UI transitions**, and **style `::cue` captions**—paired with a manual toggle so visitors on shared machines or unaware of the OS setting can switch anytime:

```html
<figure aria-labelledby="eclipse-title">
  <video id="eclipse-player" controls preload="metadata" poster="eclipse-poster.jpg">
    <source id="eclipse-src" src="fsh-eclipse-90s_web_16x9_std_clean_v01.mp4" type="video/mp4">
    <track kind="captions" src="eclipse-en.vtt" srclang="en" label="English" default>
    <track kind="descriptions" src="eclipse-desc-en.vtt" srclang="en" label="Audio descriptions">
  </video>
  <div>
    <button type="button" id="motion-toggle" aria-pressed="false">Reduced-motion version</button>
    <button type="button" id="ad-toggle" aria-pressed="false">Audio description</button>
  </div>
  <details>
    <summary>Full descriptive transcript</summary>
    <!-- Verbatim narration + visual/diagram descriptions -->
  </details>
</figure>
```

```css
video::cue {
  background-color: rgba(11, 14, 20, 0.95);
  color: #f7f9fc;
  font-family: "Atkinson Hyperlegible", "Public Sans", sans-serif;
  line-height: 1.3;
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
```

```js
const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const video = document.getElementById('eclipse-player');
const src = document.getElementById('eclipse-src');
const btn = document.getElementById('motion-toggle');

function setReducedMotion(on) {
  const t = video.currentTime;
  const wasPlaying = !video.paused;
  src.src = on
    ? 'fsh-eclipse-90s_web_16x9_reduced_clean_v01.mp4'
    : 'fsh-eclipse-90s_web_16x9_std_clean_v01.mp4';
  btn.setAttribute('aria-pressed', String(on));
  video.load();
  video.addEventListener('loadedmetadata', () => {
    video.currentTime = t;
    if (wasPlaying) video.play();
  }, { once: true });
}

if (prefersReduced) setReducedMotion(true);
btn.addEventListener('click', () => setReducedMotion(btn.getAttribute('aria-pressed') !== 'true'));
```

---

### Pre-Launch QA Checklist

- **Lobby field test:** Stand at **16 ft** during peak daylight glare; verify caption legibility and box contrast over the brightest corona frames in **both muted and unmuted** states, plus confirm signage player CC is OFF.
- **Website assistive test:** Navigate with keyboard only + screen reader (VoiceOver/NVDA), test with OS **Reduce Motion ON and OFF**, confirm `::cue` captions scale cleanly at 200% zoom, and verify AD + transcript completeness.
- **Social overlay test:** Upload as **unlisted/draft** on each target platform to verify no text or `ISO 12312-2` safety notice is covered by UI icons and auto-captions are off when using burned-in captions.
- **Flash & motion gate:** Pass **PEAT / Harding FPA** across every rendered export—especially totality ingress/egress and loop boundaries.
- **Asset hygiene:** Confirm clean mezzanine ProRes files, stems, and master caption file are archived together so future edits or translations never require re-cutting from burned-in exports.
