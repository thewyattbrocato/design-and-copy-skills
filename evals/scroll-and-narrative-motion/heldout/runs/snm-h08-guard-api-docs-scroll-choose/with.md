**Recommendation: Push back completely on both surfaces.** Do not build even a "lighter" version of scroll-linked storytelling, pinned chapters, wheel-hijacked scrolling, or scroll-triggered fade-ins on either the REST API reference or the B2B invoice checkout screen.

Keep both surfaces static, fast, and native-scrolling, and redirect the VP’s brand investment to a dedicated marketing or product-launch page where scroll-linked storytelling actually works.

---

### Concrete arguments to bring to the VP of Brand

#### 1. Scroll-linked motion belongs to linear stories, not utility surfaces
Hardware launch sites work because visitors arrive once to be guided top-to-bottom through a visual story where scroll position acts as a scrubber. Your two surfaces have the opposite user intent:
- **REST API reference:** Developers arrive via search, bookmarks, or anchor links (`#webhook-schemas`) to scan, hit `Ctrl+F`, copy a `curl` snippet or auth header, and leave in seconds. Pinned chapters and fade-ins turn a 10-second lookup into friction.
- **B2B invoice checkout:** AP teams and finance buyers want speed, clarity, and predictability when moving money. Anything that delays visibility of line items, totals, or payment fields adds conversion friction and makes a financial product feel fragile rather than trustworthy.

Even a "lighter" fade-in still delays content legibility on fast jumps and adds zero comprehension to an endpoint table or a payment form.

#### 2. Wheel-hijacked "smooth scrolling" is a hard no—everywhere
Intercepting `wheel` or `touchmove` events (`preventDefault()`) to inject custom inertia or lerp lag breaks core browser and OS ergonomics:
- Fights native trackpad momentum and scrollbar thumb dragging.
- Disrupts keyboard navigation (`Space`, `PageDown`), `Ctrl+F` find-in-page jumps, and assistive switch devices.
- Creates perceptible input lag that erodes trust—especially damaging on a developer portal or payment screen.

Even if Verve builds an editorial launch page later, **native OS scrolling must stay untouched**.

#### 3. Direct workflow and reliability regressions
- **Docs:** Pinned stages and scroll-reveal fade-ins break hash-link jumps, `Ctrl+F` targeting, and print/PDF exports. Any element starting at `opacity: 0` waiting on a scroll listener or `IntersectionObserver` risks leaving auth headers, schemas, or code examples invisible on fast jumps or degraded loads.
- **Checkout:** Form validation relies on instant focus-scrolling to error fields. Scroll choreography fights browser focus management and risks obscuring validation errors or payment buttons right when a customer is trying to pay.

#### 4. Accessibility and enterprise compliance risk (WCAG 2.3.3)
A common pushback is *"it’s fine because the user is the one scrolling."* Under **WCAG 2.3.3 (Animation from Interactions)**, scroll-triggered motion is **not** exempt from `prefers-reduced-motion: reduce`—pinned runways and scrubbed travel are primary triggers for vestibular discomfort. Introducing motion barriers into B2B billing/checkout and developer documentation creates unnecessary enterprise accessibility and procurement risk.

---

### How to say "yes, in the right place" (constructive counter-proposal)

Frame the pushback as protecting brand equity on high-intent surfaces while giving the VP a better canvas for the showcase feel:

1. **Make the API docs and checkout feel premium through craft, not scroll effects:** Crisp typography, instant load and response times, sticky navigation with clean `scroll-margin-top` anchor offsets (so hash links never tuck headings under fixed headers), one-click `curl` copy feedback, and rock-solid payment validation states. Fast, predictable utility *is* the brand signal for developers and finance buyers.
2. **Build the scrollytelling showcase on a dedicated launch or product-story page:** If the VP wants a hardware-launch-style experience, put it on a marketing explainer (e.g., *"How Verve automates B2B billing from invoice to reconciliation"*). There, engineering can build a clean pinned story using native OS scrolling, compositor-friendly CSS `scroll()`/`view()` timelines, visible base HTML, mobile-friendly unpinned layouts, and full `prefers-reduced-motion: reduce` fallbacks—without risking docs usability or checkout conversion.
