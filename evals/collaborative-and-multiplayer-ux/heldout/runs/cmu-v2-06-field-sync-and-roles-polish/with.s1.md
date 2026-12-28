Here are the corrected sections for Timberline Survey’s collaboration behavior spec. They assume a field-inspection report with structured compliance/safety fields, intermittent cell coverage, and distinct inspector vs. view-only auditor roles.

### 1. Offline mode
- **Why the draft fails:** A blocking modal freezes reading and local drafting whenever cell signal drops—turning routine field outages into stopped inspections.
- **Revised spec:** Treat the local copy as working state and the network as an async sync channel. Never block reading or drafting with a disconnect modal.
  - Apply edits locally at once and persist them locally (e.g., IndexedDB or local storage) so refreshes or prolonged outages never lose entries.
  - Show one compact, ambient sync indicator in the header/toolbar with clear states: `Saved`, `Saving...`, `Offline, N pending edits queued`, and `Sync conflict (N)`. Reserve banners or dialogs strictly for errors requiring user action.
  - Disable or label only genuinely network-dependent actions while offline (e.g., inviting collaborators, publishing/submitting a final report, or live permission checks).
  - On reconnect, drain the local queue automatically, briefly show `Syncing N queued changes...` then `All changes synced`, and merge non-conflicting fields silently. Route only true collisions (same structured field/row modified locally and remotely) to explicit conflict review showing both values, author names, timestamps, and plain choices: **Keep my version**, **Accept [Name]'s version**, or **Edit combined result**—never silent last-write-wins. Clear the conflict indicator and log the resolution in version history once resolved.

### 2. Closing the tab
- **Why the draft fails:** Autosave does not guarantee edits have reached the server—especially offline or on weak signal. Suppressing the prompt unconditionally lets inspectors close a tab believing queued field changes were uploaded.
- **Revised spec:**
  - Register a tab-close/navigation warning **only** while unsynced local mutations remain queued or a save is in flight. (Browser-native `beforeunload` uses standard browser wording; in-app route changes should name the unsynced edit count.)
  - Clear the guard immediately and stay completely silent once the server confirms `Saved` / `All changes synced`.
  - If an inspector refreshes or leaves anyway, keep queued changes persisted locally so they remain intact and resume syncing when the report reopens.

### 3. Auditor permissions
- **Why the draft fails:** Showing an active Edit toolbar to view-only auditors leads to wasted edits and discovers the restriction only as a raw `403` error on save.
- **Revised spec:** Make role limits visible as soon as the report opens (while keeping server-side authorization enforced):
  - For view-only auditors, hide edit controls—or clearly disable any kept for discoverability/layout stability—and display a calm `View only` status badge paired with a direct **Request edit access** action.
  - For any disabled control left visible (e.g., `Edit`, `Save`), add a concise tooltip and accessible description explaining who can use it (e.g., *"Only assigned inspectors can edit this report"*) instead of leaving it silently inert or returning HTTP status copy like `403 Forbidden`.
  - If an admin downgrades an active editor to view-only mid-session while they have unsynced or offline edits, do **not** discard their buffer on a `403` response. Preserve their unsynced text locally so they can copy or export it, explain the role change in plain language, and offer **Request edit access**.

### 4. Screen-reader updates
- **Why the draft fails:** Piping every remote cursor move and keystroke into `aria-live="assertive"` interrupts reading and typing continuously, making the editor unusable—and broadcasting live partial keystrokes in structured inspection fields risks communicating unfinished values before commit.
- **Revised spec:**
  - Never send remote cursor moves, selections, or keystrokes to `aria-live="assertive"`. Keep incoming remote edits silent by default.
  - Preserve the local user’s DOM focus and caret position whenever remote patches apply.
  - Use a pre-mounted `aria-live="polite"` region strictly for sparse, meaningful transitions—sync moving to offline or back to synced, a conflict arriving, or (when announcements are enabled) a collaborator joining or leaving—coalesced so bursts do not spam speech output.
  - Provide a keyboard-reachable **Collaborators** button/panel for on-demand presence checks (e.g., *"3 inspectors here: Maya editing Roof Drain section, Devon viewing Summary"*) so screen-reader users can verify who is present whenever they choose.
