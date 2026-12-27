Below is the tightened replacement spec for all four items, written for Timberline Survey's field-inspection reality (intermittent signal, concurrent inspectors, read-only auditors, and assistive-technology users).

---

### 1. Offline mode
**Why the draft fails:** Signal drops are routine in field inspections. Locking the editor behind a blocking modal stops on-site work, hides the report, causes focus loss, and forces inspectors into external notes apps. "Reconnecting…" also omits whether existing edits are safe or queued.

**Replacement spec:**
- **Keep editing open.** Persist all field edits and staged attachments to durable client storage (e.g., IndexedDB) immediately; never block typing, reading, or navigation when connectivity drops.
- **Use a non-blocking status slot, debounced.** Reuse the header's save-status indicator instead of opening a modal. Debounce brief blips (e.g., 2–3 seconds) and confirm real failure (network error/timeout, not just `navigator.onLine`) so flaky connections don't flicker:
  - Server-acknowledged: `Saved`
  - Uploading / awaiting ACK: `Saving…` (or `Syncing N changes…` on reconnect)
  - Offline with durable local writes: persistent inline pill/banner — `Offline · Changes saved on this device` (include pending count, e.g., `12 pending`, and a `Retry now` action).
- **Disable only server-bound actions.** Actions that genuinely require the server (final submission/sign-off, emailing a PDF, live sharing, fetching uncached reports) show an inline disabled state explaining why (e.g., `Reconnect to submit report`).
- **Make presence honest.** Dim or hide live collaborator cursors while offline and mark presence stale (e.g., `Last updated 4m ago`) instead of leaving frozen cursors that look live.
- **Handle reconnect, conflicts, and auth loss cleanly:**
  - Auto-retry with exponential backoff + jitter; flip back to `Saved` only after server ACK (not merely on the `online` event).
  - Merge at the field/section level (or CRDT/OT for rich text). If two inspectors changed the same structured field incompatibly (e.g., `Pass` vs `Fail`), keep both values and flag the field inline with author and timestamp (`Your offline edit` vs `Updated by <Name> at <Time>`) for review — never silently overwrite either edit.
  - If the auth session expired while offline, preserve the local queue and show a non-destructive prompt (`Sign in to sync 12 changes`), then flush automatically after re-auth.
- **Surface local storage failure immediately.** If local persistence fails (full quota, blocked/private storage), show a persistent warning right away: `Offline — changes can't be saved on this device. Stay on this page until you reconnect.`

---

### 2. Closing the tab
**Why the draft fails:** "Edits autosave" is not guaranteed at the instant a tab closes. Debounced keystrokes, in-flight uploads, failed local writes, or expired sessions can all be lost silently if close is never guarded. Also, mobile browsers frequently kill background tabs without firing `beforeunload`, so prompting alone is not a durability strategy.

**Replacement spec:**
- **Flush proactively before relying on prompts.** On `visibilitychange` (`hidden`) and `pagehide`, immediately commit debounced field edits to durable local storage and attempt a keepalive flush (`fetch(..., { keepalive: true })` or `sendBeacon`) for small server payloads.
- **Prompt strictly by durability state (no always-prompt, no never-prompt):**
  - **Clean & server-synced** (all edits ACKed, no active uploads, no unsubmitted dialogs): **No prompt.** Close silently.
  - **At-risk data** (dirty debounce buffer not yet written locally, failed local storage write, active photo/attachment upload that cannot survive tab close, or an open unsubmitted modal draft): **Trigger the browser's native `beforeunload` prompt.** (Do not depend on custom prompt text; browsers ignore it. On in-app route changes, flush first and only show a custom dialog if data would actually be dropped, naming the risk with concrete actions like `Keep waiting` and `Leave anyway`.)
  - **Durably queued offline** (confirmed written to IndexedDB, awaiting server sync):
    - On signed-in, persistent devices: allow close without nagging *if* the status bar already reflects `Saved on this device · Not yet synced`, and scope the queue by user + report ID so reopening resumes sync automatically (`Resumed 4 unsynced changes from 2:14 PM`).
    - On shared/kiosk/incognito sessions (or if storage is ephemeral): trigger `beforeunload` so field data isn't stranded or wiped on close.
    - Never log out a user silently with unsynced local changes; warn first with counts and options to wait/export/discard.

---

### 3. Auditor permissions
**Why the draft fails:** Showing live edit controls to view-only auditors invites wasted work and breaks trust when Save fails. Raw HTTP copy (`403 Forbidden: You lack edit permission.`) exposes jargon, blames the user, and omits a path forward. Layout stability never requires deceptive interactive controls.

**Replacement spec:**
- **Communicate read-only access upfront while keeping layout stable.**
  - Keep the same toolbar rail height/footprint so the canvas doesn't shift between roles, but replace edit controls with a calm read-only bar displaying `View only` (optionally `View only · Auditor access`) alongside only permitted actions (e.g., `Export PDF`, `Print`, `Comments`, `View history`, `Copy link`).
  - If the workspace supports it, offer one secondary action: `Request edit access` (or show who can grant it).
  - Render report fields as static readable text (still selectable, copyable, and keyboard/screen-reader navigable at full body contrast — not low-contrast dimmed inputs). Do not render a live `Save` button. If a role has mixed permissions (e.g., can add auditor notes but cannot change readings), visually and programmatically separate editable review fields from locked inspection fields.
- **Keep server-side authorization strict, and translate 403s into plain language.**
  - The API still enforces edit permissions on every mutation and rejects unauthorized writes.
  - **Mid-session downgrade / offline queue flush after revoke:** Transition immediately to read-only mode, preserve the auditor's unapplied local edits so work isn't lost, and display: `Your access changed to view only, so this edit wasn't saved. You can copy or download your changes below.` with `Copy changes`, `Request edit access`, and `Reload report`.
  - **Fallback unauthorized write (no local downgrade context):** `You don't have permission to edit this report. Ask the report owner for edit access if you need to make changes.` Keep technical details (like request IDs or HTTP codes) out of primary copy; optionally tuck a reference ID under an expandable `Details` link for support.

---

### 4. Screen-reader updates
**Why the draft fails:** `aria-live="assertive"` interrupts whatever the screen reader is speaking. Streaming every remote cursor move and keystroke turns the editor into an unusable wall of noise, drowning out field labels, values, and validation messages.

**Replacement spec:**
- **Never stream remote cursors or per-keystroke edits into any `aria-live` region.** Mark decorative visual collaborator carets/tags `aria-hidden="true"` so virtual-cursor reading doesn't stumble over collaborator names mid-sentence.
- **Make presence pull-based, not push-based.** Provide an accessible **Collaborators** disclosure/button in the header showing active inspectors and their current section (e.g., `"2 other inspectors viewing: Maria Rivera in Roof Moisture, Sam Chen in Electrical Panel"`), plus an inspectable, keyboard-navigable **Recent changes** log with author, field, timestamp, and jump-to-field link.
- **Use `aria-live="polite"` only for throttled, meaningful milestones:**
  - Connection and sync transitions (debounced): `"Offline. Changes are saved on this device."`, `"All changes synced."`
  - Coalesced, committed section/field updates — never character-by-character, batched over a quiet window (e.g., 5–15s): `"Maria Rivera updated Roof Moisture."` Suppress in large sessions where constant churn would overwhelm, and skip join/leave chatter above a small threshold (e.g., >5 viewers).
  - Add a persistent per-user preference (e.g., `Announcements: Important only` [default] / `Section updates` / `Off`) and keep keyboard focus, caret position, and scroll offset strictly anchored when remote edits land elsewhere in the report.
- **Reserve `aria-live="assertive"` / `role="alert"` strictly for urgent, actionable risks** (announced once per event, never repeated per keystroke):
  - Local storage failure while offline.
  - Mid-session permission loss or expired session blocking saves.
  - Direct conflict on the **exact field currently focused** (e.g., `"Conflict: Sam Chen just changed this field. Review before saving."`), preserving the user's draft input.

---

### Quick QA acceptance checks
- Airplane mode toggled mid-entry lets the inspector keep typing, shows the non-blocking offline status pill, and merges/flags a conflicting remote edit on reconnect without silently losing either value.
- Killing the tab while `Saved` produces zero prompt; closing during an active photo upload or failed local write triggers the native `beforeunload` prompt; reopening after an offline queue resumes syncing only for the matching user account.
- Signing in as an auditor displays `View only` with no live `Save` button, keeps full readable contrast and zero toolbar height shift, and downgrading an active editor mid-session shows plain-language recovery with copy/download of unsent edits (no raw `403 Forbidden`).
- With two collaborators typing simultaneously, NVDA/VoiceOver reads zero per-keystroke or cursor announcements, keeps focus anchored, and announces only debounced status changes, user-opted section summaries, or urgent conflicts/storage failures.
