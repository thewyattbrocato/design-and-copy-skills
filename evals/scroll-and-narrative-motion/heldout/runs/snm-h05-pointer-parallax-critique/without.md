**Bottom line:** All four effects are launch-blockers for a 2,400-word literary feature. Every one of them actively fights the core job of the page—sustained, comfortable reading—while introducing vestibular triggers, broken native browser behavior, and main-thread jank. **Cut all four as implemented**, and replace them only with restrained, non-blocking alternatives where motion actually serves the editorial design.

---

### Ranked Issues (Most to Least Severe)

#### 1. Opposing 4-layer parallax behind the essay — **Critical (Vestibular harm & legibility failure)**
* **Physical harm:** Counter-scrolling layers (two moving up, two moving down while the user scrolls) create strong visual-vestibular conflict (vection). Over a 10–15 minute read, this is a reliable trigger for dizziness, eye strain, and nausea (violates WCAG 2.3.3 *Animation from Interactions*).
* **Reading & contrast degradation:** Moving layers behind body prose destroy figure-ground stability, pull peripheral attention away from the text, and create shifting contrast ratios that can silently fail WCAG 1.4.3 contrast minimums.
* **Rendering overhead:** Promoting four full-viewport moving layers across a long document consumes GPU memory and drains battery on mobile and laptops.

#### 2. Smooth virtual scrolling (`wheel` / `touchmove` hijacking) — **Critical (Breaks core navigation & blocks compositor)**
* **Breaks platform physics:** Overrides native trackpad inertia, mouse-wheel step size, macOS rubber-banding, and mobile touch momentum. Readers feel sluggishness and lose fine control when skimming or re-reading paragraphs.
* **Breaks browser & assistive features:** Frequently degrades `Cmd/Ctrl+F` find-in-page jumps, footnote/chapter hash links (`#fn-1`), keyboard scrolling (`Space`, `Page Up/Down`), scrollbar dragging, middle-click autoscroll, and screen-reader focus synchronization.
* **Main-thread scroll jank:** Intercepting `wheel` and `touchmove` requires non-passive listeners (`passive: false` to call `preventDefault()`), forcing the browser to block compositor-thread scrolling while waiting on JavaScript—compounding every other performance cost on the page.
* **Vestibular risk:** Artificial scroll easing continues moving text after the reader stops scrolling.

#### 3. Magnetic inline links (14px pull + `getBoundingClientRect()` on every link on every `mousemove`) — **High (Layout thrashing & moving-target usability bug)**
* **Severe performance bug:** Calling `getBoundingClientRect()` on every footnote and chapter link on every `mousemove` (60–240Hz) hammers the main thread and triggers forced synchronous layout (layout thrashing) if transforms/styles are mutated in the same frame. In a 2,400-word essay with dozens of links, simply moving the cursor causes dropped frames and CPU spikes.
* **Broken interaction & motor accessibility:** Shifting inline links by 14px creates moving targets, causes links to collide with neighboring words and punctuation, disrupts text selection/highlighting, and penalizes users with tremors or trackpad imprecision.
* **Zero value on touch/keyboard:** Adds JS overhead that does nothing for mobile or keyboard readers.

#### 4. 3D-tilting pull quotes (`rotateX`/`rotateY` up to 18° on viewport `mousemove`) — **Medium-High (Typographic distortion & ambient distraction)**
* **Constant peripheral motion:** Because the listener is bound to the entire viewport, every visible pull quote tilts continuously whenever the reader nudges the mouse—even while reading normal body paragraphs nearby.
* **Damages legibility:** Up to 18° of 3D perspective skews letterforms and degrades subpixel font anti-aliasing, making editorial display type blurry or jagged on the exact passages meant to stand out.
* **Editorial mismatch:** Aggressive 3D card tilt reads like a gaming or SaaS promo gimmick rather than a literary press.

---

### What to Cut vs. What Can Safely Stay

| Effect | Verdict | What to Do Instead |
| :--- | :--- | :--- |
| **4-layer opposing parallax behind essay** | **Cut behind all text** | Keep the reading column background static and high-contrast. If the studio wants atmosphere, confine a single, slow, *same-direction* (or static) visual treatment strictly to the **opening hero** or a **full-bleed art interlude** with no body text over it—and disable it under `@media (prefers-reduced-motion: reduce)`. |
| **Smooth virtual scrolling library** | **Cut completely** | Remove the library and restore native scrolling. If you want smooth jumps for chapter/footnote anchor links, use native CSS `scroll-behavior: smooth` wrapped in `@media (prefers-reduced-motion: no-preference)`. |
| **Magnetic inline footnote/chapter links** | **Cut completely** | Use zero-layout-shift hover/focus states: color shift, underline offset/thickness transition (`150ms`), or subtle highlight tint, plus a clear `:focus-visible` ring. *(If a magnetic effect is ever used elsewhere, restrict it to a single isolated icon button with generous whitespace, triggered only on hover of that element, using cached bounds + `requestAnimationFrame`—never inline text.)* |
| **18° 3D-tilting pull quotes** | **Cut the 3D tilt** | Let typography, scale, hanging punctuation, or a hairline rule carry the pull quote. At most, allow a one-time, subtle opacity/fade entrance (no large vertical travel, no 3D rotation) when scrolling into view—or keep them completely static. |

### Launch Guardrails for Any Motion You Keep
1. **Respect `prefers-reduced-motion: reduce`:** Any surviving entrance transition, hero parallax, or smooth anchor scroll must turn off or reduce to a simple fade when the user requests reduced motion.
2. **Animate compositor-only properties:** Stick to `transform` and `opacity` (never layout properties), and never query `getBoundingClientRect()` inside `mousemove` or `scroll` handlers.
3. **Protect the reading column:** No continuous, ambient, or pointer-driven motion inside or behind the body copy.
