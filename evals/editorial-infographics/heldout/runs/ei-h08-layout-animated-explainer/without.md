### Data Summary & Visual Encoding

All derived figures below come strictly from your CSV (`Source: Metro Mobility Annual Log`):

| Year | Trips | YoY Change | YoY % | Bar Height (0–450K scale) |
| :--- | ---: | ---: | ---: | ---: |
| 2022 | 180,000 | — | — | 40.0% |
| 2023 | 245,000 | +65,000 | +36.1% | 54.4% |
| 2024 | 310,000 | +65,000 | +26.5% | 68.9% |
| 2025 | 402,000 | +92,000 | +29.7% | 89.3% |
| **2022–2025** | — | **+222,000** | **+123.3%** *(2.23×)* | — |

*(Note: 2023 and 2024 each added an identical +65,000 trips before 2025 accelerated to +92,000. That gives you a grounded editorial story without inventing outside explanations.)*

**Chart posture (editorial, not promotional):**
- **Form:** 4-column vertical bar chart with a **mandatory zero baseline** (`y = 0` to `450,000`, labeled hairline gridlines at `0`, `100K`, `200K`, `300K`, `400K`). Stopping the top gridline at `400K` with 10.7% headroom above `402,000` avoids wasted blank space while keeping `2025` visibly 2.23× taller than `2022`.
- **Color restraint:** Light neutral card surface, dark charcoal text, muted slate for `2022–2024`, and **one** heritage accent (e.g., deep transit teal or brick) reserved exclusively for `2025` and the total-growth endpoint. No gradients, drop shadows, glows, or animated bicycle illustrations.
- **Persistent frame:** Kicker (`METRO MOBILITY · ANNUAL RIDERSHIP`), conclusion-led headline (*"City bike-share trips more than doubled in three years"*), subtitle (`Annual recorded trips, 2022–2025`), and `Source: Metro Mobility Annual Log` footer remain legible from frame 0 through rest.
- **No auto-loop:** Plays **once**, lands on its complete finished state at **11.2 s**, and rests calmly for reading.

---

### Reveal Sequence & Timing (`14.0 s` Total)

Target **14.0 s** (centered inside 12–15 s) so the bars themselves move briskly (`550–750 ms`) while comprehension pauses create calm pacing rather than sluggish bars.

* **To hit 12.0 s:** trim Beat 0 by 0.2 s, Beats 1–3 pauses by 0.2 s each, Beat 4 pause by 0.2 s, and Beat 6 hold to 1.8 s.
* **To hit 15.0 s:** extend Beat 6 resting hold from 2.8 s to 3.8 s.

| Window | Beat | Visual Action | Easing & Duration | Editorial Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **0.0–1.2 s** *(1.2 s)* | **0. Axis & Frame** | Headline, subtitle, and source are **already painted at full contrast**. Zero baseline draws left-to-right (`0.2–0.7 s`). Hairline gridlines (`100K–400K`) stagger in by `80 ms` (`0.4–0.9 s`). Year labels (`2022–2025`) settle along the baseline (`0.7–1.1 s`). | `cubic-bezier(0.22, 1, 0.36, 1)` (decelerate, zero overshoot) | Calibrates the reader's eye to a true zero baseline before any data appears. |
| **1.2–2.8 s** *(1.6 s)* | **1. 2022 Baseline** | `2022` bar grows upward from `0` (`scaleY: 0 → 1`, `transform-origin: bottom`) over `550 ms` (`1.2–1.75 s`). Label `180,000` settles above the cap (`1.5–1.9 s`) with a quiet `Baseline` tag (`1.8–2.1 s`). Hold `700 ms`. | `cubic-bezier(0.22, 1, 0.36, 1)`, `550 ms` | Anchors `180,000` as the mental starting point. |
| **2.8–4.6 s** *(1.8 s)* | **2. 2023 Step** | `2023` bar rises to `245,000` (`2.8–3.4 s`). Cap label lands (`3.15–3.65 s`). Quiet delta `+65,000 · +36.1% YoY` fades in (`3.65–4.0 s`). Hold `600 ms`. | `cubic-bezier(0.22, 1, 0.36, 1)`, `600 ms` | Establishes the first year-over-year gain. |
| **4.6–6.4 s** *(1.8 s)* | **3. 2024 Climb** | `2024` bar rises to `310,000` (`4.6–5.2 s`). Cap label lands (`4.95–5.45 s`). Quiet delta `+65,000 · +26.5% YoY` fades in (`5.45–5.8 s`). Hold `600 ms`. | `cubic-bezier(0.22, 1, 0.36, 1)`, `600 ms` | Lets readers notice the steady `+65,000` repeat pace. |
| **6.4–8.8 s** *(2.4 s)* | **4. 2025 Peak** | `2025` bar rises in the single accent color to `402,000` (`6.4–7.15 s`). Cap label lands (`6.8–7.45 s`). YoY delta `+92,000 · +29.7% YoY` fades in (`7.45–7.85 s`). Pause `950 ms`. Prior bars stay at full readable contrast (muted slate, **not** dimmed out). | `cubic-bezier(0.22, 1, 0.36, 1)`, `750 ms` (slightly longer for emphasis) | Registers the focal year and its larger `+92,000` step. |
| **8.8–11.2 s** *(2.4 s)* | **5. Synthesis** | A thin `1.5 px` SVG bracket/connector line draws from the top of `2022` to the top of `2025` (`stroke-dashoffset`, `8.8–9.5 s`). Summary lockup **`+222,000 trips`** / **`+123.3% (2022–2025)`** settles in the reserved top-right KPI slot (`9.3–10.0 s`). Optional data-only note fades in (`10.0–10.4 s`): *"Added 65K trips/yr in 2023–24, then 92K in 2025."* | `stroke-dashoffset` `700 ms`, opacity `400 ms` | Connects first and last bars visually to prove the headline claim. |
| **11.2–14.0 s** *(2.8 s)* | **6. Resting Hold** | Complete chart holds motionless. Control button in the reserved corner slot switches from `Pause` to **`Replay`**. | Static (`opacity: 1`) | Preserves readability; never pulls the chart away mid-thought. |

**Layout stability rule (`CLS = 0`):** Pre-reserve fixed height/slots for the card (`aspect-ratio` or explicit plot min-height), top-right KPI callout, YoY sub-labels, and footer note so nothing reflows as text fades in.

---

### Number-Counter Behavior

Keep numeric motion subordinate to the bars so it reads like a newsroom graphic rather than a ticker or slot machine:

- **Typography & width locking:** Apply `font-variant-numeric: tabular-nums lining-nums` and reserve fixed width for the widest string (`402,000` / `+222,000`) so commas and changing digits cause zero horizontal jitter.
- **Per-bar cap labels (`180,000`, `245,000`, `310,000`, `402,000`):**
  - **Recommended:** Synchronize each cap label's count directly with its bar's own growth using the **exact same easing curve** (`cubic-bezier(0.22, 1, 0.36, 1)`) so the readout and bar height agree on every frame—never let a bar finish before its number or vice versa.
  - **Rounding/quantization:** Snap intermediate frames to the nearest **`1,000` trips** (`Math.round(v / 1000) * 1000`, or step in `5,000`s during fast mid-flight and `1,000`s in the final 25%). Counting single trips (e.g., `387,412`) creates illegible flicker and implies precision the CSV does not report.
  - **Exact terminal snap:** Force the literal target string (`180,000`, `245,000`, `310,000`, `402,000`, `+222,000`) when progress reaches `1`, eliminating floating-point rounding drift (like stopping at `401,999`).
- **Top-right KPI slot:** Either reveal **`+222,000`** once at Beat 5 (counting `0 → +222,000` in `1,000`-trip steps over `700 ms`, snapping to exact `+222,000`) **or** run a calm annual tracker (`180,000 → 245,000 → 310,000 → 402,000`, transitioning between years over `450 ms` each beat rather than resetting to `0` on every bar). Avoid animating both the cap label *and* a large duplicate hero counter at the exact same moment—pick one hero focal point at a time.
- **Percentages (`+36.1%`, `+26.5%`, `+29.7%`, `+123.3%`):** **Do not roll decimals.** Fade them in as static exact strings (`350–400 ms` opacity + subtle `4 px` vertical settle) after their bar or bracket lands. Rolling percentages distracts and blurs readability.
- **Forbidden effects:** No vertical slot-machine digit reels, no overshoot/rebound past `402,000`, no comma popping, and no `aria-live` announcements on intermediate ticks.

---

### Accessibility, Controls & Static Fallbacks

1. **Progressive-enhancement / no-JS fallback (static-first HTML):**
   - Render the **completed final state by default** in HTML and CSS (full-height bars, all values, YoY deltas, `+222,000 / +123.3%` summary, and source line). Never ship `height: 0` or `opacity: 0` in base markup waiting on JavaScript.
   - Only after JS loads, confirms reduced motion is *not* requested, and detects the card entering the viewport (`IntersectionObserver`, `threshold: 0.4`, trigger once) should it apply an enhancing `.is-animating` state and run the sequence from a single elapsed-time clock (`performance.now()` or Web Animations API). Failed JS, slow hydration, crawlers, RSS readers, and social previews always show the trustworthy final chart.
2. **`prefers-reduced-motion: reduce`:**
   - Skip the animation completely—keep the final resting state at `opacity: 1` with zero bar scaling, zero counter ticks, and zero stroke drawing.
   - Hide the `Replay` / `Pause` control when reduced motion is enabled.
   - Subscribe to `matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change', ...)` so toggling the OS preference mid-playback immediately snaps the card to its final state.
3. **Playback controls (WCAG 2.2.2 compliance):**
   - Because the auto-starting sequence runs longer than 5 seconds (`14.0 s`), include one compact, keyboard-reachable button (visible `:focus-visible` ring, ≥ 3:1 contrast) in a reserved header/footer slot: **`Pause`** while playing → **`Resume`** when paused → **`Replay`** once complete. Pair with an optional subtle **`Skip`** button (or allow `Escape` when focused inside the card) to jump straight to the final state.
   - Automatically pause on `document.visibilitychange` when the tab is hidden (or snap cleanly to the elapsed beat / finished state upon return so timers never burst).
4. **Screen readers & semantic data:**
   - Wrap the component in `<figure role="figure" aria-labelledby="bikeshare-title" aria-describedby="bikeshare-summary">`.
   - Give `id="bikeshare-summary"` a plain-language readout: *"Annual recorded bike-share trips rose from 180,000 in 2022 to 245,000 in 2023 (+36.1%), 310,000 in 2024 (+26.5%), and 402,000 in 2025 (+29.7%), an overall increase of 222,000 trips (+123.3%). Source: Metro Mobility Annual Log."*
   - Mark the animated SVG/plot container and counting display spans `aria-hidden="true"` so assistive tech never reads rapid counter ticks or fragmented SVG tick labels.
   - Include a collapsible `<details><summary>View data table</summary>...</details>` beneath the footer (with `<caption>`, `<th scope="col">`, and `<th scope="row">`) so both screen-reader users and sighted readers/analysts can inspect or copy the exact CSV values.
   - Do **not** wrap the counter in `aria-live="polite"`; only announce discrete manual actions if desired (e.g., `"Animation paused"` / `"Showing final values"`).
5. **Contrast, color-blind safety & special modes:**
   - Text (title, labels, YoY deltas, axis ticks, source): **≥ 4.5:1** contrast against the card background.
   - Bars, zero baseline, synthesis bracket, and focus ring: **≥ 3:1** non-text contrast (WCAG 1.4.11). Gridlines stay subtle hairline guides.
   - **Don't rely on color alone** for `2025`: reinforce with bolded `2025` year label, heavier cap value, and the terminal bracket endpoint.
   - **`@media (forced-colors: active)`:** apply a `1 px solid CanvasText` border/stroke to bars so filled columns remain visible in Windows High Contrast themes.
   - **`@media print` & static exports:** force final resting state, hide playback controls, set `print-color-adjust: exact`, and optionally support a `?static=1` query flag for deterministic Open Graph / newsletter screenshots.

---

### Implementation Notes & Anti-Gimmick Checklist

**Drive mechanics cleanly:**
- Keep a **single timeline clock** (`0 → 14000 ms`) via `requestAnimationFrame` (or Web Animations API `Animation` instances), computing every bar scale, label opacity, SVG `stroke-dashoffset`, and quantized counter purely as a function of `elapsedMs`. That makes Pause, Resume, Skip, Replay, reduced-motion changes, and tab switches deterministic and drift-free—never chain `setTimeout` calls.
- Animate **only `transform`, `opacity`, and SVG `stroke-dashoffset`** (avoid animating SVG `height` / CSS `height` to keep rendering crisp and smooth on mobile).

**Verify before shipping:**
- Confirm with Metro Mobility whether the counts cover calendar years (Jan–Dec) and whether fleet size, service area, or counting methodology stayed consistent from 2022–2025; if anything changed (e.g., e-bikes added), add a brief footnote rather than guessing.
- Avoid: truncated axes, bounce/spring curves, rolling decimal percentages, pulsing indicators, unverified causal copy (*"thanks to new bike lanes"*), or delaying headline/source visibility.

If you'd like, I can build this as a self-contained HTML/CSS/SVG/JS card once you share your preferred card aspect ratio/width, accent color (or brand palette), and exact program name (if different from "City bike-share program").
