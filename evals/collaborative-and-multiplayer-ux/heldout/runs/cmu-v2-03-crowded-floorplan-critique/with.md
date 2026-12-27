**Fix silent overwrites first.** Every issue below pushes supervisors back to spreadsheets, and losing a bay capacity update without warning breaks trust in the table as a source of truth faster than visual clutter or alert noise.

*(Assumption: bay capacity rows are structured, operationally critical scheduling records shared by internal teammates.)*

---

### Ranked findings (worst first)

#### 1. Silent last-write-wins overwrites on bay capacity rows — **Critical**
- **Why it breaks:** Simultaneous edits silently erase the first supervisor's update, risking double-booked docks or misallocated capacity. Once a team gets burned once, they go back to a spreadsheet they control.
- **Concrete fix:**
  - **Hold edits local until committed.** On structured capacity/shipment rows, show `"Editing..."` with author attribution instead of streaming half-typed values live (where typing `"10"` on the way to `"100"` could be read and acted on prematurely).
  - **Use auto-expiring soft row/field locks** while online, released automatically after brief inactivity or disconnect, with an admin/supervisor take-over path so a closed tab never strands a row.
  - **Surface explicit conflict review on collision** (for concurrent or offline-reconnect saves): show both versions side by side with author names, timestamps, and highlighted field diffs. Use concrete actions — **Keep my version**, **Accept [Name]'s version**, or **Edit combined result** — never vague `"Overwrite"` or `"Continue"` buttons. Scope review only to colliding fields/rows so non-conflicting edits sync automatically, and record the resolution in version history.
  - **Scope `Undo` locally** so `Cmd+Z` / `Ctrl+Z` reverses only the local user's own recent edits, never a teammate's.

#### 2. Immediate email and push alert per cell edit to 15 followers — **High**
- **Why it breaks:** In a live table with 22 open tabs, per-cell alerts flood inboxes and phones. Supervisors mute or filter out Harborline Cargo altogether, burying real urgent events (like direct `@mentions` or conflicts) under noise.
- **Concrete fix:**
  - **Coalesce bursts by object and time window** — send one grouped update (e.g., `"Elena updated 6 bay rows in Warehouse North"`) rather than an email/push per cell edit.
  - **Prioritize direct intent over passive watching:** reserve immediate alerts for direct `@mentions`, assigned actions, and thread replies; default broad warehouse followers to batched digests or quiet in-app activity items.
  - **Suppress alerts for active viewers** who currently have that warehouse/thread open in the foreground.

#### 3. Floating pointer arrows and idle full-name banners for 22 open tabs — **High**
- **Why it breaks:** Dense operational tables rely on quick scanning of numbers. Floating arrows and permanent name banners cover cell values and make idle tabs from 30 minutes ago look like active congestion — making a calm spreadsheet look vastly clearer.
- **Concrete fix:**
  - **Hide floating pointer arrows by default in the table.** Save live pointers for spatial canvases (like yard maps or floorplans) where pointing carries intent.
  - **Use thin cell/row outlines plus non-overlapping badges:** attach a thin border in one restrained accent color per collaborator (reused across avatar, outline, and light tint) paired with initials or a compact corner/header badge positioned clear of cell values — never relying on color alone.
  - **Cap visible header avatars at ~3–5** (starting point, sorted active editors first, then recent viewers) with a **`+N` overflow** listing everyone's role/status (`Editing`, `Viewing`, `Idle`) and current row/section. Keep durable permissions inside Share/Access so nobody mistakes an empty avatar bar for private access.
  - **Fade idle indicators quickly:** fade the name label first, then the outline, after ~5–10 seconds of stillness (starting point) so idle tabs vanish from the grid.
  - **Add a local `Hide presence` / Focus toggle** so any supervisor can mute remote indicators in one click without affecting teammates.

#### 4. `@mentions` expose the full org directory and email dead 403 links — **Medium-High**
- **Why it breaks:** Fewer events per shift than the issues above, but high handoff cost: the sender thinks a colleague was notified, the recipient hits an access-denied wall, and urgent dock coordination stalls.
- **Concrete fix:**
  - **Check warehouse access inline at compose time** (in the `@` typeahead or immediately after selection) — never email a dead link silently.
  - **Offer an immediate inline resolution:** e.g., `"Devon cannot view this warehouse — [Grant view access] [Mention without sharing]"`, or a **Request access** action if the author cannot grant permissions.
  - **Make mentions atomic and disambiguated:** provide a keyboard-accessible (`Up`/`Down`/`Enter`/`Esc`) typeahead showing role or team to distinguish matching names, and insert each mention as a single non-editable chip removed in one `Backspace`.
  - **Apply the same upfront rule to roles:** if someone opens a warehouse view-only, hide or disable edit controls with a `View only` badge and **Request edit access** action rather than letting them error on save (and preserve unsynced text locally if downgraded mid-session).

---

### Recommended fix order
1. **Concurrency & conflict safety (#1):** stop silent overwrites so supervisors can trust the numbers.
2. **Notification coalescing (#2) + calm table presence (#3):** ship these next (in parallel if resources allow) to stop inbox fatigue and restore grid readability immediately.
3. **Permission-aware `@mentions` (#4):** close the dead-link handoff gap.

### What to keep
- **The shared real-time table model itself** — eliminating emailed spreadsheet copies is still the right core job.
- **Live awareness of who is active** — knowing *someone* is actively editing a specific bay row prevents duplicate dispatch work; it just needs to be quiet, bounded, and faded when idle.
- **Row-anchored notes with `@mentions` and a follower list** — keeping discussion on the bay row and notifying stakeholders are the right primitives once alerts are batched and permissions are checked inline.

### Two adjacent gaps to verify while fixing
Not specified in your brief, but worth checking before shipping #1:
- **Offline queueing & history:** If dock Wi-Fi drops, keep reading and drafting open with a quiet sync pill (`Saved`, `Saving...`, `Offline, pending edits queued`, `Sync conflict (1)`) and warn on tab close **only** while unsynced edits remain. Group autosaves into readable checkpoints with read-only preview, and have **Restore** append a new top version so intervening edits stay auditable and reversible.
- **Screen-reader & focus safety:** Never stream remote presence or edits into `aria-live="assertive"` or steal local focus on incoming patches; keep a polite live region only for sparse transitions (offline/conflict) and expose an on-demand collaborators list button.
