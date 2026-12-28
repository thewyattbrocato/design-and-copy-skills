Here is a revised version of all four behaviors for the **Timberline Survey** collaboration spec.

---

### 1. Offline mode
- **Flaw:** Locking the editor behind a blocking modal breaks field work in low-signal sites, hides already-loaded reports, and disrupts input on brief coverage blips.
- **Fixed spec:**
  - **Stay editable offline (local-first):** Allow inspectors to read loaded reports, edit fields, and queue new notes/photos locally while offline. Persist queued operations in durable client storage (e.g., IndexedDB) so work survives refreshes and retries.
  - **Use a non-blocking status indicator, not a modal:** Debounce brief drops (e.g., 2–3 seconds) so flaky signal doesn't flicker. Show a persistent, low-noise banner or status chip that names where data lives:
    - *Brief drop / retrying:* `Reconnecting… changes saved on this device`
    - *Confirmed offline:* `Offline — changes saved on this device (3 pending sync)`
    - *Reconnecting:* `Syncing 3 changes…` → `All changes synced`
  - **Gate only truly online-only actions:** Keep local editing available, and disable or queue actions that require the server (e.g., final report sign-off/publish, share invites, live presence) with a clear reason (`Requires connection` or `Will send when back online`). Never simulate server success.
  - **Sync and resolve conflicts explicitly on reconnect:** Replay queued changes automatically in order. Merge non-overlapping edits cleanly; for true conflicts on the same field, keep both values, flag the field inline (e.g., `Conflict: 2 versions to review`), and let an editor choose — never silently overwrite offline work.

---

### 2. Closing the tab
- **Flaw:** Autosave is asynchronous and can lag, stay offline-queued, or fail (expired session, server error, quota full, active photo upload). Never prompting silently drops unpersisted work.
- **Fixed spec:**
  - **Prompt conditionally based on actual persistence state, not the presence of autosave:**
    - `All changes synced` (all edits and attachments confirmed on server): **close silently**, no prompt.
    - `Saving…` (in-flight request or debounce buffer), active attachment uploads, `Save failed`, or `Offline — pending sync`: **trigger `beforeunload`** to warn the user before leaving. *(Optional exception: only allow silent close while offline-queued on managed devices where durable non-ephemeral IndexedDB storage is verified and private browsing/quota errors are ruled out; even then, always prompt on unpersisted buffers, active uploads, storage failures, and server errors.)*
  - **Keep inline status visible before close:** Because modern browsers replace custom `beforeunload` text with a generic dialog, the in-page status badge must already show the exact reason (e.g., `3 changes haven't synced`, `Photo uploading…`, `Save failed — session expired`).
  - **Flush eagerly without relying on `beforeunload` alone:** Mobile OS kills and backgrounded tabs often skip `beforeunload`. Persist keystrokes eagerly (short debounce) and trigger a flush on `visibilitychange` / `pagehide`, then restore any unsynced local draft on reopen.

---

### 3. Auditor permissions
- **Flaw:** Rendering active Edit controls for a view-only role deceives users, wastes effort entering edits that cannot be saved, leaks raw HTTP errors (`403 Forbidden`), and gives no recovery path.
- **Fixed spec:**
  - **Show the user's real mode up front:** Display a clear **`View only`** badge in the report header (with an optional tooltip/note: `Auditors can view and export this report.`) and offer **`Request edit access`** only if the workflow supports it.
  - **Render fields read-only, not disabled or editable:** Present report content as selectable, copyable, searchable, high-contrast read-only text (`readonly` or static text — avoid low-contrast `disabled` styling across the whole report).
  - **Remove edit-only controls from the toolbar:** Hide Edit/Formatting/Save/Delete/Add-row controls that auditors cannot use. If you want consistent header/toolbar height for users who switch roles across reports, keep view-relevant tools in that bar (`Export PDF`, `Print`, `Search`, `History`, `Attachments`, and `Comment` if permitted) instead of fake-active edit buttons.
  - **Keep server-side `403` enforcement with a plain-language fallback:** If permissions change mid-session (or an old tab submits a stale edit), never show `"403 Forbidden"`. Switch the report to `View only`, keep the user's unsaved text visible/copyable so it isn't lost, and show:
    > `Your edit access was removed, so your last change wasn't saved. Copy your draft text or contact the inspection lead for access.`

---

### 4. Screen-reader updates
- **Flaw:** Streaming every remote cursor move and keystroke into `aria-live="assertive"` floods speech output, interrupts the blind inspector's own reading and typing, and makes the editor unusable.
- **Fixed spec:**
  - **Never announce remote keystrokes or live cursor moves** in any `aria-live` region (`assertive` or `polite`).
  - **Use `aria-live="polite"` only for throttled, meaningful state summaries** (coalesced per burst/interval so rapid activity produces one update):
    - Connectivity/sync transitions: `Offline — changes saved on this device`, `Back online — all changes synced`.
    - Completed section-level updates or conflicts affecting the current user: `Jordan updated Section 3: Electrical`, `Conflict in Roof Drainage — 2 versions to review`.
    - Same-field collisions only when the local user is focused in that field: `Jordan is also editing this field`.
    - Join/leave announcements only if enabled (off by default or heavily throttled so reconnect churn doesn't spam).
  - **Reserve `aria-live="assertive"` / `role="alert"` strictly for urgent, action-blocking errors** (announced once): e.g., `Session expired — sign in to save changes`, `Edit access removed — last change wasn't saved`, or failed final submission.
  - **Make presence pull-based instead of push-based:** Put collaborator locations in a focusable **`Active inspectors`** list/panel (e.g., `Jordan — Section 2: Foundation`) with an optional keyboard shortcut to announce current collaborators and sync status on demand. Expose passive section labels (e.g., `Also viewed by Jordan`) when a user navigates there rather than interrupting them.
  - **Preserve focus and offer quiet controls:** Remote edits must never move focus or jump the local user's caret. Provide a user setting to mute non-critical collaboration announcements.

---

### Save & sync state reference

| State | Inline status copy | Close tab | Screen-reader announcement |
|---|---|---|---|
| **Synced** | `All changes synced` | Silent | None (only polite once when recovering from offline/error) |
| **Saving / uploading** | `Saving…` / `Uploading photo (1/2)…` | Prompt (`beforeunload`) | None (avoid churn) |
| **Offline (queued locally)** | `Offline — changes saved on this device (N pending)` | Prompt (unless verified durable local-only policy applies) | `polite` once on transition |
| **Conflict** | `Conflict in [Field] — 2 versions to review` | Prompt until resolved or safely synced | `polite` summary once |
| **Save / auth / permission error** | Plain-language cause + next step (no raw HTTP code) | Prompt | `assertive` once |
