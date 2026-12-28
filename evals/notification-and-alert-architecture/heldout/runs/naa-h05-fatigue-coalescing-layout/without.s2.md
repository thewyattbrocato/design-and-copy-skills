# MarrowDesk Notification & Alerting Specification

**Goal:** Eliminate redundant interruptions during incident spikes while guaranteeing actionable, time-critical signals (new Sev-1s, SLA breaches, direct mentions) still reach the right engineer.

---

## 1. Severity & Actionability Tiers

Every notification event is assigned one tier at emission time. Tier drives routing, batching, deduplication, and whether suppression can hide it.

| Tier | Criteria | Examples | Allowed Interrupts |
| --- | --- | --- | --- |
| **T0 — Critical / Page** | Active outage, unowned Sev-1, or imminent SLA breach needing action now | Sev-1 incident assigned/unacknowledged, integration outage crossing failure threshold | Persistent in-app banner, desktop push (unless viewing), optional email/SMS fallback after escalation delay |
| **T1 — Action Needed** | Directed at this engineer or assigned to their queue; action expected within minutes–hours | `@mention`, direct assignment, customer reply on an owned ticket, approval/handoff request | Single collapsed toast (if not viewing), desktop push (if unfocused), drawer badge, batched email |
| **T2 — Informational / Watch** | Watched items or shared-team context; no immediate personal action required | Replies on followed (unowned) tickets, status transitions, tag/priority edits by teammates, recovered alerts | Drawer item only (unread count, **no** sound, **no** toast, **no** desktop push) |
| **T3 — Audit / Low Signal** | Routine system churn | Automated rule runs, webhook retries still inside tolerance, bot notes | Ticket activity timeline only (**excluded** from drawer, push, and email by default) |

**Rule:** Repeating events cannot promote themselves out of a tier purely by firing often; promotion requires an explicit severity condition (e.g., duration threshold, SLA risk, or escalation policy).

---

## 2. Deduplication Rules

*Fixes: the same webhook-down error spawning a new toast every 60 seconds.*

### 2.1 Deduplication Key (`dedup_key`)
Every event computes a deterministic key before reaching any delivery channel:

- **System / integration health:** `system:<service>:<integration_id>:<error_class>`  
  *(Example: `system:webhook:wh_9821:http_5xx` — independent of timestamp, retry attempt ID, or request ID.)*
- **Ticket activity:** `ticket:<ticket_id>:<event_family>`  
  *(Example: `ticket:TK-402:reply`, `ticket:TK-402:assignment`, `ticket:TK-402:status`.)*
- **Incident lifecycle:** `incident:<incident_id>:<state_bucket>`  
  *(Separate buckets for `triggered`, `escalated`, and `resolved`.)*

### 2.2 In-Place Collapse (Never Stack Duplicates)
- While an active notification with the same `dedup_key` exists in an unresolved state, subsequent occurrences **update that single record in place**:
  - Increment `occurrence_count` (e.g., `×14`).
  - Update `last_seen_at` (preserve `first_seen_at`).
  - Refresh the payload summary only if a meaningful field changed (e.g., HTTP status changed from `502` to `503` or affected customer count grew).
- **No new toast, no new desktop push, no new email, no sound** is emitted for repeat occurrences.
- **Toast behavior:** If the original toast is still visible, update its counter in place without resetting its auto-dismiss timer infinitely (cap visible updates; after dismissal, promote status to a subtle persistent banner or drawer item until resolved).

### 2.3 Ongoing Outage Lifecycle (Webhook-Down Pattern)
1. **Hysteresis / flap protection:** Do not alert on a single transient failure. Fire only after **3 consecutive failures** or **≥ 2 minutes** of continuous failure (configurable per integration).
2. **Initial alert (1×):** Emit one **T0** or **T1** alert with `first_seen_at`, error class, and affected scope (e.g., *"Webhook `billing-sync` failing (503) — 3 attempts over 2 min"*).
3. **Ongoing state:** While down, update a **single persistent workspace/integration banner** (for admins/owners) and the **single drawer entry** (showing `first_seen_at`, `last_seen_at`, and failure count). **Zero** recurring 60-second toasts or emails.
4. **Re-alert conditions (the only reasons to interrupt again):**
   - **Escalation step:** Unacknowledged after the SLA threshold (e.g., 15 min) → single escalation alert to owner/backup.
   - **Material worsening:** Scope crosses a step threshold (e.g., 1 → 10+ impacted customers, or 1 → multiple endpoints failing).
   - **Re-open after recovery:** A fresh failure occurs **> 5 minutes** after a confirmed healthy state (failures within 5 min fold back into the same incident to prevent flap spam).
5. **Recovery:** Emit a single **T2** update (`Resolved after 18 min · 18 failures`). Do not trigger a toast or push; replace the failure banner with a brief passive state or auto-clear it after showing `Recovered` for 30 seconds in view.

---

## 3. Batching & Spike-Control Rules

*Fixes: busy tickets sending a separate ping for every reply, and 60+ popups/emails during spikes.*

### 3.1 Per-Entity Batching Windows (Sliding + Max Wait)
Use two timers per `(recipient_id, dedup_key)`:
- **Quiet window (`debounce`):** waits for activity to settle before sending.
- **Max wait (`cap`):** forces delivery even if activity is continuous, so busy threads never starve.

| Channel & Event | Quiet Window | Max Wait | Collapse Format |
| --- | --- | --- | --- |
| **In-app drawer** (ticket replies, status churn) | Immediate insert/update | — | Update one grouped row in place (`4 new replies`) |
| **In-app toast** (T1 replies / updates) | `20 s` | `45 s` | `"4 new replies on TK-402"` (preview latest only) |
| **Desktop push** (T1 replies) | `30 s` | `2 min` | One OS notification with `tag = dedup_key` (replaces prior) |
| **Desktop push** (T0 incident / SLA breach) | `0 s` (immediate) | `0 s` | Immediate; subsequent updates overwrite via OS `tag` |
| **Email — T0 / unowned escalation** | `60 s` (coalesce bursts) | `60 s` | Immediate single incident email, then pause repeat emails for 30 min unless escalated/resolved |
| **Email — T1 assigned/mentioned** | `5 min` | `15 min` | Single bundled email listing all new items in window; skip entirely if read/viewed in-app before send |
| **Email — T2 watched tickets** | Scheduled digest | `1 h` (active) / `24 h` (quiet) | One digest grouped by priority → ticket (default: off or daily) |

### 3.2 Read-Before-Send Cancellation (Email & Push)
- Before dispatching any delayed **desktop push** or **email**, re-check whether the event (or ticket thread) has already been marked seen/read/acknowledged in MarrowDesk.
- If seen, **cancel the outbound delivery**. Never send a delayed email about a reply the engineer already answered 3 minutes ago.

### 3.3 Spike / Storm Circuit Breaker
Prevent alert floods when a single upstream incident causes dozens of downstream tickets or alerts:
- **Per-user toast cap:** Max **1 visible toast** on screen at a time (up to **2** only if one is T0). Queue excess non-critical events into the drawer; if **≥ 4 toasts** arrive within `60 s`, stop individual toasts and show a single summary toast:  
  `"11 new updates during spike — View in Notifications"`.
- **Per-user push rate limit:** Max **3 T1 desktop pushes per 5 minutes** across the workspace. Above that, fold remaining T1 pushes into a single summary push (`"8 new ticket updates in MarrowDesk"`), refreshed in place every `2 min` at most. **T0 alerts bypass the T1 cap** (still deduplicated by `dedup_key`).
- **Cross-ticket storm grouping:** If **≥ 5 tickets** emit the same root-cause signal (e.g., same integration error tag or incident link) within `5 min`, collapse them into one **parent group** in the drawer and email digest (`"Webhook outage · 12 linked tickets"`).
- **Email hard ceiling:** Default soft cap of **1 non-T0 email per 15 minutes** per user; additional T1 items wait for the next digest window.

---

## 4. Suppression & Presence Rules

*Fixes: desktop push pings for the ticket currently open in front of the engineer.*

### 4.1 "Currently Viewing" Suppression
Determine active presence using **all three** signals together:
1. Route matches the exact entity (e.g., `/tickets/TK-402`), **and**
2. Browser tab / desktop window is visible and focused (`document.visibilityState === 'visible'` AND window focus is true), **and**
3. User has interacted (pointer, key, scroll) within the last **120 seconds**.

When all three hold for entity `X`:
- **Desktop push for `X`:** **Suppressed.**
- **Toast for `X`:** **Suppressed.**
- **Sound for `X`:** **Suppressed.**
- **Email for `X`:** **Cancelled** (held timer dropped when thread is seen).
- **In-app indicator:** Update the ticket timeline live. If the engineer is scrolled up reading older messages, show a non-intrusive inline pill (`"2 new replies ↓"`) instead of jumping scroll position or popping a toast.
- **Drawer state:** Auto-mark new items on `X` as `read` once scrolled into view for `≥ 1.5 s` (except unacknowledged T0 alerts, which stay `unacknowledged` until explicitly acked/assigned).

If the tab is open to `X` **in the background**, minimized, or idle **> 120 seconds**, treat `X` as **not actively viewed** and allow T0/T1 delivery normally.

### 4.2 Multi-Tab & Multi-Device Coordination
- **Single-leader tab election** (via `BroadcastChannel` + `localStorage` lock/heartbeat) so opening 6 MarrowDesk tabs emits **at most 1** desktop push and **1** sound per notification.
- **Active focus check spans all tabs/windows:** If *any* MarrowDesk tab or desktop window is focused on ticket `X` and non-idle, suppress push for `X` across *all* other tabs.
- **OS Notification Tagging:** Set a consistent `tag` (`dedup_key`) and `renotify: false` for updates so repeated pushes silently replace the existing notification card rather than stacking.
- **Dismissal sync:** Reading, acking, or dismissing an item in one tab/device clears the OS notification and drawer unread state across all open sessions within `1–2 s`.

### 4.3 DND, Shifts & Snooze
- **Focus / DND mode:** Suppresses all sounds, toasts, and desktop pushes for T1/T2; items still accumulate silently in the drawer. Quick presets: `30 min`, `1 hour`, `Until tomorrow 9:00 AM`, `Custom`.
- **Shift / Working Hours (on-call aware):** Outside configured working hours, suppress T1/T2 pushes and emails (deliver via next-morning digest) **unless** the engineer is on an active on-call shift, in which case only on-call T0 (and optionally assigned Sev-1/2 T1) break through.
- **Break-glass rule:** Never silently hide an **unowned/escalated T0 page** during DND or Shift Off — either allow T0 break-through (explicitly labeled in settings) or automatically hand off/route to the next on-call responder. Warn the user in the DND chip if they are currently on-call.
- **Mute vs. Snooze vs. Unfollow:**
  - **Snooze (object or alert):** Hide notifications for `X` for `1 h`, `4 h`, `Tomorrow`, or `Until resolved`; auto-resumes when timer expires.
  - **Mute thread:** Silences T1/T2 for `X` until **explicitly `@mentioned`** or ticket severity escalates to T0.
  - **Unfollow:** Removes engineer from watchers permanently (does not affect owned tickets).

---

## 5. Channel Routing Matrix

Each cell defines the default behavior for an engineer **not** actively viewing the target entity.

| Signal | Inline / Banner | Toast | Notification Drawer | Desktop Push | Email |
| --- | --- | --- | --- | --- | --- |
| **T0** Incident / outage (first fire) | Persistent workspace/object banner | Sticky (max 1) until dismissed/acked | Pinned / top group (`Needs ack`) | Immediate, sound optional | After `60 s` if unacked |
| **T0** Repeat failure (same `dedup_key`) | Update count/timer in place | **None** | Update count in place | **None** (unless escalation) | **None** (unless escalation) |
| **T0** Recovered | Swap to `Recovered` (auto-clear 30s) | **None** | Update status to `Resolved` | **None** | Only if initial email was sent |
| **T1** Direct `@mention` / assignment | Badge on ticket | 1 collapsed toast | Primary (`Inbox` / `Action`) | After `30 s` batch if unfocused | Bundled after `5–15 min` if unread |
| **T1** Customer reply on owned ticket | Unread dot + inline pill | Batched (`20 s` / `45 s`) | Grouped under ticket | Batched (`30 s` / `2 min`) | Bundled after `5–15 min` if unread |
| **T2** Followed ticket update | Unread dot | **None** | Grouped (`Following` / secondary) | **None** | Hourly/daily digest only (default: daily) |
| **T3** Routine system/audit event | Activity log only | **None** | **Excluded** | **None** | **None** |

---

## 6. Notification-Drawer Design Rules

The drawer is the single source of truth when toasts and pushes are suppressed or collapsed. It must support fast triage during a spike without becoming a noisy firehose.

### 6.1 Structure & Header
- **Trigger:** Bell icon in top bar with **two visually distinct counts** (or prioritized badge):
  - **Action/Critical dot or numeric badge** reflects **only T0 + unread T1** (never inflated by T2 chatter).
  - Unread T2 appears subtly (e.g., neutral dot or secondary tab count) so `Inbox (3)` means 3 things that actually need attention, not 64.
- **Header controls:**
  - Title + unread actionable count
  - **Tabs:** `Needs action` (default — T0 + T1) | `All` (T0 + T1 + T2) | `Snoozed`
  - **Filter chips (collapsible):** `Incidents`, `Tickets`, `Mentions`, `Unread only`
  - **Header actions:** `Mark all read` (applies to **current tab/filter only**, with confirmation toast + **Undo** if > 20 items; **never** acknowledges T0 incidents), DND toggle pill, and gear link to Notification Settings.

### 6.2 Grouping & Ordering
- **Pinned section (always on top, collapsible if > 3):** Active **Unacknowledged T0 incidents** and **ongoing system outages** (e.g., webhook down). These do not scroll away under ticket reply chatter.
- **Main list grouping:** Group items by **object (`ticket_id` or `incident_id`)** or **storm group (`root_cause_id`)** — never show 15 separate rows for 15 replies on the same ticket.
- **Sort order:**
  1. Severity tier within pinned outages (oldest unacknowledged SLA-risk first, or highest severity first).
  2. Within the main list, sort groups by `last_seen_at` descending (newest activity on top), **paused** while the user is hovering/interacting inside the drawer so rows don't jump under their cursor (show a `"4 new updates — Refresh"` pill at the top instead).

### 6.3 Row Anatomy (One Glance = Triage Decision)
Keep every row to **≤ 3 scannable lines**:
1. **Top line:** Severity/type icon + concise title + **repeat/batch badge** + relative time  
   *Example:* `[!] Webhook billing-sync failing (503)  [×14]  2m ago`  
   *Example:* `[Reply] TK-402 · Acme Checkout Timeout  [5 new]  1m ago`
2. **Middle line (1 line, truncated):** Most recent meaningful snippet — *latest* customer reply or *current* error summary + impacted scope (`First seen 14m ago · 3 customers affected`).
3. **Bottom metadata / quiet context:** Status/owner tag (`Owned by you`, `Unassigned`, `Sev-1`) — no full log dumps inside the drawer.

### 6.4 Distinct State Semantics (Do Not Conflate)
| Action | Meaning | Clears unread badge? | Stops future repeat alerts? | Changes incident/ticket state? |
| --- | --- | --- | --- | --- |
| **Read / Seen** | User viewed the item | Yes (T1/T2) | Only cancels pending push/email for *already seen* updates | No |
| **Acknowledge (`Ack`)** | Engineer claims awareness of a T0 alert | Yes | Stops escalation timer for this alert step (keeps live banner until resolved) | Marks alert acked (optionally assigns) |
| **Dismiss toast** | Hides popup from screen | **No** | **No** | No (remains in drawer) |
| **Snooze** | Defer alerts for `1h` / `4h` / `Tomorrow` | Moves to `Snoozed` tab | Until snooze expires (or T0 escalation if configured) | No |
| **Mute** | Stop T1/T2 for this object | Yes | Yes (except `@mention` or T0 escalation) | No |
| **Resolve** | Underlying error cleared / ticket closed | Yes | Yes (resets dedup cycle after 5m flap window) | Yes |

### 6.5 Row & Bulk Actions
- **Click row:** Navigates to the ticket/incident scrolled to the **first unread** message (or error diagnostics view) and marks T1/T2 read.
- **Inline hover/focus quick actions (max 3 icons/buttons):**
  - T0: `Ack`, `Mute/Snooze`, `Open`
  - T1/T2: `Mark read/unread`, `Snooze`, `Mute`
- **Bulk actions:**
  - `Mark visible read` (explicitly excludes unacked T0).
  - Multi-select checkboxes on hover/shortcut (`Shift+Click` or `x`) to batch `Mark read`, `Snooze`, or `Mute`.
  - Provide an **Undo** toast (`8 s`) for `Mark all read` and bulk mute/snooze actions.

### 6.6 Retention, Density & Empty States
- **Cap loaded items:** Paginate in batches of `30` (hard retention of **30 days** in drawer; older history stays on tickets/incident timelines).
- **Compact scannable density:** Fixed avatar/icon gutter, consistent row alignment, distinct visual state for `Unread` (accent bar + bold title), `Read` (muted title), and `Resolved` (subtle check + collapsed detail).
- **Empty / caught-up state:**
  - `Needs action` empty: `"All caught up — no active alerts or mentions."` (plus subtle link to view `All` if unread T2 items exist, e.g., `"3 low-priority updates in All"`).
  - Never show a blank panel or raw "No data."

### 6.7 Keyboard & Accessibility
- **Keyboard shortcuts:** `n` opens/closes drawer; `j`/`k` moves focus across rows; `Enter` opens item; `e` marks read; `a` acknowledges T0; `s` opens snooze menu; `m` mutes thread; `Esc` closes drawer and returns focus to trigger.
- **Focus & ARIA:**
  - Drawer uses `role="dialog"` (or non-modal region with `aria-label="Notifications"`), trapping or cleanly restoring focus on close.
  - **Only T0** alerts use `role="alert"` (`aria-live="assertive"`).
  - **T1 updates and storm summaries** use `aria-live="polite"`; never announce every 60-second counter increment to screen readers.
  - Never rely on color alone for severity or unread state (pair with icon shape + label/weight).

---

## 7. Edge Cases & Reliability Rules

1. **Reconnect after offline/sleep:** Do **not** replay queued historical pushes or toasts from the missed period. Fetch the delta on reconnect, collapse by `dedup_key`, emit **at most 1 summary toast** (or 1 active T0 banner if an outage is currently live), and populate the drawer cleanly.
2. **Dismissed webhook toast during ongoing outage:** Dismissing the toast **only** removes the overlay; the persistent banner on the affected integration/workspace page and the pinned drawer item remain until the webhook recovers or the user snoozes/mutes it.
3. **Out-of-order events:** Always compare event timestamps and monotonic sequence numbers so a delayed `failed` retry event cannot overwrite a newer `recovered` state.
4. **Escalation during active suppression:** If a T0 alert was suppressed because the tab appeared open, but remains **unacknowledged** past the SLA timer (e.g., 5 min for Sev-1), re-evaluate presence and fire a single fallback push/email so a forgotten open window doesn't hide an outage.
5. **Toast positioning & focus safety:** Never trap keyboard focus in a toast, never cover the ticket reply editor or submit button, and pause auto-dismiss while the pointer hovers or focus sits inside the toast.

---

## 8. Default Settings (Zero-Config Out of the Box)

Keep the preferences screen compact — **3–4 opinionated sections**, not 40 toggles:

1. **Presets (top selector):** `Balanced (Default)` | `On-Call High Signal` | `Quiet / Deep Work`
2. **Matrix by category × channel** (4 rows: *Critical incidents & outages*, *Assigned tickets & `@mentions`*, *Followed tickets*, *System & digest*; columns: *In-app drawer*, *Desktop push*, *Email*).
3. **Schedule & DND:** Working hours, timezone, on-call override toggle (`Allow Sev-1 pages during DND` — **On** by default).
4. **Digest cadence:** Email summary frequency (`Every 15 min when unread` for T1; `Daily 8:00 AM` for T2; `Never`).

*Do **not** expose dedup timers or flap thresholds in individual user settings — keep those workspace-admin level so every engineer inherits sane defaults.*

---

## 9. Validation Metrics (Success Criteria)

Track these before and 2 weeks after rollout to ensure fatigue drops **without** degrading incident response:

| Metric | Target Direction | Guardrail |
| --- | --- | --- |
| Toasts shown / engineer / spike-day | **≥ 75% reduction** | — |
| Emails sent / engineer / spike-day | **≥ 70% reduction** | — |
| Push notifications suppressed as "currently viewing" | Track baseline % | — |
| Notification mute / browser-permission revocations | **Decrease** | — |
| Ratio of `unique alerts` to `raw emitted events` | **≥ 4:1 compression** during spikes | — |
| **MTTA (Mean Time to Acknowledge) on T0 incidents** | Hold flat or **improve** | Do not regress by > 5% |
| **First-response time on assigned T1 tickets** | Hold flat or **improve** | Do not regress by > 5% |

---

## Implementation Summary Checklist

1. Assign `tier` (`T0–T3`) and deterministic `dedup_key` at event ingestion, before delivery.
2. Add flap hysteresis (`3 failures` / `2 min`) and `5 min` recovery cooldown for webhook/integration alerts.
3. Build server-side event coalescer with `(quiet_window, max_wait)` + read-before-send cancellation + per-user storm cap.
4. Implement client presence tracker (`route` + `visible & focused` + `idle < 120 s`) with `BroadcastChannel` tab leader election and OS notification `tag` replacement.
5. Refactor drawer to separate `Needs action` (T0/T1) from `All`, pin unacked T0 outages at top, group rows by entity/storm, pause reordering on hover, and split `read` / `ack` / `dismiss` / `snooze` / `mute` states.
