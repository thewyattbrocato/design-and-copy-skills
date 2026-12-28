**Push back on word-by-word animation for FAQ answers.** Keep the FAQ text static and immediately readable, and satisfy the "modern and alive" goal through crisp accordion mechanics, tactile pricing controls, and—at most—one restrained typographic reveal on the page's hero headline.

### Why word-by-word pop-in fails on pricing FAQs

1. **FAQs are high-intent reference copy, not a video beat.**
   Buyers on a SaaS pricing page are scanning for specific answers (billing terms, seat limits, cancellation, refunds). Making them wait for text to materialize adds friction right at the decision point.
2. **Stagger math breaks down on paragraphs.**
   Even a brisk 50–80 ms per-word stagger turns a 40-word answer into a 2–3+ second trickle before the final sentence finishes appearing. People skim and jump to keywords; word-by-word reveals actively fight how users read.
3. **Scroll-triggered reveals create blank-text traps.**
   Hiding text at `opacity: 0` or `scale(0)` until scroll/JS fires leaves empty gaps for fast scrollers, print/PDF exports, screenshots, or failed scripts.
4. **Split-text DOM overhead hurts accessibility and maintainability.**
   Splitting every FAQ answer into word `<span>` elements can degrade screen-reader output (unless you preserve an intact `aria-label` or `.sr-only` copy and mark fragments `aria-hidden="true"`), disrupt text selection, and create wrapping or shaping issues if the site is ever localized into RTL or connected scripts.
5. **Repetitive pop-in reads as gimmicky, not modern.**
   High-craft SaaS pages feel "alive" because they respond immediately and smoothly to user input—not because body copy bounces on every scroll or click.

---

### What to do instead

* **Animate the accordion container, not the words.**
  Use a fast, clean expand/collapse transition (`~180–250 ms`, ease-out) with a rotating chevron or plus-to-minus icon. If you want the answer to soften in, animate the **whole block** with a brief opacity fade (or a tiny `4–8 px` settle)—never word-by-word.
* **Put typographic motion in one intentional spot (optional).**
  If marketing wants kinetic type on the page, reserve it for a **single hero headline** at the top: whole-block or line-by-line (`60–120 ms` per line, `200–360 ms` ease-out, short `0.25–0.6em` rise with padded masks so descenders like `g`, `y`, `p` aren't clipped). Keep the text visible by default in base HTML/CSS and apply the entrance progressively.
* **Make the pricing controls feel responsive.**
  Invest the motion polish where buyers actually click: a smooth Monthly/Annual toggle, clean plan-card hover/focus states, and `font-variant-numeric: tabular-nums` on prices so numbers swap cleanly without shifting layout (and swap directly to the final price rather than rolling through bogus intermediate numbers).
* **Honor `prefers-reduced-motion: reduce`.**
  Disable slides, staggers, and scale pops under reduced motion so all text and accordion answers appear immediately at full contrast.

---

### How to pitch this to your marketing lead

> "Modern pricing pages feel fast and confident because the interface responds smoothly while the answers stay effortless to scan. Word-by-word pop-in slows down buyers who are trying to verify billing and plan details before signing up. Let's make the page feel alive with crisp accordion transitions, a smooth Monthly/Annual toggle, and a subtle entrance on the hero headline—while keeping the FAQ answers instant to read."

*(Assumptions: standard web SaaS pricing page for an adult audience, Latin script, honoring `prefers-reduced-motion`.)*
