Below is a quick summary of the gaps fixed, followed by a copy-paste-ready spec for engineering and the few product calls to confirm before build.

---

### What needed fixing

- **Line-item edits:** Missing debounce/flush triggers, intermediate indicator states (otherwise the UI can keep showing `"Saved"` while edits are dirty or failing), concurrency/stale-tab protection, and explicit `aria-live="off"` implementation guidance.
- **Failed save:** An inline banner at the *top* scrolls out of view on long invoices; `"Retry"` doesn't work for validation, auth, or conflict errors; missing leave-page protection and definition of `"intact"` (in-memory vs. local draft recovery); missing rule against re-spamming `role="alert"` on every keystroke.
- **Archive invoice:** `"any timer"` had no duration, resume rule, or hidden-tab handling; `"a month"` is ambiguous (28–31 days) and silent on what happens *after* day 30 (a major accounting/tax risk for issued invoices); missing Undo failure, archive failure, bulk-archive, untitled-draft, and route-transition rules. Also explicitly notes the tradeoff that replace-not-stack drops one-click Undo for the prior invoice.
- **Billing failure:** `"across pages"` would leak onto client-facing invoice links, auth screens, and printed/PDF invoices; `"until the payment method is updated"` would clear the banner even if the replacement card also fails or is still pending; missing team-role gating (non-admins hitting a 403 link) and a bug where `role="alert"` on a persistent banner re-announces on every route change.
- **Preferences:** `"starting with quiet defaults"` had no concrete booleans for engineering; no delivery surface is defined for `In-app`; `"Payment & overdue alerts"` can easily be confused with Pinecone Ledger's own subscription billing; missing empty-summary suppression, instant-save/error behavior, migration safety for existing users, accessible toggle labels, and unsubscribe rules.
- **Cross-cutting:** Added a single surface-priority matrix so the five rules agree on stacking, coexistence, and accessibility.

---

### Polished Notification Behavior Spec — Pinecone Ledger

#### 0. Surface hierarchy & coexistence

| Event type | Surface | Auto-dismiss? | Dismissible? | Screen-reader behavior |
| --- | --- | --- | --- | --- |
| Routine autosave | Inline title-adjacent indicator | No (updates in place) | N/A | Silent (`aria-live="off"`) |
| Recoverable action (archive) | App-shell bottom snackbar | Yes (8 s; pausable) | Yes (`Esc` when focused) | `role="status"` (`aria-live="polite"`) once on open |
| Failed save | Sticky inline banner inside editor + `"Not saved"` indicator | **Never** | No (clears on save success) | `role="alert"` once per transition |
| Account billing failure | Global top banner (app shell only) | **Never** | No (clears on verified resolution) | Static `role="region"`; announce once per session/transition |
| Optional updates (payments, overdue, summary) | In-app quiet inbox (badge only) + Email | N/A | User-managed | No interrupting alerts |
| Security & subscription billing | Mandatory transactional email (+ global banner for failed billing) | N/A | **No** | N/A |

- Global top banner sits above app chrome; inline editor error banner sticks inside the editor header below app chrome. Both may appear simultaneously without suppressing each other.
- Snackbars never replace inline editor banners or global banners, and vice versa.

---

#### 1. Line-item edits (Autosave)

- **Trigger & flush:** Debounce background saves **800 ms** after the last edit *(adjustable constant)*. Flush immediately on line-item blur, explicit add/remove row actions, and route navigation.
- **Indicator states** (placed next to the invoice title; never a toast or popup):
  - Clean / just opened: `Saved` (or `Saved at <time>`)
  - Dirty / waiting for debounce: `Unsaved changes`
  - Request in flight: `Saving…`
  - Latest edit persisted: `Saved`
  - Save failed or offline: `Not saved` (never continue showing `Saved` after a failure)
- **Concurrency:** Sequence/version requests (`updated_at` or `version`). Out-of-order older responses must never flip `Unsaved changes` / `Saving…` / `Not saved` back to `Saved` or revert newer local input. If another tab or user updated the invoice first, return a conflict (409) instead of silently overwriting.
- **Accessibility:** Keep the status indicator `aria-live="off"`. Stay completely silent on routine saves; announce **only** on save failure (see §2).
- **Navigation guard:** While state is `Unsaved changes`, `Saving…`, or `Not saved`, prompt with a confirmation dialog on in-app navigation and `beforeunload` on tab close/reload.
- **Scope note:** Confirm whether autosave applies to Drafts only or also Sent/Paid invoices (see Open Decisions).

---

#### 2. Failed save

- **Placement:** Render one persistent inline error banner **sticky at the top of the invoice editor viewport** (so it stays visible while scrolled down to later line items). Also set the title indicator to `Not saved`. Never steal keyboard focus from the active field when the banner appears.
- **Never auto-dismiss.** Do not render a dismiss `×` button while edits remain unsaved. Clear the banner automatically **only** once the latest edited state saves successfully (via Retry, a subsequent autosave, or reconnecting).
- **Error-specific messaging & actions** (never display raw HTTP codes or stack traces in primary copy):
  - **Network / timeout / 5xx (retryable):** `"Couldn't save changes because the connection dropped. Your edits are still here."` + **`Retry`** button.
  - **Offline (`navigator.onLine === false`):** `"You're offline. Changes can't be saved until you reconnect. Your edits are still here."` + **`Retry`** button (also auto-retry once when the `online` event fires).
  - **Validation error (400/422):** `"Couldn't save changes. Fix the highlighted fields to save."` Scroll/link to the first invalid field; do **not** show a futile `Retry` button.
  - **Session expired (401):** `"Your session expired. Sign in again to save your edits."` + **`Sign in`** action that re-authenticates in a modal or new tab without reloading the editor or losing edits.
  - **Version conflict (409):** `"This invoice was updated elsewhere. Your edits haven't been saved."` + **`Review latest`** (confirm before discarding unsaved edits).
  - **Forbidden / locked / deleted (403/404):** Explain the specific reason and disable further autosave attempts (allow copying values out).
- **Retry behavior:** While retrying, switch button label to `Retrying…` and disable to prevent duplicate requests. If Retry succeeds and the banner disappears, move focus to a predictable target (the invoice status region or last-edited field, never `<body>`).
- **Deduplication & announcements:** Update the single banner in place rather than stacking. Trigger `role="alert"` once on transition from healthy → failed, when the error category changes, or when a user-triggered Retry fails — **not** on every subsequent keystroke.
- **Edits intact:** Keep all unsaved edits in memory (minimum) and protect with the §1 navigation guard. *(See Open Decisions if crash/refresh recovery via local storage is also required.)*

---

#### 3. Archive invoice

- **Trigger & optimistic rollback:** Show the snackbar only after initiating archive. If the archive request fails, restore the invoice to the list in its prior state and show a persistent/actionable error (`"Couldn't archive Invoice #<number>."` + **`Retry`**) — never report it as archived.
- **Single non-blocking snackbar** (mounted at the app-shell level so it survives route transitions, e.g., archiving from inside the invoice editor and returning to the list):
  - Copy template: `"Invoice #<number> archived"` (e.g., `"Invoice #1042 archived"`). For untitled drafts without a number: `"Draft invoice archived"`. For bulk archive: `"<count> invoices archived"`.
  - Action: **`Undo`** button.
  - Container uses `pointer-events: none` (snackbar itself `auto`) so clicks pass through to the page, positioned bottom-center or bottom-left clear of pagination, FABs, and `env(safe-area-inset-bottom)`.
- **Timer rules:**
  - Auto-dismiss after **8 seconds** *(single configurable constant)*.
  - Pause while **any** of the following is true: pointer hovering the snackbar, focus inside the snackbar, or tab hidden (`document.visibilitychange`).
  - Resume only when `!hovered && !focused && !hidden`. If fewer than **2 seconds** remain on resume, reset to 2 seconds so it doesn't vanish on an accidental mouse slip.
  - Respect `prefers-reduced-motion` (no slide/countdown animations beyond simple fade/static bar).
- **Replace, don't stack:** Archiving another invoice replaces the current archive snackbar and resets the full **8-second** timer for the new invoice. *(Accepted tradeoff: one-click Undo only covers the latest archive/batch; earlier invoices remain recoverable in the **Archived** filter.)*
- **Undo behavior:**
  - Clicking `Undo` disables the button (`Undoing…`), restores the invoice (or entire batch) to its **exact previous status** (e.g., Draft, Sent, Paid — never hardcoded to Draft), and returns it to its prior list/view if applicable.
  - On success: replace briefly with `"Invoice #<number> restored"` (4 s, no button) or restore silently with a polite `aria-live` announcement.
  - On failure: keep an error message with **`Retry`** and a link to the **Archived** filter (`"Couldn't restore Invoice #<number>. Try again or restore it from Archived."`).
- **Accessibility:** Never steal focus when the snackbar opens. Announce message once via `role="status"` / `aria-live="polite"`. Provide a documented keyboard way to focus the active snackbar (e.g., `F6` region jump or shortcut) so keyboard users can reach `Undo` without tabbing through the whole table; `Escape` dismisses when focused.
- **Recovery window:** Keep archived invoices recoverable from the **Archived** filter for **30 days** (`30 × 24 hours` from `archived_at`, stored in UTC). Do **not** implement automatic hard deletion after day 30 until retention rules are signed off (see Open Decisions).

---

#### 4. Billing failure (Account subscription)

- **Scope & exclusions:**
  - Show on **authenticated app-shell pages only**.
  - **Never** display on public/client-facing invoice links, client portal pages, auth/login screens, `@media print` views, or exported PDFs.
- **Role gating:**
  - **Account owners / billing admins:** Actionable banner with link to Billing Settings. Example: `"We couldn't process your subscription payment. Update your payment method to avoid service interruption."` (Append `"by <date>"` only when a real grace-period cutoff exists.) Primary action: **`Update payment method`**. Suppress duplicate button/link (or show inline card status) when already on the Billing Settings page.
  - **Non-admin members:** Non-blocking informational variant with **no** dead-end link to a restricted page: `"There's a billing issue with this account. Ask an account owner to update the payment method."`
- **Resolution & persistence:**
  - One persistent banner, **non-dismissible** (no close button), driven by server-side subscription state (synced on load, tab focus, and payment webhook/response — not client-only `localStorage`).
  - **Do not clear merely because a card form was submitted.** Clear only when the billing state is verified resolved (charge succeeded / status back to `active` or `trialing`).
  - If payment verification/ACH/3DS is pending, switch copy to a neutral pending state: `"Your updated payment method is processing. This banner will clear once payment succeeds."`
- **Slot governance:** This top global banner slot is **reserved exclusively for critical account/system alerts** (e.g., account security lock, billing failure, critical outage/maintenance). Marketing promos, feature launches, and upsells are **never** rendered in this slot and must never push down or replace a billing failure banner. Show at most one global system banner at a time (`security/suspension > billing failure > maintenance`).
- **Accessibility:** Use `role="region" aria-label="Billing alert"` for the persistent banner (do **not** use `role="alert"` directly on a component that remounts on route changes, or screen readers will re-read it on every click). Trigger a one-time `role="alert"` announcement only on initial session load or when state transitions into failure.

---

#### 5. Notification preferences

- **Structure:** Two groups across two channels (**In-app** and **Email**), with a clear distinction from account subscription billing:
  - **Payment & overdue alerts** — *Client invoice payments received, partial payments, and overdue client invoices (not your Pinecone Ledger subscription).*
  - **Weekly summary** — *Weekly digest of invoice activity sent Monday at 08:00 account local time.*
- **Default state** *(applies to newly created accounts only; migrations must never overwrite existing users' saved preferences)*:

| Group | In-app | Email |
| --- | --- | --- |
| Payment & overdue alerts | **On** *(quiet badge/inbox only)* | **Off** |
| Weekly summary | **Off** | **Off** |

- **Channel semantics:**
  - **In-app:** Quiet notification inbox/bell with unread badge only — never popups, snackbars, or the global banner slot. *(Confirm inbox scope under Open Decisions; do not ship dead toggles.)*
  - **Overdue dedupe:** Fire once when a client invoice transitions into overdue (no repeated daily spam).
  - **Empty-summary suppression:** Skip the Weekly summary if there was zero invoice/payment activity that week.
  - **Browser push:** Never prompt for browser push notification permissions on signup or silently enable them.
- **Saving & error handling:** Toggles apply immediately (no separate Save button needed). Use optimistic UI with rollback and an inline error (`"Couldn't save preference. Please try again."`) if the API call fails.
- **Scope & recipient:** Store preferences per user (in multi-user workspaces). Display the target email address next to the Email column (and flag unverified/bounced emails inline).
- **Accessibility:** Each toggle carries an explicit combined label (`"Payment & overdue alerts — Email"`, etc.), keyboard operability, and visible focus ring.
- **Mandatory notices (separate read-only callout):** Render **outside** the toggle matrix as plain readable text with normal text contrast — **not** as disabled/greyed-out toggles:
  > *"Security and billing notices (such as new sign-in alerts, password or 2FA changes, subscription receipts, and failed account payments) are always sent and can't be turned off. Marketing emails are never included here."*
- **Unsubscribe behavior:** Optional emails (Weekly summary, Payment & overdue alerts) include one-click unsubscribe (`List-Unsubscribe` header) that toggles off **only** that group's Email setting and links back to Preferences. Mandatory security and billing emails exclude opt-out links.

---

### Open decisions to confirm before engineering starts

1. **Editing Sent / Paid invoices:** Does quiet autosave apply to **Drafts only**, or also Sent/Paid invoices (which usually require explicit Save + Resend or lock after payment)?
2. **Post-30-day archive behavior:** At day 30, should drafts auto-delete while Sent/Paid/Canceled invoices move to read-only historical records (for tax/bookkeeping compliance)? Also confirm **which invoice statuses** are archivable (e.g., can an unpaid Sent invoice be archived, and does archiving pause client reminders/payment links?).
3. **Refresh/crash recovery on failed save:** Is in-memory preservation + `beforeunload` warning sufficient, or should engineering also persist unsaved edits in `localStorage`/IndexedDB?
4. **In-app inbox existence:** Does Pinecone Ledger already have (or plan to ship in this milestone) a bell/notification inbox for the two `In-app` preference toggles?
5. **`Payment & overdue alerts → Email` default:** Confirm `Off` (strictly honoring "quiet defaults") vs. `On` if missing client payments is a higher risk than inbox noise.
6. **Billing grace period:** Confirm exact grace-period duration/consequence copy (e.g., when sending pauses) before locking the banner text.
7. **Auto-retry count:** Confirm whether transient save errors should attempt 1–2 silent backoff retries before showing the §2 banner, or show the banner immediately on the first failed save.
