Below is the complete redesign specification for the **Bluebell Municipal 311** 42-class resident-request triage workspace (280 tickets/shift). Where Bluebell's production class labels or shift length differ, the taxonomy names and 8-hour shift budget serve as concrete reference placeholders while keeping all structural invariants exact.

### Problem-to-Solution Summary

| Legacy Problem | Redesign Fix |
|---|---|
| Single ungrouped alphabetical checklist of 42 classes | 7 domain groups (5–8 classes each), fixed canonical order, group jump bar, synonym-aware instant search |
| Definitions trapped inside disappearing hover tooltips | Persistent, keyboard-driven **Inline Definition Drawer** with pinned side-by-side comparison and linked exclusions |
| Blank / garbled / unsupported-language tickets dumped in `General Inquiry` | Separate **Non-Class Exit** workflow excluded from the 42-class ML schema, with language picker and soft advisory nudge on `General Inquiry` |
| Immediate destructive Submit, no drafts, no Undo | Debounced server auto-save, optimistic concurrency, in-flight submit lock, 15s instant Undo, append-only revision history |
| Faint gray `QA Probe` pill in card header | Full UI, DOM, ticket-ID, API payload, timing, and behavior blindness across live and calibration items |
| Tiny percentage bar, no break pacing across 280 tickets | Segmented 8×35-ticket pacing bar, count-or-time break triggers, block-boundary interstitials, no per-ticket countdown or leaderboards |

---

## 1. Complete Screen Structure

Target workstation: **1440×900** (graceful compact mode at **1280×720**). Everything operates inside a fixed-viewport app shell (`100vh`) so the footer disposition bar and pacing bar never scroll out of view.

```text
┌────────────────────────────────────────────────────────────────────────────────────────────────┐
│ BLUEBELL 311 · TRIAGE   [██][██][▌ ][  ][  ][  ][  ][  ]  84/280 · Block 3 · 21 to break       │  48px Top Bar
│                                  ^B1 ^B2    ^L     ^B3    [Drafts: 1] [Recent R] [Break B] [?] │
├──────────────────────────────┬─────────────────────────────────┬───────────────────────────────┤
│ TICKET PANE (~36%, min 380)  │ TAXONOMY & SEARCH (~36%, min 360│ DEFINITION DRAWER (~28%, 300+)│
│                              │                                 │                               │
│ Ref: 311-26-049182  • Web    │ [ Search class, code, term… / ] │ SAN-06               [Pin P]  │
│ Submitted: Mon 09:14 AM      │ 6 matches · 2 groups     [Clear]│ Illegal Dumping / Litter      │
│ Ward 4 • 1 photo attached    │                                 │ ───────────────────────────── │
│ ──────────────────────────── │ [STR 8][SAN 7][WTR 6][PRK 5]    │ Scope                         │
│                              │ [PKS 5][COD 6][CIV 5]           │ Unpermitted trash, mattresses,│
│ "Someone left 4 black bags   │                                 │ or debris dumped on public    │
│  and a broken recliner in    │ ▾ Sanitation & Waste (7)        │ right-of-way or alleys.       │
│  the alley behind 412 Elm    │   ○ SAN-01 Missed Trash Pickup  │                               │
│  since Saturday morning."    │   ○ SAN-02 Missed Recycling     │ Include when                  │
│                              │   ○ SAN-03 Missed Yard Waste    │ • Unbagged/dumped piles       │
│ [Photo: alley_01.jpg]        │   ○ SAN-04 Bulky Item Pickup    │ • No active pickup order      │
│                              │   ○ SAN-05 Damaged/Missing Cart │                               │
│ ▸ Optional routing note      │  ▸● SAN-06 Illegal Dumping  [≡] │ Exclude / Route instead       │
│                              │   ○ SAN-07 Overflowing Can      │ → STR-07 Roadway Debris       │
│ [Flag ambiguity (F)]         │ ▾ Streets & Traffic (8) ...     │ → SAN-04 Scheduled Bulky      │
│                              │   ...                           │ Examples / Counter-example    │
│                              │ ▸ Animals, Transit & Civic (5)  │ v2026.4 · Flag unclear def    │
├──────────────────────────────┴─────────────────────────────────┴───────────────────────────────┤
│ [⚠ Cannot Classify · Exit (X)]  │  ● Draft saved just now    │  [Clear]  [Submit Class ⌘/Ctrl↵]│  58px Footer
│  Excluded from 42-class model   │  (or Undo toast: [Undo U]) │                                 │
└────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### Spatial & Accessibility Rules
- **Removed legacy elements:** No `QA Probe` pill, no hover-only tooltips, no model-confidence/pre-selection chips (prevents anchoring bias), no tiny percentage bar, no per-ticket countdown timer, no tickets/hour leaderboard.
- **Labeling cardinality assumption:** **1 required Primary Class** (single-select radio semantics—replacing the ambiguous legacy checklist) for canonical 311 routing and training. If Bluebell also tracks multi-intent tickets, enable an optional **bounded Secondary Tag** slot (`max 2`, via `Shift+Space`), stored separately from `primary_class` and disallowed whenever a Non-Class Exit is active.
- **Typography & reading comfort:** Ticket body at `15–16px`, `1.55` line-height, `≤68ch` measure, plain sanitized text rendering (HTML stripped, newlines preserved, explicit placeholders for missing attachments or corrupted bytes).
- **1280×720 compact adaptation:** Ticket (`52%`) and Taxonomy (`48%`) stay side by side; the Definition Drawer switches to a **docked slide-over / bottom drawer** (still persistent on `D`, never hover-only) with a non-blocking backdrop so the selected row stays visible.
- **WCAG 2.2 AA compliance:** 2px high-contrast keyboard focus ring on every interactive zone, `role="radiogroup"` on the taxonomy list, `aria-live="polite"` for draft save/undo/pacing updates, color never used as the sole indicator (exit state uses amber + warning icon + distinct label text), `prefers-reduced-motion` disables drawer/toast slide animations.

---

## 2. Grouped Taxonomy & Search Behavior

### Reference 42-Class Taxonomy (7 Groups, 5–8 Classes Each)

Grouping into 7 municipal service domains keeps working-memory load small and makes keyboard jumps predictable (`g` `1`–`7`). Exact sum: `8 + 7 + 6 + 5 + 5 + 6 + 5 = 42`.

| # | Group (Code) | Count | Classes |
|---|---|---|---|
| 1 | **Streets, Sidewalks & Traffic** (`STR`) | 8 | `STR-01` Pothole / Roadway Surface · `STR-02` Sidewalk Crack / Trip Hazard · `STR-03` Curb / ADA Ramp Damage · `STR-04` Streetlight Outage · `STR-05` Traffic Signal Malfunction · `STR-06` Street Sign Missing / Damaged · `STR-07` Roadway Debris / Obstruction · `STR-08` Snow / Ice Clearance |
| 2 | **Sanitation, Waste & Recycling** (`SAN`) | 7 | `SAN-01` Missed Trash Pickup · `SAN-02` Missed Recycling Pickup · `SAN-03` Missed Yard Waste / Compost · `SAN-04` Bulky Item Pickup Request · `SAN-05` Damaged / Missing Cart or Bin · `SAN-06` Illegal Dumping / Litter · `SAN-07` Overflowing Public Trash Can |
| 3 | **Water, Sewer & Drainage** (`WTR`) | 6 | `WTR-01` Water Main Break / Street Leak · `WTR-02` Low Pressure / Water Quality · `WTR-03` Water Meter / Shutoff · `WTR-04` Sewer Backup / Odor · `WTR-05` Clogged Storm Drain / Catch Basin · `WTR-06` Standing Water / Localized Flooding |
| 4 | **Parking & Vehicles** (`PRK`) | 5 | `PRK-01` Illegal Parking / Blocking Driveway · `PRK-02` Abandoned / Inoperable Vehicle · `PRK-03` Residential Parking Permit · `PRK-04` Broken Parking Meter / Pay Station · `PRK-05` Loading Zone / Accessible Space |
| 5 | **Parks, Trees & Grounds** (`PKS`) | 5 | `PKS-01` Downed Tree / Hanging Limb · `PKS-02` Tree Pruning / Sightline Obstruction · `PKS-03` Park Equipment / Playground Damage · `PKS-04` Overgrown Grass / Public Weeds · `PKS-05` Trail / Sports Field Maintenance |
| 6 | **Buildings, Code & Nuisance** (`COD`) | 6 | `COD-01` Graffiti Removal · `COD-02` Unsafe / Vacant Building · `COD-03` Property Maintenance / Private Weeds · `COD-04` Noise Complaint · `COD-05` Illegal Construction / Permit Violation · `COD-06` Pest / Rodent Infestation (Public/Shared) |
| 7 | **Animals, Transit & Civic Services** (`CIV`) | 5 | `CIV-01` Stray / Loose Animal or Wildlife · `CIV-02` Bus Stop / Transit Shelter Issue · `CIV-03` Municipal Billing / Fee Inquiry · `CIV-04` Records Request / Permit Status · `CIV-05` **General Inquiry** *(valid, legible municipal inquiry not matching classes 1–41)* |

**Canonical ordering rules:**
- Group order and intra-group class order are **fixed** across shifts to build spatial muscle memory.
- **Never reorder** classes by reviewer recency, global frequency, or model score (reduces popularity/anchoring bias).
- **`CIV-05 General Inquiry`** always sits last in Group 7 with muted helper copy: *"Valid civic question · no specific class"*. It never appears in the Non-Class Exit panel.

### Search & Filter Behavior
- **Focus & instant filtering:** `/` focuses search; results filter client-side in `<50 ms` with zero network round-trips (eliminating latency hints and keeping search snappy).
- **Indexed fields:** Class code (`SAN-06`), official name, group name, curated resident synonyms/colloquialisms (e.g., `"mattress"` / `"couch"` → `SAN-04`, `SAN-06`; `"smell"` / `"raw sewage"` → `WTR-04`; `"lamp post"` / `"dark block"` → `STR-04`; `"dead raccoon"` → `CIV-01`; `"beeping crosswalk"` → `STR-05`).
- **Ranking & display:** Match priority is (1) exact code prefix → (2) class name prefix → (3) keyword/synonym match → (4) fuzzy match (edit distance ≤ 2 for terms ≥ 5 chars). Preserve group headers around matching rows so context isn't lost, highlight matched substrings, and display a quiet count (`6 matches · 2 groups`).
- **Zero-match state:** Show *"No matching class for `<query>`. Try a resident term (e.g., 'alley', 'drain'), clear search (`Esc`), or use **Cannot Classify · Exit (`X`)** if the ticket is blank, garbled, or in an unsupported language."* Never suggest defaulting to `General Inquiry`.
- **Keyboard combobox flow:** While typing in search, `↓` / `↑` shifts `aria-activedescendant` across matching rows and live-updates the Definition Drawer; `Enter` selects the highlighted row (never submits!) and returns focus to the list; `Esc` clears a non-empty query first, then leaves search.
- **Group jump strip:** Pills show group code + class count (`STR 8`, etc.), track the active group on scroll, and collapse/expand individual groups (all expanded by default on 1440×900; collapse state persisted as a UI preference, auto-expanded temporarily during active search).

---

## 3. Inline Definition Drawer

Replaces disappearing hover tooltips with a **persistent, selectable, keyboard-accessible reference panel** anchored to the active cursor/focus row (not mouse hover).

### Update & Pin Mechanics
- Moving the highlight cursor (`↑`/`↓`, `j`/`k`, clicking a row, or arrowing through search results) immediately renders that class in **Slot A** of the drawer.
- **Hover preview (optional & non-destructive):** Never required; if enabled for mouse users, it stays open only while cursor rests and snaps back to the *selected/active* row instead of vanishing into empty air. Default recommendation: **focus/click-driven only** so definitions don't flicker while moving toward Submit.
- **Pin & Compare mode (`P`):** Locks the current class in **Slot A** while the reviewer browses a second confusable sibling in **Slot B**—stacked vertically on 300–420px drawers (compact diff highlighting on *Include/Exclude*) or side-by-side when dragged wider. Essential for recurring municipal pairs:
  - `SAN-06` Illegal Dumping vs `STR-07` Roadway Debris / Obstruction
  - `PKS-04` Overgrown Grass (Public) vs `COD-03` Property Maintenance (Private)
  - `WTR-05` Clogged Storm Drain vs `WTR-06` Standing Water / Flooding
- **Cross-ticket persistence:** Drawer open/closed state and width persist across tickets; pinned comparison auto-clears on ticket advance (or stays optional via lock icon) so stale context doesn't mislead on the next ticket.

### Structured Definition Schema
Every class record in the drawer renders six consistent sections:
1. **Header:** Monospace code (`SAN-06`), official name, group breadcrumb, `Pin (P)` button, `Close (D)` button.
2. **Core Scope:** One clear sentence defining the municipal boundary.
3. **Include when:** 2–4 concise bullet criteria.
4. **Exclude / Route instead to:** Direct clickable class links (e.g., `→ COD-03 Property Maintenance (Private)`); clicking loads the linked class into Slot B (or Slot A if unpinned) without losing the current selection.
5. **Examples & Counter-example:** 2 short realistic Bluebell 311 snippets (tagged `✓ Match`) and 1 boundary trap (`✕ Not this class → STR-07`).
6. **Governance footer:** Taxonomy version (`v2026.4`), `Last updated` date, and `Flag unclear definition` link (opens a lightweight note modal feeding the taxonomy stewardship queue).

*No SLA promises or internal routing scripts that aren't needed for classification belong here—keep content scannable in ~5 seconds.*

---

## 4. Guarded Keyboard-Shortcut Grammar

Design invariants:
1. **Zero stray-key hazards:** No single-letter shortcut fires while focus is inside Search, Notes, Flag, or Exit inputs.
2. **Zero single-key commits:** Selecting a row never submits; bare `Enter` never submits from the list or search; bare digits `1–5` work **only** inside an open Exit popover.
3. **Text undo ≠ submission undo:** `Ctrl/Cmd+Z` is reserved strictly for native editing inside text inputs (eliminating the classic bug where fixing a typo un-submits the prior ticket). Submission Undo uses `U` (outside inputs) or the toast button.
4. **Key-repeat & double-fire guard:** Ignore `event.repeat === true` on Submit, Confirm Exit, Undo, and Skip; lock controls while in flight.
5. **OS/browser safety:** Avoid colliding with `Ctrl/Cmd+W/T/L/R/N/1–7` and macOS `Option+digit` special characters (`g` chords replace `Alt+1..7`).

### Complete Keymap

| Scope | Key / Chord | Action | Guard / Safety Rule |
|---|---|---|---|
| **Global** | `Ctrl/Cmd + Enter` | Commit current action (`Submit Class` or `Record Exit`) | Disabled when Search is focused, when invalid/incomplete, on key repeat, or while saving/submitting. Button label mirrors active mode. |
| **Global** | `F6` / `Shift+F6` | Cycle focus across major panes (Ticket → Taxonomy → Drawer → Footer) | Standard landmark cycling; `Tab` moves inside panes |
| **Global** | `Esc` | Pop top layer: Exit/Help modal → unpin Slot B → clear non-empty Search → return to list | **Never** discards a saved draft or navigates away from ticket |
| **Global** | `Shift + ?` | Toggle Keyboard Shortcut Reference overlay | Live key-caps reflect current mode |
| **Outside Inputs** | `/` (or `g` `s`) | Focus Taxonomy Search | Leaves active class selection untouched |
| **Outside Inputs** | `g` then `1`–`7` | Jump to Group 1–7 (`STR`..`CIV`) | 1.2s chord timeout with subtle footer chord indicator |
| **Outside Inputs** | `g` `t` / `g` `d` / `g` `e` | Jump focus to Ticket pane / Drawer / Exit strip | Pure focus move |
| **Outside Inputs** | `[` / `]` | Jump to previous / next group header | Wraps disabled at ends |
| **Outside Inputs** | `↑` / `↓` or `j` / `k` | Move row highlight cursor | Immediately updates Definition Drawer |
| **Outside Inputs** | `Space` / `Enter` | Select highlighted row as Primary Class (`DRAFT_DIRTY`) | **Does not submit**; clears/stashes any pending Exit |
| **Outside Inputs** | `Shift + Space` | Toggle Secondary Tag (only if multi-label enabled) | Max 2; cannot duplicate Primary Class |
| **Outside Inputs** | `d` | Toggle Inline Definition Drawer | Remembers preference across tickets |
| **Outside Inputs** | `p` | Pin / unpin Slot A for side-by-side comparison | Works only while Drawer is open |
| **Outside Inputs** | `f` | Open Flag Ambiguity popover | Identical behavior on live & calibration items |
| **Outside Inputs** | `x` | Open **Non-Class Exit** popover | **Does not exit immediately**; opens reason picker (`1–5` active inside popover) + requires explicit `Confirm` or `Ctrl/Cmd+Enter` |
| **Outside Inputs** | `u` | Undo last submission (within 15s window) | Ignored on key repeat; restores ticket to `DRAFT_SAVED` |
| **Outside Inputs** | `r` | Toggle Recent Submissions drawer (current shift/block) | Opens append-only reopen flow |
| **Outside Inputs** | `b` | Open Break / Pause dialog | Flushes draft before pausing |
| **Outside Inputs** | `m` | Toggle minimal progress mode in Top Bar | Keeps break alerts active |
| **Inside Inputs** | `Ctrl/Cmd + Z` | Native text undo inside Search / Notes | Never triggers ticket Undo |
| **Inside Search** | `↓` / `↑` / `Enter` | Move active result / pick result & blur back to list | `Ctrl/Cmd+Enter` explicitly disabled in Search |

---

## 5. Non-Class Exit Separation

### Visual & Interaction Separation
- **Dedicated zone:** The **`Cannot Classify · Exit (X)`** control lives in the left utility segment of the fixed bottom bar, separated by a vertical divider, muted amber-slate styling, warning icon, and explicit caption: *"Excluded from 42-class model"*. It is **never** rendered as a 43rd row inside the taxonomy list.
- **Mutual exclusivity with recoverable stash:** Selecting a Non-Class Exit **stashes** any in-progress Primary/Secondary class draft (banner reads *"Exit pending — draft class `SAN-06` stashed [Restore]"*) so mis-clicks are lossless. Selecting any of the 42 classes cancels a pending exit.
- **Button polarity shift:** When an exit reason is ready to commit, the right-hand primary button changes label, icon, and color from blue **`Submit Class (⌘/Ctrl↵)`** to dark-amber **`Record Exit: <Reason> (⌘/Ctrl↵)`**.

### Orthogonal Exit Taxonomy (5 Top-Level Reasons)

| Code | Exit Reason | Required Sub-Field / Routing | Downstream Destination |
|---|---|---|---|
| `EXIT_BLANK` | **Blank / No Actionable Content** | Optional tag: `Whitespace`, `Missing attachment`, `Auto-reply` | Closed w/ resident template or intake parser alert |
| `EXIT_GARBLED` | **Garbled / Corrupted / Unreadable** | Optional tag: `Encoding/mojibake`, `OCR/transcription fail`, `Bot/spam` | Intake engineering / spam quarantine |
| `EXIT_LANGUAGE` | **Non-Supported Language** | **Required** language dropdown (incl. `Script unidentified`) | Bilingual desk / approved translation queue |
| `EXIT_OUT_OF_SCOPE` | **Out of Scope / Non-Municipal** | Optional note (e.g., private dispute, state DOT, wrong city) | Standard referral reply |
| `EXIT_ESCALATE` | **Escalate / Split / Life-Safety** | **Required** sub-code: `Multi-request (needs split)`, `Active emergency (911 notice)`, `Sensitive/redacted`, `Supervisor review` | Immediate supervisor desk (urgent life-safety bypasses standard batch delay) |

### Guarding `CIV-05 General Inquiry` Against Pollution
- **`CIV-05` stays reserved** for *legible, supported-language, municipal-scope* inquiries that simply lack a dedicated class.
- **Non-blocking soft nudge:** If a reviewer selects `CIV-05 General Inquiry` (or commits it) on a ticket matching objective intake heuristics (e.g., `<10` alphanumeric characters, high non-printable/replacement-char ratio, or low supported-language confidence), show a calm inline advisory: *"This ticket appears blank, garbled, or in an unsupported language. Consider **Cannot Classify · Exit (`X`)** instead."* Reviewers may still override and submit `CIV-05` (with optional note).
  - **Calibration hygiene rule:** Heuristic checks run strictly on the visible ticket text in the identical code path for live and calibration tickets.

### ML & Storage Schema Separation
Store dispositions in a strictly typed structure so training pipelines never accidentally ingest exit rows:

```json
{
  "assignment_id": "asgn_7f3c...",
  "revision_id": "rev_91a4...",
  "disposition_type": "classified | exit_non_class",
  "primary_class_code": "SAN-06 | null",
  "secondary_class_codes": [],
  "exit_reason": "EXIT_LANGUAGE | null",
  "exit_subcode": "es | null",
  "routing_note": "optional plain text",
  "taxonomy_version": "2026.4",
  "supersedes_revision_id": "rev_... | null",
  "undo_of_revision_id": "rev_... | null"
}
```
- **Invariant constraint (DB check):** `disposition_type = 'classified'` requires non-null `primary_class_code` and null `exit_reason`/`exit_subcode`; `disposition_type = 'exit_non_class'` requires null `primary_class_code`, empty `secondary_class_codes`, and non-null `exit_reason`.
- **Training export rule:** Model training views filter strictly `WHERE disposition_type = 'classified' AND is_latest_effective = true`.

---

## 6. Draft, Submit & Undo States

```mermaid
stateDiagram-v2
    [*] --> VIEWING_CLEAN
    VIEWING_CLEAN --> DRAFT_DIRTY : Select class / tag / exit / note
    DRAFT_DIRTY --> DRAFT_SAVING : Debounce (600ms) or blur/pause
    DRAFT_SAVING --> DRAFT_SAVED : 200 OK (version++ )
    DRAFT_SAVING --> DRAFT_SAVE_ERROR : Network / 5xx / timeout
    DRAFT_SAVE_ERROR --> DRAFT_SAVING : Auto-retry (backoff) or manual Retry
    DRAFT_DIRTY --> SUBMITTING : Guarded Submit (valid selection)
    DRAFT_SAVED --> SUBMITTING : Guarded Submit (valid selection)
    DRAFT_SAVE_ERROR --> SUBMITTING : Flush + Submit
    SUBMITTING --> DRAFT_CONFLICT : 409 version mismatch
    SUBMITTING --> DRAFT_SAVE_ERROR : Network / 5xx (no commit)
    DRAFT_CONFLICT --> VIEWING_CLEAN : Reload latest / resolve
    SUBMITTING --> SUBMITTED_UNDOABLE : 201 Created (advance next ticket)
    SUBMITTED_UNDOABLE --> DRAFT_SAVED : Undo within 15s (creates undo revision)
    SUBMITTED_UNDOABLE --> SUBMITTED_LOCKED : 15s elapsed (dispatch/export eligible)
    SUBMITTED_LOCKED --> REVISION_OPEN : Reopen from Recent (current shift, pre-snapshot)
    REVISION_OPEN --> DRAFT_DIRTY : Modify decision
```

### State & Persistence Semantics
- **Auto-save drafts:** Any edit marks the ticket `DRAFT_DIRTY`, debounced **600 ms** to `PATCH /drafts/{assignment_id}` with optimistic `version`. Immediate flush fires on ticket switch, `Break (B)`, `visibilitychange`, and `beforeunload`.
- **Offline / error resilience:** On `DRAFT_SAVE_ERROR`, keep the in-memory state editable, show an amber status banner (*"Offline — draft held locally, retrying…"*), and back up **only non-PII selection state** (`assignment_id`, class/exit code, subcode) in short-TTL session storage cleared on logout (do **not** persist raw resident text or PII notes to `localStorage`/IndexedDB unless explicitly approved by municipal IT security policy).
- **Concurrency & idempotency:** Every `POST /submissions` sends an `Idempotency-Key` + expected `draft_version`. Double-clicks or slow networks cannot duplicate submissions; a `409 Conflict` opens a modal showing the remote change instead of silently overwriting.
- **Switching with an unsaved draft:** Moving away via `Drafts` or `Break` retains the ticket in the header `[Drafts: N]` chip—never silently discards or auto-submits.
- **Two-tier Undo (non-destructive, append-only):**
  1. **Instant Soft Undo (15 seconds):** On submit, downstream export/routing waits **15 seconds** (configurable hold buffer; urgent `EXIT_ESCALATE / active emergency` can optionally confirm immediately or shorten hold to 5s). A subtle toast shows `Submitted · [Undo U]` with a quiet 15s progress line. Clicking Undo restores the ticket cleanly as `DRAFT_SAVED` and records an `undo_of_revision_id` event—no hard deletes.
  2. **Post-window Shift Correction:** From `[Recent R]` (last 5 items in block, searchable for current shift), reviewers may **Reopen & Revise** any item not yet locked by batch export/training snapshot. Revisions write a new row pointing to `supersedes_revision_id`, preserving full auditability.
- **Calibration parity:** Undo window duration, toast copy, revision creation, and Recent-drawer visibility are **100% identical** for live and calibration tickets.

---

## 7. Blind Calibration-Item Hygiene

Removing the `QA Probe` pill alone is insufficient—experienced reviewers detect calibration tickets via IDs, DevTools payloads, timing, or repeated phrasing. Hygiene must hold across **UI, DOM, API, timing, sampling, and feedback**.

### Zero-Leakage Checklist
- **UI & DOM parity:** Zero pills, badges, special icons, tooltips, `aria-label` clues, or CSS/data attributes (`qa-probe`, `is-gold`, `data-eval="true"`). Identical component tree and styling on every card.
- **API & Network parity:**
  - Never transmit `is_gold`, `is_calibration`, `expected_label`, `gold_version`, or source table names in client JSON responses, GraphQL types, or error messages.
  - Serve every ticket through an opaque server-generated `assignment_id` UUID. Rewrite or allocate displayed `Ref` strings using the **exact same format and distribution** as live tickets (never `QA-001` or out-of-range dates).
  - Match JSON key set, nullability patterns, attachment URLs/domains, channel tags, and ward/district metadata shapes.
  - Execute the **exact same** draft, submit, undo, ambiguity-flag, and heuristic-nudge endpoints/counts—no extra beacon firing only on calibration items.
- **Timing parity:** Pre-stage calibration tickets inside the same queue serving table/cache as live items so read latency, submit latency, and attachment fetch speeds match (eliminate cross-DB timing oracles).
- **Security boundary:** Gold-key mappings live in a separate, RBAC-restricted evaluation store joined server-side **only** after shift/cohort lock—never logged in browser analytics, Sentry payloads, or front-end telemetry.

### Sampling, Rotation & Coverage Policy
- **Injection rate & placement:** Seed **~3.5–5% (`10–14` items)** *included within* the 280-ticket shift budget. Randomize positions with jitter per reviewer/shift—never fixed intervals (e.g., never "every 20th ticket" or "always first after break").
- **Full-space coverage:** Sample across **all 42 classes** (especially high-confusion pairs like `SAN-06`/`STR-07`, `PKS-04`/`COD-03`) **and** Non-Class Exits (`EXIT_BLANK`, `EXIT_GARBLED`, `EXIT_LANGUAGE`, `EXIT_OUT_OF_SCOPE`) so exits are equally monitored without appearing special.
- **Freshness & cool-down:** Draw from recently adjudicated real 311 tickets (keeping authentic typos/formatting and consistently shifted relative timestamps). Enforce a **60–90 day cool-down** before showing a reviewer the same calibration ticket again; rotate out stale items after every taxonomy version bump.
- **Delayed, aggregated feedback:** Never flash pass/fail feedback after submission or Undo. Share agreement rates, confusion-pair summaries, and anonymized teaching examples only during **post-shift / weekly QA calibration review** with a supervisor.
- **Dispute fairness:** `Flag ambiguity (F)` works identically on live and calibration items. QA leads audit frequently flagged gold keys and retire broken/ambiguous items rather than penalizing reviewers.

---

## 8. Shift Pacing

### Reference 8-Hour Shift Budget (480 Minutes, 280 Tickets)

Dividing 280 tickets into **8 balanced blocks of 35 tickets** aligns naturally with paid breaks and meal break:

| Block | Tickets | Est. Triage Time* | Boundary Break / Transition | Duration |
|---|---|---|---|---|
| Kickoff | — | — | Queue notes & taxonomy updates | 12 min |
| Block 1 | 1–35 | 48 min | Micro-pause (eye/stretch reset) | 2 min |
| Block 2 | 36–70 | 48 min | **Paid Break #1** | **15 min** |
| Block 3 | 71–105 | 48 min | Micro-pause (eye/stretch reset) | 2 min |
| Block 4 | 106–140 | 48 min | **Meal Break** *(Halfway)* | **30 min** |
| Block 5 | 141–175 | 48 min | Micro-pause (eye/stretch reset) | 2 min |
| Block 6 | 176–210 | 48 min | **Paid Break #2** | **15 min** |
| Block 7 | 211–245 | 48 min | Micro-pause (eye/stretch reset) | 2 min |
| Block 8 | 246–280 | 48 min | Wrap-up & pending drafts review | 16 min |
| **Total** | **280** | **384 min** *(~82s/ticket avg)* | Breaks + pauses + admin: **96 min** | **480 min** |

*\*Configurable ops baseline: `384 min ÷ 280 tickets ≈ 82.3 s/ticket` (~44 tickets/hour). For a 7.5-hour paid shift excluding lunch, scale block budget to `~45 min` (`~77 s/ticket`).*

### Segmented Pacing Bar & Break Triggers
- **Visual design:** Replaces the tiny percentage bar with **8 discrete 35-ticket segments** showing completed blocks, partial fill inside the current block, subtle break markers after Blocks 2, 4, and 6, and plain readable status: `84 / 280 · Block 3 of 8 · 21 to break`.
- **Dual trigger (count OR elapsed time):** Dense tickets take longer. Trigger the break prompt when **either** the block ticket milestone is hit (e.g., #70) **or** continuous active triage hits the **50-minute cap** since the last break—never stranding reviewers on a slow block.
- **Draft-safe break handling:** Prompts never interrupt mid-typing. At the next commit (or via `Break (B)`), auto-save any open draft, pause active pacing time, and lock the reviewer's in-progress draft lease across the break TTL (20 min for short breaks, 35 min for meal) so they return to the exact same ticket.
- **Block-boundary interstitial:** Shows a calm summary card:
  - Block completion count (`35 / 35 done`) and any open drafts awaiting attention
  - 20-20-20 eye-rest / posture cue + countdown **for the break itself** (rest timer, never a work timer)
  - Optional *"Note a recurring confusing pattern for lead"* box
  - Primary action: `Start 15-min Break` (mandated breaks allow at most one 10-min snooze for compliance; micro-pauses can be skipped)
  - **Explicitly excluded:** Accuracy score, gold item count, or speed comparison vs peers.
- **Anti-rushing & focus controls:**
  - **No** per-ticket countdown timers, red pace warnings, streaks, or team leaderboards (all induce speed-bias and `General Inquiry` dumping).
  - Optional minimal mode (`M`) collapses exact ticket counters to just the current block bar and break indicator for reviewers who find raw totals fatiguing.
  - Calm pace indicator (if shown at all) uses advisory wording only (e.g., *"On pace"* / *"Dense batch — take the time needed"*).

---

## Acceptance & Verification Checklist
- [ ] Taxonomy renders exactly 42 unique classes across 7 fixed groups; `General Inquiry` sits only at `CIV-05` and never in Non-Class Exits.
- [ ] Disabling mouse input, a reviewer can search, inspect definitions, pin/compare two classes, select a class, commit, undo within 15s, or record a Non-Class Exit with a language subcode—with zero accidental submissions from bare single keys or `Ctrl/Cmd+Z`.
- [ ] Database constraint rejects any row combining `primary_class_code` and `exit_reason`, and training export excludes all `exit_non_class` rows.
- [ ] Network inspection (HAR diff), DOM diff, ID pattern audit, and timing test show **zero** distinguishable signals between live and calibration assignments; calibration items include Non-Class Exits.
- [ ] Killing the browser tab mid-draft restores non-PII selection state on reload, double-clicking Submit creates exactly one submission, and Undo within 15s creates an append-only reversal revision.
- [ ] Reaching 50 continuous active minutes *before* ticket #70 still surfaces the paid-break prompt, pauses timers, and preserves any active draft.
