Plan for a **15.0-second** animated editorial explainer card (with a compact 12.0s option below) built around a single chronological column-chart spine from a true zero baseline.

---

### 1. Evidence Pack & Framing

Copy every supplied value verbatim and mark derived math separately.

| Year | Recorded Trips (supplied) | YoY Change *(derived)* | % vs. Prior Year *(derived)* | Bar Height on `0–450,000` Scale |
| --- | --- | --- | --- | --- |
| 2022 | `180,000` | — *(base year)* | — | 40.0% |
| 2023 | `245,000` | `+65,000` | `+36.1%` | 54.4% |
| 2024 | `310,000` | `+65,000` | `+26.5%` | 68.9% |
| 2025 | `402,000` | `+92,000` | `+29.7%` | 89.3% |

- **Overall change (2022 → 2025, derived from CSV):** `+222,000 trips` (`+123.3%`, or `2.2×` 2022 volume; 3-year CAGR `30.7%` if you want an optional footnote metric).
- **Attribution:** `Metro Mobility Annual Log`
- **Publish-readiness gaps (confirm before publishing; do not invent copy to fill them):**
  - `[city / program name]`
  - `[report date or edition]` and whether `2025` is final/audited or preliminary (if preliminary, draw the 2025 bar dashed/hollow and label it *preliminary*)
  - Trip scope/definition (e.g., calendar vs. fiscal year, completed rides, docked vs. e-bike) — do **not** claim causes such as fleet expansion, weather, or emissions savings unless sourced.
- **Recommended headline & subtitle:**
  - Headline: *“Annual bike-share trips more than doubled from 2022 to 2025”* (or *“…rose 123% from 2022 to 2025”*).
  - Subtitle: *“Annual recorded trips, 2022–2025 · Metro Mobility Annual Log”*

### Visual & Spine Restraint

- **Single topology:** Four equal-width vertical columns (`2022–2025`), equal 1-year spacing, growing upward from a fixed **`0`** baseline to a `450,000` ceiling with quiet gridlines at `0`, `150,000`, `300,000`, and `450,000` (leaves headroom above `402,000` for direct labels).
- **Palette (neutrals + 1 accent):** Off-white canvas (`#fafaf8`), primary ink (`#18181b`), secondary ink (`#52525b`), hairline rules (`#d4d4d8`), baseline columns 2022–2024 (`#64748b`, >4.5:1 on `#fafaf8`), highlight column 2025 and summary delta (`#1d4e89`). Pair color with text weight and explicit labels (`+123.3% vs. 2022`) so color never carries meaning alone.
- **Flat editorial marks:** No 3D bars, gradients, drop shadows, bike icons, or hero KPI boxes competing with the chart. Keep all text horizontal; on narrow mobile screens (`< 480px`) or `4:5` portrait exports, **recompose** into 4 horizontal bars growing left-to-right rather than shrinking the vertical chart.

---

### 2. Reveal Sequence & Timing (`15.0s` Total)

Use one calm, monotonic ease-out curve everywhere: **`cubic-bezier(0.22, 1, 0.36, 1)`** (no overshoot, bounce, or spring).

| Beat | Window | Duration | What Animates | Editorial Intent |
| --- | --- | --- | --- | --- |
| **1. Frame setup** | `0.0s – 1.5s` | 1.5s | `0.0–0.6s`: Headline & unit subtitle fade in (`opacity 0 → 1`, optional `6px` vertical settle). `0.5–1.5s`: `0` baseline draws left-to-right (`scaleX 0 → 1`), gridlines (`150k`, `300k`, `450k`) and all four year labels (`2022–2025`) fade in. | Reader understands metric, units, and time span before marks move. |
| **2. Sequential data reveal** | `1.5s – 8.5s` *(0.5s breath to `9.0s`)* | 7.5s | Chronological left-to-right rise from `y = 0` (`transform-origin: bottom`):<br>• **2022** (`180,000`): `1.5s – 3.1s` (1.6s, ~25%/s)<br>• **2023** (`245,000`): `3.0s – 4.7s` (1.7s, ~32%/s, 0.1s overlap)<br>• **2024** (`310,000`): `4.6s – 6.4s` (1.8s, ~38%/s, 0.1s overlap)<br>• **2025** (`402,000`): `6.3s – 8.5s` (2.2s, ~41%/s, 0.1s overlap) | Scaling durations slightly upward keeps travel speed even as bar height doubles. Optional muted YoY notes (`+65k`, `+65k`, `+92k`) fade in only after each bar settles. |
| **3. Takeaway & attribution** | `9.0s – 11.0s` | 2.0s | `9.0–9.8s`: Thin dashed hairline extends horizontally from the top of `2022` (`180,000`) to the `2025` column. `9.4–10.6s`: Derived delta fades in (`+222,000 trips · +123.3% vs. 2022`). `10.0–10.8s`: Full source/basis line settles at full contrast (`Source: Metro Mobility Annual Log · [edition/date] · Growth derived from 2022 baseline`). | Connects start and end visually so the viewer verifies the jump without trusting a slogan. *(If exporting as a standalone social video where viewers pause mid-clip, show a quiet source line from `0.0s`.)* |
| **4. Resting hold** | `11.0s – 15.0s` | 4.0s | Nothing moves. Final state holds cleanly; **no auto-loop**, no idle pulse. | Gives readers time to inspect exact figures and attribution. |

- **To tighten to `12.0s`:** Compress Beat 1 to `1.2s`, use `0.4s` overlap between consecutive bars (finishing at `6.5s`), run Beat 3 across `6.8s–8.5s`, and hold `8.5s–12.0s` (3.5s resting hold).
- **Trigger:** Play once when the card enters the viewport (`IntersectionObserver`, `threshold: 0.35`) so below-the-fold readers don’t miss the reveal.

---

### 3. Number-Counter Behavior

- **Single clock, zero drift:** Drive both bar height and counter text from one `requestAnimationFrame` timeline and one normalized eased value `p ∈ [0, 1]` using the exact CSV array `[180000, 245000, 310000, 402000]`. Do **not** run CSS bar transitions alongside a separate `setInterval` counter.
- **Anti-jitter typography:** Set `font-variant-numeric: tabular-nums lining-nums;` on all values, axis ticks, and labels, and anchor SVG text centered above each column (`text-anchor="middle"`) so digit-width changes never shift columns.
- **Calm transit rounding:** During `0 < p < 1`, display `Intl.NumberFormat('en-US').format(Math.round((target * p) / 1000) * 1000)` so trailing `,000` stays steady instead of flickering like a slot machine. Because all supplied values are exact multiples of `1,000`, transit precision never exceeds source precision.
- **Exact final snap:** When `p >= 1`, write the verbatim pre-formatted string (`"180,000"`, `"245,000"`, `"310,000"`, `"402,000"`) so floating-point error (e.g., `401,999`) can never linger.
- **No secondary counters:** Fade in derived deltas (`+65,000`, `+92,000`, `+222,000 trips / +123.3% vs. 2022`) as static text after settlement rather than spinning five numbers at once.
- **Even quieter editorial alternative:** If the publication prefers strict newsroom restraint, rise each bar with no running digit at all and fade in the exact final figure over `250ms` as that bar arrives.

---

### 4. Accessibility & Static Fallback

- **Final-frame-first markup (no-JS / RSS / crawler safe):** Ship the HTML and inline `<svg>` in the **complete settled state** (`opacity: 1`, full bar heights, exact final counts, delta label, and source line). Only when JS runs, confirms `prefers-reduced-motion: no-preference`, and observes the card entering view does it add an `.is-animating` class, rewind to `0`, run once using `performance.now()`, and remove `.is-animating` on completion. Any JS failure leaves an accurate, readable graphic.
- **Reduced motion (`prefers-reduced-motion: reduce`):** Honor both via CSS media query (disable transitions/animations, force final geometry and `opacity: 1`) and a live JS `matchMedia('change')` listener so toggling the setting mid-playback snaps immediately to `t = 1` and exact final strings.
- **WCAG 2.2.2 control (>5s motion):** Because the sequence runs 12–15s, render one quiet, keyboard-focusable control outside the chart frame: **“Show final view”** while playing (immediately jumps to settled state), changing to **“Replay”** once finished. Suppress auto-replay and keep the control hidden in print/static exports and under reduced motion.
- **Screen-reader equivalence (no `aria-live` tick spam):** Never wrap animated counters in `aria-live`. Mark ticking SVG labels `aria-hidden="true"`, wrap the graphic in `<figure>` + `<figcaption>` with a concise `role="img"` + `aria-label` summary (*“City bike-share annual trips grew from 180,000 in 2022 to 402,000 in 2025, an increase of 222,000 trips or 123.3%. Source: Metro Mobility Annual Log.”*), and pair it with a semantic HTML `<table>` (visible quietly or inside a collapsed `<details>` toggle: *“View data table”*) containing exact Year, Trips, YoY Change, and Source caption.
- **Tab visibility & throttling:** Base progress on elapsed `performance.now()` rather than frame count; on `visibilitychange` returning after the timeline end (`elapsed >= 11s` or document hidden past completion), snap cleanly to the settled state instead of resuming awkwardly halfway.
- **Print, PDF & video/embed poster:** Under `@media print`, force the final settled state and hide playback controls. For video exports, `<noscript>`, or OpenGraph link previews, export the **settled final frame** (never `t = 0`).

---

### 5. What to Leave Out (Trust Check)

- Non-zero y-axis truncation (e.g., starting at `150,000`, which exaggerates 2025 visually).
- Elastic/bouncy easing, overshoot past `402,000`, or continuous idle loops.
- Flickering single-digit counters (`243,819` → `244,102`) that imply false precision.
- Confetti, pulsing halos, drifting bicycle illustrations, or invented intermediate quarterly dots.
- Unverified causal commentary in the takeaway line.

If you’d like, I can build the self-contained HTML/inline-SVG explainer card implementing this exact plan once you confirm the program name and whether `2025` is final or preliminary.
