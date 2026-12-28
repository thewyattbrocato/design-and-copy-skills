# Animation, Pacing, and QA Specification: Municipal Rail Ridership (12-Year Bar Chart Race)

**Publication:** *Railspan Review*  
**Format:** 30.0-second silent-first animated ranked bar chart  
**Dataset:** 18 municipal rail networks · 12 annual periods (`Y1`–`Y12`) · Major #1 overtake in `Y8`  
**Channels:** Web article embed (16:9) and social feeds (4:5 or 1:1 native; 9:16 variant optional)

---

## 1. Visible Rows & Viewport Layout

* **Visible rows:** Show the **Top 10** networks on 16:9 (1920×1080) and 4:5 (1080×1350) masters. *(If producing a dedicated 9:16 vertical cut for Reels/Shorts/TikTok, reduce to **Top 8** to preserve mobile legibility inside platform UI safe zones.)*
* **Universe transparency:** Display a persistent subtitle on every frame: `Top 10 of 18 tracked municipal rail networks · Annual ridership (billions of trips)`. Never let viewers assume only 10 cities exist in the dataset.
* **Enter / exit choreography (Ranks #11–#18):**
  * **Entry:** When a city climbs from #11 into #10, it slides vertically upward from an off-stage slot (`1.0×` row pitch below Row 10) while fading from `0%` → `100%` opacity over `400ms`.
  * **Exit:** The displaced #10 slides downward into the off-stage slot while fading `100%` → `0%` over `400ms`. No popping, snapping, or hard clipping at the bottom edge.
* **Fixed left label column:** Place rank number (`1`–`10`) and city/network name in a **fixed-width, right-aligned column to the left of the zero baseline**, never inside the bars. This prevents text clipping on short bars and keeps a stable vertical reading line for silent viewers.
* **Safe zones & mobile scale:**
  * Minimum body/label font size at 1080p: **28–32px** for city names and value counters (remains readable when scaled down to ~360px CSS width in mobile feeds).
  * For 4:5 / 9:16 social cuts, keep all labels, counters, and credits inside platform safe margins (clear top 14%, bottom 20%, right 15% on 9:16).

---

## 2. Identity Constancy & Data Honesty Across 12 Years

Every one of the **18 cities** receives an immutable identity record at `Y1` that persists across the entire clip—even if a city exits the Top 10 and re-enters later.

* **Color assignment (never color by rank):**
  * **Recommended editorial palette:** Assign a restrained neutral slate (`#64748B` / `#94A3B8`) or 4-hue muted regional palette (colorblind-safe, Okabe–Ito / Paul Tol derived) to the field, and reserve **two high-contrast, persistent accent colors** (e.g., deep rail blue `#0F4C81` for the `Y1` incumbent #1 and signal vermilion `#D9480F` for the `Y8` challenger) from Frame 1 through `Y12`.
  * Because the challenger carries its accent color from `Y1`, silent viewers can effortlessly track its climb without spoilers or cluttered rainbow bars.
  * Never rely on color alone (WCAG 1.4.1): pair every bar with its persistent text label and optional 2-letter country code (e.g., `Tokyo · JP`).
* **Naming constancy:** Lock exact city/network string, spelling, and abbreviation across all 12 years. Do not switch between city names and operator names mid-clip.
* **Strict zero baseline:** The horizontal x-axis must start at **0** on every single frame. Never truncate the axis to exaggerate leads or make the overtake look more dramatic.
* **Dynamic x-axis scaling:**
  * Scale the x-axis upper bound smoothly to keep the #1 bar at ~82–86% of the chart plot width (leaving room for the bar-end value counter).
  * Render subtle vertical reference gridlines (10–15% opacity) with round tick intervals (e.g., `1B`, `2B`, `3B`) that **glide smoothly left** as the axis expands—communicating absolute system growth rather than making the #1 bar look static.
  * Fade new tick lines in/out over `300ms`; never snap the scale abruptly.

---

## 3. Master Timeline & Rank-Swap Pacing (30.00s Exact)

Master at **60 fps** (1,800 frames) for fluid bar and gridline interpolation.

| Timecode | Duration | Segment | Motion & Editorial Behavior |
| :--- | :--- | :--- | :--- |
| `00.00s – 01.50s` | `1.5s` | **Cold Open / Y1 Establish** | **No black screen or logo bumper.** Frame 1 displays the full headline, unit subtitle, and `Y1` Top 10 immediately. Static hold lets silent autoplay viewers orient to the metric and starting #1. |
| `01.50s – 13.50s` | `12.0s` | **Y1 → Y7 Progression** | 6 annual intervals at **`2.0s` per year**. Smooth continuous bar growth and rank swaps. |
| `13.50s – 15.50s` | `2.0s` | **Y7 → Y8 Approach & Overtake** | Challenger closes gap and overtakes incumbent #1 at the exact interpolated crossing point. |
| `15.50s – 17.50s` | `2.0s` | **Y8 Overtake Spotlight Hold** | Brief hold at `Y8` completion. Concise callout pill appears beside #1; ranks #3–#10 subtly recede to `65%` opacity to direct eye gaze. |
| `17.50s – 18.00s` | `0.5s` | **Spotlight Exit** | Callout fades out; ranks #3–#10 return to `100%` opacity; progression resumes. |
| `18.00s – 25.20s` | `7.2s` | **Y8 → Y12 Progression** | 4 annual intervals at **`1.8s` per year** through the final year. |
| `25.20s – 30.00s` | `4.8s` | **Y12 Resolution Hold** | Full static hold on final standings. Rank-change deltas (`▲2`, `▼1`, `NEW`) fade in at `25.5s` (`300ms`). Source credit and takeaway line stay readable before social loop reset. |

### Rank-Swap Mechanics
* **Bar length interpolation:** Strictly **linear** between annual observations (`Y[t]` to `Y[t+1]`). **Never apply spring, bounce, or overshoot easing** to bar widths or numbers—overshoot fabricates ridership figures that never occurred.
* **Vertical Y-position swap:** Trigger the row swap on the exact frame where `interpolated_value(A) > interpolated_value(B)`. Animate Y-position over **`400ms`–`450ms`** using smooth ease-in-out (`cubic-bezier(0.4, 0, 0.2, 1)`).
* **Z-order & separation:** The overtaking (rising) bar renders on a **higher z-index** with a subtle `2px` background-colored halo/stroke so crossing bars never smear visually.
* **Anti-jitter & tie-breaking:** Linear interpolation guarantees two cities can cross at most once per annual interval (no spline wobble). For exact ties, hold prior-year order until strictly exceeded; if tied at `Y1`, sort alphabetically.
* **Multi-row swaps:** Because swaps fire on exact crossing frames, most multi-swaps stagger naturally. If two unrelated swaps trigger on the identical frame, preserve exact crossing timing rather than artificially delaying the data.

---

## 4. Handling the Year-8 Overtake & End of Clip

### Year-8 Overtake (`13.50s – 18.00s`)
* **Visual hierarchy without falsification:** Do not alter the x-axis scale or exaggerate the lead. Use **tempo** (the `2.0s` spotlight hold), **z-order** (challenger glides over incumbent), and **focus** (softly dimming ranks #3–#10 to `65%` opacity) to carry the dramatic beat silently.
* **Silent-first callout:** Anchor a clean, high-contrast callout pill near the #1 bar (`≤ 10 words`), e.g.:
  > **Year 8:** [City B] overtakes [City A] for #1 (`X.XXB` rides)
* **Photosensitivity guardrail:** No strobing, flashing outlines, or rapid pulse animations (strictly compliant with WCAG 2.3.1 Three Flashes). Use a single gentle `300ms` fade-in for the callout.

### End of Clip (`25.20s – 30.00s`)
* **Minimum 4.8-second hold:** Gives silent readers time to scan the final Top 10, compare the #1–#3 gap, and read the closing takeaway without frantically pausing.
* **12-year delta badges:** At `25.50s`, fade in compact pills (`300ms`) next to each rank showing net change from `Y1` to `Y12` (`▲3`, `▼1`, `—`, or `NEW` for cities that entered from outside the `Y1` Top 10).
* **Closing footer & poster utility:** Display a one-line editorial takeaway, methodology note, and source attribution (`Source: Railspan Review · Annual municipal rail ridership, Y1–Y12`). This clean final frame also serves as an effective pause/share frame.

---

## 5. Counters, Units, and Period Labels

* **Tabular numerals (mandatory):** Enforce `font-variant-numeric: tabular-nums lining-nums` on **all** bar-end ridership counters, x-axis ticks, rank numbers, and the Year indicator. Zero horizontal digit jitter is permitted.
* **Consistent units & precision:** Pick one unit and decimal precision for the entire video (e.g., **billions to 2 decimals**, `3.42B`, or **millions as comma-separated integers**, `3,420M`). Never switch between `M` and `B` mid-bar or mid-clip.
* **Honest annual interpolation:**
  * Bar-end counters increment smoothly in lockstep with bar lengths so the visual and numeric encodings never disagree.
  * Every integer year mark (`Y1` through `Y12`) must land on the **exact published annual figure** from the source table.
  * **No fake sub-year labels:** Because the dataset is annual, **never** display fabricated month labels (`Jan`, `Feb`, `Mar`). Keep the period indicator strictly at the Year level, transitioning cleanly (e.g., `150ms` vertical roll or cross-fade) as each integer year begins.
* **Year indicator & 12-year progress scrubber:**
  * Place a large, high-contrast **Year readout** (`72–96px` at 1080p) in a fixed, quiet region (bottom-right whitespace below shorter bars, or top-right header) so it never collides with bar-end values.
  * Include a thin **12-tick timeline track** along the bottom margin with labeled start/end years (`Y1` … `Y12`), a moving playhead, and a small diamond marker at **`Y8`** so viewers joining mid-loop immediately orient themselves.

---

## 6. Export Specifications & Pre-Ship QA Checklist

### Technical Export Targets
* **Web & Social Master:** MP4, **H.264 (High Profile, Level 4.2)**, pixel format **`yuv420p`**, **60 fps** constant frame rate (CFR), 2-pass VBR **8–12 Mbps** (1080p), `faststart` (`moov` atom at file start for instant progressive web playback).
* **Web Secondary (optional):** WebM (VP9) for smaller web embed payloads.
* **Color management:** Explicitly tag **sRGB / Rec. 709** (`bt709` color primaries, transfer, and matrix) to prevent gamma shifts in Safari/Chrome.
* **Audio track:** Silent-first. Omit audio for web embeds (`muted` `<video>`); include a silent AAC track only if a target social platform rejects video-only containers.
* **Poster image:** Export a crisp PNG/WebP poster frame (either `Y1` or the `Y12` summary frame) for `<video poster="...">` so web articles never show a blank box before playback.

### Pre-Ship QA Gates
1. **Data & Honesty Verification:**
   - [ ] Spot-check exact values and rank order at `Y1`, `Y7`, `Y8` (overtake), and `Y12` against the source CSV.
   - [ ] Confirm zero-baseline on every frame; confirm no spring/overshoot on any bar or counter.
   - [ ] Confirm all 18 cities retain identical color, spelling, and country badge on every appearance and re-entry.
2. **Typography & Legibility Audit:**
   - [ ] Scrub frame-by-frame to confirm zero horizontal digit jitter (`tabular-nums` active).
   - [ ] Preview at **360px wide** (simulated mobile feed) to confirm city names, counters, Year readout, and `Y8` callout are effortlessly readable with sound off.
   - [ ] Check color contrast: `≥ 4.5:1` for all text; `≥ 3:1` for bars and gridlines; verify palette under Deuteranopia, Protanopia, Tritanopia, and grayscale.
   - [ ] Confirm zero text overlap between bar-end counters, the Year indicator, and the `Y8` callout at maximum `Y12` bar lengths.
3. **Motion & Pacing Audit:**
   - [ ] Confirm exact `30.00s` runtime, no dropped/duplicate frames, and smooth x-axis gridline glide.
   - [ ] Confirm `Y8` overtake z-order (challenger passes cleanly on top) and full `2.0s` spotlight hold.
   - [ ] Confirm `4.8s` final hold and clean loop transition back to `Y1`.
   - [ ] Confirm zero flashing > 3 Hz.

---

## 7. Reduced-Motion & Accessible Fallback

### Web Embed (`prefers-reduced-motion: reduce`)
* **Never autoplay** the animated video when `prefers-reduced-motion: reduce` is active.
* Automatically present a **static, high-resolution editorial summary graphic** (with an explicit opt-in *"Play 30s animation"* button for users who choose to watch it):
  * **Panel A (Primary):** Static **Year 12 Top-10 ranked bar chart** using the exact same persistent colors, zero baseline, and `Y1 → Y12` rank-delta pills (`▲`, `▼`, `NEW`), plus an inline annotation marking the `Y8` overtake.
  * **Panel B (Trajectory):** Compact 3-milestone slopegraph or summary strip (`Y1` → `Y8 overtake` → `Y12`) for the top contenders so the temporal story is preserved without continuous motion.
* **Player controls (WCAG 2.2.2):** On standard embeds where muted autoplay is enabled, always expose keyboard-accessible **Pause / Play** controls and a scrubber; never trap users in an unstoppable loop.

### Screen Reader, Keyboard, and Data Accessibility
* **Accessible summary:** Provide a concise `aria-describedby` summary (or visible editorial caption) stating the metric, timeframe, the `Y8` overtake (cities and values), and the `Y12` Top 3.
* **Full semantic data table:** Include a collapsible `<details>` block (*"View full 18-city, 12-year ridership table"*) directly beneath the web embed containing a properly marked-up HTML `<table>` (`<caption>`, `<th scope="col">`, `<th scope="row">`, consistent units) plus a **Download CSV** link. This ensures screen-reader users and researchers can inspect all 18 cities—including ranks #11–#18—without relying on the video.
* **Social feed accessibility:** Populate platform alt-text / description fields with the headline takeaway, the `Y8` overtake details, and the `Y12` Top 3 figures.
