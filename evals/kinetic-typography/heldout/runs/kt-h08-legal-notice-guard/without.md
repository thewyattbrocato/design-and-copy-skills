An auto-advancing, animated modal is the wrong format for a fee schedule. Financial changes require **calm, self-paced scannability**—anything that rushes reading or bounces text around hurts comprehension, fails accessibility standards (WCAG 2.2.1 / 2.2.2 for timing and moving content), and looks like a dark pattern trying to rush users past a price change.

Here is how to handle the text presentation instead.

---

### 1. Make it static and self-paced
- **Remove the 3-second timer, shrinking progress bar, and word-by-word highlights entirely.** Let users read at their own speed, compare numbers, copy text, or take a screenshot.
- **Fit the core change in one scrollable view** rather than a multi-slide carousel. If there are many tiers, summarize the most common ones in the modal and link to the full schedule.

### 2. Lead with the bottom line and effective date
- **Title:** State what is changing plainly (*"Transfer fees are changing on May 1, 2026"*), not vague marketing copy (*"Updates to your transfer experience"*).
- **Summary (1–2 sentences):** Call out the headline impact right below the title—including what is *not* changing (e.g., *"Standard bank transfers remain free. Instant transfer fees are increasing from 1% to 1.5%."*).

### 3. Present the schedule as a scannable comparison table
Don't bury fees in prose paragraphs. Use a compact **Current vs. New** table:
- **Columns:** Transfer type | Current fee | New fee (from [Date])
- **Number formatting:** Right-align numeric columns and apply `font-variant-numeric: tabular-nums` so decimals, percentages, and currency symbols line up vertically.
- **Explicit rules:** Put minimums, caps, and thresholds directly in the cell (e.g., `1.5% ($0.50 min, $15 max)`), not hidden in footnotes.
- **Subtle static emphasis:** Use bold text or a quiet badge (e.g., `Changed` / `No change`) rather than color alone or animation.

### 4. Keep typography and layout calm and readable
- **Comfortable body size & measure:** 15–16px body text, ~1.45–1.5 line height, and a readable line width (~50–65 characters) inside the modal.
- **No low-contrast fine print:** Effective dates, exceptions, and caps should meet standard contrast (at least 4.5:1) and remain legible.
- **No text motion:** If the modal itself enters with a transition, keep it a brief fade (150–200ms) and disable it for `prefers-reduced-motion: reduce`.

### 5. Give users an exit and a permanent reference
- **Clear actions:** One straightforward primary button (*"Got it"*) and a secondary link (*"View full fee schedule"*) that opens the permanent documentation.
- **Don't rely on a one-time modal alone:** Pair the modal with a persistent, dismissible in-app banner ahead of the effective date (and an email/message-center copy) so users can look up the fees again when they're actually about to make a transfer.
- **Accessibility basics:** Use semantic HTML (`<table>`, `<th scope="col">`), trap focus properly inside the modal, and support `Esc` to close.

---

### Example Replacement Modal

> **Transfer fees are changing on May 1, 2026**
>
> Standard bank transfers remain free. Instant and international transfer fees are updating as shown below.
>
> | Transfer type | Current fee | New fee (May 1) |
> | :--- | ---: | ---: |
> | Standard ACH (1–3 days) | $0.00 | $0.00 |
> | Instant transfer | 1.0% (max $10) | **1.5% (max $15)** |
> | International wire | $15.00 | **$20.00** |
>
> Transfers initiated before May 1, 2026 at 11:59 PM CT will use the current fee schedule.
>
> `[ Got it ]`   `View full fee schedule →`
