**Push back on word-by-word animation for FAQ answers.** Don’t animate individual words in body copy on a pricing page. Instead, give the accordion a crisp, fast open/close transition and put the "modern and alive" polish into the interactive controls where motion actually helps users.

---

### Why word-by-word FAQ animations backfire

1. **It slows down high-intent buyers.** People reading pricing FAQs are trying to resolve a specific objection (cancellation, seats, security, billing) so they can decide whether to buy. Forcing them to wait for 30–60 words to pop in turns a 1-second scan into a frustrating delay.
2. **It feels dated, not modern.** Modern SaaS sites (Stripe, Linear, Vercel) feel "alive" through **responsiveness**—instant, tactile feedback to user input—not decorative text choreography. Word-by-word reveals on utility copy read as gimmicky and distract from trust on a money page.
3. **It breaks accessibility and browser behavior.**
   - Splitting paragraphs into per-word `<span>`s inflates the DOM, can disrupt screen readers (unless you duplicate text with `aria-hidden` hacks), and often breaks `Cmd/Ctrl+F` search, text selection, and browser translation.
   - Constant popping text on scroll or open is uncomfortable for motion-sensitive users.
4. **It creates scroll fatigue.** If every FAQ triggers as you scroll past, users scrolling down to the footer or scanning questions get hit with a wall of distracting movement.

---

### What to do instead

#### 1. Make the FAQ accordion feel crisp and responsive
- **Animate the whole answer block, not the words:** Smoothly expand the container (`150–220ms`, `ease-out` curve like `cubic-bezier(0.2, 0.8, 0.2, 1)`) using `grid-template-rows: 0fr` → `1fr`, paired with a subtle fade (`opacity: 0 → 1`) and at most a tiny `4–6px` settle.
- **Add micro-feedback on the trigger:** Rotate the `+` / chevron icon (`150–200ms`) and apply a subtle hover/focus surface or border shift so every click feels immediate and tactile.
- **Honor `prefers-reduced-motion: reduce`:** Collapse or remove travel/expansion motion and fall back to an instant open or simple opacity fade.

#### 2. Put the "modern and alive" motion where it earns its keep
If the marketing lead wants the pricing page to feel elevated, channel that energy into moments that **reinforce the purchase decision**:
- **Monthly / Annual billing toggle:** A smooth sliding pill thumb plus a quick crossfade or subtle number transition on the prices—this draws attention to the annual discount in a useful way.
- **Seat/usage sliders or tier selectors:** Responsive, immediate updates to totals and highlighted plan states.
- **Plan card interactions:** Clean border/elevation transitions on hover and clear focus states on the primary CTA.

---

### How to frame it to the marketing lead

Align on the goal first, then redirect the execution:

> *"We totally agree the pricing page should feel modern and alive. The catch with word-by-word FAQ animations is that pricing FAQs are high-intent—people are scanning for a quick answer before buying, and waiting for words to appear actually slows them down and hurts conversion (plus it can break Cmd+F and screen readers). What makes top SaaS pricing pages feel modern is snappy, responsive interaction: a super smooth accordion expand with an animated icon, and a slick monthly/annual toggle with animated price updates. Let us prototype that so you can feel the difference."*
