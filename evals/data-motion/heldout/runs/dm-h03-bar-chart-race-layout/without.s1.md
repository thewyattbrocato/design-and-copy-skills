# Railspan Review: Animation, Pacing, and QA Specification
**Asset:** 30-second silent-first municipal rail ridership video (12 years, 18-city dataset, Year-8 #1 overtake)  
**Channels:** Web article embed (`16:9`) + Social feeds (`4:5` primary; `1:1` / `9:16` optional crops)

---

## 1. Visible Rows & Dataset Framing

* **Show Top 10 cities** on `16:9` web embeds and `4:5` social feeds (**Top 8** if producing a tight `9:16` vertical cut with heavy platform UI chrome).
* **Why not all 18:** Displaying 18 bars in a mobile viewport compresses bar height and label typography below legible minimums and makes rank swaps impossible to track in 30 seconds.
* **Honest framing of the cutoff:** Subtitle explicitly states scope (e.g., *"Top 10 of 18 global municipal rail networks · Annual ridership (billions of trips)"*).
* **Cutoff boundary & entry/exit behavior:**
  * Render a subtle dashed/hairline cutoff rule below Row 10 with a muted footer note (*"Showing top 10 of 18 tracked networks"*).
  * Cities rising from #11 into #10 slide up from a clipped mask directly below Row 10 while fading `0% → 100%` opacity over `400 ms`. Cities dropping to #11 slide down into the mask and fade `100% → 0%`. Never teleport rows in or out.

---

## 2. Identity Constancy Across 12 Years

Viewers tracking moving bars without voiceover rely on stable visual anchors. Every city must retain a **persistent identity** across all 12 years:

* **Data-keyed binding:** Bind every bar, label, swatch, and counter to an immutable `city_id`—never to rank index.
* **Color strategy (restrained, never rank-based):**
  * Do **not** assign 18 unique rainbow hues (fails colorblindness and creates visual noise) and **never** recolor bars based on current rank.
  * **Recommended approach:** Assign a restrained **2-tier editorial palette**:
    1. **Focus pair:** Two distinct, high-contrast, colorblind-safe accent colors reserved exclusively for the **incumbent #1 (Years 1–7)** and the **challenger that overtakes in Year 8** (e.g., deep cobalt vs. warm vermilion/ochre).
    2. **Field networks:** Muted neutral slate/stone—or at most 3 low-saturation regional tints (Asia-Pacific, Europe, Americas) if regional grouping is editorially relevant—so the #1 race remains legible at a glance.
* **Bar-anchored labels:**
  * Place city names in a **fixed-width left gutter** (right-aligned against the `x = 0` axis line) with a small persistent color swatch or 2–3 letter city/ISO code badge.
  * Each label moves strictly in vertical lockstep with its bar's center (`y` position). Keeping labels outside the bars prevents truncation and overlap on shorter lower-ranked bars.
* **Naming consistency:** Use one canonical network/city label for all 12 years (no mid-clip abbreviations or renames). Footnote any system mergers or reporting-boundary changes in the companion article methodology.

---

## 3. Data Honesty & Scale Rules

* **Strict zero baseline:** `x = 0` is locked on the left axis at all times. Never truncate the horizontal axis; bar length must remain strictly proportional to annual ridership.
* **Dynamic x-axis scaling with moving gridlines:**
  * Let the x-axis maximum expand smoothly across the 12 years so the #1 bar occupies **82–88%** of the plot width (leaving 12–18% right headroom for value labels).
  * **Mandatory honesty cue:** Vertical gridlines and numeric axis ticks must glide leftward smoothly as the scale expands (new ticks fade in from the right; crowded ticks fade out cleanly). Without moving gridlines, viewers misread an expanding #1 bar as stagnant.
* **No elastic/overshoot easing on data:** Never apply spring or bounce curves to bar lengths—overshooting invents ridership peaks that do not exist in the dataset.
* **Annual interpolation honesty:** Linearly (or gently `ease-in-out`) interpolate bar lengths between discrete annual totals, and keep rank order synchronized with the exact interpolated value at every frame.

---

## 4. 30.0-Second Timeline & Rank-Swap Pacing

**Master cadence:** `30.0s` exact (`900 frames @ 30 fps` or `1,800 frames @ 60 fps`; render at 60 fps if smooth sliding is prioritized, or 30 fps for sharper text under aggressive social re-encoding).

| Segment | Timecode | Duration | Cadence / Behavior |
| :--- | :--- | :--- | :--- |
| **Opening Hold (Year 1)** | `00.0s – 02.0s` | `2.0s` | **Instant Frame 0 hook.** Full title, subtitle, units, Year 1 bars, and source visible immediately—no blank fade-in or title card. |
| **Years 1 → 7 (6 transitions)** | `02.0s – 12.8s` | `10.8s` | **`1.80s` per year:** `1.15s` smooth value/rank transition + `0.65s` micro-settle plateau so viewers can read updated figures. |
| **Year 7 → 8 Overtake** | `12.8s – 17.2s` | `4.4s` | **`1.60s` slowed crossover** + **`2.80s` hold & callout** on Year 8 (detailed below). |
| **Years 8 → 12 (4 transitions)** | `17.2s – 24.8s` | `7.6s` | **`1.90s` per year:** `1.20s` transition + `0.70s` micro-settle plateau to show post-overtake separation cleanly. |
| **Final Hold (Year 12)** | `24.8s – 30.0s` | `5.2s` | **Full freeze on Year 12** with final lead takeaway and source lockup. No fade-to-black or logo-only end card. |

### Rank-Swap Mechanics
* **Triggering:** Trigger a vertical swap at the **exact interpolated crossing point** where City B's value exceeds City A's value—not prematurely at the start of the year step.
* **Swap duration & easing:** `450–550 ms` using smooth symmetric easing (`cubic-bezier(0.4, 0, 0.2, 1)`). Extend to `650–700 ms` for the Year-8 #1 overtake.
* **Z-order & occlusion:** The overtaking bar (moving upward) renders on top with a subtle `1.5–2px` background-colored halo/stroke so crossing bars stay crisp and never visually merge.
* **Tie-breaking:** Apply a deterministic rule (prior-year rank, then alphabetical) to prevent single-frame jitter on ties.

---

## 5. Handling the Year-8 Overtake & End of Clip

### Year-8 Overtake (`12.8s – 17.2s`)
1. **Slow the pass (`12.8s – 14.4s`):** Extend the Year 7 → 8 transition to `1.60s` so the viewer's eye easily tracks the #2 bar rising past #1.
2. **Visual emphasis:** At the crossing moment, keep the new #1 bar on top (`z-index`), apply a subtle luminance/border highlight (`300 ms`), and gently dim rows #3–10 by `15–20%` opacity during the hold.
3. **Silent-first callout (`14.4s – 17.2s`, `2.80s` hold):** Display a concise, anchored callout badge next to or just below Row 1—**max 8–10 words** so it is comfortably readable at ~3–4 words/sec with sound off:
   > **Year 8: [City B] takes #1**  
   > `X.XXB rides (+X% YoY)`
4. **Clean exit:** Fade the callout out over `300 ms` and restore rows #3–10 to `100%` opacity as Year 9 begins.

### End of Clip (`24.8s – 30.0s`, `5.2s` hold)
* **Hold on the complete Year 12 chart** through `30.0s`. Web players that pause on the final frame—and social viewers glancing back—must see a finished, self-contained graphic rather than a black screen or logo slate.
* **Summary takeaway:** Fade in a compact editorial kicker in the lower-right negative space (e.g., *"[City B] finishes #1 (+X% over 12 years), leading [City A] by X.XXB rides"*).
* **Loop hygiene:** Do **not** animate a reverse rewind back to Year 1. The `5.2s` hold provides enough visual closure for a clean cut back to `00.0s` on auto-looping social feeds.

---

## 6. Counters, Period Labels & Layout Hygiene

* **Tabular numerals (mandatory):** Apply `font-variant-numeric: tabular-nums` (or monospaced lining figures) to every bar counter, axis tick, and year label so digits never jitter horizontally while updating.
* **Units & precision:** Lock one consistent unit and decimal format across the entire clip (e.g., **billions to 2 decimals: `3.42B`** or **millions to nearest 10M: `3,420M`**). Never switch units mid-clip or mix decimal precisions across rows.
* **Value-bar lockstep:** Bar counters update continuously in sync with bar width and land on the exact published annual figure during each year's settle plateau.
* **Period (Year) indicator:**
  * Place a large, high-contrast year label (`20XX`) in a fixed, unoccluded anchor (top-right header or lower-right negative space below shorter bars).
  * Pair it with a **12-tick timeline progress bar** (Year 1 → Year 12) featuring a subtle highlighted pip on **Year 8**. This gives silent viewers immediate spatial orientation for elapsed time and the pivotal year.
* **Safe zones & typography:**
  * **Web (`16:9`, 1920×1080):** Keep all text and source credits at least `72px` above the bottom edge to clear embedded video scrubbers.
  * **Social (`4:5`, 1080×1350 / `9:16`, 1080×1920):** Keep all chart elements clear of platform overlays (top `12%`, bottom `18–20%`, right `12%` on vertical feeds).
  * **Minimum type sizes (at 1080px width):** Title `≥ 44px`, city labels `≥ 26px`, bar values `≥ 24px`, axis/source footer `≥ 20px`.
  * **Contrast:** Minimum `4.5:1` for all text and labels; `≥ 3:1` for bar fills against the canvas background.

---

## 7. Export & QA Specification

### Encoding & Delivery Targets
| Parameter | Web Embed Master | Social Feed Master |
| :--- | :--- | :--- |
| **Container / Codec** | MP4 (`H.264`, High Profile) + WebM (`VP9`/`AV1`) | MP4 (`H.264`, High Profile) |
| **Pixel Format / Color** | `yuv420p`, Rec. 709 (tagged explicitly to prevent gamma shift) | `yuv420p`, Rec. 709 |
| **Resolution / Aspect** | `1920×1080` (`16:9`) | `1080×1350` (`4:5`) primary |
| **Frame Rate** | `30 fps` (or `60 fps` master) | `30 fps` |
| **Target Bitrate** | `6–8 Mbps` VBR (2-pass), `faststart` (`moov` atom at front) | `8–10 Mbps` VBR (resists social re-encoding blur) |
| **Audio Track** | **Omitted** (true silent file) | Silent `AAC` track only if a target platform rejects video-only containers |
| **Poster Frame** | `poster.webp` / `poster.jpg` exported from **Year 1** or **Year 12** (full title + data visible; never blank) | Same clean thumbnail frame |

### Pre-Publish QA Checklist
1. **Data accuracy audit:** Spot-check rendered frames at **Year 1 (`01.0s`)**, **Year 7 (`12.5s`)**, **Year 8 (`15.5s`)**, and **Year 12 (`27.0s`)** against the source CSV—verify rank order, city names, and exact rounded figures for all 10 visible rows.
2. **Proportionality check:** Measure pixel widths of Row 1 vs. Row 10 at Year 1 and Year 12 to confirm `width_ratio == value_ratio` (true zero baseline).
3. **Collision & jitter audit:** Scrub frame-by-frame through the busiest multi-swap year and the Year-8 overtake. Confirm zero label overlaps, zero right-edge value clipping, and zero horizontal digit jitter.
4. **Muted mobile legibility test:** Play the exported MP4 muted on a phone screen at arm's length at 1x speed. Confirm a first-time viewer can state (a) what is measured, (b) who won in Year 8, and (c) who finished #1—without pausing.
5. **Compression artifact check:** Inspect thin gridlines, tabular digits, and saturated accent bars (especially reds/oranges under `4:2:0` chroma subsampling) after a test upload to staging/social draft.
6. **Safe-zone overlay test:** Preview with actual web player controls and social UI chrome overlaid to confirm no text or year indicator is covered.

---

## 8. Reduced-Motion & Accessible Fallback

### Reduced-Motion Handling (`prefers-reduced-motion: reduce`)
* **Web embed behavior:** Do **not** autoplay the 30-second video when `prefers-reduced-motion: reduce` is active. Render the static fallback by default, with an explicit **"Play 30s animation"** button if the user chooses to watch.
* **Static editorial fallback (zero motion):**
  * **Primary graphic:** A clean **two-panel visual** pairing a **Year 12 ranked bar chart (Top 10)** with a **12-year slopegraph or bump chart** tracing the Top 10 trajectories and calling out the **Year-8 overtake** directly on the crossing lines.
  * **Optional web enhancement:** A keyboard-accessible **discrete year stepper** (`< Year 1 … Year 12 >` + direct jump button to `Year 8`) that updates the chart in instant static snaps with no sliding transitions.

### Accessibility Package (WCAG 2.1 AA)
* **Web player controls:** Include native or custom `Play/Pause` and timeline scrubber (`WCAG 2.2.2 Pause, Stop, Hide`), `muted`, and `playsinline`. Never trap the user in unpausable looping motion.
* **Full data table & download:** Provide a semantic HTML `<table>` (inside a collapsible `<details>` block or companion data drawer) containing **all 18 cities across all 12 years** with proper `<th scope="col">` / `<th scope="row">` headers and a CSV download link.
* **Silent-video text alternative / alt text:** Because the video has no audio track, captions alone do not make it accessible to blind or low-vision readers. Ship:
  1. **Concise `aria-label` / social alt text** stating the metric, timeframe, Year-1 leader, Year-8 overtake, and Year-12 leader + figure.
  2. **Structured text summary** below the embed (or in the social post/thread) listing the Year-1 leader, the Year-8 overtake details, and the final Year-12 Top 5.
* **Color-independence check:** Verify all frames and static fallbacks in deuteranopia, protanopia, and tritanopia simulators. Never rely on color alone to signal the Year-8 overtake—pair color with rank position (`#1`), direct city label, and the text callout.
