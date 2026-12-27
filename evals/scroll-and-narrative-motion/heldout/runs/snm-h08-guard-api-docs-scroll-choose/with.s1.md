### Recommendation: Push back completely on both surfaces

Do **not** build a "lighter version" of scroll-linked storytelling for the REST API docs or the B2B invoice checkout screen. Keep both surfaces static with native scrolling intact, and redirect the VP's appetite for high-craft brand motion to a surface where it actually belongs (such as a dedicated product launch or marketing explainer page).

Scroll-linked storytelling works when **scroll position is the scrubber** for a linear narrative (hardware teardowns, visual essays, guided launches). On reference and transactional surfaces, it directly fights how users accomplish their tasks.

---

### Concrete arguments to bring to the VP

#### 1. Wheel-hijacked smooth scrolling is a hard no—even on marketing sites
* **Breaks core browser and OS controls:** Intercepting `wheel` or `touchmove` with `preventDefault()` and custom inertia/lerp lag fights native trackpad momentum, scrollbar thumb dragging, keyboard scrolling (`Space`/`PageDown`), assistive switch devices, and `Ctrl+F` find-in-page jumps.
* **Erodes perceived quality:** Users immediately feel when a page overrides their device's native scroll physics. Instead of feeling "premium," it reads as sluggish or broken—especially on a financial/billing product where users expect precision and control.

#### 2. REST API Reference Docs: speed and direct access *are* the brand
* **Non-linear usage:** Developers do not read API references top-to-bottom like a launch story. They land via deep links (`#webhook-schemas`), hit `Ctrl+F` for a header name, scan payloads, and copy `curl` snippets in seconds.
* **Pinned chapters break navigation:** Sticky scroll runways introduce artificial "dead scroll" distance, disrupt anchor jumps, and make it harder to cross-reference an auth header against an endpoint schema.
* **Fade-ins add friction and risk invisible content:** Waiting for scroll-triggered fade-ins slows down rapid scanning. Worse, if content starts at `opacity: 0` waiting on a scroll listener, any script failure, fast scroll, or mid-page anchor jump can leave critical documentation blank.

#### 3. B2B Invoice Checkout & Payment Screen: motion creates conversion and trust risk
* **Transactional intent:** A finance lead or AP clerk paying a B2B invoice wants zero surprises. Any delay revealing totals, line items, or payment-method fields introduces friction right at the point of revenue collection.
* **Form and keyboard disruption:** Pinned sections and scroll-gated reveals interfere with `Tab` navigation, browser autofill, and scrolling back up to double-check an invoice number or billing address.
* **Mobile fragility:** Pinned stages and scroll choreography frequently break or feel cramped on mobile browsers (where dynamic address bars shift viewport heights), putting mobile invoice approvals at risk.

#### 4. Accessibility and B2B enterprise compliance (WCAG 2.3.3)
* **User-triggered scroll motion is not exempt:** Under **WCAG 2.3.3 (Animation from Interactions)**, scroll-scrubbed movement and large parallax/pinned transitions are primary triggers for vestibular discomfort and must be disabled under `prefers-reduced-motion: reduce`.
* **Unnecessary compliance surface:** Introducing scroll choreography to core billing and developer portals creates avoidable accessibility audit risk for enterprise B2B customers—with zero usability upside.

---

### How to frame a constructive counter-proposal ("Yes, and...")

Rather than a flat "no," give the VP two concrete ways to get the brand elevation they want without hurting product metrics:

1. **Elevate the docs and checkout through *craft*, not scroll choreography:**
   * **API Docs:** Invest in crisp typography, clean layout hierarchy, a sticky table-of-contents sidebar with proper `scroll-margin-top` anchor clearance (so jumped headings never tuck under the header), instant search, and snappy copy-to-clipboard feedback.
   * **Checkout:** Focus on high-trust visual polish—clear visual hierarchy, calm spacing, instant inline validation, and subtle, functional UI feedback on payment selection and submission.
2. **Channel scroll-scrubbed storytelling into a dedicated launch or explainer page:**
   * Offer to build a true editorial showcase on the marketing site (e.g., *"How Verve Billing automates invoice-to-cash"* or a flagship release page) where scroll-linked visuals genuinely clarify a story.
   * Build it to high engineering standards: native scrolling only (no wheel hijacking), lightweight CSS `scroll()`/`view()` timelines before adding JS runtimes, visible base HTML, clean mobile unpinning, and a full `prefers-reduced-motion` stepped fallback.
