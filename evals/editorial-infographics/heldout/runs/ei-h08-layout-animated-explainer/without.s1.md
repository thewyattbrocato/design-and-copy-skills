Here is a **14.0-second** editorial explainer card plan built around a **zero-based vertical column chart** (`0` to `450,000` trips) that lets the numbers earn credibility instead of relying on novelty effects.

---

### 1. Verified Data & Editorial Framing

Every figure on screen comes directly from the CSV—with careful separation between *absolute volume growth* and *percentage growth*:

| Year | Trips | Height (`0–450k` axis) | YoY Change (Trips) | YoY Change (%) | Editorial Role |
|---|---:|---:|---:|---:|---|
| 2022 | 180,000 | 40.0% | — | — | Starting baseline |
| 2023 | 245,000 | 54.4% | +65,000 | +36.1% | Fastest % jump |
| 2024 | 310,000 | 68.9% | +65,000 | +26.5% | Identical absolute step |
| 2025 | 402,000 | 89.3% | +92,000 | +29.7% | Focal year (largest volume jump) |

- **Three-year net change (2022 → 2025):** **+222,000 trips** (**+123.3%**, or **2.2×** 2022 ridership; ~30.7% CAGR).
- **The honest story to highlight:** Annual ridership rose by the exact same *count* in 2023 and 2024 (**+65,000 trips/yr**), then added **+92,000 trips** in 2025 (41.5% more trips added than in either prior year). Avoid saying "growth surged to its fastest rate in 2025"—2023 actually held the highest percentage rate (**+36.1%**).
- **Axis & headroom:** Start strictly at **`0`** (never truncate bar charts) with horizontal hairline ticks at **`0`, `150k`, `300k`, `450k`**. That gives ~10.7% headroom above 2025 so direct value labels never crowd the top border.
- **Keep totals separate:** Do **not** headline the four-year cumulative sum (`1,137,000` trips) inside a chart of annual totals; viewers routinely confuse cumulative and annual figures.
- **Suggested framing copy:**
  - Headline: *City bike-share trips more than doubled from 2022 to 2025*
  - Subtitle: *Annual completed trips, 2022–2025*
  - Permanent footer: *Source: Metro Mobility Annual Log* (if fleet size or station count changed over those years, consider a plain footnote noting that—without inventing numbers).

---

### 2. Visual System (Editorial, Not Gimmicky)

- **Color:** Neutral paper/surface card, subtle hairline gridlines, **one muted slate/ink tone** for 2022–2024, and **one restrained accent** (e.g., civic teal or forest green) reserved solely for 2025 and the 2022→2025 summary marker. No neon gradients, drop-shadow bounce, glowing bars, or stacked bicycle pictograms.
- **Typography:** Lock all numerals to `font-variant-numeric: tabular-nums lining-nums`. Keep axis ticks and source footer ≥ `12px`. Display full comma-separated values (`180,000`–`402,000`) directly above each bar on desktop (switch cleanly to `180k`–`402k` below `400px` viewport width if needed so adjacent labels never collide).
- **Motion discipline:** Compositor-only animations (`transform: scaleY()`, `translateY()`, `opacity`, SVG `stroke-dashoffset`). One calm ease-out curve throughout: **`cubic-bezier(0.22, 1, 0.36, 1)`**—**zero spring overshoot or bounce**, because overshooting a bar momentarily misrepresents the data.

---

### 3. 14.0-Second Reveal Sequence & Timing

Bars scale proportionally in duration (`320ms + 5.8ms × % height`) so taller bars don't shoot upward noticeably faster than shorter ones.

| Beat | Window | Duration | On-Screen Action | Motion / Easing | Purpose |
|---|---|---|---|---|---|
| **1. Frame & Trust Anchor** | `0.00s – 1.40s` | `1.40s` | Headline, subtitle, `0–450k` axis, year ticks (`2022–2025`), and **source line** fade in and lock still. | `opacity: 0 → 1` (`450ms`); gridlines draw left-to-right via `scaleX(0 → 1)`. | Establishes zero baseline, unit, and provenance *before* any data moves. |
| **2. Baseline (`2022`)** | `1.40s – 2.65s` | `1.25s` | **2022 bar** rises to `40.0%` (`1.40s–1.95s`, `550ms`). Label `180,000` settles (`1.95s–2.30s`). `0.35s` pause. | `scaleY(0 → 1)`, `transform-origin: bottom`, ease-out. Label fades + rises `6px`. | Sets a calm visual anchor to judge all subsequent growth. |
| **3. First Step (`2023`)** | `2.65s – 4.05s` | `1.40s` | **2023 bar** rises to `54.4%` (`2.65s–3.29s`, `640ms`). Label `245,000` + muted YoY tag `+65,000 (+36.1%)` settle (`3.29s–3.70s`). `0.35s` pause. | Same ease-out & muted bar tone. Optional quiet dashed tick extends from 2022's top edge. | Shows steady expansion with clear step height. |
| **4. Rhythm (`2024`)** | `4.05s – 5.55s` | `1.50s` | **2024 bar** rises to `68.9%` (`4.05s–4.77s`, `720ms`). Label `310,000` + YoY tag `+65,000 (+26.5%)` settle (`4.77s–5.20s`). `0.35s` pause. | Same ease-out & muted tone; visually matches the exact step height of 2022→2023. | Makes 2025's larger jump readable by pattern comparison, not hype. |
| **5. Focal Year (`2025`)** | `5.55s – 7.40s` | `1.85s` | Brief `0.15s` breath (`5.55s–5.70s`). **2025 bar** (accent color) rises to `89.3%` (`5.70s–6.55s`, `850ms`). Label `402,000` + YoY tag `+92,000 (+29.7%)` settle (`6.55s–6.95s`). `0.45s` pause. | Same curve; slightly longer travel keeps perceived velocity matched to prior bars. | Directs attention to the latest year with restraint—no glow, pulse, or bounce. |
| **6. Synthesis Callout** | `7.40s – 9.80s` | `2.40s` | Hairline bracket/slope connector draws from `2022` top to `2025` top (`7.40s–8.00s`, `600ms`). Summary line fades in: **`+222,000 trips (+123.3%, 2.2×)`** (`8.00s–8.45s`). `1.35s` settle. | SVG `stroke-dashoffset` line draw + `opacity` fade. | Connects four discrete bars into one verifiable takeaway *after* both endpoints exist. |
| **7. Reading Hold** | `9.80s – 14.00s` | `4.20s` | All elements rest completely still at 100% contrast. At `10.00s`, a quiet **Replay** button fades in opposite the source footer. **Stops permanently**—no auto-loop. | Subtle `opacity` only on the button; zero ongoing canvas motion. | Gives readers time to compare, verify, or screenshot without racing a loop. |

> **Need a tighter 12.0s cut?** Trim Beat 1 by `0.3s`, each intermediate hold (Beats 2–4) by `0.1s` (`-0.3s`), Beat 6 settle by `0.4s`, and Beat 7 hold from `4.2s` to `3.2s` (`-1.0s`). That saves `2.0s` without accelerating any bar rise.

---

### 4. Number-Counter Behavior (How to Avoid the "Odometer Gimmick")

Rapidly spinning integers from `0 → 402,000` look like a dashboard sales ticker and imply false precision (flashing fabricated values like `273,418` from an annual log of rounded thousands).

- **Recommended approach (Editorial stepped readout):**
  - Do **not** run spinning odometers on the four bar labels. Reveal each exact CSV number (`180,000`, `245,000`, `310,000`, `402,000`) via a clean `opacity` + `6px translateY` settle as its bar completes rising.
  - If you want a single focal hero readout above the chart (e.g., *"2025: 402,000 annual trips"*), cross-fade/slide strictly between the **four real CSV values** as each year lands so no invented intermediate figure ever appears on screen.
- **Fallback option (If stakeholders insist on animated counting):**
  - Animate **only the single active figure** (never four labels simultaneously), synchronized to that bar's exact duration and ease-out curve.
  - **Quantize to `1,000`-trip increments** (`Math.round(value / 1000) * 1000`) so trailing digits stay honest (`000`) and match the precision of the CSV.
  - Force the **final frame to assign the exact CSV string** verbatim—never trust floating-point interpolation at `t = 1`.
  - Keep **percentages (`+36.1%`, `+123.3%`)** completely static on reveal; counting percentages mid-rise is hard to parse and invites rounding flicker.
  - Lock width with `tabular-nums` so numbers never jitter horizontally.

---

### 5. Accessibility, Controls & Static Fallback

#### Progressive-Enhancement Static Default (No-JS / Crawler / Print Safe)
- Author the **initial HTML/CSS markup in the finished Beat 7 state**: all four bars at full height, exact value labels visible, YoY tags visible, summary callout visible, and source line rendered.
- Attach an `.is-animated` class via JS **only after** verifying: JavaScript ran, `IntersectionObserver` is available, and `prefers-reduced-motion` is `no-preference`.
- If JS fails, is slow, or gets stripped in an RSS/email preview, readers immediately see a complete, accurate chart—never empty axes or zero-height bars.

#### Reduced Motion (`prefers-reduced-motion: reduce`)
- Check via both CSS `@media (prefers-reduced-motion: reduce)` and JS `matchMedia` (listening for live preference changes).
- Immediately display the complete final static state with zero fades, counters, or draws. Omit auto-play and hide the Replay button (or replace it with no playback chrome) so nothing feels broken.

#### Viewport Trigger & WCAG 2.2.2 Playback Controls
- Start playback only when the card enters view (`IntersectionObserver`, `threshold: 0.45`) so it doesn't finish off-screen before the reader arrives.
- Because the animation exceeds 5 seconds, provide quiet, keyboard-focusable `<button>` controls with clear `:focus-visible` outlines:
  - **During playback:** `Pause` / `Resume` and `Skip to final` (snaps directly to Beat 7).
  - **After completion:** `Replay`.

#### Screen Readers & Semantic Data Access
- Wrap the card in `<figure aria-labelledby="bikeshare-title" aria-describedby="bikeshare-desc">` with `<figcaption>` containing the source credit.
- Mark decorative SVG gridlines, animated bar rects, bracket paths, and any visual counter layer `aria-hidden="true"`.
- **Never apply `aria-live="polite"` to a ticking number counter** (it floods assistive tech with bogus intermediate numbers). Keep an exact, static **semantic `<table>`** inside the figure—either visually hidden (`sr-only`) by default and/or surfaced through a subtle `<details><summary>View data table</summary>` disclosure right beneath the footer. Include columns: `Year`, `Annual trips`, `YoY change (trips)`, `YoY change (%)`, plus a net-change summary caption.
- If you want live feedback at all, announce **only** when the user explicitly clicks `Replay` or toggles the table—never interrupt page reading on initial auto-play.

#### Contrast, Color-Blindness & Print
- Text labels, axis ticks, and source footer meet **≥ 4.5:1** WCAG AA contrast; bars meet **≥ 3:1** non-text contrast against the card background.
- Encode 2025's emphasis redundantly—not by hue alone—using a bolder year label, darker/clearer luminance contrast against 2022–2024, and the connector endpoint.
- Add `@media (forced-colors: active)` outlines so Windows High Contrast preserves bar geometry, and `@media print` rules that force the Beat 7 state, hide playback buttons, and render clean grayscale-distinguishable borders.

---

### 6. Quick Editorial Trust Checklist (Do vs. Skip)

- **Do:** Start y-axis at `0`, credit `Metro Mobility Annual Log` from frame 0, settle on a `4.2s` static hold, stop cleanly with no loop, and expose the raw 4-row table in one click.
- **Skip:** Truncated axes, elastic bounce, rapid `0 → 402,000` casino counters, unrequested looping, mixing cumulative `1.14M` with annual bars, confetti/sparkles, or hiding the source until the final frame.
