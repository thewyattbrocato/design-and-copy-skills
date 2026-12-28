**Verdict: This spec is already strong—leave the core design alone.** It gets the fundamentals right: routine saves stay quiet inline, failed saves persist without losing edits and offer `Retry`, invoice archiving uses a single non-blocking `Undo` snackbar with hover/focus pause and durable recovery in the Archived filter, billing failures occupy one promo-free global banner slot, and preferences group by human activity with quiet defaults and a separate non-toggleable mandatory notice.

Below are the **three targeted refinements** worth adding before handoff (ranked by user harm), followed by the polished spec. Skip bell-icon inboxes, push channels, quiet hours, and mobile OS priority tiers—they aren't needed for a small In-app + Email web app.

### Refinements to add

1. **Live regions, focus safety, and keyboard Undo (highest priority — accessibility)**
   - *Gap:* The spec says "announce only if a save fails" and "non-blocking snackbar" without telling engineering how to wire assistive tech or keyboard reachability. Conditionally mounting `role="alert"`, calling `.focus()` on a banner/snackbar, or leaving `Undo` unreachable at the end of the DOM all break keyboard and screen-reader workflows.
   - *Fix:* Pre-mount two empty live-region containers in the app shell on initial load (`role="status"` with `aria-live="polite"` and `role="alert"` with `aria-live="assertive"`, both `aria-atomic="true"`) and update their text rather than mounting them on demand. Route failed saves to `alert` and archive confirmations to `status`; keep `"Saved"` visual-only. Never call `.focus()` on the error banner, snackbar, or global banner, and don't double-announce the snackbar's text and button. Give `Undo` a keyboard path (`Cmd/Ctrl+Z` outside active text inputs, plus `Esc` to dismiss). Pair severity colors with an icon and explicit text on error and billing banners.

2. **Deduplication, timer, and banner-collision rules (data safety and fatigue)**
   - *Gap:* Repeated failed retries, rapid archive bursts, snackbar auto-dismiss timing, and overlapping global conditions aren't defined.
   - *Fix:* Deduplicate repeated save failures on the same invoice by updating the existing inline banner (attempt count + latest timestamp) rather than stacking or re-firing assertive announcements, and clear it on the next successful save. For the archive snackbar, pick one timing rule: keep it visible until acted on, dismissed, superseded, or navigated away (safest), or use a generous auto-dismiss (**starting value: 8–10 s**) that pauses on hover, keyboard focus, *and* hidden tab. Define a single-slot priority order for global banners in case two conditions overlap (1. outage/data safety, 2. billing failure, 3. degraded capability/maintenance); lower-priority notices wait behind the active one instead of stacking.

3. **Concrete starting defaults for preferences (handoff clarity)**
   - *Gap:* "Quiet defaults" leaves engineering guessing which cells start on or off, and the note doesn't name the mandatory delivery target or suppress repeat bursts.
   - *Fix:* Write out starting cell states (labeled as starting defaults to confirm), keep `Weekly summary` as one scheduled digest rather than per-event emails, coalesce repeated alerts for the same invoice, suppress redundant in-app floating pings for an invoice already open in view, and state in the mandatory note that security and billing alerts go to the account email (still no fake disabled toggles).

---

### Polished spec (ready for engineering)

- **Shared live-region & focus behavior**
  - Pre-mount two empty, visually hidden containers once in the app shell on initial load: a polite container (`role="status"`, `aria-live="polite"`, `aria-atomic="true"`) and an assertive container (`role="alert"`, `aria-live="assertive"`, `aria-atomic="true"`). Update text content on events (clearing/replacing cleanly so repeated identical messages still fire); never conditionally mount live-region elements per event.
  - Never call `.focus()` on inline banners, snackbars, or global banners. Do not nest a second live region inside the visual snackbar (avoids double-announcement).
  - Never convey severity with color alone: pair error and billing banner colors with an icon and clear status wording (e.g., `Save failed`, `Payment failed`).

- **Line-item edits (routine save)**
  - Save quietly in the background and update a passive inline `"Saved"` indicator next to the invoice title.
  - Keep `"Saved"` outside live regions so routine saves stay silent; announce only when a save fails.

- **Failed save**
  - Show a persistent inline error banner at the top of the invoice editor explaining what failed, keeping all unsaved edits intact, with a `Retry` button. Never auto-dismiss; clear automatically once a retry or subsequent save succeeds.
  - Announce through the pre-mounted `role="alert"` container without moving focus.
  - Deduplicate repeated failures for the same invoice: update the existing banner with the retry/failure count and latest timestamp instead of stacking banners or firing repeat assertive announcements on every retry.

- **Archive invoice**
  - Show one non-blocking bottom snackbar (e.g., `"Invoice #1042 archived"` with an `Undo` button). Announce via the pre-mounted `role="status"` container (never `role="alert"` and never stealing focus).
  - Timing: either persist until acted on, dismissed, superseded, or navigated away (recommended), or auto-dismiss with a generous timeout (**starting value: 8–10 s**) that pauses while hovered, keyboard-focused, or when the browser tab is hidden.
  - Keyboard path: support `Cmd/Ctrl+Z` when no text input is actively handling undo, and `Esc` to dismiss the snackbar.
  - Single-slot replacement: replace rather than stack if another invoice is archived (all archived invoices remain recoverable from the Archived filter for one month).

- **Billing failure (global banner)**
  - Show one persistent top global banner across pages until the payment method is updated. Render as a non-focus-stealing region above main content; do not re-announce assertively on each route change.
  - Enforce one global banner slot at a time using priority order: (1) outage or edits unable to save, (2) billing failure, (3) degraded capability or scheduled maintenance. Wait or link behind the active banner rather than stacking.
  - Marketing promos, feature announcements, and upsells never occupy this slot.

- **Notification preferences**
  - Two activity groups crossed with `In-app` and `Email`, using quiet **starting defaults** (confirm before ship):
    - **Payment & overdue alerts** — In-app: `On`, Email: `Off` (or `On` for overdue only). Coalesce rapid updates for the same invoice into one notification, and suppress floating in-app pings for the invoice currently open and focused.
    - **Weekly summary** — In-app: `Off`, Email: `Off` (opt-in single scheduled digest; never per-event).
  - Below the grid, show a separate plain non-toggleable note (no disabled/greyed-out switches) stating that security and billing notices are always sent to the account email.
  - Leave out quiet-hours controls and push/SMS tiers until off-app push or SMS channels are added.

---

- Confirm the `Payment & overdue alerts` Email starting default (`Off` vs. immediate email for overdue invoices only) and which existing UI surface the `In-app` toggle targets before engineering starts—don't add a bell-icon inbox just to satisfy the checkbox.
- Confirm whether you want the archive snackbar to persist until acted on/superseded or use the `8–10 s` starting auto-dismiss timer.
