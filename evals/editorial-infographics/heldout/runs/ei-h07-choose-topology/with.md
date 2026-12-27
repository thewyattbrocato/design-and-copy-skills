Treat these as two separate, single-spine one-page explainers sharing one municipal visual system—do not blend unrelated widgets, KPI tiles, or trivia onto either page.

| Dimension | Brief A (Cold-climate heat pump myths) | Brief B (Food scraps to compost) |
| --- | --- | --- |
| **Structural spine** | **Myth vs. reality pairing** | **Directional process flow** (5 sequential stops) |
| **Desktop / landscape layout** | 4 aligned, stacked horizontal paired rows (narrow quiet left `Myth`, wider high-contrast right `Reality`) | 1 left-to-right 5-node arrow flow (`1` → `5`), with an optional zero-baseline proportional duration bar strip directly underneath |
| **Mobile / portrait reflow** | Stack each row `Myth` above `Reality` (same pair stays bound; split into carousel cards if exporting tight social ratios) | Reflow into a vertical top-to-bottom spine (`1` down to `5`, duration beside each node) |
| **Where visual weight goes** | The **Reality** column (darker ink, stronger weight, subtle accent marker), *not* the myth | The **stop sequence + exact durations** (clear numbered nodes, parallel step titles, bold `tabular-nums` durations) |
| **Core honesty rule** | Never rely on color alone; every claim links to a named, dated, scoped footnote | Do not let evenly spaced boxes silently imply equal duration; label conceptual spacing and verify durations sum to the total |

---

## Brief A: Four heat pump myths vs. engineering reality

**Choose:** **Myth vs. reality pairing** organized as **four aligned, stacked paired rows** (not a 2×2 grid of equal-weight cards).

Why paired rows work better for scanners: a reader scans vertically down one predictable rhythm instead of bouncing between four quadrants, and each misconception stays physically locked to its single correction.

### Page organization (top to bottom)

```text
[ HEADER ]
  Takeaway headline (one sentence matching what the 4 verified realities support)
  Short subtitle framing scope: equipment class, climate/region, [year]

[ SUBTLE COLUMN GUIDE ]
  Myth                          →   Reality

[ ROW 1 ]  1 | [muted myth]     →   [high-contrast plain engineering reality] [1]
[ ROW 2 ]  2 | [muted myth]     →   [high-contrast plain engineering reality] [2]
[ ROW 3 ]  3 | [muted myth]     →   [high-contrast plain engineering reality] [3]
[ ROW 4 ]  4 | [muted myth]     →   [high-contrast plain engineering reality] [4]

[ FOOTNOTE FOOTER ]
  [1] [Source title, org, year, scope/denominator, link]
  [2] [Source title, org, year, scope/denominator, link]
  [3] [Source title, org, year, scope/denominator, link]
  [4] [Source title, org, year, scope/denominator, link]
  Basis / last verified: [date]
```

### How to make the takeaway land immediately

- **Lead with the takeaway, not a topic label.** Avoid generic titles like *"Heat Pump Myths."* Write one concrete sentence summarizing what the four verified engineering facts establish (narrowed strictly to what your sources prove).
- **Quiet the myth, amplify the reality.** This is the single most important layout decision: scanners remember whichever block is loudest.
  - **Myth column (~35–40% width):** soft tinted background (e.g., `#f5f4f0`), secondary gray ink (`#52525b`), lighter weight, explicit `Myth` label + subtle hollow/muted marker.
  - **Reality column (~60–65% width):** clean canvas (`#ffffff` / `#fafaf8`), dark charcoal ink (`#18181b`), slightly heavier weight and comfortable line measure, explicit `Reality` label + restrained accent bar or solid marker.
- **Pair text labels with hue—never color alone.** Do not put myths in bright red boxes and realities in green boxes. Use neutral contrast plus **one** accent hue (e.g., deep teal or slate blue) and unambiguous `Myth` / `Reality` text labels so the hierarchy survives color blindness and grayscale printing.
- **Lock each footnote to its own row.** Put matching superscripts `[1]`–`[4]` (in `tabular-nums`) directly at the end of each reality, aligned to the numbered 1–4 footer list below. On web, you can make them anchor-linked. (If any source lacks a title/organization, year, scope, or link—e.g., just *"studies show"*—flag it as **not ready to publish** rather than running it.)
- **Recompose, never shrink.** On narrow phone screens (or `4:5` portrait exports), stack each row as `Myth` on top, `Reality` directly beneath, with its matching `[n]` intact. If exporting `1:1` social cards where 4 pairs force text below legible floors, split into a multi-card sequence (cover + 1–2 pairs per card) and repeat source attribution on every card.

---

## Brief B: Five-stop food scraps to municipal compost flow

**Choose:** **Directional process flow** (`1` → `2` → `3` → `4` → `5`) across one clear horizontal axis on desktop, paired with explicit duration encoding.

### Page organization (top to bottom)

```text
[ HEADER ]
  Takeaway headline (full journey + verified total duration across 5 stops)
  Short subtitle framing scope: [city program], [service area], [basis/estimate note]

[ CORE SPINE: 5-STOP PROCESS FLOW ]  (explicit label: "Conceptual steps — not to time scale")
   (1) ──────▶  (2) ──────▶  (3) ──────▶  (4) ──────▶  (5)
  [Verb/Step]  [Verb/Step]  [Verb/Step]  [Verb/Step]  [Verb/Step]
  [icon]       [icon]       [icon]       [icon]       [icon]
  [Duration]   [Duration]   [Duration]   [Duration]   [Duration]
  [1 short     [1 short     [1 short     [1 short     [1 short
   line]        line]        line]        line]        line]

[ OPTIONAL PROPORTIONAL TIME STRIP ]  (zero to verified total, matching unit)
  |1|2|──────3──────|──────────4──────────|─5─|   Total: [verified sum]

[ CONTEXT / BASIS NOTE ]
  Only verified caveats (e.g., seasonal range, pickup cadence, or whether step 5 loops back)

[ SOURCE FOOTER ]
  [Municipal program document / dataset, year, basis (typical/average/estimate)]
```

### How to make the takeaway land immediately

- **Put the total journey time in the headline.** A scanning resident wants two answers first: *where does it go?* and *how long does it take?* State both in one headline sentence using the exact verified sum (e.g., *"From countertop bin to finished municipal compost in [total duration] across 5 stops."*).
- **Solve the duration-scale trap honestly.** Five stops rarely take equal time (kitchen storage vs. active composting/curing). Evenly spaced nodes are easy to read, but alone they visually imply equal duration:
  - Keep the 5 step nodes **evenly spaced** for comfortable reading and clean connector geometry, **explicitly label the flow as conceptual (not to time scale)**, and print each stop's exact duration directly beneath its title in consistent units (`tabular-nums`).
  - Directly underneath the flow, add one thin, flat, zero-baseline **100% / proportional segmented bar** driven strictly by the exact stop durations. Scanners immediately see both the *sequence* (top) and *where the time actually happens* (bottom) without adding a separate chart widget or rainbow boxes. (If durations are given as ranges rather than point figures, note that clearly rather than implying fake precision.)
- **Keep labels parallel, short, and horizontal.** Give all 5 stops the same grammatical form (short parallel labels), reserve separate vertical bands for number/arrow, title, duration, and 1-line description so connectors never cross text, and **keep every label horizontal**.
- **Clarify linear vs. cyclic, and confirmed vs. planned.** End cleanly at Stop 5 unless residents actually receive finished compost back and you want to show a quiet dashed return connector labeled with that program fact. If any municipal stop is planned rather than active, mark it with a dashed/hollow node and an explicit label.
- **Recompose cleanly for narrow formats.** Never shrink 5 horizontal columns until text turns tiny. On mobile or `4:5` portrait, flip the spine to a **top-to-bottom vertical flow** (`1` down to `5`, arrows pointing down, duration aligned consistently beside each node). Keep the proportional strip stacked cleanly as a horizontal bar at the top or bottom—or a simple sorted bar summary if narrow—while retaining the source line on every standalone export.

---

## Shared series standards & pre-publish checklist

- **One quiet visual family across both pages:** Off-white canvas (`#fafaf8` or `#ffffff`), charcoal ink (`#18181b`), muted gray (`#52525b`) for secondary text and `1px` rules (`#d8d8d4`), and **one** primary accent hue per sheet (or one shared city sustainability accent for both). Flat solid shapes only—no gradients, drop shadows, glossy icons, 3D visuals, or rainbow per-box fills.
- **Starting legibility floors (at displayed/export size):**
  - Desktop web (`1280px`-wide view): headline `26–38px`, key figures `28–44px`, body/node text `13–16px`, source footer `11–12px` (never under `11px` inside a scaled SVG).
  - Print handout (US Letter / A4): body `9.5–11pt`, footnotes/labels `8pt` floor, `0.5–0.75in` margins; verify grayscale legibility.
  - Social exports (`1080px` wide): body `24–30px`, footnotes `~18–20px`, `60–90px` safe margins.
- **HTML/SVG craft:** Use `font-variant-numeric: tabular-nums;` for aligned numbers, explicit integer `viewBox` + responsive `width: 100%; height: auto;` and crisp `<marker>` arrowheads if drawing inline SVG, plus `role="img"` / `aria-label` (or live HTML text around the diagram) for accessibility. Keep both static by default; if adding web animation later, animate in reading order with no overshoot, hold the final settled frame, and render complete immediately under `prefers-reduced-motion: reduce`.
- **Evidence still needed before laying out final graphics:**
  - **Brief A:** exact 4 myths, 4 plain engineering realities, scope (climate/region/equipment), and full citations for footnotes `[1]`–`[4]` (title/org, year, scope/denominator, link).
  - **Brief B:** exact 5 stop names/actions, duration + consistent unit at each stop (plus whether fixed, average, or range/estimate), verified sum for the total, linear-vs-loop confirmation, and municipal source name + year.

If you paste the verified text, numbers, and sources for either brief, I can build the self-contained HTML/SVG layout directly (and mobile/portrait recompositions if needed).
