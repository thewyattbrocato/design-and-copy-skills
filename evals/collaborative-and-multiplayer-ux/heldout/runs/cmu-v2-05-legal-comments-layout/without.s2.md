# Meridian Counsel — Contract Review Comments & Accessibility Spec

Behavior, data-model, permission, and accessibility specification for **anchored comment threads**, **@mention input**, **Resolve / Reopen**, and **keyboard / screen-reader navigation** on the collaborative vendor-contract review page.

---

## 1. Scope, Roles & Visibility Model

Because Meridian Counsel is a vendor-contract review surface (not a generic doc editor), every comment thread carries an explicit visibility boundary that governs mentions, access grants, and resolution rights.

### Thread Visibility Scopes

| Scope | Who can see it | Visual marker | External @mention rule |
| --- | --- | --- | --- |
| **Internal only** | Workspace members (Legal, Procurement, Finance, Stakeholders) | Lock icon + `Internal` label + muted slate header bar | **Blocked from auto-sharing.** Requires explicit scope change or manual warning confirmation (see §4.4). |
| **Shared with vendor** | Workspace members + invited vendor contacts | Globe/people icon + `Shared` label + distinct border/tag | Eligible for least-privilege access prompt if the mentioned user lacks doc access. |

*Default visibility:* When starting a new thread on a shared contract, default to the user's **last-used scope** within that contract, or **Internal only** on first visit (fail-safe against accidental vendor leakage). Always display the active scope badge inside the composer before the user types, with a toggle next to `Post`.

### Role Matrix (Summary)

| Role | View / Comment | Resolve | Reopen | Grant doc access on @mention | Re-anchor orphaned thread |
| --- | --- | --- | --- | --- | --- |
| **Doc Owner / Legal Admin** | Yes (all scopes) | Yes | Yes | Yes (subject to external-domain DLP) | Yes |
| **Internal Editor** | Yes (all scopes) | Yes | Yes | Only if `canShare` enabled; otherwise requests Owner | Yes |
| **Internal Reviewer / Commenter** | Yes (all scopes) | Own threads + threads assigned to them | Yes | No (can trigger Owner access request) | No (suggest only) |
| **External Vendor Editor / Reviewer** | `Shared` threads only | Own threads + threads flagged to vendor (or *Propose resolution* — see §8) | `Shared` threads only | No | No |
| **Viewer** | Read-only (assigned scope) | No | No | No | No |

---

## 2. Where Threads Sit & How They Link to Clauses

### 2.1 Spatial Layout & Responsive Breakpoints

| Viewport | Contract canvas | Thread rail placement | Interaction |
| --- | --- | --- | --- |
| **Desktop (`≥ 1200px`)** | Centered column (`62–72ch` readable measure) with sticky clause outline on left (`240px`, collapsible). | **Right margin rail (`320–360px`)** rendered beside the contract canvas. | Cards align vertically with their clause anchor's top offset. Scroll follows the document naturally. |
| **Tablet / Narrow laptop (`768–1199px`)** | Contract stays readable (`≥ 55ch`); rail collapses to a compact gutter badge column (`44px`). | **Slide-over non-modal side sheet (`340px`)** triggered by clicking any clause indicator or header counter. | Opening the sheet shifts focus to the target thread; `Esc` closes and returns focus to the clause marker. |
| **Mobile (`< 768px`)** | Full-width contract canvas with sticky compact toolbar. | **Modal bottom sheet (`70–90%` height)** with drag handle and explicit Close button. | Focus-trapped modal (`role="dialog" aria-modal="true"`); background becomes `inert`. |

**Vertical positioning & collision algorithm (Desktop rail):**
1. **Default rest position:** Each visible card targets `y = anchorRect.top` relative to the contract wrapper.
2. **Collision stacking:** Sort visible threads in document order (`clauseOrder`, then `startOffset`, then `createdAt`). Maintain `cursorY`: place each card at `max(targetY, cursorY + 12px gap)`.
3. **Active thread priority:** When a user selects a clause highlight or thread card, pull the **active card** to align directly with `anchorRect.top` (clamped inside viewport bounds so it doesn't float off-screen), pushing cards above it slightly up and cards below it slightly down with a brief connector line (`SVG` elbow / hairline) linking the active card to its exact highlight span.
4. **Card height cap & truncation:** Collapsed thread cards show: scope badge + clause ref + status chip + anchor excerpt (1 line) + first comment (clamped to 3 lines) + reply count (`3 replies`) + action footer (`Resolve`). Expanding a card reveals the full reply stack and composer. Only **one** thread card is expanded/editing at a time to keep rail density predictable.
5. **Filtering & Orphaned queue:** Top of the rail has a compact sticky filter bar:
   - Segmented tabs / filter: `Open (12)` · `Resolved (5)` · `Orphaned (2)` · `All`
   - Secondary toggles: `Assigned to me` / `Internal only` / `Shared` / `Quiet reading` (mutes live updates — see §6.5).
   - **Orphaned threads** (deleted clause/anchor) leave the positional margin alignment so they never pile awkwardly at `y = 0`, and appear in the dedicated **`Orphaned`** view plus a slim pinned banner at the top of `Open` (`2 comments on deleted or changed text · Review`).
6. **Focus mode / Hide rail:** Users can toggle `Hide comments` to proofread clean contract text. Hiding the rail hides inline highlights (leaving subtle count pills only, or fully clean if `Clean print preview` is selected).

### 2.2 Dual-Anchor Data Model

Never rely solely on display section numbers (`"Section 4.2"`) or bare character offsets — legal redlines constantly insert, renumber, and edit paragraphs above. Store a **multi-signal anchor** per thread:

```json
{
  "threadId": "thr_01J...",
  "visibility": "internal",
  "status": "open",
  "anchorState": "anchored",
  "clause": {
    "stableId": "cls_9a4f",
    "displayNumberAtCreate": "4.2",
    "headingAtCreate": "Limitation of Liability",
    "sectionPath": ["Exhibit A", "4. Liability", "4.2"]
  },
  "span": {
    "revisionId": "rev_142",
    "startOffset": 118,
    "endOffset": 194,
    "exactQuote": "aggregate liability shall not exceed fees paid in the prior twelve (12) months",
    "prefix": "Except for Excluded Claims, ",
    "suffix": " immediately preceding the event",
    "textHash": "sha256:..."
  },
  "reanchoredFromRevisionId": null,
  "reopenCount": 0,
  "resolution": null
}
```

### 2.3 Bidirectional Linking & Special Cases

- **Clause → Thread:** Selecting/clicking an inline highlight or the clause's comment marker button activates the paired card, scrolls the rail card into view (if off-screen), elevates it visually (solid accent left bar + connector line), and focuses the thread heading when triggered via keyboard/button. Clicking text directly with a mouse highlights the card *without* stealing caret position if the user is actively editing the clause.
- **Thread → Clause:** Every card header renders a clickable clause reference button (`Section 4.2 · Limitation of Liability`). Activating it scrolls the clause into view (`scroll-margin-top`/`bottom` clearing sticky headers), flashes a non-color-only temporary outline (`2px solid`, fades after 2s, instant under `prefers-reduced-motion`), and moves focus to the anchor marker button.
- **Overlapping spans:** When two or more threads highlight overlapping text:
  - Layer background tint conservatively (max 2 intensity steps so text stays ≥ 4.5:1 contrast; never stack opaque mud).
  - Show a single grouped marker button at the clause boundary (e.g., `3 comments`), or cycle/expand a compact picker popover listing threads on that span ordered by `Open` before `Resolved`, newest activity first.
- **Multi-clause / cross-paragraph spans:** Anchor to the **first clause's** `stableId` for vertical alignment, store `secondaryClauseIds[]` so *every* spanned clause displays a subtle indicator and cross-links back to the same single thread card (never duplicate cards).
- **Tables, Schedules & Exhibits:** Anchor to stable `rowId` / `cellId` or exhibit item ID. Margin card cites `Schedule B · Pricing Table, Row 4` and highlights the cell/row border rather than mutating table column widths.
- **Deep links:** Support canonical URLs `/contracts/{docId}?thread={threadId}` (and optional `&clause={stableId}`). Opening a deep link switches the rail filter if needed (e.g., reveals a `Resolved` or `Orphaned` thread automatically without changing the user's saved default filter), scrolls both panes into alignment, and opens the target thread. If the user lacks access to the thread's visibility scope (`Internal` link opened by a vendor), show a neutral message (`"You don't have access to this comment."`) without leaking clause title, excerpt, or author.

---

## 3. When a Commented Clause Is Edited or Deleted

**Core invariant:** Legal comments are part of the review record. An edit, redline, accept-all, or deletion **never** silently deletes a comment thread or erases its original quoted text.

### 3.1 Lifecycle & State Matrix

| Event on clause / span | `anchorState` | Re-anchoring behavior | Card badge & excerpt UI | Highlight in doc |
| --- | --- | --- | --- | --- |
| **Non-overlapping edit** (text edited elsewhere in same clause or above) | `anchored` | Recompute offsets using `stableId` + exact prefix/quote/suffix match; update `displayNumber` dynamically (`Section 4.3`) while keeping historical ref tooltip if renumbered. | Normal. No warning badge. If renumbered, show subtle `Now §4.3 (was §4.2)`. | Tracks exact span cleanly. |
| **Minor overlapping edit** (e.g., typo fix, `$` amount tweak; similarity ≥ ~0.6 inside original bounds via diff-match-patch / LCS) | `drifted` | Snap highlight bounds to the edited span covering the modified text; preserve `exactQuote` from creation snapshot. | Amber chip: **`Text edited`**. Show expandable diff: *Originally:* `"...twelve (12) months..."` → *Now:* `"...twenty-four (24) months..."`. | Dashed bottom border / distinct tint on revised span. |
| **Major rewrite / full replacement** (similarity < 0.6, same `stableId` still exists) | `drifted` (clause-level fallback) | Fallback anchor from span to the **clause container** (`stableId`). Never blindly attach to a random sentence. | Amber chip: **`Text replaced — review anchor`**. Shows preserved `exactQuote` snapshot + `Re-anchor` action (for Editors/Owners). | Subtle left-margin bar on the clause heading; no misleading mid-sentence highlight. |
| **Clause split** (one clause broken into two) | `anchored` or `drifted` | Search child clauses for `exactQuote` match. If quote lives cleanly in one child, follow that child; if split across both, anchor as multi-clause spanning both children (`Text split`). | Shows `Clause split` note when spanning. | Follows matched text / both clauses. |
| **Clause merge** (two clauses combined into one) | `anchored` or `drifted` | Remap `stableId` to surviving clause ID; re-locate `exactQuote` within merged body; record alias in clause history. | Subtle `Merged into §4.1` note on card. | Tracks surviving span or clause level. |
| **Clause moved / reordered** (e.g., §4.2 moved to §7.5 or Exhibit B) | `anchored` | Follow `stableId`. Card moves vertically to the new position and updates live display label. | Subtle note: `Moved from §4.2 to §7.5`. | Normal highlight at new location. |
| **Tracked deletion (pending redline)** | `pending_deletion` | Keep anchor **inside** the strikethrough redline span until the deletion is accepted or rejected. | Muted red-amber chip: **`Marked for deletion`**. Thread stays in `Open` rail aligned to the redline. | Strikethrough text retains highlight tint + marker button. |
| **Accepted / hard deletion** (clause removed from current text) | `orphaned` | Move thread out of positional margin rail into the **`Orphaned`** queue (with count surfaced in `Open` banner). Retain `lastKnownNeighborClauseId` + `displayNumberAtCreate` + full `exactQuote` snapshot. | Red-neutral chip: **`Clause deleted`**. Body reads: `Originally on §4.2 · Limitation of Liability (deleted by [Name], [Date])` + quoted text + actions: `View in history`, `Re-anchor`, `Resolve`. | None (text gone); optional tiny deleted-anchor marker only when `Track changes / Show history` is on. |
| **Deletion undone / clause restored** | `anchored` (auto-restored) | If restored via Undo or history revert with matching `stableId` and text hash, automatically return thread from `orphaned` → `anchored` (preserve `reanchored` log entry). | Toast for actor: `"Restored §4.2 and re-linked 2 comments."` | Highlight reappears on restored text. |
| **Concurrent edit conflict** (two users edit/delete simultaneously) | Server-authoritative reconciliation | Client applies local optimistic state, reconciles on server revision ACK via OT/CRDT structural anchor IDs. Never lose a reply; if span shifts during reply typing, keep the composer open and show a non-blocking banner once posted (`"Text changed while you replied — anchor updated."`). | Badge updates silently in place (no disruptive modal). | Reconciles to server span. |

### 3.2 Manual Re-Anchoring Flow

Available to Doc Owners and Internal Editors on `drifted` or `orphaned` threads:
1. Click **`Re-anchor`** on the thread card.
2. Enters explicit **Selection Mode** with a persistent banner above the contract: `"Select new text for comment on §4.2, or press Esc to cancel."` (Screen-reader polite announcement matches.)
3. User highlights a new span (or clicks a clause header to anchor at clause level) and confirms **`Attach here`**.
4. System logs an immutable audit event: `Re-anchored from "prior twelve (12) months" (rev 142) to "prior twenty-four (24) months" (rev 158) by [Name]`. `anchorState` flips to `anchored`; `exactQuote` updates with prior quote retained under `"Anchor history"`.
5. **Cancellation:** `Esc` or `Cancel` exits mode cleanly and returns focus to the `Re-anchor` button on the originating card.

### 3.3 Auto-Prompt on Edit of Heavily Commented Text (Non-Blocking)

When an editor deletes a clause or makes a destructive replace affecting ≥ 1 **Open** thread, do **not** block typing with a modal. Instead, after the deletion commits (or on redline accept), show a single polite toast:
> `"Section 4.2 deleted. 2 open comments moved to Orphaned. Undo · Review"`

---

## 4. @Mention Input & No-Access Workflow

### 4.1 Trigger, Matching & Ranking

- **Trigger characters:** Typing `@` at the start of input, after whitespace, or after opening punctuation (`(`, `[`, `"`, `—`, `/`).
- **Non-triggers:** Do **not** trigger mid-word (`ops@acme.com`, `foo@bar`), immediately after a backslash (`\@`), or inside pasted email addresses.
- **Query matching:** Prefix + token fuzzy match on full name, email local-part, and role/department (e.g., `@pat` → `Pat Rivera`, `@proc` → `Procurement Team`). Spaces allowed up to 2 tokens while listbox has matches; close listbox if query exceeds 2 unmatched tokens or hits a terminating punctuation mark without matches.
- **Ranking order:**
  1. Participants already in **this thread**
  2. Active collaborators currently viewing / with **document access** (prioritizing same party scope as the thread)
  3. Org directory users **without document access** (separated under a labeled group header: `No document access`)
  4. External vendor contacts previously linked to this vendor account *(only shown under a clearly labeled `External` group, and visually muted/warned when thread scope is `Internal only`!)*
- **Disambiguation:** Every option row displays: **Full name** + **role/email** (breaks duplicate-name ties) + **party badge** (`Internal` vs `External · Vendor`) + **access badge** (`No access` if applicable; omit badge for normal internal collaborators to reduce clutter).
- **Group mentions (optional / scoped):** If org groups like `@legal` are supported, show member count + access breakdown (`Legal · 6 members, 2 without access`). Resolving partial-access groups uses the same rule as §4.4 per missing member. If groups are out of scope for v1, explicitly exclude group rows from the picker so users cannot create dead mentions.

### 4.2 Tokenization, Editing & Paste Behavior

- Accepted mention inserts a **structured atomic chip** referencing `{ userId, displayNameAtInsert, accessStateSnapshot }` — never a raw `@First Last` string. If a user later renames their profile, historical mentions render cleanly or update via `userId`.
- Visually distinct inline pill (`@Jordan Lee`) with an optional subtle amber dot/underline if the mentioned user currently lacks access.
- **Keyboard editing:** Backspace immediately after a mention chip deletes the entire chip in one press (or selects chip first on first Backspace, deletes on second — **pick one:** single atomic delete on Backspace with `Ctrl/Cmd+Z` undo is fastest and predictable for assistive tech; announce `"Removed mention Jordan Lee"` politely). Arrow Left/Right steps cleanly over the chip as one unit.
- **Copy / paste:** Copies as plain text `@Jordan Lee` inside clipboard text (plus structured metadata if pasted inside Meridian Counsel). Pasting plain text containing `@email` does **not** silently convert to active mentions or trigger access grants — user must pick from autocomplete to trigger mention notifications/shares.

### 4.3 Combobox Keyboard & ARIA Contract

To stay valid under strict ARIA 1.2 validators while working reliably across NVDA, JAWS, and VoiceOver:
- Composer input uses `role="textbox"` + `aria-multiline="true"`, labeled `"Add a comment on Section 4.2"` (or `"Reply to Jordan Lee on Section 4.2"`).
- When `@` opens the suggestions popup, render a persistent `role="listbox"` (`aria-label="Mention suggestions"`) anchored to the caret, flip `aria-expanded="true"` + `aria-controls="<listbox-id>"`, and drive highlight via `aria-activedescendant="<active-option-id>"`. *(Note: avoid pairing `role="combobox"` with `aria-multiline="true"` if validating strictly against ARIA 1.2, since `aria-multiline` is a `textbox` attribute; announce `"4 suggestions available, use Up and Down arrows"` via the polite live region on open and result-count change.)*
- Each `role="option"` includes the full accessible name: `"Maya Chen, Legal Counsel, Internal, No document access"` — never hide access or External status in icons alone.

| Key (while listbox open) | Behavior |
| --- | --- |
| `ArrowDown` / `ArrowUp` | Moves active option (wraps or clamps; announce via `aria-activedescendant`). Caret stays in textbox. |
| `Home` / `End` | Jumps to first / last option when list is open *(Wait: don't break horizontal editing if user isn't browsing; bind only if an option is actively highlighted, or keep `Ctrl+Home`/`Ctrl+End` out).* Prefer standard `ArrowDown`/`ArrowUp` + `PageDown`/`PageUp` for longer lists. |
| `Enter` or `Tab` | Inserts active mention chip + trailing space, closes listbox, keeps focus in textbox. Does **not** submit the comment! |
| `Esc` | Closes listbox **only**, leaves literal `@query` text intact, keeps focus in textbox, and does **not** close the thread drawer or discard the draft. |
| `Cmd/Ctrl + Enter` | Submits comment (only when listbox is closed; if listbox is open, close listbox first or ignore so users never post accidentally). |

### 4.4 @Mentioning Someone Without Document Access

**Core invariants:**
- **Never** grant document access silently or automatically just because a user typed `@Name`.
- **Never** leak contract text, clause headings, or comment bodies in notifications to users without access.
- **No dangling permissions:** Access grants execute **atomically on confirmed Post** — adding a mention chip and removing it before posting grants nothing.

#### Pre-Post Inline Warning (Inside Composer)
As soon as a no-access mention chip is inserted, render a compact inline notice directly above the composer footer (linked via `aria-describedby` to the composer):
- **Single missing user:** `"Maya Chen doesn't have access to this contract."`
- **Multiple missing users:** `"2 mentioned people don't have access to this contract."`

#### Permission-Aware Resolution Matrix (On Clicking `Post`)

When the user submits a comment containing ≥ 1 no-access mention, evaluate the **author's sharing rights × thread scope × target user domain**:

| Author rights / Context | What happens on `Post` | Explicit choices presented |
| --- | --- | --- |
| **Can share** + Internal user + **Internal or Shared** thread | Opens concise, focus-trapped **Share & post dialog** (single click away from posting; keyboard focus starts on least-privilege default). | **1. Grant access & post** (default radio: **`Can comment`**, optional `Can view` — **never** auto-select `Can edit`!) — sends standard mention notification.<br>**2. Post without granting access** — mention renders muted with `"No access · Not notified"`.<br>**3. Cancel** — returns to draft, nothing sent/granted. |
| **Can share** + **External** user + **Shared** thread | Same dialog with **elevated external-sharing warning** (`"External contact — outside your organization"`). Admin DLP policies (e.g., approved vendor domain list, NDA attestation) checked inline. | Same 3 choices, except **`Can view`** is the safest default (or workspace policy default). If blocked by DLP/domain rule, falls through to Policy-blocked row below. |
| **External** user + **`Internal only` thread** | **Hard guardrail!** Never offer to grant access to an internal-only thread. | **1. Post without notifying [Name]** (inert reference, warns `"Internal-only comment — [Name] will not be notified or shown this thread."`).<br>**2. Cancel & switch thread to Shared** (returns to composer with explicit banner). |
| **Cannot share** (Commenter / Viewer / Vendor) | Dialog cannot grant permissions directly. | **1. Post & request access from Owner** (sends **Owner** an approval card: `"[Author] mentioned Maya Chen on [Contract Name]"` — does **not** email Maya with comment content until Owner approves!).<br>**2. Post without notifying [Name]**.<br>**3. Cancel**. |
| **Admin policy / DLP blocked** | Explains reason cleanly (e.g., `"External sharing to gmail.com is disabled by workspace policy"`). | **1. Post without notifying [Name]**.<br>**2. Cancel**. |

#### Post-Post Rendering & Edge Cases
- **Inert no-access mention rendering:** Shows chip with muted dashed underline + small lock/slash icon + tooltip/accessible label `"Maya Chen (no access — not notified)"`. Doc Owners see an inline quick-action button next to the notice inside the thread: **`Grant access`**.
- **Owner approves a pending access request later:** Once granted, Meridian sends Maya the delayed mention notification linking directly to the thread (if thread scope permits) and updates the chip from `Access requested` → active mention automatically.
- **User opens a link before access is granted:** Lands on a safe **Access Required** screen showing only document ID/generic title *(if workspace policy allows; otherwise `"This contract requires access"`)* and a **`Request access`** button — zero clause text, zero comment preview, zero distinction between `403` and `404` for unauthorized external users.
- **Access revoked later:** Historical mention stays in place for legal auditability with a muted tag `"Access removed"`. Future replies in the thread send zero notifications to the revoked user.
- **Undo / Delete right after granting access:** Toast shows `"Posted & shared with Maya Chen (Can comment). Manage access"`. **Do not** auto-revoke silently on comment delete or edit — show a prompt `"Remove Maya Chen's access to this contract?"` with default **`Keep access`** or explicit **`Revoke access`** (avoids accidentally locking out someone who just started reviewing or got shared separately).

---

## 5. Resolve / Reopen Workflow

### 5.1 State Machine & Transitions

Model `status` as a clean binary (`open` | `resolved`) plus immutable audit fields (`reopenCount`, `resolutionReason`, `resolutionNote`, `resolvedBy`, `resolvedAt`, `events[]`). When `status === 'open'` and `reopenCount > 0`, display a subtle secondary tag (`Reopened`) without fragmenting filter counts.

```text
  [Create] ──► Open ──(Resolve)──► Resolved
                ▲                     │
                └──────(Reopen)───────┘
                         │
            [Reply & reopen] (default on resolved thread)
```

- **Contract execution / finalized lock:** Once a contract moves to `Executed / Locked`, all threads become read-only (`Archived`). Resolve and Reopen buttons are disabled with an explanation (`"Contract executed — comments locked"`).
- **Orphaned threads:** Can still be resolved (`anchorState: orphaned` remains preserved alongside `status: resolved`) so reviewers can close out comments on intentionally deleted clauses with an auditable reason.

### 5.2 Permission Nuances (Internal vs. Vendor)

- **Default rule:** Owners and Internal Editors can resolve any thread. Internal Reviewers can resolve threads they authored or are assigned to.
- **Vendor safeguard:** On `Shared` threads authored by internal counsel, decide per workspace policy (default recommendation: vendors see **`Mark ready for review` / `Propose resolution`** rather than unilaterally closing an internal counsel blocker — OR if workspace allows direct resolve, notify the thread author and show `"Resolved by [Vendor Name]"` distinctly in the `Open` audit banner until reviewed).
- **Reopen rule:** Any participant with write access on that thread's visibility scope can reopen a `Resolved` thread (low-friction guardrail against premature closure).

### 5.3 Resolving: One-Click Speed, Optional Context

- **Primary control:** Single-click **`Resolve`** button in the thread header/footer (always visible on hover/focus on desktop, always visible on touch/mobile and when expanded).
- **Never force a modal on normal Resolve.** One click immediately resolves the thread, logs the event, clears the active highlight, and shows a **non-blocking confirmation toast** (`6–8s`, stays visible while hovered/focused per WCAG 2.2.1):
  > `"Thread on §4.2 resolved. Add note · Undo"`
- Clicking **`Add note`** opens a compact inline input to attach an optional **reason** (`Accepted`, `Contract edited`, `Out of scope`, `Duplicate`, `Other`) and a 1-line note without reopening the thread.
- **Why optional?** Legal teams resolve dozens of minor drafting threads per pass; mandatory modals slow review and push users to leave threads open.
- **Undo:** Immediately reverses the transition, restores highlight & rail position, keeps the original creation/reply timestamps, and logs `Resolution undone by [Name]` (or rolls back cleanly within the undo grace window per workspace audit setting).

### 5.4 Visual & Filter Behavior After Resolve

- **When `Resolved` filter is off (default):**
  - Inline highlight clears immediately so a 60-page contract stays scannable.
  - Card exits the `Open` rail immediately *(with brief fade/collapse under normal motion; instant under `prefers-reduced-motion`)*.
  - Header count decrements: `Open (11)` · `Resolved (6)`.
- **When `Resolved` filter is on (or viewing `All`):**
  - Card displays muted styling (`Resolved by Jordan Lee · 2h ago · "Updated cap to 24 mo"`), clearly distinct from open threads via **icon + text label + muted chrome** (not faded low-contrast gray below `4.5:1`).
  - Inline highlight appears as a thin subtle dotted underline only when hovered/focused or when `Show resolved highlights` is explicitly toggled on.

### 5.5 Reopening & Replying to a Resolved Thread

- **Explicit Reopen:** Clicking **`Reopen`** flips `status` back to `open`, increments `reopenCount`, restores the inline highlight and rail placement, appends a timeline event (`"Reopened by [Name] · [timestamp]"`), and moves focus to the thread header or reply composer *(user clicked directly to act — focus to reply input if Shift/direct-reply, otherwise stay on `Resolve` button / thread heading with `"Thread reopened"` live announcement so keyboard users know state changed)*.
- **Replying to a resolved thread (anti-surprise rule):** Never silently reopen or silently bury a reply! When a user types into the composer of a `Resolved` thread, label the primary submit button explicitly:
  - Primary: **`Reply & reopen`**
  - Secondary muted button: **`Reply only`** (keeps thread resolved, e.g., `"Thanks, noted."`)
  - Helper text above composer: `"Replying will reopen this thread unless you choose Reply only."`

### 5.6 Bulk Actions & Pre-Sign-Off Gate

- **Bulk resolve (from selection mode or clause menu):** Shows confirmation summarizing exact count & scope (`"Resolve 4 open comments on §4? 1 orphaned comment excluded — review individually."`), skips items the user lacks permission to resolve with a clear count report, and logs individual audit records per thread.
- **Pre-approval / signature gate:** Clicking `Approve` or `Send for signature` checks for remaining `Open` or `Orphaned` threads:
  - Shows a single summary sheet listing counts by scope: `3 open internal comments · 1 open vendor comment · 2 orphaned comments`, with direct jump links.
  - Depending on workspace policy, either **warns with explicit confirmation** (`"Proceed anyway — I acknowledge open comments"`) or **hard-blocks** until all `Shared` / blocker threads are resolved.

---

## 6. Keyboard, Focus & Screen-Reader Specification

### 6.1 Landmarks, DOM Order & Reading Order

**Crucial architecture rule:** Do **not** inject comment thread cards inside `<p>` tags or mid-clause in the DOM — doing so forces screen-reader users reading the contract linearly to wade through dozens of replies inside a single indemnity sentence.

```html
<header> … document title, visibility/summary counts, toolbar … </header>
<nav aria-label="Contract outline"> … section headings + comment counts … </nav>
<main aria-label="Contract document">
  <article>
    <h2 id="cls-4">4. Liability</h2>
    <section aria-labelledby="cls-4-2">
      <h3 id="cls-4-2">4.2 Limitation of Liability</h3>
      <p>
        Except for Excluded Claims,
        <span class="comment-span" data-thread-ids="thr_1">
          aggregate liability shall not exceed fees paid in the prior twelve (12) months
        </span>
        immediately preceding the event.
        <!-- Clean boundary trigger placed at end of sentence/clause, NOT mid-phrase -->
        <button type="button" class="anchor-trigger"
                aria-label="1 open comment on Section 4.2, Limitation of Liability"
                aria-details="thr_1">1</button>
      </p>
    </section>
  </article>
</main>
<aside aria-label="Review comments">
  <!-- Filter bar, Orphaned alert banner, thread cards positioned via CSS transform/layout -->
  <section id="thr_1" aria-labelledby="thr_1-heading" tabindex="-1">
    <h3 id="thr_1-heading">Open internal comment on Section 4.2, 2 replies</h3>
    …
  </section>
</aside>
<!-- Persistent empty live regions mounted ONCE on initial load -->
<div id="sr-polite" role="status" aria-live="polite" aria-atomic="true" class="sr-only"></div>
<div id="sr-assertive" role="alert" aria-live="assertive" aria-atomic="true" class="sr-only"></div>
```

- **Why this works:** Visual desktop layout aligns `#thr_1` next to `§4.2` via CSS, while sequential reading/Tab order lets assistive-tech users read the *entire contract cleanly* in `<main>`, skip straight to the `Review comments` landmark via landmark navigation, or jump bidirectionally on demand.
- **No `role="dialog"` on desktop rail:** The desktop rail is a persistent `complementary` landmark (not modal, no focus trap). Only the mobile bottom sheet (`< 768px`) becomes a modal `role="dialog" aria-modal="true"`.

### 6.2 Discovering Comments Without Color-Only Cues or Noise

- **Color independence (WCAG 1.4.1):** Never rely solely on yellow highlight background. Pair every commented span/clause with a visible **count badge button** (and underline/left-bar pattern differentiating `Open` solid vs. `Drifted` dashed vs. `Resolved` hidden/dotted).
- **Verbosity control:** Place the programmatic `<button>` anchor trigger at the **end of the clause/paragraph** (or immediately after a sentence boundary when multiple distinct spans exist in a very long clause) — never emit verbose inline announcements on every highlighted word. Button accessible name carries all essential metadata concisely:
  - Single open: `"1 open comment on Section 4.2, internal"`
  - Multiple / mixed: `"3 comments on Section 4.2: 2 open, 1 text changed"`
  - Orphaned summary at document start (in header/outline): `"Contract has 12 open comments and 2 orphaned comments on deleted clauses."`
- **`aria-details` as progressive enhancement only:** Set `aria-details="thr_1"` on the span/trigger where supported, **but** do not depend on it — screen-reader support for `aria-details` remains inconsistent across VoiceOver, NVDA, and JAWS. The `<button>` trigger + jump links provide the guaranteed baseline.
- **Contract outline integration:** Each outline item appends a concise comment count (`"4.2 Limitation of Liability (2 open)"`) so screen-reader and keyboard users can scan *which* clauses have active discussions before reading the whole document.
- **Target size (WCAG 2.5.8):** Ensure every anchor trigger button and pin icon has a minimum `24×24px` interactive hit area (`32–44px` on touch), even if the visual badge is smaller.

### 6.3 Keyboard Shortcut Map & Conflict Rules

- **No bare single-letter global shortcuts** (`j`, `k`, `c`, `r`): they collide with screen-reader browse-mode quick-navigation keys (NVDA/JAWS virtual cursor) and violate WCAG 2.1.4 if unguarded.
- All shortcuts are **modifier-scoped**, **disabled inside editable inputs** (except `Esc` and `Cmd/Ctrl+Enter`), **remappable / toggleable** in Settings, and paired with **visible on-screen buttons**. *(Note: because `Option+Shift+<key>` can emit special glyphs on macOS inside inputs, keep shortcuts inactive during text entry and expose a `Keyboard shortcuts` modal via `?` only when focused on a button/landmark or via toolbar Help icon.)*

| Action | Shortcut | Notes |
| --- | --- | --- |
| Cycle major panes (`Outline` → `Contract` → `Comments rail` → `Toolbar`) | `F6` / `Shift+F6` | Standard document-app landmark cycling. |
| Jump from focused clause / anchor marker to its thread | `Enter` / `Space` on marker, or `Alt+Shift+C` | Stores `lastClauseAnchorRef`. Moves focus to **thread heading** (not composer!). |
| Jump from thread back to its clause anchor | `Alt+Shift+G` or `Esc` *(when no popup/unsaved edit)* | Restores focus to exact `lastClauseAnchorRef`. |
| Next / Previous thread (in current filter & doc order) | `Alt+Shift+]` / `Alt+Shift+[` | Wraps or stops cleanly with boundary announcement (`"Last open comment"`). |
| New comment on selected text / current clause | `Ctrl+Alt+M` *(Win)* / `Cmd+Option+M` *(Mac)* | Opens composer in rail with scope badge announced. |
| Submit comment / reply | `Cmd/Ctrl+Enter` | Only when `@mention` listbox is closed. |
| Resolve / Reopen focused thread | `Alt+Shift+R` | Works only when focus is on the thread card (not inside textarea). |
| Review queued remote comment updates | `Alt+Shift+U` | Jumps to first unread/batched update without stealing focus beforehand. |

**`Escape` Layering Stack (strictly innermost first, one layer per press):**
1. Close `@mention` listbox *(keep typed text & draft)*.
2. Cancel inline `Add note` / `Re-anchor` selection mode / confirmation popover.
3. Close modal sheet/drawer *(tablet/mobile only — if draft unsaved, auto-save draft silently first, never wipe text)*.
4. Return focus from thread card in desktop rail → originating clause anchor button. *(If inside composer with unsaved text: first `Esc` exits composer back to the thread heading while keeping the draft auto-saved; second `Esc` returns to clause anchor.)*

### 6.4 Focus Management Matrix

| User action / Event | Focus destination | Rationale |
| --- | --- | --- |
| Click / activate clause anchor marker | Thread container **heading** (`tabindex="-1"`, e.g. `"Open internal comment on §4.2, 2 replies"`). | Lets AT users hear status, scope, clause ref, and excerpt before choosing to reply. Never dump straight into textarea. |
| Open thread with **multiple** comments on one span | Thread picker popover (first item focused) → chosen thread heading. | Avoids silently jumping to an arbitrary thread. |
| Click `Jump to §4.2` / press `Esc` from thread | The exact anchor trigger button (or clause heading if anchor deleted). | Preserves exact reading position. Sets `scroll-margin-top`/`bottom` so focus isn't obscured by sticky headers (WCAG 2.4.11). |
| Click **`Resolve`** (filter hides resolved) | **Next open thread's heading** in rail (if none below, previous open thread; if rail now empty, move to the `Empty state` / filter tab `"Open (0)"`). **Never** lose focus to `<body>`. | Supports fast keyboard triage while maintaining continuous context. |
| Click **`Resolve`** (filter shows resolved) | Stay on the thread's **`Reopen`** button (label switches in place). | Avoids jarring jump when item remains visible. |
| Click **`Reopen`** | Stay on thread heading or **`Resolve`** button; announce `"Thread reopened"`. | Confirms state flip without unwanted cursor jump. |
| Submit new comment / reply | Thread heading (or new reply item) with polite status `"Reply posted"` — composer clears cleanly. | Confirms success and lets user continue reading or `Esc` back to clause. |
| Delete a reply | Focus moves to **next reply**, else **previous reply**, else **thread heading**. | Zero focus loss. |
| Change rail filter (`Open` → `Orphaned`) | Stay on activated tab button; announce result count (`"Showing 2 orphaned comments"`). | Prevents accidental scroll/focus yank. |
| Open / close Tablet/Mobile drawer | Open → thread heading (or close button if opened from toolbar); Close → originating trigger button. | Clean modal/sheet lifecycle. |
| **Remote** user resolves/deletes the thread *currently focused* by this user | **Do NOT yank focus!** Keep card mounted in place with a banner (`"Jordan Lee resolved this thread"` / `"This reply was deleted"`). Only remove from view once user navigates away or clicks `Dismiss`. | Prevents catastrophic focus theft while reading or typing. |
| Remote user edits a clause *currently highlighted* by an open thread | Do **not** steal focus; silently update card badge (`Text edited`). | Preserves uninterrupted reading/typing. |

### 6.5 Live-Region & Notification Throttling Policy

High-frequency collaboration destroys screen-reader usability if every remote event fires `aria-live`. Enforce a strict **3-tier alert budget**:

| Tier | ARIA Channel | Events | Throttling / Coalescing Rule | Example announcement |
| --- | --- | --- | --- | --- |
| **Tier 0: Silent** | **None** | Remote typing indicators *(NEVER announce!)*, remote cursors/presence, scroll sync, passive counter ticks, draft auto-saves, minor background re-anchors. | Never announced. Surface visually via subtle badge / count only. | *(none)* |
| **Tier 1: Polite** | `#sr-polite` (`role="status"`, `aria-live="polite"`, `aria-atomic="true"`) | **Own actions** (posted, resolved, reopened, re-anchored, copied link); **@mention aimed directly at current user**; **Active-thread reply** *(only while focus is inside that specific thread)*; **Batched remote digest** for new comments/resolutions elsewhere in the contract. | Debounce/batch remote activity in a **12-second window** (max 1 digest per 12s; drop superseded queued messages — never stack!). Announce sender + location only, **never** read the full comment body automatically. | Own: `"Thread on §4.2 resolved. Undo available."`<br>Mention: `"Alex mentioned you in Section 4.2."`<br>Digest: `"3 new comments in other sections. Press Alt+Shift+U to review."` |
| **Tier 2: Assertive** | `#sr-assertive` (`role="alert"`, `aria-live="assertive"`, `aria-atomic="true"`) | Hard failures risking lost work (post/save failed offline), session expiration, revoked document access while open, hard confidentiality block on send. | Emit **once** per distinct failure state; suppress repeats while error banner stays visible. | `"Comment could not be posted. Your draft is saved locally. Check your connection and retry."` |

- **Quiet Reading Mode:** Include a single persistent toggle button in the rail header: **`Mute live alerts`** (`aria-pressed="true|false"`, persisted per user/session). When on, all **remote** Tier 1 digests are suppressed (own action confirmations and Tier 2 errors still announce).
- **Repeated message fix:** Because some screen readers skip identical consecutive strings, append/toggle a trailing zero-width variation or clear text `50ms` before writing when repeating the same status (e.g., resolving two threads in a row).
- **Toast lifetime & accessibility:** Action toasts containing **`Undo`** remain visible until dismissed or `≥ 8s` (pause timer on hover/focus per WCAG 2.2.1); announce `"Undo available"` rather than forcing focus into the toast — expose `Cmd/Ctrl+Z` (outside text inputs) and a toolbar `Undo last resolve` fallback when possible.

### 6.6 WCAG 2.1 / 2.2 Compliance Targets

| Criterion | How this spec satisfies it |
| --- | --- |
| **1.4.1 Use of Color** | Badges, icons, solid/dashed/dotted underlines, and text labels distinguish Open / Drifted / Orphaned / Resolved / Internal / Shared. |
| **1.4.3 Contrast (≥ 4.5:1)** | Highlight overlays preserve ≥ 4.5:1 text contrast; muted resolved labels stay ≥ 4.5:1 (no washed-out gray text). |
| **2.1.1 Keyboard & 2.1.4 Character Key Shortcuts** | Full mouse-free operation; modifier-scoped shortcuts only, remappable/disableable, inactive in inputs. |
| **2.2.1 Timing Adjustable** | Toasts with `Undo` pause on focus/hover and never carry sole access to Undo/recovery. |
| **2.4.3 Focus Order & 2.4.7 / 2.4.11 Focus Visible / Not Obscured** | Logical landmark DOM order; `2px` high-contrast focus rings; `scroll-margin-top`/`bottom` clearing sticky headers and bottom sheets. |
| **2.5.8 Target Size (Minimum)** | All inline marker buttons, icons, and close controls hit ≥ `24×24px` (`≥ 32px` touch). |
| **4.1.2 Name, Role, Value** | Explicit `aria-label` on counts/buttons, valid `role="textbox"` + `role="listbox"` + `aria-activedescendant` pattern, `aria-pressed` on toggles. |
| **4.1.3 Status Messages** | Dedicated persistent `status` and `alert` live regions with throttled remote digests. |

---

## 7. State, Drafts & Edge-Case Defaults

| Scenario | Default behavior |
| --- | --- |
| **Draft auto-save** | Persist unsaved comment/reply drafts per `(docId, threadId)` in local storage + server draft sync. Closing drawer or jumping clauses never discards typed text; card shows subtle `"Draft"` badge. |
| **Offline / flaky network** | Optimistic reply shows `"Sending…"` → if failed, retains text with `"Failed to send · Retry"` and fires one Tier 2 assertive alert. Disable `Grant access` until online so permissions never desync. |
| **High volume (100+ threads)** | Virtualize off-screen rail cards while keeping a lightweight clause-index map + keyboard `Alt+Shift+]`/`[` stepping functional across all threads (never trap keyboard nav to only DOM-rendered cards!). |
| **Export / Legal audit** | Export to PDF / DOCX offers toggle: `Include Open`, `Include Resolved`, `Include Orphaned`, `Exclude Internal-only` *(default checked when exporting for vendor!)*. |
| **Deleted user / offboarded employee** | Preserve historical author attribution and mentions as `[Name] (Deactivated)` for contract audit integrity; remove from `@mention` autocomplete. |

---

## 8. Open Product Decisions (Confirm Before Build)

1. **Vendor resolve rights:** Should external vendors be allowed to **directly resolve** `Shared` threads authored by internal counsel, or only click **`Propose resolution`** (keeping threads in an `"Awaiting confirmation"` state until internal counsel approves)? *(Spec defaults to `Propose resolution` for strict legal control.)*
2. **External sharing policy on @mention:** For `Shared` threads, can Internal Editors grant `Can view` / `Can comment` directly from the `@mention` dialog, or must **all** external-domain additions route through a Legal Admin approval?
3. **Orphaned comments on sign-off:** Should unresolved `Orphaned` threads **hard-block** `Send for signature`, or permit override with an audited acknowledgement checkbox?
4. **Group mentions (`@legal`, `@procurement`):** In scope for v1 (requiring partial-access resolution per missing member), or deferred until v2?
