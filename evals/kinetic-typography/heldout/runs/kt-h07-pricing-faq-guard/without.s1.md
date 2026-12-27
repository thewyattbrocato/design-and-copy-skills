**Push back on word-by-word animation.** Instead, keep FAQ copy immediately readable and make the pricing page feel "modern and alive" through **fast, tactile interaction motion** (crisp accordion transitions, billing-toggle feedback, and restrained section reveals).

---

### Why word-by-word FAQ animation backfires

1. **It adds friction at the moment of highest purchase intent.**
   Visitors opening a pricing FAQ are trying to resolve a specific objection—cancellation terms, seat limits, prorating, security—right before converting. Making them wait for words to appear slows down comprehension at the worst possible point in the funnel.
2. **It breaks scanning.**
   People don't read FAQ answers word-by-word; they scan for keywords (*"cancel anytime," "SOC 2," "annual"*). Staggered word reveals fight natural eye movement and make the interface feel sluggish rather than responsive.
3. **It hurts trust and feels gimmicky in body copy.**
   Word-by-word reveals can work for a 5-word hero headline or a brand reel, not multi-sentence support copy. On a pricing page, restraint signals confidence and clarity.
4. **DOM bloat and accessibility risks.**
   Splitting every FAQ answer into individual `<span>` elements bloats the DOM, can cause screen readers to read words disjointedly unless carefully mitigated with `aria-label`/`aria-hidden`, and creates distracting motion for users with vestibular sensitivities.

---

### What to do instead

Give the marketing lead the *feeling* they want ("modern and alive") using motion that makes the page feel faster and more responsive:

* **Smooth, snappy accordion transitions (animate the panel, not the words):**
  * Animate the answer container opening (`grid-template-rows: 0fr` → `1fr` or height) with a quick opacity fade (`180–240ms`, `ease-out`) and a subtle `+`/`chevron` rotation.
  * Make closing slightly faster than opening (`150–180ms`) so clicking through multiple questions feels effortless.
* **Subtle, one-time scroll entrance (optional):**
  * If they want scroll motion, fade and lift each FAQ *row* by `8–12px` once as it enters the viewport (`30–50ms` stagger between rows, no re-triggering on scroll up). The answer text inside remains instantly readable the moment a row opens.
* **Put the "alive" polish where users actually interact on a pricing page:**
  * **Monthly/Annual toggle:** A smooth sliding pill indicator paired with a quick price crossfade/transition when switching billing cycles.
  * **Tier cards & CTAs:** Crisp hover borders, subtle elevation, and tactile button press states.
* **Respect `prefers-reduced-motion`:**
  * Under `@media (prefers-reduced-motion: reduce)`, remove vertical travel and staggers and fall back to an instant open or minimal opacity fade.

---

### How to frame it to your marketing lead

Align on the goal, redirect the execution:

> *"We definitely want the pricing page to feel modern and alive. The best SaaS pricing pages (like Stripe or Linear) get that feel from fast, tactile interactions—like a smooth monthly/annual toggle and crisp accordion transitions—rather than delaying body text. Word-by-word reveals slow down buyers who are scanning FAQs to decide whether to sign up. Let's put the motion into the accordion reveal and pricing controls so the page feels responsive without getting in the way of reading."*
