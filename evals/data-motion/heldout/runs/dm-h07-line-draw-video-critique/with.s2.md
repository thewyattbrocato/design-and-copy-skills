*Assumptions: silent-first embedded web clip on an annual report page; all durations below are starting points; replace bracketed placeholders (`[unit]`, `[source]`, `[as of date]`) with verified values.*

### Flaws Ranked Worst-First & Concrete Fixes

#### 1. Unfinished projections disguised as verified actuals *(Data honesty — Critical)*
- **Flaw:** The final 2 quarters animate at the same solid weight, full opacity, and continuous speed as the 18 verified quarters, differing only by a faint dash. In motion, uninterrupted momentum reads as audited fact rather than an estimate.
- **Fixes:**
  - **Temporal separation:** Insert a `0.5–1.0 s` pause at the boundary after the last verified quarter (Year 5 Q2) before revealing the 2 projected quarters as a distinct closing beat.
  - **Visual separation:** Render the projected segments at lighter stroke weight and reduced opacity (`~50–65%`), with a clear dash pattern, hollow endpoint markers, a subtle shaded background band spanning the final 2 quarters, and an explicit inline label (`Projected` / `Preliminary — [as of date]`).

#### 2. Racing past a 4× one-time estate bequest without slowing or explaining it *(Data honesty — Critical)*
- **Flaw:** Shooting past the Year 3 Q3 4× spike at uniform speed with no annotation invites readers to mistake a non-recurring windfall for sustained program growth (and leaves the spike unexplained on screen).
- **Fixes:**
  - **Inflection hold + direct callout:** Slow or pause for `1.0–1.5 s` (`0.8–1.5 s` range) at Year 3 Q3 and place a crisp 2–5 word callout anchored directly to the peak (e.g., `One-time estate bequest (4×)`).
  - **Keep context persistent:** Leave the callout visible (or softly dimmed) through the final hold so the anomaly remains explained at the end. Keep the y-axis fixed for the whole clip—never silently rescale mid-draw to hide or exaggerate the jump.

#### 3. Unpausable autoplay, no reduced-motion fallback, and data trapped in motion *(Accessibility & parity — High)*
- **Flaw:** An 18-second autoplaying clip (well past the `~5 s` threshold) with no pause control and no companion text or table excludes screen-reader users, `prefers-reduced-motion` visitors, anyone inspecting a specific quarter, and anyone printing or saving the annual report to PDF.
- **Fixes:**
  - **Controls & poster:** Expose keyboard-accessible **Play / Pause**, **Scrub / Seek**, and **Replay** controls. Set the video poster to the complete, labeled final chart (never a blank frame or logo).
  - **Reduced motion (`prefers-reduced-motion: reduce`):** Disable autoplay and display the accurate static final chart immediately by default, while still allowing the reader to press Play intentionally.
  - **Non-motion parity:** Place a concise plain-language takeaway directly beside or below the clip (summarizing the 5-year trend, the Year 3 Q3 bequest, and the 2 projected quarters) plus an accessible `tabular-nums` data table (or downloadable table) citing `[unit]`, `[source]`, and `[as of date]`.

#### 4. Seven saturated lines at once with a color-only bottom legend *(Comprehension & encoding — High)*
- **Flaw:** Drawing 7 brightly colored lines simultaneously over 20 quarters creates crossing trajectories that working memory cannot track in motion. A small color-only bottom legend forces constant eye ping-pong while the chart moves and breaks for color-vision-deficient readers.
- **Fixes:**
  - **Spotlight and mute:** Cap simultaneous active series to `1–2` focal lines (or total funding) in strong ink and drop the remaining programs into muted gray context—or introduce key programs in sequential beats rather than all 7 at once.
  - **Direct labels + redundant cues:** Drop the color-only legend. Attach direct labels to the leading tip (or final endpoint) of each focal line with gentle vertical collision avoidance, and pair hue with redundant encoding (stroke weight, endpoint markers, or line style).
  - **Question whether animation earns its keep:** On an annual report page where donors and board members compare exact funding across 7 programs at their own pace, **static small multiples** (7 aligned panels on a shared scale) plus a summary table usually communicate faster and more honestly than a video. Keep the clip only as a guided highlight paired with that static companion.

#### 5. No opening orienting hold and a 0.3 s cut to a blank logo screen *(Pacing & time budget — Medium-High)*
- **Flaw:** Spending `17.7 s` of `18.0 s` (98% of runtime) drawing lines leaves zero time to read the title, axes, and units before movement starts, and cuts to a blank logo `0.3 s` after the last point lands—erasing the finished chart before viewers can read the outcome.
- **Fix — Rebudgeted 18-second cut (starting-point timeline):**

| Window | Duration | Beat & Rules |
| --- | --- | --- |
| `0.0–2.0 s` | `2.0 s` (`1.5–2.5 s`) | **Opening orienting hold:** Show headline takeaway, `[unit]`, fixed axes, shaded projection band, and Year 1 Q1 starting state before lines move. |
| `2.0–7.0 s` | `5.0 s` | **Actuals, Y1 Q1 → Y3 Q3:** `linear` easing across equal quarters (zero bounce/overshoot) so speed matches real rate of change. |
| `7.0–8.3 s` | `1.3 s` (`0.8–1.5 s`) | **Bequest inflection hold:** Pause at Y3 Q3 with crisp inline callout (`One-time estate bequest`). |
| `8.3–12.3 s` | `4.0 s` | **Actuals, Y3 Q3 → Y5 Q2:** Resume `linear` progression through the remaining verified quarters. |
| `12.3–13.0 s` | `0.7 s` (`0.5–1.0 s`) | **Actual-to-forecast pause:** Hold at Y5 Q2 so the eye registers the end of verified data. |
| `13.0–14.5 s` | `1.5 s` | **Projected quarters, Y5 Q3 → Y5 Q4:** Draw in muted, dashed, lighter-weight style with hollow markers and `Projected` badge. |
| `14.5–18.0 s` | `3.5 s` (`2.5–4.0 s`) | **Closing reading hold:** Freeze on the complete, directly labeled final chart with `[source]` and `[as of date]`. Place the foundation logo subtly in a corner (or extend the clip after this hold rather than cutting away early). |

- **Typography hygiene:** If displaying a running quarter or value counter, use discrete period labels (e.g., `Y3 Q3`, never fractional dates) and `font-variant-numeric: tabular-nums` matched to source precision so digits do not jitter sideways.

### Pre-Export Frame QA
Before publishing the revised cut, inspect the **actual exported file** on four frames:
1. **Frame 0 (poster):** Clear title, `[unit]`, axes, and zero blank canvas.
2. **Year 3 Q3 frame:** Callout and displayed figures match the source table exactly.
3. **Year 5 Q2 → Q3 boundary:** Pause and visual shift (`Projected`, dashed/muted, shaded band) read clearly with sound off.
4. **Final hold frame (`14.5–18.0 s`):** Complete chart, zero colliding direct labels, attribution visible inside safe margins, and held long enough to read.
