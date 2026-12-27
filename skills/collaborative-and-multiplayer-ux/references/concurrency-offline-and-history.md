# Concurrency, offline queueing and version history

Load when choosing how simultaneous edits merge or lock, designing conflict-resolution dialogs, handling offline drafting and reconnection, or specifying version-history preview and restore. Scenarios below are invented starting examples.

## Match the concurrency model to the artifact and stakes

One merge rule does not fit every screen inside the same product. Choose by how structured the data is and what happens if two independent edits combine.

| Surface | Recommended pattern | Why |
| --- | --- | --- |
| Free-text prose, shared notes, open canvases | Seamless automatic merge (character/block or object-attribute CRDT/OT) with calm inline presence | Edits in separate sentences or objects rarely violate invariants; blocking locks break writing flow |
| Structured forms, financial, legal, scheduling or clinical records | Hold half-typed inputs local with active-editor attribution or auto-expiring soft field/row locks while online, plus explicit conflict resolution if offline edits collide | Streaming live partial keystrokes (for example typing `"10"` on the way to `"100"`) risks someone reading and acting on an unfinished value; silently merging two partial edits produces a record neither person intended |
| Lightweight status boards, checkboxes, tags or assignments | Optimistic instant updates with recent-author attribution; lightweight conflict notice only on near-simultaneous conflicting flips | Speed matters and changes are cheap to reverse, while attribution explains why a card moved |

Never use silent last-write-wins on shared structured rows or long-form inputs: losing ten minutes of careful edits with no warning destroys trust in the tool.

Two companion safeguards keep concurrent editing predictable:

- **Scope Undo to the local user.** Pressing `Cmd+Z` / `Ctrl+Z` reverses only the user's own recent edits, never quietly undoing a teammate's work elsewhere in the document.
- **Expire soft locks automatically.** If a screen uses active-editor soft locks on structured fields or rows, release them automatically after brief inactivity or disconnect and provide a clear override/take-over path for admins so a closed laptop never strands a record.

## Designing explicit conflict resolution

When two edits collide on the same field, row or invariant-bound record (especially after someone reconnects from offline):

1. **Preserve both versions visibly.** Show local changes beside or directly against the remote changes with author names, timestamps and clear field-level highlighting of what actually differs.
2. **Offer plain, unambiguous actions.** Use concrete choices such as **Keep my version**, **Accept [Name]'s version**, or **Edit combined result** — never vague buttons like "Overwrite" or "Continue".
3. **Keep scope tight.** Resolve only the colliding fields or rows so non-conflicting work elsewhere in the document syncs automatically without forcing a manual review of the entire file.
4. **Confirm resolution cleanly.** Once resolved, clear the conflict badge and record the resolution in version history so teammates can see what won and why.

## Local-first offline UX and reconnection

Network drops are normal on trains, planes and shaky office Wi-Fi. Treat the local copy as working state and the network as an asynchronous sync channel.

- **Never block reading or drafting with a disconnect modal.** Apply local edits optimistically and persist them locally (for example IndexedDB or local storage) so a refresh or brief outage never wipes work.
- **Use one calm, unmistakable sync indicator.** Keep a compact header or toolbar pill with clear states: `Saved`, `Saving...`, `Offline, pending edits queued`, and `Sync conflict (1)`. Reserve banners or dialogs strictly for errors that require user action.
- **Degrade only network-dependent actions.** While offline, disable or label actions that truly need the server (such as inviting new members, publishing externally, or running a live permission check) while keeping local editing and reading open.
- **Warn on tab close only while unsynced.** Register a close/navigation warning only when local queued mutations have not yet reached the server; stay completely silent once everything is synced.
- **Reconcile visibly on reconnect.** When the connection returns, drain the local queue, briefly show `Syncing N queued changes...` then `All changes synced`, and route any true collision to the explicit conflict view rather than silently discarding local drafts.

## Version history: grouping, preview and safe restore

Raw per-keystroke save logs are unreadable, and destructive rollbacks turn a safety net into a hazard.

- **Group autosaves into human checkpoints.** Collapse rapid edits into editing sessions (for example separated by idle breaks or author switches) alongside explicit named milestones ("Budget sent to finance"). Show author(s), timestamp and a short summary of what changed.
- **Show attributable diffs.** Highlight additions and deletions with clear visual cues (not color alone — pair strikethrough, badges or side-by-side labels with author attribution) so reviewers can compare before acting.
- **Preview in read-only mode first.** Clicking an older checkpoint opens a read-only preview with a persistent top bar (`Viewing snapshot from Tue 14:20 — [Restore snapshot] [Back to current]`) so nobody confuses a past snapshot with the live document.
- **Restore by appending a new top version.** Clicking **Restore** creates a brand-new current checkpoint containing the older content (`Restored version from Tue 14:20 by Sam`), leaving all intervening versions intact. That makes an accidental rollback one click to undo and preserves a complete audit trail for teammates whose recent edits were superseded.
