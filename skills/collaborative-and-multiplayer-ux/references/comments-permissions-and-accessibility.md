# Comments, mentions, permissions and accessible collaboration

Load when designing anchored comment threads, orphaned-anchor fallbacks, resolve/reopen workflows, permission-aware `@mentions`, coalesced activity notifications, role-degraded views, or keyboard and screen-reader collaboration behavior. Scenarios below are invented starting examples.

## Anchored comment threads and orphaned context

Comments work when they stay bound to the exact passage, cell or canvas object being discussed rather than drifting into an unrelated chat sidebar.

- **Bind threads to relative anchors.** Highlight the annotated text range, table cell or canvas pin and visually connect active selection in the document to the corresponding card in the margin or drawer (scrolling gently into view on click without jarring jumps).
- **Handle edited or deleted anchors gracefully.** When the anchored text is rewritten or deleted, never let the discussion vanish silently. Mark the thread as detached/orphaned and retain a faint quoted excerpt of what was originally highlighted (`Original text removed: "Ship phase two in October"`) so reviewers still understand the conversation.
- **Separate Resolve from Delete.**
  - **Resolve** is a lightweight, optimistic action (one click) that closes the discussion and collapses it out of the active workspace so open feedback stays scannable.
  - **Resolved threads remain inspectable** through a clear `Resolved` filter or archive drawer; **Delete** is reserved for spam or accidental empty posts.
  - **Reopen** restores a resolved thread back to open view and appends a brief system line (`Maya reopened this thread`) so collaborators know why it returned.
- **Keep active threads scannable.** Collapse long reply chains after a few replies with an expand toggle, and show lightweight typing/reply presence inside an open thread when two people respond at once to prevent duplicate answers.

## Permission-aware `@mentions`

Mentions bridge asynchronous collaboration and external notifications; poorly designed mentions break on delete or leak dead links.

- **Accessible typeahead on `@`.** Open a floating listbox anchored near the caret supporting fuzzy matching on name and handle, keyboard navigation (`Up`/`Down`/`Enter`/`Esc`), and secondary metadata (role or team) to disambiguate matching names.
- **Atomic mention chips.** Insert the chosen person as a single non-editable inline token (`@Devon`) so one `Backspace` removes the whole chip cleanly instead of leaving half-deleted text.
- **Check access inline before notifying.** If the author mentions someone who does not have permission to view the artifact, surface an inline notice right inside the composer or right after selecting the mention (`Devon cannot view this document — [Grant view access] [Mention without sharing]`), or offer a request-access route when the author cannot grant permissions themselves. Never silently email a 403 link.

## Coalescing collaborative notifications

Real-time editing generates dozens of micro-events per minute; firing a notification per keystroke or cell edit trains teammates to mute the product completely.

- **Coalesce bursts by object and time window.** Batch rapid edits or consecutive replies on the same document/thread into one grouped update (`3 new replies on "Pricing table"` or `Elena updated 6 rows in Q2 Inventory`) rather than sending an alert per change.
- **Prioritize direct intent.** Route direct `@mentions`, assigned action items and replies to a user's own thread higher than passive document edits; default broad watcher notifications to batched digests or quiet in-app activity items.
- **Respect active presence.** Suppress email or push alerts for a thread the recipient is actively viewing in the foreground right now.

## Upfront role degradation (no 403 surprises)

Role differences (`Viewer`, `Commenter`, `Editor`, `Owner`) should be legible the moment the page opens, not discovered via error dialogs after work is attempted.

- **Match controls to capability upfront.** For View-only users, hide or cleanly disable editing toolbars and destructive actions (such as Resolve if restricted to editors/authors) and show a calm status badge (`View only`) paired with a direct **Request edit access** button.
- **Explain disabled controls concisely.** When a control stays visible for discoverability (such as a disabled Resolve button), attach a short tooltip or accessible description stating who can perform it rather than leaving it mysteriously inert.
- **Handle live permission downgrades safely.** If an admin downgrades someone from Editor to Viewer while they have unsaved edits, preserve their unsynced text locally so they can copy or export it rather than wiping the buffer on a 403 response.

## Keyboard and screen-reader collaboration access

Sight-only indicators (floating cursors, colored highlights) leave assistive-technology users blind to collaboration, while naive live regions turn active editing into unusable noise.

- **Expose annotations programmatically.** Associate annotated text or elements with their comment or suggestion thread using semantic roles and linking attributes (such as `aria-details` or explicit accessible descriptions) so screen readers announce that a comment exists when focus enters the passage.
- **Provide lossless keyboard jump-and-return.** Let keyboard users move from an annotated passage into its comment thread (and back to the exact caret or element position with `Esc` or a return control) without losing their place in the document.
- **Never stream remote keystrokes or cursor moves into `aria-live="assertive"`.** Continuous live-region updates interrupt reading and typing. Instead:
  - Keep remote edits silent by default while preserving the local user's DOM focus and caret stability when incoming patches apply.
  - Use a pre-mounted `aria-live="polite"` region strictly for sparse, meaningful transitions (such as sync status shifting to offline, a conflict arriving, or a collaborator joining/leaving when announcements are enabled).
  - Offer an on-demand presence query or accessible Collaborators button (`3 teammates here: Elena editing Intro, Sam viewing Budget`) so screen-reader users can check who is present whenever they choose.
