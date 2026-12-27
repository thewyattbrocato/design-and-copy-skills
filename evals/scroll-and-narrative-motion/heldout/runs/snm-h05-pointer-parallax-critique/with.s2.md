### Ranked Critique of the Motion Effects

All four effects as currently built are harmful to a 2,400-word literary essay and should not ship in their current form. Ranked from most to least severe:

#### 1. Virtual smooth scrolling intercepting `wheel` and `touchmove` — **Critical (UX, accessibility, and scroll-honesty breakage)**
* **What is broken/harmful:** Calling `preventDefault()` on `wheel` and `touchmove` to apply custom virtual inertia/lerp lag is scroll-jacking. Across a 2,400-word essay, it fights native OS trackpad momentum and touch physics, breaks scrollbar thumb dragging, disrupts keyboard navigation (`Space`/`PageDown`), interferes with accessibility switches, and breaks or desyncs find-in-page (`Ctrl+F`) and anchor jumps.
* **Verdict:** **Cut completely.** Keep native OS scrolling untouched. Add `scroll-margin-top` (or `scroll-padding-top` on `html`) on chapter and footnote targets so native anchor jumps clear any sticky header cleanly.

#### 2. Four opposing-direction parallax layers behind the essay — **High (Vestibular health risk, legibility loss, WCAG 2.3.3)**
* **What is broken/harmful:** Opposing-direction multi-layer parallax (two layers moving against scroll while two move with it) behind sustained reading prose is a primary trigger for vestibular discomfort, dizziness, and eye fatigue. Continuous background motion behind body copy also degrades figure-ground contrast and reading focus over 2,400 words. Under **WCAG 2.3.3 (Animation from Interactions)**, scroll-triggered motion is *not* exempt from `prefers-reduced-motion: reduce`.
* **Verdict:** **Cut from behind the reading column.** Keep the background behind the essay prose completely static.

#### 3. Magnetic inline footnote and chapter links (`14px` pull + `getBoundingClientRect()` on every `mousemove`) — **High (Broken aiming, motor-accessibility harm, layout thrashing)**
* **What is broken/harmful:**
  * **Moving target while aiming:** Pulling clickable links `14px` toward the pointer shifts small inline targets (especially footnote markers) right as the reader tries to click them, causing misclicks, line-level visual jitter, and motor-accessibility failures.
  * **Main-thread layout thrashing:** Calling `getBoundingClientRect()` on every link on every `mousemove` event (especially interleaved with style updates) forces synchronous layout recalculations on every pointer frame, causing jank and heavy CPU/battery drain across a long article.
  * **Touch/pointer hygiene:** Without `(hover: hover) and (pointer: fine)` gating, coarse-pointer devices pay for useless listeners or stuck hover offsets.
* **Verdict:** **Cut completely.** Remove the magnetic behavior and `mousemove` listener; rely on clear static hover/focus states (underline, color, or contrast shift).

#### 4. 3D-tilting pull quotes (`rotateX`/`rotateY` up to `18°`) on viewport `mousemove` — **High (Legibility distortion and unwanted motion)**
* **What is broken/harmful:**
  * **Degraded legibility:** Tilting text blocks in 3D up to `18°` distorts letterforms and blurs text rendering. Because it responds to mouse movement across the *entire viewport*, pull quotes shift whenever the reader moves the cursor to scroll, highlight text, or click a footnote.
  * **Vestibular and device issues:** Continuous pointer-driven 3D rotation inside the reading column triggers vestibular discomfort (and requires disabling under `prefers-reduced-motion: reduce`) while serving no purpose on touchscreens unless gated behind `(hover: hover) and (pointer: fine)`.
* **Verdict:** **Cut from pull quotes.** Never tilt reading prose or pull quotes in 3D; let typography carry their emphasis.

---

### What to Cut vs. What Can Stay Safely

#### Cut completely
* The virtual smooth-scroll library (`wheel`/`touchmove` interception).
* Multi-layer and opposing-direction parallax behind the essay body.
* Magnetic pointer pull on any inline links, footnotes, or chapter controls—and any `getBoundingClientRect()` calls inside `mousemove` or `scroll` loops.
* 3D tilt on pull quotes or any other text blocks.

#### What can stay safely (or replace them for an editorial feel)
None of the four effects can stay as implemented, but if the studio wants restrained, literary motion on the template, these bounded alternatives are safe:

1. **Bounded hero-only parallax (optional replacement for #2):** Confine parallax strictly to a decorative cover/hero band (`overflow: clip`)—never behind body copy—moving in a **single direction** at a modest speed delta (`<= 0.15–0.25×` scroll rate), animating `transform` only via CSS `view()`/`scroll()` inside `@supports (animation-timeline: scroll())` and `@media (prefers-reduced-motion: no-preference)`.
2. **Compositor-only reading progress bar:** A thin top progress bar driven by CSS `animation-timeline: scroll(root block)` using `transform: scaleX()` (zero JS, runs off the main thread, hidden under `prefers-reduced-motion: reduce`).
3. **Subtle non-blocking CSS `view()` reveals for illustrations/plates:** Keep base HTML fully visible (`opacity: 1; transform: none;`) so nothing is ever trapped invisible without JS or CSS support, and apply a gentle `transform`/`opacity` entrance inside `@supports (animation-timeline: view())` and `@media (prefers-reduced-motion: no-preference)`.
4. **Editorial cross-document view transitions (for issue index → essay navigation):** Use `@view-transition { navigation: auto; }` with unique `view-transition-name`s on cover art (~200–350 ms), collapsing to a brief opacity cross-fade (~120–150 ms) or instant swap under `@media (prefers-reduced-motion: reduce)`.
5. **If any pointer depth effect is kept on non-text artwork** (e.g., a cover plate, never prose or links): cap the movement tightly, cache geometry on load/`ResizeObserver` instead of reading `getBoundingClientRect()` on `mousemove`, gate strictly to `@media (hover: hover) and (pointer: fine)` (and matching `window.matchMedia` in JS), and disable completely under `@media (prefers-reduced-motion: reduce)`.
