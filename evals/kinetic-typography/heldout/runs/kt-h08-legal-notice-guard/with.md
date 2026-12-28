Do not animate or auto-advance a transfer fee schedule. Present it as **static, immediately readable, scannable text** inside a user-controlled modal—no 3-second timer, no shrinking progress bar, and no bouncing word-by-word highlights.

### Why the proposed pattern fails
- **Auto-advance + countdown bar:** Financial and fee disclosures must never be yanked away on a clock. Readers need time to compare numbers, check effective dates, or copy details. A 3-second timer creates artificial urgency on a fee change, leaves almost no clean reading hold once transitions are subtracted, and conflicts with WCAG timing-control principles (binding terms should remain open until explicitly acknowledged).
- **Bouncing word-by-word highlights:** Word-by-word motion and bounce are for short video hooks, not pricing or policy copy. They block scanning, make comparing rates harder, create visual fatigue, and can break text selection or screen-reader flow if implemented with split-text DOM wrappers.

### How to handle the presentation instead
1. **Render the full notice statically at `t=0`.** Put the key facts on screen immediately in plain semantic HTML so nothing starts hidden or waits on animation scripts:
   - **Effective date** and who/which transfers are affected
   - **A scannable fee breakdown** (e.g., a compact before/after table or short bullet list) using `font-variant-numeric: tabular-nums` so currency figures and percentages align vertically
   - **A link to the permanent fee schedule** so users can revisit, print, or share the details after closing the modal
2. **Keep navigation strictly user-paced.** Prefer a single, well-structured modal over slides. If the update genuinely requires multiple steps, replace the auto-advance timer and shrinking progress bar with a static step indicator (e.g., `1 of 2`) and explicit **Back / Next** buttons.
3. **Require explicit acknowledgment.** Let the user dismiss the modal on their own clock with a clear primary action (e.g., **Got it** or **Acknowledge**), rather than auto-closing or auto-advancing.
4. **Limit motion to the dialog container, not the copy.** If your design system animates modals in, use a single restrained entrance on the modal surface itself (e.g., a brief `150–250 ms` fade or subtle slide) while keeping all text inside still. Under `prefers-reduced-motion: reduce`, render the modal immediately with no movement.
5. **Protect readability and access.** Maintain at least `4.5:1` contrast for body/table text, keep sentences and figures as intact semantic text (no per-word/per-character `<span>` splits), and ensure standard modal keyboard focus and screen-reader announcements.
