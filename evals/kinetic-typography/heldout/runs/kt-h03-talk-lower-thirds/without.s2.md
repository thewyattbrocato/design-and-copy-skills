Here is a unified, production-ready specification for a single reusable **Title Card + Speaker Lower-Third** system built for **16:9 widescreen (`1920×1080`)** and **9:16 vertical shorts (`1080×1920`)**.

---

## 1. Core Architecture: One Template, Zero Redesign

Build the system as **two companion templates** (or one multi-mode MOGRT / DaVinci Fusion Macro) driven by a single **`Format` toggle (`16:9` | `9:16`)** and shared design tokens:

- **Shared across both formats:** Font family, color/contrast tokens, border/accent geometry, animation easing, and auto-sizing plate logic (`sourceRectAtTime` / auto-width container).
- **Controlled automatically by the `Format` toggle:** Anchor coordinates, max container width, type size ramp, and timing preset (full-talk vs. short-form pace).
- **Why not a single baked-in center crop?** A 16:9 bottom-left lower-third gets cropped out in 9:16, and a 9:16-safe center lower-third looks awkward in 16:9 and collides with TikTok/Reels/Shorts UI chrome. Toggling `Format` preserves identical visual identity while keeping every graphic in platform-safe zones.

---

## 2. Placement Zones & Safe Margins

All coordinates are measured from the top-left `(0, 0)` at 1080p baseline (multiply by `2×` for 4K).

### 16:9 Widescreen (`1920 × 1080`)
- **Outer Title Safe:** `96px` L/R (`5%`), `54px` top (`5%`), **`130px` bottom (`12%`)** to clear YouTube/Vimeo scrub bars and player controls.
- **Title Card Zone:** Centered inside `x: 240–1680px` (`1440px` max width), `y: 200–880px`.
- **Lower-Third Zone:** Bottom-left anchored at **`x = 96px`**, bottom edge at **`y = 950px`** (top ~`y = 821px`), max width **`880px`** (`x: 96–976px`, ~46% of frame). Keeps clear of centered speaker torsos and bottom-right watermarks.

### 9:16 Vertical Short (`1080 × 1920`)
Accounts for the union of **YouTube Shorts, Instagram Reels, and TikTok UI chrome**:
- **Top Danger Zone:** `y: 0–260px` (`13.5%`) — status bar, tabs, search.
- **Bottom Danger Zone:** `y: 1480–1920px` (bottom `440px` / `23%`) — username, description, audio ticker, progress bar.
- **Right Danger Zone:** `x: 900–1080px` (right `180px` / `16.7%`) — like/comment/share/profile rail.
- **Left Margin:** `72px` (`6.7%`).
- **Usable Safe Box:** `x: 72–900px` (`828px` wide) × `y: 260–1480px` (`1220px` tall).

**Dedicated Non-Overlapping Vertical Lanes (9:16):**

```text
+-----------------------------------+  y = 0
|  [TOP UI CHROME - DO NOT USE]     |  0 – 260px
+-----------------------------------+  y = 260
|  LANE A: Hook Title / Chapter     |  280 – 520px   (x: 72–872px)
+-----------------------------------+  y = 520
|                                   |
|  LANE B: Speaker Face / Gestures  |  520 – 1150px  (NO-TEXT ZONE)
|                                   |
+-----------------------------------+  y = 1150
|  LANE C: Burned-In Captions       |  1150 – 1290px (centered, max 2 lines)
+-----------------------------------+  y = 1290  (30px gap)
|  LANE D: Speaker Lower-Third      |  1320 – 1460px (x: 72–872px, max 800px w)
+-----------------------------------+  y = 1480
|  [BOTTOM UI CHROME - DO NOT USE]  |  1480 – 1920px
+-----------------------------------+  y = 1920
                                    ^
                      Right rail UI: x = 900–1080px
```

> **Note:** For a full-screen opaque 9:16 title slate (e.g., end card), center vertically in `y: 520–1240px`, keeping text within `x: 72–872px` so the right-hand action icons never cover copy.

---

## 3. Typography & Sizing System

**Recommended Pairing:**
- **Primary (Titles & Names):** Geometric/neo-grotesque sans (e.g., **Inter**, **IBM Plex Sans**, or **Geist**) — `Bold (700)` for headings/names, `Medium (500)` for roles/subtitles.
- **Metadata / Eyebrows:** Monospace (e.g., **JetBrains Mono** or **IBM Plex Mono**) — `SemiBold (600)` uppercase for engineering clarity.

**Mobile Legibility Floor:** On phones, a `1080px`-wide 9:16 video scales down ~3× (`36px` ≈ `12pt` on screen). **Never go below `32px` on 9:16 or `26px` on 16:9**, and never use font weights below `400` (Regular).

| Component & Element | 16:9 (`1920×1080`) | 9:16 (`1080×1920`) | Weight | Line Height | Tracking |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Title Card — Eyebrow** | `28px` | `34px` | SemiBold (600) | `1.20` | `+0.08em` (CAPS) |
| **Title Card — Main Title** | `72px` *(60px if 3 lines)* | `76px` *(64px if 3 lines)* | Bold (700) | `1.12` | `-0.02em` |
| **Title Card — Speaker / Sub** | `36px` | `40px` | Medium (500) | `1.25` | `0` |
| **Title Card — Meta (Date/Qtr)** | `26px` | `32px` | Regular (400) | `1.25` | `+0.02em` |
| **Lower-Third — Speaker Name** | `42px` | `48px` | Bold (700) | `1.15` | `-0.01em` |
| **Lower-Third — Role · Team** | `28px` | `34px` | Regular/Med (450–500) | `1.25` | `0` |
| **Captions (Reference)** | Platform SRT/VTT | `52px` | Bold (700) | `1.20` | `0` |

**Container Geometry (Shared Tokens):**
- **Lower-Third Plate Padding:** `20px` top/bottom, `28px` right, `24px` left (plus `4px` left accent bar).
- **Line Gap:** `6px` between Name and Role; `16px` between Title Card blocks.
- **Corner Radius:** `6px` (or `0–2px` for a sharper technical aesthetic) — identical across both components.
- **Width Behavior:** Plate auto-fits text (`hug contents`) up to max width (`880px` in 16:9; `800px` in 9:16).

---

## 4. Line & Character Limits

Enforce hard copy caps so editors never adjust font sizes manually:

| Element | Line Cap | 16:9 Max Chars | 9:16 Max Chars | Overflow Rule |
| :--- | :--- | :--- | :--- | :--- |
| **Title — Eyebrow** | `1` | `28` | `22` | Truncate/shorten tag (`Q4 ENG TALK`). |
| **Title — Main Title** | `2` pref / `3` max | `34/line` (~68 total) | `20/line` (~55 total) | Auto-step down font size at line 3; write titles **`≤ 50 chars`** so one title fits both formats cleanly. |
| **Title — Subtitle** | `1–2` max | `55` | `36` | Cut secondary clauses on 9:16. |
| **Lower-Third — Name** | `1` (strict) | `28` | `22` | Auto-scale down max `15%` before wrapping. |
| **Lower-Third — Role · Team** | `1` (strict) | `44` | `32` | **Never 3 lines.** Use `·` separator and standard abbreviations (`Staff Eng · Core Infra`). |

---

## 5. Entrance, Hold & Exit Timing

Use crisp, damped motion — no bounce or elastic overshoot:
- **Entrance Easing:** `cubic-bezier(0.16, 1, 0.3, 1)` (fast out, smooth settle).
- **Exit Easing:** `cubic-bezier(0.7, 0, 0.84, 0)` (quick, clean departure).

| Graphic | Format | Trigger Delay | Entrance | Hold Duration | Exit | Motion Choreo |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Title Card (Intro Slate)** | 16:9 | `0.0s` | `0.50s` (15f @ 30fps) | `3.5s–5.0s` *(formula: `1.5s + 0.3s/word`)* | `0.35s` (10–11f) | Staggered `24px` upward slide + fade (`+80ms` per element); unified fade-out. |
| **Title Card (Hook Banner)** | 9:16 | `0.0s` *(over live video)* | `0.25s` (7–8f) | `2.0s–3.0s` | `0.25s` (7–8f) | Snap-in `16px` slide + fade in **Lane A**. Never use an opaque slate at `0:00` on shorts (kills retention). |
| **Lower-Third** | 16:9 | `1.5s–2.0s` after speaker starts | `0.35s` (10–11f) | `4.5s–5.5s` | `0.30s` (9f) | Accent bar wipes vertically (`0.15s`) → plate & text mask-reveal horizontally (`+60ms` Name→Role). Reverse/fade out. |
| **Lower-Third** | 9:16 | `0.5s` after Hook Title exits | `0.30s` (9f) | `3.0s–4.0s` | `0.25s` (7–8f) | Same choreography in **Lane D**, slightly faster cadence. |

**Re-appearance Cadence:**
- **16:9:** Show on first appearance, on speaker change, or if the speaker has been off-screen for `> 5 minutes` (minimum `60s` cooldown).
- **9:16 (`< 90s`):** Show **once** per speaker.

---

## 6. Contrast & Legibility Treatment

Engineering talks mix bright slides/whiteboards, dark auditoriums, and busy clothing. **Never use bare text with a drop shadow over video.**

- **Title Card Background:**
  - *16:9 Intro Slate:* Solid dark surface `#0B0F17` (100% opaque), or over B-roll with a full-frame scrim `rgba(11, 15, 23, 0.78)` + `12px` Gaussian blur.
  - *9:16 Hook Overlay:* Contained card `rgba(11, 15, 23, 0.86)` with `1px solid rgba(255, 255, 255, 0.14)` border.
- **Lower-Third Plate:**
  - **Fill:** `rgba(11, 15, 23, 0.84)` + `12px` backdrop blur (use flat `0.88` alpha if blur impacts render speed).
  - **Border:** `1px solid rgba(255, 255, 255, 0.12)` so the plate separates cleanly against dark jackets or dark stage backdrops.
  - **Left Accent Bar:** `4px` solid high-luminance brand accent (e.g., `#38BDF8` cyan or `#818CF8` indigo).
- **Text Colors (Broadcast & H.264/H.265 Safe):**
  - **Primary (Title / Name):** `#F8FAFC` (~96% luminance — avoids pure `#FFFFFF` OLED halation; contrast `> 14:1` on plate).
  - **Secondary (Role / Meta):** `#CBD5E1` (contrast `> 9:1` on plate).
  - **Avoid:** Pure saturated red or blue text (4:2:0 video chroma subsampling blurs thin colored glyphs).

---

## 7. Simultaneous-Text Rules

To prevent collisions and cognitive overload across both formats:

1. **Priority Stack (Highest → Lowest):**
   1. Active captions (9:16) / Slide & code content (16:9)
   2. Title / Hook banner
   3. Speaker lower-third
   4. Persistent logo/bug
2. **Maximum 2 Active Text Layers:**
   - Never display **Hook Title + Lower-Third + Captions** together.
   - In 9:16, **sequence** them: Hook Title (`0:00–0:02.5`, Lane A) → **`0.5s` blank beat** → Lower-Third (`0:03.0–0:06.5`, Lane D). Captions remain uninterrupted in Lane C the entire time.
3. **Captions vs. Lower-Third:**
   - **16:9:** Deliver closed captions as sidecar `.srt`/`.vtt` (never burned-in). Lower-third sits at `y = 821–950px`, above the scrub bar. If burned-in captions are required for a 16:9 social embed, place captions centered at `y = 950–1030px` and shift the lower-third up to `y = 780–910px` (minimum `32px` vertical gap).
   - **9:16:** Never suppress captions (muted autoplay). Dedicated **Lane C** (`1150–1290px`) and **Lane D** (`1320–1460px`) guarantee a permanent `30px` buffer with zero manual keyframing.
4. **Slides, Code, and Split-Screen Clips:**
   - **16:9 Full-Screen Slide/Code:** Do **not** trigger a lower-third over code, terminal output, or slide footers. Either trigger it during the preceding speaker shot, or use a compact 1-line pill (`Name · Role`, `28px`) anchored directly under the speaker's PiP box.
   - **9:16 Split-Screen (Slide Top / Speaker Bottom):** Keep Hook Title in the top safe zone (`Lane A`) only if it doesn't cover code; keep Lower-Third strictly in `Lane D` over the speaker half.

---

## 8. Template Controls & Editor Checklist

Expose only these controls in the MOGRT / Fusion Macro so editors cannot break layout rules:
- `Format`: `16:9 Widescreen` | `9:16 Vertical`
- `Style` *(Title Card only)*: `Full Slate (16:9)` | `Hook Overlay (9:16)`
- `Text Inputs`: `Eyebrow`, `Title`, `Subtitle` (Title Card) / `Name`, `Role · Team` (Lower-Third)
- `Hold Duration`: Slider clamped to `2.0s–6.0s` (with responsive in/out protected regions so stretching the clip on the timeline never stretches the animation speed)
- `Overflow Guide`: Optional non-rendering red guide frame that turns on in the preview if text exceeds the line/character cap

**Pre-Export Check:**
- [ ] `Format` toggle matches sequence aspect ratio (`16:9` vs `9:16`).
- [ ] Title is `≤ 50` chars; Lower-Third is strictly `2` lines.
- [ ] On 9:16, Hook Title exits with a `0.5s` beat before Lower-Third enters.
- [ ] No graphic overlaps code/slides, speaker eyes (`Lane B`), or platform UI chrome.
