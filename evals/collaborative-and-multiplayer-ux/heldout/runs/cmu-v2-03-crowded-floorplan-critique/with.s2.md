*Assumption: Harborline Cargo is an internal tool where bay capacity is a structured operational record—so a bad overwrite risks double-booked bays or misallocated shipments—while supervisors still genuinely need shared real-time visibility across shifts.*

This setup fails in the exact ways that push operations teams back to spreadsheets: it destroys trust in the numbers, floods people with noise, breaks handoffs with dead links, and buries table cells under visual clutter.

---

### Ranked Findings (Worst-First)

#### 1. Silent overwrites on bay capacity rows *(Critical — data integrity & trust)*
- **Why it breaks:** Silent last-write-wins on a shared capacity record means one supervisor's update vanishes with no warning. In a bay allocation table, that causes real scheduling errors and teaches teams to keep a shadow spreadsheet just to trust their own numbers.
- **Concrete fix:**
  - **Hold edits local while typing.** Do not broadcast half-typed values (for example, `"1"` on the way to `"10"`), where another supervisor could read and act on an incomplete bay count. Show `"Editing..."` attribution on the row/cell instead until committed.
  - **Use auto-expiring soft locks plus explicit conflict review.** Soft-lock the active row/field while someone edits online, release it automatically on brief idle or disconnect (with an admin takeover/override so a closed tab never strands a bay), and—whenever concurrent or reconnecting edits collide—show a field-level conflict prompt comparing both values with author and timestamp. Offer unambiguous choices: **Keep my version**, **Accept [Name]'s version**, or **Edit combined result**. Scope resolution only to the colliding fields/row so unrelated updates still sync automatically.
  - **Protect recovery and offline work.** Scope `Cmd/Ctrl+Z` strictly to the local user's own edits. Persist local edits with one quiet sync pill (`Saved`, `Saving...`, `Offline, pending edits queued`, `Sync conflict (1)`) and warn on tab close only while unsynced changes remain. Group autosaves into readable checkpoints where **Restore** previews read-only first and appends a new top version rather than erasing intervening history.

#### 2. Immediate email and push alert to all 15 followers on every cell edit *(High — notification storm)*
- **Why it breaks:** Routine table updates fire rapid bursts of micro-events. Pinging 15 people on both email and push for every single cell edit trains supervisors to mute Harborline Cargo outright—causing them to miss real issues and fall back to checking a spreadsheet or asking in chat.
- **Concrete fix:**
  - **Coalesce bursts by warehouse and time window.** Batch rapid edits into one grouped summary (e.g., `"Elena updated 6 bay rows in Warehouse B"`) instead of alerting per cell.
  - **Separate high-intent alerts from passive watching.** Reserve immediate email/push for direct intent—`@mentions`, assignments, or replies on a thread the user participated in. Default broad warehouse followers to quiet in-app activity items or batched digests.
  - **Respect active presence.** Suppress email and push alerts for anyone actively viewing that warehouse table or row note in the foreground right now.

#### 3. Permission-blind `@mentions` sending access-denied links *(High — broken handoffs)*
- **Why it breaks:** Letting supervisors pick anyone in the org directory and silently emailing a 403 link wastes time for both sender and recipient, creates back-channel screenshot/spreadsheet workarounds, and erodes confidence in row notes.
- **Concrete fix:**
  - **Check access inline before sending.** Use an accessible, keyboard-navigable `@` typeahead (`Up`/`Down`/`Enter`/`Esc`) with role or team disambiguation, inserting each mention as one atomic non-editable chip deleted in a single `Backspace`. When a selected person lacks access to that warehouse, show an inline notice inside the composer right away (e.g., `"Devon can't view Warehouse B"` with **Grant view access**, a **Request access** action if the author lacks sharing rights, or **Mention without sharing**)—never silently email a dead link.
  - **Degrade roles upfront on the other end.** For viewers who do open a table, show a `View only` badge and **Request edit access** while hiding or disabling edit controls instead of throwing an error on save, and preserve unsynced local text if someone is downgraded mid-session.
  - **Keep row notes durable.** If a bay row is later removed, keep its note readable as detached/orphaned with the original row excerpt, and keep **Resolve** (collapsible filter, reversible via **Reopen**) separate from **Delete**.

#### 4. 22 floating pointer arrows and full-name banners that stay after 30 minutes idle *(Medium — grid legibility)*
- **Why it breaks:** A dense bay allocation table is not a spatial canvas; pointing with a free-floating arrow communicates little while covering bay numbers and shipment cells. Leaving all 22 tabs visible—including people idle for 30 minutes—turns the grid into unreadable noise.
- **Concrete fix:**
  - **Hide floating pointer arrows by default in the table.** Replace arrows and overlapping name banners with thin colored cell/row outlines and compact corner or header author badges that stay clear of cell values. Reuse one restrained accent color per collaborator across avatar, border, and badge, and never rely on color alone—pair it with initials or a compact label on active edit.
  - **Cap the presence bar and fade idle users quickly.** Show roughly 3 to 5 header avatars (starting point), sorted by active editors first, plus a `+N` overflow list displaying each person's status (`Editing`, `Viewing`, `Idle`), active row/section, and jump-to control. Keep durable **Share / Access** permissions separate from live presence so an empty bar never looks like a private table. Fade idle indicators after roughly 5 to 10 seconds of stillness (starting point) and demote half-hour-idle tabs into the overflow list.
  - **Add a local Focus toggle and protect screen readers.** Give every user a one-click **Hide cursors / presence** toggle that only affects their view. Never stream remote edits or pointer moves into `aria-live="assertive"`; keep incoming patches silent without stealing focus, reserve a polite live region for sparse state changes (offline, sync conflict), and expose an on-demand collaborators list.

---

### What to Fix First

1. **Fix silent overwrites first (#1).** Nothing else brings supervisors back if the table can erase their capacity edits. Shipping local-while-typing, auto-expiring soft row locks, field-level conflict review, and local-only undo directly attacks the root reason spreadsheets feel safer.
2. **Silence the cell-edit alert storm second (#2).** Coalescing rapid edits, shifting passive followers to digests/in-app activity, and suppressing alerts for foreground viewers immediately stops supervisors from muting or fleeing the product.
3. **Gate `@mentions` on permissions third (#3).** Checking warehouse access inline before sending kills 403 dead ends and restores row notes as a reliable handoff tool.
4. **Calm presence and hide table pointers fourth (#4).** If frontend capacity can run in parallel, turning off floating pointer arrows and capping avatars at 3–5 + `+N` is a fast, low-risk win you can ship alongside #1 or #2 for immediate visual relief.

---

### What Is Worth Keeping

- **One shared real-time table for bay coordination:** Multiplayer UI genuinely earns its place here—22 people coordinating live bays and shipments is the exact job a calm shared grid solves better than parallel spreadsheets.
- **Active-editor awareness (once bounded):** Seeing *who* is currently touching a bay row prevents duplicate calls and double-booking when expressed as quiet row outlines and a capped presence bar.
- **Row-anchored notes with `@mentions` and warehouse followers:** Keeping context attached to the bay/shipment row—and alerting people on direct mentions or batched changes—is the right collaboration model once permissions and coalescing are in place.
