Here are the data-communication, motion, and accessibility flaws in the rough cut, ranked **worst-first** by how severely they mislead or block comprehension, followed by concrete fixes and a revised beat sheet.

---

### 1. Unexplained 4x One-Time Bequest Spike (Active Distortion & Scale Compression)
* **Data flaw:** A single estate bequest in Q3 Year 3 quadruples total funding. Left unexplained, viewers will misread it as a massive surge in recurring program funding—or a catastrophic collapse in Q4 Year 3. Worse, fitting a 4x spike onto a single linear Y-axis compresses the other 19 quarters of all 7 programs into the bottom 25% of the chart, wiping out readable trend differences.
* **Motion flaw:** Rocketing past the largest visual anomaly in the dataset at constant speed gives viewers no time to register *why* the chart suddenly blew up.
* **Concrete fix:**
  * **Separate or contextualize the outlier:** Either plot recurring program funding on the main chart and call out the one-time bequest separately (e.g., an annotated overlay bar or side callout: *"+$XM one-time estate bequest, excluded from recurring baseline"*), or—if it must stay on the same axis—draw a faint dashed recurring-trend reference line underneath and attach a direct label at the Q3 Year 3 peak.
  * **Add a narrative beat:** Ease into Q3 Year 3, pause for **2.0–2.5 seconds** as the bequest callout fades in at the peak, then resume drawing.

### 2. Unfinished Projections Disguised as Verified Actuals (Credibility Failure)
* **Data flaw:** Rendering the final 2 projected quarters at full stroke weight, full saturation, and full opacity—differentiated only by a faint dash—makes unverified forecasts look like audited historical numbers. In an annual report, this is a serious honesty and trust issue.
* **Motion flaw:** Drawing projections at the exact same speed and cadence as past quarters erases the boundary between fact and estimate.
* **Concrete fix:**
  * **Clear visual break:** Place a vertical divider at the end of Q2 Year 5 labeled **`Actuals | Projected`** with a lightly tinted or hatched background band across the final 2 quarters.
  * **Distinct styling:** Render projected segments thinner (e.g., 1.5px vs. 2.5–3px), lower opacity (~50%), with an unmistakable high-contrast dash and hollow endpoint rings (plus a shaded confidence range if available).
  * **Motion break:** Pause **0.5–0.8 seconds** at the divider while the `Projected` zone and label appear, then draw the final 2 quarters slower or via a softer fade-in.

### 3. 0.3-Second End Hold Before Hard Cut to Blank Logo (Zero Comprehension Time)
* **Data & motion flaw:** Finishing at 17.7s and hard-cutting to a blank logo at 18.0s gives viewers **300 milliseconds** to see the completed chart. Nobody can read final values, compare program rankings, or absorb the 5-year takeaway—and anyone who scrolls to the section after 18s sees only a blank logo.
* **Concrete fix:**
  * **Build in a real resting hold:** Finish all line animation by **13.0–13.5s** (or extend total runtime to 20–22s) so the completed, labeled chart holds completely still for **4.0–5.0 seconds**.
  * **End on the chart, not a blank screen:** Keep the completed chart—with a 1-sentence takeaway headline and the Lindenwood logo tucked quietly in the corner/footer—as the final resting frame (and poster image).

### 4. 7-Line "Spaghetti Chart" with a Color-Only Bottom Legend (Cognitive Overload & Colorblind Failure)
* **Data flaw:** Seven brightly colored lines competing simultaneously create visual clutter that is impossible to track in motion. Tucked into a small color-only legend at the bottom, viewers have to ping-pong their eyes between 7 moving lines and 7 tiny swatches—and colorblind or low-vision viewers cannot reliably tell 7 bright hues apart.
* **Motion flaw:** Animating all 7 lines simultaneously at high speed splits attention seven ways, ensuring viewers track none of them.
* **Concrete fix:**
  * **Create hierarchy (or use small multiples):** Highlight only the **1–3 focal series** (e.g., Total Recurring Funding + top 2 programs) in distinct, colorblind-safe hues while muting the remaining lines to light gray context—*or* group the 7 programs into 2–3 logical categories (or a small-multiples grid) if every program must be individually legible.
  * **Direct endpoint labels:** Replace the bottom legend with direct right-hand labels (`Program Name — $X.XM`) positioned next to each featured line's endpoint (with collision avoidance), paired with redundant encodings (line weight/markers) so color is never the sole differentiator.

### 5. No Playback Controls, Autoplay Trap, and No Companion Text or Data Table (Accessibility & Web UX Failure)
* **Accessibility & UX flaw:**
  * Auto-playing a >5-second animation with no pause/stop/scrub control fails **WCAG 2.2 SC 2.2.2 (Pause, Stop, Hide)** and frustrates anyone who wants to inspect a specific quarter or experiences motion sensitivity.
  * Having no companion text or table locks out screen-reader users, readers with `prefers-reduced-motion: reduce`, and donors/board members who want exact figures to scan, copy, or verify.
* **Concrete fix:**
  * **Player controls & reduced motion:** Add visible Play/Pause, Replay, and scrub controls. Respect `prefers-reduced-motion: reduce` by rendering the static, fully annotated final chart (SVG/PNG) instead of auto-playing video.
  * **Companion summary + data table:** Place a takeaway-led title and a 2–3 sentence text summary right next to the clip, plus a collapsible/accessible HTML data table (with CSV download) listing all 20 quarters by program, explicitly flagging the Q3 Year 3 bequest and the projected Q3–Q4 Year 5 cells.

### 6. Uniform Fast Linear Speed with No Opening Orientation (Flat Pacing & Axis Disorientation)
* **Motion flaw:** Starting immediately at full linear speed gives viewers zero time to read the title, Y-axis units, or X-axis time span (5 years / 20 quarters) before lines start racing across the frame. Uniform speed also gives every quarter identical visual weight, flattening the story.
* **Concrete fix:**
  * **Orient before animating:** Show the takeaway title, Y-axis scale/units (with an honest zero baseline), and clean year labels (`Y1`–`Y5` with subtle quarterly ticks) for **1.5–2.0 seconds** before any line draws.
  * **Use eased, beat-driven pacing:** Replace linear constant speed with eased motion segmented into clear story beats.

---

### Revised Cut Beat Sheet (18–20 Seconds)

| Timecode | Beat | Visual & Motion Action |
| :--- | :--- | :--- |
| **0:00 – 0:02.0** | **Orient** | Static frame establishes takeaway headline, Y-axis ($M, zero baseline), `Y1–Y5` X-axis, and subtle corner logo. No lines moving yet. |
| **0:02.0 – 0:05.5** | **Baseline Trend (Y1–Q2 Y3)** | Draw focal line(s) smoothly with eased pacing; background/secondary programs stay muted gray. |
| **0:05.5 – 0:08.5** | **Bequest Callout (Q3 Y3)** | Ease into Q3 Y3 spike; **hold ~2.2s** while direct annotation fades in explaining the one-time estate bequest (with recurring baseline visible). |
| **0:08.5 – 0:11.0** | **Post-Bequest Growth (Q4 Y3–Q2 Y5)** | Resume eased draw across verified historical quarters to Q2 Y5. |
| **0:11.0 – 0:13.5** | **Projected Window (Q3–Q4 Y5)** | Brief **0.6s pause** as `Actuals \| Projected` vertical rule and tinted zone appear; draw final 2 quarters slower in thinner, 50%-opacity dashed stroke with hollow endpoints. |
| **0:13.5 – 0:18.5** | **Final Hold & Labels** | Direct endpoint labels (`Program + $ value`) fade in cleanly; **hold 4.5–5.0s** on the completed chart. Freeze on this frame (no cut to blank logo). |

### Page-Level Delivery Checklist
* **Poster & end frame:** Identical to the 0:18.5 completed, annotated chart.
* **Controls:** Play/Pause, Replay, and timeline scrubber; static fallback for `prefers-reduced-motion: reduce`.
* **Companion content:** 2–3 sentence written summary + accessible HTML table (and CSV export) with explicit footnotes on the Q3 Year 3 bequest and Q3–Q4 Year 5 projections.
