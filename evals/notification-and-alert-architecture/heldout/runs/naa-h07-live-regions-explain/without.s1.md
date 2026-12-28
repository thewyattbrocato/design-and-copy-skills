Two screen-reader behaviors drive both requests:

**1. Why not `role="alert"` on every toast and banner?**
`role="alert"` sets `aria-live="assertive"`, which immediately interrupts whatever the screen reader is reading—like cutting off a user mid-sentence with a high-priority interrupt.
- Use **`role="alert"`** only for urgent, time-sensitive errors (e.g., failed payment, session expiring).
- Use **`role="status"`** (`aria-live="polite"`) for routine confirmations (e.g., "Saved", "Copied") so the screen reader waits for a pause.
- Leave static, non-urgent banners as plain text or regions—`role="alert"` can hijack page-load reading and adds noise.

**2. Why mount an empty live-region container on initial load?**
Screen readers watch live regions for *DOM mutations*, like a subscriber attaching to a queue before messages arrive. When React conditionally mounts `<div role="status">Saved</div>` with text already inside, many browser/screen-reader combos register the node *after* the text exists, see no mutation, and stay silent.

Mount two empty, visually hidden containers once on load—one `role="status"`, one `role="alert"`—and only update their text (clearing it on dismiss so repeated messages re-announce). That triggers announcements reliably, keeps close-button chrome out of speech output, and avoids double announcements as long as the visible toast omits live-region roles.
