Here is an editorial specification for a restrained, trustworthy animated web explainer card based strictly on the supplied CSV.

---

### 1. Evidence Pack, Arithmetic & Gaps to Confirm

Keep the card strictly to supplied data and verified arithmetic—do not add unverified explanations (e.g., e-bike rollouts, new bike lanes, or commuter shares).

| Year | Supplied Trips | Bar Height (`0–450,000` scale) | YoY Change (derived) | YoY % (derived) | Status |
| --- | ---: | ---: | ---: | ---: | --- |
| **2022** | `180,000` | `40.0%` | Baseline | — | Confirmed (unless flagged otherwise) |
| **2023** | `245,000` | `54.4%` | `+65,000` | `+36.1%` | Confirmed |
| **2024** | `310,000` | `68.9%` | `+65,000` | `+26.5%` | Confirmed |
| **2025** | `402,000` | `89.3%` | `+92,000` | `+29.7%` | `[confirm finalized vs. preliminary]` |

- **Overall 2022 → 2025 delta (derived):** `+222,000 trips` · **`+123.3%`** · **`2.23×`** the 2022 total (`402,000 / 180,000 = 2.233…`). Note: YoY percentages compound and should never be summed (`36.1 + 26.5 + 29.7 ≠ 123.3`).
- **Source attribution (verbatim):** `Metro Mobility Annual Log`
- **Hold/mark these gaps before publishing:**
  - `[city / program name]` (do not invent a placeholder city name)
  - `[log publication date / as-of date]`
  - `[finalized vs. preliminary]` status (especially for `2025`—if provisional, style it with a hollow/dashed bar and explicit `"prelim."` label)
  - `[scope / rounding basis]` (e.g., whether figures are rounded to the nearest thousand, since all four end in `,000`, and whether docked/e-bike trips share the same definition across all four years)

**Recommended headline & subtitle:**
- **Headline:** `Annual bike-share trips more than doubled from 2022 to 2025.`
- **Subtitle:** `Annual recorded trips · [city / program name] · 2022–2025`
- **Footer:** `Source: Metro Mobility Annual Log ([publication date / basis note]).`

*(If embedded inside an article rather than shared standalone, drop the outer card border/padding so it sits quietly as an inline figure.)*

---

### 2. Visual Spine & Editorial Restraint

- **Single structural spine:** One left-to-right **chronological column chart** with equal 1-year spacing (`2022`–`2025`). No decorative icons, rainbow KPI boxes, maps, or secondary mini-charts.
- **Honest encoding:**
  - Strict **zero baseline** (`0` to `450,000` axis ceiling so `402,000` has headroom for its direct label instead of hitting the top edge).
  - Subtle horizontal gridlines at `0`, `150,000`, `300,000`, and `450,000` (or `100k` ticks up to `400k` with headroom above). Keep `0` solid and upper gridlines thin hairline gray.
  - Direct numeric labels centered directly above each bar (`180,000`, `245,000`, `310,000`, `402,000`); keep YoY increments (`+65k`, `+65k`, `+92k`) off the main bars so the graphic stays calm—place them in the accessible data table instead.
- **Palette (neutrals + one accent):**
  - Canvas: `#fafaf8` (or `#ffffff`), flat solid fills, no shadows or gradients
  - Primary ink: `#18181b` · Secondary/muted ink: `#52525b` · Gridlines/rules: `#d4d4d8`
  - Bars `2022–2024`: muted neutral gray/slate (e.g., `#9ca3af` or `#a1a1aa`)
  - Bar `2025` + `2022 → 2025` delta bracket: one deep accent hue (e.g., deep teal `#0f766e`). Never rely on color alone—pair with bolded label weight, position, and the bracket annotation. Verify `≥ 4.5:1` contrast for all text and `≥ 3:1` for bars against the canvas.
- **Typography:** System font stack (zero remote fonts/CDNs), `font-variant-numeric: tabular-nums lining-nums;`, all text horizontal, `13–16px` body/bar labels and `11–12px` minimum footer on web cards (scale up to `24–30px` / `18–20px` floor on `1080px`-wide portrait/square exports, recomposing layout rather than shrinking).

---

### 3. Reveal Sequence & Timing (`15.0s` master)

| Beat | Window | Duration | What Moves & Why |
| --- | --- | --- | --- |
| **1. Frame setup** | `0.0s – 1.5s` | `1.5s` | Headline, scope/unit subtitle, `0–450,000` gridlines, zero baseline, and faint `2022–2025` axis labels fade in (`opacity 0 → 1`) so readers know the metric, unit, and zero floor *before* any bar moves. |
| **2. Reveal: `2022`** | `1.5s – 3.5s` | `2.0s` | Bar grows upward from `0` to `180,000` (`40.0%`); counter climbs synchronously; `2022` tick darkens to primary ink. |
| **2. Reveal: `2023`** | `3.3s – 5.3s` | `2.0s` | Starts `0.2s` before `2022` settles (gentle momentum); grows from `0` to `245,000` (`54.4%`). |
| **2. Reveal: `2024`** | `5.1s – 7.1s` | `2.0s` | `0.2s` overlap; grows from `0` to `310,000` (`68.9%`). |
| **2. Reveal: `2025`** | `6.9s – 8.9s` | `2.0s` | `0.2s` overlap; accent-colored bar grows from `0` to `402,000` (`89.3%`), holding at rest for `0.1s` before the takeaway beat. |
| **3. Takeaway & source** | `9.0s – 11.0s` | `2.0s` | Thin bracket line draws from the top of `2022` to `2025` (`9.0s – 9.7s`); static derived summary `+222,000 trips · +123.3% vs. 2022 (2.23×)` fades in with a `4px` upward settle (`9.5s – 10.3s`); full source/basis footer fades in (`10.0s – 10.8s`). |
| **4. Resting hold** | `11.0s – 15.0s` | `4.0s` | **Complete, settled frame holds completely still.** Do not auto-loop, pulse, glow, or reset while readers inspect figures and attribution. Offer a quiet optional `Replay` button outside the plot once settled. |

- **Fixed bar duration vs. proportional velocity:** Giving every bar the same `2.0s` window keeps the reading rhythm steady and predictable even though `2025` is taller than `2022`.
- **Tight `12.0s` cut (if constrained):** Setup `0.0–1.2s`, bars `1.2–7.2s` (`1.65s` each, `1.45s` stagger, `0.2s` overlap → `1.2–2.85`, `2.65–4.30`, `4.10–5.75`, `5.55–7.20`), takeaway/source `7.2–9.0s`, resting hold `9.0–12.0s` (`3.0s` minimum hold).

---

### 4. Number-Counter Behavior

What separates editorial counters from gimmicky ones is **synchronization, restraint, and precision matching**:

1. **Single source of progress:** Drive bar height and counter text from the **exact same `requestAnimationFrame` progress value** (`p ∈ [0, 1]`) and easing curve (`easeOutCubic`, matching CSS `cubic-bezier(0.215, 0.61, 0.355, 1)`—or `cubic-bezier(0.22, 1, 0.36, 1)` via a single shared solver). Never decouple a CSS bar transition from a `setInterval` counter, or they will drift.
2. **Zero overshoot, zero bounce:** Monotonic rise from `0` to target. No spring physics, odometer wheel spins, or scrambled placeholder digits.
3. **Match CSV rounding precision:** Because every supplied figure ends in `,000`, round **intermediate** ticks to the nearest `1,000` (`Math.round(raw / 1000) * 1000`). Rapidly flashing sub-thousand digits (`...743`, `...819`) distracts the eye and implies unverified precision.
4. **Hard snap at completion:** At `p >= 1`, write the exact pre-formatted dataset string (`"180,000"`, `"245,000"`, `"310,000"`, `"402,000"`), eliminating any floating-point residue.
5. **No horizontal jitter:** Pair `font-variant-numeric: tabular-nums;` with a fixed-width centered label container sized for `"402,000"` so digits never wobble sideways while climbing.
6. **Do not animate derived numbers as counters:** Reveal `+222,000 trips · +123.3% (2.23×)` directly with a calm fade—counting percentages up produces noisy intermediate decimals and feels theatrical.

```js
// Shared ease-out curve + nearest-1,000 tick + exact final-string snap
const easeOutCubic = (t) => 1 - Math.pow(1 - t, 3);
const fmt = new Intl.NumberFormat('en-US');

function renderBarFrame(barEl, labelEl, targetValue, exactText, rawProgress) {
  const t = Math.min(Math.max(rawProgress, 0), 1);
  const eased = easeOutCubic(t);
  const AXIS_MAX = 450000;

  barEl.style.transform = `scaleY(${(targetValue / AXIS_MAX) * eased})`;
  // Hard-snap final text at t === 1; round intermediates to nearest 1,000
  labelEl.textContent =
    t >= 1 ? exactText : fmt.format(Math.round((targetValue * eased) / 1000) * 1000);
}
```
*(Use `transform-origin: bottom;` on each bar with `height: 100%` inside the plot area so scaling is GPU-composited and avoids layout thrash.)*

---

### 5. Accessibility, Controls & Static Fallback

- **Static-first HTML/SVG baseline:** Ship the initial DOM/SVG markup in the **complete, settled final state** (`opacity: 1`, full bar heights `40.0% / 54.4% / 68.9% / 89.3%`, exact final labels, delta, and source line). Animate strictly via progressive enhancement: if JavaScript fails, is blocked, or is captured by an RSS reader, crawler (`og:image`), or screenshot tool, the viewer still sees the intact, accurate graphic.
  - *Avoiding a jarring snap:* For above-the-fold cards, only reset bars to `0` synchronously after checking `matchMedia('(prefers-reduced-motion: no-preference)').matches` inside a tiny guarded init script with a safety fallback timer to restore the settled state if animation stalls. Under `<noscript>`, zero resetting occurs.
- **Reduced motion (`@media (prefers-reduced-motion: reduce)`):** Skip all bar growth, counters, bracket drawing, and fade delays; render the full settled frame immediately. Attach a `change` listener on the `MediaQueryList` so toggling reduced motion mid-play snaps cleanly to the final settled frame.
- **Playback controls (WCAG 2.2.2):** Because the sequence exceeds `5s`, provide unobtrusive **Pause / Skip to final** controls while playing (keyboard reachable with visible `:focus-visible` states and `≥ 44×44px` hit target on touch), switching to **Replay** once settled. Avoid triggering auto-play repeatedly on scroll re-entry.
- **Screen readers (no `aria-live` spam):**
  - Never put `aria-live` on ticking counters—it floods assistive tech with dozens of meaningless intermediate numbers.
  - Mark animated visual counters/SVG marks `aria-hidden="true"` inside a container carrying `role="img"` and a complete `aria-label`: *"Bar chart of annual bike-share trips from 2022 to 2025: 180,000 in 2022, 245,000 in 2023, 310,000 in 2024, and 402,000 in 2025 — up 222,000 trips, or 123.3%, from 2022. Source: Metro Mobility Annual Log."*
  - Pair the card with a quiet, accessible semantic **`<table>`** (e.g., inside a native `<details><summary>View data table</summary>…</details>` disclosure) containing Year, Trips, YoY Change, and YoY % so screen-reader and keyboard users can inspect exact numbers directly.
- **Print & static export:** Under `@media print`, force the complete final settled state, hide `Pause`/`Replay` UI controls, keep generous margins, and verify grayscale legibility (the `2025` bar stays distinguishable by position and label weight).

---

### Quick Pre-Publish Checklist

- [ ] Confirm `[city / program name]`, `[publication date]`, rounding basis, and whether `2025` is finalized (style hollow/dashed + `"prelim."` if not).
- [ ] Verify every bar grows from `0` and matches `40.0% / 54.4% / 68.9% / 89.3%` of the `450,000` ceiling with exact CSV labels at rest.
- [ ] Test with JavaScript disabled, with `prefers-reduced-motion: reduce`, and in print preview—all three must show the complete settled graphic with source footer intact.
- [ ] Confirm no `aria-live` announcements fire during counting, and verify keyboard access to `Pause / Skip` / `Replay` / `View data table`.
- [ ] Confirm zero overshoot, zero auto-looping, and `≥ 3–4s` resting hold on the settled frame.
