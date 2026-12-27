### Recommendation

**Push back completely on all three techniques for both surfaces—do not build a "lighter version."**

A scaled-back version of scroll-linked storytelling still breaks core workflows on utility and transactional pages while delivering none of the spectacle the VP wants. Hardware launch sites are **one-time, passive, linear storytelling** experiences. API docs and B2B invoice checkout are **high-frequency, non-linear, task-critical tools**. On these two surfaces, speed, predictability, and zero friction *are* the brand.

Instead of compromising on docs and checkout, **draw a clear line between narrative surfaces and utility surfaces**, and redirect the VP’s energy to places where scroll storytelling actually works—while offering high-craft micro-interactions that make docs and checkout feel genuinely premium.

---

### Concrete Arguments to Bring to the VP

#### 1. REST API Reference Documentation
* **Breaks how developers actually use docs:** Engineers don’t read API references top-to-bottom. They arrive via deep links (`#webhook-schemas`), hit `Cmd+F` for a header or field name, copy a `curl` block, switch to their terminal, and jump back.
  * **Scroll-triggered fade-ins** hide or delay content below the fold during fast scanning and jumps.
  * **Pinned chapters** break anchor-link scroll offsets and make jumping back and forth disorienting.
  * **Wheel-hijacked scrolling** breaks native browser find-in-page positioning and destroys flick-scroll muscle memory across trackpads, mice, and OS scroll settings.
* **Hurts brand credibility with technical buyers:** In billing and developer infrastructure (Stripe, Twilio, Plaid), "award-winning" means instant load, zero jank, crisp typography, and effortless copy-paste. Heavy scroll choreography on an API reference signals to engineers that marketing overrode usability—and subtly undermines trust in the reliability of the underlying billing API.

#### 2. B2B Invoice Checkout & Payment-Method Screen
* **Directly threatens revenue and conversion:** A finance controller or AP clerk paying a B2B invoice is in a high-scrutiny, low-patience state. Anything that delays the visibility of line items, tax, totals, or payment fields (fade-ins), alters how the page moves under their cursor (wheel-hijacking), or pins sections unexpectedly creates friction and triggers bug/fraud anxiety.
* **Breaks critical browser and OS integrations:** Autofill, password managers (1Password, Bitwarden), keyboard tabbing (`Tab` / `Shift+Tab`), and browser zoom rely on standard document flow and native scrolling. Custom scroll containers and pinned transforms routinely misalign autofill popups, clip validation errors, or trap keyboard focus.
* **Creates accessibility and enterprise compliance risk:** Enterprise B2B buyers increasingly ask for WCAG 2.1/2.2 AA compliance and VPATs. Scroll-linked motion and scroll-jacking trigger vestibular discomfort (requiring full `prefers-reduced-motion` fallbacks) and degrade keyboard and screen-reader navigation.
* **Adds fragility to your highest-stakes code path:** Checkout should have the smallest possible JS surface area and zero layout shift. Smooth-scroll and pinning libraries are notorious for cross-browser regressions on iOS Safari, external mice, and high-DPI/zoomed viewports.

#### 3. Why a "Lighter Version" Doesn't Work
* Scroll-hijacking and scroll-pinning aren't dials you can turn down to 20% and make harmless—even subtle scroll inertia feels broken to power users, and even fast scroll-triggered fades add perceived latency when someone is scanning an invoice or hunting for an auth header.
* You end up paying the engineering, QA, and accessibility maintenance cost without getting the visual impact the VP originally admired.

---

### How to Frame This Constructively with the VP

You’ll get a much better outcome if you align on the VP’s **goal** (making Verve Billing look unmistakably modern and high-craft) while being firm on the **medium**:

1. **Separate Narrative vs. Utility surfaces:**
   * *Narrative surfaces* (homepage, product launch pages, interactive "How Verve Works" tours, annual release microsites) are where pinned chapters and scroll-linked storytelling belong—visitors are in discovery mode, and engineering can build them cleanly with `prefers-reduced-motion` support.
   * *Utility/transactional surfaces* (API docs, checkout, billing portal) communicate brand quality through **effortless speed, precision, and restraint**.
2. **Offer "quiet craft" upgrades for Docs and Checkout instead:**
   * **API Docs:** Crisp typography, instant client-side search, native CSS `position: sticky` for the right-hand code column (no scroll-jacking), snappy language-tab switching (`curl` / Node / Python), and tight 150ms micro-feedback on "Copy" buttons.
   * **Checkout:** Zero layout shift, instant inline validation, subtle 150–200ms state transitions (card brand recognition, payment-method tab switch, submit button loading → confirmed checkmark), and flawless keyboard/autofill support.
3. **Keep a data backstop if they still push:**
   * If the VP insists on testing scroll effects on either surface, ask to gate it behind a small, time-boxed usability check or A/B test with explicit kill criteria: **checkout completion rate, time-to-pay, and support tickets** for billing; **time-to-first-copy and search/anchor usability** for docs. Framing the decision around measurable conversion and developer-trust risk usually resolves the debate before any code is written.
