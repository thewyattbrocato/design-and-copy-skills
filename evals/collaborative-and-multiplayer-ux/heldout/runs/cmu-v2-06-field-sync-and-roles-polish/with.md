Below is the revised four-item behavior spec for Timberline Survey, keeping your structure and fixing each flaw.

1. **Offline mode**
   - **What changed:** Removes the blocking disconnect modal so field inspectors can keep reading and drafting through dead zones.
   - **Spec:** Treat the local copy as working state and the network as an asynchronous sync channel:
     - **Never block reading or drafting.** Apply edits locally right away and persist them locally (e.g., IndexedDB) so a signal drop or page refresh never wipes in-progress inspection work.
     - **Show one calm, ambient sync indicator** (header or toolbar pill) with clear states: `Saved`, `Saving...`, `Offline, pending edits queued` (with queued count, e.g., `Offline — 3 edits queued`), and `Sync conflict (1)`. Reserve banners or dialogs strictly for errors that require user action.
     - **Degrade only network-dependent actions.** While offline, disable or label actions that truly require the server (such as inviting teammates, publishing/finalizing a report externally, or running live permission checks) while leaving reading and local editing active.
     - **Reconcile visibly on reconnect.** When signal returns, drain the local queue (`Syncing N queued changes...` → `All changes synced`). Let non-conflicting changes sync automatically and route only colliding fields or rows to field-level conflict review with author names, timestamps, and diffs—offering plain choices (**Keep my version**, **Accept [Name]'s version**, **Edit combined result**), never silent last-write-wins—and record the resolution in version history.

2. **Closing the tab**
   - **What changed:** Replaces the blanket "never prompt" rule with a conditional guard tied to server-sync state.
   - **Spec:**
     - **Warn on close or navigation only while unsynced local changes remain** (still saving, queued offline, or awaiting conflict resolution).
     - **Stay completely silent once synced.** Clear the prompt automatically as soon as every local edit is confirmed saved on the server (`Saved` / `All changes synced`).
     - Keep local persistence (Item 1) active as the safety net if a browser crashes or is force-closed while offline.

3. **Auditor permissions**
   - **What changed:** Replaces the active-toolbar-then-`403` surprise with upfront role degradation and safe mid-session downgrade handling.
   - **Spec:**
     - **Match controls to capability on load.** Hide or clearly disable editing toolbars, Save, and destructive actions for view-only auditors. Display a calm `View only` status badge paired with a direct **Request edit access** action.
     - **Explain any visible disabled control.** If a control remains visible for discoverability (rather than hidden), attach a concise tooltip and accessible description stating who can perform it. Never surface raw `403 Forbidden` errors during normal viewing.
     - **Preserve work on mid-session downgrades.** Keep server-side authorization as the security backstop, and if an admin downgrades an active editor to view-only while they have unsaved or queued edits, do not wipe their buffer on a `403`—keep the unsynced edits locally so they can copy or export them, explain the role change calmly, and offer **Request edit access**.

4. **Screen-reader updates**
   - **What changed:** Stops streaming remote cursor moves and keystrokes into `aria-live="assertive"`, which interrupts reading and typing and makes the editor unusable.
   - **Spec:**
     - **Keep remote cursors and keystrokes silent by default.** Never pipe them into `aria-live="assertive"`. When incoming patches apply, preserve the local user's DOM focus and caret position (never steal focus).
     - **Use a pre-mounted `aria-live="polite"` region strictly for sparse, meaningful transitions**—such as sync status shifting offline or back to synced, a sync conflict arriving, a permission change, or (when announcements are enabled) a collaborator joining or leaving. (In structured inspection fields, keep half-typed values local until committed anyway so incomplete entries are not misread.)
     - **Provide on-demand presence.** Expose an accessible **Collaborators** button/list so screen-reader users can check who is in the report and what section they are viewing or editing whenever they choose (e.g., `"2 inspectors here: Elena editing Roof Inspection, Sam viewing Summary"`).
