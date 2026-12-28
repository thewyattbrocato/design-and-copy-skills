**Do not animate FAQ answers word by word.** Keep the FAQ copy static and immediately readable, and deliver the "modern and alive" feel through clean accordion transitions and restrained motion elsewhere on the page.

### Why word-by-word FAQ animation backfires

- **It fights user intent at a high-stakes moment.** Visitors reading a SaaS pricing FAQ are scanning for specific answers (billing, seats, cancellation, refunds) to make a buying decision. Forcing them to wait for words to pop in turns a quick lookup into friction.
- **Stagger math breaks on real answers.** Even a brisk 50–80 ms per-word stagger on a 40-word answer delays the end of the paragraph by 2–3+ seconds. Users can read faster than the animation finishes, and fast scrollers often hit half-invisible blocks—or completely blank text if a script stalls or the page is printed (`opacity: 0` traps).
- **Accessibility, wrapping, and localization hazards.** Splitting every FAQ answer into dozens of `<span>` elements bloats the DOM, breaks natural screen-reader flow unless you duplicate/shield every answer (`aria-label` or `.sr-only` + `aria-hidden="true"`), interferes with copy-paste, and risks breaking responsive wrapping or connected/RTL scripts if the page is localized.
- **It feels gimmicky, not modern.** Repeating a heavy kinetic effect on every accordion item adds visual noise and fatigues readers—especially users sensitive to motion.

### What to do instead

1. **Keep FAQ text static; animate the accordion container.**
   - Let the answer appear as a **whole block** with a fast, smooth accordion expand (e.g., CSS grid-row/height transition) paired with a subtle container fade (`~180–250 ms`, ease-out) and a crisp icon/chevron rotation.
   - Render the semantic text visible by default so it never depends on JS to become readable.

2. **Put the "modern and alive" polish where it helps.**
   - **One hero moment (optional):** If you want kinetic typography, reserve it for a single restrained entrance on the main pricing headline—**whole-block or line-by-line** (60–120 ms stagger per line, short `8–24px` / `0.25–0.6em` rise + opacity over `250–360 ms`). If you use a masked reveal, leave vertical padding/line-height cushion (`>= 1.2`) so descenders (`g, y, p, j`) aren't clipped.
   - **Functional micro-interactions:** Make the monthly/annual billing toggle feel snappy, use `font-variant-numeric: tabular-nums` so plan prices swap cleanly without layout jitter, and add subtle hover/focus feedback on plan cards and CTAs.

3. **Respect `prefers-reduced-motion: reduce`.**
   - Strip slides, staggers, and wipes under reduced motion so headlines and opened accordions appear immediately at full contrast.

### How to pitch this to your marketing lead

Align on the goal ("modern and alive") and reframe the execution around conversion: modern SaaS pricing pages feel alive because they are **fast, tactile, and effortless to scan**—snappy billing toggles, crisp accordion opens, and one confident headline entrance—not because they make buyers wait to read the fine print.
