Here are the data-communication and motion flaws in the rough cut, ranked from most damaging to least, followed by concrete fixes and a revised timeline.

---

### Flaws Ranked Worst-First

#### 1. Unexplained 4x bequest spike (scale distortion + zero narrative pause)
* **Data flaw:** A one-time 4x outlier stretches the y-axis by 400%, compressing the other 19 quarters and all 7 program lines into the bottom ~25% of the frame and hiding real multi-year trends. Without explanation, viewers will misread Q3–Q4 of Year 3 as sudden growth followed by a 75% collapse.
* **Motion flaw:** Drawing straight past the single biggest event in the dataset at uniform speed (~0.88s per quarter) leaves no time to register or interpret the anomaly.
* **Concrete fixes:**
  * **Separate or explicitly annotate the outlier:** Plot recurring program funding as the primary series and show the bequest either as a distinct annotated spike/callout (`"Q3 Y3: One-time estate bequest ($X.XM)"`) or toggle/inset the recurring baseline so underlying trends stay readable. (Keep an honest zero baseline; do not silently truncate the y-axis.)
  * **Add a dwell beat:** Decelerate into Q3 Year 3, **hold for 2.0–2.5 seconds** while highlighting the peak and revealing the one-time bequest callout, then resume.

#### 2. Unfinished projections disguised as verified actuals
* **Data flaw:** Rendering the final 2 projected quarters at the same line weight, full opacity, and visual prominence as audited actuals—differing only by a faint dash—presents forecasts as settled fact. In compressed web video or on mobile screens, a faint dash disappears.
* **Motion flaw:** Animating projections at the same speed and continuous stroke as actuals visually implies unbroken historical certainty.
* **Concrete fixes:**
  * **Draw a hard boundary:** Place a labeled vertical rule (`Actuals | Projected`) at the end of Q2 Year 5 and tint the final 2 quarters with a subtle shaded background zone (`Projected / Unaudited`).
  * **Change visual weight:** Drop projection opacity to ~55–65%, use a bold unmistakable dash/dot pattern, use open/hollow endpoint markers instead of solid dots, and include a range band if uncertainty bounds exist.
  * **Change motion treatment:** Pause ~0.6–0.8s when actuals finish so the audited endpoint lands, then reveal the 2 projected quarters via a slower, softer fade or wipe rather than the assertive draw-on stroke.

#### 3. 0.3-second end-state hold before cutting to a blank logo screen
* **Data flaw & motion flaw:** The final frame is the *only* moment viewers can compare all 5 years, read endpoints, and synthesize the takeaway. Cutting away after 300ms (roughly the length of a single blink) makes the entire preceding 17.7 seconds un-readable, and replacing the chart with a blank logo wastes the clip's prime screen time.
* **Concrete fixes:**
  * **Hold the finished chart for 4–6 seconds** with all key annotations and final values visible.
  * **Do not cut to a blank logo screen.** End and rest on the completed, annotated chart frame with a subtle Lindenwood Foundation wordmark in the corner.

#### 4. No playback controls, reduced-motion fallback, companion text, or data table
* **Data & accessibility flaw:** Autoplaying a fast data video with no pause/scrub/replay controls violates WCAG 2.2.2 (Pause, Stop, Hide) and locks every reader into one linear pace. Without companion text or a table, screen-reader users get nothing (WCAG 1.1.1), skimmers cannot grab the takeaway, analysts cannot verify exact figures, and users with `prefers-reduced-motion: reduce` are forced through fast motion.
* **Concrete fixes:**
  * **Add player controls:** Include play/pause, a scrubbable timeline, and replay; do not auto-loop. Serve the static, fully annotated final chart by default when `prefers-reduced-motion: reduce` is enabled.
  * **Add page-level companions:** Place a takeaway headline and 2–3 sentence summary next to the clip, plus an accessible HTML data table (visible or in an expandable `<details>` panel, ideally with a CSV download) covering all 7 programs across all 20 quarters, with footnotes flagging the Q3 Y3 bequest and the 2 projected quarters.

#### 5. Seven bright simultaneous lines with a small color-only bottom legend
* **Data flaw:** Seven equally bright, saturated lines create a "spaghetti chart" with no focal hierarchy and fail colorblind viewers (~8% of men). Tucking labels into a small color-only legend at the bottom forces constant eye-ping-pong between the legend and moving lines—impossible to decode in motion.
* **Motion flaw:** Animating all 7 lines simultaneously splits visual attention; viewers can reliably track only 1–2 moving paths at a time.
* **Concrete fixes:**
  * **Establish hierarchy or split the view:** Highlight 1–3 headline programs (or Total Funding + top 2 programs) in distinct, colorblind-safe hues and mute the rest to warm light gray—or switch to **small multiples** (or a stacked view if total composition is the story).
  * **Use direct labels:** Remove the bottom legend entirely. Place program names and final dollar values directly at the right end of each line (with collision spacing), and optionally let labels travel with the highlighted line heads during the draw.
  * **Stagger the reveal:** Draw the muted context lines first (or fade them in together), then animate the 1–3 featured lines sequentially so the eye always has one clear subject.

#### 6. Uniform fast linear speed with no establishing beat
* **Motion flaw:** Sweeping 20 quarters at one constant speed gives noise and signal equal time, feels mechanical, and—by starting immediately at 0.0s—gives viewers no time to read the title, y-axis units, or 5-year x-axis before lines start moving.
* **Concrete fixes:**
  * **Add a 1.0–1.5s establishing beat** showing the chart title (framed as the main takeaway), y-axis scale/units, and x-axis years before any line draws.
  * **Pace with easing:** Use `ease-in-out` curves between narrative beats—move briskly across steady quarters, slow and pause at turning points, and hold at the conclusion.

---

### Concrete Blueprint for the Revised Cut (~20 seconds)

| Time | Beat | Visual & Motion Action |
| :--- | :--- | :--- |
| **0.0–1.5s** | **Orient** | Static frame with takeaway title, y-axis units, 5-year x-axis, and shaded `Projected` zone on the right (`Actuals \| Projected` divider visible). |
| **1.5–4.5s** | **Years 1–3 (Q2)** | Draw muted context lines first (or together), then featured program line(s) with direct traveling labels, easing smoothly across steady growth. |
| **4.5–7.0s** | **Bequest Beat** | Decelerate into Q3 Y3 spike; **pause 2.0–2.5s**. Highlight peak and fade in callout: *"Q3 Y3: One-time estate bequest ($X.XM)."* |
| **7.0–11.0s** | **Year 3 (Q4)–Year 5 (Q2)** | Resume drawing through remaining audited actuals; ease to a brief **0.7s pause** at the `Actuals` boundary with audited values locked. |
| **11.0–13.5s** | **Projected Quarters** | Softly fade/wipe in the final 2 quarters at 60% opacity with bold dashes, open endpoint markers, and a clear `Projected` label. |
| **13.5–20.0s** | **Hold & Rest** | **Hold completed, directly labeled chart for 6.5s** with subtle corner logo. Stop on this frame (no cut to blank logo screen) with play/pause/replay controls and companion summary + HTML data table on the page. |
