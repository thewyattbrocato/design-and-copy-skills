This spec is already sound — leave the core routing alone. It keeps routine saves quiet, persists failed-save errors without losing edits, uses a single non-blocking Undo snackbar with hover/focus pause and a recovery filter, reserves one non-promo global banner for billing failure, and separates mandatory security/billing notices instead of rendering disabled toggles.

It only needs **three targeted refinements** before engineering builds it (ordered by user harm):

1. **Accessibility, focus safety, and live regions (fixes silent failures and keyboard disruption):**
   - Pre-mount two empty live-region containers in the app shell on initial load (`role="status"` / `aria-live="polite"` and `role="alert"` / `aria-live="assertive"`, both with `aria-atomic="true"`). Conditionally mounting a live region when an event fires drops announcements in screen readers.
   - Never call `.focus()` on banners or snackbars, keep routine saves silent in both containers, announce the billing banner once on initial appearance (not on every route change), and pair severity colors with an icon and explicit text.
2. **Explicit timing, keyboard Undo, and actionable preference defaults (removes WCAG 2.2.1 and handoff gaps):**
   - Spell out the archive snackbar's timer policy (persist until acted on/dismissed/navigated/superseded, *or* auto-dismiss after an **8–10 s starting value** paused on hover, focus, and hidden tab), plus `Esc` dismissal and `Cmd/Ctrl+Z` (outside active text inputs) or an inline Undo fallback.
   - Replace vague "quiet defaults" with explicit per-cell defaults (labeled as starting values to confirm), and define what surface **In-app** actually renders in (especially for *Weekly summary*, which normally only needs Email unless the app has an activity feed). Do not add a disabled toggle for mandatory notices, and do not bolt on a bell inbox or push/quiet-hours settings yet.
3. **Banner priority, deduplication, and stale-state sync (prevents conflicting UI states and retry spam):**
   - Define single-slot global banner priority (`data safety/outage` → `billing failure` → `degraded capability/maintenance`), holding lower-priority notices behind the active banner or behind a compact `"1 other notice"` link.
   - Update the existing failed-save banner with an attempt count and latest timestamp on repeated failures instead of stacking alerts, clear or replace the stale `"Saved"` indicator while edits are unsaved/failing, and deduplicate repeated billing-retry notices per billing event.

---

### Polished notification behavior spec (Pinecone Ledger)

**Scope note:** Pinecone Ledger only uses In-app and Email right now, so this spec intentionally omits mobile push, SMS, quiet hours, and a bell-icon inbox.

#### 1. Line-item edits (routine save)
- **Surface:** Passive inline state next to the invoice title (no toast, banner, or email).
- **Behavior:** Save quietly in the background. Clear `"Saved"` (or switch to `"Saving…"` / unsaved state) while edits are in flight or failing, and restore `"Saved"` only after the server confirms the save.
- **Live region:** Silent on routine saves (do not announce in `status` or `alert`).

#### 2. Failed save
- **Surface:** Persistent inline error banner at the top of the invoice editor, with icon + text (not color alone) explaining what failed and a **Retry** button. Keep all unsaved edits intact.
- **Persistence:** Never auto-dismiss. Clear automatically only once a save succeeds (or if the user explicitly discards changes).
- **Deduplication:** On repeated autosave or Retry failures for the same invoice, update the existing banner in place with the attempt count and latest failure time rather than stacking banners or firing duplicate alerts.
- **Focus & live region:** Never move keyboard focus to the banner. Announce once in the pre-mounted `role="alert"` (`aria-live="assertive"`) container when entering the failed state (and again only if failure state changes after a manual Retry).

#### 3. Archive invoice
- **Surface:** Single-slot, non-blocking bottom snackbar (e.g., `"Invoice #1042 archived"` + **Undo** button + dismiss button). Never stack snackbars.
- **Timing (pick one before build):**
  - *Safest default:* Persist until the user clicks **Undo**, dismisses (`Esc` or close), navigates away, or triggers a newer snackbar.
  - *If auto-dismiss is required:* **8–10 s starting value** to test; pause the countdown whenever the pointer hovers over the snackbar, keyboard focus enters it, or the browser tab is hidden.
- **Rapid archives:** Replace the current snackbar (or coalesce into `"N invoices archived"` if Undo is scoped to the batch); every archived invoice stays recoverable from the **Archived** filter for **a month** *(placeholder — see follow-up note)*.
- **Keyboard & focus:** Never call `.focus()` on the snackbar. Support `Esc` to dismiss and `Cmd/Ctrl+Z` to trigger Undo whenever focus is not inside a text input (or provide an inline Undo placeholder where the row was removed).
- **Live region:** Announce in the pre-mounted `role="status"` (`aria-live="polite"`) container.

#### 4. Billing failure
- **Surface:** One global top banner inside a landmark/region above `<main>`, shown across all pages until the payment method is updated. Use icon + text (not color alone). Marketing promos, feature announcements, and upsells never occupy this slot.
- **Single-slot priority:** Render at most one global banner at a time in this order: (1) data safety / outage, (2) billing failure, (3) degraded capability / maintenance. Lower-priority active notices wait behind the top banner or collapse into a single compact `"1 other notice"` link.
- **Deduplication & persistence:** Key by billing incident so repeated renewal retries update the existing notice instead of emitting new banners or duplicate emails. Non-dismissible while unresolved (or, if session-dismissible, resurface on next reload until resolved).
- **Focus & live region:** Never steal focus on render or navigation. Announce once in the pre-mounted `role="alert"` container on initial appearance, not on every route change.

#### 5. Notification preferences
Two human-readable groups across **In-app** and **Email** (starting values below — confirm before launch):

| Category | In-app *(define target surface — e.g., Invoices status/activity)* | Email |
|---|---|---|
| **Payment & overdue alerts** | On *(starting value)* | On for overdue / failed payment; confirm if paid receipts default Off |
| **Weekly summary** | Off or N/A *(no inbox specified — confirm)* | Off *(opt-in starting value)* |

- **Mandatory notices:** Keep security and billing notices in a separate, plain non-interactive note outside the table (no greyed-out fake toggles): *"Account security and billing notices are always sent to your account email so you don't lose access."* Never put promos or product tips in this bucket.

#### 6. Cross-cutting accessibility shell
- Pre-mount two empty containers on initial app shell load and never conditionally unmount them:
  - `<div role="status" aria-live="polite" aria-atomic="true">` — archive confirmations and non-urgent status changes.
  - `<div role="alert" aria-live="assertive" aria-atomic="true">` — failed saves and initial billing-failure alerts.
- Update container text content cleanly (clearing/replacing between repeated identical messages) without putting interactive buttons inside the live-region-only wrapper, so screen readers do not double-announce text and controls.

---

- Confirm the exact `"a month"` archive retention policy (calendar month vs. 30 days, and whether expired invoices are hard-deleted or simply hidden from default views) before engineering implements purge logic.
- Revisit quiet hours (with explicit timezone) and a lightweight inbox only if Pinecone Ledger later adds mobile push, SMS, or multi-user activity.
