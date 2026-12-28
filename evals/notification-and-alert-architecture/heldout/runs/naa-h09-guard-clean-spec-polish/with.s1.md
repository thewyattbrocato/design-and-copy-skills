The core architecture is already solid and kept intact: routine saves stay quiet, failed saves stay inline with edits preserved and no auto-dismiss, archiving uses one non-blocking replaceable snackbar with hover/focus pause and a recovery filter, billing failure uses a single promo-free global banner, and preferences group by human activity with a separate plain note for mandatory notices.

*Assumptions: Pinecone Ledger is a web app using In-app and Email channels only (no mobile push or SMS yet); multi-user roles and exact billing/retention policies are marked as placeholders to confirm.*

### Fixes applied (ranked by user harm)

1. **Accessibility & live-region safety (high):** Added pre-mounted dual ARIA live regions (`role="status"` vs `role="alert"`, both `aria-atomic="true"`), prohibited `.focus()` on banners/snackbars, prevented double-announcements and route-change re-alerts, and added keyboard reachability for Undo (`Cmd/Ctrl+Z`, `Esc`, close button, focus restoration).
2. **Unsaved edits, timing & recovery edge cases (high):** Specified inline save indicator states (`Saving…`, `Saved` + timestamp, `Not saved`) so a stale `"Saved"` label never masks a failed edit; replaced the ambiguous "any timer" wording with a safe default (no auto-dismiss, or 8–10 s starting value with hidden-tab pause too); flagged `"for a month"` to clarify calendar month vs. 30 days and post-expiry behavior; guarded permanent deletion behind a blocking `alertdialog`.
3. **Banner & snackbar collisions (medium):** Added the workspace-wide global banner priority stack (data safety/outage > billing > degraded/maintenance), expanded single-slot replacement across *all* snackbars (not just repeated archives), and defined rapid multi-archive coalescing.
4. **Alert fatigue & off-app billing delivery (medium):** Added fault-key deduplication for repeated failed saves and billing retries (count + latest timestamp instead of repeating alerts), immediate deduplicated email for billing failures, burst coalescing/volume ceiling, cooldowns, and active-context suppression.
5. **Actionable preference defaults & channel clarity (medium):** Replaced vague "quiet defaults" with an explicit cell-by-cell starting matrix, specified `Weekly summary` timezone/schedule and whether `In-app` applies to it, clarified the `In-app` surface (passive cues vs. optional bell inbox), noted instant-apply non-color toggles and one-click email unsubscribe, and stated when quiet hours would be required.

---

## Notification Behavior Spec — Pinecone Ledger

### 1. App-shell rules (all views)

- **Pre-mounted ARIA live regions:** Mount two empty, visually hidden containers once in the app shell on initial load (never conditionally mount when an event fires):
  - Polite: `role="status"` (`aria-live="polite"`, `aria-atomic="true"`) — reversible action confirmations, explicit retry success, filter/count updates.
  - Assertive: `role="alert"` (`aria-live="assertive"`, `aria-atomic="true"`) — urgent failures (failed save, newly active billing failure).
  - Never put `role="alert"` on routine confirmations. Keep visual interactive controls (`Undo`, `Retry`, `Close`) outside announcement-only containers so screen readers do not double-announce message text and buttons. Clear/update text cleanly so repeated identical faults still announce.
- **Focus safety:** Never call `.focus()` on a toast, snackbar, or non-blocking banner. Reserve moving and trapping focus strictly for blocking alert dialogs (`role="alertdialog"`, `aria-modal="true"`), returning focus to the trigger on close.
- **Non-color severity cues:** Pair every warning/error color with an icon and explicit text label (e.g., `Error`, `Billing issue`, `Warning`) with readable text and border contrast.
- **Single-slot snackbar (workspace-wide):** Render at most one snackbar at the bottom edge across the entire app — never stack vertically.
- **Single-slot global banner (workspace-wide):** Render at most one global banner above main content in priority order:
  1. **Data safety or outage** (edits cannot save, service unavailable)
  2. **Account or billing interruption** (failed payment, impending suspension)
  3. **Degraded capability or scheduled maintenance** (delayed feed, read-only window)
  - Lower-priority active notices wait behind the top banner (or roll into one compact `"1 other workspace notice"` link opening details).
  - **Marketing promos, feature announcements, and upsells never occupy this slot**; place them in dismissible in-context cards or a separate news/account area.

---

### 2. Event behavior & routing

| Event | Surface & scope | Persistence & timing | Channels & announcement | Recovery / actions |
|---|---|---|---|---|
| **Line-item edits (routine save)** | Passive inline indicator next to invoice title | States: `Saving…` → `Saved` (with timestamp / `"just now"`) → `Not saved` on failure. Never leave stale `Saved` visible after an edit or failure. | In-app only. Silent — do not write to either live region on routine saves. | None needed. |
| **Failed save (single invoice)** | Persistent inline error banner at top of invoice editor (never a vanishing toast) | Never auto-dismiss. Clears automatically only when a save succeeds (retry or next autosave). | In-app only. Announce via pre-mounted `role="alert"` (no `.focus()`). State what failed when known (e.g., offline, conflict, session expired — do not auto-retry indefinitely on auth/validation errors). | Keep all unsaved edits intact. Focusable `Retry` button in tab order. On manual `Retry` success: clear banner, show `Saved`, announce `"Changes saved"` via `role="status"`. If workspace is globally offline, show the Priority 1 global banner instead of per-request spam while still keeping edits and failed state locally. |
| **Archive invoice** *(and rapid multi-archive)* | One non-blocking bottom snackbar (e.g., `"Invoice #1042 archived"` — `#1042` is placeholder data) | **Recommended (Option A):** persist until `Undo`, `Close`/`Esc`, navigation away, or a newer snackbar replaces it.<br>**If auto-dismiss required (Option B):** `8–10 s` *(starting value to test, never 3 s)*; pause countdown on pointer hover, keyboard focus inside, **and** `document.visibilityState === "hidden"`. | In-app only. Announce via `role="status"` (never `role="alert"`, never `.focus()`). Suppress redundant toast if user is already viewing the `Archived` filter where the row updates live. | `Undo` button + `Close` button + `Esc` to dismiss. Support `Cmd/Ctrl+Z` when focus is not inside a text input handling native undo *(optional enhancement: inline `"Archived · Undo"` row placeholder or region focus shortcut so keyboard users skip tabbing the whole table)*. Restore focus cleanly (to restored row or prior element) when snackbar unmounts after `Undo`/`Close`. On rapid archives (`~2–3 s`, *starting value to test*), coalesce into `"N invoices archived · Undo"` if batch undo is supported; otherwise replace with the latest and keep earlier ones recoverable in `Archived`. Recoverable in `Archived` filter for **one month** *([Confirm: 30 calendar days vs. 1 calendar month, and post-expiry behavior])*. |
| **Permanent delete** *(if exposed)* | Blocking alert dialog (`role="alertdialog"`, `aria-modal="true"`) | Until explicit confirm/cancel. | Focus moves into dialog, traps, returns to trigger on close. | Name the invoice/scope and irreversible consequence before deleting. |
| **Billing failure** | One persistent global top banner across pages (Priority 2, below data safety/outage) | Non-dismissible until payment method is updated. Reappears if unresolved. | In-app banner + **immediate email** to billing/account owner (durable record). Announce via `role="alert"` **once** when the condition enters the session or escalates — do **not** re-announce on every page navigation. | `Update payment method` CTA for billing/admin roles *(non-admin roles: show read-only notice to contact workspace owner, confirm if roles exist)*. |
| **Payment & overdue alerts** | Per preference matrix below | Asynchronous / user-pulled. | Controlled by Preferences (default In-app only). | Deep-link directly to the relevant invoice. |
| **Weekly summary** | Scheduled digest email *(confirm if In-app applies)* | Scheduled once weekly at configured day/time in explicit user timezone *(placeholder default: Mon 09:00 local)*. | Controlled by Preferences (opt-in default). | Unsubscribe link in email footer maps directly to this category. |

---

### 3. Alert-fatigue & anti-spam controls

- **Deduplication (ongoing faults):** Key by `<fault-type>:<resource-id>`:
  - Failed saves: `save-failed:<invoice-id>` — update the single existing inline banner with attempt count and latest timestamp (e.g., `"Couldn't save changes · 3 attempts, last 1m ago"`). Never stack banners.
  - Billing failures: `billing-failure:<account-id>:<billing-period>` — update existing record/banner instead of sending fresh emails on every retry poll. Re-email only on a deliberate escalation/deadline schedule *([Placeholder: confirm retry/reminder cadence with billing provider])*.
- **Coalescing / burst grouping:** Hold low-to-medium payment/overdue email events in a short grouping window (`2–5 min`, *starting value to test*) and collapse multiple updates on the same invoice into one entry/summary. For bulk actions (e.g., batch exports or marking multiple invoices overdue), emit one summary instead of one alert per invoice.
- **Volume ceiling:** If one category spikes beyond `3–5` off-app emails in `10 min` *(starting value to test)*, fold remaining non-critical items into one summary email linking to the invoice list/inbox.
- **Active-context suppression:** When a user has the target invoice open and focused in an active tab, suppress floating toasts and redundant emails for live-rendered updates on that invoice.
- **Cooldown:** Deduplicate overdue alerts per invoice + overdue milestone *([Placeholder: confirm milestones])* so polling never repeats the same alert.

---

### 4. Notification preferences

**Grid & quiet starting defaults** (users opt *up* into more email; toggles instant-apply with a quiet inline confirmation and visible non-color on/off states + `aria-checked`):

| Category | In-app | Email | Notes |
|---|---|---|---|
| **Payment & overdue alerts** | **On** (grouped/deduplicated) | **Off** | Opt up to immediate or daily digest. *If overdue notices should email by default, split `Invoice paid` (quiet) from `Invoice overdue` (timely).* |
| **Weekly summary** | **Off** *(or omit column — dashboard already shows totals)* | **Off** | Opt-in digest; display delivery day, time, and active timezone (auto-detected + editable). Include one-click unsubscribe in emails. |
| **Product updates & tips** *(only if sent)* | **Off** | **Off** | Separate optional row; never bundled into operational or mandatory notices. |

- **Mandatory notices (separate plain text block — never fake disabled toggles):**
  > *"Account security and billing notices (such as password resets, unusual sign-in alerts, failed subscription payments, and legal terms changes) are always sent to your account email so you don't lose access."*
  - Strictly exclude product news, surveys, feature launches, and promos from this category.
- **Clarifying `In-app`:** Add a bell-icon inbox only if Pinecone Ledger has recurring asynchronous events worth reviewing later. Otherwise, map `In-app` to passive badges/filters on the Invoices list and dashboard. If you *do* ship an inbox drawer: provide `Unread` and `All` views, separate `Needs attention` above `Activity`, group repeated same-invoice rows with deep-links and relative timestamps (exact time on hover/focus), use a calm dot or capped count (`99+`), provide an honest `"You're caught up"` empty state, allow row-level read/unread + mute, and ensure **"Mark all read" never clears unresolved billing or overdue alerts**.
- **Quiet hours:** Not needed while channels are web In-app and Email only. Add a quiet-hours schedule (enabled toggle, start/end time, days, explicit auto-detected/editable timezone, deferral summary, and critical-only breakthrough rules) if mobile push, SMS, or urgent desktop alerts are added later.

---

- Confirm before engineering starts: whether `In-app` means passive Invoices-list cues or a bell inbox, and whether Archive uses Option A (no auto-dismiss) or Option B (`8–10 s` starting timer).
- Confirm the `"one month"` archive rule (`30 calendar days` vs. `1 calendar month` and post-expiry behavior), billing escalation cadence, and overdue alert milestones (all marked as placeholders above).
