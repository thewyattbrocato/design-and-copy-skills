### Recommendation: Push back completely on both surfaces

Do **not** compromise on a "lighter version" of scroll-linked storytelling for API reference docs or B2B invoice checkout. Even a subtle implementation of wheel hijacking, pinned chapters, or scroll-triggered fade-ins actively degrades the core job of both pages.

The core distinction to make with the VP is **narrative vs. utility**:
- A **hardware launch site** is a one-time, linear, leisure-paced story designed to create awe.
- **API docs and invoice checkout** are repeat-use, non-linear, high-intent tools where "premium" means **speed, clarity, and zero friction**.

---

### Concrete Arguments to Bring to the VP

#### 1. Why all three techniques fail on utility surfaces
- **Wheel-hijacked smooth scrolling destroys user control and accessibility:** It overrides OS/trackpad inertia, mouse-wheel detents, keyboard navigation, and scrollbar dragging. It also breaks browser scroll restoration, conflicts with `prefers-reduced-motion` (causing vestibular discomfort for some users), and makes fast scrolling feel sluggish.
- **Pinned scroll-scrubbed chapters break non-linear workflows:** They turn a 1-second scan into multiple wheel flicks, break deep-link anchor offsets, and routinely collide with varied viewport sizes, split-screen windows, and 125–200% browser zoom.
- **Scroll-triggered fade-ins hide content users are actively hunting for:** Fast scrollers hit blank whitespace waiting for elements to animate in, which creates *perceived slowness* and breaks `Cmd+F` / in-page search and Print-to-PDF.

#### 2. Surface-specific impact: REST API Reference Docs
- **How developers actually use docs:** Non-linearly, often in a half-screen window next to an IDE, jumping straight to deep links (`#webhook-events`), hitting `Cmd+F` for an auth header or error code, copying `curl` examples, and returning dozens of times during integration.
- **What breaks:**
  - Deep links and `Cmd+F` land on invisible (`opacity: 0`) or mis-offset pinned sections.
  - Text selection and copy-paste jank when scroll containers are hijacked.
  - **Brand perception backfires with engineers:** In developer tooling (think Stripe, Twilio, Cloudflare), brand prestige comes from *instant load, zero-latency search, crisp typography, and rock-solid predictability*. Theatrical scroll effects signal "marketing built this, not engineers" and erode technical trust.

#### 3. Surface-specific impact: B2B Invoice Checkout & Payment-Method Screen
- **How finance/AP buyers actually use checkout:** High-stakes transactions (often large ACH/wire/card amounts), frequently done under time pressure, on corporate laptops, and saved/printed to PDF for accounting approval.
- **What breaks:**
  - **Direct revenue and trust risk:** Unusual scroll physics or delayed fade-ins on a payment screen feel like UI lag or a glitch—right when a buyer is deciding whether it's safe to authorize a payment.
  - **Print/PDF and audit breakage:** Scroll-triggered `opacity: 0` sections frequently vanish when finance teams print or export the invoice/confirmation to PDF.
  - **Keyboard & validation friction:** AP staff tab rapidly through billing fields; hijacked scroll and pinned containers interfere with browser auto-scrolling to focused inputs and inline error messages.
  - **Reliability cost:** Checkout is the highest-leverage surface for uptime and conversion. Custom scroll-jacking JS adds bundle weight, cross-browser edge cases, and friction with hosted payment iframes/3DS modals.

---

### How to Frame It Constructively (Don't Just Say "No")

Align with the VP's underlying goal—making Verve Billing feel **crafted, modern, and unmistakably premium**—and redirect the energy to where it wins:

1. **Put scroll-linked storytelling where users *want* a story:** Propose using restrained scroll-linked storytelling (still respecting native scroll and `prefers-reduced-motion`) on top-of-funnel brand surfaces: the homepage, a major product launch page, an interactive "How Verve Billing Works" tour, or flagship customer stories.
2. **Define what "premium craft" looks like on Docs and Checkout:**
   - **API Docs:** Sub-100ms `Cmd+K` search, clean native CSS `position: sticky` nav/code panels (no scroll hijacking), crisp syntax highlighting, instant one-click copy with a snappy 150ms confirmation state, and zero layout shift.
   - **Invoice Checkout:** Instant render, authoritative typographic hierarchy on totals/due dates, subtle tactile micro-interactions (focus rings, button press feedback, smooth inline validation, clear payment-processing-to-receipt transitions), and a spotless print/PDF layout.
3. **If they still push for checkout:** Anchor the conversation on risk—any interaction change on checkout must be A/B tested against **payment completion rate, time-to-pay, and support tickets**, and it isn't worth spending engineering cycles on an experiment with strong downside risk to revenue when the brand lift can be captured safely on marketing pages.
