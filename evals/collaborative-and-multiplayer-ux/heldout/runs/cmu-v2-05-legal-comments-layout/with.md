# Meridian Counsel — Collaborative Review Spec: Anchored Comments, `@mentions`, Resolve/Reopen & Accessibility

> **Assumptions:** Internal vendor-contract review (roughly 3–12 Legal, Security, Procurement, and Finance reviewers) where comments form a high-stakes audit trail; internal-only visibility by default unless a thread is explicitly shared with external counterparty counsel (never expose internal threads or presence across trust boundaries). Illustrative names/sections below are placeholders, and timing/threshold values are starting defaults.

---

## 1. Layout & Placement (Where Threads Sit)

| Viewport / Mode | Placement & Behavior | Rules |
|---|---|---|
| **Desktop / wide viewport** | Dedicated **right-hand margin rail** aligned beside the contract body. | Threads never overlap clause prose, redlines, or table cells. Each card targets the vertical `Y` coordinate of its highlighted passage and stacks cleanly downward (document order, then creation time) with minimum vertical spacing so cards never collide. |
| **Multiple threads on one clause** | Stacked vertically in order of anchor start offset; if vertical density exceeds the viewport band, compact cards below the active thread to a 1-line summary (`Author · snippet · N replies`). | Selecting a clause highlights its cluster and gently expands the matching card without shifting the contract's scroll position unexpectedly. |
| **Narrow viewport / high zoom (≥200% reflow)** | Rail collapses automatically so the contract keeps a readable measure. Each annotated clause shows an inline marker pill (icon + count). | Activating the marker opens a **docked drawer / bottom sheet** showing that clause's thread(s) with an explicit Close / Back to clause control. |
| **Rail header & filters** | Sticky compact bar at top of the rail: filter tabs (`Open`, `Resolved`, `All`) plus a conditional `Detached` pill shown whenever orphaned threads exist (`Detached (2)`). | Shows counts only—no unbounded avatar stacks or live cursor badges. |
| **Long threads & concurrent replies** | Show the root comment, the latest 1–2 replies, and collapse intermediate replies behind `Show N earlier replies` once a chain passes ~3–4 replies. | When someone else is actively composing a reply in the same open thread, show a quiet text line (`Sam is replying...`) without streaming half-typed draft text. |

### Role Visibility Upfront (No 403 Surprises)
- **`Viewer`:** Reads threads allowed by their access scope. Composer, Reply, and Resolve controls are hidden or visibly disabled with a concise description (`View only — request comment access to reply`).
- **`Commenter`:** Can start threads, reply, `@mention`, and Resolve/Reopen threads they authored. Resolve on other authors' threads is disabled with explanation (`Only the thread author, Editors, or Owners can resolve this thread`).
- **`Editor` / `Owner`:** Full comment, reply, edit, re-anchor, and Resolve/Reopen rights.
- **Mid-session downgrade:** If a user is downgraded while holding an unsent draft comment/reply, preserve the draft locally so they can copy or export it instead of clearing the input on a `403`.

---

## 2. Anchoring Model (How Threads Link to Clauses)

### Data Shape (Relative Anchor, Not Pixels)
Every thread stores a **relative semantic anchor** plus a verbatim fallback snapshot:
1. **`clauseId` + `clauseLabel`**: Stable structural ID (e.g., `clause-12.4`) and readable label (`Section 12.4 — Limitation of Liability`).
2. **Relative text range**: Start/end positions bound to structural nodes/offsets inside that clause (never screen coordinates or document-wide plain-text indices).
3. **Fallback snapshot**: Verbatim `quotedExcerpt` captured when the comment was created, plus short `prefix` and `suffix` strings (~30–50 characters each) for fuzzy re-anchoring if wording shifts slightly.
4. **Visibility scope** *(if external sharing exists)*: `internal` (default) vs. `shared_with_vendor`. Internal threads never render or notify outside the internal trust boundary.

### Visual & Interactive Pairing
- **Document side:** Subtle tinted highlight over the exact annotated phrase (stronger tint when active), paired with a **non-color cue** (bottom underline/border, plus a small gutter marker button showing thread count or detached status).
- **Rail side:** Active thread card displays a matching accent border, clause label (`Section 12.4`), and linked selection state.
- **Click/activate pairing:**
  - Selecting a highlighted phrase scrolls its thread card gently into view (`prefers-reduced-motion` switches to instant scroll) and marks both active.
  - Selecting a thread card's clause link scrolls the contract gently to the annotated phrase and briefly pulses the border outline (never flashes aggressively or hijacks text selection).
- **Contract tables / schedules:** Same model anchored to `tableId + rowId + cellId` (plus cell text snapshot) with an active cell outline and non-overlapping marker badge.

---

## 3. Edited or Deleted Clauses (Anchor Lifecycle)

Never silently delete a contract review thread when the underlying clause changes.

| Clause Change | Thread State | UI & Audit Behavior |
|---|---|---|
| **Text edited elsewhere in same clause** | `Anchored` (unchanged) | Relative offsets shift automatically; highlight stays bound to the exact annotated words. No warning badge, no alert. |
| **Partial edit inside the annotated range** | `Anchored` (modified flag) | Keep the thread attached to the surviving span. Append a subtle inline note (`Clause text edited since this comment`) and expose a collapsible `Originally anchored to: "…"` excerpt so reviewers can verify whether the edit resolved the issue. |
| **Annotated passage completely replaced** (range collapses to zero; prefix/suffix match fails) | `Detached` (parent clause exists) | Do not snap to an unrelated sentence. Keep the thread tied to the parent `clauseId`, display a `Detached` status badge + faint quote (`Original text replaced: "…"`), and offer Editors a **Re-anchor to selection** action. |
| **Entire clause deleted** | `Detached / Orphaned` | Preserve the full thread and replies. Label it with `Detached` icon/text and show `Original text removed from Section 12.4: "…"` (plus editor and timestamp if available). Keep **open** orphaned threads visible inside the `Open` view (grouped under a `Detached threads` section or pinned at the nearest surviving section header) so unresolved legal risks on deleted clauses do not vanish. |

- Reviewers can **Reply** to detached threads (e.g., confirming removal was intentional) and **Resolve** them once verified.
- Resolving a detached thread preserves its `Detached` badge and quoted excerpt in the `Resolved` filter.
- Re-anchoring a detached thread to replacement text returns it to `Anchored` and appends a system event line (`Elena Vance re-anchored this thread to Section 12.4`).

---

## 4. `@mention` Input & Missing-Access Handling

### Accessible Typeahead
- **Trigger:** Typing `@` at a word boundary (or pressing the composer's explicit `@ Mention` button).
- **Popover:** Floating `role="listbox"` anchored near the caret, flipped/clamped to stay inside the viewport and margin rail.
- **Matching & disambiguation:** Fuzzy match on full name, email/handle, and role/team. Each row shows:
  - Primary name
  - Secondary metadata (`Senior Counsel · Legal` vs. `Vendor Manager · Procurement`) to separate matching names
  - Upfront access indicator when known (`No access`, `External`), paired with icon/text (not color alone)
- **Keyboard:** `ArrowDown` / `ArrowUp` move active option (`aria-activedescendant`), `Home` / `End` jump to bounds, `Enter` or `Tab` inserts chip, `Escape` closes the popover **only** (leaving composer text intact).

### Atomic Mention Chips
- Selecting a person inserts a **single non-editable inline chip** (`@Devon Park`, `contenteditable="false"` / atomic editor node carrying `userId`).
- **One `Backspace` (or `Delete`) removes the entire chip** cleanly—never leaving partial `@Dev` text or dangling characters.
- `ArrowLeft` / `ArrowRight` move past the chip as a single unit.
- Screen readers announce the chip as one unit: `"Mention: Devon Park"` (or `"Mention: Devon Park, no document access"` if access is unresolved).

### Inline Access Check (Never Send a Dead 403 Link)
Check document access inline **at compose time** (immediately on selection and re-verified before submit). If the mentioned person lacks view access, show a non-blocking inline notice directly inside the composer tied to that chip (and mark the chip with an amber outline + icon/text cue):

1. **Author CAN grant access** (e.g., `Owner`, or `Editor` when sharing policy allows):
   > `Devon Park cannot view this contract.`
   > `[Grant view access]` `[Grant comment access]` `[Mention without sharing]`
   - Granting applies least-privilege access (never defaults to Edit), logs the share in the audit trail, clears the warning inline, and enables notification on post.
2. **Author CANNOT grant access** (`Commenter`, or sharing restricted to Legal Ops / `Owner`):
   > `Devon Park cannot view this contract.`
   > `[Request access from owner]` `[Mention without sharing]`
   - **Request access from owner** creates a lightweight request naming the requester, target user, requested level (`View` / `Comment`), and contract section, and clearly states: `Devon will not receive a link until access is approved.`
3. **Mention without sharing:** Posts the comment with the chip muted and labeled `No access` so teammates know why Devon wasn't pinged. **Suppresses the email/push notification** completely so no dead link is ever emailed.
4. **If user clicks Post before resolving the inline prompt:** Do not silently email a 403 link. Keep focus on the inline access prompt and ask them to pick a grant/request option or confirm **Post without notifying [Name]**.
5. **External contact guard:** If directory results contain external domain users on an internal-only contract, label them `External` and require explicit policy-approved external sharing—never offer one-click silent granting to an outside domain.

### Notification Coalescing
- Batch rapid replies/edits on the same thread or contract into grouped updates (`3 new replies on Section 12.4 — Limitation of Liability`) instead of alerting per edit/reply.
- Prioritize direct `@mentions`, assigned items, and replies to a user's own thread ahead of passive document activity.
- Suppress email/push notifications for a thread the recipient is actively viewing in the foreground.

---

## 5. Resolve / Reopen Workflow

### Separation of Resolve vs. Delete
- **Resolve ≠ Delete.** Resolve is a lightweight, optimistic one-click closure that keeps the full discussion inspectable in the `Resolved` archive.
- **Delete** is strictly for spam or accidental/empty posts:
  - Requires inline confirmation.
  - Permitted only for the message author (for un-replied accidental posts) or `Owner`/admin.
  - If a message sits inside a thread that already has replies or resolution history, deleting replaces only that message with a minimal audit tombstone (`Message deleted by [Name] · [time]`) so other reviewers' context is never erased.

### State Transitions

| From | Action (Who) | To | System Event Line & Visibility |
|---|---|---|---|
| `Open (Anchored)` | **Resolve** (author, `Editor`, `Owner`) | `Resolved (Anchored)` | Optimistically collapses out of `Open` filter; appends `"[Name] resolved this thread · [time]"`. Shows brief `Undo` control (`Thread resolved · Undo`). Highlight softens/clears in default view; subtle dashed underline appears when viewing `Resolved`/`All`. |
| `Resolved (Anchored)` | **Reopen** (author, `Editor`, `Owner`) | `Open (Anchored)` | Restores to `Open` filter with active highlight; appends `"[Name] reopened this thread · [time]"`. |
| `Open (Detached)` | **Resolve** | `Resolved (Detached)` | Collapses to `Resolved` while keeping `Detached` badge and quoted excerpt intact; appends system line. |
| `Resolved (Detached)` | **Reopen** | `Open (Detached)` | Returns to `Open` / `Detached` group; appends system line. |
| `Open (Detached)` | **Re-anchor** (`Editor`, `Owner`) | `Open (Anchored)` | Binds to newly selected passage; appends `"[Name] re-anchored this thread to Section [X.Y]"`. |

- **No modal friction:** Resolving or reopening requires one click (no mandatory reason form). Reviewers who want to explain why can add a reply before or after resolving.
- **Concurrent / offline safety:** Record Resolve/Reopen events in append-only server order so two rapid actions (`Resolve` followed by `Reopen`) never silently overwrite one another. If the user is offline, apply optimistically with a quiet `Saved locally · pending sync` note inside the card rather than blocking the page.

---

## 6. Keyboard & Screen-Reader Behavior

### Landmarks, Roles & Programmatic Linking
- **Landmarks:** Contract body sits in `<main aria-label="Contract document">`; comment panel sits in `<aside aria-label="Contract comments">` (`complementary` landmark).
- **Document annotations:**
  - Wrap annotated text in `<mark>` (semantic annotation) linked to its thread element via `aria-details="<thread-id>"` **only when the target thread is mounted in the DOM**.
  - Because `aria-details` support varies across browser/screen-reader pairs (and breaks when the rail is collapsed into a closed drawer), **pair every annotated passage with a compact, focusable inline trigger button** (visually quiet icon/count badge in margin or end of span) with an explicit accessible name:
    - Anchored: `"1 open comment thread on Section 12.4 — Limitation of Liability. Jump to thread."`
    - Multiple: `"3 comment threads (2 open, 1 resolved) on Section 12.4. Jump to threads."`
    - Modified anchor: includes `"clause text edited"`.
- **Thread cards:** Each thread is an `<article>` (inside a `<ul/ol>` feed) with an accessible heading/label stating status, clause, state, and count: e.g., `"Open thread, Section 12.4 Limitation of Liability, 3 messages"` or `"Detached open thread, originally Section 12.4, text removed"`.
- **System events & mentions:** Resolve/Reopen/edit/re-anchor events sit as plain chronological list items inside the thread so screen readers read full history naturally. Mention chips expose full readable name + access status (`"Devon Park, no document access"`).

### Discovery & Navigation Controls
- **Summary & jump controls (top of rail / drawer header):** Accessible status line (`4 open, 1 detached, 6 resolved`), filter tabs (`role="tablist"` with `aria-selected`), and explicit **Previous commented clause / Next commented clause** buttons so assistive-tech users do not have to scan an entire contract line-by-line to find annotations.
- **Detached threads discoverability:** Since detached threads have no live highlight in prose, expose them under a distinct `Detached threads` heading inside the `Contract comments` landmark with a **"Jump to nearest section"** button focusing the closest surviving clause heading.

### Lossless Keyboard Jump-and-Return

| Action | Trigger | Focus Destination |
|---|---|---|
| **Contract → Thread** | Activate inline annotation trigger (`Enter`/`Space`), or optional accelerator (`Alt+Shift+C` with `aria-keyshortcuts`). | Thread's **heading** (never blindly into the reply textarea) so the user hears status, clause, and quote before deciding to reply. |
| **Thread → Contract (Return)** | Explicit **Back to clause** button in thread header, or `Escape` when no inner layer is open. | Exact **triggering annotation button / caret position** in the contract—preserving scroll position and reading spot. |
| **Within rail** | Standard `Tab` / `Shift+Tab`; optional `Previous` / `Next` buttons (optional `Alt+[` / `Alt+]` accelerators outside text inputs). | Moves cleanly to adjacent thread heading. Never use bare single-letter keys (`J`/`K`) inside editable areas. |
| **`Escape` unwind order** | Layered close (innermost first). | 1. `@mention` listbox → 2. Inline access prompt / delete confirm → 3. Reply composer (keeps typed draft, exits edit to thread heading) → 4. Return focus to source clause trigger. |
| **After Resolve (in `Open` filter)** | Activate `Resolve`. | Card collapses; **never drop focus to `<body>`**. Move focus to the **Undo resolve** trigger or the next visible open thread heading (previous if last; empty-state heading if none left), keeping `Back to clause` / `Escape` available. |
| **After Resolve (in `All` filter) or Reopen** | Activate `Resolve` / `Reopen`. | Keep focus on the toggled **Reopen** / **Resolve** button so state change is immediately actionable. |
| **After Delete message** | Confirm delete. | Focus moves to the adjacent surviving message, tombstone line, or thread heading—never `<body>`. |

### Calm Live-Region Policy (No Alert Drowning)
- **Hard ban:** Never stream remote keystrokes, typing indicators, cursor moves, selection changes, incoming edits, or raw search filtering into `aria-live="assertive"`.
- **Silent by default for remote changes:**
  - When a collaborator adds a reply, edits a clause, or resolves a thread while you are reading or composing, **do not** steal focus, move the caret, reorder the focused card, or auto-scroll the document/rail.
  - Update passive counters silently; if the card currently holding focus is resolved/edited remotely, keep it pinned in place with an inline notice (`"Resolved by [Name] — will clear when you leave"`) until focus moves away.
- **Single pre-mounted `aria-live="polite"` region** (`aria-atomic="true"`, short plain-text messages, mounted at initial page load), reserved strictly for sparse, meaningful events:
  - *User-triggered state confirmations:* `"Thread resolved. Undo available."`, `"Thread reopened."`, `"Comment posted."`, `"Access granted to Devon Park."`
  - *Sparse sync/conflict transitions:* `"Offline. Comment draft saved locally."`, `"Back online. Comment synced."`, `"Conflict: Elena resolved this thread while you were replying."`
  - *Debounced `@mention` count:* `"3 matches"` / `"No matches"` only after ~250–300 ms typing pause.
  - *Optional coalesced remote summary:* When focus is **not** inside a composer, at most one coalesced alert per cooldown window (`"2 new replies in Section 12.4"`), paired with a user toggle to mute background thread announcements entirely.
- **On-demand presence/status:** Provide an explicit **Reviewers & status** button (e.g., `"3 reviewers active · 4 open comments"`) so screen-reader users can inspect who is present and current counts strictly when they choose.

### Contrast, Motion & Reflow
- Respect `prefers-reduced-motion: reduce` (instant scroll jumps, no drawer slide transitions).
- Ensure Forced Colors / Windows High Contrast preserves clause underlines, `Detached` icons, and active-thread borders without depending on background tints.

---

## 7. Verification Checklist (QA Acceptance)

- [ ] Annotating text highlights the exact phrase with a non-color cue and pairs with a non-overlapping margin card (or drawer sheet at narrow width / 200% zoom).
- [ ] Rewriting or deleting a commented clause never deletes the thread; `quotedExcerpt` stays readable under a `Detached` label and remains resolvable/reopenable.
- [ ] `@` typeahead works fully by keyboard, disambiguates duplicate names by role/team, flags `No access` upfront, inserts atomic chips removed in one `Backspace`, and never emails a 403 link when mentioning someone without access.
- [ ] Viewers/Commenters see accurate upfront capability cues and draft preservation on mid-session downgrade.
- [ ] Resolve collapses to `Resolved` with Undo and system log line (never deletes); Reopen restores with a system log line; Delete requires confirmation and leaves a tombstone if replies exist.
- [ ] Every annotated clause offers programmatic linkage plus a focusable jump-and-return trigger restoring exact source focus on `Escape` / **Back to clause**.
- [ ] Resolve, Reopen, Delete, and remote updates never drop focus to `<body>`, never hijack typing, and never emit assertive live-region chatter.
