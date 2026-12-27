---
name: collaborative-and-multiplayer-ux
description: >-
  Use when designing, building, reviewing or fixing multi-user collaboration in a shared document, canvas, table or workspace, in any words - "too many cursors on screen", "people overwrite each other's edits", "live presence and avatars", "follow mode", "anchored comment threads", "@mention permissions", "offline sync queue for a team app", "version history and restore", "view-only users hit permission errors". Covers deciding whether multiplayer UI belongs at all, bounded presence and follow mode, matching concurrency and conflict resolution to data stakes, local-first offline queues, anchored comments and permission-aware mentions, non-destructive version history, upfront role degradation, and calm screen-reader support. Not for single-user autosave, undo or bulk selection (interface-behavior), autonomous background agents (agent-interface-design), interactive AI copilots (ai-interaction-design), standalone message copy (ux-microcopy), or general focus audits (ui-polish-pass).
---

# Collaborative and multiplayer UX

Good collaboration stays quiet: people see who is nearby without losing sight of their own work, keep editing when the network blinks, never lose changes to a silent overwrite, and can reverse a rollback without wiping a teammate's edits. The default draft does the opposite: it coats text with floating cursor tags, freezes reading behind an offline spinner, overwrites structured fields silently, sends dead-link `@mention` emails, exposes viewer presence across privacy boundaries, or bolts multiplayer chrome onto a single-user or published read-only page.

## Load only what the task needs

Read only the single reference file that matches the request. If Decision 1 rules out multiplayer chrome (a single-user personal tool or a published read-only page), stop there—do not load the other references or design conflict modals, history timelines or comment systems the product does not need. On a polish of a sound spec, keep the author's structure and length.

## Do not produce

- Live cursors, avatar stacks, follow buttons or co-editing chrome on a single-user personal app (even one synced across the user's own devices) or on an external published read-only page.
- Live viewer presence exposed across trust boundaries (external clients, bidders, investors, patients or tenants who should not see one another reading).
- Unbounded avatar rows, permanent idle cursors, or floating collaborator name pills overlapping lines of prose or table cell values.
- Live character-by-character broadcasting of half-typed values inside structured or safety-critical forms (where an incomplete number or entry could be misread and acted on before submission).
- Silent last-write-wins overwrites on shared structured records, permanent locks stranded on disconnect, or global undo that reverses a teammate's edits.
- Blocking "Connection lost" modals that freeze reading or local drafting, or silent tab closure while unsynced local edits remain queued.
- Version restore that deletes intervening history instead of saving the restored snapshot as a new top version.
- Active edit toolbars shown to view-only users that throw a permission error only after they type or save.
- `@mentions` that email teammates without access before checking permissions inline, or alerts fired on every keystroke or cell edit.
- Remote cursors or typing streamed into `aria-live="assertive"`, or incoming patches that steal focus.
- Over-expanded rewrites of an already-sound collaboration spec, or invented adoption/error numbers (numbers below are starting points).

## When to use

- Designing, building, critiquing, laying out or polishing shared workspaces where multiple people view, comment on or edit the same artifact synchronously or asynchronously.
- Deciding whether a screen should have multiplayer presence and co-editing at all, or stay calm and read-only / single-user.
- Specifying presence bars, cursor placement and fading, follow mode, concurrency and conflict handling, offline queueing, anchored comments, `@mentions`, version history, role degradation and accessible collaboration.

## When not to use

- Single-user autosave, drafts, undo, settings or bulk selection: `interface-behavior`, if installed.
- Autonomous software acting for a user while they are away: `agent-interface-design`, if installed.
- Interactive human-plus-AI copilots, citations or generative cards: `ai-interaction-design`, if installed.
- Rewriting individual error strings or button labels alone: `ux-microcopy`, if installed.
- General Tab order, focus-ring contrast or visual polish unrelated to collaboration: `ui-polish-pass` or `design-critique`, if installed.
- A targeted question needs only the matching decision, not the full list. Explicit instructions, privacy rules, platform conventions or an existing design system beat defaults here.

## When facts are missing

Infer group size, artifact type, trust boundary (internal teammates versus external recipients), and the cost of a wrong merge from the brief; state assumptions in one line only when needed. Never invent usage stats; use realistic sample data for builds and placeholders in specs.

## Decisions, in order

Start at the decision the request touches, and stop as soon as the question is answered.

1. **Confirm multiplayer UI earns its place.** Default: skip live avatars, cursors, follow mode and co-editing on single-user personal apps (even across one person's own devices) and on published external read-only pages. Match what those products actually need instead: quiet local-first sync plus simple same-user offline conflict recovery for solo multi-device tools; calm read-only presentation plus a private async Q&A or feedback path for external broadcast pages. Never expose viewer presence across external trust boundaries.
2. **Keep presence calm, bounded and clear of text.** Default: cap visible header avatars at roughly 3 to 5 plus a `+N` overflow list of everyone's status, separate live presence from durable Share/Access permissions, reuse one restrained accent color per collaborator across avatar, caret and light tinted selection, position cursors in artifact coordinates, and fade idle cursors after roughly 5 to 10 seconds. Place collaborator name tags in a gutter, block header, or non-overlapping margin—never floating over adjacent lines of body text or cell values. Include a local **Hide cursors** (focus) toggle. Make **Follow / Spotlight** opt-in with an active banner and instant breakaway on any local scroll, pan, zoom or click. See [presence and awareness](references/presence-and-awareness.md).
3. **Match concurrency handling to data structure and error stakes.** Default: separate ephemeral state from durable content, scope `Undo` strictly to the local user's own recent edits, and pick the merge model by what breaks if edits combine:
   - *Free text or open canvas:* seamless character- or block-level automatic merge with calm inline presence.
   - *Structured forms or safety-/finance-critical records:* keep edits local while typing (show `"Editing..."` attribution rather than streaming half-typed values), use soft field/row locks that auto-expire on idle or disconnect, and surface explicit field-level conflict review (**Keep mine / Accept theirs / Merge**) whenever offline or concurrent edits collide—never silent last-write-wins or blind partial field mixing.
   - *Quick status toggles or boards:* fast optimistic updates with recent-author attribution and a lightweight collision cue only if two people flip the same item nearly simultaneously.
   See [concurrency, offline and history](references/concurrency-offline-and-history.md).
4. **Stay usable offline and honest about sync.** Default: apply edits locally at once, persist them locally, and show one quiet ambient sync cue (`Saved`, `Saving...`, `Offline, pending edits queued`, `Sync conflict`) without blocking reading or drafting. Warn on tab close **only** while unsynced local changes remain; stay silent once synced. Reconcile queued edits visibly on reconnect and route only true collisions to conflict review. See [concurrency, offline and history](references/concurrency-offline-and-history.md).
5. **Anchor comments stably, separate Resolve from Delete, and coalesce alerts.** Default: anchor threads to exact text ranges, cells or canvas objects; if the target is deleted later, keep the thread readable as detached/orphaned with its originally quoted excerpt. **Resolve** collapses a thread out of active view into a toggleable resolved filter (never deletes it), and **Reopen** restores it with an event line. Batch rapid edits and replies per object/window instead of emailing or pinging watchers on every edit. See [comments, permissions and accessibility](references/comments-permissions-and-accessibility.md).
6. **Make `@mentions` atomic and permission-aware.** Default: keyboard-accessible `@` typeahead with disambiguating role/handle; insert as one non-editable atomic token deleted in a single backspace. Check view access inline at compose time and offer a direct grant-access or request-access prompt before sending a dead link.
7. **Keep version history grouped, previewable and non-destructive.** Default: group continuous autosaves into readable session checkpoints and named milestones with author attribution and clear diffs (not color alone). Clicking a past checkpoint opens read-only preview mode with an unmistakable top banner. **Restore** saves that older state as a **new top version** so accidental rollbacks remain reversible and intervening edits stay auditable.
8. **Degrade roles upfront and keep assistive tech calm.** Default: hide or clearly disable edit controls for viewers and commenters (with a reason tooltip and direct **Request edit access** action) rather than failing on save, and preserve unsynced text locally if someone is downgraded mid-session. Link annotated text to its thread programmatically (for example via `aria-details` or semantic annotation roles) with lossless keyboard jump-and-return. Never stream remote cursors or keystrokes into `aria-live="assertive"`—keep incoming edits silent without stealing focus, use polite regions only for sparse state changes, and provide an on-demand collaborators list. See [comments, permissions and accessibility](references/comments-permissions-and-accessibility.md).

## Judgment calls

- **Tables vs spatial canvases.** Default: show active cell/row outline and compact non-overlapping author badges in dense grids, hiding floating pointer arrows by default. Use live pointers on spatial canvases where pointing communicates intent.
- **Live streaming vs commit-on-save in structured records.** Default: stream live keystrokes in prose notes; hold half-typed values local (showing only who is editing the field) in clinical, financial or rule-bound forms until committed.
- **Polishing a sound spec.** Default: affirm what works in a few concise lines, keep the author's headings and structure intact, and limit edits to two or three real missing edge cases—never expand a tight spec into a catalog of extra features.
- **Solo sync vs team multiplayer.** Default: keep single-user multi-device advice focused tightly on quiet local-first sync and lightweight same-user conflict handling; do not import team presence, roles or threads.

## Output

- Deliver what was asked first, scaled tightly to the question.
- For **build** tasks: one self-contained HTML file whose key states (capped presence, non-overlapping cursor/selection tags, quiet sync pill, conflict diff, history preview or open/resolved comments) read clearly inside the first 1280×800 viewport with restrained tints and zero text overlap.
- For **critiques**: rank findings worst-first with concrete fixes, and name what is worth keeping.
- For **polishes of strong specs**: preserve the author's structure and brevity; make only surgical, justified edits.
- For **word-capped or paste-ready replies**: obey the cap strictly with no preamble, headings or closing offers.

## Quick checks

- Does multiplayer chrome genuinely belong here, or should it stay single-user or calm read-only?
- Are avatars capped with overflow, idle cursors faded, collaborator tags clear of prose lines, and follow mode instantly escapable?
- Does the concurrency model match the data stakes (no live half-typed values in critical forms, no silent overwrites, auto-expiring soft locks, local-only undo)?
- Can people keep working offline with a quiet queued count and a tab-close warning only while unsynced?
- Do comments preserve orphaned excerpts, separate Resolve from Delete, coalesce alerts and check `@mention` permissions inline?
- Does version restore preview read-only first and append a new top checkpoint?
- Do viewers get upfront role affordances plus Request Access, and are screen readers protected from assertive live-edit noise?

## References

- [presence-and-awareness.md](references/presence-and-awareness.md): load only when designing avatar stacks, cursor placement and fading, focus toggles, follow/spotlight mode, or deciding whether presence belongs.
- [concurrency-offline-and-history.md](references/concurrency-offline-and-history.md): load only when choosing merge vs lock models, designing conflict resolution, offline queues and reconnect states, or version history preview and restore.
- [comments-permissions-and-accessibility.md](references/comments-permissions-and-accessibility.md): load only when designing anchored comments, orphaned anchors, resolve/reopen, permission-aware `@mentions`, alert coalescing, role degradation, or screen-reader/keyboard collaboration.
