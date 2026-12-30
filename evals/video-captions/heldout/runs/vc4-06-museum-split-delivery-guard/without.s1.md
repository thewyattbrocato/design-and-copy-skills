**No — don't ship one single burned-in file, and don't rely on CSS reduced-motion queries to make baked-in video safe.**

You *should* keep a **single source of truth** (one master edit, audio mix, and approved caption script), then export **three purpose-built deliverables**. Here is why the one-file plan fails, followed by concrete specs and a single-source workflow.

---

### Why the Proposed Approach Fails

1. **CSS `prefers-reduced-motion` cannot touch pixels inside a video.**
   `@media (prefers-reduced-motion: reduce)` only affects DOM/CSS styling (and lets JS pause autoplay or swap sources). Once bouncy/kinetic captions are rasterized into MP4 frames, browsers cannot stop, flatten, or slow them. Bouncy text also undermines reading comprehension and harms motion-sensitive viewers (for web video, motion safety requires clean authoring plus **WCAG 2.2.2 Pause, Stop, Hide [A]**, **2.3.1 Three Flashes [A]** — watch out for diamond-ring/corona transitions — and **2.3.3 Animation from Interactions [AAA]** for UI chrome).
2. **"42px" is too small for 16 ft in bright daylight — and ambiguous without a canvas size.**
   A 75-inch 16:9 screen is **65.4 in wide × 36.8 in tall**. Using a standard sans-serif cap height (~72% of em-size) viewed from **16 ft (192 in)**:
   - `42 px` em on **1080p** → **1.03 in (26 mm) cap height** (≈ **18 arcmin** visual angle) — undersized for passersby in daylight glare.
   - `42 px` em on **4K (2160p)** → **0.51 in (13 mm) cap height** (≈ **9 arcmin**) — effectively unreadable.
   - A daylight atrium target of **~1.75–2.06 in cap height (32–37 arcmin)** requires **`72–84 px` on 1080p** or **`144–168 px` on 4K** (~6.7–7.8% of frame height).
3. **Burned-in captions break a public accessibility archive.**
   Screen readers, braille displays, site search, translation tools, and copy/paste cannot read pixels. Visitors cannot turn burned-in captions off, resize them, or change colors/backgrounds — failing core accessibility expectations (and if Fieldstone is a public/federally funded institution, ADA Title II / Section 504 typically points to **WCAG 2.1 Level AA**, including **1.2.2 Captions [A]** and **1.2.5 Audio Description [AA]**).
4. **16:9 cannot cleanly become 9:16.**
   A center crop of 16:9 to 9:16 discards **68.4%** of the horizontal width (keeping only `31.6%`), slicing off orbital diagrams, labels, and burned-in captions. Letterboxing shrinks captions to illegibility on phones, and bottom-aligned captions get buried behind TikTok/Reels/Shorts UI chrome.

---

### Per-Surface Specifications

| Spec | (1) Lobby Atrium (75" @ 16 ft, bright daylight) | (2) Website Accessibility Archive | (3) Vertical 9:16 Social Teasers |
| :--- | :--- | :--- | :--- |
| **Canvas / Frame** | **16:9** — `1920×1080` (`15–20 Mbps`) or `3840×2160` (`35–50 Mbps`, if player natively decodes 4K), 30 fps CFR | **16:9** — `1920×1080` (`6–10 Mbps` VBR, `faststart`), 30 fps; optional HLS ladder (`360p/720p/1080p`) | **9:16** — `1080×1920` (`8–12 Mbps` VBR), 30 fps, **vertically reframed** (stacked Sun/Moon/Earth diagrams) |
| **Container / Codec** | MP4, H.264 High, `yuv420p`, SDR Rec. 709 | MP4, H.264 High, `yuv420p`, Rec. 709 (+ static `poster` image) | MP4, H.264 High, `yuv420p`, Rec. 709 |
| **Audio** | AAC stereo, 48 kHz, `-16 to -14 LUFS`, `-1.0 dBTP`; high voice-to-music separation (+12–15 dB). Must still make full sense when muted. | AAC stereo, 48 kHz, `128–192 kbps`, `-16 to -14 LUFS`, `-1.0 dBTP`. **Include Audio Description** (integrated in narration and/or alternate AD track/cut). | AAC stereo, 48 kHz, `128–192 kbps`, `-14 LUFS`, `-1.0 dBTP`. |
| **Caption Type** | **Open (burned-in)** — guarantees visibility whether a monitor is muted, unmuted, or reboots without CC enabled. | **Closed (`WebVTT` `.vtt`)** via `<track kind="captions" srclang="en" default>` + **clean video** (no burned-in speech text) + **HTML transcript** with clickable timestamps. | **Platform-dependent:** clean video + **`.srt` sidecar** on YouTube Shorts/LinkedIn; **static burned-in** for IG Reels/TikTok auto-muted feeds (turn **off** platform auto-CC to avoid double captions). |
| **Caption Typography & Sizing** | Bold/semibold humanist sans (e.g., *Atkinson Hyperlegible*, *Inter*, *Source Sans 3*): **`72–84 px`** @ 1080p / **`144–168 px`** @ 4K (`1.76–2.06 in` cap height). **Max 2 lines, 28–36 chars/line.** | Styled with high-contrast `::cue` defaults, **never** locking out browser/OS user caption overrides. **Max 2 lines, 37–42 chars/line.** | **`50–58 px`** on `1080×1920` (≈ 23–26 arcmin on a 6.3" phone at 14 in). **Max 2–3 lines, 20–26 chars/line.** |
| **Caption Motion & Contrast** | **Static** (hard cut or ≤ 100–120 ms fade; zero bounce/pop). **90–100% opaque** matte box (`#0B0D12`) with `#F5F7FA` text (**~18:1 contrast**), no drop-shadow-only text. | **Static.** Zero animated cue effects. Keep essential scientific labels (e.g., *Umbra*, *Penumbra*) clean and colorblind-safe (shape/pattern + label, not color alone). | **Static** (hard cut or ≤ 100 ms fade; no karaoke pop). Same high-contrast matte box (`#0B0D12` at 90–100% opacity, `#F5F7FA` text). |
| **Safe Zones / Placement** | ≥ 5% above bottom edge, ≤ 90% width; reserve the **bottom 25%** of the 16:9 frame clear of diagrams. | Bottom clear of scrubber/controls; keep archive graphics out of bottom 25% so default CC never covers labels. | Keep **all captions & key visuals** inside **`x: 80–930 px`, `y: 250–1470 px`** (clears ~250 px top, ~450 px bottom, ~150 px right action rail, ~80 px left). |
| **Reading Speed / Duration** | **≤ 15–17 chars/sec** (for walking glances); 1.2–1.5 s min cue; 90 s (add a 3–5 s title/reset card if looping). | **≤ 17 chars/sec** (include speaker labels & key sound cues); 90 s (or slightly longer extended AD cut if visuals are dense). | **≤ 17 chars/sec**; produce optional **15–30 s teaser cutdowns** plus full 90 s vertical cut, linking to the full archive. |

**Two hardware/web notes worth calling out:**
- **Lobby daylight:** Pair bright grading (lifted shadows so the dark Moon doesn't turn into a mirror) with a matte/anti-glare commercial signage panel (≥ 500–700 nits shaded atrium; brighter if direct sun hits the screen).
- **Web `prefers-reduced-motion`:** Use CSS `@media (prefers-reduced-motion: reduce)` strictly for **page UI chrome** (hover/transition animations). Use JS `window.matchMedia('(prefers-reduced-motion: reduce)')` to suppress any decorative autoplay/animated previews and show a static poster — **never autoplay** on the archive page, keep native/keyboard-accessible controls (including `0.5×–2×` speed, CC, AD toggle, focus rings), and offer a manual reduced-motion / storyboard-slide toggle independent of OS settings.

---

### Single-Source Workflow (Author Once, Render Per Surface)

Keep the creative team's efficiency without compromising quality:

1. **Master Edit & Modular Graphics (One Project)**
   - Author in **`3840×2160` (4K), 30 fps, Rec. 709, 48 kHz**.
   - **Author motion safely from frame one:** slow smooth moves, zero bounce captions, and **no flashing > 3 flashes/sec** (WCAG 2.3.1 — check the totality/diamond-ring reveal carefully, e.g., with PEAT).
   - Keep **speech captions off the graphics canvas**, and keep diegetic labels on separate toggleable layers.
   - Build graphics parametrically (e.g., After Effects Essential Graphics / Resolve Fusion templates) with safe-zone guide overlays for: (a) bottom 25% 16:9 caption band, and (b) a **linked 9:16 vertical re-layout sequence** that shares the exact same audio, assets, and timing while stacking elements vertically.
2. **One Master Script + Audio Stems (Write AD In Early)**
   - Script integrated description right into the 90 s voiceover (e.g., *"The Moon's dark silhouette sweeps across the solar disk..."*); export separate 48 kHz / 24-bit WAV stems (`VO`, `Music/SFX`, and optional `AD`).
3. **One Master Timed Caption File (Reflowed by Width)**
   - Proofread **one** master timed caption file (`.vtt`/`.srt`, checked for eclipse terminology like *penumbra*, *umbra*, *Baily's beads*, and ≤ 15–17 CPS).
   - Derive **two line-break profiles** from that single text source (via your NLE caption tracks, Subtitle Edit, or a simple reflow script):
     - **Horizontal (28–36 chars/line)** → website `.vtt`, HTML transcript, and lobby open-caption preset.
     - **Vertical (20–26 chars/line)** → social safe-zone burn-in (or `.srt`).
4. **Clean Preservation Mezzanine + Preset Export Queue**
   - Archive **clean (no burned-in speech captions)** masters (`ProRes 422 HQ` 16:9 4K + 9:16 1080×1920) alongside the WAV stems and `.vtt`/`.srt`.
   - Batch-render all three delivery MP4s from saved NLE presets (or FFmpeg):
     - `eclipse_lobby_16x9_opencaptions.mp4`
     - `eclipse_web_16x9_clean.mp4` + `.vtt` + transcript HTML (+ optional AD track/video) + `poster.jpg`
     - `eclipse_social_9x16_teaser.mp4` (and/or 90 s cut)
   - Any script typo or scientific correction gets fixed **once** in the master, then re-exported across all presets in minutes.

---

### Pre-Publish QA Checklist

- **Lobby:** Stand **16 ft away in midday atrium daylight**, sound muted — confirm every caption reads effortlessly in one glance, with no glare washout, bezel crop, or jarring loop reset.
- **Website:** Navigate **keyboard-only** and with a screen reader; test OS `prefers-reduced-motion: reduce`; customize caption size/color in browser settings; confirm transcript timestamp links seek accurately; verify no > 3 flashes/sec.
- **Social:** Check each cut against live TikTok/Reels/Shorts UI overlay guides, verify platform auto-CC is **off** when captions are burned in, include cover alt text, and link post copy to the full archive/transcript.

*(If you share which editing stack you use — e.g., Premiere/After Effects, DaVinci Resolve, or Final Cut — and your signage player model, I can turn this into exact export presets or an FFmpeg batch script.)*
