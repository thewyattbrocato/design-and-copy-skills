### Ranked Critique

1. **Critical — Virtual smooth scrolling intercepting `mousewheel` and `touchmove`**
   - **What’s broken:** Intercepting `wheel` and `touchmove` (`preventDefault()`) to apply custom inertia or lerp lag breaks native OS scrolling across the entire 2,400-word essay. It fights trackpad momentum, breaks scrollbar thumb dragging, disrupts keyboard navigation (`Space`/`PageDown`), interferes with `Ctrl+F` find-in-page jumps and assistive switches, and feels sluggish on mobile touch.
   - **Impact:** Degrades the primary interaction (reading and navigating) for every visitor on desktop and mobile while adding unnecessary JS weight.

2. **Critical — Four-layer opposing parallax behind the essay body**
   - **What’s broken:** Counter-moving background layers (two drifting up while scrolling down, two drifting down) directly behind long-form prose are a high-risk vestibular trigger (dizziness, eye strain, nausea). Continuous opposing motion competes with static text for visual attention across 2,400 words.
   - **Impact:** Severe accessibility and legibility failure. Under **WCAG 2.3.3 (Animation from Interactions)**, scroll-triggered motion is *not* exempt from `@media (prefers-reduced-motion: reduce)`.

3. **High — 14px magnetic pull on inline footnote/chapter links with per-event `getBoundingClientRect()`**
   - **What’s broken (interaction):** Shifting inline links 14px under a pointer trying to click them moves the target away from the reader’s aim, causing missed clicks and distracting motion inside running text.
   - **What’s broken (performance):** Calling `getBoundingClientRect()` on every footnote and chapter link on every `mousemove` event (60–120+ Hz) forces synchronous layout recalculations (layout thrashing) on the main thread, causing frame drops and high CPU/battery usage across a long essay.
   - **What’s broken (input hygiene):** Runs wasted listeners or leaves stuck states on touch/coarse-pointer devices unless gated behind `(hover: hover) and (pointer: fine)`.

4. **High — Viewport-wide 3D tilt (`rotateX`/`rotateY` up to 18°) on every pull quote**
   - **What’s broken:** Tilting typography up to 18° in 3D distorts letterforms, degrades text rendering, and harms legibility on elements meant to anchor the reader’s scan. Binding it to viewport-wide `mousemove` means every cursor movement anywhere on the page causes multiple text blocks in the reading column to constantly shift in peripheral vision—adding vestibular load and distraction.

---

### Cut vs. What Can Stay Safely

**None of the four effects should ship as implemented.**

| Effect | Verdict | What to do instead (if anything stays) |
| :--- | :--- | :--- |
| **Virtual smooth scrolling** | **Cut completely** | Use native OS scrolling. Add `scroll-margin-top` on chapter and footnote anchor targets so in-page jumps land cleanly below any sticky header. |
| **4-layer opposing parallax** | **Cut from the essay body** | Keep the reading-column background static. If the studio wants atmospheric depth, confine it to a **bounded non-prose hero/opener** (`overflow: clip`) with a **single coherent direction**, mild speed differential (`<= 0.15–0.25×`), compositor-only `transform`, CSS `animation-timeline: view()` inside `@supports (animation-timeline: view())`, and disabled under `prefers-reduced-motion: reduce`. |
| **Magnetic inline links** | **Cut completely** | Keep inline footnote and chapter links stationary. Use static hover and `:focus-visible` treatments (color/underline shift) with zero `mousemove` listeners or layout reads. |
| **3D-tilting pull quotes** | **Cut completely** | Never tilt text blocks or pull quotes. If subtle pointer tilt is used at all, restrict it strictly to a **non-text decorative illustration or cover plate** outside the reading column, triggered only on direct hover, kept to a very small angle, gated to `@media (hover: hover) and (pointer: fine)`, and turned off under `prefers-reduced-motion: reduce`. |

### Required Guardrails for Any Surviving Motion
- **WCAG 2.3.3 reduced motion:** Wrap any surviving scroll- or pointer-driven effect in `@media (prefers-reduced-motion: no-preference)` (and matching `window.matchMedia` checks if JS is used) so `prefers-reduced-motion: reduce` disables parallax and pointer movement completely.
- **Compositor-only & progressive enhancement:** Animate `transform` and `opacity` only, keep all essay content visible (`opacity: 1`) without JS, and prefer native CSS `scroll()`/`view()` (e.g., a thin `scaleX()` reading progress bar) over JS scroll runtimes.
