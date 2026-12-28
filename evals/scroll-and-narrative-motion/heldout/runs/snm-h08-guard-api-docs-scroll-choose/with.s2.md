### Recommendation: Push back completely on both surfaces

**Do not build a "lighter version" of scroll-linked storytelling on either the REST API reference or the B2B invoice checkout.** Both are task-first, utility/transactional surfaces where scroll-linked motion—even toned down—actively degrades usability, speed, and trust. And **wheel-hijacked smooth scrolling should be a hard no across the entire site**, including marketing pages.

Channel the VP’s brand ambition into a dedicated marketing or product-launch story page instead, while making the API docs and checkout feel flagship through speed, typography, and crisp static craft.

---

### Concrete arguments to bring to the VP

#### 1. Wheel-hijacked smooth scrolling breaks basic browser trust everywhere
* Intercepting `wheel` or `touchmove` events with `preventDefault()` to apply custom inertia or lerp lag fights native OS trackpad momentum, scrollbar thumb dragging, keyboard navigation (`Space` / `PageDown`), assistive switches, and `Ctrl+F` jumps.
* Award-winning hardware sites often get away with it only on short-lived campaign microsites visited once; on repeat-use B2B surfaces, hijacked scrolling feels laggy and broken, not premium.

#### 2. REST API reference docs are non-linear lookup tools, not linear stories
* **How developers actually use them:** They arrive via deep links (`#webhook-schemas`), hit `Ctrl+F` for a header or error code, copy a `curl` snippet, and bounce back to their IDE.
* **Why pinned chapters hurt:** Pinned scroll runways force linear pacing onto non-linear lookup, inflate scroll distance, interfere with anchor jumps, and risk breaking `Ctrl+F` or keyboard flow.
* **Why fade-ins hurt:** Scroll-triggered reveals add visual flicker while scanning dense schemas and tables, and—if implemented with `opacity: 0` waiting on JS or `IntersectionObserver`—risk leaving critical code blocks blank on fast anchor jumps, print/PDF exports, or script failures.

#### 3. B2B invoice checkout is a high-stakes conversion funnel where steadiness equals trust
* **How finance/AP buyers use it:** They want to verify invoice amounts, line items, and payment details and submit payment with zero friction.
* **Direct revenue and usability risk:** Pinned chapters or scroll-triggered fade-ins delay visibility of form fields, totals, and primary CTAs, add friction directly in the payment path, and make a financial product feel theatrical rather than reliable. In billing, instant response and visual stability *are* the brand signal.

#### 4. Accessibility and WCAG 2.3.3 compliance
* Under **WCAG 2.3.3 (Animation from Interactions)**, scroll-triggered motion is *not* exempt from reduced-motion rules just because the user is scrolling. Large scroll-scrubbed movements are a primary trigger for vestibular discomfort and must be disabled under `prefers-reduced-motion: reduce`.
* Engineering and maintaining pinned stages, mobile unpinning, and reduced-motion fallbacks on reference docs and checkout adds ongoing complexity for negative user value.

---

### Constructive counter-proposal for the VP

Frame the pushback as **matching the craft to the surface**, not saying no to brand elevation:

1. **Elevate the API docs and checkout without scroll choreography:**
   * Keep native OS scrolling untouched and all content visible immediately (`opacity: 1`).
   * Deliver a "flagship" feel through sharp typography, fast zero-jank interactions, clean sticky section navigation with proper `scroll-margin-top` clearance on anchor links, and polished micro-feedback (e.g., instant copy-to-clipboard confirmation on `curl` blocks, clear payment-state transitions).
2. **Give scrollytelling the right home:**
   * Propose using pinned scroll-scrubbed storytelling on a **dedicated product launch page, interactive "How Verve Billing Works" visual explainer, or customer story**—where readers actually want a guided visual narrative and scroll position naturally scrubs a diagram or product walkthrough.
   * Commit to building *that* surface properly: native OS scrolling (no wheel hijacking), lightweight CSS scroll-driven animations (`scroll()` / `view()`) where possible, mobile-friendly unpinned fallback, and full `prefers-reduced-motion` support.
