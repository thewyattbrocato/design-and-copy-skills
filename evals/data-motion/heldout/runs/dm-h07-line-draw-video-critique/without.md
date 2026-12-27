Here are the data-communication and motion flaws in the rough cut, ranked from most damaging to least, followed by a concrete beat sheet for the revised cut.

---

### Ranked Flaws (Worst-First)

#### 1. Unexplained 4x one-time bequest distorts scale and falsifies the trend *(Data honesty + Motion pacing)*
* **What fails:** In Q3 of Year 3, a single one-time estate bequest causes a 4x spike that the line rockets past without slowing down or explaining it.
  * **Scale compression:** On a single linear Y-axis, a 4x spike squashes the other 19 quarters—and smaller program lines—into the bottom ~25% of the frame, making normal multi-year trends unreadable.
  * **False narrative:** Without separating one-time windfalls from recurring funding, viewers read Q3 Y3 as operational growth and Q4 Y3–Y5 as a severe funding collapse.
  * **Missed beat:** Passing the defining anomaly at uniform fast speed gives viewers zero time to register what happened.
* **Concrete fixes:**
  * **Separate recurring vs. one-time funding:** Plot recurring program funding on the primary readable scale and treat the Q3 Y3 bequest as an explicitly annotated outlier (e.g., a distinct marker/callout or a stacked/broken highlight showing `Recurring baseline` vs. `+$X.XM one-time estate bequest`). Also avoid plotting a "Total" line on the same Y-axis as 7 individual program lines—if both are needed, give Total its own top panel.
  * **Add a motion beat:** Ease into Q3 Y3, pause the playhead for **1.5–2.0s** while a concise on-chart callout appears directly at the peak (*"Q3 Y3: One-time estate bequest (4x)"*), then resume.

#### 2. Unfinished projections masquerade as verified actuals *(Data integrity + Motion encoding)*
* **What fails:** The final 2 quarters are unfinished projections, yet they animate at the same speed, stroke weight, and full opacity as 18 verified quarters—differing only by a faint dash pattern. In motion, a faint dash is nearly invisible, so the chart implies equal certainty for audited history and incomplete estimates.
* **Concrete fixes:**
  * **Mark the boundary:** Add a vertical divider at the end of Q2 Year 5 with direct header labels (`Verified actuals` | `Projected (unfinished)`) and a light tinted background zone over the final 2 quarters.
  * **Change the visual weight:** Draw projected segments at **45–60% opacity**, thinner stroke weight, wide high-contrast dashes (or a shaded estimate band), and hollow endpoint dots.
  * **Change the motion:** Pause **0.5–0.7s** at Q2 Y5 to land the verified record, then reveal the 2 projected quarters with a softer, slower fade/draw so the viewer feels the shift from fact to forecast.

#### 3. 0.3-second glimpse of the finished chart, no playback controls, and no companion text/table *(Readability + Accessibility)*
* **What fails:** The lines finish at 17.7s and cut to a blank logo screen at 18.0s—0.3 seconds is not enough time to read a single endpoint or compare programs. Worse, autoplaying without a pause control violates WCAG 2.2.2 (*Pause, Stop, Hide*) and harms motion-sensitive readers, while omitting companion text and a data table locks out screen-reader users and anyone who wants to inspect exact numbers without rewatching a video.
* **Concrete fixes:**
  * **Hold on the finished chart (don't cut to a blank logo):** Keep the completed, annotated chart on screen for **4–5 seconds**—or better, **stop and rest on the final chart frame** with the Lindenwood logo placed quietly in the footer/corner throughout.
  * **Add controls & reduced-motion fallback:** Provide Play/Pause, Replay, and a timeline scrubber. Respect `prefers-reduced-motion: reduce` by displaying the static, fully annotated final chart immediately.
  * **Add on-page companions:** Pair the clip with a 2–3 sentence key-takeaways summary above/below it and an accessible HTML data table (visible or in an expandable `<details>` toggle) listing exact quarterly/annual figures, with explicit footnotes for the Q3 Y3 bequest and Y5 Q3–Q4 projections.

#### 4. Seven-line "spaghetti chart" with all-bright colors and a small color-only bottom legend *(Visual hierarchy + Cognitive load + Accessibility)*
* **What fails:** Drawing 7 brightly colored lines at once forces viewers to bounce their eyes between moving lines and a tiny bottom legend while the clock is running. Equal brightness creates zero hierarchy (everything shouts), and relying on 7 colors alone fails color-vision deficiency (WCAG 1.4.1) and small screens.
* **Concrete fixes:**
  * **Replace the bottom legend with direct labels:** Put program names (and final values) directly at the right endpoint of each line, with collision spacing/leader lines where endpoints cluster.
  * **Restrain color or split into small multiples:**
    * *Option A (Single chart, focused story):* Highlight only the **1–3 key programs** in distinct, colorblind-safe hues; mute the remaining lines to light warm grays so they provide context without competing.
    * *Option B (All 7 programs matter equally):* Replace the single 7-line chart with **small multiples** (e.g., 7 compact panels on a shared scale, plus an optional Total panel) so each program's trajectory is immediately legible without tangled crossings.

#### 5. Uniform fast speed with no opening orientation or narrative staging *(Motion choreography)*
* **What fails:** Drawing all 7 lines simultaneously from 0.0s to 17.7s at one constant linear speed turns the animation into a mechanical screensaver. Viewers have no time at the start to read the title, axes, or units before lines race across the plot, and uniform velocity treats routine quarters and major inflection points identically.
* **Concrete fixes:**
  * **Orient first:** Hold the static frame (takeaway title, axes, units, year markers) for **1.0–1.5s** before any line moves.
  * **Stage and ease the motion:** Use smooth easing between narrative beats rather than linear speed. If using a single chart, draw the muted background lines first (or fade them in together) and animate the 1–3 spotlight lines with deliberate pauses at Q3 Y3 and Q2 Y5.

---

### Concrete Revised Cut Beat Sheet (~20s, Resting on Final Frame)

| Time | Visual & Motion Action | Purpose |
| :--- | :--- | :--- |
| **0.0–1.5s** | Show takeaway title, subtitle (units & date range), axes, and subtle Lindenwood footer logo. No lines yet. | Orients viewer to what is measured before motion starts. |
| **1.5–6.5s** | Draw Y1 Q1 → Y3 Q2 with gentle ease-in. Muted background programs (or small multiples) establish the baseline; 1–3 focus lines lead in color. | Establishes normal recurring funding trajectory at readable pace. |
| **6.5–8.5s** | Ease into **Y3 Q3**, pause playhead, and fade in direct callout: *"Q3 Y3: One-time estate bequest (+$X.XM)"* while keeping recurring baseline visible. | Explains the 4x anomaly so the subsequent return isn't misread as a drop. |
| **8.5–13.0s** | Resume drawing Y3 Q4 → Y5 Q2 (last verified quarter). Land with solid end-dots and brief **0.6s** hold. | Completes the audited historical record cleanly. |
| **13.0–15.5s** | Reveal vertical `Verified | Projected` divider and shaded forecast zone; softly fade/draw Y5 Q3–Q4 at 50% opacity with wide dashes and hollow dots. | Visually and kinetically separates unfinished projections from actuals. |
| **15.5–20.0s+** | Reveal direct end-labels with final figures; **stop and hold on the completed chart** (no cut to blank logo). Replay/Pause/Scrub controls remain accessible. | Gives viewers time to read, compare, and inspect—backed by the on-page summary and data table. |
