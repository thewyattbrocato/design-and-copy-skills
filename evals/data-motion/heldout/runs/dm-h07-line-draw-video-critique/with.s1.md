*Assumption: this clip is a silent-first embedded video on a public annual-report web page that must also honor `prefers-reduced-motion: reduce` and serve readers who want exact numbers.*

### Flaws ranked worst-first (with concrete fixes)

#### 1. Unfinished projections blend into verified actuals (data honesty)
- **Flaw:** The final 2 quarters animate in at the same solid weight, full opacity, and speed as verified history, differing only by a faint dash. Viewers will read tentative estimates as confirmed funding.
- **Fix:** Separate actuals from projections **visually and temporally**:
  - *Visual:* Draw the final 2 quarters with a clearly dashed stroke, lighter weight, reduced opacity (`~55–65%`), hollow endpoint markers, a subtle shaded background band over the forecast window, and an explicit inline label (`Projected — [as of date]`).
  - *Temporal:* Insert a `~0.8 s` pause (starting point) at the boundary between Q2 Year 5 (last verified quarter) and Q3 Year 5 before drawing the projected quarters as a distinct closing beat.

#### 2. The 4× one-time bequest rockets past without explanation (data honesty)
- **Flaw:** Racing past a 4× Q3 Year 3 spike at uniform speed invites viewers to mistake a one-off estate bequest for organic growth or sustainable program capacity.
- **Fix:**
  - Pause at Q3 Year 3 for `~1.2–1.5 s` (starting point) and attach a crisp 2–5 word direct callout to the peak (e.g., `One-time estate bequest`).
  - Keep the y-axis honest with explicit `[unit]` labels; if the 4× spike compresses the other 19 quarters into illegibility, note the bequest's share inline or pair the total view with a recurring-funding baseline so the underlying trend remains readable.

#### 3. Seven competing bright lines and a color-only bottom legend fail comprehension (signal & format fit)
- **Flaw:**
  - **Format fit:** On an annual report page where readers compare programs, check exact figures, or print/export, a static small-multiple grid or labeled static chart + table answers the question faster than an 18-second video.
  - **Visual overload:** Drawing 7 saturated lines simultaneously exceeds working memory—viewers cannot track 7 moving trajectories at once.
  - **Legend ping-pong & color-only encoding:** A small color-only bottom legend forces viewers to look away from moving lines and fails for color-vision deficiency or grayscale print.
- **Fix:**
  - **Preferred structural change:** Make **static small multiples** (one panel per program on a shared y-axis, with the bequest and projection annotated) the primary annual-report graphic, and treat the clip as an optional overview.
  - **If keeping the video:** Spotlight `1–2` focal lines (e.g., Total Funding or the top 1–2 programs) in strong ink and mute the remaining series to calm neutral gray—or introduce series in sequential beats.
  - Replace the bottom legend with **direct labels** anchored to the leading tips (or final endpoints) with vertical collision avoidance, and differentiate focal lines by weight/marker/dash in addition to color.

#### 4. Unpausable autoplay and no text/table companion trap data inside motion (accessibility & control)
- **Flaw:** An 18-second autoplaying clip (well past the `~5 s` threshold) without a pause control removes user control, and omitting companion text, a data table, and a reduced-motion fallback hides all funding numbers from screen-reader, keyboard, print, and reduced-motion users.
- **Fix:**
  - **Controls & poster:** Disable unpausable autoplay; expose keyboard-accessible **Play / Pause**, **Scrub**, and **Replay** controls. Set the video poster frame to the **complete, annotated final chart** (never a blank or mid-draw frame).
  - **Reduced motion:** Under `prefers-reduced-motion: reduce`, render the static final annotated chart by default with zero autoplay or morphing (still letting users click Play intentionally).
  - **Non-motion parity:** Place a concise plain-language takeaway (covering the 5-year trend, the Q3 Year 3 bequest, and the 2-quarter projection) and an accessible underlying data table (with exact quarterly values, `[unit]`, and `Projected` flags) right alongside or directly below the clip.

#### 5. Zero opening orienting hold and a 0.3-second cut to a blank logo screen (pacing)
- **Flaw:** Using `17.7 s` of an `18.0 s` runtime (`98%`) to draw lines leaves zero time up front to read the title, axes, and units, and only `0.3 s` at the end before cutting to a blank logo screen—preventing viewers from reading the final state.
- **Fix:** Re-budget the clip so opening and closing reading holds are protected, using `linear` easing across equal quarterly intervals (zero bounce/overshoot). Keep the logo subtly in a corner of the closing chart—or add a `2.0 s` logo card *after* the closing hold (making the cut `20 s`) rather than cutting away at `0.3 s`.

---

### Revised 18-second cut spec (starting points)

| Beat | Time | Duration | Easing | What happens on screen |
| --- | --- | --- | --- | --- |
| 1. Opening orienting hold | `0.0–2.0 s` | `2.0 s` | — | Show title/takeaway, y-axis (`[unit]`), x-axis (Y1–Y5 quarters), and starting state before any line moves. |
| 2. Draw Q1 Y1 → Q3 Y3 | `2.0–7.5 s` | `5.5 s` | `linear` | Draw `1–2` focal lines (muted gray context for other programs) with direct leading-tip labels and `tabular-nums` period indicator (`Q1 Y1`…`Q3 Y3`). |
| 3. Anomaly hold (Q3 Y3) | `7.5–9.0 s` | `1.5 s` | — | Pause at the 4× spike; display direct callout (`One-time estate bequest`) with exact `[unit]` figure. |
| 4. Draw Q4 Y3 → Q2 Y5 | `9.0–12.0 s` | `3.0 s` | `linear` | Resume constant-rate draw through the last verified quarter. |
| 5. Actual-to-forecast pause | `12.0–12.8 s` | `0.8 s` | — | Hold at Q2 Y5 boundary so viewers register the shift from verified actuals to projection. |
| 6. Draw Q3–Q4 Y5 projection | `12.8–14.5 s` | `1.7 s` | `linear` | Reveal shaded forecast band, lighter dashed stroke (`~60%` opacity), hollow end markers, and `Projected` inline label. |
| 7. Closing reading hold | `14.5–18.0 s` | `3.5 s` | — | Freeze on the complete, directly labeled final chart with attribution (`[source]`, `[as of date]`) and subtle corner logo (no cut to blank). |

### Export QA before publishing
Inspect the **exported video file** on four exact frames plus reduced-motion mode:
1. **Poster / `0.0 s`:** Title, axes, units, and contrast are crisp; zero blank canvas.
2. **Q3 Y3 hold (`~8.0 s`):** Callout, period label, and plotted peak match the source table to the exact unit.
3. **Forecast boundary (`~12.4 s` and `~14.0 s`):** Visual shift to dashed/muted/shaded `Projected` styling reads clearly with sound off and in grayscale.
4. **Final hold (`14.5–18.0 s`) & `prefers-reduced-motion: reduce`:** All direct labels are collision-free, `tabular-nums` counters do not jitter, and reduced-motion renders the static final chart + companion takeaway and data table immediately.
