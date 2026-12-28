**Push back on the word-by-word animation.** Keep the marketing lead’s goal ("modern and alive"), but apply motion to the *interaction* (the accordion and pricing controls), not to the words people are trying to read.

---

### Why word-by-word pop-in hurts a pricing FAQ

1. **It adds friction at the highest-intent moment on the site.**
   Visitors in a pricing FAQ aren't browsing for delight—they're checking deal-breakers (cancellation terms, seat pricing, security, refunds) right before converting. Making them wait for an answer to finish appearing after they already clicked to read it feels obstructive, not modern.

2. **It breaks scanning and feels slow.**
   People don't read FAQ answers word-by-word; they scan for keywords ("prorated," "SOC 2," "cancel anytime"). Even a fast 35ms stagger across a 40-word answer takes ~1.4 seconds to finish—which feels laggy compared to how fast modern SaaS UIs respond.

3. **It creates real accessibility and DOM issues.**
   - Splitting text into per-word `<span>` nodes can cause screen readers (especially VoiceOver) to pause awkwardly between words unless extra ARIA workarounds are added.
   - Continuous popping motion across multiple rows is visually fatiguing and problematic for motion-sensitive users.
   - Triggering it on scroll risks leaving answers invisible or mid-animation when users scroll quickly or jump via anchor links.

---

### What to do instead

Give the page a crisp, responsive feel where motion actually reinforces user intent:

- **Animate the accordion as a single unit:**
  - Smoothly expand/collapse the panel (`180–240ms`, ease-out—e.g. `cubic-bezier(0.22, 1, 0.36, 1)`) using `grid-template-rows: 0fr → 1fr` (or measured height).
  - Pair it with a subtle whole-block fade (`opacity: 0 → 1`) and at most a tiny settle (`4–6px` translateY) so the answer arrives cleanly and is immediately scannable.
- **Add crisp micro-interactions on the controls:**
  - Rotate or morph the `+`/`−` or chevron icon (`150–200ms`) on toggle.
  - Use a subtle background or border-color transition on row hover/focus.
- **Put the "alive" moments higher up on the pricing page:**
  - A tactile sliding pill on the **Monthly / Annual billing toggle** with a quick cross-fade or subtle digit transition on the prices.
  - Clean hover/selection feedback on plan cards and CTAs.
- **Respect `prefers-reduced-motion`:**
  - Disable movement and collapse transitions (or reduce to an instant/brief opacity change) when the user prefers reduced motion.

---

### How to pitch this to your marketing lead

Align on their goal first, then frame the tradeoff around **conversion and perceived speed**:

> *"We want the pricing page to feel sharp and modern too. The risk with word-by-word reveals in the FAQ is that buyers there are skimming for quick reassurance—if an answer takes a second to trickle in, it actually makes the page feel slower and adds friction right before signup. Instead, let's put that polish into a super crisp accordion transition, icon micro-interaction, and a tactile Monthly/Annual toggle so the page feels fast and alive without holding up the text."*

If they're still skeptical, show a 10-second prototype of a 3-sentence FAQ answer revealing word-by-word next to a snappy 200ms accordion reveal—experiencing the wait firsthand usually settles the debate immediately.
