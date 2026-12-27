Here is the revised collaboration behavior spec for **Timberline Survey**. It fixes each flaw and resolves the draft’s internal contradiction between autosave (#2) and a manual **Save** button (#3).

| Area | Draft flaw | Fixed rule | Primary mechanism |
| :--- | :--- | :--- | :--- |
| **1. Offline mode** | Blocking modal locks editor on signal drop | Keep editing open offline; persist locally and queue sync | Durable local store (e.g., IndexedDB) + non-blocking status badge |
| **2. Closing the tab** | Never prompt on tab close | Prompt conditionally whenever closing would lose unpersisted/in-flight work | `visibilitychange`/`pagehide` flush + conditional `beforeunload` |
| **3. Auditor permissions** | Full edit toolbar; raw `403 Forbidden` on Save | Render a true read-only view; reserve plain-language lock/revoke handling for race conditions | Server-enforced RBAC + role-matched UI + preserved rejected drafts |
| **4. Screen-reader updates** | All remote cursors & keystrokes to `aria-live="assertive"` | Never stream cursors/keystrokes; separate on-demand presence, throttled `polite`, and rare `assertive` | Presence panel + coalesced `polite` region + `role="alert"` for urgent loss/lock |

---

### 1. Offline mode

**Why the draft fails:** For field inspectors working in basements, rural sites, or concrete structures, dropped signal is a normal operating state. Locking the editor behind a modal traps users mid-observation, hides reference data they were reading, steals focus, and risks lost findings during transient signal blips.

**Revised spec:**
- **Never block or modalize the editor when connectivity drops.** Keep reading, typing, checking items, and capturing notes/photos fully functional.
- **Save locally first, sync in the background.** Write every edit to durable local storage (e.g., IndexedDB) with author/timestamp metadata and append it to an outbound sync queue. Queue photo/file attachments separately with resumable retry.
- **Show honest, non-blocking status** in a persistent header/toolbar slot (not a vanishing toast and not a modal). Debounce the transition to Offline (~2–3 s) so momentary signal flapping doesn’t flicker the UI.

| State | Indicator copy | Behavior |
| :--- | :--- | :--- |
| Synced | `Saved` (with subtle timestamp on hover/focus) | Quiet default state; all changes confirmed on server. |
| Syncing | `Syncing 3 changes…` | Background queue draining; editing stays open. |
| Offline | `Offline · Saved on this device · 4 waiting to sync` | Keep editing open; retry automatically with exponential backoff + optional manual `Retry`. |
| Reconnected | `Back online · All changes synced` | Show briefly after queue drains, then settle to `Saved`. |
| Sync error / Conflict | `Couldn't sync 2 changes` + `Review` | Persistent until resolved; never silently overwrite or drop edits. |

- **Conflicts & permission changes on reconnect:**
  - Auto-merge non-overlapping edits cleanly (e.g., CRDT or field-level OT/merge).
  - If two inspectors changed the *same* field offline, keep both values, mark the field inline (author, value, timestamp), and require explicit human resolution — never silent last-write-wins.
  - If the report was locked or the user’s access changed while offline, hold their queued edits in a recoverable local draft (`View or export your unsaved changes`) rather than discarding them.
- **Online-only actions:** Actions that require server authority (e.g., **Final submit / Sign-off**, **Publish**, **Manage collaborators**, or loading uncached attachments) stay clearly labeled and explain why they require a connection. Do not auto-submit formal inspection sign-offs on reconnect without explicit user confirmation.

---

### 2. Closing the tab

**Why the draft fails:** Autosave is neither instantaneous nor guaranteed. Keystrokes inside a debounce window, active photo uploads, failed local writes (e.g., storage quota exceeded), or unsynced edits on a shared/ephemeral tablet can all be lost silently if `beforeunload` is unconditionally disabled.

**Revised spec:**
- **Treat flushing as the primary safeguard** (critical on mobile, where OS task-switching often kills tabs without firing `beforeunload`):
  - Persist edits to durable local storage tightly (immediately or ≤250 ms debounce).
  - Flush any pending buffer on `visibilitychange` (`hidden`), `pagehide`, and input blur.
  - On `pagehide` while online, dispatch small final payloads via `navigator.sendBeacon` or `fetch(..., { keepalive: true })` where supported.
- **Use `beforeunload` conditionally** — prompt *only* when leaving could lose data or abort active work:

| State at tab close | Prompt (`beforeunload`)? | Reason |
| :--- | :--- | :--- |
| All edits synced to server; no uploads in progress | **No** | Exit silently; no alert fatigue. |
| Offline/pending, **confirmed durable** in local storage, personal non-ephemeral device, no uploads | **No** (rely on persistent in-page `Saved on this device` badge) | Avoids a misleading browser-owned “Changes may not be saved” dialog when local persistence is intact. Resume syncing on reopen. |
| Unflushed in-memory edits or failed local write (e.g., storage quota full) | **Yes** | Closing will destroy edits. |
| In-flight attachment upload (photo, PDF, signature) | **Yes** | Closing will abort the transfer. |
| Unsynced changes in a private/incognito or **shared field-device** session | **Yes** | Local storage may be wiped or accessed by a different inspector before reconnect. |
| Unresolved server sync error (not safely persisted or needs user review) | **Yes** | User needs a chance to inspect or export. |

- **Respect browser constraints:** Modern browsers ignore custom `beforeunload` text and show a generic system dialog, so surface exact counts and recovery actions (`Retry sync`, `Download copy`) **inside the app** whenever errors or pending uploads exist.
- **In-app sign-out / account switching:** Show a custom confirmation modal whenever unsynced local changes exist, naming the exact count and offering `Stay & sync`, `Download backup`, and a clearly secondary/destructive `Discard & sign out`. Intra-app navigation keeps the background sync queue running without prompting.

---

### 3. Auditor permissions

**Why the draft fails:** Rendering an editable toolbar to view-only auditors wastes their time, lies about what the UI can do, exposes an HTTP status code (`403 Forbidden`) with no recovery path, and conflicts with an autosaved editor by implying a manual **Save** button.

**Revised spec:**
- **Match the interface to the user’s real permissions upfront** (while still enforcing RBAC on the server):
  - Show a dedicated **View-only** header state (e.g., `View only · Auditor`) instead of a disabled copy of the edit toolbar or grayed-out `<input>` boxes.
  - Render report fields as crisp, readable, selectable text — not inert form fields that reduce contrast and scanability.
  - Keep **auditor actions active and anchored in consistent slots** (search, filter, section navigation, version history / audit trail, view photos, export/print). Omit editor-only destructive actions (Edit, Delete, Reorder) to avoid broken-looking clutter while preserving stable toolbar height so layouts don’t jump across roles.
  - If the Auditor role permits review annotations, separate **Comment / Flag issue** clearly from report editing so auditors never mistake a comment for an official field edit.
  - Provide one clear, keyboard- and touch-accessible path to understand or change access — e.g., a concise `View only` disclosure or `Request edit access` action (never hover-only `title` tooltips, and no raw `disabled` mystery buttons). Use `aria-describedby` if linking any unavailable action to its plain-language reason.
- **Handle mid-session permission loss / server-side `403` gracefully** (e.g., report locked/finalized or role downgraded after load or while offline):
  - Immediately transition the UI to read-only.
  - **Replace raw `"403 Forbidden: You lack edit permission."`** with plain, non-blaming copy naming the cause and next step:
    - Role revoked: `"Your access changed to view-only. Contact the report owner or request edit access to make changes."`
    - Report locked: `"This report was finalized and is now view-only."`
  - **Preserve any rejected/unsynced edits** in a recoverable view (`View unsaved changes`, `Copy text`, `Download draft`, or `Post as comment` if commenting is allowed). Never wipe what the user wrote.

---

### 4. Screen-reader updates

**Why the draft fails:** Speech output is linear and cannot be glanced at peripherally like a colored cursor. Piping every remote cursor move and keystroke into `aria-live="assertive"` interrupts the user continuously, cuts off their own typing and navigation, and makes the editor unusable for blind inspectors and auditors.

**Revised spec — three-tier notification model:**

1. **Silent / on-demand only (no live region):**
   - Remote cursor positions, text selections, scroll positions, and keystroke-by-keystroke typing.
   - Mark floating presence cursors/carets/typing dots `aria-hidden="true"`.
   - Expose presence as **pull-based information** instead:
     - A keyboard-reachable **Collaborators** panel/button (`"2 others in this report: Alex editing Roof Framing, Sam viewing Summary"`).
     - Optional field-level presence via `aria-describedby` *when the user focuses that field* (e.g., `"Alex is currently editing this field"`).
     - A **Recent changes / Activity** panel summarizing completed edits by section and author.

2. **`aria-live="polite"` (coalesced, throttled, semantic events only):**
   - Batch/debounce bursts (~5–15 s window or on edit commit/pause) and deduplicate repeated events into summaries (e.g., `"3 fields updated in Exterior"` instead of three separate announcements).
   - Announce only high-signal events:
     - Collaborator join/leave (coalesced for groups; optional to mute).
     - A **completed change** in the section/field the user is actively working in (e.g., `"Alex updated Foundation Rating to Pass"`).
     - New comments or `@mentions` relevant to the user.
     - Debounced connection/sync transitions (`"Offline — changes saved on this device"`, `"Back online — all changes synced"`).
   - **Never steal focus or overwrite a focused input.** If a remote edit touches the exact field the user is typing in, preserve the user’s draft/caret and surface an inline notice/conflict control.

3. **`aria-live="assertive"` / `role="alert"` (rare, urgent only):**
   - Reserve strictly for events that require immediate interruption to prevent data loss or an invalid action:
     - Access revoked or report locked while editing.
     - Unrecoverable save failure / storage quota exhausted / conflict blocking submission.
     - Session expiry warning.
   - Never use `assertive` for presence, typing, or normal saves.

- **Implementation & user control guardrails:**
  - Provide a user preference (e.g., `Collaboration announcements`: **Key updates** [default] / **Current field & alerts only** / **Alerts only**), while keeping urgent data-loss/lockout alerts active.
  - Keep the live region container mounted empty on initial render before updating text, and avoid re-reading entire history (`aria-atomic="false"` or single replaceable status node).

---

### Cross-rule invariants

- **One persistence vocabulary across the UI and speech:** distinguish *unsaved/in-memory*, *saved on this device (queued)*, and *saved/synced to server* everywhere (status badge, `beforeunload` logic, sign-out modal, and screen-reader announcements).
- **One save model:** remove references to a manual **Save** button in an autosaved editor (unless a separate explicit workflow like **Submit / Finalize inspection** exists, which stays gated by connectivity and role).
- **One event pipeline drives visual and assistive feedback:** route connectivity changes, permission revocations, and conflicts through the same three-tier severity model above so blind and sighted users receive equivalent, non-disruptive state awareness.
