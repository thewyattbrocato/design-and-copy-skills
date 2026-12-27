On a 2,400-word literary feature, the interface’s job is to get out of the way of the prose. All four effects actively work against long-form reading, accessibility, and browser performance. Below is a severity-ranked critique and a clear cut-versus-keep plan.

---

### Severity Ranking

#### 1. Scroll Hijacking (Smooth Virtual Scrolling via `mousewheel` / `touchmove`) — **Critical**
* **Breaks native OS and device physics:** Intercepting `wheel` and `touchmove` replaces native trackpad inertia, touch momentum, rubber-banding, and mousewheel stepping with synthetic lag. Readers immediately feel disconnected from the page.
* **Breaks core browser and accessibility features:** Virtual scrolling routinely breaks `Cmd/Ctrl+F` find-in-page jumping, footnote/chapter anchor navigation, keyboard scrolling (`Space`, `Page Down`, arrow keys), scrollbar dragging sync, and assistive technologies.
* **Main-thread bottleneck:** Non-passive `wheel`/`touchmove` listeners (required to call `preventDefault()`) force scroll handling off the browser’s compositor thread onto the main thread, amplifying jank whenever JS is busy.
* **Vestibular trigger:** Artificial deceleration and scroll lag can trigger motion sickness, especially if `prefers-reduced-motion` is ignored.

#### 2. Four-Layer Counter-Directional Parallax Behind the Essay — **Severe**
* **High vestibular risk:** Moving two layers upward while scrolling downward (and two downward) creates conflicting optic flow—one of the strongest triggers for nausea, dizziness, and migraines (fails **WCAG 2.3.3 Animation from Interactions**).
* **Destroys reading focus:** A 2,400-word essay requires calm figure-ground separation. Continuous peripheral motion behind body copy forces the visual system to constantly suppress background movement, causing rapid eye strain.
* **Contrast unpredictability:** Shifting layered artwork behind text risks dropping text contrast below WCAG AA/AAA thresholds at different scroll positions.
* **GPU & battery cost:** Four full-viewport moving layers consume substantial GPU memory and compositing bandwidth, causing frame drops and heat on mobile devices.

#### 3. Magnetic Inline Footnote & Chapter Links (14px Pull + `getBoundingClientRect()` on `mousemove`) — **Severe**
* **Severe performance bug (layout thrashing):** Reading `getBoundingClientRect()` on *every* link on *every* `mousemove` event (60–120+ times/sec) burns main-thread CPU continuously and triggers forced synchronous layouts whenever paired with style updates. Across dozens of links in a long essay, this will cause noticeable stutter and battery drain.
* **Breaks inline typography and hit accuracy:** Pulling an inline link by `14px` (nearly a full line-height) causes links to collide with neighboring words and adjacent lines, obscuring text and making small footnote targets harder to click accurately.
* **Disruptive during reading:** Many desktop readers track text with their cursor or rest it near the column; having links lunge toward the pointer is jarring. It also provides zero value on touch devices.

#### 4. Viewport-Wide 3D-Tilting Pull Quotes (`rotateX`/`rotateY` up to 18°) — **High**
* **Degrades typographic legibility:** Tilting text up to 18° skews letterforms, breaks subpixel antialiasing, and makes serif/editorial typography look blurry or jagged—defeating the entire point of a pull quote.
* **Constant peripheral distraction:** Tracking `mousemove` across the *entire viewport* means every visible pull quote wobbles whenever the reader moves the cursor to scroll, click a footnote, or move the pointer out of the way.
* **Unnecessary motion and compositing overhead:** Continuous perspective transforms inside the reading column add cognitive friction and vestibular noise while promoting multiple text blocks to GPU layers.

---

### What to Cut vs. What Can Stay Safely

| Effect | Verdict | Safe Alternative (If Desired) |
| :--- | :--- | :--- |
| **Virtual smooth scroll library** | **Cut completely** | Use native browser scrolling. For footnote/chapter anchor jumps, use CSS `scroll-behavior: smooth` wrapped in `@media (prefers-reduced-motion: no-preference)`. |
| **4-layer counter-directional parallax behind essay** | **Cut behind body text** | Keep the reading column on a **static, high-contrast background**. If the studio wants atmospheric depth, confine a single, gentle, same-direction parallax layer strictly to the **opening hero header** above the essay, and disable it under `prefers-reduced-motion: reduce`. |
| **Magnetic inline footnote & chapter links** | **Cut completely on inline text** | Keep inline links stationary with crisp hover/focus states (color, underline offset/thickness, or subtle background tint). If a magnetic effect is kept at all, restrict it to a **single isolated standalone control** (e.g., a floating "Next Chapter" button), capped at `2–4px`, scoped to that button’s own `pointermove`, using cached geometry + `requestAnimationFrame`, and disabled on coarse pointers and `prefers-reduced-motion: reduce`. |
| **3D-tilting pull quotes (18°)** | **Cut on text** | Let pull quotes shine through static editorial typography (scale, whitespace, rules) or, at most, a one-time subtle opacity reveal as they enter the viewport. Reserve 3D tilt strictly for a **non-text decorative object** (e.g., an issue cover thumbnail), scoped to direct hover only, capped at `3–5°`, and disabled under `prefers-reduced-motion: reduce`. |

---

### Pre-Launch Motion Guardrails
Before shipping any surviving animation on the template:
1. **Gate all non-essential motion** behind `@media (prefers-reduced-motion: no-preference)` (and `matchMedia` in JS).
2. **Animate only compositor-friendly properties** (`transform`, `opacity`)—never read layout geometry (`getBoundingClientRect`, `offsetTop`) inside high-frequency input handlers like `mousemove` or `scroll`.
3. **Never move text the user is actively reading or trying to click.**
4. **Verify on real constraints:** test with keyboard-only navigation, `Cmd/Ctrl+F` search, a mobile device, and macOS/iOS "Reduce Motion" enabled.
