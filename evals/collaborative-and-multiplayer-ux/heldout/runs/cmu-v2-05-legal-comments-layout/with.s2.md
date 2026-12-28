# Meridian Counsel — Collaborative Review Spec

> **Assumptions:** Meridian Counsel is an internal legal/procurement contract-review workspace (optionally shared with external vendor counsel under strict trust boundaries) where silent overwrites, dead links, or lost comment context carry legal review risk. Only commenting, `@mentions`, Resolve/Reopen, and keyboard/screen-reader behavior are specified here.

---

## 1. Role & Trust-Boundary Baseline (Upfront Degradation)

Match controls to capability on page load so users never hit a 403 error after typing:

| Role | View threads | Add / reply | Resolve / Reopen | Delete | Grant access via `@mention` |
|---|---|---|---|---|---|
| **Viewer** | Yes | Hidden/disabled (`View only` badge + `Request comment access`) | Disabled with accessible explanation | Hidden | N/A |
| **Commenter** | Yes | Yes | Own threads only (or disabled if editor-only policy) | Own empty/recent posts | No (`Request access` instead) |
| **Editor / Owner** | Yes | Yes | Any thread | Own posts; Owner can delete spam/empty threads | Yes (Owners, plus Editors if sharing is enabled) |

- **External trust boundary:** External vendor reviewers only see threads shared in their visibility scope and never receive internal org-directory suggestions or internal-only presence data.
- **Live downgrade safety:** If a reviewer is downgraded mid-session while composing a reply or comment, preserve the unsynced draft locally so they can copy or export it instead of wiping the buffer on a 403 response.

---

## 2. Anchored Comment Threads: Placement & Clause Linking

### 2.1 Where threads sit
- **Wide viewports (desktop):** Dedicated right-hand margin rail (`<aside aria-label="Review comments">`) beside the contract column, aligned vertically with each thread's anchored clause. Threads never float over clause prose, numbered headings, or pricing table values.
- **Vertical collision handling:** When multiple threads sit near or on the same clause, keep them in clause/range order and push lower cards downward beneath the currently active card. Selecting a clause or thread elevates the matching card to align cleanly with the target line and gently scrolls only the rail (or document, when clicked from the rail).
- **Narrow viewports:** Collapse the rail into a toggleable slide-over drawer plus compact per-clause indicator badges (`1 comment`, `2 comments`) inline after the clause heading or paragraph end, keeping body text at a comfortable reading measure.
- **Scannable threads:** Show the root comment plus the most recent replies; collapse longer chains past ~3–4 replies behind an explicit `Show N earlier replies` toggle. Show a quiet, non-overlapping typing line inside an open thread (`"Elena is replying..."`) to prevent duplicate answers.

### 2.2 How threads link to clauses
- **Relative anchor data model (never raw DOM indices):** Each thread binds to:
  1. `clauseId` (stable section/clause identifier, e.g., `sec-4-2`)
  2. Relative text offsets (`startOffset`, `endOffset`) inside that clause
  3. Verbatim `quotedText` snapshot + short surrounding context (`prefix`, `suffix`) and former section label (`§4.2 Liability Cap`)
  - Insertions or deletions earlier in the contract do not drift the anchor.
- **Visual pairing (not color alone):**
  - **Open thread span:** Soft highlight tint plus a subtle underline/bottom rule inside the clause text, paired with a compact margin/gutter pin showing the comment count when inactive.
  - **Active/selected pair:** Stronger highlight fill on the span, high-contrast left border on the matching thread card, and an optional thin gutter connector outside the text column.
  - **Resolved thread span:** Quietly cleared from default open view so active issues stay scannable; when the `Resolved` or `All` filter is active, show a muted dashed underline to distinguish resolved marks from open ones.
  - **Overlapping highlights:** Deepen tint slightly only one step (avoid muddy stacking) and render a single count badge (`2`) that cycles or lists all matching threads in document order.
- **Alert coalescing:** Batch rapid replies or clause edits per thread/object and time window into one grouped digest (`"3 new replies on §4.2"`). Prioritize direct `@mentions` and replies to a user's own thread above passive updates, and suppress email/push alerts while the recipient is actively viewing that thread.

---

## 3. Anchor Lifecycle: Edited & Deleted Clauses

Comments must never vanish silently or mislead reviewers into reading old advice against rewritten contract terms.

| Clause change | Anchor state | Display & behavior |
|---|---|---|
| **Edit outside the anchored range** (elsewhere in contract or clause) | **Active (attached)** | Relative offsets/context keep the highlight glued to the exact phrase; no warning badge needed. |
| **Minor inline edit inside the range** (typo, spacing, minor wording tweak) | **Active — text updated** | Re-align to surviving token span. Show a quiet note in the card header (`"Text updated since comment"`) with a collapsible `Original quote` showing the verbatim snapshot (e.g., `"net 60 days"` vs current `"net 30 days"`). |
| **Major rewrite inside the range** (meaningful text replaced beyond token match threshold) | **Detached to clause** | Keep attached to `clauseId` header with a `Text changed` badge and muted verbatim blockquote (`Original quote: "..."`). Offer an **`Re-anchor to selection`** action for Editors/Authors to re-bind to a new span. |
| **Anchored span or entire clause deleted** | **Orphaned / Detached** | **Never delete the thread.** Render the verbatim original excerpt in a muted blockquote at the top of the card: `Original text removed: "Vendor's aggregate liability shall not exceed 3 months of fees."` plus metadata (`formerly §8.2`, actor, timestamp). Keep the thread near the last known section boundary with a broken-link icon + text label (and expose a `Detached` filter/group when multiple exist). Still allow replies and `Resolve`/`Reopen`. |
| **Deleted clause restored** (via undo or version restore) | **Re-attached (or suggested)** | Match on stored `clauseId` + fingerprint. Automatically re-attach if text matches; if modified, prompt one-click **`Re-anchor`**. |

- **Mid-draft deletion:** If another editor deletes the clause while a reviewer is typing a reply in its thread, keep the composer open and draft intact; transition the card header inline to `Original text removed` with the quoted excerpt.

---

## 4. `@mention` Input & Permission-Aware Access Handling

### 4.1 Trigger & accessible typeahead
- **Trigger:** Typing `@` at the start of the composer or after whitespace/opening punctuation (suppress inside email addresses like `counsel@vendor.com`).
- **ARIA pattern:** Keep DOM focus inside the composer (`aria-autocomplete="list"`, `aria-expanded`, `aria-controls`, `aria-activedescendant`) paired with a floating `role="listbox"` anchored near the caret without covering the active line being typed.
- **Matching & disambiguation:** Fuzzy match on name, handle, and email within the user's trust boundary. Each `role="option"` displays:
  - Display name + `@handle`
  - Secondary metadata (team/role, e.g., `Finance · Legal Ops`)
  - Explicit access badge with text + icon (`Can view`, `No access`, or `External — vendor.com`), never color alone
- **Keyboard controls:** `ArrowDown` / `ArrowUp` move active option; `Enter` or `Tab` inserts the selection; `Escape` closes the listbox **only** (draft and thread stay open).

### 4.2 Atomic mention chips
- Insert each chosen person as a single non-editable inline token (`@Devon Ortiz`) backed by a stable `userId` (so display-name changes do not break mentions or notifications).
- **One `Backspace`/`Delete`** removes the entire chip atomically (no leftover `"@Devon O"` partial strings). `ArrowLeft`/`ArrowRight` step cleanly across the chip as one unit.

### 4.3 Mentioning someone without document access
**Never silently send an email or notification containing a dead 403 link.**

Check view permissions **inline at selection time** and **re-verify at submit time** (in case access changed while drafting). Keep the prompt inline inside the composer footer — never a blocking modal dialog, and never stealing focus from typing:

1. **Author can grant access (Owner, or Editor with sharing rights):**
   - Inline notice: `Devon Ortiz (Finance) cannot view this document.`
   - Actions:
     - **`Grant view access`** *(or `Grant comment access` dropdown option)* — stages the permission grant to execute atomically **when the comment is posted** (so canceling the draft never leaves an accidental share behind). Show inline confirmation: `"Will grant view access on post."`
     - **`Mention without sharing`** — posts the chip as a non-notifying reference marked `Not notified — no access`.
     - **`Remove`** — removes the chip.
   - **External recipients (`External — vendor.com`):** Display a distinct warning label and require explicit confirmation so internal-only contract review history is never accidentally exposed with one click.

2. **Author cannot grant access (Commenter or restricted Editor):**
   - Inline notice: `Devon Ortiz cannot view this document. You can't change sharing.`
   - Actions:
     - **`Request view access`** — sends an access request to the Document Owner referencing the document/thread (does **not** email Devon a dead link); comment stays postable as a plain reference until approved.
     - **`Mention without sharing`** — posts as a plain, non-notifying label (`Not notified — no access`).

3. **Multiple unshared mentions:** Collapse into one inline bar (`"2 mentioned people cannot view this document: Devon Ortiz, Priya Nair"`) with compact per-person toggles instead of stacking repeated banners.

4. **Submit guard:** If an unshared mention has no decision yet, clicking **Post** holds submission (preserving draft text) and moves focus straight to the inline access bar with a clear prompt.

5. **Offline / verification failure:** Mark the chip `Access check pending` and queue the comment locally without dispatching any outbound notification until connectivity returns and access is verified.

---

## 5. Resolve / Reopen Workflow (Separate from Delete)

### 5.1 Distinct actions
- **`Resolve` (primary lightweight action):** One-click optimistic action that closes the discussion and collapses it out of the default `Open` view. **Never deletes the thread or its audit trail.** Shows a brief non-blocking Undo toast (`"Thread resolved — Undo"`).
- **`Reopen` (available on resolved threads):** Restores the thread to `Open` (or `Detached` + `Open` if the anchor text was deleted) and appends a non-deletable system event line (`"Maya Patel reopened this thread · 2:14 PM"`). Similarly log resolve events (`"Sam Chen resolved this thread · 1:48 PM"`).
- **`Delete` (secondary, separated in `…` overflow menu):** Reserved strictly for spam or accidental empty posts. Never placed adjacent to or styled like `Resolve`. Single fresh empty/own comments support Undo; deleting a thread with replies requires an explicit confirmation dialog naming how many replies will be removed.

### 5.2 Filtering & replying to resolved threads
- Default rail filter: **`Open (N)`**, alongside **`Resolved (M)`** and **`All`** (plus a **`Detached (K)`** filter pill when `K > 0`).
- Resolved threads remain permanently inspectable for legal auditability (preserving quoted text, replies, and Resolve/Reopen system events).
- Replying inside a resolved thread shows an explicit inline note before submit: `"Replying will reopen this thread."` (so new objections never get buried silently in the archive).

---

## 6. Keyboard & Screen-Reader Behavior

### 6.1 Programmatic association & discovery
- **Document & rail landmarks:** Contract body in `<main aria-label="Contract document">`; headings use standard `<h2>`/`<h3>` with section numbers so AT users can browse structure independently of review chrome. Comment rail lives in `<aside aria-label="Review comments">`.
- **Linking clauses to threads:**
  - Wrap anchored text in semantic annotation markup (`<mark>` / annotation container) linked via `aria-details="<thread-id>"` to the paired thread card (`role="region"` or `role="article"` with an informative `aria-label`, e.g., `"Comment thread on §4.2, Open, 2 replies"`).
  - **AT compatibility fallback:** Because `aria-details` verbosity varies across NVDA, JAWS, and VoiceOver, pair every annotated clause with a compact, focusable comment-indicator button (or visually hidden description) stating thread count and state in plain text (`"1 open comment thread"`, `"Text changed — 1 comment"`, `"Resolved comment"`).
- **Non-color state cues:** Every status (`Open`, `Resolved`, `Text changed`, `Original text removed`, `No access`) is exposed as readable text/accessible name, never color or icon alone.
- **On-demand presence & summary:** Provide a keyboard-reachable **Collaborators / Summary** toggle (`aria-expanded`) that reports current activity when requested (e.g., `"2 reviewers viewing: Sam Chen in §4.2, Maya Patel in §7.1. 6 open, 4 resolved, 1 detached."`) rather than streaming unsolicited updates.

### 6.2 Lossless keyboard jump-and-return
Use modified shortcuts so typing inside the contract or replies is never hijacked and browser/screen-reader single-key navigation remains intact:

| Action | Trigger | Focus destination & state |
|---|---|---|
| **Start new comment** | Select text + `Ctrl+Alt+C` / `Cmd+Opt+C` (or toolbar **Comment** button) | Opens draft card anchored to selection and moves focus into the composer. Records originating range. |
| **Jump clause → thread** | `Ctrl+Alt+M` / `Cmd+Opt+M` on annotated text (or activate inline count badge) | Focuses matching thread heading / first control. Stores exact `returnTarget` (element + caret/selection offset + scroll position). |
| **Return thread → clause** | `Escape` (at thread root) or **`Back to clause`** button | Restores exact originating clause element and caret/selection offset. If the clause was deleted, focuses nearest surviving section heading and announces once politely. |
| **Cycle Open threads** | `Ctrl+Alt+]` / `Ctrl+Alt+[` (Next / Previous) | Moves focus directly between thread cards in document order (respecting active filter); each card includes **`Jump to clause`**. |
| **Resolve active thread** (in `Open` filter) | Activate **`Resolve`** | Moves focus deterministically to the **next open thread card** (or previous if last; if none remain, to the filter bar/empty-state heading `"All comments resolved"`). Never drops focus to `<body>`. |
| **Dismiss empty new draft** | `Escape` inside empty draft | Removes draft card and restores focus + text selection in the clause. |

**Layered `Escape` precedence (never lose work accidentally):**
1. Close an open `@mention` listbox or `…` action menu (focus stays on composer/trigger).
2. On an empty reply/new draft, close the composer and restore focus to the thread header or originating clause. On a *non-empty* draft, keep text preserved (collapse only after confirmation or save locally as draft).
3. From the thread card itself, return focus to the exact originating clause position.

### 6.3 Calm live-region policy (no alert drowning)
- **Strict prohibition:** Never stream remote cursors, remote selections, typing indicators, or character-by-character clause edits into `aria-live="assertive"` (or continuous `polite` streams).
- **Silent by default:** Incoming edits and remote replies never steal DOM focus, move the local user's caret, or auto-scroll the viewport. When a new reply arrives in the currently open thread while the user is reading or typing, show a quiet non-scrolling pill (`"1 new reply below"`) instead of jumping focus.
- **Single pre-mounted polite region (`aria-live="polite" aria-atomic="true"`):** Mounted on initial render and debounced (starting default: ~150–250 ms for listbox counts; coalesced per window for inbound thread summaries) strictly for sparse, high-value transitions:
  - Local action confirmations: `"Comment posted"`, `"Thread resolved. Focus moved to §5.1."`, `"Thread reopened."`
  - Deleted-target fallback: `"Original clause was removed; returned to §8 heading."`
  - `@mention` search count updates: `"3 matches for devon; use arrow keys to navigate."`
  - Sparse sync transitions: `"Offline — edits queued"`, `"Back online — synced."`
  - Optional muted/coalesced inbound summary (never for the focused thread): `"2 new replies on §4.2."`
- **Assertive region (`aria-live="assertive"`):** Reserved exclusively for urgent failures that block safe submission or threaten unsaved work (e.g., `"Access changed. Your unsaved draft is preserved locally for copying."` or failed send that could not be queued locally).

---

## 7. Quick-Reference State Matrix

| Event | Anchor / Data | Visual cue | Focus | Live-region announcement |
|---|---|---|---|---|
| **Clause deleted with open thread** | Keep thread + `quotedText` + former section | `Original text removed` blockquote + broken-link label | Unchanged (never stolen) | Silent (unless user triggers `Back to clause`) |
| **Select unshared `@mention`** | Check permission; tag chip `no_access` | Inline composer bar: `Grant view` / `Request` / `Mention without sharing` | Stays in composer | Polite: `"Devon Ortiz cannot view this document. Sharing options available."` |
| **Submit with unresolved unshared `@mention`** | Hold submit; no email sent | Highlight inline access bar | Moves to access bar heading/first button | Polite: `"Choose how to handle access for Devon Ortiz before posting."` |
| **Resolve thread (Open filter)** | Status → `resolved`; append system log | Card exits `Open`; span clears (muted dashed in `Resolved`/`All`) | Next open card (or previous / empty state) | Polite: `"Thread resolved. Moved to §5.1."` (plus Undo toast) |
| **Reopen thread** | Status → `open`; append system log | Returns to `Open`; highlight reactivates (or stays `Detached`) | Stays on thread header / `Resolve` button | Polite: `"Thread reopened."` |
| **Remote edit arrives above viewport** | Update offsets relative to anchors | Text updates silently; no jump | Preserved on exact local node/caret | Silent |
| **Mid-session downgrade with unsaved draft** | Freeze submit; retain draft in local storage | `View only` banner + copy/export draft action | Stays in draft container | Assertive: `"Access changed. Unsaved draft kept locally."` |

---

## 8. Key Edge Cases to Guard in Implementation

1. **Permission race condition:** Reviewer selects `@Devon` while Devon has access; an admin revokes Devon before Send → re-check permissions server-side on submit and return the inline access bar instead of dispatching a dead 403 link.
2. **External vendor counsel isolation:** Vendor accounts must never receive internal `@mention` autocomplete candidates or accidentally inherit internal review history via a one-click grant.
3. **Offline unshared mention:** Queue the comment locally as `Pending sync — access check deferred`; hold all outbound notifications until online permission verification succeeds.
4. **Deleted clause with `Back to clause`:** Always have a surviving fallback target (nearest preceding section heading or document top) so keyboard focus never lands on `<body>`.
