# MarrowDesk Notification & Alert-Fatigue Specification

**Goal:** Cut spike-day interruptions from 60+ popups/emails down to a small set of actionable notifications while preserving **zero data loss**—every event remains inspectable in the notification drawer or ticket timeline even when popups, pushes, and emails are suppressed.

---

## 1. Processing Pipeline & Severity Tiers

Process every event through one ordered pipeline so state updates never get dropped by suppression:

```text
Event In
  → 1. Normalize & assign dedup_key + severity (P0–P3)
  → 2. Stateful Dedup / Alert Upsert   (always updates drawer record & counts)
  → 3. Escalation & Flap Check         (did state materially change?)
  → 4. Per-Channel Suppression         (evaluated independently for toast / push / email)
  → 5. Coalescing & Batching           (debounce, max-wait, digest, email grace delay)
  → 6. Spike / Rate-Limit Gate         (burst summary + daily email cap)
  → 7. Emit + Audit Log                (decision + reason per user & channel)
```

### Severity-to-Channel Matrix (Default Policy)

| Tier | Examples | Drawer | Inline / Health Banner | In-App Toast | Desktop Push | Email |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **P0 — Critical** | Active outage, SLA breach `< 15m`, security alert | Pinned top | Persistent banner | Persistent (1 max) | Immediate (breaks DND/burst) | Immediate (0–60s grace if unacked) |
| **P1 — Actionable Alert** | `webhook-down`, failed sync, escalated ticket assigned to you | Pinned top | Scoped strip after 2nd hit | First hit only (deduped) | First hit + material escalation | After 5m grace if unacked/unread |
| **P2 — Collaboration** | Customer reply, `@mention`, assignment, status change | Chronological | Inline ticket pill | Batched (or off if focused) | Batched (suppressed if focused) | Threaded after 5m grace; or hourly digest |
| **P3 — Informational** | Watched ticket FYI, resolved notice, bot update | `All` tab only | None | Never | Never | Daily digest (or off) |

**Core rule:** Interrupt channels (toast, OS push, email) are **attention signals**; the drawer and health banner are the **state record**.

---

## 2. Deduplication Rules

*Fixes: the same `webhook-down` error firing a new toast every 60 seconds.*

### 2.1 Canonical `dedup_key` Schema

Exclude timestamps, retry counts, request IDs, and transient latency values from keys:

- **System / integration alert:** `{workspace_id}:{alert_class}:{integration_id}:{error_family}`
  - Example: `ws_9:webhook_down:stripe_billing:http_5xx`
  - Append `:{endpoint_id}` only when remediation differs per endpoint.
- **Ticket activity:** `{workspace_id}:ticket:{ticket_id}:{event_category}`
  - Separate categories (`reply`, `mention`, `assignment`, `status`) inside one drawer card keyed by `ticket:{ticket_id}` so a single ticket doesn't splinter into four competing rows.
- **Root-cause grouping:** If one alert (`webhook_down`) triggers downstream failures (e.g., 40 failed delivery jobs), attach children via `parent_dedup_key` and increment an `affected_count` field instead of firing child alerts.

### 2.2 Stateful Alert Lifecycle

Each `dedup_key` maps to a single live record moving through:

`OPEN` → `ACKNOWLEDGED` → `SNOOZED` → `RESOLVED` (with `FLAPPING` and `REOPENED` guards)

- **First occurrence (`T0`):** Create one alert record, emit at most one toast + push (per severity/suppression), increment badge by `1`.
- **Repeat occurrence while `OPEN` (e.g., every 60s):** **Never create a new toast, push, or email.** Update the existing record in place (`count++`, `last_seen_at`, `latest_sample_error`, `affected_count`).
- **Toast lifetime & promotion:** Cap in-app non-P0 toasts at **1 visible at a time** (2 max if P0 + P1 coexist). Repeating the same `dedup_key` updates the visible toast's count in place without resetting its auto-dismiss timer indefinitely. Once `count >= 2` or duration `>= 2 min`, stop toasting that key entirely and promote it to a single **scoped status strip** inside the workspace (`"Stripe webhook failing · 12 times since 14:02 · Retry | View incident"`).
- **Resolution hysteresis:** Require **3 consecutive healthy checks or 5 minutes healthy** (whichever is longer) before transitioning to `RESOLVED`.
- **Reopen cooldown (15 min):** If the same `dedup_key` fires within 15 minutes of `RESOLVED`, reopen the existing record (no fresh toast/email) and flag it as a flap.
- **Flap detection:** After **≥ 3 `OPEN ↔ RESOLVED` transitions in 30 minutes**, enter `FLAPPING` state—suppress repeat alert pings until the integration stays healthy for 30 consecutive minutes. Show a single calm `"Flapping (4x)"` badge in the banner and drawer.
- **Recovery notices:** Update the existing card to `Resolved` silently and clear the status strip. Do **not** fire a loud toast or email unless the engineer opted into *"Notify me on recovery"* for a P0/P1 alert they acknowledged.

### 2.3 Escalation Exception (When Silence Breaks)

A deduplicated `OPEN` alert may emit **one** update ping (updating the same drawer/OS card) only when a material boundary is crossed:

1. **Severity upgrade** (e.g., `P2 → P1` or `P1 → P0`).
2. **Impact threshold crossed** (e.g., `1 → 10` affected customers, or `10 → 100`).
3. **Unacknowledged duration milestone** (once at `15m`, `1h`, and `4h` while still `OPEN` and unacknowledged).
4. **New error family** on the same integration.

Each threshold fires **at most once** per alert episode.

---

## 3. Batching & Coalescing Rules

*Fixes: busy tickets pinging on every reply and 60+ emails/day during spikes.*

### 3.1 Per-Ticket Live Coalescing (Toasts & Desktop Push)

- **Debounce window:** `30s` from the latest reply (`60s` for low-priority internal notes; `10s` for direct `@mentions` or reassignments to you).
- **Max-wait cap:** `120s` from the first buffered reply so nonstop threads still notify rather than starving indefinitely.
- **Coalesced payload:** Emit one notification per ticket summarizing actors and count, deep-linking to the **first unread message** (not the bottom of the thread):
  - Example: `"#4821 Billing timeout — 4 new replies (Maya, Sam, +1): 'Logs attached…'"`
  - If a mention arrived inside the batch, promote the mention: `"Maya @mentioned you (+3 replies) in #4821"`.
- **Per-ticket push cooldown (`5 min`):** After one OS push fires for a ticket, fold subsequent replies into the **existing** OS notification using a deterministic replacement key (`tag` on Web Notifications, `thread-id`/`collapse-id` on native/APNs/FCM) with **silent update** (`renotify: false`, no repeated chime). Reset cooldown when the ticket is read or a new `@mention` occurs after 5 min.

### 3.2 Cross-Ticket Spike Mode (Burst Batching)

Trigger **Burst Mode** per user when **≥ 4 distinct notifications** qualify for toast/push within **60 seconds** (or **≥ 10 within 5 minutes**):

- Collapse queued non-P0 notifications into **one summary notification**:
  - `"7 new updates (2 webhook alerts, 5 ticket replies) — Open drawer"`
- Emit follow-up burst summaries no more often than once every **2 minutes**.
- **Carve-out:** `P0` alerts and SLA breaches `< 15m` with no owner bypass the summary and appear as their own item.
- **Exit:** Return to normal delivery after **2 consecutive minutes** with `< 2` events/min.

### 3.3 Email Batching, Grace Delay & Daily Budget

- **Presence-aware grace delay (cancel-on-read):** Hold queued alert emails before sending:
  - `P0` unacknowledged (no active session): `0–60s`
  - `P1` alert / `@mention` / direct assignment: `5 min`
  - `P2` customer reply on owned ticket: `5–10 min`
  - **Cancel automatically** if, before the timer fires, the engineer reads the message, opens the ticket in-app, acknowledges the alert, or the alert auto-resolves.
- **Strict threading & per-ticket cap:** Set `Message-ID`, `In-Reply-To`, and `References` consistently per ticket/alert episode. Send at most **1 batched email per ticket per 15 min** (`30 min` for watched-only tickets) containing all accrued replies in chronological order.
- **Scheduled digests:** Route `P3` and watched-only `P2` updates into a digest email (default: **hourly during working hours**; user-selectable `15m / 1h / daily / off`).
- **Hard daily email budget (circuit breaker):** Cap non-P0 individual/batched alert emails at **12/user/day** (default). Once hit, roll remaining `P1`/`P2` traffic into **30-minute digest emails** with a header line: *"Burst digest active (daily alert-email limit reached). Nothing has been dropped."* `P0` unacknowledged incidents stay outside this cap.
- **Self-action echo guard:** Never send a toast, push, or email to the user who triggered the event.

---

## 4. Suppression Rules

*Fixes: desktop push pings for the ticket currently open in front of the engineer.*

### 4.1 Precedence Order

Evaluate suppression top-to-bottom per channel (`toast`, `push`, `email`). Every suppressed delivery records a `suppression_reason` in the audit log.

1. **Explicit opt-out / mute** (per-ticket, per-rule, or channel preference — cannot silence workspace-locked P0 unless on-call handoff exists).
2. **Focus / DND / off-hours schedule** (with optional breakthrough for `P0` and direct `@mentions`).
3. **Active-view presence suppression** (details below).
4. **Already-handled / team ownership suppression** (see §4.3).
5. **Maintenance window / snooze** (time-bounded; requires expiry).
6. **Spike / burst cap / bot-loop filter** (see §4.4).

### 4.2 Active-Ticket Presence Suppression (Exact Rules)

For a ticket `T`, suppress **desktop push, toast, sound, and queued email** when **all** are true:

1. `T` is currently rendered in the active workspace route (or an open split pane).
2. The MarrowDesk window/tab is **visible** (`visibilityState === 'visible'`) **and** either:
   - The window **has OS focus** (`hasFocus() === true`), **or**
   - The user is **actively working** (global pointer/scroll/key activity in the last `60s`, for dual-monitor setups where the ticket is open beside logs/IDE).
3. The user is **not idle** (`< 2 min` since last user input; configurable up to `5 min`).

**Required edge cases:**

| Scenario | Toast / OS Push / Email | In-Ticket Behavior & Read State |
| :--- | :--- | :--- |
| Ticket open, focused, scrolled to bottom | Suppressed | Live-append reply; mark read after `1.5s` visible |
| Ticket open, focused, scrolled **up** reading history | Suppressed | Do **not** auto-scroll; show sticky `"2 new replies ↓"` pill; keep unread until scrolled into view |
| Ticket open in visible unfocused window (active on 2nd monitor) | Push/toast suppressed; **5m email timer runs only if unread** | Update subtle unread dot + inline pill; do **not** mark read until focused/interacted |
| Ticket open in **background tab / minimized / screen locked / idle ≥ 2m** | **Not suppressed** (deliver normally per batch rules) | Leave unread |
| Multi-tab: Ticket `T` focused in Tab A, dashboard open in Tab B | **Cross-tab lease** (`BroadcastChannel` + `15–30s` heartbeat) suppresses Tab B so it never pushes for `T` | Sync read state across tabs |

### 4.3 Shared-Workspace & Multi-Engineer Suppression

- **Live claim / acknowledge sync:** When Engineer A acknowledges `webhook-down` or claims/replies to an unassigned ticket, immediately update the card for Engineer B (`"Acknowledged by Maya · 2m ago"`) and **cancel Engineer B's pending (unsent) push/email timers** for that queue alert—unless Engineer B is the assignee or was `@mentioned`.
- **No silent erasure:** Engineer B can still see the acknowledged item in the drawer so handoffs remain visible.

### 4.4 Bots, Auto-Responders & Scoped Snoozes

- **Bot / loop filter:** Detect `Auto-Submitted`, OOO replies, bounce notices, and identical message-hash loops (≥ 3 identical payloads in 5 min); write to the ticket timeline and `All` tab with **zero toast, push, or email**.
- **Snooze scope must be explicit & expiring:** Presets `30m`, `2h`, `Until tomorrow 09:00`, `Until resolved` (no permanent mute for alerts without an explicit admin rule). Require choosing **"Just for me"** (personal) vs. **"For Support team (maintenance)"** (records owner, reason, and expiry; visible as a chip in the drawer).

---

## 5. Notification-Drawer Design Rules

The drawer is the **single durable inbox**—closing a toast or silencing push never loses information.

### 5.1 Information Architecture & Tabs

- **`Actionable` (default):** Open/unacked alerts, `@mentions`, assigned or SLA-risk tickets, and unread direct replies.
- **`All`:** Everything above plus resolved alerts, watched-only updates, bot messages, and **suppressed/batched entries** (tagged so engineers can verify nothing was silently lost).
- **Quick filter chips:** `Incidents` · `Tickets` · `Mentions` · `Unread` · `Suppressed`.
- **Pinned Active-Alerts Zone:** Keep `OPEN` / `FLAPPING` P0/P1 alerts pinned at the top of `Actionable` so 40 ticket replies can never bury an active outage. Show up to **3 pinned cards**; overflow collapses into a single `"N active incidents — View all"` row.

### 5.2 Grouping, Ordering & Visual Stability

- **One live card per `dedup_key` (alerts) or per `ticket_id` (tickets).** Never stack duplicate rows for repeat webhook retries or individual replies.
- Sort non-pinned items inside chronological buckets (`Just now`, `Today`, `Earlier`) by `last_actionable_at` descending.
- **No list jumping under the cursor:** Passive alert retry increments (`count: 14 → 15`) update the card **in place** without reordering the list. Only a new actionable event (new reply, `@mention`, severity upgrade, reopen) bumps a card—and if the drawer is open and hovered/focused, buffer reordering behind a `"3 updates"` pill.

### 5.3 Card Anatomy (Max 3 Inline Actions)

Every card shows:
1. **Severity / type indicator:** Icon + color (never color alone).
2. **Primary title:** Entity + concise state (`Webhook failing · Stripe billing` or `#4821 · Billing timeout`).
3. **Coalesced summary:**
   - Alert: `"14 failures since 14:02 · last HTTP 503 at 14:15"`
   - Ticket: `"4 replies · Maya, Sam, +1 — 'Logs attached…'"`
4. **Timestamps & status chips:** Relative `last_seen_at` + ongoing duration (`"13m ongoing"`, exact UTC/local on hover) and compact state chips (`Acked by Maya`, `Flapping`, `SLA 12m`, `Snoozed until 16:00`, or `Suppressed: viewing` in `All`).
5. **Inline actions** (overflow `⋯` holds secondary actions like `Mute rule` / `Copy dedup key`):
   - **Alert card:** `Acknowledge` · `Snooze ▾` · `Open incident`
   - **Ticket card:** `Open` (default click → jumps to first unread) · `Mark read` · `Mute ticket`

### 5.4 Badge Semantics & Safe Bulk Actions

- **Bell badge = unique actionable unread cards** (not raw events!).
  - *Example:* 1 webhook failing 30 times + 1 ticket with 15 replies = badge **`2`**, not **`45`**.
- Exclude snoozed, muted, and `All`-only FYI items from the numeric count (optional subtle hollow dot for background-only activity).
- Cap display at **`99+`**, surfacing an inline `"Clear resolved"` / `"Mark activity read"` action when exceeded.
- **Critical safety rule on `Mark all read`:** `Mark all read` clears unread **activity** items (replies, FYI, resolved notices), **never** silently acknowledges `OPEN` P0/P1 incidents. Offer a distinct, explicit `"Acknowledge selected"` action for alerts.

### 5.5 Resolution Hygiene, Undo & Accessibility

- **Resolved alerts:** Visually dim immediately, display `"Resolved · lasted 18m (14 failures)"`, and drop out of `Actionable` after **24 hours** (retained 30 days in `All` / search).
- **Undo:** `Mark all read`, `Snooze`, and `Mute ticket` show a **6s inline `Undo` bar** in the drawer footer (never spawn another popup toast).
- **Keyboard & screen readers:** `j/k` move, `Enter` open, `e` mark read / acknowledge, `s` snooze, `Esc` close. Never steal focus on live updates. Use `aria-live="polite"` only for batched/summary changes (never announce 60s retry ticks); reserve `aria-live="assertive"` strictly for P0.

---

## 6. Default Configuration Summary & Profiles

Expose **3 user presets** (`Balanced [default]`, `Focused`, `On-call`) rather than dozens of raw toggles, with per-ticket (`All replies / Mentions only / Mute`) and admin-owned alert-rule overrides.

| Setting | Recommended Default |
| :--- | :--- |
| Alert dedup key | `{workspace}:{class}:{integration}:{error_family}` |
| Repeat alert toast/push/email while `OPEN` | `0` (promote to strip after `2` hits or `2 min`) |
| Resolution hysteresis | `3` healthy checks or `5 min` (whichever is longer) |
| Reopen cooldown / flap threshold | `15 min` reopen · `≥ 3` flips in `30 min` → `FLAPPING` (quiet until `30 min` stable) |
| Ticket reply debounce / max-wait | `30s` / `120s` (`10s` for `@mention`/assignment; `60s` internal notes) |
| Per-ticket OS push cooldown | `5 min` (silent update via replacement `tag`) |
| Burst Mode trigger / summary cadence / exit | `≥ 4` in `60s` (or `≥ 10` in `5m`) → `1` summary / `2 min` → exit after `2 min` quiet |
| Email grace delay (cancel-on-read) | `0–60s` P0 · `5 min` P1/mention · `5–10 min` P2 owned |
| Email per-ticket cap / digest / daily cap | `1` per `15 min` (`30m` watched) · hourly digest · `12/day` non-P0 circuit breaker |
| Active-view idle timeout / cross-tab lease | `60s` unfocused-active / `2 min` idle · `15–30s` heartbeat |
| Badge count basis | Unique actionable unread cards (cap `99+`) |
| Resolved auto-archive / drawer retention | Leave `Actionable` after `24h` · retain `30d` in `All` |

---

## 7. Audit Logging & Verification Criteria

Log every per-channel routing decision with `{event_id, dedup_key, user_id, channel, decision: sent|batched|deduped|suppressed|cancelled_on_read, reason, batch_id, presence_state}` so engineers can answer *"why wasn't I pinged?"* directly from the ticket/alert inspector.

### Acceptance Scenarios

1. **`webhook-down` fires every 60s for 1 hour:** `1` live alert card, `1` initial toast (promoted to `1` status strip at hit #2), `0` repeat toasts/pushes/emails, badge `+1` (not `+60`), card shows `60 failures · 1h ongoing`.
2. **Busy ticket gets 20 replies in 10 minutes (not open):** `1` drawer card (`20 replies`), `≤ 2` coalesced OS pushes (silent updates during cooldown), `≤ 1` threaded email (`0` if read inside 5m grace), badge `+1` (not `+20`).
3. **Engineer has Ticket #4821 open & focused; 5 replies arrive:** `0` OS pushes, `0` toasts, `0` emails. Live-appended if at bottom, or sticky `"5 new replies ↓"` pill if scrolled up.
4. **Engineer leaves Ticket #4821 in a background tab while working in another app:** OS push **does** fire (coalesced once per debounce window) because the tab is hidden/unfocused.
5. **Two MarrowDesk tabs open (Ticket #4821 focused in Tab A, dashboard in Tab B):** `0` duplicate OS pushes from Tab B.
6. **Spike of 100 events (15 tickets + 3 webhooks) in 5 minutes:** Burst Mode engages cleanly, non-P0 emails stay capped under the daily budget (rolling into 30m digests), drawer remains pinned/stable with no list jumping, and any unacked `P0` outage still surfaces immediately.
7. **`Mark all read` during an active P1 `webhook-down`:** Unread replies clear, while the `OPEN` webhook alert remains pinned and unacknowledged.

If you'd like, I can translate this into a concise database/event schema or break down the rollout phases (e.g., dedup + presence lease first, email grace/digest next, drawer polish after) for MarrowDesk engineering.
