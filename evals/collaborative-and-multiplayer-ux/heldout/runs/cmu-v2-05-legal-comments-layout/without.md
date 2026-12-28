# Meridian Counsel — Comment Threads, @Mentions, Resolve/Reopen & Accessibility Spec

This spec defines the interaction, state, access-control, and assistive-technology behavior for collaborative vendor-contract review on Meridian Counsel. All decisions favor legal auditability (never silently losing wording or granting access) and calm review ergonomics (never stealing focus or flooding screen readers).

---

## 1. Layout & Where Threads Sit

### Desktop / Wide Viewport (`>= 1024px`)
Two-pane review canvas with an optional collapsible clause outline on the left.

```text
+------------------------------------------------------------------------------+
| Header: Contract Title · v14 · Review Mode [Redline v] · Share · Ready Gate  |
+-------------------+-----------------------------------+----------------------+
| Outline (optional)| Contract Document (<main>)        | Comment Rail (<aside>|
| - 1. Definitions  | [65–75ch reading measure]         | [Open 5|Res 3|All]   |
| - 4. Payment      |                                   | [Jump: Next v] [...] |
| - 7. Liability [2]| 7.2 Limitation of Liability       |                      |
|                   | ...capped at [fees paid in 12m]①--|-[Thread 1: active]   |
|                   | ...exclusions apply...            |   quote · replies    |
|                   |                                   |   [Reply] [Resolve]  |
|                   | 7.3 Indemnification  [+1 whole]---|-[Thread 2: compact]  |
|                   |                                   |                      |
|                   |                                   | Unlinked clauses (1) |
|                   |                                   | -[Deleted Sec 5.4]   |
+-------------------+-----------------------------------+----------------------+
```

- **Right rail placement**: Anchored comment cards sit in a dedicated scrollable right rail (`320–380px` wide) paired with the contract canvas. Cards align vertically to their clause anchor's baseline when space permits.
- **Collision avoidance**: The **active (selected/focused)** thread snaps exactly to its anchor's vertical baseline. Sibling threads flow above/below with a `12px` minimum gap and never overlap or clip. A thin horizontal connector line highlights when a thread is hovered or focused.
- **Density control**: Inactive threads collapse to a compact preview card (clause label, author, 2-line preview, reply count, status/anchor badges). Activating a thread expands it in the rail without reflowing the contract text.
- **Narrow viewports / 200–400% zoom (`< 1024px`)**: The right rail collapses. Each commented clause shows an inline badge (`2 open · 1 resolved`). Activating it opens an inline expandable thread drawer directly beneath that clause on narrow mobile screens (preserving linear reading order) or a dismissible right-hand slide-over sheet on tablets, with zero horizontal scrolling.
- **Ordering & filters**:
  - Default sort: **Document order** (clause position → start offset → created timestamp). Optional toggle: **Most recent activity**.
  - Default filter: **`Open`**, with live counts on `Open (N)`, `Resolved (M)`, and `All (N+M)`. A separate collapsible **`Unlinked (K)`** group holds threads whose clause was deleted (always surfaced, clearly indicating whether items are open or resolved—never silently hidden).
  - Persist rail open/collapsed state, filter, sort, and announcement preferences per user. Keep unsaved draft text in session/local storage keyed by `threadId` even when switching filters, showing a small `"1 unsaved draft"` indicator on the hidden filter tab.

---

## 2. Linking Threads to Clauses (Anchor Model)

### Data Model
Every thread stores a **two-layer anchor** plus an **independent status axis**:

- **Structural anchor**: immutable `clauseId` (UUID that survives renumbering, moves, and heading edits) + `sectionLabelAtCreation` (e.g., `"Section 7.2 — Limitation of Liability"`) for human-readable history.
- **Text-range anchor** (null for whole-clause comments):
  - `quote`: verbatim text snapshot at comment creation.
  - `prefix` / `suffix`: `48` characters before and after the span for fuzzy re-anchoring.
  - `startOffset` / `endOffset`: plain-text or CRDT/OT character positions within `clauseId`.
  - `docVersion`: revision ID when created.
- **Multi-clause selections**: Anchor to the starting clause as `primaryClauseId` and store `coveredClauseIds` (ordered array) plus the full verbatim `quote` snapshot. All covered clauses highlight when the thread is active.
- **Two independent state axes**:
  - `status`: `open` | `resolved`
  - `anchorState`: `anchored` | `adjusted` | `span_removed` | `detached` (clause deleted)

*(Keeping these axes separate prevents bugs such as a detached thread accidentally appearing un-resolvable or losing its deleted-clause banner once resolved.)*

### Visual & Bidirectional Linking
- **Clause → Thread**: Clicking/activating a highlighted span or clause comment button selects the matching thread, scrolls the rail so it is visible, expands it, dims unrelated highlights, and connects the pair visually.
- **Thread → Clause**: Clicking a thread card header (or its `Back to clause` control) highlights the matching span or whole-clause left border and scrolls the contract pane so the anchor sits in the upper third, clear of sticky headers.
- **Whole-clause vs. span comments**: Whole-clause comments show a left-margin/heading pin chip (`1 comment`); span comments highlight inline text. Color is never the sole indicator—open highlights use solid tinted fills + subtle bottom border; adjusted spans use dashed amber underline; resolved spans fade to dotted neutral border (hidden in Clean Preview mode).
- **Overlapping spans**: Translucent tints stack. Activating the inline anchor trigger at the overlap opens a lightweight disambiguation popover listing each thread by snippet, author, and status (ordered innermost span first).
- **Deep links (`?thread=<id>`)**: Automatically switches the filter if the target thread is in `Resolved` or `Unlinked`, scrolls both panes, expands the thread, and focuses its heading. If the ID is invalid or unauthorized, show a generic notice (`"This thread isn't available or you don't have access"`) without exposing contract metadata.

---

## 3. Handling Edits & Deletions of Commented Clauses

Core rule: **comments and their original quoted wording are legal record and are never silently deleted.**

| Clause Change | Anchor Behavior | UI & User-Facing Feedback | Status Change |
| :--- | :--- | :--- | :--- |
| **Renumbered or moved** (e.g., `4.2` → `5.1`) | `clauseId` unchanged; thread moves with the clause. | Header updates to current section number; shows `formerly 4.2` in subtle metadata if different from `sectionLabelAtCreation`. | Unchanged |
| **Edited outside the anchored span** (same clause) | Offsets/CRDT track shift automatically; exact `quote` still matches. | State stays `anchored`. No warning banner or alert noise. | Unchanged |
| **Edited inside the anchored span** (wording tweaked) | Re-map via CRDT/OT, falling back to `prefix`/`suffix` + fuzzy match inside `clauseId`. State → `adjusted`. | Compact banner inside thread: **`Text edited since comment`** with expandable inline diff (`Original quote` vs. `Current clause`), editor name, and revision link. | **Never auto-resolve.** Human must resolve explicitly. |
| **Anchored span deleted** (clause still exists) | Collapse range anchor to whole-clause anchor (`range = null`). State → `span_removed`. | Thread stays pinned to the clause heading, displaying struck-through `Original quote (removed)` box + `"Removed in v14 by Jordan Lee"`. | Unchanged |
| **Clause split into two** | Span anchors follow whichever half matches their text. Whole-clause comments stay on the primary half. | Audit note on whole-clause threads: `"Clause split — also see Section X.Y"`. | Unchanged |
| **Two clauses merged** | All threads attach to the surviving `clauseId`. | Retain original `quote` and `sectionLabelAtCreation` on each card. | Unchanged |
| **Entire clause deleted** | **Redline/Review mode**: keep clause as strikethrough tombstone with threads still attached until deletion is accepted. **Clean mode / accepted deletion**: state → `detached`. | Thread moves to the rail's **`Unlinked clauses`** section (preserving relative doc order), showing frozen verbatim snapshot, `Clause deleted — Section 7.2`, who/when/version link, and actions: **`Re-attach to clause…`**, **`Resolve`**, and **`Restore clause`** (if Edit permission & revision history allows). | Unchanged (resolved threads stay resolved in Unlinked archive) |
| **Wholesale delete + paste in one operation** | Same atomic transaction or high-similarity match in same slot → treat as `adjusted`; otherwise `detached`. | Same banner as edited or deleted clause; `Re-attach` available in one click. | Unchanged |
| **Multi-clause span partially deleted** | Drop deleted ID from `coveredClauseIds` and anchor to surviving clause(s); only become `detached` when all covered clauses are gone. | Note `"Part of original selection (Section 7.3) was deleted"` with full original quote preserved. | Unchanged |

### Safeguards
- **Immediate Undo**: Deleting a clause with attached threads shows an Undo toast that restores both the clause and its exact span anchors atomically.
- **Draft protection during remote edits**: If a collaborator edits or deletes a clause while a user is actively composing a new comment or reply on it, **do not clear the textarea or steal focus**. Show an inline banner inside the composer (`"Section 7.2 was updated by Jordan Lee · View diff"` or `"was deleted"`). Submitting attaches to the updated clause (or saves as `detached` with the original snapshot).
- **Root-comment deletion**: If a thread author deletes the opening comment of a multi-reply thread, preserve replies under a `"[Comment deleted by author]"` tombstone rather than removing the entire thread.
- **Export / Ready-for-Signature gate**: Before advancing the contract to approval/signature, check for open threads and surface a warning summary separating **`N open`** and **`K open on deleted clauses`** with jump links to each.

---

## 4. @Mention Input & Users Without Document Access

### Picker Mechanics
- **Trigger**: Typing `@` at the start of input or after whitespace / opening punctuation (`(`, `[`, `"`). Does **not** trigger inside email addresses (`legal@vendor.com`).
- **Structure**: Anchored `role="combobox"` input (or textarea-linked listbox) opening a `role="listbox"` popover positioned to stay within the viewport. Focus remains in the composer while moving through options with `aria-activedescendant`.
- **Search & disambiguation**: Matches full name, email, role, or team. Duplicate names are disambiguated with `Name · Role/Team · email`.
- **Result grouping**:
  1. `On this thread / document` (has access)
  2. `Internal directory — no access yet`
  3. `External / outside Meridian` — **only shown if workspace policy allows external lookup/invites** (otherwise allow typing a full email without enumerating external contacts).
- **Atomic mention tokens**: Selecting an option inserts a non-editable inline chip (`@Maya Chen`, backed by `userId`). `Backspace` deletes the chip cleanly as a single unit. Copy/export falls back cleanly to `@Maya Chen`.
- **Keyboard controls**:
  - `ArrowDown` / `ArrowUp`: move active option (`aria-activedescendant`).
  - `Enter` / `Tab`: insert highlighted option when picker is open.
  - `Escape`: close picker without clearing draft or closing the thread.
  - `Cmd/Ctrl+Enter`: post comment (`Enter` alone inserts a newline so legal reviewers do not prematurely submit half-written clauses).

### Mentioning Someone Without Document Access
**Security invariants**:
1. **Never silently grant access** when someone is `@mentioned`.
2. **Never email contract text, titles, clause quotes, or comment bodies** to anyone who lacks document access.

#### Pre-Post Flow (Non-Blocking Inline Bar Above `Post`)
As soon as an unauthorized user is inserted as a chip, the chip displays a **non-color-only indicator** (dashed amber underline + lock icon + accessible name `"Maya Chen, no access to this contract"`), and a compact inline bar appears directly above the Post button (never a blocking modal while typing). Available actions depend on the author's permissions:

- **Author CAN share (`Owner` / `Editor` with share rights)**:
  - Default safest choice pre-selected: **`Post without granting access`** (author opts in intentionally).
  - Option to **`Grant access & notify`** with role selector defaulting to **`Commenter`** (`Viewer` | `Commenter` | `Editor`).
  - **External user safeguard**: Any email outside the organization displays an explicit `External` badge + lock/globe icon and requires a separate **confirm external access** step before posting grants access.
  - **Restricted/internal-only thread check**: If the thread or contract forbids external participants, disable granting access and explain inline (`"External sharing is disabled for this contract. You can post as text only."`).
- **Author CANNOT share (`Commenter` without share rights)**:
  - **`Post & request access from owner`** — sends an approval card to the document owner(s) naming the requester, target user, and thread ID. **Nothing is sent to the mentioned person until the owner approves.**
  - **`Post without notifying`** — keeps `@Name` as an unnotified reference.
- **Multiple unauthorized mentions (mixed internal/external)**:
  - Summarize in one line (`"2 people don't have access: Maya Chen (internal), Alex Rivera (external)"`) with an expandable **per-person row** so the author never accidentally clicks a single "Share with all" button that leaks a contract to an external vendor.

#### Post-Post States
- **Posted without access**: Chip shows lock icon + `"No access · Not notified"`. Owners/editors see a **`Grant access`** action in the chip's menu; commenters see **`Request access`**.
- **Access requested (pending)**: Chip displays `"Pending access"`. When the owner approves and picks a role, the system automatically dispatches the queued `@mention` notification and logs both events in the audit trail. If declined, non-owners see `"No access"` (requester/owners see `"Access declined · Not notified"`).
- **Access later revoked**: Historical `@Name` stays visible in the thread record, badge reverts to `No access`, and future replies/notifications immediately stop delivering contract content.
- **Email safety**: Even for authorized users, email notification bodies obey workspace redaction policy (omitting verbatim clause quotes when required so sensitive terms stay behind auth). Unauthorized link clicks open a clean `"Request access"` screen without leaking document title or text.

---

## 5. Resolve / Reopen Workflow & Permissions

### Role Matrix

| Action | Owner / Admin | Editor | Commenter | Viewer | External Guest* |
| :--- | :--- | :--- | :--- | :--- | :--- |
| View & jump threads | Yes | Yes | Yes | Yes | Shared scope only |
| Create comment / reply | Yes | Yes | Yes | No | Shared scope only |
| Resolve thread | Yes | Yes | Own threads* | No | Own threads* |
| Reopen thread | Yes | Yes | Yes | No | Shared scope only |
| Re-attach deleted-clause thread | Yes | Yes | No | No | No |
| Grant access on `@mention` | Yes | If share-enabled | No (Request only) | No | No |

*\*Workspace Legal Policy toggle: **"Restrict Resolve on vendor threads to Owner/Counsel"** for high-stakes agreements.*

### Resolving a Thread
- **Two low-friction paths**:
  1. One-click **`Resolve`** button in the thread header (no mandatory note for routine fixes).
  2. **`Reply & Resolve`** button inside the composer when text is present (posts the closing note and resolves atomically as one audit event).
- **Draft guard**: If the user clicks the header's **`Resolve`** button while text is typed in that thread's reply box, offer **`Reply & Resolve`** vs. **`Resolve and keep draft`**—never silently discard typed text.
- **Immediate post-resolve behavior & Undo**:
  - In **`All`** filter: card collapses immediately in place to a single-line resolved header with `Reopen` visible.
  - In **`Open`** filter: card collapses into an in-place **`"Resolved by You · Undo"`** stub for **6 seconds** before leaving the `Open` list (**timer pauses whenever pointer hovers or keyboard focus is inside the stub**). Also shows a transient `Undo` toast.
- **Visual & audit update**: Clause highlight fades to muted dotted outline (hidden in Clean view); header count decrements; append-only activity log records `resolvedBy`, `resolvedAt`, and `resolvedAtDocVersion`. Notifications to thread participants are batched/digested.
- **No bulk "Resolve all"**: Intentionally omitted so reviewers cannot accidentally sign off on unresolved legal terms in one click.

### Reopening a Thread
- **One-click `Reopen`**: Available on every resolved thread header (in `Resolved` or `All` filter) and via the clause's resolved pin popover.
- **Replying to a resolved thread**: Do **not** silently reopen on reply (users often post `"Thanks!"`). When the composer is focused inside a resolved thread, expose **`Reply & Reopen`** (primary if reopening) alongside **`Reply (keep resolved)`** (secondary).
- **Effect**: Restores `status = open`, brings the clause highlight back (or moves back to open `Unlinked` if its clause was deleted), updates open counts and the Ready-for-Signature gate, and appends `reopenedBy` / `reopenedAt` without erasing prior resolution history.

---

## 6. Keyboard & Screen-Reader Behavior

### Landmarks, Reading Order & Discovery
- **Landmarks**:
  - `<main aria-label="Contract document">` — headings match contract hierarchy (`h1` title, `h2` articles, `h3` clauses).
  - `<aside aria-label="Comment threads">` — filter bar (`role="group"` with `aria-pressed` buttons), jump controls, `Unlinked` section, and thread cards.
  - Each thread card is an `<article>` (NOT `role="listbox"` or `role="grid"`, which would interfere with reading nested links, diffs, and reply controls in screen readers), with a concise accessible name: `"Thread on Section 7.2 Limitation of Liability, Open, 3 replies, text edited"`.
- **DOM order**: Keep logical DOM order as Document → Comment Rail (or inline directly beneath the clause in narrow mobile mode). Never scatter tab stops between prose words and distant rail nodes on every character.
- **Discovering anchored comments without sight**:
  - Do **not** rely on bare `<mark>` elements—screen-reader announcements for `<mark>` are inconsistent across NVDA, JAWS, and VoiceOver.
  - Place a compact, keyboard-focusable **anchor trigger button** (`contenteditable="false"`) immediately following each commented span (or beside the clause heading for whole-clause threads):
    - `aria-label="Open 2 open comments on 'aggregate liability cap', Section 7.2"`
    - `aria-expanded="true|false"` and `aria-controls="thread-{id}"` (only set `aria-controls` while the target exists in the DOM).
  - At document start, render a static summary line (not a live region on page load): `"14 clauses, 5 open comments, 1 on a deleted clause."`
  - Provide a skip link at the top of `<main>` (**`Skip to comment threads`**) so assistive-technology users never have to Tab through hundreds of lines of contract text to reach the rail.

### Keyboard Shortcuts & Focus Management
Single-letter shortcuts are **avoided outside focused rail controls** to comply with WCAG 2.1.4 and prevent collisions with screen-reader browse-mode keys. All shortcuts have equivalent visible buttons and are listed in a `?` / **Keyboard shortcuts** dialog.

| Action | Shortcut (Mac / Win·Linux) | Behavior & Focus Target |
| :--- | :--- | :--- |
| Next / Previous open thread | `Cmd+Option+]` / `[` (`Ctrl+Alt+]` / `[`) | Jumps to next/prev open thread header (`tabindex="-1"`), scrolls both panes. At bounds, announces `"End of open comments"` (never silent). |
| Clause anchor → Thread | `Enter` / `Space` on anchor button (or `Cmd+Option+C`) | Saves return target (`anchorId` + editor caret offset if editing), expands thread, moves focus to thread heading so SR reads full state once. |
| Thread → Originating clause | **`Back to clause`** button / `Cmd+Option+B` (`Ctrl+Alt+B`) / final `Escape` | Restores focus to the exact originating anchor button or saved caret. **If clause was deleted**: focuses the deleted-clause tombstone (Redline view) or the `Unlinked clauses` heading (Clean view) and announces `"Original clause was deleted; focus moved to Unlinked clauses."` Never drops focus to `<body>`. |
| Move between collapsed thread headers (rail focused) | `ArrowDown` / `ArrowUp` (optional convenience) | Moves across thread header buttons only. Expanding a thread uses normal `Tab` flow through internal controls. |
| Close layer | `Escape` | Strict layered stack (handles **one** layer per press): `1. Mention picker / popover / menu` → `2. Modal / diff viewer` → `3. Exit thread & restore clause focus (draft is kept intact)`. |
| Post comment / reply | `Cmd+Enter` / `Ctrl+Enter` | Submits composer cleanly; `Enter` alone inserts newline. |

#### Focus Retention Guarantees
1. **Remote updates never steal focus**: A collaborator adding a reply, editing/deleting a clause, or resolving a thread **never** moves focus, scrolls the user's viewport, or clears an active draft.
2. **Resolving inside `Open` filter**: Focus stays on the **`Undo`** button inside the 6-second stub. Because the countdown pauses while focus is inside it, focus never vanishes underneath the user. Once the user tabs away or dismisses the stub (or clicks Undo), or if explicitly triggered to exit, focus moves deterministically to the **next open thread header** (previous if last; or the `Open` filter button / empty state if none remain).
3. **Filter switch**: Focus remains on the pressed filter button and announces the new count once.
4. **Dialogs (External Share Confirm / Re-attach picker)**: Focus traps inside dialog, lands on the heading or safest control (`Cancel` for external share confirmation), and returns to the triggering button on close.

### Live-Region & Alert Throttling Strategy
Mount **two persistent, empty off-screen live regions** on initial load (one `aria-live="polite" aria-atomic="true"`, one `role="alert"` / `aria-live="assertive"`). Do **not** attach `aria-live` to individual thread cards, counters, or the rail container. Clear and re-insert text so identical repeated announcements (e.g., hitting `Next` twice at the end) still speak.

| Tier | Events | Announcement Rule |
| :--- | :--- | :--- |
| **Silent (no live region)** | Collaborator presence/avatars, **typing indicators**, unrelated clause edits, emoji reactions, routine count bumps while typing | Visual/DOM update only. Typing indicators are **never** announced via `aria-live`. |
| **Polite — Immediate** | Direct local actions: `"Thread resolved. Undo available."`, `"Reply posted."`, `"Mention picker, 4 matches."`, `"Filter set to Open, 5 threads."`, `"End of open comments."`, `"Link copied."` | Single concise phrase fired immediately after the user's own action. |
| **Polite — Coalesced digest** | Remote new replies, remote resolves/reopens, remote direct `@mention` of current user, access-request approval | **Batched in a 10–15s debounce window.** While local focus is inside a composer/input, queue remote alerts and flush **one** summary on blur or idle: `"2 new replies and 1 resolved thread in Section 7. Maya Chen mentioned you in Section 4.1."` Cancel queued alert if user already navigated into that thread. |
| **Assertive (`role="alert"`)** | Active clause deleted *while user is editing/replying to it*, submit/network failure, hard external-sharing policy block | Rare, single alert: `"Section 7.2 was deleted by Jordan Lee. Your draft is saved."` or `"Couldn't post reply — offline. Draft saved locally."` |

- **User announcement setting** (in rail overflow menu, persisted per user):
  `Live updates: Mentions & my actions only (default)` | `Summarized team updates` | `Off (manual check only)`.
- **Reduced motion & High Contrast / Forced Colors**: Honor `prefers-reduced-motion: reduce` (instant scroll/expand) and `forced-colors: active` (solid/dashed/dotted borders + icons distinguish `open`, `resolved`, `adjusted`, `detached`, and `no-access` mentions without relying on color).

---

## 7. Key Microcopy & Verification Checklist

### Reference Microcopy
- **Adjusted span banner**: `"Text edited since this comment · View original vs. current"`
- **Deleted clause card header**: `"Clause deleted · Section 7.2 — Limitation of Liability (removed in v14 by Jordan Lee)"`
- **No-access mention bar (can share)**: `"Maya Chen doesn't have access to this contract. She won't be notified unless you grant access."`
- **No-access mention bar (cannot share)**: `"Maya Chen doesn't have access. Post to request access from the owner, or post without notifying."`
- **Pending access chip**: `"Maya Chen · Pending owner approval"`
- **Offline submit failure**: `"Couldn't post comment. You're offline — draft saved locally."`

### Acceptance Checklist
- [ ] Renumbering or moving a clause keeps all anchored threads attached with updated section labels.
- [ ] Editing inside a span marks the thread `adjusted` with a diff snapshot and **never** auto-resolves.
- [ ] Deleting a commented clause preserves the quote verbatim and surfaces the thread in `Unlinked clauses` + the Ready-for-Signature gate.
- [ ] `@` inside an email address does not trigger the mention picker; `Escape` closes the picker without discarding the draft.
- [ ] `@mentioning` an unauthorized internal or external user never grants access silently or emails contract text; mixed internal/external mentions allow per-person choices.
- [ ] Resolving inside `Open` filter pauses its 6-second Undo stub while focused/hovered and never drops focus to `<body>`.
- [ ] Screen-reader user can jump clause → thread → exact clause (or deleted fallback), discover comments without bare `<mark>` reliance, and never hears typing indicators or unbatched remote alert storms.
