# Presence, cursors, follow mode and restraint

Load when designing collaborator avatars, live cursors, selection outlines, follow or spotlight mode, or deciding whether a product should show live presence at all. Scenarios below are invented starting examples.

## First check: should live presence exist here?

Presence earns its place when seeing who is nearby prevents duplicate work, helps coordinate edits, or supports live review. Omit live presence chrome when:

- **Single-user multi-device apps.** A personal journal, budget or task tracker synced across one person's phone and laptop has no second collaborator; adding avatar stacks, cursors or comment threads creates clutter without a job. Focus on local-first offline edits, quiet sync state, and safe same-user multi-device conflict resolution instead.
- **Published or external read-only pages.** Quarterly reports, public docs, client proposals or confidential briefs shared via view-only links should stay quiet. Showing live viewer avatars or cursors distracts readers and exposes external recipients' identities or reading behavior across trust boundaries (for example competing bidders, clients, investors or tenants seeing who else is active right now). Offer a private async feedback or Q&A channel instead of co-editing chrome, and stop there—do not bolt collaboration features onto a read-only broadcast.
- **Strictly asynchronous handoffs.** If work passes sequentially from drafter to reviewer, lightweight "Last edited by..." metadata and comment threads beat live moving pointers.

## Bounding avatar stacks

An unbounded strip of overlapping circles breaks toolbars and pushes primary actions off screen as soon as a dozen people open a link.

- **Cap visible avatars at roughly 3 to 5** (starting point) sorted by activity (active editors first, then recent viewers), followed by a compact `+N` overflow button.
- **Make the overflow useful.** Opening `+N` lists everyone present with their role (`Editing`, `Viewing`, `Idle`), the section or slide they are on, and a jump-to or follow control where appropriate.
- **Keep identity colors consistent and restrained.** Assign each person one accessible accent color for the session and reuse it across their avatar ring, cursor, text caret, and light tinted selection outline so users recognize collaborators without reading every label and without turning the document into visual noise.
- **Separate live presence from durable access.** The avatar stack shows who is active right now; keep who has permission to view or edit inside the Share/Access control so users never confuse an empty presence bar with a private document.
- **Never rely on color alone.** Pair colored outlines and carets with initials or a compact name label on active edit or focus.

## Calming live cursors and selection indicators

Ephemeral presence (cursors, viewport, hover state) must stay separate from durable document state and must never block the person trying to read or type.

- **Normalize coordinates to the artifact, not the window.** Anchor remote cursors to document blocks, text offsets, table cells or canvas coordinates so pointers land on the right element across different screen widths and zoom levels.
- **Throttle transmission and interpolate locally.** Smooth remote movement client-side rather than jittering raw network ticks.
- **Fade idle cursors quickly.** After roughly 5 to 10 seconds of stillness (starting point), fade the name pill first and then the pointer so parked cursors do not sit on top of sentences or form inputs.
- **Keep collaborator tags clear of readable text.** Never position a floating name pill directly on top of adjacent lines of prose or table cell values. In text documents, anchor active-editor indicators in the left gutter/margin, on a dedicated block header, or in a cleared gap above a block; in tables, attach a thin cell border with a compact corner or header badge so cell numbers stay fully legible.
- **Adapt to surface density.** On spatial canvases (whiteboards, diagrams, floorplans), remote pointers aid pointing and discussion. In prose editors and dense data tables, prefer subtle carets or cell outlines with non-overlapping author badges over free-floating arrows, and keep active typing uncluttered.
- **Always provide a Focus / Hide cursors toggle.** Let any user mute remote pointers locally in one click (without affecting anyone else) when they need to read or write without motion noise.

## Opt-in Follow and Spotlight mode

Following a teammate's viewport helps during live walkthroughs and design reviews, but hijacking someone's screen without consent feels disorienting.

- **Opt-in by default.** Clicking a collaborator's avatar (or accepting a presenter's "Spotlight me" invite) locks the viewport to theirs; never yank everyone's viewport silently when someone joins or clicks a slide.
- **Show an unmistakable active cue.** Frame the viewport with a thin border in the followed person's color and show a compact pill (`Following Elena — scroll or click to stop`).
- **Break away immediately.** Any local scroll, pan, zoom, click or `Esc` ends Follow mode at once, returning full control without requiring the user to hunt for a Stop button.
- **Handle departure cleanly.** If the followed person closes the tab or goes offline, exit Follow mode quietly with a brief status note rather than freezing the follower's viewport.
