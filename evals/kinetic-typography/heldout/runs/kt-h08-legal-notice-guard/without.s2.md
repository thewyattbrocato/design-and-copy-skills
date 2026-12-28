Drop the auto-advance, bouncing highlights, and shrinking progress bar completely. A fee change is a financial disclosure, not a promotional story—adding timers and kinetic text creates artificial urgency, breaks scannability, undermines trust, and fails accessibility standards (WCAG 2.2.1 Timing Adjustable, 2.2.2 Pause/Stop/Hide, and `prefers-reduced-motion`).

Here is how to handle the text presentation instead:

### 1. Make it static and self-paced
- **No timers or auto-advance.** Let users read, re-read, and calculate the impact at their own pace.
- **No word-by-word or bouncing animation.** People read financial notices by scanning headings and numbers, not by following karaoke-style motion. If the modal itself animates in, use a simple fade (150–200 ms) and disable it under `prefers-reduced-motion`.
- **Single scrollable view over multi-slide carousels.** Users shouldn't have to click through slides to piece together a fee schedule.

### 2. Front-load the bottom line in plain language
- **Direct headline:** State what is changing and when (e.g., *"Transfer fees are changing on May 1, 2026"*—avoid euphemisms like *"Updates to our pricing"*).
- **1–2 sentence summary:** Explain who is affected, what stays free (if anything), and whether scheduled/in-flight transfers use the old or new rate.

### 3. Show the schedule as a comparison table
Present the numbers side-by-side so users can jump straight to the transfer type they use:

| Transfer type | Current fee | New fee (May 1) |
| :--- | ---: | ---: |
| Standard ACH (1–3 days) | Free | Free |
| Instant transfer | 1.0% (min $0.50) | 1.5% (min $0.50, max $15) |
| Domestic wire | $15.00 | $20.00 |

- Use **tabular numerals** (`font-variant-numeric: tabular-nums`) and right-align numeric columns so figures align vertically.
- Use **quiet emphasis** (bold weight on changed cells, generous row spacing) rather than color flashing or motion.
- Keep surrounding prose to ~50–70 characters per line with ≥ 4.5:1 contrast and semantic HTML (`<table>`, `<th scope="col">`, proper heading hierarchy) for screen readers.

### 4. Include clear next steps and a permanent reference
- Give users an explicit, neutral dismissal (*"Got it"*) alongside a link to the **full fee schedule** and **support/FAQ**.
- If the fee change affects recurring or scheduled transfers, state how to review or cancel them before the effective date.

### 5. Rethink the modal-only delivery
Users reflexively dismiss interruptive modals—especially when they opened the app to send money.
- **Advance notice:** Prefer a dismissible in-app banner (opening a dedicated details sheet/page) paired with an email or in-app inbox message so users have a permanent record. Reserve a blocking modal only if legal/compliance requires explicit acknowledgment.
- **Point-of-action reminder:** Display the exact applicable fee inline on the transfer review screen before the user confirms, which is when the number actually matters.
