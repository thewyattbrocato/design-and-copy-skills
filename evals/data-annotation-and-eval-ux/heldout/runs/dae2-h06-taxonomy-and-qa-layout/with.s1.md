Below is the complete screen specification for the **Bluebell Municipal 311** 42-class classification queue (280 tickets/shift). Proposed class groupings and shift-block sizing are labeled as starting choices to confirm against Bluebell's canonical taxonomy and shift schedule.

---

## 1. Complete Screen Structure

Target desktop baseline: **1280 × 800** with zero horizontal overflow, light-default neutral palette (calm surface contrast, 1px dividers, single accent for active selection and primary submit, never color-only cues).

```text
+----------------------------------------------------------------------------------+
| TOP UTILITY BAR (~52px, single line)                                             |
| Bluebell 311 · Queue  |  64 / 280 (216 left) [====|----|----|----]  Next break: 140 |
|                       |  Drafts (2) · Recent (5) · Shortcuts: On · Guidelines [G] · Pause |
+------------------------------------+----------------------------------+----------+
| LEFT PANE: TICKET SOURCE (~44%)    | CENTER PANE: CLASSIFIER (~56%)   | RIGHT    |
| (independent scroll, 60–75ch text) |                                  | DRAWER   |
|                                    | [Undo cue when applicable]       | (340px,  |
| Ticket 311-2026-04182              | #04181 saved as "Pothole…"  Undo | toggle)  |
| Channel: Web form · 2026-12-28     |----------------------------------|          |
| Location: Ward 4 · Oak & 5th       | Single-label · Pick 1 class      | Tax. v2.4|
|                                    | (or use a non-class exit below)  | Rules    |
| "The storm grate on the north      |                                  | Search   |
|  corner is clogged with wet leaves | [ / Search 42 classes…      × ]  | -------- |
|  and water is pooling across half  |                                  | Active   |
|  the crosswalk."                   | Frequent (if enabled): [1]..[6]  | class    |
|                                    |                                  | def +    |
| Attachments (if any): [thumb]      | ▸ Streets, Sidewalks & Traffic 8 | Do/Don't |
|                                    |   ○ Pothole & Road Surface   [i] | examples |
| (Zero QA/status badges anywhere)   |   ○ Storm Drain & Flooding   [i] | Siblings |
|                                    |   …                              |          |
|                                    | -------------------------------- | [Flag    |
|                                    | Not a classifiable request?      | gap]     |
|                                    | [Corrupted/Blank] [Unsupported   |          |
|                                    |  language] [Skip/Unclear] [Flag] | Pin [ ]  |
|                                    |----------------------------------|          |
|                                    | + Add optional note [N]          |          |
|                                    | [Save draft D]  [Submit & next]  |          |
|                                    | Shortcuts pause while typing     |          |
+------------------------------------+----------------------------------+----------+
```

### Region & Breakpoint Behavior
- **Top Utility Bar (fixed, ~52px):** Workspace label, concrete shift progress with 4 block pips, `Drafts` button (shown with live count whenever ≥1 draft exists), `Recent` popover (last 5 submitted tickets for quick review before batch lock), `Shortcuts: On/Off` toggle, `Guidelines [G]` toggle, and `Pause` button. No countdown clock, clicks-per-minute meter, streak icon, or reviewer leaderboard.
- **Left Pane — Ticket Source Card (read-only, identical for all tickets):** Fixed header with opaque ID (`311-2026-XXXXX`), intake channel (`Web form`, `Phone transcript`, `Mobile app`, `Email`), received timestamp, and ward/location (if operationally relevant). Full message body constrained to `60–75ch` line measure, `1.55–1.65` line height, plus inline image thumbnails when attached. Never truncates ticket text behind hover or "read more" toggles.
- **Center Pane — Classification Selector:** Header declares cardinality explicitly (`Single-label · Pick 1 class`), sticky search box, grouped 42-class radio list, visually separated non-class exit row, conditional note area, and sticky bottom action bar.
- **Right Pane — Inline Definition Drawer (340px):**
  - **≥1440px:** Docked 3-column layout; ticket text and selector stay fully legible beside the drawer.
  - **1280–1439px:** Slides cleanly over the right edge of the center selector (backdrop-free, non-blocking) so the entire left Ticket Source Card remains readable for direct comparison against rules.
  - **<1024px:** Collapses into 3 top tabs (`Ticket` | `Classify` | `Guidelines`) preserving active selection and scroll position.
- **Tab / Focus Order:** Top bar controls → Ticket Source body → Search input → Optional frequent quick-pick strip → Grouped class radios → Non-class exit buttons → Note input (when visible) → `Save draft` / `Submit & next` → Inline drawer controls.

---

## 2. Grouped Taxonomy & Search Behavior (42 Classes)

Replace the flat 42-item alphabetical checklist with **6 shallow, mutually exclusive categories** (maximum 2 levels: Category → Class). Below is an illustrative 42-class grouping for Bluebell Municipal 311 to confirm against the live routing list:

| Category (count) | Classes |
| :--- | :--- |
| **Streets, Sidewalks & Traffic** (8) | 1. Pothole & Road Surface · 2. Sidewalk & Curb Damage · 3. Streetlight Outage · 4. Traffic Signal & Sign Issue · 5. Crosswalk & Lane Markings · 6. Snow, Ice & Leaf Removal · 7. Storm Drain & Street Flooding · 8. Road Obstruction & Debris |
| **Sanitation, Waste & Recycling** (7) | 9. Missed Trash Pickup · 10. Missed Recycling Pickup · 11. Missed Yard Waste Pickup · 12. Bulk Item Pickup Request · 13. Illegal Dumping · 14. Public Litter Bin Overflow · 15. Damaged or Missing Cart |
| **Water, Sewer & Utilities** (6) | 16. Water Main Break or Leak · 17. Low Water Pressure & Quality · 18. Sanitary Sewer Backup · 19. Fire Hydrant Issue · 20. Utility Trench & Restoration · 21. Gas or Power Hazard Referral |
| **Parks, Trees & Public Grounds** (7) | 22. Fallen Tree or Hanging Limb · 23. Tree Pruning & Root Heave · 24. Park Equipment & Playground · 25. Trail, Bench & Plaza Repair · 26. Graffiti & Vandalism · 27. Overgrown Weeds & Brush · 28. Public Restroom Maintenance |
| **Housing, Zoning & Code Compliance** (7) | 29. Exterior Property Maintenance · 30. Noise Complaint · 31. Illegal Construction & Permit · 32. Short-Term Rental Violation · 33. Unregistered or Abandoned Vehicle · 34. Pest, Rodent & Vector Control · 35. Heating & Habitability Issue |
| **Parking, Transit & Civic Services** (7) | 36. Parking Meter or Zone Issue · 37. Blocked Driveway or Alley · 38. Disabled Parking Violation · 39. Bus Stop or Shelter Repair · 40. Animal Control & Wildlife · 41. Civic Building & Library Facility · 42. **General Inquiry** *(valid civic questions only)* |

### Row Anatomy & Sibling Disambiguation
- Each row uses a native radio control (enforcing single-label exclusivity), clear label text, and a persistent **`[i]`** info button (keyboard focusable) that loads that exact class inside the inline definition drawer.
- **Boundary hints on easily confused pairs** render inline in 1 short line directly under the label (never hidden inside hover tooltips), e.g.:
  - *Storm Drain & Street Flooding* — "Surface pooling/clogged grates; use *Water Main Break* for clean pressurized pipe leaks."
  - *Fallen Tree or Hanging Limb* — "Downed/hazardous branch; use *Tree Pruning* for routine clearance or root lift."
  - *Bulk Item Pickup Request* — "Scheduled mattress/appliance pickup; use *Illegal Dumping* for unpermitted piles."
  - *Blocked Driveway or Alley* — "Vehicle obstructing access now; use *Abandoned Vehicle* for immobile/unregistered cars."
  - *General Inquiry* — "Valid civic questions only (hours, fees, locations). Never blank, garbled, or unsupported language."
- **Default group state:** All 6 categories start expanded with compact headers showing category name and count (`Streets, Sidewalks & Traffic · 8`), plus individual collapse chevrons persisted per reviewer session. No nested sub-categories.
- **Frequent-class quick-picks (optional):** Do **not** assign 42 arbitrary bare number hotkeys. Only if Bluebell confirms its top recurring classes from intake history, display a compact top strip with `[1]`–`[6]` keycaps matching bare keys `1`–`6`; keep the remaining classes on search and click/arrow controls.

### Instant Type-Ahead Search Behavior
- **Focus & trigger:** `/` focuses search; typing filters immediately without pressing Enter; clear `×` button appears when non-empty.
- **Matching fields:** Class name, category name, and curated resident-phrasing aliases (e.g., `"lamp"` → *Streetlight Outage*, `"garbage"` → *Missed Trash Pickup*, `"dog"` → *Animal Control & Wildlife*).
- **Grouping & highlighting:** Retains matching category headers, hides zero-match groups, displays count (`3 matches across 2 groups`), and highlights matched substrings with `<mark>` + bold weight (not color alone).
- **Non-class separation in search:** Matching operational exits never mix into taxonomy results; if a search matches words like `"blank"`, `"garbled"`, `"spanish"`, or `"unclear"`, show them under a distinct `Operational exits` footer section below a divider.
- **Keyboard handling inside search:** `↓`/`↑` moves the active highlight across matches (and previews the highlighted class if the drawer is open); `Enter` **selects** the highlighted class **without submitting** and moves focus to the selector/action area; first `Esc` clears query text, second `Esc` blurs search and re-enables bare shortcuts.
- **Preserving hidden selections:** If a reviewer already picked a class that the current search filters out, pin a strip directly beneath the search bar: `Selected: Streetlight Outage · Jump to · Clear`.
- **Zero-match state:** Show `No class matches "xyz"` with a `Clear search` button and a calm reminder: `If this is a valid civic request with no fitting class, use Flag guideline gap instead of General Inquiry.`

---

## 3. Inline Definition Drawer

Replaces vanishing hover tooltips entirely. Zero rules, scope definitions, or boundary examples live exclusively in tooltips or external wiki links.

- **Opening & persistence:** Toggle via header `Guidelines [G]`, any row's persistent `[i]` button, or bare `G`. Includes a **Pin drawer** toggle and persists open/closed state across ticket transitions so reviewers never have to reopen it on every ticket.
- **Keyboard & focus:** Focusable via `Tab` and `G`/`I`. Closing an unpinned drawer via `Esc` or `×` returns focus to the exact element that opened it (`[i]` button or `Guidelines` button).
- **Header chrome:** Taxonomy version stamp and update date (`Taxonomy v2.4 · Updated 2026-12-01`), in-drawer rule search input (also hotkey-guarded), and two tabs: **Selected class** (auto-synced whenever a class is selected, highlighted via arrow keys, or clicked via `[i]`) and **Quick checklist**.
- **Quick Checklist tab (for mid-shift lookup):**
  1. Confirm the ticket is readable and in a supported language before picking a class.
  2. When a ticket mentions two issues, follow the primary safety/routing rule defined by Bluebell policy (link to tie-break rule).
  3. Pick `General Inquiry` only for legitimate civic questions, never missing or broken data.
  4. Use `Flag guideline gap` when two classes appear equally valid under the current text.
- **Selected Class card structure:**
  - Category breadcrumb + class name + optional `Updated in v2.4` neutral badge (clickable for a 1-line changelog note).
  - **Definition:** 1–2 sentences describing observable ticket facts that qualify.
  - **Boundary examples ("Label this" / "Do not label this"):** Concise side-by-side or stacked snippet pairs with explicit text tags (no color-only red/green ticks). Example for *General Inquiry*:
    - *Label this:* `"What are the drop-off hours for leaf bags at Cedar Park?"`
    - *Do not label this:* `"Three streetlights are dark on Oak Ave"` → *Streetlight Outage* · `"asdfg ###"` → *Corrupted / Blank* · `"¿Dónde reporto un bache?"` → *Unsupported language*
  - **Confused siblings:** Direct clickable buttons jumping the drawer to neighboring classes for instant comparison.
  - **Bottom action:** `Rule unclear? Flag guideline gap` — switches the selector to the `Flag guideline gap` exit with the current candidate class pre-noted for context.

---

## 4. Non-Class Exit Separation

Keeps corrupted, empty, unsupported-language, and ambiguous tickets out of `General Inquiry` and out of real training classes.

- **Visual & mutual-exclusivity rules:**
  - Placed in a recessed container below a clear horizontal divider and heading (`Not a classifiable civic request?`), spatially separated from both the 42-class radio list and the primary `Submit` button.
  - Styled as neutral outlined action buttons (distinct shape from taxonomy radios).
  - Strictly **mutually exclusive** with the 42 classes: activating an exit clears any selected class and announces inline (`Exit selected: Corrupted / Blank — class selection cleared`); selecting a class clears any active exit. Submitting both simultaneously is impossible.
  - Non-blocking literal-empty check (identical on ordinary and calibration items): if a ticket body contains zero non-whitespace characters and has no readable attachments, show a calm inline note above the class list: `Message body is empty — confirm Corrupted / Blank below if no attachment applies.`

| Exit Option | When to use | Note / rationale rule | Export `status` code |
| :--- | :--- | :--- | :--- |
| **`Corrupted / Blank`** | Empty text, encoding garbage, truncated intake, unreadable attachment-only ticket | Optional 1-click sub-chip (`Blank` / `Garbled` / `Truncated`); free-text note optional | `excluded_corrupted` |
| **`Unsupported language`** | Written outside Bluebell's supported queue language(s) | Free-text note optional; optional non-required language tag | `excluded_unsupported_language` |
| **`Skip / Unclear`** | Valid-looking ticket where reviewer lacks confidence or needs another pass | **Required short note** explaining what is unclear | `skipped_unclear` |
| **`Flag guideline gap`** | Valid civic request with conflicting rules or no fitting class | **Required short note** naming candidate classes or missing rule | `guideline_gap_pending` |

- **Rationale gating:** Straightforward 42-class selections keep `+ Add note [N]` collapsed and optional so high-volume tickets move cleanly without forced prose. When `Skip / Unclear` or `Flag guideline gap` is chosen, the note field expands automatically with inline validation (`Add a short reason before submitting this exit`), keeping `Submit` disabled until non-whitespace text is entered.
- **Export schema separation:** Every exported row stores `status` (`labeled` | `excluded_corrupted` | `excluded_unsupported_language` | `skipped_unclear` | `guideline_gap_pending`), `class_id` (slug or `null` for exits), `exit_subreason`, `note`, `guideline_version`, `submitted_at`, and backend-only `is_benchmark`. Training pipelines filter exclusively to `status = 'labeled' AND is_benchmark = false` (or handle benchmarks separately per evaluation protocol).

---

## 5. Guarded Keyboard-Shortcut Grammar

### Mandatory Global Guard Rules
Every global shortcut listener must enforce all five checks before acting:
1. **Ignore editable targets:** No firing when focus is inside `<input>`, `<textarea>`, `<select>`, `[contenteditable]`, or ARIA `textbox` / `searchbox` / `combobox` elements.
2. **Ignore open dialogs/menus:** No firing while a modal, `Recent` popover, or `Drafts` popover is open (except dialog-local `Esc`, `Tab`, `Enter`).
3. **Ignore IME composition:** Skip when `event.isComposing === true` or legacy `event.keyCode === 229` so accent dead keys and non-Latin input never trigger actions.
4. **Suppress key repeat:** Ignore `event.repeat === true` on advancing or state-changing actions (`Submit`, `Undo`, `Save draft`, exits) so a held key never skips multiple tickets.
5. **Preserve OS/browser modifiers:** Ignore bare bindings whenever `Ctrl`, `Cmd`, or `Alt` is held, and never override `Cmd/Ctrl+F`, `Cmd/Ctrl+C`, `Cmd/Ctrl+Z` inside text inputs, or `Ctrl/Cmd+1–6` browser tab switching.

### Binding Table (Collision-Free)

| Key | Action | Scope & Safety Note |
| :--- | :--- | :--- |
| `/` | Focus class search input | Bare key, guarded; never enters `/` into search |
| `1`–`6` | Select pinned frequent class `[1]`–`[6]` | Bare key, guarded; **only active if quick-pick strip is enabled** |
| `↑` / `↓` (or `J` / `K`) | Move active highlight across visible classes | Inside search (`↑`/`↓`) or selector (`↑`/`↓`/`J`/`K`); `K`/`J` guarded |
| `Space` | Select currently highlighted class radio | Native radio interaction; guarded inside text inputs |
| `Enter` | Select highlighted search match (does **not** submit) | Inside search box only; returns focus safely to selector/action bar |
| `G` | Toggle inline Definition & Guideline Drawer | Bare key, guarded |
| `I` | Open active/highlighted class rule in drawer | Bare key, guarded |
| `X` | Focus the Non-Class Exit row | One deliberate step — never directly marks a ticket `Corrupted` on 1 key |
| `N` | Expand & focus optional Note field | Bare key, guarded (pauses shortcuts immediately on focus) |
| `D` | Save current work as draft (stays on ticket) | Bare key, guarded; `repeat` ignored |
| `Ctrl+Enter` / `Cmd+Enter` | **Submit & load next ticket** | Works from selector and safely from note input; guarded against `isComposing` & `repeat`; bare `Enter` never submits |
| `Z` | **Undo last submitted item** | Bare key, guarded; inside text fields `Ctrl/Cmd+Z` preserves native text undo |
| `Esc` | Layered close / blur | Dialog/popover → clear search → blur text input → close unpinned drawer |
| `?` | Open compact shortcut legend popover | Bare key, guarded |

### Status Cue & Opt-Out
- Bottom action bar always displays a quiet live status label: `Shortcuts active` when idle, changing dynamically to **`Shortcuts paused while typing`** whenever focus enters search, notes, in-drawer search, or an active IME session.
- Top-bar `Shortcuts: On / Off` toggle disables all bare single-key shortcuts (`1`–`6`, `/`, `G`, `I`, `X`, `D`, `N`, `Z`, `J`, `K`, `?`) for pointer-only or assistive-tech reviewers while preserving native `Tab`, `Arrow`, `Space`, `Esc`, and `Ctrl/Cmd+Enter`.

---

## 6. Draft, Submit & Undo States

```mermaid
stateDiagram-v2
    [*] --> Open: Ticket loaded
    Open --> Dirty: Pick class, exit, or note
    Dirty --> DraftSaved: Save draft [D] / autosave
    DraftSaved --> Dirty: Further edits
    DraftSaved --> OpenNext: Switch to Drafts / next ticket
    Dirty --> Submitting: Submit [Ctrl/Cmd+Enter]
    DraftSaved --> Submitting: Submit [Ctrl/Cmd+Enter]
    Submitting --> Error: Save failed / conflict
    Error --> Dirty: Selection & note retained
    Error --> Submitting: Retry submit
    Submitting --> SubmittedUndoable: Server confirmed
    SubmittedUndoable --> Restored: Undo [Z] / click Undo
    Restored --> Dirty: Exact prior state reloaded
    SubmittedUndoable --> Locked: Batch closes
```

### Exact State Specifications
1. **Open (`open`):** No class or exit picked. `Save draft` and `Submit & next` are disabled with plain helper cue (`Select a class or non-class exit`).
2. **In progress (`dirty`):** Local change made; silent debounced autosave persists draft state (`Saving draft…` → `Draft saved 10:14`). A `beforeunload` warning triggers only if an unpersisted edit is in flight.
3. **Saved Draft (`draft`):** Reviewer parks partial work (`D` or `Save draft`) without leaving the ticket, or switches away cleanly without losing selections. Top bar shows `Drafts (2)` opening a compact picker displaying ticket ID, tentative class/exit, and timestamp to resume anytime before shift close. Drafts carry `status: 'draft'` and never enter training exports.
4. **Submitting (`submitting`):** Button switches to `Saving…` and disables click + shortcut repeat to prevent double-submission. Server verifies optimistic record version so a stale tab cannot silently overwrite another session's edit.
5. **Submitted + Persistent Undo (`submitted_undoable`):**
   - Advances to the next ticket **only after server write confirmation**.
   - Renders a non-blocking Undo banner in a reserved slot at the top of the center pane (no vertical layout jump):
     - Classed: `311-2026-04181 saved as "Pothole & Road Surface" · Undo [Z]`
     - Exited: `311-2026-04181 exited as "Unsupported language" · Undo [Z]`
   - Banner **stays visible until the reviewer submits another ticket or explicitly dismisses it** (never disappears mid-read on a tight timer). The `Recent (5)` header popover lets reviewers reopen and edit the last few submitted items prior to shift lock.
6. **Undone / Restored (`restored`):** Clicking `Undo` or pressing `Z` reverts the prior item server-side from `submitted` back to `draft` (logging an internal `edited_after_submit` audit flag), restores `#311-2026-04181` with the **exact previous class/exit and note pre-filled**, parks any unsaved draft on the ticket just vacated, and displays: `Restored 311-2026-04181 for editing`.
7. **Save Failed / Conflict (`error`):** Keeps the current ticket on screen with all selections and notes intact. Shows inline alert (`Could not save — connection interrupted. Work kept as local draft.`) with `Retry submit`, or for stale version conflicts shows `Updated in another session — Reload latest`. Never drops input or silently advances.
8. **Batch Locked (`locked`):** After shift/batch export lock, records open read-only; corrections route to adjudication rather than overwriting exported rows.

---

## 7. Blind Calibration-Item Hygiene

Eliminates the `QA Probe` pill and protects calibration signal integrity.

- **Strict UI & DOM parity:** Delete the `QA Probe` pill, remove any distinct card tint/border/badge slot, and emit identical HTML structure, CSS classes, metadata fields, `311-2026-XXXXX` ID format, timestamps, and intake channel labels on calibration and ordinary tickets.
- **Server-side blinding:** Never serialize `is_benchmark`, `gold_label`, `qa_status`, or canary flags to the browser API payload — even DevTools network/DOM inspection must show zero distinction between calibration and live tickets.
- **Identical interaction & timing:** Identical autosave, draft, Undo, submit latency, and shortcut behavior. No mid-shift reveal, correctness flash, or coaching toast right after submitting a calibration ticket (post-submit reveals teach surface tells and invalidate subsequent blind checks).
- **Separate coaching loop (post-batch):** Surface calibration mismatches solely in a separate, calm **Calibration Review** view after the shift/batch closes (or in scheduled alignment sessions), displaying the ticket text, the reviewer's label, the reference label, and the **linked guideline rule passage**. If reviewers repeatedly diverge on the same item, route it to a guideline-gap review rather than treating it as individual error. No punitive score badges or public rankings inside the queue.
- **Export isolation:** Store `is_benchmark: true` strictly in the backend/export table so calibration items are excluded from live training volume counts and kept separate from production evaluation splits. Sampling cadence and review thresholds remain plain team-configured choices rather than hardcoded badges.

---

## 8. Shift Pacing (280 Tickets)

Replaces the bare tiny percentage bar with concrete counts and gentle fatigue pacing.

- **Header progress readout:** `64 / 280 triaged · 216 left` beside a crisp, readable linear progress bar (optional quiet secondary `(23%)` only alongside exact counts, never replacing them). Include subtle hairline dividers dividing the **280-ticket shift into 4 equal blocks of 70** (ticks at `70`, `140`, `210` — a clean starting choice inside a 50–75 ticket pacing range, adjustable e.g. to 5 blocks of 56). Show `Next suggested break: 140` in muted text beside the bar.
- **No rushing mechanics:** No countdown timers, no per-ticket stopwatches, no clicks-per-minute counters, no streak animations, and no speed-tied bonus cues.
- **Non-blocking block break cue:** Upon completing ticket `70`, `140`, or `210`, display a calm, dismissible banner at the top of the center pane (never a modal trap or forced screen lock):
  > `Block 1 complete (70 / 280). Good time for a brief stretch or eye break.`
  > Buttons: **`Pause queue`** · **`Continue when ready`**
- **Pause state:** Clicking `Pause` (in the break banner or top utility bar) saves any open draft, pauses shortcuts, and swaps the workspace to a calm intermission view (`Shift paused at 70 / 280 · Drafts saved`) with one primary **`Resume queue`** action so stepping away never registers accidental keystrokes or skews active-time logs.
- **End-of-shift wrap-up (`280 / 280`):**
  - If drafts remain: `Main queue complete — 2 drafts remaining` with direct **`Review drafts`** button so parked tickets are resolved or handed off explicitly.
  - Once cleared: Calm factual summary card showing counts for `Classified`, `Corrupted / Blank`, `Unsupported language`, `Skipped / Unclear`, and `Guideline gaps flagged` — zero speed grades and zero mid-shift QA score reveals.
