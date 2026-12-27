The core instincts in your draft are solid (quiet autosaves, non-dismissible error/billing banners, undoable archiving, no promos in the billing slot, quiet preference defaults). What's missing are the states, edge cases, timing/accessibility rules, and exact defaults engineering will otherwise have to guess.

---

### What needed fixing

1. **Line-item edits:** Only `"Saved"` is specified—missing `Unsaved`, `Saving…`, `Failed`, and `Offline` states, debounce/flush rules (especially before clicking **Send**, **PDF**, or navigating away), out-of-order response protection, and what happens on Retry success (screen readers need one polite confirmation after a manual retry).
2. **Failed save:** Needs distinct handling for retryable failures (network/5xx) vs. non-retryable ones (validation, `401` expired session, `409` conflict), Retry loading/double-submit handling, sticky visibility when scrolled down long invoices, no dismiss `×`, and a rule against overlapping retries or sending stale data.
3. **Archive invoice:** `"any timer"` leaves duration undefined; `"for a month"` is ambiguous (28–31 days) and doesn't say what happens after expiry (risky to hard-delete sent/paid financial records); replacing a snackbar silently drops one-click Undo for the previous invoice; misses failure rollback, unnumbered drafts, route-change persistence, and stopping overdue alerts on archived invoices.
4. **Billing failure:** Updating a card doesn't guarantee payment succeeded—the banner should clear only once billing is resolved. Also missing CTA, behavior on the Billing page itself, exclusion from print/PDF/client-facing invoice links, role visibility, precedence if another system banner fires, and preventing `role="alert"` from re-announcing on every SPA navigation.
5. **Preferences:** `"quiet defaults"` isn't an exact boolean matrix; doesn't define where In-app alerts live, which events are grouped, Weekly summary schedule/empty-skip, instant-save vs. Save button, unverified-email handling, email unsubscribe sync, unique accessible names, or separation from *client-facing* invoice emails. Also worth questioning whether **Weekly summary** needs an **In-app** toggle at all.

---

### Polished Notification Behavior Spec — Pinecone Ledger

#### 1. Line-item edits (background autosave)
- **Trigger & flush:** Debounce saves **600 ms** after the last edit. Flush immediately on field blur, tab hide, and **before** any **Send**, **Preview/Export PDF**, or **Archive** action (block those actions if the flush fails).
- **Status indicator (inline next to invoice title):**

  | State | Label | Assistive tech |
  | --- | --- | --- |
  | Clean / persisted | `Saved` | Silent (no live region) |
  | Local edits pending debounce | `Unsaved changes` | Silent |
  | Request in flight | `Saving…` | Silent |
  | Offline | `Offline — not saved` | Announce once on entry |
  | Save failed | `Not saved` | Handled by inline banner (below) |
  | Field validation error | `Needs attention` | Inline field error text |

- **Race conditions:** Track a client revision number; only switch to `Saved` when the response confirms the latest revision. Serialize writes (or cancel superseded requests) so an older slow response can never mark newer edits `Saved`.
- **Leaving with unsaved/failed edits:** Trigger the browser `beforeunload` prompt and an in-app confirmation modal on route navigation. *(Specify draft persistence in Open Decisions #4.)*
- **Routine saves stay silent.** Only announce: (a) initial transition into failure, and (b) success after a manual **Retry** (`role="status"`, polite: `"Changes saved"`).

#### 2. Failed save (persistent inline editor banner)
- **Placement & persistence:** Single inline banner at the top of the invoice editor. If the user scrolls past it on a long invoice, keep a compact `Not saved — Retry` indicator visible in the sticky invoice header. **No close (`×`) button** and **never auto-dismisses**. Never steal keyboard focus from the active input.
- **Deduplication:** Update the existing banner in place if more edits fail—never stack multiple banners.
- **Failure handling by cause (keep all unsaved edits intact in every case):**
  - **Network / timeout / `5xx`:** Copy: `"Couldn't save your changes. Your edits are still here."` + **Retry** button. Pause repeated background autosaves after a failure; resume on next manual Retry (or next edit with backoff).
  - **Validation (`400` / `422`):** Do **not** show a Retry button. Highlight invalid line-item field(s) inline and summarize what to fix in the banner.
  - **Session expired (`401`):** Show `"Your session expired. Sign in again to save your edits."` with a **Sign in** action (re-auth without reloading/losing edits).
  - **Conflict (`409`) or deleted invoice (`404`):** Do **not** offer Retry. Explain that the invoice changed elsewhere or was removed, and offer **Reload** (plus a way to copy unsaved text if practical).
  - No raw HTTP codes or stack traces in primary copy (optional muted reference ID for support).
- **Retry button behavior:**
  - Shows `Retrying…` and prevents double-submit while in flight; suppresses concurrent autosaves.
  - **On success:** Dismiss the banner, switch title status to `Saved`, and politely announce `"Changes saved"` once.
  - **On failure:** Keep banner open, update secondary timestamp (`"Last tried 2:14 PM"`), and re-announce the failure once.
- **Guardrail:** Disable or intercept **Send invoice** and **Finalize/Export PDF** while status is `Unsaved changes`, `Saving…`, `Offline`, or `Not saved` so stale invoices never go to clients.
- **Accessibility:** Announce with `role="alert"` once on initial transition to failed (and once per failed manual Retry)—do not re-announce on subsequent background typing.

#### 3. Archive invoice (bottom snackbar + recovery)
- **Trigger & copy:** Archive immediately in the UI (or on confirm—see failure handling). Show one non-blocking bottom snackbar rendered in the **app shell** (survives route changes if archived from inside the invoice editor).
  - Numbered invoice: `"Invoice #{invoiceNumber} archived"` + **Undo** button + dismiss (`×`).
  - Unnumbered draft: `"Draft archived"` + **Undo** button + dismiss (`×`).
  - Batch archive (if supported in v1): `"{count} invoices archived"` + **Undo** restores the full batch.
- **Timing & pause rules:**
  - Auto-dismiss after **8 seconds** (generous for a recovery action).
  - Pause the countdown while hovered, while focus is inside the snackbar, or while the tab is hidden. On exit, resume with remaining time (**minimum 3 seconds** so it doesn't vanish instantaneously).
  - Escape closes the snackbar only when focus is inside it. Never steal focus when appearing.
- **Single-slot replacement:** Only one snackbar at a time. Archiving another invoice replaces the previous snackbar and resets the timer to 8s. Explicitly note in the Archived view that all archived invoices—including replaced ones—remain recoverable via **Archived → Restore**.
- **Failure & Undo behavior:**
  - If the **archive request fails**: roll back the invoice row and replace the snackbar with a persistent error notice + **Retry** (never leave `"Invoice #1042 archived"` showing).
  - Clicking **Undo**: restores the invoice to its previous status and list position, dismisses the snackbar, and politely announces `"Invoice #{invoiceNumber} restored"`. If Undo fails, keep a persistent error notice with **Retry** and a link to **Archived**.
  - Archiving from inside an editor with unsaved/failed changes flushes first (or prompts if save fails).
- **Recovery window & side effects:**
  - Keep archived invoices recoverable from the **Archived** filter with a one-click **Restore** action for **30 days** (`UTC`, measured from `archived_at`). *(Post-30-day behavior must be confirmed—see Open Decisions #1.)*
  - Archived invoices **stop triggering** overdue alerts and scheduled payment reminders.
- **Accessibility:** `role="status"`, `aria-live="polite"`, announced once when shown (never announce timer ticks).

#### 4. Billing failure (global top banner)
- **Trigger & clearing condition:** Appears when an account subscription/billing charge fails. **Not user-dismissible** (no `×`). Clears **only when the billing issue is resolved** (charge succeeds or no active failure remains)—not merely when the payment form is submitted. While a retry is processing, update the banner to a processing state (`"Retrying payment…"`).
- **Copy & CTA:**
  - Plain-language message naming the failed payment method (e.g., `"We couldn't charge your card ending in 4242. Update your payment method to keep your account current."`) + **Update payment method** button linking to Billing settings. Add a deadline (`"by {date}"`) only if a real grace period applies.
  - When already on the Billing settings page, keep the banner text for status clarity but hide/disable the redundant navigation CTA.
- **Placement, exclusions & governance:**
  - Renders in normal document flow above the app header across all authenticated workspace pages (no overlap with sticky headers or layout clipping).
  - **Never render** on: print views (`@media print`), exported PDFs, login/auth pages, or public client-facing invoice links.
  - **Role visibility (if multi-user):** Account owners / billing admins see the CTA; non-billing members see read-only copy directing them to an account owner (no link that hits a `403`).
  - **Slot rule:** Max **1** global top banner at a time. Priority order: `Security / Account suspended` > `Billing failure` > `System outage / maintenance`. Marketing promos, upsells, feature announcements, and surveys are **never** placed in the global alert banner slot.
- **Accessibility:** Announce with `role="alert"` once when the failure first enters the session. On subsequent SPA page transitions, render as `role="region"` with `aria-label="Billing alert"` so it stays discoverable without re-interrupting every route change.

#### 5. Notification preferences
- **Structure & default matrix (per user; quiet defaults):**

  | Group | Events included | In-app | Email |
  | --- | --- | --- | --- |
  | **Payment & overdue alerts** | Invoice paid, client payment failed, invoice enters overdue (once—not daily; exclude noisy "viewed" events) | **On** *(confirm #3)* | **Off** *(confirm #3)* |
  | **Weekly summary** | Digest of sent/paid/overdue totals; Mon 9:00 AM account timezone; **skip when empty** | **Off** *(or Email-only; confirm #3)* | **Off** |

- **In-app channel definition:** Appears in the in-app notification bell/inbox with a subtle unread indicator—never as unsolicited pop-up snackbars or global banners.
- **Required notices (separate, non-toggleable plain text):** Display below the grid as informational text—**do not** render fake disabled/locked toggle switches. Example:
  > *Security and billing notices (password resets, sign-in alerts, receipts, plan changes, and failed subscription payments) are always sent by email. Active billing failures also appear as a top banner inside Pinecone Ledger.*
- **Client-facing note:** Clarify in one line that emails sent to your *customers* (invoices, client reminders) are controlled per invoice/in Invoice Settings, not on this page.
- **Save behavior & accessibility:**
  - Instant-apply per toggle with optimistic update, inline quiet `"Saved"` status (same pattern as §1), and rollback + persistent inline error if a toggle save fails.
  - Every toggle gets a unique accessible name combining group + channel (e.g., `"Payment & overdue alerts — Email"`).
- **Email hygiene:**
  - If the user's email is unverified or bouncing, show an inline warning and disable Email toggles with a **Verify email** link.
  - All toggleable emails include one-click `Unsubscribe` (`List-Unsubscribe`) that sets the matching Email toggle to `Off` without affecting required security/billing notices.

---

### Cross-cutting rules for engineering

- **Coexistence:** Up to 1 global top banner + 1 inline editor error banner + 1 bottom snackbar may exist simultaneously without overlapping one another or blocking primary actions.
- **Motion:** Respect `prefers-reduced-motion` (replace slide/bounce transitions with instant state change or subtle opacity).
- **Focus:** Background saves, async errors, snackbars, and global banners never steal keyboard focus.
- **Copy:** Plain language only; no raw error codes or internal jargon in primary text. Always handle unnumbered drafts cleanly instead of assuming `#{invoiceNumber}` exists.

---

### Open decisions to confirm before build

1. **What happens at day 30 for archived invoices?** Hard-deleting *sent/paid* invoices can create accounting/tax risk. Confirm whether day 30 permanently deletes all archived invoices, deletes **drafts only**, or simply moves them out of a "Recently archived" view while retaining records.
2. **Archiving active (Sent / Overdue) invoices:** Confirm whether archiving disables the client's public payment link, or only pauses internal alerts/reminders.
3. **Preferences defaults & Weekly summary In-app toggle:** Confirm the starting values for `Payment & overdue alerts` (In-app `On` / Email `Off` above is quiet, though some invoicing apps default Email `On` because getting paid is high-signal), and confirm whether `Weekly summary` should be **Email-only** (removing the In-app cell).
4. **Draft persistence across browser reload:** Confirm whether unsaved edits live in memory only (with `beforeunload` warning) or also back up to `localStorage` until saved.
5. **v1 scope assumptions:** Confirm single-user vs. team roles (billing banner permissions), single-invoice vs. bulk archive, and whether concurrent-tab `409` handling is in v1.
