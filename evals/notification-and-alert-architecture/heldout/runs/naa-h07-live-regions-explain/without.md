Two reasons behind QA's feedback:

**1. Don't put `role="alert"` on every toast and banner**
`role="alert"` implies `aria-live="assertive"`, which cuts off whatever the screen reader is reading, even mid-sentence on a form field. Think of it as an interrupt, not a queued event.
- **`role="alert"` (assertive):** Urgent errors only (failed payment, session expiring).
- **`role="status"` (polite):** Routine updates ("Saved", "Copied"). Waits for a pause before speaking.
- **Static banners:** If it's already on the page at load, skip live regions; users reach it in normal reading order.

**2. Mount the live region up front**
Screen readers generally register a live region before listening for changes inside it, like subscribing to a topic before publishing. When React conditionally mounts `<div role="status">Saved</div>` with text already inside, many browser/screen-reader combos drop the announcement. `role="alert"` works more often on mount, but is still inconsistent.

**Fix:** Render persistent, empty `role="status"` and `role="alert"` containers once on load, then update their text when notifications fire (clearing old text before repeating the same message).
