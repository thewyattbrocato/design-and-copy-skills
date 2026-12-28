Your draft has the right product instincts—quiet routine saves, persistent failures, single-slot snackbars with Undo, no marketing in the billing slot, and non-toggleable mandatory notices. Below is what needed tightening before engineering handoff, followed by the polished spec.

---

## Key fixes made

- **Line-item edits:** Added the full save state machine (never leaving a stale `Saved` badge next to a failure), debounce/flush timing, out-of-order write protection, navigation guard, validation vs. transport distinction, and a single polite recovery announcement so screen-reader users know `Retry` worked.
- **Failed save:** Clarified that "never auto-dismiss" means *never on a timer* (it clears on resolution), kept it visible on long invoices without stealing focus from an active input, and replaced a blanket `Retry` button with error-specific actions (network/5xx vs. offline vs. 409 conflict vs. expired session vs. validation vs. locked invoice). Flagged draft persistence honesty across refresh.
- **Archive invoice:** Replaced "a month" with **30 calendar days**, flagged the tax/audit hazard of hard-deleting finalized invoices at day 30, added exact snackbar timing (**10 s**) with resume grace buffer, manual dismiss, `Escape`, route persistence, and coalesced rapid archives so single-slot replacement doesn't silently strip `Undo` from the previous invoice. Added `Undo` failure handling and exact prior-status restoration.
- **Billing failure:** Added the missing `Update payment method` CTA and role-gated read-only variant, fixed the dismissal trigger (*settled payment*, not merely *updated card*), excluded client-facing/print/PDF/auth routes, prevented `role="alert"` from re-announcing on every route change, and defined global-slot priority order.
- **Preferences:** Replaced vague "quiet defaults" with an explicit 2×2 matrix, defined what **In-app** means (passive feed/bell, never toasts or banners), added email verification/empty-digest/unsubscribe-sync rules, specified instant-apply saves with rollback, banned fake disabled toggles in the Security & Billing note, and separated owner alerts from client-facing invoice emails.

---

## Pinecone Ledger — Notification Behavior Spec

### Surface & priority rules

| Surface | Used for | Max visible | Dismissal | Live region / ARIA | Never used for |
| --- | --- | --- | --- | --- | --- |
| **Global top banner** | Critical account/system states (billing failure, suspension, mandatory security, outage) | 1 (highest priority wins) | Only when resolved | `role="alert"` once on appearance/transition; static `role="region"` on subsequent routes | Marketing, upsells, feature announcements, NPS, routine errors |
| **Inline editor banner** | View-scoped save/sync failures or conflicts | 1 per editor | On resolution (never on a timer) | `role="alert"` on failure transition; polite recovery once resolved | Routine saves, global billing issues |
| **Header status text** | Ambient save state next to invoice title | 1 | State-driven | None on routine saves; `role="status"` once on failure recovery | Actionable errors alone |
| **Bottom snackbar** | Reversible user-initiated confirmations (`Archive`) | 1 (replace/coalesce) | 10 s idle timer, `×`, or `Escape` | `role="status"` (`aria-atomic="true"`) | Errors requiring action, irreversible confirmations, ads |
| **In-app feed (bell)** | Non-urgent operational alerts (if enabled) | Feed list | User marks read / clears | Unread count label; no interrupting live announcements | Save status, billing failure CTA replacement |
| **Email** | Async opted-in alerts/digests + mandatory security/billing | — | One-click unsubscribe (non-mandatory only) | N/A | Routine edit saves |

**Cross-cutting baseline**
- Sync resolved states across open tabs on tab focus / visibility change (and live push if available) so a fixed error doesn't linger in another tab.
- Plain language only; no raw HTTP status codes or stack traces (unexpected 5xx errors may include a collapsible/discreet reference ID).
- Minimum WCAG contrast (4.5:1 text, 3:1 UI controls). Pair color with text or icon—never color alone. Respect `prefers-reduced-motion` on snackbar/banner transitions.

---

### 1. Line-item edits (Autosave status)

- **State machine** (text indicator beside invoice title, fixed min-width or right-aligned so switching labels does not shift layout):
  - `Unsaved changes` — edits made, debounce pending.
  - `Saving…` — request in flight.
  - `Saved` (optional timestamp on hover or subtle `Saved 2:14 PM`) — server confirmed latest revision.
  - `Offline — not saved` — no network; edits held in local state (see Section 2).
  - `Not saved` — latest save failed; always pairs with the Section 2 inline banner. **Never show a stale `Saved` label while a save error is active.**
- **Trigger & flush:** Debounce edits by ~1,000 ms after last input. Flush immediately on field blur (when dirty), before `Send`, `Export PDF`, `Print`, or `Download`, and warn via browser/in-app navigation guard if leaving with `Unsaved changes`, `Saving…`, or `Not saved`.
- **Concurrency & ordering:** Send a revision number / ETag (`If-Match`) or serialize PATCH requests so a slow older response can never overwrite newer edits or flip the indicator to `Saved` while newer edits remain dirty.
- **Validation vs. save failure:** Inline field errors (e.g., negative rate, invalid quantity) stay attached to the offending input, block saving that invalid revision, and explain the fix. Do not surface them as transient network failures.
- **Announcements:** Silent on routine `Unsaved` / `Saving…` / `Saved` transitions (no live-region chatter). Announce only:
  1. Failure transition (handled by Section 2's banner).
  2. One polite `role="status"` announcement (`"Changes saved"`) when recovering from a failed state.

---

### 2. Failed save (Inline editor banner)

- **Placement & visibility:** Persistent banner anchored at the top of the invoice editor workspace, **below** the global top banner slot (never replacing or colliding with it). Make it sticky within the editor scroll container (or mirror a compact `Not saved · View error` jump trigger in the sticky invoice header) so failures stay visible on long invoices.
- **Focus & live region:** Never steal focus from the field the user is editing. Announce via `role="alert"` once on transition into a failed state (throttle/deduplicate so queued failures don't fire back-to-back announcements).
- **Data integrity:** Keep all unsaved edits intact—including edits made *after* the failure began—until explicitly saved or discarded. Be honest about reload durability: if edits are in memory only, warn before refresh/navigation; if backed up to browser storage (`IndexedDB`/`localStorage`), clear the backup on successful save or sign-out.
- **Dismissal:** Never auto-dismiss on a timer. Clear automatically only when the save succeeds (or user reloads/discards changes).
- **Error-specific actions** (do not show a futile `Retry` for every failure):
  - **Transient (timeout, 429, 5xx):** `"Couldn't save your changes. Your edits are still here."` + **`Retry`** button. Optionally attempt 1–2 silent backoff retries; manual `Retry` always works. While retrying, show `Retrying…` and disable double-clicks. If a retry fails again, keep the banner open and update a quiet timestamp (e.g., `"Last attempt 2:15 PM"`) so the user knows the click ran.
  - **Offline:** `"You're offline. Changes aren't saved yet."` Auto-retry when connectivity returns; manual `Retry` optional.
  - **Edit conflict (409 — modified in another tab/by another user):** `"This invoice was updated elsewhere. Reload to avoid overwriting those changes."` + **`Reload latest`** (confirm before discarding local edits) and **`Copy edits`** (or compare view, if in scope). Do not offer blind `Retry`.
  - **Session expired (401):** `"Your session expired. Sign in again to save your edits."` + **`Sign in`** opening a modal or new tab so in-page edits aren't wiped by a redirect.
  - **Validation (400/422):** Summary message + link that focuses the first invalid field.
  - **Locked / deleted / forbidden (403/404):** Explain why saving is blocked (e.g., invoice was archived or sent, or permissions changed); no `Retry` button.

---

### 3. Archive invoice (Snackbar, Undo, and recovery)

- **Commit timing:** Soft-archive on the server immediately (sets `archived_at` and preserves prior invoice `status`). Do *not* delay the API call until the snackbar expires—closing the tab or switching devices must reflect the action immediately.
- **Surface & positioning:** Single non-blocking bottom snackbar rendered in the persistent app-shell portal (survives route navigation), with no backdrop/scrim, no automatic focus steal, `pointer-events: none` on the outer region (`pointer-events: auto` on the snackbar), and bottom spacing that clears fixed footers/pagination and `env(safe-area-inset-bottom)`.
- **Copy & controls:**
  - Single invoice: `Invoice {number} archived` (unnumbered draft: `Draft invoice archived`) · **`Undo`** · **`×`** (accessible label: `Dismiss`).
  - Bulk archive (selecting multiple rows): `{count} invoices archived` · **`Undo`** · **`×`** (never fire N snackbars).
  - Rapid consecutive archives while snackbar is visible: **replace, never stack**, coalescing into `{count} invoices archived` · **`Undo`** (restores the active batch) · **`×`**, and reset the timer. Once dismissed or expired, the batch resets.
  - Keep `Undo` strict and honest: show `Undo` only for actions that can be cleanly reversed.
- **Timer & keyboard controls:**
  - Auto-dismiss after **10 seconds** (long enough to read and act on `Undo`).
  - Pause timer on `pointerenter` or `focusin`. On `pointerleave` / `focusout`, resume with at least **3 seconds** remaining so the snackbar never vanishes the instant a pointer moves off.
  - Support `Escape` to dismiss when focus is inside the snackbar.
  - Announce updates politely (`role="status"`, `aria-atomic="true"`).
  - Provide a non-stealing way to reach `Undo` without losing list flow (keep archived items easily reachable in the `Archived` filter as the guaranteed keyboard/assistive fallback; optional `Cmd/Ctrl+Z` shortcut only when focus is not inside an editable input).
- **Undo behavior & failure:**
  - Restores each invoice's **exact prior status** (e.g., `Overdue` stays `Overdue`, never reset to `Draft`) and re-inserts it into the current view if it matches active filters.
  - Briefly update the snackbar (or announce politely) `"Invoice {number} restored"` (or `"{count} invoices restored"`), then auto-dismiss after 4 s (no Undo needed on restore).
  - If `Undo` fails: keep/show an error state with **`Retry`** and a link to **`View archived`**.
- **Recovery window:**
  - Retain archived invoices in the **`Archived` filter for 30 calendar days** (UTC, 720 hours from `archived_at`; display `"Recoverable until {date}"` on each archived row). Do not use ambiguous `"a month"`.
  - **Accounting safeguard (see Open Decision #1):** Default recommendation is to permanently delete only **archived Drafts** after 30 days; retain issued/sent/paid/voided invoices in read-only long-term archive for tax/audit compliance.
  - Clarify side effect in the Archive confirmation/tooltip if applicable: archiving pauses automated client overdue reminders (restored if unarchived).

---

### 4. Billing failure (Global top banner)

- **Slot & governance:** One persistent global banner at the top of the app shell, pushing content down (never overlapping navigation or sticky headers). Strictly reserved for account-blocking or critical operational notices; **marketing promos, upsells, and announcements are never permitted in this slot**.
- **Priority if multiple critical notices coexist** (max 1 visible): `Account suspended / mandatory security` > `Billing failure` > `Active outage / scheduled maintenance`.
- **Excluded routes:** Never show on login/signup, public client-facing invoice/payment links, email templates, print styles, or PDF exports.
- **Role-aware variants** (omit dead buttons for non-admins):
  - **Owner / Billing admin:** Short explanation of failure (plus grace-period/restriction date if applicable) + primary CTA **`Update payment method`** → Billing settings. On the Billing settings page itself, keep the concise failure reason visible but hide or soften the redundant CTA.
  - **Non-billing member:** `"Account payment failed. Ask your workspace owner to update billing."` (no button, no broken route).
- **Lifecycle (resolved on settled payment, not merely card edit):**
  1. **Failed / past due:** Persistent warning/error banner with `Update payment method`. If past due escalates toward suspension, update copy/severity in this **same single slot** (never stack a second banner).
  2. **Card updated, retry charge pending:** Switch to neutral/info state (`"Payment method updated — verifying your payment."`) until the charge succeeds or fails again.
  3. **Charge succeeded:** Remove banner globally (sync across open tabs) and show one brief non-blocking confirmation if the user is on the Billing page (`"Payment received — your account is current."`).
- **Dismissal & layout:** Non-dismissible while unresolved; wrap cleanly within ~2 lines on narrow mobile screens with no horizontal overflow.
- **Announcements:** Fire `role="alert"` **only** when the account transitions into failure or once per session on initial load. On subsequent route navigations, render as a static landmark (`role="region"` with `aria-label="Billing alert"`) so screen-reader users aren't interrupted on every click.

---

### 5. Notification preferences

- **Settings structure & default matrix** *(recommended concrete defaults—confirm in Open Decision #2)*:

| Group | Events included | In-app (bell/feed) | Email |
| --- | --- | --- | --- |
| **Payment & overdue alerts** | Client invoice paid, client payment failed, invoice became overdue | **On** | **Off** |
| **Weekly summary** | Weekly digest of revenue, outstanding, and overdue invoices | **Off** | **Off** |

- **Channel definitions:**
  - **In-app:** Passive notification bell/feed with subtle unread badge and mark-read / mark-all-read actions. **Never** fires interrupting toasts, modals, or the global top banner slot.
  - **Email:** Sent to the user's verified account email (if unverified, clearly label `"Verify your email to enable"` and prevent silent drops). Weekly summary sends Mondays at 08:00 in the workspace/user timezone and is **suppressed when there is zero activity and zero open/overdue invoices**.
  - **Unsubscribe sync:** Email footer one-click unsubscribe / `List-Unsubscribe` header turns off the matching Email toggle here—never affects mandatory security or billing notices.
- **Save behavior:** Instant-apply per toggle (optimistic update, silent on routine success—or subtle inline `"Saved"` caption matching Section 1). On failure, revert the toggle to its previous state, show an inline error beside that group, and offer `Retry`.
- **Accessibility:** Semantic grouped layout (`fieldset`/`legend` or labeled table grid) using `input[type="checkbox"]` or `role="switch"` with full unambiguous labels (e.g., `"Payment and overdue alerts, Email"`—never just `"Email"`).
- **Mandatory notices note:** Display in a separate plain-text informational block below the preferences matrix—**do not render disabled/greyed-out toggles**. List concrete examples (password/2FA/email changes, subscription payment failures, receipts, suspension warnings) and channels (`Email`, plus the global top banner for active billing failures).
- **Scope note:** Add one line clarifying that these settings control alerts **sent to you**—automated payment reminders sent **to your clients** are configured under Invoice/Reminder settings.

---

## Open decisions needed before build

1. **Post-30-day archive behavior:** Confirm whether **only Drafts** auto-delete after 30 days while issued/sent/paid/voided invoices move to immutable long-term archive (recommended for tax/audit compliance), or whether all archived invoices stay hidden/read-only indefinitely.
2. **Exact quiet defaults & Weekly summary In-app cell:** Confirm the 2×2 matrix above—specifically (a) whether `Payment & overdue alerts` should default `Email: Off` (quiet) or split urgent failures/overdue into their own `Email: On` toggle, and (b) if there is no weekly summary card in the notification feed, drop the `In-app` cell for `Weekly summary` instead of shipping a dead toggle.
3. **Multi-user roles:** Does Pinecone Ledger have non-billing roles today (triggering the read-only billing banner variant and per-user preference records), or is it strictly single-owner?
4. **Draft backup durability:** Should unsaved line-item edits stay in memory only (with navigation warning), or persist to `IndexedDB`/`localStorage` across refreshes and crashes?
5. **Archiving non-Draft invoices:** Can Sent, Partially Paid, or Unpaid invoices be archived directly, and does archiving pause scheduled client reminders?
6. **Billing grace period:** How many days between first failed charge and restricted/read-only mode (for banner escalation copy and dates)?
