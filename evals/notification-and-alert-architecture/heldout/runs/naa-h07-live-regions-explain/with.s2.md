Both asks come down to how screen readers listen at runtime:

**Why not `role="alert"` everywhere:** it implies `aria-live="assertive"`, which cuts off whatever the screen reader is saying. Putting it on routine toasts or banners turns normal navigation into constant interruption. Reserve `role="alert"` for urgent errors, failed saves, connection loss, or time-critical warnings. Use `role="status"` (`aria-live="polite"`) for confirmations, count updates, and reversible actions so they wait their turn.

**Why pre-mount an empty container:** think of it like registering a listener before publishing. Screen readers register live regions when the element enters the DOM and announce *subsequent* text mutations inside it. If React mounts `<div role="alert">Saved</div>` only when the event fires, announcements are frequently dropped across browser and screen-reader pairs.

**What to do instead:** render two empty containers once in the app shell (`role="status"` and `role="alert"`, with `aria-atomic="true"` so the full sentence reads, not a diff). On each event, update the matching container's text, clearing it between updates so repeated identical messages still fire. Keep visual toasts decoupled so close buttons aren't double-announced, and never call `.focus()` on a toast or banner (only blocking `role="alertdialog"` modals move and trap focus).
