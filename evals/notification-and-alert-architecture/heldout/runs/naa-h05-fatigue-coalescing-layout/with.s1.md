*Scope assumption: MarrowDesk runs as a web/desktop app with in-app surfaces (global banner, single-slot toast, notification drawer), desktop/mobile push, and email, and can read active route + window focus state.* All numeric windows, cooldowns, and caps below are **starting values** to tune against real MarrowDesk spike logs; bracketed items (`[...]`) are placeholders for internal policy or tooling.

---

### 1. Event-to-Surface Routing Baseline

Every notification must earn an interruption. Route events to the quietest surface that fits urgency, scope, and persistence:

| Event | In-app surface | Desktop/mobile push | Email | Interruption rule |
|---|---|---|---|---|
| **Routine action** (assign self, copy link, save note, status change on open ticket) | Inline state change near control | Off | Off | Silent; no toast or drawer entry |
| **Webhook down / degraded integration** (ongoing fault) | **Global top banner** (1-slot) + pinned **Needs attention** drawer row | 1 initial ping if on-call / subscribed (respecting escalation rules) | 1 initial alert to `[incident owner / subscribers]` | **Never a toast.** Deduplicate retries into the active fault record |
| **Failed ticket save / reply send error** | Persistent inline/section error near composer | Off | Off | Never auto-dismiss; preserve draft input |
| **New reply on busy ticket** (not currently open & focused) | Coalesced row in drawer **Activity** | Coalesced after grouping window (if subscribed/assigned) | Off by default; digest or offline fallback | Never 1 ping per reply |
| **Direct `@mention` / assignment / approval request** | Drawer **Needs attention** (or unread **Activity** badge) | Immediate (suppressed if ticket is focused; obeys quiet hours unless critical) | Offline fallback if unread after `[delay placeholder]` | Urgent enough for push, still respects active-context suppression |
| **Background job** (bulk ticket export, CSV import) | Inline progress indicator → 1 completion toast (actionable, View/Download) + drawer record | Off (failure only) | Link email for large exports / failures only | 1 progress state + 1 completion summary, never 1 per item |
| **Unacknowledged critical incident** (past escalation threshold) | Escalated state in global banner + pinned drawer row | Re-ping on cooldown / escalate to `[on-call paging tool]` | Escalation email to `[escalation target]` | Deliberate escalation only |
| **Irreversible high-stakes action** (delete customer org, purge audit log) | Blocking alert dialog (`role="alertdialog"`) | Off | Audit confirmation email | Only surface allowed to trap focus |

**Global banner single-slot rule:** Show **at most one** global banner above the workspace, ordered by priority:
1. Data safety or service outage (cannot save replies, core service down).
2. Account or billing interruption (failed renewal, impending suspension).
3. Degraded capability or scheduled maintenance (e.g., webhook down, delayed sync).

Lower-priority active notices wait behind the top banner behind a compact link (e.g., `"1 other workspace notice"` → expands or jumps to drawer **Needs attention**). **Promotions, release notes, and trial upsells never use the system banner slot.**

---

### 2. Deduplication Rules (Stops the 60-Second Webhook Loop)

Raw retry events must never emit notifications 1-for-1. Maintain a stateful fault/alert record between the backend emitter and every delivery surface.

- **Deduplication key:** `<fault_type>:<resource_id>[:<environment_or_scope>]`
  - Example: `webhook-delivery-failed:wh_billing_prod`
  - Scope includes the failing endpoint/resource so two *distinct* failing webhooks stay separate records while 60 retries of the same webhook collapse into one.
- **Fault state machine:**
  - `TRIGGERED` (no active record for key): Create record (`count = 1`, `first_seen_at`, `last_seen_at`, `severity`, `status = active`). Route **once** to banner, pinned drawer row, and eligible initial off-app alert.
  - `REPEATED` (active record already exists for key, same or lower severity): Increment `count`, update `last_seen_at` and latest error summary, **silently patch** the existing banner and pinned drawer row in place. Emit **zero** new toasts, **zero** new push notifications, and **zero** new emails.
  - `ESCALATED` (active record crosses a severity tier, e.g., `degraded` → `down`, or a distinct failure mode starts on the same resource): Update record, clear the prior cooldown, and allow **one** re-notification stating what changed.
  - `RESOLVED` (health check passes / consecutive successes `[recovery count placeholder]`): Close active record, remove global banner, optionally update drawer row to resolved state with total duration and attempt count (silent in-app; no push by default unless user explicitly subscribed to recovery notices).
- **Flapping hysteresis (starting value: 5–10 minutes):** If the same key resolves and re-triggers within the hysteresis window, reopen the **same** drawer/incident record and increment a `flap_count` rather than firing a brand-new off-app alert storm. Surface `"Flapping · 4 outages in 20m"` in the banner/drawer row.
- **Toast prohibition for system faults:** Repeated backend failures belong in persistent surfaces (global banner / section message / pinned drawer row). If an engineer manually clicks **Test webhook** and it fails, show a persistent inline error beside that button — not a floating toast.

---

### 3. Batching, Coalescing & Spike Controls (Stops Per-Reply Storms)

Insert a grouping layer between collaborative/bulk events and both off-app channels and the drawer.

- **Same-object reply coalescing (ticket threads):**
  - **Grouping key:** `<recipient_id>:<event_family>:<ticket_id>` (e.g., `eng_42:ticket_reply:T-4812`).
  - **Off-app grouping window (starting value: 2–5 minutes):** Wait before dispatching push or email for low-to-medium collaborative events (customer replies, internal comments, status transitions). Extend slightly only up to a **max-wait cap (starting value: 10 minutes)** so steady chatter cannot starve delivery indefinitely.
  - **Cancel-on-read before flush:** If the engineer opens and views the ticket before the window flushes, cancel the pending push and email.
  - **Payload format:** Emit one summarized notification (`"5 new replies on Ticket #4812 — Billing API timeout"`), not five individual pings.
  - **Immediate bypass:** Do **not** hold a direct `@mention` that requires an immediate decision or an explicitly escalated incident behind the reply window — deliver it immediately (still deduplicated per ticket + sender burst) and fold subsequent routine replies into the drawer row.
- **Multi-item background jobs:** Bulk actions (exports, imports, tag updates, webhook replays) emit **one** inline progress indicator while running and **one** completion summary (`"24 tickets exported — Download"`). Emit failure details as one grouped summary with counts and a link to failed items.
- **In-app drawer collapsing:** Regardless of arrival spacing, collapse unread updates on the same ticket into a single row showing latest activity, collapsed count, and unique participants (e.g., `"Dana, Priya + 1 replied on #4812 · 6 new"`).
- **Per-category spike volume ceiling (starting value: >3–5 off-app pings in 10 minutes per engineer per category):**
  - Once hit, automatically fold all subsequent **non-critical** off-app pings in that category into a single overflow summary (`"12 more ticket updates in MarrowDesk — open inbox"`) and send the rest to the drawer only until the spike subsides.
  - Critical incidents and security events are exempt from the non-critical ceiling, though they remain governed by deduplication and cooldown.
- **Real-time vs. digest separation:**
  - *Real-time* is earned only when waiting changes the outcome (direct mentions needing action, critical/assigned outages, user-requested export ready, mandatory security/billing notices).
  - *Digest* (hourly, daily, or weekly — chosen in preferences) absorbs ambient chatter on watched tickets, routine completed runs, and non-urgent status changes.

---

### 4. Suppression, Cooldown & Deliberate Escalation

#### Active-context suppression (stops pings for the open ticket)
Track client presence per open tab/window via a lightweight heartbeat/focus signal: `{ user_id, route_object_type, route_object_id, tab_visible, window_focused, at_bottom_of_thread }`.

- **When to suppress:** All three hold for at least one active session of that engineer:
  1. `route_object_type == "ticket"` and `route_object_id == incoming_ticket_id`
  2. `tab_visible == true` (`document.visibilityState === "visible"`)
  3. `window_focused == true` (`document.hasFocus() === true`)
- **What gets suppressed:** Desktop push, mobile push, immediate email, floating toast, and drawer unread badge increment for incoming replies/comments that render live inside that view.
- **In-view replacement cue:**
  - If scrolled to the bottom: append the reply silently live in the thread.
  - If scrolled up reading history: show a subtle, non-blocking pill anchored inside the thread container (e.g., `"3 new replies below"`). Never jump scroll position automatically.
- **Edge cases:**
  - *Tab open in background or window unfocused / minimized / behind another app:* Treat as **not** actively viewing; apply normal coalescing + push rules (respecting quiet hours).
  - *Two tickets open in side-by-side windows / multi-tab:* Match against the window that currently holds focus; the secondary unfocused tab does not suppress pings unless it has focus.
  - *Engineer opens ticket while offline push is queued:* Clear the queued push/email immediately on view event.

#### Cooldown & deliberate escalation (for ongoing faults)
- **Cooldown (starting value: 15–30 minutes for urgent operational alerts):** After an initial alert fires for an active fault key, suppress repeat off-app pings during the cooldown window even if retries continue failing every 60 seconds.
- **Only three events break cooldown:**
  1. Severity increases (e.g., single-customer webhook timeout → workspace-wide outage).
  2. A genuinely new failure mode begins on the same resource (new distinct fault key or error class).
  3. An **unacknowledged** critical fault crosses its escalation threshold (starting value: 15–30 minutes unacked → re-notify once or escalate to `[on-call rotation / secondary channel]`, then cap/hand off rather than polling forever).
- **Acknowledgment stops repeat pings:** Once an engineer clicks **Acknowledge** on an incident, halt reminder pings to that engineer for the active fault (or until `[ack expiry placeholder]` if unresolved and no owner takes action). Acknowledgment does **not** resolve the fault or remove the global banner.
- **Mute & quiet hours:**
  - Support one-click **Mute this ticket / thread** and **Snooze non-critical fault (`[duration options placeholder]`)** directly from the drawer row and email footer. Muting a ticket stops routine replies; direct `@mentions` or severity escalations may still break through (label clearly when muting).
  - Provide quiet hours with explicit **start/end time**, **days**, and **visible active timezone** (auto-detected, editable). State plainly what happens during quiet hours (held in drawer / next summary) and what breaks through (strictly critical incidents or account security — never routine tickets).

---

### 5. Notification-Drawer (In-App Inbox) Design Rules

Add a drawer because MarrowDesk has recurring asynchronous events engineers need to triage later. Treat it as a triage queue, not a raw log dump.

- **Structure & separation:**
  - **Pinned section — `Needs attention`:** Unresolved active system faults (e.g., webhook down), unacknowledged incidents, and pending approvals/assignments requiring action. Never pushed down the scroll by chatty ticket replies.
  - **Feed section — `Activity`:** Grouped collaborative updates (replies, mentions, completed jobs) below `Needs attention`, with two clear filter tabs: **`Unread`** and **`All`**.
- **Row anatomy (grouped & scannable):**
  - Trigger (`who` or `system/integration`) + object identifier (`Ticket #4812` or `Webhook: Billing Prod`).
  - Concise summary with collapsed count (`"4 new replies"`, `"42 failed attempts · last 1m ago"`).
  - Relative timestamp (`"2m ago"`) with exact timestamp (`YYYY-MM-DD HH:MM TZ`) exposed on hover and keyboard focus.
  - Non-color unread indicator: small dot **plus** bold title / explicit accessible label (`"Unread"`).
  - Non-color severity cue on faults: icon + severity word (`Critical`, `Warning`, `Resolved`) + readable contrast.
  - Direct deep-link to the exact anchor (first unread reply in the ticket, or the webhook diagnostics panel).
- **`Mark all read` invariant:**
  - Clicking **Mark all read** clears unread styling and the unread badge count on **Activity** items only.
  - It **never** clears, hides, resolves, or acknowledges active items in `Needs attention`, unresolved system warnings, or global banners. State this plainly near the control (e.g., `"Clears unread activity; active incidents stay pinned until resolved"`).
- **Row-level controls (without clutter):**
  - Toggle read/unread per row.
  - `⋯` menu: **Mute this ticket**, **Open diagnostics / View logs** (for faults), or **Acknowledge** (for incidents). Keep inline action buttons minimal (max 1 primary action + overflow menu).
- **Calm badge & cross-tab sync:**
  - Use a small dot for passive unread activity, or a **capped numeric count (`99+`)** strictly for items that warrant checking (or separate subtle indicator when `Needs attention` has active items).
  - Clear the badge immediately across all open tabs and devices when the item is opened/viewed or marked read. Never leave ghost counts for deleted, merged, or already-visited tickets.
- **Honest empty state:** When `Unread` is empty, show a calm confirmation (`"You're caught up"`) with direct links to `All` and notification preferences — zero promotional tips. When `Needs attention` is empty, collapse the pinned section to save vertical space.

---

### 6. Accessibility, Timing & Focus Safety Contract

- **Pre-mounted ARIA live regions:** Mount two **empty** containers once in the app shell on initial load (never conditionally mounted on event fire), both with `aria-atomic="true"`:
  - Polite: `role="status"` (`aria-live="polite"`) — routine confirmations, drawer filter count changes, completed exports, grouped update cues.
  - Assertive: `role="alert"` (`aria-live="assertive"`) — urgent failures, connection loss, failed reply send.
  - Clear/replace text cleanly between announcements so repeated identical messages still announce. Never announce every 60-second webhook retry via `role="alert"`; announce initial transition and meaningful escalations only.
- **Focus safety:** **Never** call `.focus()` on a toast, snackbar, or global banner. Move and trap focus strictly for blocking alert dialogs (`role="alertdialog"`, `aria-modal="true"`), returning focus to the trigger on close.
- **Single-slot toast & WCAG 2.2.1 timing:**
  - Render **one** toast slot at a time (never a vertical stack covering nav, ticket list, or reply composer). Rapid reversible actions collapse into one bar (`"3 tickets archived · Undo"`) or replace the prior bar while keeping every item recoverable.
  - **Errors / failed actions:** Never auto-dismiss; keep persistent inline or in the global banner.
  - **Actionable toasts (`Undo`, `Retry`, `View`):** Prefer **no auto-dismiss** until acted on, dismissed (`Esc` / close button), or superseded. If auto-dismiss is required by product convention, start at **8–10 seconds**, pause timer on pointer hover, keyboard focus, and hidden tab, and always pair with a durable recovery route (Archive / Trash / History).
  - **Passive confirmations (when inline state is insufficient):** Starting duration ~5 seconds, pause on hover/focus, dismissible.
- **Keyboard Undo reachability:** Support `Cmd/Ctrl+Z` when no text input holds focus, provide an inline Undo placeholder where the item left the list, and support `Esc` to dismiss the active toast. Keep visual toast chrome coordinated with the dedicated live region so screen readers do not double-announce.

---

### 7. Default Preference Matrix (Calm First Week)

Organize settings by **human activity × delivery channel** — never raw backend event names or one global switch:

| Activity category | In-app | Desktop / mobile push | Email |
|---|---|---|---|
| **Critical / assigned incidents** | Pinned banner + **Needs attention** | On (deduplicated + cooldown) | On (initial + escalation) |
| **Direct `@mentions` & assignments** | On (**Needs attention** / unread) | On (suppressed when ticket focused; obeys quiet hours) | Offline fallback only |
| **Replies on followed / busy tickets** | On (grouped row in **Activity**) | **Off** by default (opt-in, coalesced) | Daily digest or **Off** |
| **Background jobs & exports** | On (progress + 1 summary) | Off (failures only) | Failures / large exports only |
| **Product updates & tips** | Off | Off | Off (explicit opt-in) |

Keep mandatory account security and billing notices in a **separate plain disclosure block** (not fake disabled toggles mixed into the grid) and never slip product news into that block.

---

### Verification Checks Against Reported Spike Symptoms

- [ ] Firing the same `webhook-delivery-failed` event 60 times in an hour produces **1** active global banner, **1** pinned drawer row (updating count + `last_seen_at`), **0** toasts, and **1** initial email/push (plus at most scheduled unacked escalation).
- [ ] Ten customer replies arriving on Ticket `#4812` within 3 minutes produce **1** collapsed drawer row and at most **1** coalesced off-app notification (or **0** if the engineer opens the ticket before flush).
- [ ] An engineer actively viewing and focusing Ticket `#4812` receives **0** desktop push pings, **0** emails, and **0** floating toasts for new replies on `#4812` (and sees a non-jumping `"New replies below"` pill if scrolled up).
- [ ] Clicking **Mark all read** resets the **Activity** unread count to zero while leaving active webhook faults pinned in **Needs attention** and visible in the global banner.
- [ ] Keyboard and screen-reader sweep confirms pre-mounted live regions, zero focus stealing on banners/toasts, `Esc` dismiss + hover/focus pause on any timed toast, and non-color indicators for severity and unread state.

*Optional next steps:* Share MarrowDesk's actual webhook fault taxonomy and `[on-call paging tool]` to fill in escalation thresholds, or ask if you want `ux-microcopy` strings drafted for the banner, coalesced pings, and empty drawer state.
