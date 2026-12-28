Assuming a silent-first embedded clip on a public annual report web page (with print/PDF and reduced-motion readers). All timings below are **starting points**; replace bracketed fields (`[unit]`, `[source]`, `[as of date]`) with verified values.

### Flaws Ranked Worst-First & Concrete Fixes

1. **Unfinished 2-quarter projection blends into verified actuals (Data honesty — Critical)**
   - **Flaw:** Drawing the final 2 projected quarters at the same solid weight, full opacity, and continuous speed—differing only by a faint dash—makes estimates read as realized funding while in motion.
   - **Fix:**
     - *Visual separation:* Render the last 2 quarters with a lighter stroke weight, reduced opacity (`~55–65%`), a clearly distinct dash pattern, hollow endpoint markers, a subtle shaded background band covering the projected window, and an explicit inline label (`Projected — [as of date]`).
     - *Temporal separation:* Insert a `0.8 s` pause (`0.5–1.0 s` range) at the Year 5 Q2 boundary before drawing the final 2 quarters as a separate beat (`ease-out`) so the eye registers the shift from verified actuals to forecast.

2. **4× one-time estate bequest is raced past without pause or explanation (Data honesty — Critical)**
   - **Flaw:** Shooting past a 4× single-quarter windfall at uniform speed invites readers to mistake a non-recurring bequest for organic program growth or a sustained trend.
   - **Fix:**
     - Freeze at Year 3 Q3 for `1.5 s` (`0.8–1.5 s` range) with a crisp 2–5 word direct callout anchored to the peak (e.g., `One-time estate bequest (4×)`).
     - Keep the y-axis fixed and labeled from frame 0—never silently rescale the axis around the spike.

3. **Unpausable autoplay, no companion text/table, and no reduced-motion fallback (Accessibility & non-motion parity — High)**
   - **Flaw:** At 18 seconds (well past the `~5 s` threshold for self-moving visuals), trapping annual-report numbers inside an unpausable autoplaying clip locks out screen-reader users, people who want exact figures, PDF/print readers, and anyone with `prefers-reduced-motion: reduce`.
   - **Fix:**
     - Expose visible, keyboard-accessible **Play / Pause**, **Scrub**, and **Replay** controls. Ship a meaningful static **poster frame** (the complete, annotated final chart—never a blank canvas).
     - Under `prefers-reduced-motion: reduce`, default to the static final chart with all labels and callouts intact (still allowing intentional Play).
     - Pair the clip on the page with a 2–3 sentence plain-language takeaway (covering the 5-year trend, the Year 3 Q3 bequest, and the 2-quarter projection) plus an accessible underlying data table citing `[unit]`, `[source]`, and `[as of date]`.

4. **Seven brightly colored lines plus a small bottom color-only legend (Apprehension & visual encoding — High)**
   - **Flaw:** Working memory cannot track seven saturated, competing lines drawing at once. A small color-only bottom legend forces constant eye ping-pong during playback and fails color-vision-deficient or monochrome readers.
   - **Fix:**
     - *First, test whether motion earns its keep:* Because annual-report readers compare 7 programs across 20 quarters at their own pace, **static small multiples** (or an interactive static chart + table) will usually communicate faster and more accurately than a video.
     - *If keeping the video:* Spotlight `1–2` focal series (e.g., total funding or the top 1–2 programs) in strong ink and drop the remaining `5–6` programs to muted gray context—or introduce program groups in sequential beats.
     - Replace the bottom legend with **direct endpoint labels** (with vertical collision avoidance so converging lines don't overlap), and pair hue with stroke weight, markers, or dash style so color is never the sole channel.

5. **Zero opening orienting hold and a 0.3 s cut to a blank logo screen (Time budget — Medium-High)**
   - **Flaw:** Spending `17.7 s` (`98.3%` of the clip) drawing leaves `0 s` to read the title, units, and axes before motion starts, and only `0.3 s` to inspect the finished chart before cutting to a blank logo screen.
   - **Fix:**
     - Add an **opening orienting hold** (`2.0 s`, `1.5–2.5 s` range) showing the headline takeaway, `[unit]`, fixed axes, and starting state before any line moves.
     - Add a **closing reading hold** (`3.5 s`, `2.5–4.0 s` range) frozen on the complete, labeled final chart with attribution (`[source]`, `[as of date]`). Place the foundation logo quietly in a corner of the final chart instead of cutting to a blank logo screen (or fade to the logo only *after* the full closing hold).

6. **Missing silent-first pacing and numeric hygiene (Comprehension polish — Medium)**
   - **Flaw:** A single unbroken sweep gives viewers no discrete time anchors and risks unreadable or jittering readouts if counters are added.
   - **Fix:**
     - Keep `linear` easing across equal quarterly intervals *within* the verified-actuals segments so draw speed matches true quarterly rates, while carving out the holds above.
     - Display a discrete quarter indicator (`Y1 Q1` … `Y5 Q4`—never interpolated fractions) and format any animated values with `font-variant-numeric: tabular-nums` matching source rounding precision.

---

### Revised 18-Second Cut Spec (Starting-Point Time Budget)

| Beat | Window | Duration | Easing | What happens on screen |
| --- | --- | --- | --- | --- |
| **1. Opening hold** | `0.0–2.0 s` | `2.0 s` | Hold | Full chart scaffolding: headline takeaway, `[unit]`, fixed y-axis, Y1–Y5 x-axis, and Y1 Q1 starting state. |
| **2. Actuals (Part 1)** | `2.0–6.5 s` | `4.5 s` | `linear` | Draws Y1 Q1 → Y3 Q3 (`~0.45 s/quarter`). Spotlight `1–2` focal lines with direct tip labels; `5–6` secondary lines muted gray. |
| **3. Bequest hold** | `6.5–8.0 s` | `1.5 s` | Hold | Freeze on Y3 Q3 peak; reveal crisp inline callout (`One-time estate bequest (4×)`). |
| **4. Actuals (Part 2)** | `8.0–11.2 s` | `3.2 s` | `linear` | Draws Y3 Q4 → Y5 Q2 at the same rate (`~0.45 s/quarter`); bequest callout remains anchored and subtly dimmed. |
| **5. Forecast boundary** | `11.2–12.0 s` | `0.8 s` | Hold | Pause at last verified quarter; fade in shaded projection band and `Projected` label. |
| **6. Projected 2 quarters** | `12.0–13.5 s` | `1.5 s` | `ease-out` | Draws Y5 Q3 → Y5 Q4 in lighter, dashed, muted stroke with hollow end markers. |
| **7. Closing hold** | `13.5–18.0 s` | `4.5 s` | Hold | Complete labeled final chart with `[source]`, `[as of date]`, and quiet corner logo (or `3.5 s` hold + `1.0 s` logo fade). |

### Pre-Ship Export & Page QA Checks
- **Frame 0 / Poster:** Shows complete annotated final chart (or opening scaffold with title, `[unit]`, and axes)—zero blank frames or overlapping labels.
- **Y3 Q3 frame:** Callout and displayed value match the raw source table to the exact unit and digit.
- **Y5 Q2 → Q3 boundary frame:** Visual distinction (`Projected` band, dashed muted stroke, hollow markers) and pause read clearly with sound off.
- **Final hold frame & page parity:** Ending values match the companion HTML data table, `prefers-reduced-motion: reduce` displays the static final chart immediately, and Play/Pause/Scrub/Replay work via keyboard.
