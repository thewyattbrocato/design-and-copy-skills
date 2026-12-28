# MarrowDesk Notification & Alert-Fatigue Specification

This specification replaces MarrowDesk’s per-event fan-out model with a deterministic **Deduplicate → Suppress → Batch → Route → Sync** pipeline, plus a grouped notification drawer that serves as the single durable inbox.

---

## 1. Severity Tiers & Default Channel Matrix

Every event is assigned one tier before routing. Defaults favor low interruption so support engineers don’t have to mute the browser to stay focused.

| Tier | Examples | In-app banner | Toast | Desktop push | Email | Drawer tab |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **P0 — Critical** | P0 incident declared/paged to you, SLA breach < 15m, sustained outage crossing threshold | Yes (persistent until ack/resolved) | Yes (1 active; updates in place) | Yes (if not actively viewing entity) | Only if unacked > 10m (1 email + milestone escalation) | **Needs Action** (pinned top) |
| **P1 — Direct / Urgent** | Assigned to you, `@mention`, escalation to your queue, customer reply on an escalated ticket you own | No | Only when unfocused from entity & not in burst mode | Yes (coalesced + rate-capped) | Unread grace period: 15m (canceled if read) | **Needs Action** |
| **P2 — Active Context** | Replies on watched/participating tickets, field/status changes, routine retries before recovery | No | No (drawer badge only) | Off by default *(opt-in per ticket)* | Digest only (hourly/off by default) | **All / Activity** |
| **P3 — Informational** | Auto-tagging, bot notes, non-owning queue moves, bulk edits, minor recoveries | No | No | No | Never (or daily digest opt-in) | **All / Activity** (low-emphasis) |

---

## 2. Evaluation Pipeline (Order of Precedence)

Every notification event passes through these stages strictly in order:

1. **Deduplicate & flap-check** — Collapse matching active keys; drop redundant payloads and flapping transitions.
2. **Self-action & stale-state check** — Drop events caused by the recipient or resolved before dispatch.
3. **Explicit mute / snooze / DND check** — Suppress unless narrow P0 breakthrough rules apply.
4. **Active-context (foreground presence) check** — Deliver inline only if the user is actively viewing the entity.
5. **Shift & channel-preference check** — Respect working hours/on-call status and tier defaults.
6. **Batching & rate-cap stage** — Coalesce bursts, apply burst mode if spiking, and enforce visible popup caps.
7. **Dispatch & cancel-on-read scheduling** — Persist drawer record, send eligible live pings, and schedule delayed email jobs keyed for cancellation if read in-app.

---

## 3. Deduplication Rules

*Fixes: the same webhook-down error spawning a brand-new toast every 60 seconds.*

### 3.1 Deterministic `dedup_key` Schema
Exclude timestamps, request IDs, attempt/retry counts, and trace IDs from keys:

- **System / webhook alerts:** `{alert_type}:{integration_id}:{endpoint_id}:{error_class}`
  - Example: `webhook.delivery_failed:wh_842:http_503`
- **Field / metadata changes:** `{ticket_id}:{field_name}`
  - Retain only the transition trail (`Medium → High → Urgent`) inside one record.
- **Duplicate delivery protection:** Reject duplicate `{event_id}` or `{message_id}` across WebSocket, polling, and push workers.
- **Assignments / mentions:** `{ticket_id}:{recipient_id}:{event_type}` within an active unread cycle (re-triggers only after prior read/resolution or explicit re-escalation).

### 3.2 Update-in-Place Behavior
When an event matches an open/active `dedup_key`:
- **Never** create a new toast, push, email, or drawer row.
- Increment `occurrence_count`, update `last_seen_at`, preserve `first_seen_at`, and refresh the latest diagnostic snippet (e.g., HTTP code/latency).
- **Toast rule:** If a toast for that key is currently visible, update the counter in place **without resetting its auto-dismiss timer**. Once dismissed or snoozed, subsequent identical occurrences **must not** re-toast.
- **Persistent fault promotion:** Once a system fault hits **≥ 3 consecutive failures** (or lasts **> 2 minutes**), stop using transient toasts entirely. Surface **one persistent, collapsible status banner / health pill** showing duration, failure count, and direct actions (`Inspect`, `Ack for team`, `Mute 1h`, `Retry`). Do not alert on failure #1 unless it is tagged as a zero-tolerance critical endpoint.

### 3.3 Milestone Re-Alerting (No Fixed 60-Second Repeats)
An ongoing, unacknowledged fault re-notifies **only** on material change:
- **Severity escalation** (e.g., degraded / `429` → full outage / `503` or DNS failure)
- **Scope expansion** (additional endpoints affected or failure rate crosses a higher tier)
- **Duration milestones (unacked P0 only):** 15 min → 1 hour → 4 hours (never every 60s)

### 3.4 Flap Guard (Hysteresis) & Recovery
- Require **5 consecutive successes or 10 minutes healthy** before marking a `dedup_key` as `resolved`.
- If the error recurs within the cooldown window, reopen the **same** drawer record and increment `flap_count` (e.g., `Down again · 3 flaps in 20m`) instead of spawning a new alert.
- On confirmed recovery: mark the drawer row `Resolved`, clear the banner (optionally showing a passive 8s `Recovered` state), and send **1 recovery email only if** an outage email was previously sent.

---

## 4. Batching & Coalescing Rules

*Fixes: busy tickets firing a ping per reply and 60+ popup/email spikes.*

### 4.1 Per-Entity Coalescing (Trailing-Edge Debounce + Max-Wait Cap)
- **Ticket replies (same `ticket_id`):** Wait **60–90 seconds** after the latest reply, capped at **3 minutes max-wait** from the first unread reply so fast threads never stall indefinitely.
  - Output: 1 collapsed notification: `Billing API timeout (#4821) — 8 new replies (Maya, Devon, +1)`.
- **Metadata/field edits:** **30-second** window summarizing all mutations into one line (`Priority → High, +2 tags, assigned to you`).
- **Priority promotion inside a batch:** A batch inherits the **highest tier** of its contained events. If 7 routine replies arrive plus 1 `@you` mention, the existing batch upgrades to **P1**, displays the `@` badge, and uses the **mention text** as the preview snippet.

### 4.2 Global Rate Caps & Automatic Burst Mode
- **In-app toasts:** Maximum **1 visible toast** at a time (hidden queue max 2). Additional arrivals collapse into a single summary toast: `+7 more updates — View in drawer`. Never stack multiple vertical toasts.
- **Desktop push:** Maximum **3 non-P0 pushes per 10 minutes** per user. Overflow merges into a single rollup push (`12 updates across 5 tickets`).
- **Burst mode trigger:** If a user receives **≥ 10 raw events in 5 minutes**, automatically switch P1/P2 desktop pushes to **5-minute rollup intervals** and show a quiet header indicator in the drawer: `High volume — batching non-urgent alerts`. Auto-exit after 10 calm minutes (< 3 events / 5 min).

### 4.3 Email Batching & Unread Grace Period
- **Zero synchronous 1:1 emails** for replies or recurring webhook errors.
- **Cancel-on-read grace timer:** Hold email dispatch for **15 minutes** (P1) or **60 minutes / scheduled digest** (P2). If the user opens/reads the item in MarrowDesk or replies anywhere before the timer expires, **cancel the email job**.
- **Threading & ceilings:**
  - Group multiple replies on the same ticket into **1 email** (up to 5 message snippets, highest-signal/mention first, plus `View full thread` CTA).
  - Use deterministic `Subject` + `In-Reply-To` / `References` headers keyed to `ticket_id` or `incident_id` so inbox clients thread updates cleanly.
  - During spikes, merge cross-ticket notifications into **1 digest email** grouped by `Critical / Needs You / Watching`.
  - Hard ceilings: max **1 webhook-outage email per `dedup_key` per hour** (unless escalated) and max **1 digest email per 30 minutes**.

---

## 5. Suppression Rules

*Fixes: desktop pushes firing for the ticket currently open in front of the engineer.*

### 5.1 Active-Context (Foreground Presence) Suppression
Track presence via lightweight heartbeat across clients: `tab_visible`, `window_focused`, `idle_ms`, `active_ticket_id`, and `device_id`.

- **Currently open & active ticket** (`active_ticket_id == event.ticket_id`, tab visible, window focused, `idle_ms < 120,000`):
  - Suppress **toast**, **desktop push**, **sound**, **email**, and **drawer unread increment**.
  - Append replies live in the thread. If the user is scrolled up reading history, **do not auto-scroll**; show a subtle inline pill (`3 new replies ↓`).
- **Cross-tab / cross-window coordination:** Share presence across tabs via `BroadcastChannel` / `SharedWorker` (and server-side for desktop app + browser). If *any* active, focused MarrowDesk surface has `#4821` open and active, suppress push pings for `#4821` across all tabs/windows.
- **Hidden / unfocused / idle fallback:** If the window is unfocused (e.g., engineer switched to terminal/IDE), minimized, or idle **> 2 minutes** (configurable: 2–5 min), the ticket is no longer actively read — allow eligible P0/P1 push through (still deduplicated and rate-capped).
- **Multi-device delay:** Suppress duplicate buzzes across desktop + mobile; hold secondary-device push for **2 minutes** when desktop was recently active, and cancel if read on desktop.

### 5.2 Actor, Stale-State & No-Op Suppression
- **Self-actions:** Never notify engineers for mutations performed by their own user account or personal API token (except self-scheduled reminders).
- **Re-check before dispatch:** Immediately before firing any coalesced push or delayed email, verify state. Drop the send if the ticket was closed, reassigned away, muted, or the webhook already recovered.
- **No-op / reverted edits:** Drop changes that revert to the original value inside the debounce window (`High → Low → High`).

### 5.3 Shifts, DND & Shared-Workspace Mute Semantics
- **Off-shift / working hours:** Suppress P1/P2 desktop pushes and real-time emails outside the engineer’s configured shift/rotation. Queue items silently in the drawer and offer a single return-to-shift summary.
- **DND / Focus Mode:** Presets for `30m`, `1h`, `End of shift`, and `Custom`. Only **explicit P0 pages / SLA breaches owned by the user** or a manual **`Notify anyway`** escalation may break through DND. Webhook retries and busy reply threads never pierce DND.
- **Channel-consistent mutes:** Muting a `dedup_key` or ticket suppresses toast, push, **and** email for that key until expiry or severity jump — never allow a muted alert to leak out via another channel.
- **Personal Mute vs. Team Acknowledge (critical for shared workspaces):**
  - `Mute for me` affects only the individual engineer’s notifications.
  - `Acknowledge / Silence for team` writes a shared, time-boxed audit state visible on the banner/drawer (`Silenced by @alex until 14:30 — investigating upstream 503`) so two engineers don’t hide an outage without shared visibility.

---

## 6. Notification-Drawer Design Rules

The drawer is the **durable, authoritative triage queue**. Dismissing a toast **never** marks a drawer item as read.

### 6.1 Bell Badge & Trigger
- Display the count of **unread grouped rows**, not raw events (e.g., 14 replies on 1 ticket = `1`, not `14`).
- Cap display at `99+`.
- Visually distinguish urgency: numeric badge counts **Needs Action (P0/P1)** only; unread **P2/P3** activity shows a subtle neutral dot when `Needs Action = 0` so low-priority spikes never masquerade as emergencies.

### 6.2 Information Architecture & Filters
- **Top tabs:**
  - **Needs Action (default):** Unread/active P0 & P1 items (assigned, `@mentions`, SLA risk, owned outages).
  - **All / Activity:** Everything above plus watched replies, field updates, and resolved alerts.
- **Quick filter chips:** `Unread`, `Incidents`, `Mentions`, `System`, `Muted`.
- **Burst-mode banner:** Appears at top of drawer only while rate caps are engaged, linking to `Tune alert rules`.

### 6.3 Grouping, Sorting & Scroll Stability
- **One row per logical entity** (`ticket_id` or `dedup_key`) — never flat chronological event spam.
- **Pinned top strip:** Active/unresolved P0 outages and SLA-at-risk alerts sit in a compact **Active System & P0** header strip (show up to 2 rows, collapse extras behind `+N active`).
- **Sort order below strip:** Descending by `last_actionable_at`, bucketed subtly under `Now`, `Today`, `Earlier`.
- **Freeze list order while open:** Do not shift or jump rows under the user’s cursor when new events arrive. Buffer incoming rows behind a top pill (`4 new updates — Show`).

### 6.4 Row Anatomy (Max 3 Compact Lines)
Each collapsed row contains:
1. **Primary line:** Type/severity icon (paired with label/shape, never color alone) + identifier & concise title + relative timestamp (`2m`, `14m`) + unread indicator.
2. **Aggregated summary line (1 line, truncated):** Who + count + highest-signal preview.
   - Replies: `Maya, Devon +2 · 8 replies — "@you can you verify the retry header?"`
   - Webhook alert: `Stripe Webhook (wh_842) · 47 failures · 45m · HTTP 503` (status pill: `Active` / `3 flaps` / `Recovered`)
3. **Metadata row (optional):** Queue/SLA chip (`SLA 12m`), status (`Escalated`), or numeric group pill (`8`).

- **Inline expand (accordion):** Clicking the chevron (or pressing `→`) expands the last 3–5 individual events in place (`Show earlier` for older items) without navigating away from the drawer.
- **Opening a row:** Deep-links directly to the **first unread reply / relevant log event**, not blindly to the top or bottom, and clears the whole batch atomically.

### 6.5 Actions, Keyboard Navigation & Accessibility
- **Per-row actions** (shown on hover/focus; accessible via keyboard & overflow menu):
  - `Mark read / unread` (`e` / `u`)
  - `Snooze` — `1h`, `Tomorrow 9am`, `Until next @mention` (`s`)
  - `Mute` (`m`) — ticket mute, or `Mute for me` vs `Ack for team` on system alerts
  - `Open` (`Enter` / row click)
- **Bulk & header actions:**
  - `Mark all read` scoped strictly to the **active tab/filter** (confirm if > 25 items; always show a **5-second Undo toast**).
  - `Clear resolved` archives resolved system alerts from view without deleting audit history.
  - Multi-select (`x` / checkbox) for bulk `Mark read` or `Snooze` during spike cleanup.
- **Keyboard shortcuts:** `Cmd/Ctrl+Shift+N` (or `g n`) toggle drawer · `j`/`k` navigate · `→`/`←` expand/collapse · `Enter` open · `e` mark read · `s` snooze · `m` mute · `Esc` close & restore focus to bell trigger.
- **ARIA & inclusive feedback:** Treat the drawer as a focus-managed dialog/panel. Toast container uses `aria-live="polite"` for rollups and `aria-live="assertive"` **only** for P0 critical alerts (never announce every retry). Pair color indicators with iconography and text status.

### 6.6 Bidirectional Read Sync & Lifecycle
- Reading a ticket in the workspace, replying by email, or acknowledging via Slack/integration clears the matching drawer row and badge across all open tabs/devices within **1–2 seconds**.
- **Explicit empty states:** Distinguish `All caught up — nothing needing action` from `No matches — 6 muted alerts hidden (Show)` so engineers know when filters are hiding live issues.
- **Retention:** Dim read items under `All` for 30 days (searchable); auto-collapse resolved system alerts after 24 hours.

---

## 7. Before / After Walkthrough

| Scenario | Before | After |
| :--- | :--- | :--- |
| **Webhook down, failing every 60s for 45m (45 errors)** | 45 toasts, 45 pushes, up to 45 emails | 0 alerts on failures #1–2; at #3, **1 banner + 1 drawer row + 1 toast** (1 push if unfocused). Failures #4–45 update the count in place. 1 email only if unacked > 10m; 1 recovery closure after 10m healthy. |
| **Busy ticket: 18 replies from 4 people in 12m** | 18 separate pings/toasts/emails | **1 grouped drawer row**; coalesced into **1–2 pushes max** (capped by burst mode); **0 emails** if read within 15m, otherwise **1 threaded digest email**. |
| **Engineer actively debugging Ticket #4821** | Desktop push pops over their work on every reply | **0 toasts, 0 pushes, 0 emails, 0 badge bumps.** Live replies appear inline (or `3 new replies ↓` pill if scrolled up). Pushes resume automatically if unfocused or idle > 2m. |
| **Spike day (60+ raw events in 2 hours)** | 60+ popups & inbox flood | Burst mode engages automatically: ≤ 1 visible toast at a time, ≤ 3 non-P0 pushes / 10m, ≤ 1 digest email / 30m, ~8–12 clean grouped drawer rows split by urgency. |

---

## 8. Configurable Threshold Defaults & Guardrails

Ship these values behind runtime config so they can be tuned after the first week of telemetry:

| Parameter | Default | Range | Notes |
| :--- | :--- | :--- | :--- |
| System alert fire threshold | 3 consecutive failures or 2 min | 1–5 failures | Allow `1` for zero-tolerance billing/auth hooks |
| Flap recovery cooldown | 10 min healthy (or 5 successes) | 5–30 min | Prevents down/up alert storms |
| P0 unacked milestone backoff | 15m → 1h → 4h | Configurable | Replaces fixed 60s repeat |
| Reply coalescing window | 90s trailing / 3m max-wait | 30s–5m | Caps starvation on active threads |
| Field-edit coalescing window | 30s | 15s–60s | Drops reverted no-ops |
| Max visible toasts | 1 (queue max 2 + rollup) | 1–2 | Never stack vertically |
| Non-P0 desktop push cap | 3 per 10 min / user | 1–5 | Overflow rolls up |
| Burst mode trigger / exit | ≥ 10 events / 5m → exit < 3 / 5m (10m hold) | Configurable | Switches P1/P2 push to 5m rollups |
| Active-view idle timeout | 2 min | 1–5 min | Past idle, entity counts as unfocused |
| Email cancel-on-read grace | 15m (P1) / 60m or digest (P2) | 5m–24h | Reading in-app cancels queued email |
| Outage / digest email ceiling | 1 / hr per `dedup_key`; 1 digest / 30m | Configurable | Escalations may bypass once |

### Verification & Success Metrics
- **Acceptance checks:** Cross-tab active suppression prevents push; page reload never re-fires a dismissed toast or resolved `dedup_key`; `@mention` upgrades an existing P2 batch to P1; `Mark all read` affects only the active tab and supports Undo; delayed email cancels cleanly when the thread is read before send time.
- **Primary metrics (target drop):** Popups/engineer/day, push pings/engineer/day, emails/engineer/day, action-taken rate per notification, browser-level notification-block rate.
- **Safety guardrails (must not regress):** P0 and SLA-breach time-to-acknowledge (TTAck), missed critical incident count (`0`).
