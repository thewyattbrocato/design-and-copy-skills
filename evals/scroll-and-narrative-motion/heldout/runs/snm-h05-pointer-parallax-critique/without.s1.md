None of these four effects should ship as designed on a 2,400-word literary essay. Together, they turn a sustained reading experience into a launch-blocking mix of vestibular triggers, broken browser behavior, main-thread jank, and moving click targets.

---

### Ranked Critique (Most to Least Severe)

#### 1. Virtual smooth scrolling intercepting `mousewheel` and `touchmove` — **Critical (Launch Blocker)**
* **Breaks core reading mechanics:** Intercepting scroll input replaces native OS scroll physics (trackpad inertia, wheel step settings, touch momentum) on a page where scrolling is the primary interaction.
* **Breaks browser and assistive-tech features:** Virtual scroll libraries routinely break or degrade `Cmd/Ctrl+F` find-in-page jumping, hash/anchor navigation (including your chapter and footnote links), `position: sticky`, back/forward scroll restoration, keyboard scrolling (`Space`, `PageDown`), and screen-reader focus scrolling.
* **Blocks compositor-thread scrolling:** Non-passive `mousewheel` (also a deprecated event; `wheel` is standard) and `touchmove` listeners force the browser to wait on the main thread before painting every scroll frame, introducing input lag and jank—especially on mobile.
* **Vestibular & agency risk:** Artificial inertia that keeps drifting after the user stops scrolling causes disorientation and violates user control.

#### 2. Four stacked parallax background layers moving in opposing directions — **Critical (Launch Blocker)**
* **Severe vestibular hazard:** Opposing-direction motion (two layers moving upward while scrolling downward, two moving downward) behind a reading column creates strong visual-vestibular conflict. This is a textbook trigger for motion sickness, vertigo, and migraines, and violates accessibility expectations for motion (WCAG 2.3.3).
* **Destroys reading comprehension and contrast:** Continuous peripheral movement behind a 10–15 minute essay constantly pulls involuntary visual attention away from the text, causing eye strain. Moving layers behind body copy also create unpredictable contrast shifts (risking WCAG 1.4.3 failures).
* **Unnecessary GPU/battery cost:** Four full-viewport moving layers create heavy compositing overdraw across a long document for zero editorial value.

#### 3. Magnetic inline footnote and chapter links (14px pull + `getBoundingClientRect()` on every link on every `mousemove`) — **High**
* **Layout thrashing and CPU burn:** Calling `getBoundingClientRect()` on *every* footnote and chapter link on *every* `mousemove` event (60–240Hz+) is a classic performance antipattern. Interleaving geometry reads with style/transform writes triggers forced synchronous layouts on every pointer tick, starving the main thread and compounding scroll jank.
* **Hostile click targets (Fitts's Law & motor accessibility):** Pulling small inline targets (like superscript footnotes) by 14px while the user is aiming causes misclicks and target-chasing—especially for users with tremors, trackpads, or screen magnification.
* **Breaks inline typography:** CSS `transform` does not apply to `display: inline` elements, so making this work forces `inline-block` (which breaks natural line wrapping on multi-word chapter links) and causes shifted links to collide with adjacent words and lines.

#### 4. Viewport-wide 3D tilt (`rotateX`/`rotateY` up to 18°) on every pull quote — **Medium-High**
* **Degrades legibility:** Perspective tilts up to 18° distort letterforms and break crisp subpixel font rendering, making literary display type look blurry or jagged—defeating the point of a pull quote.
* **Constant ambient distraction:** Because the tilt tracks mouse movement *anywhere in the viewport*, every visible pull quote wobbles whenever the reader moves the cursor to click a footnote, highlight text, or get the pointer out of the way.
* **Interferes with selection and tone:** Tilting text under the cursor makes highlighting/copying quotes awkward, triggers motion sensitivity, and reads like a 3D trading-card gimmick rather than a literary publication.

---

### What to Cut vs. What Can Stay Safely

**Cut completely (all four as currently built):**
1. **Cut** the virtual smooth-scrolling library.
2. **Cut** the 4-layer opposing-direction parallax behind the essay body.
3. **Cut** magnetic pointer-pulling on inline footnote and chapter links (and remove the `mousemove` / `getBoundingClientRect()` handler entirely).
4. **Cut** the viewport-wide 3D tilt on pull quotes.

**What can stay safely (or replace them with):**
If the studio wants the annual issue to feel crafted without harming readability, confine motion to the edges of the reading experience and keep the reading column completely still:

* **Instead of full-page parallax → Static body background + optional restrained hero depth:** Keep the background behind the 2,400-word essay solid and static. If you keep layered artwork, confine it strictly to the **article opener/hero** (never behind body copy), use static layering or at most a subtle **single-direction** scroll shift on 1–2 layers via GPU-composited `transform` (or CSS `animation-timeline: scroll()`), and disable it under `prefers-reduced-motion: reduce`.
* **Instead of virtual scrolling → Native scroll + CSS anchor smoothing:** Use native browser scrolling everywhere. For chapter and footnote jumps, add one line of CSS:
  ```css
  @media (prefers-reduced-motion: no-preference) {
    html { scroll-behavior: smooth; }
  }
  ```
* **Instead of magnetic links → Pure CSS hover/focus states:** Keep inline links stationary. Use crisp, instant CSS feedback (`color`, `text-decoration-thickness`, `text-underline-offset`, or a subtle background tint over `120–150ms`) with zero JavaScript.
* **Instead of 3D tilting pull quotes → Flat typography + optional one-time reveal:** Keep pull quotes 2D, crisp, and selectable. If motion is wanted, use a single, subtle fade-in (or `8–12px` vertical rise over `300–400ms`, triggered once via `IntersectionObserver`) that finishes and stays still—and renders immediately without motion when `prefers-reduced-motion: reduce` is set.

**Launch guardrail:** Wrap every remaining transition or reveal in `@media (prefers-reduced-motion: reduce)` so motion-sensitive readers get an immediate, still reading experience.
