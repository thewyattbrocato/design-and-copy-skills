Here is a production-ready motion and accessibility spec for a **14.0-second** editorial explainer card (middle of your 12–15s window; trim note included below if you want 12.0s exact).

---

### 1. Verified Data & Framing

All derived figures come strictly from the provided log (`180,000 + 65,000 + 65,000 + 92,000 = 402,000`):

| Year | Trips | YoY Δ | YoY % | Bar height (`0–450k` scale) | Role |
|---|---:|---:|---:|---:|---|
| 2022 | 180,000 | — | — | 40.0% | Baseline anchor |
| 2023 | 245,000 | +65,000 | +36.1% | 54.4% | Steady expansion |
| 2024 | 310,000 | +65,000 | +26.5% | 68.9% | Steady expansion |
| 2025 | 402,000 | +92,000 | +29.7% | 89.3% | Latest / highlighted year |

- **Cumulative (2022 → 2025):** **+222,000 trips** (**+123.3%**, or **2.2×** the 2022 volume; 3-year CAGR: **30.7%**).
- **Truthful headline angle:** *“City bike-share ridership more than doubled from 2022 to 2025.”*
- **Truthful nuance:** Avoid saying “exponential” or “accelerating every year.” Absolute annual additions held flat at **+65,000** in both 2023 and 2024 before stepping up to **+92,000** in 2025, while percentage growth dipped in 2024 (+26.5%) before rising again in 2025 (+29.7%).
- **Pre-publish verification:** Confirm with the Metro Mobility Annual Log whether these are calendar-year *completed* trips and whether service-area boundaries or fleet counts stayed comparable across 2022–2025; reflect the exact definition in the subtitle (e.g., *“Annual completed trips, 2022–2025”*).

---

### 2. Visual & Editorial Guardrails

- **Chart form:** Four-column vertical bar chart anchored strictly at a **`0` baseline** (never crop the y-axis). Use a `0–450,000` scale so 2025 sits at `89.3%` height with clean headroom above the bar for its direct label.
- **Gridline restraint:** With only four directly labeled bars, use a crisp `0` baseline rule and skip dense interior gridlines—specifically avoid a `400,000` gridline, which would create an awkward 2,000-trip tangent right beneath the `402,000` bar top.
- **Color & contrast:**
  - Card surface: warm off-white paper (e.g., `#FAFAF8`) with charcoal ink (`#1A1C1E`).
  - 2022–2024 bars: neutral slate meeting **≥3:1** non-text contrast against the card (e.g., `#6B7682`).
  - 2025 bar: **one** restrained civic accent (e.g., deep teal `#0F6A6E`, ~6:1 on off-white), reinforced with non-color cues (bold `2025` label and the baseline comparison bracket) so meaning never depends on hue alone.
  - All text—including the source attribution and YoY deltas—meets **≥4.5:1** contrast (e.g., `#4A535C` or darker).
- **Attribution placement:** Show `Source: Metro Mobility Annual Log` from the opening frame, never hidden until the finale.
- **Typography:** Set all numbers in `font-variant-numeric: tabular-nums lining-nums` so digits keep fixed width and never jitter horizontally.

---

### 3. Reveal Sequence & Timing (`14.0s`, single play + hold)

**Playback mode:** Play **once** on scroll-into-view and settle on the complete chart. Do not auto-loop like a banner ad—readers should never have data wiped mid-read. (If a platform forces looping, hold the finished state ≥5s and cross-fade to the start in `350ms`; never rewind bars backward.)

**Master easing:** Editorial ease-out `cubic-bezier(0.22, 1, 0.36, 1)` for all bars and rules—zero overshoot, zero bounce, zero elastic springs. Animate only `transform` (`scaleY`, `scaleX`, `translateY`) and `opacity` for 60fps and zero layout shift.

| Time | Duration | Element | Motion | Purpose |
|---|---:|---|---|---|
| `0.0–0.6s` | 600ms | Frame, title, subtitle, source, `0` baseline, muted year labels (`2022–2025`) | Title/subtitle fade + `8px` rise (`400ms`, `100ms` stagger); baseline draws left→right (`scaleX`, `450ms`). All 4 year ticks appear softly (`~0.4` opacity). | Ground the full x-axis immediately—no suspense gimmicks or layout jumps. |
| `0.6–0.8s` | 200ms | — | Brief stillness | Let the reader read the headline before data moves. |
| `0.8–1.6s` | 800ms | **2022 bar (`180,000`)** | Bar rises (`scaleY`, `650ms`, origin bottom); `2022` label promotes to full ink (`250ms`); `180,000` fades in (`1.25–1.55s`). | Set a calm visual benchmark. |
| `1.6–2.1s` | 500ms | — | Read beat | Absorb the starting scale. |
| `2.1–3.0s` | 900ms | **2023 bar (`245,000`)** | Bar rises (`750ms`); `245,000` settles by `2.85s`; `+65,000 (+36.1%)` micro-delta fades in (`2.75–3.05s`, opacity only). | Show first year’s gain clearly. |
| `3.0–3.5s` | 500ms | — | Read beat | Compare 2023 vs 2022. |
| `3.5–4.4s` | 900ms | **2024 bar (`310,000`)** | Same choreography as 2023 (`+65,000` / `+26.5%`). | Consistent cadence makes the repeated `+65k` addition recognizable. |
| `4.4–4.9s` | 500ms | — | Read beat | Prime the eye for the larger final jump. |
| `4.9–6.1s` | 1,200ms | **2025 bar (`402,000`)** | Slightly slower rise (`900ms`) in accent teal; `402,000` settles by `5.8s`; `+92,000 (+29.7%)` fades in (`5.7–6.05s`). | Subtle weight signals the latest year and larger jump without flash. |
| `6.1–7.6s` | 1,500ms | **2022→2025 comparison & hero KPI** | Dashed hairline extends from top of 2022 (`180k`) across to 2025 (`6.15–6.85s`, `scaleX`). Thin vertical bracket marks the gap (`6.75–7.25s`). Hero counter increments `+0 → +222,000 trips` (`6.4–7.5s`); `+123.3% (2.2×)` fades in statically beside it (`7.3–7.65s`). | Turn four bars into one verifiable takeaway. |
| `7.6–8.3s` | 700ms | **Context line & controls** | Short note fades in (*“Largest annual jump: +92,000 in 2025 vs. +65,000/yr in 2023–2024”*). Low-chrome `Replay` button appears outside the chart frame. | Close with evidence and hand control to the reader. |
| `8.3–14.0s` | **5,700ms** | **Final static hold** | **Complete stillness.** No idle pulse, shimmer, or highlight drift. | Comfortable reading, comparison, and screenshot/export window. |

- **To hit `12.0s` exact:** Trim each inter-bar read beat from `500ms` to `300ms` (`−0.6s`) and shorten the final hold from `5.7s` to `4.3s` (`−1.4s`). Keep bar durations and easing untouched so motion stays dignified.

---

### 4. Number-Counter Behavior

Trustworthy motion treats numbers like ink on paper, not a slot machine:

1. **Bar labels (`180,000`, `245,000`, `310,000`, `402,000`): Static fade, *not* rolling counts.**
   - Fade each exact figure in with a `4px` vertical settle during the last `250–300ms` of its bar’s rise.
   - *Optional alternative:* If you want subtle continuity on 2023–2025 only, interpolate **from the prior year’s figure** (e.g., `180,000 → 245,000`), never from `0`. Keep `2022` static as the anchor.
2. **One animated counter total—the hero delta (`+0 → +222,000 trips`).**
   - Sync it to `6.4–7.5s` (`1,100ms`) so it is the **only** number changing on screen at that moment.
   - Keep `+123.3% (2.2×)` static (opacity fade) so percentage and absolute figures don’t race each other.
3. **Quantize to real precision.**
   - Because all four source values are exact thousands, step the counter in **`1,000`-trip increments** (`Math.round(val / 1000) * 1000`) at ~20–24 updates/second rather than flickering every frame, and assign the literal final string (`+222,000`) on completion to avoid floating-point artifacts.
   - Never display fake single-trip intermediate digits (like `+183,417`) that imply precision your CSV doesn’t have.
4. **Easing:** Use cubic ease-out (`1 - (1 - t)^3`) so it moves promptly at the start and lands gently on the exact figure. Never use linear drag, ease-in acceleration, or overshoot-and-settle.
5. **What to explicitly avoid:**
   - Simultaneous counters racing across all four bars plus the headline.
   - Slot-machine / vertical digit-drum tumblers or motion blur.
   - Counting past `402,000` (or `+222,000`) and snapping back.

---

### 5. Accessibility, Reduced Motion & Static Fallback

Build the **complete resting state first** in HTML/SVG; treat animation strictly as progressive enhancement:

- **Default DOM / No-JS / Print / SSR:**
  - Render all bars at full height (`40.0%`, `54.4%`, `68.9%`, `89.3%`), exact final text (`180,000` … `402,000`, `+222,000`, `+123.3%`), dashed 2022 comparison line, and source attribution by default.
  - Only apply starting `0`/hidden styles once JavaScript confirms both `IntersectionObserver` availability and `(prefers-reduced-motion: no-preference)`. Include `@media print` rules forcing final transforms and `opacity: 1`.
  - If JavaScript fails, loads late, or runs in an RSS reader/crawler, the reader still sees the accurate, complete chart.
- **`prefers-reduced-motion: reduce`:**
  - Check via both CSS `@media (prefers-reduced-motion: reduce)` and a live `window.matchMedia` listener (handling OS toggles mid-session).
  - Display the final resting state immediately—no slow fade substitute, no counter stepping, no dashed-line draw. Keep playback controls hidden or non-auto-starting so nothing forces motion.
- **Screen readers:**
  - **Never** attach `aria-live` to an animating number counter—it floods assistive tech with bogus intermediate numbers.
  - Mark the animated chart/counter graphics `aria-hidden="true"` and expose:
    1. A single concise accessible caption summarizing the card: *“City bike-share annual completed trips grew from 180,000 in 2022 to 402,000 in 2025, an increase of 222,000 trips (+123.3%). Source: Metro Mobility Annual Log.”*
    2. A semantic HTML `<table>` (visually hidden by default **and** optionally revealed via a **View data** disclosure toggle, newsroom-style) with columns `Year`, `Trips`, `YoY change`, and `YoY %`.
- **Playback controls (WCAG 2.2.2 hygiene):**
  - Because the auto-started sequence animates past 5 seconds (~`8.3s` of motion), include a keyboard-accessible **Pause / Play** button during playback and a **Replay** button once settled, placed quietly outside the chart frame with visible `:focus-visible` rings and ≥40–44px tap targets.
- **Lifecycle edge cases:**
  - Start once via `IntersectionObserver` (`threshold: 0.4`, disconnect after triggering) so the animation doesn’t run out off-screen.
  - Listen for `visibilitychange`: if the user leaves the tab mid-animation and returns, jump cleanly to the **completed final state** rather than showing a paused, incorrect intermediate number.

---

If you’d like, I can turn this spec into a self-contained HTML/CSS/JS prototype card next so you can test the exact pacing, easing, and reduced-motion behavior in a browser.
