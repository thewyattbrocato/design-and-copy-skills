Here is an editorial, data-honest production plan for a **15.0-second** animated explainer card (with a **12.0-second** pacing option) built directly from your supplied CSV.

---

### 1. Evidence Pack & Framing

All numbers below are taken verbatim from the brief or derived directly from those values. No unmeasured intermediate months, causal claims, or 2026 projections are added.

| Year | Supplied trips | Height on 0–450k axis | YoY change | Status |
| --- | ---: | ---: | ---: | --- |
| 2022 | 180,000 | 40.0% | — | Confirmed |
| 2023 | 245,000 | 54.4% | +65,000 (+36.1%) | Confirmed |
| 2024 | 310,000 | 68.9% | +65,000 (+26.5%) | Confirmed |
| 2025 | 402,000 | 89.3% | +92,000 (+29.7%) | Confirmed |

- **Verified 2022–2025 summary delta:** `+222,000 trips` (`+123.3%`, or `2.23×`). Check: `65,000 + 65,000 + 92,000 = 222,000`; `180,000 + 222,000 = 402,000`.
- **Unit precision:** Say **trips**, never "riders" or "commuters"—aggregate trip counts do not reveal unique users.
- **Open confirmation items (flag in footer or confirm before publishing):** `[confirm: calendar year vs. fiscal year]`, `[confirm: trip definition, e.g. completed rides]`, and `[optional: log publication date / URL]`.
- **Headline takeaway:** *"City bike-share trips more than doubled from 2022 to 2025."*
- **Scope subtitle (unit lives here, horizontal):** *"Annual trip totals, 2022–2025"*
- **Source footer:** *"Source: Metro Mobility Annual Log · Annual totals (trips)"*

---

### 2. Visual Spine & Editorial Restraint

- **Single topology:** One **chronological vertical column chart** with four equal-width columns spaced evenly for consecutive years, growing upward from a **true `0` baseline** to a quiet `450,000` ceiling (gridlines at `0`, `150,000`, `300,000`, `450,000`, giving `2025` ~11% headroom for its direct label). Do not draw a smoothed line/area spline between annual bars, which implies unmeasured intra-year trends.
- **Color budget (neutrals + 1 accent):** Off-white canvas (`#fafaf8`), dark charcoal ink (`#18181b`), muted gray gridlines and secondary labels (`#52525b`, ≥ 4.5:1 contrast), neutral muted slate for `2022–2024` bars, and **one deep accent hue** (e.g., deep teal `#0f766e`) for the `2025` endpoint bar and the summary delta callout. Text labels carry meaning independently of color.
- **Typography & geometry:** Flat solid shapes (zero drop shadows, gradients, 3D extrusions, or icons). System font stack, horizontal-only text, `font-variant-numeric: tabular-nums` on every number, exact comma-formatted labels (`180,000`, not `180k`) directly above each bar. Keep body/value labels at 14–16px equivalent on web and source footer ≥ 11–12px; on narrow mobile screens, narrow bar padding and wrap the headline rather than shrinking SVG text below floor.

*(If embedding this directly inside an article that already frames the story, drop outer poster chrome and keep just the headline, subtitle, 4-bar chart, delta annotation, and source footer.)*

---

### 3. Reveal Sequence & Timing (15.0s default)

Every mark uses one shared easing curve: **`cubic-bezier(0.22, 1, 0.36, 1)`** (calm editorial ease-out with zero bounce or overshoot). Bars grow strictly from `y = 0` (`transform-origin: bottom; scaleY(0 → 1)`).

| Beat | Time window | Duration | What happens |
| --- | --- | --- | --- |
| **1. Frame setup** | `0.0s – 1.5s` | 1.5s | Headline, unit subtitle, horizontal gridlines (`0`–`450,000`), baseline rule, and year axis labels (`2022`–`2025`) fade in (`opacity: 0 → 1`). The reader sees scale and baseline before any bar moves. |
| **2. Reveal: 2022** | `1.5s – 3.6s` | 2.1s | `2022` bar rises from `0` to `180,000` (40.0% height) while its value label fades in and counts up to `180,000`. |
| **2. Reveal: 2023** | `3.3s – 5.4s` | 2.1s | `2023` bar rises to `245,000` (54.4%) with a `0.3s` overlap (`1.8s` uniform stagger) and synced counter. |
| **2. Reveal: 2024** | `5.1s – 7.2s` | 2.1s | `2024` bar rises to `310,000` (68.9%) with a `0.3s` overlap (`1.8s` stagger) and synced counter. |
| **2. Reveal: 2025** | `6.9s – 9.0s` | 2.1s | Accent-colored `2025` bar rises to `402,000` (89.3%) with a `0.3s` overlap (`1.8s` stagger) and synced counter. |
| **3. Takeaway & source** | `9.0s – 11.0s` | 2.0s | A quiet dashed hairline extends horizontally from the `2022` top (`180,000`) over to the `2025` column with a slim vertical bracket; **`+222,000 trips (+123.3% vs. 2022)`** fades in directly above/beside the bracket (`9.0s – 10.6s`). Source footer fades in at `9.6s – 11.0s`. |
| **4. Resting hold** | `11.0s – 15.0s` | 4.0s | Complete, settled frame holds completely still. **No idle pulsing, no confetti, and no auto-loop.** |

- **12.0s compact variant:** Setup `0.0–1.0s` → bars at `1.5s` stagger / `1.7s` duration (`1.0–2.7`, `2.5–4.2`, `4.0–5.7`, `5.5–7.2`) → takeaway & source `7.2–9.0s` → resting hold `9.0–12.0s` (3.0s).
- **Triggering:** Use `IntersectionObserver` to start **once** when ≥ 50% of the card enters the viewport, then `unobserve()`. Do not restart on subsequent scrolls.
- **Optional YoY restraint:** If you want YoY growth visible on the final frame, fade quiet sub-labels (`+36.1%`, `+26.5%`, `+29.7%`) beneath the `2023–2025` raw totals during Beat 3 rather than animating them during Beat 2, so the eye tracks one changing element at a time.

---

### 4. Number-Counter Behavior

- **Single shared clock:** Drive each bar's scale and its label text from the exact same `requestAnimationFrame` normalized progress `p` (`0 → 1`) and eased value `e = easeOut(p)` so bar height and printed number never drift apart.
- **Monotonic climb, zero overshoot:** Compute `value = target * e`, clamped strictly to `[0, target]`. Never use springs, `backOut`, or rolling odometer slot-wheel animations.
- **1,000-trip stepping (prevents ticker blur):** Every supplied figure is an exact multiple of `1,000`. Rounding intermediate frames to the nearest `1,000` (`Math.round(raw / 1000) * 1000`) keeps the trailing `,000` rock-steady while the leading digits climb smoothly—calm and readable instead of a blurry slot machine.
- **Exact final string snap:** At `p >= 1`, assign the exact pre-formatted literal (`"180,000"`, `"245,000"`, `"310,000"`, `"402,000"`) rather than trusting a float calculation.
- **Static derived takeaway:** Fade **`+222,000 trips (+123.3% vs. 2022)`** in already settled—do not spin a fifth counter after the bars stop.
- **Locked alignment:** Apply `font-variant-numeric: tabular-nums` and center-align each label over its bar slot so widths never shift horizontally mid-count.

```js
const easeOutEditorial = cubicBezier(0.22, 1, 0.36, 1); // monotonic, zero overshoot
const fmt = new Intl.NumberFormat("en-US");

function updateDatum(barEl, labelEl, target, finalText, progress) {
  const clamped = Math.min(1, Math.max(0, progress));
  const e = easeOutEditorial(clamped);
  barEl.style.transform = `scaleY(${e})`;

  if (clamped >= 1) {
    labelEl.textContent = finalText; // exact literal snap, zero float residue
    return;
  }
  const stepped = Math.min(target, Math.round((target * e) / 1000) * 1000);
  labelEl.textContent = fmt.format(stepped);
}
```

---

### 5. Accessibility, Controls & Static Fallback

- **Final-state-first markup (no-JS / RSS / broken-script safe):** Author the HTML and inline `<svg viewBox="0 0 W H">` directly in the **completed final state** (full bar heights, `opacity: 1`, exact figures `180,000`–`402,000`, delta annotation, and source line). Never ship `opacity: 0` or `height: 0` in base CSS waiting on JS. JavaScript acts purely as progressive enhancement: reset to `0` and play **only** after verifying JS support and `prefers-reduced-motion: no-preference`.
- **`prefers-reduced-motion: reduce`:** Skip animation completely and display the settled final frame immediately. Attach a `change` listener to the `MediaQueryList` so if a user enables reduced motion mid-playback, active frames cancel and snap straight to `p = 1` exact literals.
- **User controls (WCAG 2.2.2 Pause, Stop, Hide):** Because the auto-playing sequence runs longer than 5 seconds, place a quiet, keyboard-focusable **Pause / Skip to end** toggle during playback that switches to **Replay** once settled (hide or omit both when reduced motion is enabled).
- **Screen-reader semantics (no ticking announcements):**
  - Never put `aria-live` on ticking counter elements.
  - Wrap the card in `<figure>` with `<svg role="img" aria-labelledby="bike-title bike-desc">`, where `<title>` holds the headline and `<desc>` reads the exact values and source: *"Annual city bike-share trips from Metro Mobility Annual Log: 180,000 in 2022, 245,000 in 2023, 310,000 in 2024, and 402,000 in 2025, an increase of 222,000 trips or 123.3 percent."*
  - Mark the animated counter layer `aria-hidden="true"` and expose a compact, exact accessible `<table>` (`Year | Trips | YoY change`) either visibly below the graphic, inside a subtle `<details>View data table</details>` disclosure, or visually hidden (`.sr-only`).
- **Print & static export:** Under `@media print`, hide playback controls, force the settled `t = 15.0s` frame, and verify grayscale legibility (the darker `2025` accent bar stays visibly distinct from muted `2022–2024` bars, with direct numbers above every bar). Export OpenGraph / social PNG previews directly from that exact settled frame so links, PDFs, and screenshots retain every number and source line.

---

### Quick Launch Check

If you want this built next, tell me your target **aspect ratio / embed width** (e.g., 16:9 article embed, 1:1 social card, or 4:5 portrait) and confirm the **period definition** (calendar vs. fiscal year) plus whether you want **YoY sub-labels** shown on the resting frame, and I can produce the self-contained HTML/SVG/JS card directly.
