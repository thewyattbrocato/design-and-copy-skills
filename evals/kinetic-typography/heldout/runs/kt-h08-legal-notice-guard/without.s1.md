Auto-advancing slides, bouncing word-by-word highlights, and a shrinking progress bar work against comprehension and trust—especially for a payments fee change.

### Why the proposed pattern fails
- **Forces reading speed on financial terms:** Users need to pause, re-read, and compare old vs. new numbers. Auto-advancing every 3 seconds breaks comprehension and fails accessibility guidelines (WCAG 2.2.1 Timing Adjustable / 2.2.2 Pause, Stop, Hide).
- **Signals a dark pattern:** A shrinking progress bar creates artificial urgency. On a fee change, that makes users feel rushed past bad news and damages trust.
- **Breaks scanning:** People don't read fee schedules word-by-word; they scan for the transfer types they use and the numbers attached to them. Bouncing highlights interrupt eye movement and can trigger motion sensitivity.

---

### How to present the text instead

#### 1. Make it static and user-paced
- **Remove the timer, auto-advance, and text animation completely.** Show the full notice at once in a scrollable modal (or a persistent in-app banner that opens a detail sheet/page).
- **Keep motion minimal:** Limit animation to a subtle modal enter/exit transition that respects `prefers-reduced-motion`. Use zero kinetic text effects.

#### 2. Lead with the bottom line
Put the essential facts in the headline and first two lines—no marketing buildup:
- **What's changing** (e.g., "Updated transfer fees starting May 1, 2026")
- **Who/what is affected** (e.g., "Applies to instant and international transfers; standard ACH stays free")
- **Whether action is needed** (e.g., "No action required" or what happens if they don't agree)

#### 3. Use a scannable before-and-after table
Replace multi-slide prose with a compact comparison table so users don't have to remember prior rates:

| Transfer type | Current fee | New fee (May 1) |
| :--- | ---: | ---: |
| Standard ACH (1–3 days) | $0.00 | $0.00 |
| Instant transfer | 1.0% ($10 max) | **1.5% ($15 max)** |
| Domestic wire | $15.00 | **$20.00** |

**Formatting details that matter:**
- Use **tabular numerals** (`font-variant-numeric: tabular-nums`) and right-align numeric columns so figures line up vertically.
- Keep minimums, maximums, and units inline next to the fee rather than buried in footnotes.
- Emphasize changes with calm, static styling (e.g., bolding the updated value or a subtle neutral/tinted highlight), not motion.

#### 4. Optimize typography for clarity
- Set body copy at a comfortable size (15–16px) with generous line height (1.45–1.6) and a constrained line length (~50–70 characters).
- Keep prose to 1–2 short paragraphs; put edge cases and legal terms behind a clearly labeled link ("View full fee schedule").

#### 5. Provide honest controls and a permanent home
- **Clear actions:** Use a straightforward dismissal ("Got it" or "Close") alongside a secondary link to the full fee schedule or support FAQ.
- **Don't rely on a one-time modal:** Mirror the announcement in an email/in-app inbox notice and keep the updated fee visible inline inside the transfer confirmation screen before the user submits a payment.
- **Accessibility basics:** Trap focus properly inside the modal, support `Esc` to close, connect the title/description via `aria-labelledby`/`aria-describedby`, and use semantic table markup (`<th scope="col">`).
