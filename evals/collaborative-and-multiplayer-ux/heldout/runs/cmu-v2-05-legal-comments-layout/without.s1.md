# Meridian Counsel — Comment Threads, @Mentions, Resolve/Reopen & Accessibility Spec

## 1. Scope, Roles, and Core Concepts

**Product context:** Collaborative vendor-contract review surface handling confidential legal agreements, redlines, and multi-party counsel feedback.

**Design invariants:**
1. **Never lose audit history.** Deleting a clause or editing commented text never deletes a thread, never auto-resolves it, and never overwrites the original quoted text.
2. **Never leak confidential access via comments.** An `@mention` never silently grants document access or emails contract text to an unentitled person.
3. **Never steal focus or flood screen readers.** Background collaborator activity never moves focus, scrolls the viewport, collapses an active thread, or emits per-event live alerts.
4. **Never rely on color or hover alone.** Status, access gaps, and clause edits are encoded with icons, borders/underline styles, and text labels.

**Role matrix (per contract):**

| Role | View comments | Reply / Create thread | `@mention` no-access user | Resolve / Reopen | Re-anchor detached thread |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Owner / Contract Admin** | Yes (all visible scopes) | Yes | Can grant access & notify (subject to org policy) | Any thread | Yes |
| **Editor / Reviewer** | Yes | Yes | Grant only if share-enabled; otherwise request access | Any thread | Yes |
| **Commenter** | Yes | Yes | Request access (cannot grant) | Own-authored threads only | No (can propose via reply) |
| **Viewer** | Yes (read-only) | No | N/A | No | No |
| **No-access user** | No | No | N/A | No | No |

**Thread visibility scope (orthogonal to role):** Every thread belongs to either `internal` (reviewing org only) or `shared` (visible to vendor/external collaborators on the contract). Mentioning and resolving always check **both** document access and thread visibility scope.

---

## 2. Thread Placement & Responsive Layout

### 2.1 Viewport Breakpoints

| Viewport / Reflow state | Contract pane | Where threads sit | Interaction & dismissal |
| :--- | :--- | :--- | :--- |
| **Desktop (`≥1200px`)** | Left pane, bounded `65–75ch` reading measure | Persistent docked **right margin rail** (`320–360px`). Collapsible via toolbar toggle; collapsed state persists per user per device. | Non-modal. Both contract text and threads remain interactive. |
| **Tablet / Narrow desktop (`768px–1199px`)** | Full-width document with compact clause margin pills | Collapsible **right slide-over drawer** (`340px`). Opening a thread docks over the right edge with subtle scrim only when triggered from "All comments". | Clicking outside or pressing `Esc` closes the drawer if there is no unsaved draft; if focused clause is near the right edge, scroll horizontally inside panel avoidance (`padding-inline-end` clearance) rather than obscuring the text. |
| **Mobile / High Zoom (`<768px`, incl. 400% zoom at 1280px)** | Single-column reflow (no horizontal scroll, WCAG 1.4.10) | **Full-height sheet / routed thread view** opened from inline marker or clause comment pill. | Contains explicit **"Back to clause"** header button and restores focus to the triggering marker on close. |

### 2.2 Rail Structure, Ordering, and Filtering

- **Filter tabs at top of rail:** `Open (N)` (default), `Resolved (N)`, `All (N)`, plus a dedicated **`Detached (N)`** collapsible group pinned at the top of `Open` (and filterable) whenever `N > 0`. Open detached threads are **never** hidden in a separate tab users miss.
- **Document-level threads** (not attached to a specific clause, if enabled) sit in a separate collapsible `"General document comments (N)"` section above clause-anchored threads, distinct from `Detached`.
- **Sort order (deterministic):** Strictly by **document anchor position** (`clauseOrder`, then `startOffset`, then `endOffset`, then `createdAt` ascending). New replies never reorder cards in the rail.
- **Vertical alignment (Desktop rail):**
  - The **selected/active thread** pins flush to the vertical top of its highlighted clause text.
  - Neighboring unselected threads flow above/below with a `12px` minimum gap and never overlap or clip.
  - When a user selects a thread from the rail, the contract scrolls smoothly (instant under `prefers-reduced-motion`) to place the anchor ~30% from viewport top with `scroll-margin-top` clearing sticky headers (WCAG 2.4.11).
- **Card density:** Unselected threads with `>2` replies collapse middle replies behind `"Show N earlier replies"`. Selecting a thread expands it in place.
- **Print / Export:** Clean execution PDF omits comments by default. `"Review copy with comments"` exports anchored numbered callouts/endnotes with author, timestamp, status, and quoted text; internal-only threads are excluded automatically on external export.

---

## 3. Linking Clauses to Threads (Anchor Model & Pairing)

### 3.1 Dual-Key Data Model

Each thread stores an **anchor record** designed to survive numbering shifts and redlines:

```json
{
  "threadId": "thr_01J...",
  "visibility": "internal | shared",
  "status": "open | resolved",
  "anchorState": "anchored | shifted | detached",
  "detachedReason": "null | span_deleted | clause_deleted",
  "clauseId": "cl_8f2a...",
  "endClauseId": "cl_8f2a...",
  "displayClauseLabel": "§4.2 Limitation of Liability",
  "originalClauseLabel": "§4.2 Limitation of Liability",
  "baseRevisionId": "rev_142",
  "selector": {
    "startOffset": 118,
    "endOffset": 204,
    "exact": "in no event shall aggregate liability exceed fees paid in the prior 12 months",
    "prefix": "Except for excluded claims, ",
    "suffix": " preceding the claim."
  },
  "quotedTextSnapshot": "in no event shall aggregate liability exceed fees paid in the prior 12 months"
}
```

- `clauseId` is immutable and survives renumbering (`§4.2` → `§4.3`). `displayClauseLabel` is computed dynamically from document structure; `originalClauseLabel` is preserved for audit clarity if the section changes.
- `quotedTextSnapshot` is **immutable**—it always reflects what the author originally commented on.
- Cross-clause selections record both `clauseId` and `endClauseId` (plus intermediate clause IDs) and display e.g. `§4.2–§4.3`.

### 3.2 Visual & Interactive Coupling

| State | Document highlight | Clause gutter / heading pill | Thread card in rail |
| :--- | :--- | :--- | :--- |
| **Open (resting)** | Subtle tinted background + thin solid bottom border | Count pill (`2 open`) at clause heading | Crisp left accent bar + `"Open"` text badge |
| **Open (active/selected)** | Stronger tint + distinct top/bottom border (≥3:1 contrast) | Pill shows active ring | Elevated border + header label `§4.2 · Limitation of Liability` |
| **Shifted / Edited** | Highlight on remapped span + dashed bottom border | Count pill includes warning triangle + `"edited"` | `"Text changed since comment"` inline notice + `"Compare"` toggle |
| **Detached (span deleted)** | Compact dashed insertion tombstone icon at deletion point | Count pill includes `"detached"` | Status badge `Text deleted` + immutable original quote + `"View in redline"` + `Re-anchor` |
| **Detached (clause deleted)** | No live node (visible as tombstone when Redline mode is on) | N/A (grouped under rail's `Detached (N)` section) | Badge `Clause deleted` + `Was §7.3 · Force Majeure` + deleter/time + `"View deleted text"` + `Re-anchor` |
| **Resolved** | Hidden when `Open` filter is active; muted dotted underline when `Resolved`/`All` shown | Hidden unless `Show resolved` enabled (shows `N resolved` history icon) | Muted header + checkmark icon + `"Resolved"` label + `Reopen` button |

- **High contrast / Forced Colors:** Use `border-style` / `text-decoration-style` / `outline` (solid vs dashed vs dotted) alongside icons so states survive Windows Forced Colors Mode.
- **Multiple/overlapping threads:** Clicking a clause gutter badge lists/scrolls to its threads in offset order. Clicking a span where two threads overlap opens a compact inline picker (`Author · First line · Status`), ordered by `startOffset` then `createdAt`.
- **Bidirectional navigation:** Selecting a document highlight focuses/expands the matching thread card in the rail; clicking a thread card (or its `"Jump to clause"` link) highlights and scrolls to the anchor in the contract.

---

## 4. Lifecycle When Commented Clauses Are Edited, Moved, or Deleted

### 4.1 Deterministic Re-Anchoring Rules

| Document change | Anchor resolution | `anchorState` | User-facing behavior |
| :--- | :--- | :--- | :--- |
| **Edit outside commented clause** | No change | `anchored` | Silent; no noise. If numbering shifts (`§4.2` → `§4.3`), label updates automatically (`Originally §4.2` in audit metadata). |
| **Edit inside clause, outside span** | OT/CRDT offset transform | `anchored` | Highlight tracks cleanly; exact quote unchanged; zero noise. |
| **Minor non-material edit inside span** (e.g., whitespace, comma, spelling; exact `prefix`/`suffix` match, no legal-term change) | Re-map boundaries via offset transform + TextQuoteSelector fallback | `shifted` | Highlight tracks updated span. Thread card shows subtle `"Text edited"` badge + expandable mini-diff (`Original` vs `Current`). Original quote snapshot stays immutable. |
| **Material edit inside span** (negation, modal verbs like `shall`/`may`/`must`, numbers, dollar figures, dates, durations, defined terms—flagged even if string similarity is high) | Re-map to updated span | `shifted` (material) | Prominent `"Commented text changed"` notice on card with inline redline diff (`Original` vs `Current`). **Never** auto-resolve; prompt reviewer visually to verify objection. |
| **Clause moved / reordered** | `clauseId` persists | `anchored` | Thread moves with clause and rail re-sorts to new document order. Audit note logs `"Moved from §4.2 to §6.1"`. |
| **Clause split into two** | If span stays within one fragment, follow that `clauseId`. If span crosses split, attach to first fragment and record `relatedClauseIds`. | `anchored` (clean) or `shifted` (cross-split) | Cross-split displays `"Clause was split — verify anchor"` with `Re-anchor` option. |
| **Clause merged into another** | Locate via TextQuoteSelector inside merged `clauseId` | `shifted` | Re-links to merged clause; keeps `quotedTextSnapshot` and shows merge note if surrounding text changed. |
| **Commented span deleted inside live clause** | Collapse anchor to deletion offset (`tombstone`) | `detached` (`span_deleted`) | Thread **stays in `Open`**, displays `Text deleted` badge, original quote, actor/timestamp, `"View in redline diff"`, and `Re-anchor`. |
| **Entire clause deleted** | Preserve `lastKnownClauseId`, `lastKnownClauseLabel`, section title, deletion revision | `detached` (`clause_deleted`) | Thread **stays in `Open`**, placed in the rail's top pinned **`Detached (N)`** section. Shows `"Was §7.3 · Force Majeure"`, deleted quote, actor/timestamp (if permitted), `"View deleted text"`, and `Re-anchor`. |
| **Undo / Restore deleted clause** | Match restored `clauseId` or tombstone selector | Reverts to `anchored` | Auto-reattaches thread to restored text and logs re-attachment event (unless user had manually re-anchored or resolved it). |
| **Edit/delete on a `Resolved` thread** | Same anchor/tombstone tracking | Updated normally; **`status` stays `resolved`** | **Do not silently reopen** resolved threads (prevents alert churn). Show `"Resolved prior to edit"` / `"Resolved before clause deletion"` inside the thread history view. |
| **Simultaneous comment + deletion race** | Server compares `baseRevisionId` against head revision | `detached` | Server **accepts and saves** the comment instead of dropping it; shows inline confirmation: `"The text you commented on was just deleted — saved as a detached comment with original quote."` |

### 4.2 Manual Re-Anchoring (Keyboard & Pointer Safe)

- Available to **Editors/Reviewers** and **Owners** on `shifted` or `detached` threads.
- Clicking **`Re-anchor`** activates an explicit non-trapping mode with a top bar banner: `"Select text in the contract to link this thread, or pick a clause below. Esc to cancel."`
- Provides **both** pointer text selection **and** an accessible **clause picker combobox** (`§4.2 Limitation of Liability`, `§5.1 Confidentiality`, ...) so keyboard and screen-reader users can re-anchor cleanly without drag-selecting text.
- Preserves original `quotedTextSnapshot` alongside the new anchor and logs `reanchoredBy`, `reanchoredAt`, old/new clause labels.

---

## 5. `@Mention` Input & No-Document-Access Workflow

### 5.1 Combobox Interaction & Parsing

- **Trigger:** Typing `@` at line start, after whitespace, or after opening punctuation (`(`, `[`, `"`, `/`). Does **not** trigger mid-word or inside email addresses (`legal@vendor.com`). Also expose an explicit **`@ Mention`** toolbar button in the composer for touch and discoverability.
- **Query rules:** Matches full name, email, or team/department across spaces up to 40 chars. Dismisses on `Esc`, double-space with zero results, or blur. `Esc` closes only the popup and preserves the typed literal text and draft.
- **Keyboard contract (WAI-ARIA 1.2 `combobox` + `listbox`):**
  - DOM focus **stays inside** the composer input while the popup is open.
  - Input exposes `role="combobox"`, `aria-autocomplete="list"`, `aria-expanded`, `aria-controls="<listbox-id>"`, `aria-activedescendant="<active-option-id>"`.
  - `ArrowDown` / `ArrowUp`: move active option (wrapping cleanly).
  - `Enter` / `Tab`: insert atomic mention token + trailing space.
  - `Escape`: close popup only (does not close thread/drawer).
  - **Do not hijack** `Home`, `End`, `ArrowLeft`, or `ArrowRight`—users must remain able to edit cursor position inside a multiline composer.
- **Atomic mention tokens:** Rendered as non-editable structured chips storing `{ userId, displayName, accessSnapshot, mentionedAt }`. Single `Backspace` deletes the whole chip cleanly (recoverable via `Cmd/Ctrl+Z` undo). Pasted `@name` plain text is not auto-linked to users without explicit disambiguation.
- **Directory scoping & suggestion order:**
  1. Active participants on this thread/document (with access).
  2. Other document collaborators (with access).
  3. Permitted workspace/org directory members **without document access**, visually separated under a `"No access to this contract"` group heading.
  - **Confidentiality guard:** Never suggest contacts from unrelated vendor contracts or across restricted tenant boundaries.
- **Suggestion row anatomy:** Avatar/initials, **Full Name**, **Role / Email** (to disambiguate duplicate names), and an explicit **access badge** (`Can edit`, `Can comment`, `View only`, or lock icon + `No access`). Never rely on grayed-out text alone.

### 5.2 Mentioning Someone Without Document Access (or Thread Visibility)

> **Security invariant:** Drafting, inserting, or posting an `@mention` **never** auto-grants access, **never** sends contract text or clause quotes to an unentitled user, and **never** discards the author's comment draft. Permissions are **re-verified server-side** on `POST`.

- **While drafting (non-blocking):**
  - The inserted chip shows a dashed border + lock icon + accessible name `"Elena Vance, does not have access to this contract"`.
  - A non-modal **inline warning strip** appears above the composer actions (deduplicated if multiple users lack access — e.g., `"Elena Vance and 1 other don't have access. They won't be notified unless access is granted."`). **Never** interrupt typing with a modal dialog.
- **At submit time (role- and policy-gated):**

| Author / Policy Case | Choices presented | Default / Safest action | Notification & text-leakage rule |
| :--- | :--- | :--- | :--- |
| **Case A: Author can Share** (and policy permits adding this user) | If unentitled mentions remain, clicking `Post comment` opens a focused confirmation dialog (or author resolves inline in strip):<br>1. **`Grant access & notify`** — pick role (`Commenter` default, or `Viewer`; **never** default to `Editor`), scope warning if external domain or `internal`-only thread.<br>2. **`Post without granting access`**<br>3. **`Cancel / Edit draft`** | No auto-grant. Safe default checkbox **"Include quoted clause text in email notification"** is **OFF** by default (configurable DLP policy). | If granted: user receives document access + single notification respecting DLP snippet policy. If posted without access: zero notification sent; chip displays `No access — not notified` with inline `"Grant access"` action. |
| **Case B: Author cannot Share** (e.g., Commenter / restricted Editor) | 1. **`Post & request access`** (notifies Document Owner/Admin with requested user, suggested role `Commenter`/`Viewer`, and thread link)<br>2. **`Post without notifying`**<br>3. **`Remove mention / Cancel`** | `Post without notifying` (no unauthorized escalation). | Mentioned user receives **zero** emails and zero contract metadata until an Owner approves. |
| **Case C: Policy-blocked** (deactivated account, blocked external domain, DLP / ethical wall) | 1. **`Post without notifying`** (mention saved as inert badge, never triggers notification)<br>2. **`Remove mention / Cancel`** | Explain neutrally without leaking conflict-wall details: `"This person can't be added to this contract under workspace access rules. Contact a Contract Admin."` | Zero outbound traffic to blocked user. |

- **External / opposing counsel guardrail:** If a thread is `internal` and the mentioned user only has `external`/vendor access, treat visibility mismatch identically to no-access (`"Elena Vance only has external access and can't view internal threads"`). Never offer to silently downgrade an `internal` thread to `shared`.
- **Retroactive access:** If an unentitled user is later granted access via the Share dialog (matching thread visibility), do **not** retroactively spam them with old mentions automatically. Show an explicit optional checkbox (`"Notify about N existing mentions"`) in the Share dialog, defaulting to unchecked.
- **Partial/server failures:** If `Grant access & post` fails (network, SSO, revoked share rights, policy change), **neither silently drop the comment nor claim access was granted**: keep the draft intact, display a specific error (`"Couldn't grant access to Elena Vance. Your comment wasn't posted."`), and offer **`Retry`**, **`Post without notifying`**, or **`Cancel`**.
- **Group mentions (if enabled):** Summarize unentitled members (`"3 of 12 members in @Legal-Ops don't have access"`) instead of rendering stacked banners; never bulk-grant access to a group without explicit confirmation listing the exact count and role.

---

## 6. Resolve / Reopen Workflow

### 6.1 State Machine & Audit Record

- **Primary state:** `open` ↔ `resolved` (orthogonal to `anchorState`).
- **Audit trail:** Every transition appends an immutable record `{ action: 'resolved' | 'reopened' | 'resolve_reverted', actorId, actorParty, timestamp, documentRevisionId, note }`. Threads with replies are never hard-deleted.
- **Party attribution:** Show actor name and party/role where relevant (`"Resolved by Marcus Lee (Vendor Counsel)"`) so external vs. internal sign-off is unmistakable.

### 6.2 Resolving

- **Trigger:** Button labeled `Resolve` (accessible name: `"Resolve thread on §4.2 Limitation of Liability"`).
- **Frictionless optional note:** Never block `Resolve` behind a mandatory modal. Resolve immediately in 1 click, with an optional inline `"Add note"` affordance in the confirmation/resolved view. When the composer contains text, expose a direct **`Comment & resolve`** secondary button for single-step logged closure.
- **Unsaved draft guard:** Clicking `Resolve` while an unposted reply draft exists in that thread prompts inline: **`Post reply & resolve`**, **`Discard draft & resolve`**, or **`Cancel`** (default focus on `Cancel`).
- **Post-resolve behavior & WCAG 2.2.1 Undo:**
  - Highlight hides from default reading view (unless `Show resolved` is toggled on).
  - Status toast displays `"Thread on §4.2 resolved. [Undo]"` for `10s`, **and** undo/reopen remains permanently reachable in the `Resolved` filter and clause history (never toast-only!).
  - **Focus destination (never drop to `<body>`!):**
    - When `Open` filter hides the resolved thread: move focus to the **next open thread header** → if none after, the **previous open thread header** → if zero open threads remain, the **empty-state heading / `"View resolved threads"` button**.
    - When `All` filter keeps the thread visible: keep focus on its **`Reopen`** button.
    - On mobile full-screen sheet: navigate back to the clause marker and announce `"Thread resolved. Returned to §4.2."`

### 6.3 Reopening & Concurrency

- **Trigger:** Explicit `Reopen` button on any resolved thread (`Resolved` tab, `All` tab, or clause history).
- **Replying to a resolved thread:** Do not silently bury new objections inside a closed thread. The composer's primary submit button changes to **`Reply & reopen`**, paired with a secondary `"Add note without reopening"` action.
- **Post-reopen behavior:** Logs `reopened` event, restores document highlight (or flags `Detached` if the original text was deleted), and re-inserts the thread at its document-offset position in `Open`. When triggered inside the `Resolved` tab, **keep the user on `Resolved`** for batch triage, move focus to the next resolved thread, and provide a toast link `"Thread reopened — [View in Open]"`.
- **Undo Resolve:** Restores `open` state immediately and logs `resolve_reverted` in the audit trail (never deletes the prior audit entry).
- **Concurrency conflict:** If another user resolves or reopens the thread while you act or draft, refresh thread state without wiping your draft and announce once politely (`"Thread was already resolved by Dana Park at 2:14 PM"`).

---

## 7. Keyboard, Focus Management & Screen-Reader Architecture

### 7.1 Landmarks, Structure, and Discovery

- **Region hierarchy:**
  - `<main aria-label="Contract document">`: Strict heading tree (`<h1>` contract title, `<h2>` sections, `<h3>` clauses such as `§4.2 Limitation of Liability`). Screen-reader users can jump across clauses via standard heading navigation.
  - `<aside aria-label="Comments">`: Starts with a passive summary (`"14 open, 2 detached, 6 resolved"`), filter controls, optional `<section aria-label="Detached comments">`, and an ordered list of thread `<article>` cards matching document order.
- **Skip / jump links (visible on focus at top of workspace):**
  - `"Skip to comments (14 open)"`
  - `"Jump to detached comments (2)"` (rendered only when `>0`)
  - `"Jump to next open comment"`
  - `"Keyboard shortcuts"`
- **Clause-level discovery without breaking sentence reading:**
  - Avoid stuffing verbose metadata directly into mid-sentence reading text.
  - **Primary discovery at clause heading:** Append a compact, focusable pill button right after the clause heading (`"2 open comments on §4.2 Limitation of Liability, 1 edited"`). Users scanning headings immediately know which clauses have feedback and warnings.
  - **Inline span marker:** Wrap the highlighted phrase with semantic `<mark>` (`role="mark"`, `aria-details="<threadId>"`) **plus**—because screen-reader support for `aria-details` varies across JAWS/NVDA/VoiceOver—a compact focusable marker button immediately at the **end** of the highlighted span with a crisp accessible name (e.g., `"Comment 1 of 2, open"` / `"Comment 1 of 2, edited"` — ≤6 words so speech output stays snappy).
  - *Note for AT Browse Mode:* Provide a workspace toggle `"Hide inline comment buttons while reading"` for uninterrupted contract reading, keeping clause-heading pills intact.

### 7.2 Keyboard Model & Shortcut Safety

- **Comments Rail navigation (Roving `tabindex`):**
  - `Tab` enters the rail **once** onto the active (or first) thread card header—never forces users to tab through dozens of cards.
  - `ArrowDown` / `ArrowUp`: move between thread headers. `Home` / `End`: first / last thread.
  - `Enter` / `Space`: expand thread and expose its internal controls.
  - `Tab` inside an expanded thread steps logically: `Jump to clause` → `Compare diff` (if shifted/detached) → `Resolve`/`Reopen` → `Reply` composer → exits rail cleanly.
- **Workspace / Region shortcuts (proposed defaults; disableable/remappable per WCAG 2.1.4):**
  - `F6` / `Shift+F6`: cycle focus between `Document Toolbar` → `Contract Document` → `Comments Rail` → `Active Composer`.
  - Next / Previous open comment: exposed as **toolbar buttons** + customizable shortcut (e.g., `Alt+Shift+]` / `Alt+Shift+[` matched via `event.code` to avoid macOS Option dead-key/symbol conflicts and avoid browser-reserved combos like `Ctrl+Shift+N` or `Ctrl+J`).
  - `Cmd/Ctrl+Enter`: submit active comment/reply.
  - `Escape`: strictly **layered** — closes `@mention` popup → closes confirmation dialog → exits `Re-anchor` mode → closes mobile/tablet drawer → returns focus from rail thread card to document marker. Never discards unsaved text silently.
  - **Screen-reader Virtual Cursor / Browse Mode safety:** Do **not** bind bare single-letter shortcuts (`J`, `K`, `R`, `E`) globally—they collide with NVDA/JAWS Browse Mode and VoiceOver Quick Nav. Scope single-key actions strictly inside dedicated non-editable list widgets if enabled, with an explicit toggle to disable all character shortcuts.

### 7.3 Focus-Management Transition Table

| Action | Focus destination | Scroll / Return behavior |
| :--- | :--- | :--- |
| Activate inline marker or clause pill | Selected thread's heading (`tabindex="-1"`) | Opens rail/drawer if closed; stores `lastTriggerElement`; aligns thread cleanly. |
| Click **`Jump to clause`** in rail | Triggering clause marker/span (or tombstone in Redline diff if detached) | `scroll-margin-top` clears sticky bar; instant scroll on `prefers-reduced-motion`; stores `lastThreadId` for return. |
| Press **`Esc`** / **`Back to clause`** on thread card | `lastTriggerElement` (exact marker or clause pill) | Closes drawer/sheet on tablet/mobile; keeps desktop rail docked. |
| Post **new thread** | Newly created thread card header (`tabindex="-1"`) | Confirms placement; polite announcement `"Comment posted on §4.2"`. |
| Post **reply** | Cleared reply input (ready for follow-up or `Esc` to exit) | Single polite announcement `"Reply posted"`; never re-reads full thread. |
| Cancel / Discard draft | `Keep editing` default in confirm dialog → on confirm, `lastTriggerElement` | Never loses draft without explicit confirm. |
| **Resolve** (hidden by `Open` filter) | Next open thread header → previous → empty state / `"View resolved"` button | Keeps keyboard flow unbroken; mobile sheet returns to clause marker. |
| **Resolve** (visible in `All` filter) | **`Reopen`** button inside same thread | No focus jump. |
| **Reopen** (in `Resolved` tab) | Next resolved thread header (with `"View in Open"` toast link) | Preserves batch triage context. |
| Open **@mention popup** | Stays in composer (`aria-activedescendant` tracks option) | `Esc` closes popup only; selection restores caret right after inserted chip + space. |
| Open **Access-grant dialog** on submit | Dialog heading / first safe control (`aria-modal="true"`) | Traps focus; `Esc` returns focus to **`Post comment`** button with draft intact. |
| Delete own comment | Next comment in thread → thread header if none left | Confirm defaults to `Cancel`. |

**Focus visibility:** Minimum `2px` `:focus-visible` ring with `≥3:1` contrast against adjacent surfaces, never clipped by `overflow: hidden` rail containers (`scroll-padding-block` applied to scroll regions).

### 7.4 Live-Region & Notification Hygiene (Anti-Flooding Policy)

Use **exactly two** off-screen live regions at the application root (never attach `aria-live` to every thread card, scroll list, or diff node):
1. **Polite channel:** `role="status" aria-live="polite" aria-atomic="true"`
2. **Assertive channel:** `role="alert" aria-live="assertive"`

| Event | Channel | Rule / Throttling | Example utterance |
| :--- | :--- | :--- | :--- |
| Collaborator typing indicator | **None (Silent)** | Never live-announce. Visual only. | — |
| Presence (join/leave/cursor) | **None (Silent)** | Visual avatars only. | — |
| Remote new thread / reply in **other** threads | **None (Silent)** | Update passive toolbar/rail badge (`"3 updates"`) only. | — |
| Remote edit elsewhere / thread re-sort | **None (Silent)** | Never announce or steal scroll/focus. | — |
| `@mention` result count | **Polite** | Debounce `250–300ms` after typing stops; never announce per keystroke. | `"4 suggestions. Lock icon means no access."` |
| Remote reply in **currently focused** thread | **Polite (Batched)** | **Paused while user is typing or inside a menu/dialog.** Coalesce over `3s`; max 1 alert per `15s`; **never** auto-read comment body. Show passive `"1 new reply"` button instead if user is composing. | `"2 new replies from Dana Park."` |
| Edit/delete affecting **currently focused** thread's clause | **Polite (Batched)** | Max 1 alert per `30s` edit burst. | `"§4.2 edited by Vendor Counsel. Marked edited."` |
| User-initiated confirmations (post, resolve, reopen, filter change) | **Polite** | ≤10 words; avoid duplicate button-state + toast double-reads. | `"Thread on §4.2 resolved. Undo available."` |
| Failed save / offline / revoked access / policy error | **Assertive** | Immediate, actionable, preserves draft. | `"Couldn't post comment. You're offline. Draft saved locally."` |

- **User preference:** Provide `"Mute live activity updates"` checkbox in Comments settings. Default behavior keeps background threads completely silent; full-quiet mode disables even focused-thread remote announcements, leaving a manual `"Refresh updates"` indicator.
- **No remote layout theft:** Incoming comments, resolutions, or clause edits **never** auto-scroll the document, collapse an open card, or displace the active input caret.

---

## 8. Key Edge Cases & Failure Modes

- **Long contracts (100+ pages) / virtualization:** Do not drop off-screen threads from keyboard/SR navigation. Keep the Comments Rail backed by the full ordered index (not only rendered DOM pages) so `Next/Prev comment` and heading jump reliably scroll and hydrate the target clause before assigning focus.
- **Draft preservation:** Auto-save unsaved comment/reply drafts per `(userId, documentId, threadId)` across accidental closes, session expiry prompts, and offline blips (warn or encrypt/clear on logout for shared devices).
- **Duplicate names:** Always include role/department or email inside `@mention` rows and accessible names (`"Alex Chen, Finance Counsel, can comment"`).
- **High zoom (200–400%) & narrow screens:** Reflow switches to single-column + bottom sheet / routed view with no horizontal scroll or clipped focus rings.
- **External vs. internal export:** Clean PDFs and external share packages always strip `internal`-scoped threads and unapproved no-access mentions.
- **Empty states:** Clear concise text with single next action (e.g., `"No open threads. Select any clause text to start a review, or view 6 resolved threads."`).

---

## 9. Verification & Acceptance Criteria

1. **Anchors & edits:** Renumbering clauses updates labels without losing links; material edits (`shall` → `shall not`, `$1M` → `$5M`) flag `shifted` with diff while keeping `quotedTextSnapshot` immutable; deleting a clause keeps open threads visible in `Detached (N)` and restores cleanly on Undo.
2. **Access security:** Posting a mention for a no-access user triggers zero emails and zero contract-text leakage until access is explicitly granted or approved; server rejects client-spoofed access flags; `internal` thread mentions never leak to `external`-only users.
3. **Resolve/Reopen:** Undo works after toast dismissal via `Resolved` filter; replying to a resolved thread asks explicitly via `Reply & reopen`; resolving never drops focus to `<body>` and never discards an unsaved reply draft.
4. **Keyboard-only:** Full end-to-end flow (discover clause → jump to thread → `@mention` with `ArrowDown`/`Enter` → handle no-access dialog → resolve → reopen → re-anchor via clause picker) works without a mouse and respects layered `Esc`.
5. **Assistive tech:** Tested across **NVDA + Firefox/Chrome**, **JAWS + Chrome**, and **VoiceOver + Safari (macOS)** — confirm clause heading pills announce counts clearly, `aria-details` fallback buttons work universally, live regions do **not** chatter during typing indicators or background edits, and Browse Mode / Quick Nav keys remain unbroken.
6. **Reflow & contrast:** Passes at `320px` CSS width (400% zoom), Windows Forced Colors Mode, `prefers-reduced-motion`, and ≥4.5:1 text / ≥3:1 non-text UI contrast checks.
