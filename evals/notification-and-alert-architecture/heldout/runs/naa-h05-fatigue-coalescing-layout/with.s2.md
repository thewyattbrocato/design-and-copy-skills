# MarrowDesk Notification & Alert Architecture Specification

*Assumes MarrowDesk supports in-app web/desktop, desktop push, and email channels for shared incidents, webhooks, and customer tickets. All numeric windows, timers, and thresholds below are **starting values** to tune against real MarrowDesk traffic; unknowns are marked in `[brackets]`.*

---

## 1. Deduplication (Repeated Faults)

Fixes the `webhook-down` error firing a fresh toast every 60 seconds.

- **Deduplication key:** `{fault_type}:{resource_id}` (e.g., `webhook_down:<endpoint_id>`). Optional scope qualifier if a resource has independent sub-faults (`{fault_type}:{resource_id}:{failure_mode}`).
- **One active record per key:** While the fault key is `active` or `acknowledged`, each retry **updates the existing record in place** — incrementing `occurrence_count` and updating `last_seen_at` — instead of creating a new alert, toast, push, or email.
  - Display format example: `Webhook delivery failing (billing-sync) · 12 failures since 14:02, last 1m ago`.
- **Surface rule:** Ongoing integration/system errors **never** enter the toast queue.
  - **Workspace-wide fault** (shared webhook pipeline down): route to the **single-slot global top banner** + pinned `Needs attention` entry in the drawer.
  - **Scoped fault** (single non-critical integration): route to a **persistent inline/section message** in that integration view + pinned `Needs attention` entry in the drawer.
- **Global banner single-slot & priority rule:** Render **at most one** global banner above the workspace at a time. Priority order:
  1. Data safety or outage (edits cannot save, service unavailable)
  2. Account or billing interruption (failed renewal, impending suspension)
  3. Degraded capability or scheduled maintenance (e.g., webhook delivery failing)
  - Lower-priority active faults queue behind the top banner inside a compact link (`1 other active workspace alert`). Promotions, surveys, and release notes **never** occupy this slot.
- **Lifecycle & re-arming:** An episode stays open until a **recovery event** occurs (`[N consecutive successful deliveries]`, starting value: 2–3 checks) or an authorized owner manually closes it. Once resolved, update the existing record to `Resolved` (no storm of "recovered" pings) and re-arm the key so a future outage starts a new episode.
- **Separate failure modes:** A different fault key (e.g., `webhook_down:sso-audit`) or a distinct failure class (`auth_rejected` vs. `timeout`) opens its own deduplicated record rather than merging invisibly into an unrelated outage.

---

## 2. Batching, Coalescing & Spike Caps (Busy Tickets & Bursts)

Fixes rapid replies sending one ping per message and 60+ daily popups/emails during spikes.

- **Same-object coalescing window:**
  - Group key: `{event_category}:{ticket_id}` (e.g., `ticket_reply:4821`).
  - Hold low-to-medium collaborative events (replies, internal notes, tag/status changes) in a **grouping window** before dispatching off-app pings (starting value: **2–5 minutes**, trailing/sliding) with a **max-wait cap** (starting value: **5–10 minutes** from the first queued event) so continuously active threads still flush on schedule.
  - Collapse multiple events into **one** summary notification and **one** drawer row:
    - Example: `4 new replies on Ticket #4821 · 2 customer, 2 teammate` (linking to the first unread reply anchor).
  - *Exception:* Direct `@mentions` requiring immediate judgment or urgent reassignments bypass the watched-ticket grouping delay (or use a shorter window, starting value: **30–60 seconds** to catch multi-message bursts from the same author) and still coalesce per ticket if multiple arrive.
- **Bulk job & action batching:**
  - Multi-ticket jobs (bulk reassign, tag, export, import) emit **one** progress indicator and **one** completion summary (`24 tickets exported — Download`), never one alert per ticket or file.
  - Rapid UI confirmations (e.g., archiving 3 tickets in 2 seconds) collapse inside a **single toast slot** (`3 tickets archived · Undo`), never stacking vertically.
- **Volume ceiling (spike circuit breaker):**
  - Track off-app pings sent per engineer per category. If a single category exceeds a burst ceiling (starting value: **3–5 desktop pushes or immediate emails in 10 minutes**), automatically fold subsequent non-critical items into a **single summary notification** (`12 more ticket updates in MarrowDesk — open drawer`) until the window cools below the ceiling.
  - Critical security alerts and active severity-escalated outages are exempt from the non-critical ceiling (still deduplicated and cooled down per Sections 1 & 4).
- **Real-time vs. digest separation:**
  - **Real-time off-app (push / immediate email):** Reserved for events where waiting changes the outcome — direct `@mention` / assignment, critical outage or severity escalation, impending `[SLA threshold]` warning, security/billing notices, or user-requested long export completion.
  - **Scheduled digest email (hourly / daily / weekly, chosen in preferences):** Absorbs ambient activity on followed/watched tickets, non-urgent status changes, and routine completed jobs.
  - **Routine success stays silent:** Copying a link, applying a filter, or saving a ticket updates state inline only (no toast, push, email, or drawer row).

---

## 3. Suppression, Presence & Cooldown Rules

Fixes desktop push pings firing for the ticket already open in front of the engineer, and repeated alerts during ongoing incidents.

### Active-context suppression
Track live session presence per engineer: `{user_id, open_object_id, tab_visible, window_focused, last_interaction_at}`.

- **Exact match rule:** When `open_object_id === event.ticket_id` **AND** `tab_visible === true` **AND** `window_focused === true` **AND** engineer is active (idle timeout starting value: **2–5 minutes** since last input):
  - **Suppress** desktop push notifications.
  - **Suppress** immediate emails.
  - **Suppress** floating toasts for updates on that ticket that are already rendering live in view.
- **In-view replacement cue:** Render new replies live in the thread. If the engineer is scrolled up away from the newest reply, display a quiet in-view pill (`3 new replies below`) instead of an external ping or toast.
- **Multi-tab / multi-device rule:** If the exact ticket is open, visible, and focused in *any* active session for that engineer, treat the update as seen in-app and suppress push/email across their other devices.
- **Email grace delay:** For non-critical events where immediate email is enabled, hold dispatch for a short grace window (starting value: **1–3 minutes**) when the engineer has an active session anywhere in MarrowDesk; cancel the email if the item is viewed or marked read inside that window.
- **Suppression boundaries (never suppress):**
  - Workspace-wide critical outage banners and new distinct critical incidents still appear in their persistent surface (global banner / `Needs attention`), even while viewing a ticket.
  - Mandatory security and billing notices always send to the account email.

### Cooldown & deliberate escalation
After notifying an engineer about an ongoing warning/fault, enforce a cooldown instead of re-pinging on every poll or retry.

- **Re-notify *only* when one of these occurs:**
  1. **Severity increases** (e.g., degraded delivery → full endpoint failure or multi-endpoint outage).
  2. **A distinct failure mode starts** (new `{fault_type}:{resource_id}` key).
  3. **Unacknowledged escalation threshold is crossed** (starting value: **15–30 minutes** for urgent operational faults, aligned to `[on-call escalation policy]`, or one reminder before `[SLA threshold / deadline]`).
- **Acknowledgment stops nagging:** Once any engineer sets a fault to `Acknowledged`, pause escalation reminders for the configured acknowledgment window (`[ack timeout / on-call escalation policy]`) while keeping the item visible in `Needs attention` and the banner until `Resolved`.

### Quiet hours & thread-level mute
- **Per-ticket mute:** Engineers can mute an individual noisy ticket directly from the ticket header or drawer row without changing global settings. Ambient replies stay suppressed; direct `@mentions` still appear in-app (marked clearly) unless the engineer explicitly leaves/unassigns the ticket.
- **Quiet hours:** Provide a user-level schedule (enabled toggle, start/end time, days, **explicitly displayed timezone** with manual override). During quiet hours, non-critical push/emails queue in the drawer or roll into the next morning's digest; state plainly what breaks through (strictly critical safety, security, or `[on-call critical outage policy]`).
- **Preference defaults (quiet by default):** Organize settings by human activity category × delivery channel (`In-app`, `Desktop push`, `Immediate email`, `Digest`) rather than one blunt switch or raw backend event names:
  - *Direct `@mentions` & assignments:* In-app on; push/email on (respecting quiet hours & active-context suppression).
  - *Followed/shared ticket activity:* In-app on (grouped); push off; email digest (or off).
  - *System/webhook health:* In-app (`Needs attention`) on; push/email gated by `[on-call role]` and dedup/cooldown rules.
  - *Background jobs:* In-app on; email on failure or large user-requested export only; push off.
  - *Product updates & tips:* Off by default, isolated from operational controls.
  - *Mandatory security & billing:* Shown in a **separate plain notice block** (no fake disabled toggles).

---

## 4. Event-to-Surface & Channel Routing Matrix

| Event | UI Surface | Desktop Push | Email | Dedup / Batch Rule | Live-Region Role |
|---|---|---|---|---|---|
| `webhook_down` (shared / workspace) | Global top banner (1 slot) + `Needs attention` drawer | Only `[on-call role]` / severity escalation | Immediate once on open + escalation; digest/none on retries | Dedup by `webhook_down:<endpoint_id>`; update count & `last_seen_at` | `role="alert"` on initial open or severity jump; silent on repeat counts |
| Ticket reply — ticket **currently open & focused** | Live thread update (+ in-view pill if scrolled up) | Suppressed | Suppressed | Coalesce in-view pill count | None / optional quiet inline status (do not interrupt typing) |
| Ticket reply — watched/other ticket | Drawer (`Activity`) | Off by default (if on: volume-capped) | Digest by default (or 1–3 min grace if immediate) | Coalesce per `ticket_reply:<ticket_id>` (2–5 min window, 5–10 min cap) | None (drawer badge updates silently) |
| Direct `@mention` or assignment | Drawer (`Activity`) + passive badge | Yes (active-context & quiet-hours aware) | Immediate after 1–3 min grace if unread | Coalesce bursts on same ticket (30–60 s starting value) | `role="status"` if shown in-app |
| Ticket save failure / API error | Persistent inline message on ticket | No | No | Dedup per failing action; stays until fixed/retried | `role="alert"` |
| Archive / close ticket (leaves current filter) | Single-slot actionable toast (`Undo`) | No | No | Collapse rapid actions (`N tickets archived · Undo`) | `role="status"` |
| Bulk export / bulk reassign | Single progress bar → 1 completion summary + drawer entry | No | Optional link on large user-requested export | 1 job = 1 status + 1 completion item | `role="status"` on completion |
| Routine inline action (copy link, filter, save) | Inline state change only | No | No | None | Optional `role="status"` |

*Desktop/OS interruption tier mapping (if native notifications are used):* `Passive/Silent` for summaries & non-urgent updates; `Active/Default` for mentions & assignments (obeys OS Do Not Disturb); `Time-Sensitive/High` strictly for imminent critical outages or security challenges — never routine ticket replies.

---

## 5. Notification-Drawer Design Rules

The drawer is a **triage surface**, not a raw event log.

- **Structure & views:**
  - Provide **`Unread`** and **`All`** tabs/filters.
  - **Pin `Needs attention` above `Activity`** (even inside `Unread` and `All`):
    - `Needs attention`: active unresolved faults (`webhook_down`), failed deliveries, SLA breach warnings, pending approvals.
    - `Activity`: collapsed ticket replies, `@mentions`, assignments, completed bulk jobs.
- **Row anatomy (grouped & scannable):**
  - **Source / actor** (system/endpoint or teammate/customer name)
  - **Object & title** (`Ticket #4821 · SSO login error` or `Webhook: billing-sync`)
  - **Collapsed summary & count** (`4 new replies`, `12 failures · Active`)
  - **Timestamp:** Relative time (`2m ago`), with exact absolute timestamp on hover/focus
  - **Non-color unread & severity cues:** Unread dot **plus** bolder title weight / `Unread` text label (never color alone); faults pair color with an explicit icon and status label (`Error`, `Degraded`, `Acknowledged`, `Resolved`)
  - **Direct deep-link:** Click opens the exact ticket anchored at the first unread reply, or the failing webhook log
- **"Mark all read" never hides unresolved problems:**
  - Clicking `Mark all read` clears unread styling and unread count on **`Activity` items only**.
  - It **never** dismisses, acknowledges, hides, or resolves items in `Needs attention` or active global banners.
  - State this explicitly beside the action or section header (e.g., `Clears activity only; active alerts stay until resolved`).
- **Per-row controls (quiet menu / hover & keyboard-focus actions):**
  - `Activity` rows: `Mark read / unread`, `Mute this ticket`.
  - `Needs attention` rows: `Acknowledge` (stops escalation nudges, keeps item visible), `Open log / incident`, `Resolve` (only when authorized/valid).
- **Calm badges:**
  - Show a quiet dot for passive activity or a **capped numeric count (`99+`)** strictly for actionable unread items (`Needs attention` count can show distinctly alongside/above activity so faults aren't masked by `99+`).
  - Clear counts immediately when the referenced ticket/alert is opened, marked read, or deleted — no ghost counts.
- **Honest empty state:** When `Unread` has zero items (and `Needs attention` is empty), show a calm message (`You're caught up`) with direct links to `All` and notification preferences — no promotional tips or filler cards.

---

## 6. Toast Timing, Focus Safety & Accessibility Guardrails

- **Single toast slot:** Never stack toasts vertically over navigation, sidebars, or ticket reply composers. New confirmations replace or coalesce into the single slot.
- **Persistence & WCAG 2.2.1:**
  - **Errors / failed saves:** Never auto-dismiss. Render persistently inline or in the banner/`Needs attention`.
  - **Actionable toasts (`Undo`, `Retry`, `View`):** Prefer **no auto-dismiss** until acted on, superseded, dismissed (`Esc` or close button), or navigated away. If auto-dismiss is enforced, use a starting duration of **8–10 seconds**, pause the timer on **pointer hover, keyboard focus, and hidden tab**, and pair with a durable recovery path (`Archive` / `History`).
  - **Passive confirmations** (only when inline state isn't sufficient): starting duration **~5 seconds**, pause on hover/focus, with a close control.
- **Pre-mounted ARIA live regions:**
  - Mount two **empty** containers once on initial app-shell load (never conditionally mount them when an event fires):
    - Polite: `role="status"` (`aria-live="polite"`, `aria-atomic="true"`) — routine confirmations, counts, completion summaries.
    - Assertive: `role="alert"` (`aria-live="assertive"`, `aria-atomic="true"`) — urgent errors, initial outage opening, failed saves.
  - Inject concise full sentences and clear/reset cleanly between repeated messages. Avoid double-announcing visual toasts plus their close buttons.
- **Focus & keyboard safety:**
  - **Never call `.focus()`** on toasts, snackbars, or non-blocking banners. Only blocking modals (`role="alertdialog"`, `aria-modal="true"`) move and trap focus, returning focus on close.
  - Provide keyboard access to toast actions without stealing focus: `Cmd/Ctrl+Z` (outside text inputs) for Undo, a documented shortcut to focus the toast region (or an inline Undo placeholder right where the item left), and `Esc` to dismiss.
  - Opening the notification drawer moves focus inside the drawer; closing via `Esc` or toggle restores focus to the drawer trigger button.

---

- Instrument raw events vs. post-dedup/post-suppression counts during rollout so you can tune the starting windows (2–5 min reply grouping, 3–5/10 min spike ceiling, 15–30 min escalation) against real MarrowDesk spike traffic.
- Define `[on-call role]`, `[SLA threshold]`, `[on-call escalation policy]`, and `[N consecutive healthy deliveries]` with engineering/support leads before finalizing implementation; use `ux-microcopy` separately for exact final alert and drawer copy.
