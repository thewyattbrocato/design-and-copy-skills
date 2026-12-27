**Recommendation:** Say no to word-by-word animation on FAQ answers. Keep the FAQ text static and immediately readable inside a crisp, fast accordion transition, and redirect the "modern and alive" motion to places where it helps instead of slowing buyers down (like the accordion panel itself, the billing toggle, or a single restrained reveal on the hero headline).

---

### Why word-by-word FAQ animation backfires

1. **It slows down buyers trying to convert.** People reading a SaaS pricing FAQ are actively resolving purchase objections—billing cycles, seat limits, cancellation, refunds. They scan, jump between questions, and sometimes copy terms for a teammate. Even a fast stagger (50–80 ms per word) turns a 35-word answer into a 2–3 second wait before the last sentence finishes appearing.
2. **It feels gimmicky, not modern.** Modern SaaS sites feel fast and responsive. Watching paragraphs trickle in word-by-word across multiple accordions or on scroll creates friction and visual noise, especially when someone opens three or four questions in a row.
3. **It creates real accessibility and reliability bugs:**
   - **Blank-text risk:** Scroll-triggered animations that start at `opacity: 0` or `scale(0)` leave FAQ answers invisible if a script stalls, a user scrolls fast, or someone prints/screenshots the page.
   - **Screen readers & copy/paste:** Splitting sentences into dozens of `<span>` nodes can cause choppy screen-reader announcements unless you maintain an intact `aria-label`/`.sr-only` copy and hide the visual fragments (`aria-hidden="true"`).
   - **Motion sensitivity & localization:** Dozens of popping words across a page trigger visual fatigue and vestibular discomfort, and split-text DOM hacks break easily on narrow mobile viewports or if you later localize into RTL/shaped scripts.

---

### What to do instead

Give the marketing lead the polish they want using the right motion in the right places:

- **FAQ accordions (whole-block, crisp):** Animate the **accordion disclosure**, not the words inside it—a smooth `180–250 ms` ease-out expand (e.g., CSS `grid-template-rows` + a subtle whole-block opacity fade) and a clean chevron rotation. Every word is immediately scannable the moment the panel opens.
- **Hero headline (one restrained kinetic beat):** If you want typographic motion on the page, put it on the **main pricing H1 only**. Use the coarsest unit that earns the beat—**whole block** or **line-by-line** (~60–120 ms stagger per line, 2–3 lines max) with a short `8–24px` vertical rise + opacity over `200–380 ms` ease-out. (If using an `overflow: hidden` mask, keep `line-height` ≥ `1.15–1.25` and add vertical padding inside the mask so descenders like `g`, `y`, `p`, and `j` don't get clipped.)
- **Pricing interactions (where "alive" actually pays off):**
  - Smooth **Monthly / Annual toggle** with `font-variant-numeric: tabular-nums` so prices stay aligned and never jitter horizontally (update cleanly to the target price rather than counting through fake intermediate cents).
  - Subtle hover/focus elevation on plan cards and primary CTAs.
- **Non-negotiable guardrails for any motion you ship:**
  - Keep all text **visible by default** in HTML/CSS and apply entrance motion progressively so nothing disappears if JS fails or hasn't fired.
  - Honor `@media (prefers-reduced-motion: reduce)` by removing slides, staggers, and wipes so text renders immediately at full contrast.

---

### How to pitch this back to your marketing lead

> "Word-by-word reveals on FAQ answers will actually hurt pricing conversion—buyers scan FAQs fast to resolve objections, and making them wait 2–3 seconds per answer makes the page feel slower rather than modern. Let's keep the FAQ copy instant inside a really crisp accordion transition, and put the signature motion on the hero headline and the monthly/annual pricing toggle so the page feels fast, high-craft, and alive."
