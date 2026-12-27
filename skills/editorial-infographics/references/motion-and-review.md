# Animated explainers and infographic critique

Load this file when planning motion for a data-driven explainer graphic or when reviewing an existing poster, social card or wallboard proposal.

## 1. Animated infographic sequencing

Use motion only to guide reading order and clarify change — never to decorate static numbers.

### Reading-order timeline (starting point for a 12-15s explainer)

Split total duration into clear calm beats:

1. **Frame setup (0.0s - 1.5s):** Title, scope/unit subtitle and baseline axis fade in cleanly so the viewer knows what is being measured before marks move.
2. **Sequential data reveal (1.5s - 9.0s):** Reveal data marks in chronological or logical reading order (left to right or top to bottom). Space each item evenly with a subtle overlap so momentum stays steady without rushing.
3. **Comparison / takeaway beat (9.0s - 11.0s):** Surface the derived summary delta (verify arithmetic against the raw dataset first) and bring in the source/period line.
4. **Resting hold (11.0s - 15.0s):** Hold the **complete, settled final frame** for at least 3-4 seconds so viewers can read values and attribution without scrambling or getting thrown into a jarring loop.

### Data-honest motion rules

- **Ground every mark in exact supplied data:** Drive bar lengths, dot positions and numeric counters directly from the raw CSV/list. Never invent intermediate milestone years or smooth curves that imply unmeasured events.
- **No overshoot or bounce:** Use a gentle ease-out curve (for example `cubic-bezier(0.22, 1, 0.36, 1)`) so bars never momentarily exceed their real value and counters never bounce past the final figure.
- **True baseline growth:** Grow bars from zero (or the clearly labeled baseline) so proportions stay honest throughout the animation.
- **Exact final text:** Snap counter text strictly to formatted final strings at completion (`t = 1`). Do not let floating-point jitter linger.
- **Restraint:** Avoid confetti, pulsing callout rings, flying icons or continuous idle loops after settlement.

### Accessibility and static fallback

- **Reduced motion:** Under `@media (prefers-reduced-motion: reduce)`, skip animations and render the **complete final settled frame immediately** (opacity 1, full bar width/height, exact final numbers and source visible).
- **Static export / no-JS baseline:** Author the HTML/SVG markup so the default resting state holds all final numbers and labels. Progressive enhancement triggers animation only when supported and permitted, so screenshots, print views, RSS previews and older browsers show the intact graphic with zero lost meaning.
- **Readable alternative:** Include a crisp `aria-label` or `role="img"` description summarizing the trend/values, or a visually quiet text summary / accessible data table alongside the card.

## 2. Infographic critique checklist

Start every critique with a plain verdict (e.g., **Publish-ready**, **Needs structural/evidence fixes**, **Not publish-ready**, or **Wrong format for this job**). Keep findings prioritized and concrete — name the exact flaw, why it misleads or fails, and the concrete fix.

Check in this order:

1. **Format fit:** Is an editorial infographic even the right format?
   - Single simple chart requested cleanly -> strip poster chrome, keep a bare chart.
   - Live 24/7 operational wallboard / alert TV -> refuse magazine/poster styling; explain distance-legibility, refresh cadence and exception-scanning needs, and outline high-contrast fixed slots instead.
2. **Evidence and attribution:**
   - Separate verified supplied facts from unsourced claims.
   - Flag missing denominators, start counts, survey sample sizes, time ranges, units or named primary sources.
   - Check every percentage, sum and multiple arithmetically.
   - Never fill gaps with guessed stats or fake citations.
3. **Narrative spine:**
   - Is there one clear takeaway headline matched to the evidence?
   - Are unrelated facts glued into a mosaic? Cut trivia or split distinct stories.
   - Do mixed chart types fight each other?
4. **Honest encoding:**
   - Flag 3D pies, distorted gauges, non-zero bar axes, missing comparison bases and color-only distinctions.
   - Flag unconfirmed/future items styled identically to historical facts.
5. **Visual hierarchy, legibility and format fit:**
   - Flag rainbow box fills, heavy gradients/shadows, filler quotes, tilted text and tiny type (under floor for print/mobile/desktop).
   - Flag blind scaling or center-cropping across aspect ratios.
   - Keep advice concise and actionable: say what to delete, what to verify and how to rebuild the spine cleanly. Avoid vague praise or suggesting extra decorative flourishes.
