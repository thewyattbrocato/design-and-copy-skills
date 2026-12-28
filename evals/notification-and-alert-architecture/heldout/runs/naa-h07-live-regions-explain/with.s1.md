Two separate accessibility issues:

1. **Why not `role="alert"` everywhere:** `role="alert"` implies `aria-live="assertive"`, which interrupts whatever the screen reader is currently saying. On routine confirmations ("Saved") or informational banners, it cuts off what the user is reading. Reserve it for urgent failures, connection loss, or time-critical warnings. Use `role="status"` (`aria-live="polite"`) for confirmations, background updates, and non-urgent banners so announcements wait their turn.

2. **Why pre-mount an empty container:** Like registering a subscriber before emitting events, screen readers register live regions on mount and announce *subsequent* text mutations inside them. If React conditionally mounts the node only when an event fires, browser and screen-reader combos frequently drop the announcement.

**Pattern to use:**
Render two empty, never-unmounted containers in the app shell (both with `aria-atomic="true"` so full messages are read):
- `<div role="status" aria-atomic="true" />`
- `<div role="alert" aria-atomic="true" />`

Inject text into the matching container on each event, clearing or replacing it so identical repeats still fire. Keep live roles off the visual toast/buttons to avoid double-announcing, and never call `.focus()` on toasts or banners — only blocking `role="alertdialog"` modals move focus.
