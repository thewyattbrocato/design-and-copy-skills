# MarrowDesk Alert & Notification Architecture Specification

> *Assumptions:* MarrowDesk runs as a web/desktop support workspace with three delivery channels: **in-app UI** (inline states, banner, toast slot, notification drawer), **desktop push**, and **email**. All durations, windows, and caps below are **starting values** to validate against real spike traffic, not fixed limits. Org-specific policies are marked `[TBD]`.

---

## 1. Surface & Channel Re-Routing

Fix the root cause before tuning batching: ongoing errors and routine actions should never hit the toast slot or push channel.

| Event | Surface | Channels | Auto-dismiss? |
|---|---|---|---|
| Routine action in view (copy ticket ID, apply filter, draft auto-saved) | Passive inline state near control | In-app only | N/A (updates in place) |
| Failed reply send or failed local save | Persistent inline message inside the ticket composer (keeps draft intact + `Retry`) | In-app only | **Never** |
| Workspace-wide webhook / integration down *(currently a toast every 60 s)* | **Single-slot global top banner** + pinned **`Needs attention`** drawer row + inline error on integration settings | In-app; desktop push / email only on initial active transition or escalation (§4) | **Never** (clears on recovery or explicit acknowledge/snooze) |
| Ticket leaves current queue view (Resolve / Archive / Reassign) | Single-slot actionable snackbar (`Undo`) | In-app only | Persist until acted on, replaced, or `Esc` — or starting value **8–10 s** with hover/focus/hidden-tab pause + durable recovery view (e.g., Resolved/Archive) |
| Busy ticket replies, `@mentions`, assignments | Grouped **`Activity`** drawer row (+ subtle in-view pill if open and scrolled up) | Coalesced desktop push / email per presence (§4) & preferences (§6) | Drawer persists until read |
| Bulk action (bulk assign, multi-ticket export, merge) | Single progress indicator → single completion summary (`View` / `Download`) | In-app; email only for long-running failures or requested export links | Summary persists until dismissed or replaced |
| Billing grace period, service outage, scheduled maintenance | **Single-slot global top banner** | In-app; immediate email for billing/security | **Never** until resolved |
| Irreversible action (purge customer data, revoke live webhook secret) | Blocking `role="alertdialog"` modal | In-app only | Until explicit user choice |

**Global banner single-slot & priority rule**
- Show **at most one** global banner above the workspace at a time. Priority order:
  1. Data safety or active outage (saves failing, service unavailable).
  2. Account or billing interruption (failed payment, impending suspension).
  3. Degraded capability or upcoming maintenance (webhook delivery failing, read-only window).
- Lower-priority active notices collapse into a single compact link on the banner (e.g., `"2 other workspace notices"`) opening the drawer's **`Needs attention`** section.
- **No promotional content** (feature launches, tips, upsells) may ever occupy the global banner slot.

**Toast slot rule**
- Render **one** toast/snackbar slot at a time—never a vertical stack that obscures ticket queues, sidebars, or reply composers.
- Rapid successive triggers either coalesce into one bar (`"3 tickets archived · Undo"`) or replace the prior confirmation while keeping every affected ticket recoverable in its destination view.
- Routine automated successes (scheduled syncs, overnight exports) record a quiet timestamp in logs/status and alert immediately only on failure.

---

## 2. Deduplication Rules

Key ongoing system and integration alerts so retries update **one** record instead of spawning new alerts.

### Deduplication key
```text
<fault_type>:<resource_scope>:<resource_id>
```
Examples:
- `webhook-down:integration:wh_billing_prod`
- `email-ingest-delay:mailbox:support_main`
- `api-rate-limit:connector:zendesk_sync`

- **Same key + fault still active:** Update the existing global banner / `Needs attention` row in place. Do **not** fire a new toast, push, or email.
- **Distinct resource or new failure mode** (e.g., `wh_billing_prod` fails with TLS error while `wh_orders` is timing out, or fault escalates from partial degradation to complete failure): Mint a distinct key or transition severity (see §4 escalation).

### Required in-place update fields
Each deduplicated alert stores and displays:
- **Status:** `Active`, `Acknowledged`, or `Resolved` (non-color badge: icon + text).
- **Occurrence count:** e.g., `14 attempts`.
- **First-seen** and **last-seen** timestamps (relative in UI; exact timestamp on hover/focus).
- **Latest error summary** (one scannable line) and **direct deep-link** to the failing webhook/log view.

Example rendered row:
> `Error · Webhook delivery failing (wh_billing_prod) · 14 attempts · First seen 14m ago, last 1m ago · View logs`

### Episode lifecycle & flap protection
- **`Active` → `Acknowledged`:** Stops repeat off-app nudges for that episode while keeping the persistent unresolved state visible in `Needs attention` (and banner if workspace-wide). It does **not** mark the fault resolved.
- **`Active` / `Acknowledged` → `Resolved`:** Clears the active banner/pin and records one quiet recovery entry (`role="status"` if user is watching, or passive timestamp).
- **Flap window (starting value: 10–15 min after recovery):** If the same key fails again inside the flap window, reopen the same episode (incrementing attempt count) rather than sending a fresh initial-alert burst. After the window passes, start a new episode.
- **State retention for resolved faults:** `[TBD]` (align with MarrowDesk audit/incident log policy).

---

## 3. Batching, Coalescing & Spike Protection

Group rapid collaborative and multi-item events before they reach off-app channels or create drawer rows.

### Same-object reply coalescing (busy tickets)
- **In-app drawer (immediate collapse):** Always fold all unread updates for the same ticket into **one** row (`"6 new replies on Ticket #4821 — Acme SSO loop"`). Update count, latest sender/preview, and timestamp in place; never append one row per reply.
- **Off-app delivery window (starting value: 2–5 min):** When the first unread reply arrives on a ticket, start a per-`(user_id, ticket_id)` timer. Collect any additional replies arriving before the timer expires and send **one** coalesced desktop push or email summarizing the count and latest reply.
- **Max-wait cap (starting value: 10 min):** For continuously active tickets, flush the current batch at the max-wait cap rather than resetting the timer indefinitely.
- **Read-before-send cancellation:** Immediately before dispatching the queued push or email, re-check whether the engineer opened/read the ticket during the window. If already read, cancel the dispatch.

### Bulk & multi-item jobs
- Emit **one** progress indicator while running and **one** completion summary when done (e.g., `"24 tickets exported · Download"` or `"Bulk reassign complete: 18 updated, 2 failed · Review"`). Never emit one toast/push/email per ticket or file.

### High-priority carve-outs
- Direct `@mentions`, ticket assignments, and `[TBD: critical incident tiers, e.g., Sev-1]` route separately from passive watched-ticket chatter. They still deduplicate/coalesce rapid bursts inside a short window (starting value: **2 min** for repeat `@mentions` on the same ticket) rather than sending separate pings per keystroke/edit.

### Category volume ceiling (spike circuit breaker)
- Per-engineer, per-category cap (**starting value: > 3–5 off-app pings within 10 minutes**).
- Once hit, hold subsequent non-critical items in that category for the remainder of the window and deliver **one** rollup ping: `"12 more ticket updates in MarrowDesk — open inbox"`.
- Critical incident escalations (`[TBD: exact severity definitions]`) bypass the non-critical ceiling, while still obeying deduplication (§2) and cooldowns (§4).

### Real-time vs. digest split
- **Real-time delivery** is earned only when waiting changes the outcome: direct `@mentions`/assignments needing fast action, active critical faults, failed payments/security events, and user-requested export completions.
- **Scheduled digest** (hourly / daily / weekly — user-selectable; `[TBD]` default cadence for MarrowDesk teams) absorbs ambient activity on watched tickets, routine status changes, and completed background runs.

---

## 4. Suppression, Cooldown & Escalation Rules

### Active-context suppression (presence awareness)
Track live presence per engineer session:
- `active_resource_id` (the currently open ticket/incident ID)
- `window_focused` (OS window focus) and `tab_visible` (Page Visibility API)
- `is_idle` (no input activity beyond `[TBD]` idle threshold; starting value: **2–5 min**)
- Multi-tab/window sync: `[TBD]` transport (e.g., WebSocket / BroadcastChannel + server presence heartbeat).

**Suppression rules:**
1. **Ticket open + window focused + tab visible + not idle** (in *any* open MarrowDesk window):
   - Suppress **desktop push**, **email** (and cancel any pending coalesced timer for that ticket), and **floating toasts** for incoming replies/updates on that ticket.
   - Mark incoming replies read automatically once rendered in the viewport.
   - If the engineer is **scrolled above the latest reply**, show one subtle, non-focus-stealing in-view pill (`"2 new replies below"`) that jumps to the newest reply on click.
2. **Ticket open in background tab, unfocused/minimized window, or engineer is idle:**
   - Treat the engineer as away from that ticket. Run the normal coalescing window (§3) before sending desktop push or email, still canceling if they return and read before flush.
3. **Different ticket open:**
   - Suppress nothing for critical faults or direct assignments; apply coalescing (§3) and user channel preferences (§6) for everything else.

### Cooldown & deliberate escalation (ongoing faults)
- After the initial off-app alert for an active fault key (e.g., `webhook-down:integration:wh_billing_prod`), apply a cooldown with **no** repeats on polling intervals.
- Re-notify off-app **only** when one of three conditions occurs:
  1. **Severity increases** (e.g., degraded → down).
  2. **A distinct new failure mode or resource** opens a new key.
  3. **Unacknowledged critical escalation threshold is crossed** (starting value: **15–30 minutes** for urgent operational faults, aligned to `[TBD: on-call escalation policy & rotation]`).
- If an engineer **acknowledges** the fault, suppress further repeat reminders while keeping the persistent visual state visible until resolved (re-alert only on severity increase or `[TBD]` approaching-deadline reminder).

### Quiet hours & shift schedules
- Provide first-class quiet-hours controls: enabled toggle, start/end times, day-of-week selector (supporting on-shift/off-shift schedules), and **explicitly displayed timezone** (auto-detected with manual override for travel).
- State plainly what happens during quiet hours: routine and medium alerts hold quietly in the in-app drawer or roll into the next shift/morning summary.
- State explicitly what breaks through: strictly critical incidents (`[TBD: which incident severities or on-call pages bypass quiet hours]`).

---

## 5. Notification-Drawer Design Rules

The bell-icon drawer is a triage workspace, not a raw event log.

### Layout & separation
- **Pinned `Needs attention` section (top):** Active unresolved system/integration faults (`webhook-down`), pending approvals, and failed exports requiring retry. Stays pinned above general activity even when filtered to `Unread`, so urgent problems are never buried by ticket replies.
- **`Activity` section (below):** Async ticket replies, `@mentions`, assignments, and completed background jobs, with two clear views: **`Unread`** (default) and **`All`**.

### Row anatomy (grouped & scannable)
Each row includes:
1. Trigger actor or system source (e.g., `Webhook monitor` or `3 customers / Priya`).
2. Object ID and concise title (`Ticket #4821 — Acme SSO loop`).
3. Collapsed summary/count (`"6 new replies"` or `"14 attempts"`).
4. Relative timestamp (exact date/time on hover and keyboard focus).
5. **Non-color unread indicator:** dot **plus** font-weight change (or explicit `"Unread"` text label for assistive tech).
6. **Non-color severity cue** on operational rows: icon + explicit label (`Error`, `Warning`, `Resolved`).
7. **Direct deep-link** to the exact ticket reply anchor or webhook failure log.

### "Mark all read" never hides unresolved problems
- `"Mark all read"` clears unread styling and unread badge count on **`Activity` items only**.
- It **never** clears, hides, acknowledges, or resolves active items in **`Needs attention`** or the global top banner. State this boundary inline near the control (e.g., `"Clears unread activity only — active alerts remain pinned"`).

### Per-row noise controls (stop fatigue at the source)
Keep row controls compact inside a hover/focus action menu:
- `Mark read` / `Mark unread`.
- `Mute this ticket` (starting options: `Until resolved`, `For 1 hour`, `Always` — undoable and surfaced cleanly on the ticket header so muted status stays visible).
- For `Needs attention` faults: `Acknowledge` (stops repeat reminders, keeps item pinned until resolved) and `View logs` / `Retry`.

### Calm badges & honest empty state
- **Badge:** Use a small dot for passive updates or a capped numeric count (`99+`) strictly for unread items that warrant checking (optionally distinguish unresolved `Needs attention` items with a separate severity icon/cue rather than folding everything into one inflated counter).
- **Clear on view:** Opening a ticket directly (not just clicking via the drawer) immediately marks its related unread drawer rows read and decrements the badge. Never leave ghost counts for deleted, merged, or already-visited tickets.
- **Empty state:** When `Unread` has zero items, show calm text (e.g., `"You're caught up"`) with links to **`All`** and **`Notification settings`**. Keep `Needs attention` visible if active faults remain. Never put tips or promotions in the empty state.

---

## 6. Preferences & Channel Defaults

Organize settings by **human activity**, not backend event names, with low-noise first-run defaults so engineers opt *up* into more volume.

| Activity category | In-app | Desktop push | Email |
|---|---|---|---|
| **Direct requests, assignments & `@mentions`** | On (grouped) | **On** (respects quiet hours & active-context suppression) | Immediate if unread/offline past grouping window *(or `[TBD]` team default)* |
| **Watched / busy ticket activity** | On (grouped by ticket) | **Off** | Daily digest *(starting default; selectable: Hourly / Daily / Weekly / Off)* |
| **Operational incidents & integration faults** *(e.g., webhook down)* | Pinned `Needs attention` + global banner | Escalation / critical only (cooldown-gated; **never** per retry) | State change + escalation only (**never** per retry) |
| **Background jobs & exports** | On (single completion summary) | **Off** | Failures and requested long-running exports only |
| **Product updates & tips** *(separate from ops)* | **Off** | **Off** | **Off** (explicit opt-in) |

**Additional preference rules**
- **Mandatory security & billing notices** (password resets, unusual sign-in alerts, failed billing charges, legal terms changes): place in a **separate plain disclosure block** (e.g., `"Account security and billing alerts are always sent to your account email."`). Never render greyed-out fake toggles in the preference matrix, and never put promos or surveys in this block.
- **Per-ticket muting:** Surface muted tickets in a compact list under preferences (or link directly from each ticket) so engineers can audit/unmute overrides.
- **OS interruption levels** (for desktop/mobile push parity):
  - *Passive / Silent:* background completions, non-urgent rollups (no sound/wake).
  - *Active / Default:* `@mentions`, assignments, coalesced ticket pings (obeys OS Focus / Do Not Disturb).
  - *Time-Sensitive / High:* critical unacknowledged operational faults / login challenges (`[TBD]` exact tier mapping).
  - *Critical / Alarm:* do **not** use for support tickets; reserve solely for genuine safety/physical-security emergencies with platform entitlement.

---

## 7. Accessibility, Timing & Focus Safety

- **Pre-mounted ARIA live regions:** Render **two empty containers once on initial app shell load** (never conditionally mount them when an event fires, which drops announcements in assistive tech):
  - Polite container: `role="status"` (`aria-live="polite"`, `aria-atomic="true"`) for routine confirmations, drawer count rollups, and filter counts. Throttle burst updates so speech isn't flooded.
  - Assertive container: `role="alert"` (`aria-live="assertive"`, `aria-atomic="true"`) **strictly** for urgent failures, failed reply sends, and newly active critical outages. Clear/reset text cleanly between identical repeated announcements.
- **Focus safety:**
  - **Never** call `.focus()` on a toast, snackbar, global banner, or in-view `"new replies below"` pill.
  - Move and trap focus **only** in blocking `role="alertdialog"` (`aria-modal="true"`) modals, restoring focus to the triggering control on close.
  - Keep visual controls (close/action buttons) separate from pure live-region announcement text so screen readers do not double-announce buttons and messages.
- **Timing & keyboard paths (WCAG 2.2.1):**
  - Errors/failed actions: **never** auto-dismiss.
  - Actionable toasts (`Undo`, `Retry`, `View`): prefer persisting until acted on, dismissed (`Esc` / close), navigated away, or replaced. If auto-dismiss is required by product convention, use a **starting value of 8–10 s**, pause on pointer hover, keyboard focus, **and** hidden tab, and always back with a durable recovery route.
  - Passive non-actionable toasts (only when inline state won't work): **starting value ~5 s**, pause on hover/focus, plus close button.
  - Support `Cmd/Ctrl+Z` for `Undo` when no text input holds focus, plus a documented landmark/region focus shortcut or inline row `Undo` placeholder so keyboard users don't have to Tab across the DOM.
  - `Esc` dismisses the active toast or closes the notification drawer (returning focus to the bell trigger).
- **Non-color cues:** Always pair severity colors with an explicit icon and text label (`Error`, `Warning`, `Resolved`, `Unread`).

---

## 8. Before → After: How This Fixes the Three Reported Spikes

| Reported failure | Before | After (under this spec) |
|---|---|---|
| **Same webhook-down error every 60 s** | New toast on every 60 s retry poll | **1** deduplicated key (`webhook-down:integration:<id>`) rendered as **1** persistent global banner + **1** pinned `Needs attention` row updating attempt count & timestamps in place; **0** toasts; off-app alert only on initial transition, severity bump, or unacknowledged escalation cooldown (starting value: 15–30 min). |
| **Busy ticket replies** | 1 separate ping/email/row per reply | **1** grouped `Activity` drawer row updated in place; off-app pings coalesced over a 2–5 min window (10 min max-wait cap) with read-before-send cancellation and a category spike ceiling (starting value: > 3–5 pings in 10 min rolls into 1 summary). |
| **Desktop push for open ticket** | Push still fires while viewing the ticket | Suppressed completely (push, email, floating toast) while the ticket is open, focused, visible, and not idle; subtle non-stealing `"N new replies below"` pill only if scrolled up; unread drawer state cleared on view. |

---

- Confirm the `[TBD]` items with ops/engineering before build: idle timeout, exact critical severity definitions that break through quiet hours and the spike ceiling, default digest cadence, and multi-tab presence transport.
- If you want the exact wording for the deduplicated banner, grouped rows, empty state, and quiet-hours disclosure next, use `ux-microcopy` once these routing and timing rules are approved.
