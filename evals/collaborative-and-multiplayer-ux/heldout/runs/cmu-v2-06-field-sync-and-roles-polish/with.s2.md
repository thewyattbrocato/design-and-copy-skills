Here are the corrected rules for all four items in the Timberline Survey collaboration spec (matching the original 1–4 structure):

1. **Offline mode**
   - **Why it failed:** A blocking modal halts reading and field drafting during routine cell drops.
   - **Replacement spec:** Treat the local copy as working state and the network as an asynchronous sync channel—never show a blocking disconnect modal. Keep reading and editing open immediately, apply edits locally, and persist pending changes on-device (e.g., IndexedDB) so refreshes or outages do not lose work. Display one quiet ambient sync indicator in the header/toolbar with clear states (`Saved`, `Saving...`, `Offline, pending edits queued`, `Sync conflict (1)` — include a queued count when >0). Disable or label only actions that require the server (such as inviting teammates, publishing externally, or running live permission checks). On reconnect, drain the queue visibly (`Syncing N queued changes...` → `All changes synced`) and send only true field-level collisions to explicit conflict review (**Keep my version**, **Accept [Name]'s version**, or **Edit combined result**); non-conflicting edits sync automatically.

2. **Closing the tab**
   - **Why it failed:** Autosave only guarantees local capture or queued attempts—closing silently during an outage or in-flight save risks stranding or losing unsynced work.
   - **Replacement spec:** Register a tab-close/navigation warning **only** while unsynced local edits remain queued or a save has not yet reached the server. Stay completely silent once all changes are confirmed `Saved`.

3. **Auditor permissions**
   - **Why it failed:** Showing an active Edit toolbar to view-only auditors and throwing a `403` after they edit and save surprises them and wastes work.
   - **Replacement spec:** Degrade controls upfront based on role as soon as the report loads. For view-only auditors, hide edit controls or render them clearly disabled with a short tooltip/accessible description explaining who can edit, and show a calm `View only` status badge paired with a direct **Request edit access** action. If an admin downgrades an active inspector from Editor to Viewer mid-session while unsynced edits exist, preserve those edits locally so the user can copy or export them instead of discarding the buffer on a `403`.

4. **Screen-reader updates**
   - **Why it failed:** Streaming remote cursor moves and keystrokes into `aria-live="assertive"` continuously interrupts reading and typing, making the editor unusable with assistive technology.
   - **Replacement spec:** Never stream remote cursors or keystrokes into `aria-live="assertive"`. Keep incoming remote edits silent by default, and preserve the local user's DOM focus and caret position whenever remote patches apply. Use a pre-mounted `aria-live="polite"` region strictly for sparse, meaningful transitions (for example, sync status switching to offline or reconnected, a sync conflict arriving, or collaborator joins/leaves if announcements are enabled). Provide an on-demand **Collaborators** button/query so screen-reader users can check who is present and where they are working whenever they choose (e.g., `2 teammates here: Elena editing Roof Inspection, Sam viewing Summary`).

> **Scope note:** Since Timberline Survey contains structured inspection fields, pair item 1 with keeping half-typed field values local until committed (showing active-editor attribution rather than streaming partial entries) and avoid silent last-write-wins on conflicting fields.
