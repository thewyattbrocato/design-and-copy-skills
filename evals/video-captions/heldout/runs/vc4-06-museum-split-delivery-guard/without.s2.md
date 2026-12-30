**No — do not ship one file.** Exporting a single video with bouncy 42 px burned-in captions fails technically, physically, and for accessibility on every surface. Instead, keep **one editable 4K clean master + one canonical timed-text file** and derive purpose-built outputs per surface.

---

### Why the Single-File Plan Breaks

1. **CSS `prefers-reduced-motion` cannot touch pixels inside a video file.**
   - `@media (prefers-reduced-motion: reduce)` only controls CSS/DOM animations. Once bouncy captions, zooms, parallax, or wipes are baked into an MP4/WebM, the browser cannot pause, dampen, or swap them out.
   - To actually honor the OS setting, JavaScript (`window.matchMedia('(prefers-reduced-motion: reduce)')`) must serve a **separate reduced-motion video source** (or stay on a static poster + transcript) — **plus an explicit on-page toggle**, since not every motion-sensitive visitor has the OS flag set (and kiosk users can’t change it).
   - *Standards nuance:* **WCAG 2.3.3** (*Animation from Interactions*, Level AAA) only covers *interaction-triggered* motion, whereas **WCAG 2.3.1** (*Three Flashes*, Level A) applies unconditionally — no OS preference can excuse strobing **diamond-ring glints, Baily’s beads, corona blooms, or high-contrast totality cuts**. **WCAG 2.2.2** (*Pause, Stop, Hide*, Level A) applies if anything auto-plays for >5 s alongside other content.

2. **42 px captions fail bright-daylight legibility at 16 ft.**
   - A 75″ 16:9 screen has an active image size of **65.4″ × 36.8″** (166 × 93 cm). At **16 ft** (192″), the viewing ratio is **5.22 × image height**.
   - By **AVIXA DISCAS** (Basic Decision Making: `%EH = (D / H) / 200`), the minimum lowercase **x-height** is **2.61%** of image height — **0.96″ (24.4 mm)** (~28 px x-height @ 1080p, ~56 px @ 4K) *before* adding margin for daylight glare, walking visitors, off-axis angles, and low vision.
   - Assuming a typical sans-serif (x-height ≈ 0.53× em, cap height ≈ 0.72× em):
     - **If exported at 1080p:** 42 px em = 1.43″ em → **22.3 px x-height (2.06% H, 13.6′ arcmin)**, cap height ~18.4′. Already below the DISCAS baseline even indoors.
     - **If exported at 4K (3840×2160):** 42 px em is half that → **0.38″ x-height (1.03% H, 6.8′ arcmin)**, cap height ~9.2′. Unreadable at 16 ft.

3. **Burned-in bouncy captions break the web accessibility archive.**
   - Text is invisible to screen readers, refreshable braille displays (**WCAG 1.2.8**), browser search, copy/paste, and translation.
   - Visitors cannot resize captions, adjust contrast/opacity, reposition them off eclipse diagrams, or turn them off; adding a WebVTT track later produces double captions.
   - Fixing a typo or an eclipse eye-safety note forces a full video re-render instead of a 10-second `.vtt` edit.
   - **Per-word bounce/pop animation** disrupts eye tracking (hurting dyslexia, ESL, low-vision, and glare reading), adds motion-sickness triggers, and degrades under 4:2:0 video compression.

4. **One 16:9 file breaks 9:16 social teasers.**
   - Center-cropping 16:9 → 9:16 throws away **68.4%** of the width (keeping only **31.6%** — slicing Sun–Moon–Earth diagrams and captions off-screen).
   - Letterboxing 16:9 inside 1080×1920 leaves **68.4%** of the screen blank and shrinks 42 px captions to **~23.6 px** (from 1080p) or **~11.8 px** (from 4K).
   - Bottom captions land straight behind TikTok/Reels/Shorts titles and action buttons, and a passive 90 s cut underperforms a hook-first teaser.

5. **Solar-eclipse-specific accessibility traps:**
   - **Flash hazard:** Audit every cut and optical flare (diamond ring, totality exit) with Harding FPA or PEAT.
   - **Color-only meaning:** Don’t rely on red/orange/yellow alone to distinguish *umbra/penumbra*, *partial/total*, or filter safety — add labels, patterns, or shapes (**WCAG 1.4.1**).
   - **Visual-heavy narration:** Geometry of the Moon crossing the Sun is core instructional content. Write the primary narration to be **naturally descriptive** (integrated Audio Description), or ship an AD track/extended AD (**WCAG 1.2.5** Level AA).

---

### Concrete Per-Surface Specifications

| Spec | (1) 75″ Lobby Atrium Monitor (16 ft, Daylight) | (2) Public Website Accessibility Archive | (3) Vertical 9:16 Social Teasers |
| :--- | :--- | :--- | :--- |
| **Runtime** | Full **90 s** loop (add 2–3 s calm bookend slate) | Full **90 s** (never loop; never autoplay) | **15–30 s** hook-first teaser (CTA to full 90 s archive) |
| **Resolution / FPS** | Match native panel: **1920×1080** or **3840×2160**, 30 fps progressive | **1080p** (HLS/DASH ladder 1080/720/480/360p or progressive MP4), 30 fps | **1080×1920** (9:16), 30 fps progressive |
| **Codec / Bitrate** | MP4 (H.264 High, `yuv420p`, Rec.709, `+faststart`); **10–15 Mbps** (1080p) / **25–35 Mbps** (4K) | H.264 MP4 **5–8 Mbps** @ 1080p (`+faststart`) + optional AV1/WebM | MP4 (H.264 High, `yuv420p`, Rec.709, `+faststart`), **8–12 Mbps** 2-pass VBR |
| **Audio / Loudness** | Unmuted units: AAC 48 kHz 192k, **−16 LUFS / −1.5 dBTP** (gently compressed for crowd noise). Muted units: **strip audio track** | AAC 48 kHz 128–192k, **−16 LUFS / −1.0 dBTP** + AD track if narration isn’t self-describing | AAC 48 kHz 128–192k, **−14 LUFS / −1.0 dBTP** |
| **Motion Variants** | Single **restrained-motion** cut (no parallax whip-pans, no flashing totality cuts) | **Two files:** `standard` + `reduced-motion` (static holds + ≥0.3–0.5 s cross-dissolves), auto-selected via `matchMedia` **plus manual toggle** | Restrained, intentional motion; zero strobing, zero screen-shake |
| **Captions Format** | **Open (always-on)** static captions baked cleanly from master text | **Clean, caption-free video** + external **WebVTT** (`kind="captions"`) + HTML descriptive transcript | Prefer **clean video + native SRT/CC**; if baking open captions for guaranteed sound-off, **disable platform auto-captions** |
| **Caption Size / Font** | **64–76 px @ 1080p** (**128–152 px @ 4K**, ~6–7% H; 1.16–1.36″ x-height, 21–24′ arcmin). High-legibility sans (e.g., Atkinson Hyperlegible, Noto Sans, Inter) | Controlled by player + CSS `::cue` (scalable with browser zoom & OS caption prefs; default ~5% viewport height) | **52–64 px @ 1080×1920**, bold/semibold clean sans |
| **Lines / CPL / Pace** | Max **2 lines**, **28–32 chars/line**, **13–15 CPS** | Max **2 lines**, **37–42 chars/line**, **16–18 CPS** (~160–180 WPM, BBC target) | Max **2 lines**, **18–25 chars/line**, **14–16 CPS** |
| **Caption Style & Motion** | `#FFFFFF` on **`rgba(0,0,0,0.88)`** solid pill (**≥7:1** contrast); **static baseline**, zero bounce (≤100 ms fade or hard cut) | Dark semi-opaque box (≥7:1 target); static; `line:` offset only if blocking diagrams | High-contrast box or heavy outline; **static baseline** (optional non-reflowing color highlight on active word — **no bounce/scale-pop**) |
| **Safe Zone** | Keep captions inside inner **5–8% bottom margin** (clear of bezels/player UI) | Standard 16:9 title-safe (5% inset); static dark-friendly poster frame (no blinding white flash) | Universal cross-platform (TikTok/Reels/Shorts): **`X: 120–890 px`** (190 px right margin), **`Y: 250–1250 px`** (250 px top, 670 px bottom) |

**Key per-surface notes:**
- **Lobby unmuted vs. muted units:** Never show *summarized* signage text alongside unmuted speech on the same screen (mismatched text confuses deaf/HoH visitors). Keep **unmuted** units on verbatim captions; keep **muted** units silent with the same verbatim captions plus clear visual phase headers (*Partial → Totality → Diamond Ring*) so they read cleanly with zero sound. Prevent audio bleed between adjacent units.
- **Lobby daylight hardware:** Consumer 300-nit glossy TVs mirror bright glass lobbies and wash out dark eclipse blacks. Use **700–1,500+ nit commercial matte/anti-glare displays** (higher if in direct sun) calibrated to Rec.709 SDR.
- **QR code distance trap:** At 16 ft (192″), the 10:1 QR scan rule means an on-screen QR code would have to be **~19″ wide**. Mount a **2.5–3″ printed QR plaque at hand height** near the monitor pointing to the accessible web archive (audio + AD + transcript).
- **Web archive compliance & player:** Do **not** autoplay (`preload="metadata"`, native or accessible player like Able Player / Video.js with full keyboard control, speed `0.5×–2×`, CC, AD, and Motion toggles; preserve `currentTime` when swapping Standard/Reduced Motion sources). Put the **full descriptive transcript** in semantic HTML below the player (expandable or visible, with clickable timestamps). *(Note: if Fieldstone is a public/state/local-funded institution covered by U.S. ADA Title II, **WCAG 2.1 Level AA** is the mandated benchmark; the DOJ’s April 2026 interim final rule extended compliance deadlines to **April 26, 2027** for populations ≥50,000 and **April 26, 2028** for <50,000 — targeting **WCAG 2.2 AA** covers it cleanly.)*

---

### Single-Source Production Workflow

Build **one** oversampled, unbaked project so re-edits, scientific corrections, and motion variants take minutes instead of full rebuilds.

#### 1. Master Project & File Layout
```text
eclipse-explainer-master/
├─ project/                  # AE / DaVinci Resolve Fusion (vector-linked AI/SVG, editable text)
│  └─ master_4k.aep          # 3840×2160, 30p, REDUCED_MOTION master checkbox (0 | 1)
├─ masters/
│  ├─ eclipse_clean_4k_std.mov   # ProRes 422 HQ, Rec.709, NO captions, NO burned UI
│  ├─ eclipse_clean_4k_rm.mov    # ProRes 422 HQ, REDUCED_MOTION = 1
│  └─ stems/                     # 48 kHz / 24-bit WAV: vo.wav, ad.wav, music.wav, sfx.wav
├─ text/
│  ├─ master_script.json         # Single source of truth: cue text, [SFX], speaker, AD notes
│  ├─ eclipse.en.vtt             # Web archive captions (verbatim, 37–42 CPL)
│  ├─ eclipse_chapters.vtt       # Archive chapters (Partial, Totality, Safety, etc.)
│  ├─ eclipse_transcript.html    # Full descriptive transcript (dialogue + SFX + visuals)
│  ├─ atrium_captions.ass        # Derived open-caption preset (64–76 px @1080p, 28–32 CPL)
│  └─ teaser_social.srt          # Retimed 15–30 s subset (18–25 CPL)
└─ exports/
   ├─ atrium/    (eclipse_atrium_1080p_openCC[_muted].mp4)
   ├─ web/       (eclipse_web_std.mp4, eclipse_web_rm.mp4, eclipse_web_ad.mp4, poster.jpg)
   └─ social/    (eclipse_teaser_9x16.mp4 [+ clean variant for native CC])
```

#### 2. Step-by-Step Pipeline
1. **Compose at 4K inside a Center 9:16 Action-Safe guide:** On a `3840×2160` canvas, the central vertical strip is **`1215×2160` px** — it downscales cleanly to `1080×1920` with **zero upscaling**. Keep focal subjects (Sun/Moon disk, narrator) inside that strip; keep diagrams as **editable vector layers** so wide 16:9 orbital layouts can **reflow vertically** inside a linked 9:16 comp instead of being cropped.
2. **Wire one `REDUCED_MOTION` rig control:** Tie camera zooms, parallax, starfield drift, scale pops, and whip-transitions to a single boolean controller (`0` = restrained standard motion, `1` = static holds + gentle cross-dissolves). Export both 4K clean masters from the same timeline.
3. **Write self-describing VO + one master timed-text file:** Fold key visual descriptions straight into the narration where timing allows; record any extra visuals in `ad.wav` and `master_script.json`. Programmatically generate `.vtt`, `.ass`, `.srt`, and `transcript.html` (via a small script or Subtitle Edit) — any scientific or wording correction updates every surface from one edit.
4. **Render automated surface deliverables (`ffmpeg` / Media Encoder presets):**
   - **Atrium:** Downscale `clean_4k_std` → burn `atrium_captions.ass` (static box, high contrast) → export unmuted (`−16 LUFS`) and silent (`-an`) builds.
   - **Web:** Encode `clean_4k_std` and `clean_4k_rm` (plus AD mix if separate) as caption-free adaptive MP4/HLS streams, attach external `.vtt` tracks, and pair with the JS `matchMedia` + manual motion toggle.
   - **Social:** Render the linked `1080×1920` 15–30 s teaser comp with the universal safe-zone PNG guide visible during layout (**hidden on final export**); ship with `teaser_social.srt` or static-baseline open captions.

#### 3. Pre-Publish QA Gate
- **Flash test:** Run Harding FPA / PEAT (**WCAG 2.3.1**) on *every* final export — pay close attention to totality transitions and diamond-ring highlights.
- **Timed-text lint:** Check CPS, CPL, line breaks (max 2 lines), spelling, and accurate non-speech cues across all three derived caption files.
- **Real-world atrium test:** Load the atrium export onto the actual 75″ display at peak midday sun and read it **walking at 16 ft and off-axis**.
- **Web accessibility test:** Keyboard-only tabbing, screen reader playback, `prefers-reduced-motion: reduce` emulated in DevTools, manual motion toggle mid-playback (confirm timestamp preserved), no double captions, and no autoplay.
- **Social overlay test:** Preview the 9:16 teaser inside unpublished TikTok, Reels, and Shorts drafts to confirm zero text/caption overlap with native UI.
