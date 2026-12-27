Harborline Cargo **should** stay multiplayer—22 internal supervisors coordinating shared bay capacity genuinely need live awareness and coordination. They are abandoning it because the collaboration model is inverted: it broadcasts low-value noise (idle cursors, every cell edit) while failing silently where accuracy and permissions matter (overwritten capacity rows, dead-link `@mentions`). *(Assuming all 22 users are internal staff; if external carriers or partners ever open the table, do not expose viewer presence across trust boundaries.)*

---

### Ranked Findings (Worst First)

#### 1. Silent last-write-wins overwrites on bay capacity rows — **Fix first (P0: data loss & trust)**
* **Why it's worst:** A single silently wiped bay-capacity update causes real dispatch mistakes and kills trust immediately. Supervisors leave for spreadsheets because they cannot tell whether a number they saved stayed saved. Quieter cursors or fewer emails will not bring them back until edits are safe.
* **Fix:**
  * **Keep half-typed structured values local.** Never stream live keystrokes inside bay capacity numbers (typing `"10"` on the way to `"100"` risks someone acting on an unfinished value). Show only `"Editing…"` attribution while typing, and commit on save/blur.
  * **Use auto-expiring soft row/cell locks** while someone is actively editing a row. Auto-release after brief inactivity or disconnect, with an admin override/takeover so a closed laptop never strands a bay.
  * **Surface explicit field-level conflict resolution** whenever concurrent or offline edits collide: show both versions side by side with author names, timestamps, and field diffs, plus plain actions—**Keep my version**, **Accept [Name]'s version**, or **Edit combined result**. Scope conflicts strictly to colliding fields/rows so unrelated edits still sync cleanly.
  * **Guardrails:** Scope `Undo` (`Cmd+Z` / `Ctrl+Z`) strictly to the local user's own edits (never reversing a teammate's change), and log edits/conflict resolutions in grouped, non-destructive version history (read-only snapshot preview; **Restore** appends a new top version instead of wiping intervening history).

#### 2. Immediate email + push alerts on every cell edit to all 15 followers — **Fix second (P1: alert fatigue)**
* **Why it's second:** During an active shift, firing both email and push for every cell edit trains all 15 followers to mute rules or abandon Harborline—and buries urgent changes (direct `@mentions`, bay conflicts) in noise.
* **Fix:**
  * **Coalesce bursts** by warehouse/row and time window into one grouped update (e.g., *"Elena updated 6 bay rows in North Dock"* instead of 6 alerts).
  * **Prioritize direct intent over passive edits.** Reserve immediate alerts for direct `@mentions`, replies to a user's own threads, and conflict/action-required events. Default broad warehouse-follower updates to batched digests or quiet in-app activity items.
  * **Respect foreground presence.** Suppress email/push alerts for a row or thread the recipient is actively viewing.

#### 3. Floating pointer arrows and idle full-name banners for all 22 users — **Fix third (P2: legibility & noise)**
* **Why it's third:** Dense allocation tables live on numeric readability. Floating arrows and name banners cover cell values directly, and leaving 30-minute-idle cursors on screen creates permanent clutter and false urgency. (Lower than P0/P1 because alert storms still drive people away when the tab is closed and silent overwrites corrupt live operations—but worth fixing fast right after P1.)
* **Fix:**
  * **Remove floating pointer arrows by default in the grid.** Keep live pointers only for spatial views (like a yard map or floorplan) where pointing conveys intent. In the table, use a thin tinted cell/row border plus a compact non-overlapping corner, gutter, or header badge so cell values stay unobstructed.
  * **Cap the header avatar stack at roughly 3–5** (starting point), sorted with active editors first, followed by a **`+N` overflow menu** listing all 22 users' state (`Editing`, `Viewing`, `Idle`), active row/section, and an optional jump-to. Keep live presence separate from durable Share/Access permissions.
  * **Fade idle presence quickly** (roughly 5–10 seconds of stillness as a starting point: fade the name badge first, then the highlight)—never leave 30-minute-idle indicators parked on screen. Pair each person's single restrained accent color with initials or a label (never color alone).
  * **Add a local Focus / Hide presence toggle** so any supervisor can mute remote indicators without affecting anyone else.

#### 4. Permission-blind `@mentions` sending 403 links — **Fix fourth (P3: dead-end workflows)**
* **Why it's fourth:** Every cross-team mention that emails an access-denied link wastes both people's time and erodes trust in row notes, though its immediate blast radius is narrower than silent overwrites, shift-wide alert storms, or an unreadable grid.
* **Fix:**
  * **Check warehouse view access inline at compose time.** Flag unauthorized recipients inside the composer/chip before sending: e.g., *"Devon cannot view this warehouse — **[Grant view access]** **[Mention without sharing]**"* (or offer **Request access** if the author lacks sharing rights). Never silently email a 403 link.
  * **Make `@` mentions accessible and atomic:** keyboard-navigable typeahead (`Up`/`Down`/`Enter`/`Esc`) with role/team metadata to disambiguate names, inserted as a single non-editable chip deleted in one `Backspace`.
  * **Degrade roles upfront.** When someone receives view-only access, hide or disable edit controls on load with a calm `View only` badge and **Request edit access** action instead of throwing a permission error on save.

---

### Two Quiet Hygiene Gaps to Check While Fixing P0–P3
* **Flaky warehouse Wi-Fi:** Queue edits locally without a blocking disconnect modal, show one quiet sync pill (`Saved`, `Saving…`, `Offline, pending edits queued`, `Sync conflict`), and warn on tab close *only* while unsynced edits remain.
* **Assistive tech / keyboard stability:** Keep incoming edits silent without stealing focus, never stream remote cursors or edits into `aria-live="assertive"`, use `aria-live="polite"` only for sparse transitions (e.g., offline or conflict state), and expose an on-demand Collaborators list button.

---

### Recommended Fix Order
1. **Ship P0 (Concurrency safety):** local-only half-typed inputs, auto-expiring soft row locks, field-level conflict resolution, local-only `Undo`, non-destructive history. *(Restores trust in the numbers.)*
2. **Ship P1 (Notification coalescing):** batch cell-edit bursts, reserve immediate email/push for direct intent, suppress alerts for foreground viewers. *(Stops supervisors from muting the app.)*
3. **Ship P2 (Quiet grid presence):** drop grid pointer arrows, show non-overlapping active-row badges, cap avatars at 3–5 + `+N`, fade idle markers in 5–10s, add a Hide presence toggle. *(Makes the table readable again.)*
4. **Ship P3 (Permission-aware `@mentions`):** inline access check with grant/request flow, atomic chips, upfront `View only` states. *(Eliminates 403 dead ends.)*

---

### What Is Worth Keeping
* **A single live shared table** as the source of truth (replacing disconnected spreadsheets is the right core product).
* **Row-level notes with `@mentions` and warehouse followers** (good coordination primitives—just need permission checks and coalescing).
* **Active-editor awareness** (knowing *who is editing a row right now* prevents duplicate bay assignments once arrows, idle banners, and overlap are gone).
* **Org-wide `@` searchability** (still useful *if* access status and a grant/request path appear inline before sending).
