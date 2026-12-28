### Ranked Issues (Highest to Lowest Severity)

1. **Virtual smooth scrolling (`wheel` and `touchmove` hijacking) — Critical**
   - **What is broken:** Intercepting `wheel` and `touchmove` via `preventDefault()` overrides the operating system’s native scrolling physics across the entire 2,400-word essay.
   - **Why it is harmful:** It breaks trackpad momentum and inertia, scrollbar thumb dragging, keyboard scrolling (`Space` / `PageDown`), assistive switch navigation, and `Ctrl+F` find-in-page jumps. Artificial lerp lag over a long literary piece creates constant physical friction for every reader.

2. **Four-layer opposing-direction parallax behind the essay — Critical**
   - **What is broken:** Two background layers drift upward while scrolling downward and two drift downward, directly behind 2,400 words of reading prose.
   - **Why it is harmful:** Opposing-direction motion behind fixed-gaze text is one of the strongest triggers for vestibular discomfort and motion sickness. Even for readers without vestibular sensitivity, competing background movement degrades contrast stability, eye tracking, and reading comprehension.

3. **Magnetic inline footnote & chapter links (14px pull + `getBoundingClientRect()` per `mousemove`) — High**
   - **What is broken:** Every `mousemove` event queries `getBoundingClientRect()` on every link in the essay and pulls inline targets 14px toward the cursor.
   - **Why it is harmful:**
     - **Usability & motor accessibility:** Shifting small inline targets (especially superscript footnotes) while a user aims causes misclicks and is hostile to motor-impaired and trackpad users.
     - **Main-thread layout thrashing:** Reading `getBoundingClientRect()` across all links on every `mousemove` forces synchronous layout recalculations dozens of times per second, causing jank and battery drain.

4. **3D-tilting pull quotes (`rotateX`/`rotateY` up to 18° on viewport `mousemove`) — High**
   - **What is broken:** Every pull quote inside the reading column tilts up to 18 degrees in 3D whenever the mouse moves anywhere in the viewport.
   - **Why it is harmful:** Skewing typography in 3D distorts letterforms, degrades text rendering, and makes high-emphasis copy harder to read. Because it tracks viewport-wide pointer movement, quotes constantly shift in the reader's peripheral vision even when untouched, adding distraction and vestibular strain.

---

### What to Cut vs. What Can Stay Safely

| Effect | Verdict | Safe Replacement / Guardrails |
| :--- | :--- | :--- |
| **Virtual smooth scrolling** | **Cut completely** | Remove the library and restore native OS scrolling. Add `scroll-margin-top` to chapter and footnote anchors so in-page jumps land cleanly below any sticky header. |
| **Opposing 4-layer body parallax** | **Cut from the reading body** | Keep the background behind the 2,400-word essay completely static. If the studio wants depth, restrict it to a **bounded article hero/header** (`overflow: clip`) with **one coherent direction**, modest speed differential (`<= 0.15–0.25×` scroll rate), and compositor-only CSS (`animation-timeline: scroll()` / `view()` inside `@supports`). |
| **Magnetic footnote & chapter links** | **Cut completely** | Never move clickable prose links under the cursor. Use static, non-layout-shifting hover/focus styles (color, underline thickness/offset, or subtle background tint). |
| **3D-tilting pull quotes** | **Cut from pull quotes** | Keep all pull quotes and reading typography flat. If a pointer-linked tilt is wanted elsewhere (e.g., on an issue cover card or non-text art block outside the reading column), cap rotation to a few degrees, animate `transform` only, cache geometry outside `mousemove` (or use `ResizeObserver`), and gate it to `@media (hover: hover) and (pointer: fine)`. |

---

### Launch Guardrails for Any Surviving Motion

- **Honor WCAG 2.3.3 (`prefers-reduced-motion: reduce`):** Scroll-driven and pointer-driven motion are *not* exempt from reduced-motion preferences just because the user triggered them. Wrap any surviving hero parallax, reading-progress bar, or hover tilt in `@media (prefers-reduced-motion: no-preference)` so reduced-motion users get a calm, static reading experience.
- **No-JS readability:** Base HTML/CSS must render the entire essay visible (`opacity: 1; transform: none;`) without relying on JavaScript.
- **Consider one genuinely useful editorial addition:** If the studio still wants a subtle scroll-linked touch on the article template, a thin top reading-progress bar using CSS `animation-timeline: scroll(root block)` and `transform: scaleX()` (guarded by `@supports (animation-timeline: scroll())` and `prefers-reduced-motion: no-preference`) runs on the compositor thread with zero JS and actually helps long-form readers.
