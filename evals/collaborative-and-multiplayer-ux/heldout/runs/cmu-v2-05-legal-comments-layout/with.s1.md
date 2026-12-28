**Assumptions:** Meridian Counsel hosts contract review among internal reviewers (`Owner`, `Editor`, `Commenter`, `Viewer`), with optional external vendor counsel access gated by an explicit thread visibility scope (`Internal only` vs. `Shared with vendor`). No live viewer presence or internal-only threads cross external trust boundaries; illustrative names, clauses, and defaults (e.g., collapse thresholds) are starting placeholders, not usage metrics.

---

## 1. Thread Placement & Clause Linking

### Layout & Viewport Behavior
- **Wide viewport (desktop):** Threads sit in a dedicated **right-hand annotation rail** aligned vertically alongside the contract body—never floating over clause text or table values.
  - The focused/active thread card aligns its top edge with its anchored passage.
  - Nearby cards stack in document order with consistent spacing and shift downward smoothly when another card expands, without overlapping neighbors.
  - Keep a hairline connector or matched accent border between the active text highlight and its card.
- **Narrow viewport / high zoom / mobile:** The rail collapses so contract reading measure stays intact. Annotated passages show a compact inline count trigger (e.g., `2 comments`) that opens a non-modal drawer or bottom sheet focused on that thread, with an explicit **Back to clause** control.
- **Scroll & selection behavior:**
  - Clicking an inline highlight scrolls its thread card into view (if clipped in the rail) and marks both as active.
  - Clicking a thread card gently scrolls its anchored passage into view (`block: "nearest"` or a modest top offset) without jarring jumps.
- **Card scannability:**
  - Show the root comment plus the most recent replies; collapse chains longer than ~3–4 replies behind a `Show N earlier replies` toggle.
  - Inside an open thread, show lightweight active-reply attribution (`Priya is replying…`) to prevent duplicate answers.

### Data Model & Clause Binding
Each thread stores:
- `clause_id` — immutable block identifier (never the display section number like `§ 8.2`, so renumbering never breaks the link).
- `anchor_range` — start/end offsets relative to `clause_id` (tracking text edits via the editor's relative position/CRDT/OT markers).
- `quoted_text` — immutable snapshot of the highlighted string (plus brief surrounding prefix/suffix context) captured when the thread was created.
- `display_ref` — live section label derived from the document tree (e.g., `§ 8.2 Liability Cap`).
- `anchor_state` — `"attached"` | `"modified"` | `"orphaned"`.
- `visibility` — `"internal"` | `"shared"` (displayed clearly on every card header when external counsel has access to the contract).

**Overlapping or multi-thread spans:** Multiple threads targeting overlapping or identical wording retain separate thread IDs, render subtle layered highlight tints without losing text contrast, and keep each card labeled with its clause ref and truncated excerpt (e.g., `§ 8.2 · "aggregate liability..."`). Clicking an overlapping span opens the topmost active thread card with a compact switcher (`1 of 2 threads on this text`).

---

## 2. Edited, Renumbered, or Deleted Commented Clauses

| Event | Anchor State | Visual & Thread Behavior | Actions Available |
| :--- | :--- | :--- | :--- |
| **Text inserted/deleted outside the span** | `attached` | Relative offsets shift automatically; highlight stays bound to the exact phrase. | All normal actions. |
| **Clause moved or renumbered (`§ 8.2` → `§ 9.1`)** | `attached` | `clause_id` stays unchanged; card header updates live to `§ 9.1` without orphaning. | All normal actions. |
| **Anchored phrase edited in place** | `modified` | Highlight stays on the updated span; card shows a muted `"Text edited since comment"` line with an expandable comparison (`Original: "12 months of fees"` vs. current text) so reviewers verify whether the concern is resolved. | Normal reply, `@mention`, Resolve, Reopen, jump-to-clause. |
| **Partial deletion inside span** | `modified` | Active range shrinks to the remaining characters while preserving the full original `quoted_text` snapshot inside the card. | Normal actions. |
| **Full anchored phrase or entire clause deleted** | `orphaned` | **Never delete or hide the thread.** Retain it in the rail with a muted excerpt banner: `Original text removed (§ 8.2): "Vendor may subcontract without prior written consent."` Leave a faint, non-intrusive marker at its former boundary between neighboring clauses (and list it under the `Detached` filter). | Reply, `@mention`, Resolve, Reopen, and **Jump to former location** (targets the deletion marker/parent section, never a dead anchor). |

---

## 3. Permission-Aware `@Mention` Input

### Trigger & Accessible Typeahead
- Typing `@` at the start of a line or after whitespace opens a floating listbox (`role="listbox"`) anchored below the caret (flipping above if near the bottom viewport edge).
- Supports fuzzy matching on full name, handle, and role/team.
- Each `role="option"` displays disambiguating metadata: **Full name**, **role/team**, **org badge** if external (`External · Acme`), and an inline **`No access`** tag when the person cannot view this contract.
- **Keyboard handling:**
  - `ArrowDown` / `ArrowUp`: move active option (`aria-activedescendant` tracks selection while focus stays in the input).
  - `Enter` / `Tab`: insert selected mention.
  - `Esc`: dismiss the typeahead only (keeps composer open and draft intact).
- Show explicit empty/loading states (`Searching directory…`, `No matching people`) rather than silently closing.

### Atomic Mention Token
- Selecting a person inserts a **non-editable inline token** (`contenteditable="false"`, bound to `user_id`, rendered as `@Devon Park`).
- One `Backspace` (or `Delete` directly before the chip) removes the entire chip cleanly—no partial `@Dev` text left behind.
- `ArrowLeft` / `ArrowRight` steps over the chip as a single unit.

### `@Mentioning` Someone Without Document Access
Check view permission **inline before posting**—never silently send an email containing a dead 403 link.

1. **Immediate inline notice in the composer** right below the input (grouped if multiple people lack access), scoped to what the author is allowed to do:
   - **Author can share/manage access (`Owner` or authorized `Editor`):**
     > `Devon Park cannot view this contract — [Grant view access]  [Mention without sharing]`
     - *Grant view access:* Grants View access (with Undo). If the user is external and the contract or thread is internal-only, block or require explicit scope confirmation first: `Devon Park is external and cannot be added to an internal-only thread.`
     - *Mention without sharing:* Keeps the chip in the comment (visually muted with tooltip `Does not have access; not notified`), posts **no** email/push alert, and leaves the mention readable as context for people who do have access.
   - **Author cannot manage access (`Commenter` or restricted `Editor`):**
     > `Devon Park cannot view this contract — [Request access for Devon]  [Mention without sharing]`
     - *Request access for Devon:* Notifies document owners to grant access; holds any notification to Devon until access is granted.
2. **Send guard:** If the author clicks Post or presses `Cmd/Ctrl+Enter` while an unresolved no-access mention has no choice selected, block submission and move focus directly to the inline decision prompt.
3. **Server-side re-check on submit:** Re-verify permissions on POST in case access changed while drafting; if revoked/changed, return the draft intact with the same inline choice rather than throwing a generic error.

---

## 4. Resolve / Reopen Workflow, Role Bounds & Alerts

### Filter Bar & State Transitions
Rail header provides concise filter tabs with live counts: `Open (N)` | `Resolved (N)` | `Detached (N)`.

- **Resolve (distinct from Delete):**
  - Optimistic one-click action (`Resolve` button on thread header).
  - Moves the thread out of `Open` into `Resolved`, dims/removes its body highlight while in `Open` view (reappearing faintly when viewing `Resolved`), and appends a system line: `Maya Chen resolved this thread · 2:14 PM`.
  - Never deletes content or breaks audit history.
- **Reopen:**
  - Available on every resolved thread (`Reopen` button).
  - Restores the thread to `Open`, restores its highlight (or keeps it in `Detached` if `anchor_state === "orphaned"`), and appends a non-editable system line: `Maya Chen reopened this thread · 2:18 PM`.
- **Delete:**
  - Reserved strictly for spam, accidental duplicates, or empty posts.
  - Placed inside the thread `…` overflow menu (never as an equal visual peer beside Resolve) and requires confirmation (or offers a short Undo toast).
- **Offline / failure handling:**
  - Offline Resolve/Reopen updates optimistically and displays a subtle `Pending sync` tag on the thread card.
  - If the server rejects the transition (e.g., permission changed), roll back the thread state cleanly with an inline error notice on that card—never revert silently.

### Upfront Role Degradation (No 403 Surprises)
- **`Viewer`:** Show a calm `View only` badge in the header plus a direct **Request edit access** action. Hide edit toolbars and composer; disable Resolve/Reopen if shown for context, with a concise reason tooltip / `aria-describedby` (`Only editors or the thread author can resolve`).
- **`Commenter`:** Show comment/reply controls. On threads where policy restricts resolution, keep `Resolve`/`Reopen` disabled with an accessible reason (`Only editors or the thread author can resolve`).
- **Mid-session downgrade:** If a user's role drops while they have an unsaved comment or edit, preserve their unsynced draft locally so they can copy or export it rather than wiping the buffer on a 403.

### Notification Coalescing
- Batch rapid replies and consecutive edits per clause/thread and time window into one grouped update (e.g., `3 new replies on § 8.2 Liability Cap`) rather than sending one email per action.
- Prioritize direct `@mentions`, replies to the user's own thread, and `Reopen` events affecting them over passive edits; default broad watchers to quiet activity entries or batched digests.
- Suppress push/email alerts for a thread the recipient is actively viewing in the foreground.

---

## 5. Keyboard & Screen-Reader Behavior

### Landmarks & Programmatic Linking
- **Reading order:** Keep the contract body (`<main>` or `<section aria-label="Contract text">`) **before** the annotation rail (`<aside aria-label="Review comments">`) in the DOM so browse mode and Tab never bounce unpredictably after every sentence.
- **Span-to-thread binding:** Annotated text uses semantic mark markup (`<mark>` / `role="mark"`) with `aria-details="<thread-id>"` referencing the matching thread container (`role="region"` with an accessible name such as `Comment thread on § 8.2 Liability Cap, 3 replies, open`).
  - Include a brief accessible description / visually hidden cue when focus enters the span (e.g., `has open comment thread`, `2 open threads`, or `comment detached from deleted text`).
  - Detached threads announce `Detached from deleted text in § 8.2; original text: "…"`.

### Lossless Keyboard Jump-and-Return
- **Clause → Thread:** A discoverable focusable action button on the active highlight (plus shortcut, e.g., `Alt+Shift+C` / `Option+Cmd+M`) jumps focus directly to the thread heading/container (not straight into a destructive button or input).
- **Thread → Exact Clause Position:** Clicking **Back to clause** (or pressing `Esc` at the top level of the thread) restores focus to the **exact originating span and caret offset** inside the contract—never dumping focus at the top of the document.
- **Nested `Esc` precedence:**
  1. First `Esc`: dismiss open `@mention` listbox or `…` menu (keeps composer focus and draft).
  2. Second `Esc`: exit inline composer/edit (keeps draft quietly or warns only if discarding unsaved changes) and return focus to the thread card header.
  3. Third `Esc`: return focus from the thread card to the exact originating clause span/caret (or previous trigger on mobile drawer).
- **Stepping between threads:** Provide focusable **Previous comment** / **Next comment** buttons in the rail header (plus shortcuts `Alt+[` / `Alt+]`) that traverse strictly the active filter (`Open`, `Resolved`, or `Detached`) in document order, focusing the thread header and gently scrolling its clause into view.

### Quiet Live Regions (Zero Live-Alert Flooding)
- **Never** pipe remote cursors, remote keystrokes, typing indicators, live selection highlights, or rapid edits into `aria-live="assertive"`.
- **Silent remote patching:** Apply incoming clause edits and replies without stealing DOM focus or shifting the local user's caret or scroll anchor.
- **Single pre-mounted polite region (`aria-live="polite" aria-atomic="true"`, visually hidden)** reserved strictly for sparse, actionable state transitions:
  - Local user action confirmations (`Thread resolved on § 8.2. 4 open remaining.`, `Thread reopened on § 8.2.`, `Mentioned Devon Park without sharing.`)
  - Sync / role transitions (`Offline — changes saved locally.`, `Your access changed to view only; draft preserved locally.`)
  - Coalesced arrival cues at most once per active-thread update batch (`2 new replies in this thread`)—never per keystroke.
- **Assertive (`role="alert"`)** reserved strictly for immediate action-blocking failures (e.g., failed POST with no offline queue, or clicking Send with an unresolved no-access `@mention`).
- **On-demand summary trigger:** A focusable header button (`Reviewers & status`) announces active presence and thread counts only when requested (e.g., `2 reviewers here: Elena editing § 4.1, Sam viewing § 8.2. 4 open threads, 1 detached.`).

### Focus & Announcement Matrix

| Interaction | Focus Destination | Announcement Policy |
| :--- | :--- | :--- |
| Enter annotated clause span | Remains at span/caret | Span text + semantic cue (`open comment thread`) via `aria-details` |
| Activate `Jump to thread` / `Alt+Shift+C` | Thread card heading | `Comment thread on § 8.2 Liability Cap, 3 replies, open` |
| Type `@` in composer | Remains in composer | `aria-activedescendant` reads active option (name, role, `No access`) |
| `Backspace` on `@Devon Park` chip | Remains in composer | `Removed Devon Park` (polite) |
| Click `Send` with unresolved no-access mention | Inline decision prompt | `role="alert"`: `Choose whether to grant access or mention without sharing` |
| Click `Resolve` inside thread | Moves to next open thread header (or `Open` empty state) | Polite: `Thread resolved on § 8.2. 3 open remaining.` |
| Press `Esc` (top level of thread) / `Back to clause` | Exact originating span & caret | Silent (standard browse/edit focus readout) |
| Remote collaborator edits another clause | Unchanged | Silent (no live announcement) |
| Click `Reviewers & status` button | Opens popover/summary | Reads current collaborators + thread counts on demand |
