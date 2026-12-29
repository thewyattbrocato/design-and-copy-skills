*Assumes single-label primary classification per ticket (with explicit note below if Bluebell allows secondary labels) and leaves operational thresholds such as break cadence, Undo grace window, and supported-language list as configurable team choices.*

---

## 1. Complete Screen Structure

Target viewport: **1280×800**, light neutral palette, system sans-serif, independent pane scrolling, zero horizontal overflow. Top bar (~48px) and footer action dock (~72px) stay pinned; ~680px remains for content.

### Default layout (Definition Drawer closed: Ticket 46% | Selector 54%)
When the Definition Drawer is docked open on ≥1280px, widths shift to **Ticket 38% | Selector 36% (single-column rows) | Drawer 26%**. Below 1280px, the drawer slides over the right edge without shifting the ticket scroll position.

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│ Bluebell 311 Queue   64 / 280 [████|░░░░|░░░░|░░░░]  Block 1 of 4            │
│                                     Draft saved · Pause · Guidelines (G) (?) │
├───────────────────────────────────┬──────────────────────────────────────────┤
│ TICKET #B-4821                    │ Select 1 primary class                   │
│ Web Portal · Received 09:14       │ [ /  Search 42 classes or keywords... ]  │
│ Lang: EN · 1 attachment · Ward 4  │                                          │
│                                   │ ▾ [1] Streets, Signals & Traffic (8)     │
│ There is a deep hole in the right │   ( ) Pothole Repair             [i]     │
│ lane near 14th & Cedar Ave. Two   │       Road lane cavity; walkway ->       │
│ cars swerved around it this       │       Sidewalk Damage                    │
│ morning. Photo attached.          │   ( ) Sidewalk Damage            [i]     │
│                                   │   ( ) Streetlight Outage         [i]     │
│ [photo_14th_cedar.jpg]            │   ...                                    │
│                                   │ ▸ [2] Sanitation, Waste & Recycling (7)  │
│ ───────────────────────────────── │ ▸ [3] Water, Sewer & Drainage (7)        │
│ Read measure: 60–72ch, lh 1.55    │ ▸ [4] Parks, Trees & Public Space (6)    │
│                                   │ ▸ [5] Buildings, Housing & Code (7)      │
│                                   │ ▸ [6] Animals, Safety & Civic Svc (7)    │
│                                   │                                          │
│                                   │ [ + Add optional note ]                  │
├───────────────────────────────────┴──────────────────────────────────────────┤
│ ↺ #B-4820 saved -> Missed Trash Pickup  [Undo (Z)] [Reopen]   (non-blocking) │
├──────────────────────────────────────────────────────────────────────────────┤
│ Not a class — exit ticket:                            Shortcuts: active      │
│ [Skip / Unclear] [Corrupted / Blank]      [Save Draft]  [ Submit & Next ⌘↵ ] │
│ [Unsupported Language] [Flag Guideline Gap]                                  │
└──────────────────────────────────────────────────────────────────────────────┘
```

### Region responsibilities
| Region | Height / Width | Core Contents | Explicitly Excluded |
| --- | --- | --- | --- |
| **Top Queue & Pacing Bar** | 48px pinned | Queue name, concrete counter (`64 / 280`), 4-segment block bar, `Block 1 of 4`, draft/sync status pill, `Pause / Break`, `Guidelines (G)`, shortcuts popover (`?`) | Speed gauges, CPM/CPH targets, countdown timers, streaks, bonus badges |
| **Ticket Pane (left)** | 46% (38% w/ drawer) | Uniform ticket header (ID, channel, received time, detected language, attachment count, ward/district when captured), full ticket body (`60–72ch`, `line-height: 1.5–1.6`), inline attachments/transcript | `QA Probe` / gold / canary badges, confidence scores, model pre-fills, reviewer history |
| **Classification Selector (center/right)** | 54% (36% w/ drawer) | Explicit cardinality header (`Select 1 primary class` + `<guideline_version>`), type-ahead search, 6 collapsible groups (2-col grid wide, 1-col w/ drawer), inline `[i]` info trigger on every row, collapsible optional note | Unordered 42-item alphabetical dump, vanishing hover tooltips, exit actions disguised as classes |
| **Inline Definition Drawer (far right)** | 26% (~330px) when open | Inspected class name, guideline version stamp, quick checklist, scope definition, `Label this / Do not label this` sibling examples, exit reminder, search across rules, pin toggle | Automatic class selection on preview, external-only wiki links |
| **Undo Slot (reserved strip)** | 36px reserved | Displays last saved item ID + chosen class/exit + `Undo (Z)` + `Reopen` without jumping footer height | Auto-dismissing in 2 seconds with no fallback link, silent overwrite |
| **Footer Action Dock** | 72px pinned | Left: visually detached **Non-class exit** button group (outline/ghost styling). Right: `Save Draft` + primary `Submit & Next` button (disabled until valid choice). Calm shortcut state chip | Mixing operational exits next to `General Inquiry`, single primary color on exits and Submit |

---

## 2. Grouped Taxonomy & Search Behavior

### Shallow 2-level hierarchy (max 2 levels: Group → Class)
*Illustrative 6-family grouping of 42 classes (`8 + 7 + 7 + 6 + 7 + 7 = 42`). Map Bluebell's canonical roster directly into these families.*

1. **Streets, Signals & Traffic (8)** — `Pothole Repair`, `Sidewalk Damage`, `Streetlight Outage`, `Traffic Signal Malfunction`, `Damaged or Missing Street Sign`, `Crosswalk & Pavement Markings`, `Abandoned Vehicle`, `Roadway Debris / Spill`
2. **Sanitation, Waste & Recycling (7)** — `Missed Trash Pickup`, `Missed Recycling Pickup`, `Missed Yard Waste Pickup`, `Damaged or Missing Cart`, `Illegal Dumping`, `Overflowing Public Trash Can`, `Bulky Item Pickup Request`
3. **Water, Sewer & Drainage (7)** — `Water Main Break / Leak`, `Low Water Pressure`, `Discolored or Odor in Water`, `Storm Drain Clog / Street Flooding`, `Sanitary Sewer Backup`, `Fire Hydrant Leak / Damage`, `Water Billing or Meter Inquiry`
4. **Parks, Trees & Public Space (6)** — `Downed Tree or Branch`, `Tree Pruning / Hazard Check`, `Playground or Park Equipment Damage`, `Park Pathway Lighting`, `Overgrown Weeds / Brush`, `Graffiti on Public Property`
5. **Buildings, Housing & Code (7)** — `Noise Complaint`, `Unsafe Structure / Hazard`, `Housing Maintenance / Mold`, `Zoning or Permit Violation`, `Unshoveled / Obstructed Walkway`, `Vacant Lot Upkeep`, `Business License / Signage Issue`
6. **Animals, Safety & Civic Services (7)** — `Loose / Stray Animal`, `Injured or Deceased Animal`, `Non-Emergency Safety Concern`, `Accessibility / Curb Ramp Request`, `Transit Stop Maintenance`, `Records or Public Meeting Request`, `General Inquiry`

### Cardinality rule (explicit in selector header)
- **Single-label default:** header displays `Select 1 primary class` and every row uses native radio inputs (`role="radiogroup"` across the selector).
- **If multi-label is adopted later:** switch header to `Select all that apply (mark 1 primary)`, swap radios to checkboxes, keep a chip bar of active picks pinned beneath search, and require an explicit primary badge when >1 class is selected.

### Persistent boundary hints on lookalike siblings
Show one concise phrase directly beneath easily confused classes (visible at rest — never hover-only):
- `Pothole Repair` — *Road-lane cavity; use `Sidewalk Damage` for pedestrian walkways.*
- `Streetlight Outage` — *Roadway pole lamp; use `Park Pathway Lighting` inside park grounds, `Traffic Signal Malfunction` for intersection lights.*
- `Missed Trash Pickup` — *Cart set out on scheduled day; use `Illegal Dumping` for loose bulk waste on public/vacant land.*
- `General Inquiry` — *Valid, readable resident question with no matching specialized class. Never blank, garbled, or unsupported language.*

### Group expansion rules
- On load, remember the reviewer's preferred group open/close state (or default Group 1 open + Groups 2–6 collapsed to keep all 6 headings visible inside 680px without scrolling).
- If a collapsed group contains the currently selected draft class, render a non-color text pill on its header: `Selected: Pothole Repair`.
- Clicking a group header toggles expansion without clearing or changing the active draft.

### Type-ahead search behavior
- **Matching scope:** canonical class name, parent group name, class code (if used), boundary hint text, and maintained resident synonyms/aliases (e.g., `"bin"` → `Missed Trash Pickup`, `Damaged or Missing Cart`, `Missed Recycling Pickup`; `"lamp"` → `Streetlight Outage`, `Park Pathway Lighting`).
- **Ranking:** exact prefix match → word-boundary match in class name → alias match → boundary-hint / definition match.
- **Display while filtering:** auto-expand only groups with matches, hide empty groups, highlight matched substrings with high-contrast bold/underline styling (not pale color alone), and display a live count line (`Showing 3 of 42 classes across 2 groups`).
- **Clearing search:** pressing `Esc` (first press) or clicking `Clear` restores the reviewer's pre-search expand/collapse state and scrolls the active draft selection into view.
- **Zero-match state:** display `No class matches "<query>"` with `Clear search` and a calm link `"Valid ticket not covered? Flag Guideline Gap"` — never nudge reviewers toward `General Inquiry`.
- **Keyboard flow inside search:** `↓` / `↑` skips group headers and moves an active highlight across visible class rows; `Enter` selects the highlighted row **as Draft only** (never submits).

---

## 3. Inline Definition Drawer

Replaces disappearing hover tooltips completely. No critical inclusion rule or boundary example lives inside `title` attributes, mouse-only popovers, or external-only wiki links.

### Triggers & layout persistence
- Toggle whole drawer via top-bar `Guidelines (G)` button.
- Inspect any specific class via its inline `[i]` button or pressing `I` when focused on that row.
- Include a **Pin drawer** toggle so experienced reviewers can leave it docked across tickets, plus a close button (`Esc` closes when unpinned).
- **Preview ≠ Selection:** inspecting `Sidewalk Damage` in the drawer does *not* overwrite a draft already set to `Pothole Repair`. Provide an explicit `Select this class` button inside the drawer header.

### Mid-shift scannable content template
```text
┌──────────────────────────────────┐
│ Pothole Repair       [Pin] [×]   │
│ Streets, Signals & Traffic       │
│ Guideline v[X.Y] · [YYYY-MM-DD]  │
│ [ Select this class ]            │
├──────────────────────────────────┤
│ QUICK CHECK                      │
│ • Public road or bike lane       │
│ • Surface cavity or sink hole    │
│ • Vehicle/cyclist safety surface │
├──────────────────────────────────┤
│ SCOPE                            │
│ Patching damage to asphalt or    │
│ concrete street lanes.           │
├──────────────────────────────────┤
│ BOUNDARY EXAMPLES                │
│ ✓ Label this:                    │
│   "Two-foot hole in right lane   │
│   at 14th & Cedar."              │
│ ✗ Do not label this:             │
│   "Heaved slab on sidewalk       │
│   outside library."              │
│   -> Inspect [Sidewalk Damage]   │
├──────────────────────────────────┤
│ NOT A CLASS?                     │
│ Empty/garbled -> Corrupted/Blank │
│ Rule unclear -> Flag Guideline   │
│   Gap (do not use General Inq.)  │
├──────────────────────────────────┤
│ [ Search all 42 definitions... ] │
└──────────────────────────────────┘
```

- **Version stamp** (`Guideline v[X.Y] · updated [date]`) stays visible so reviewers notice when rules change. If a class rule updated since the reviewer's last shift, show a calm inline `Updated` text tag (non-flashing).
- **Rule search tab** lets reviewers look up cross-class questions without leaving the ticket pane.
- **Accessibility:** `role="complementary"` with `aria-label="Class guidelines"`, fully keyboard-navigable, independent vertical scroll; when closed, a one-line scope summary remains visible directly beneath the currently *selected* class row.

---

## 4. Guarded Keyboard-Shortcut Grammar

Do **not** assign 42 memorized bare letter keys to 42 classes. Reserve single keys strictly for frequent navigation/inspection, require modifier chords for irreversible commits, and keep operational exits off bare single keys so slips cannot silently eject tickets.

| Key / Chord | Scope | Action | Auto-submits? |
| --- | --- | --- | --- |
| `/` or `Cmd/Ctrl + K` | Queue | Focus class type-ahead search | No |
| `1` – `6` | Queue | Jump to & expand Group 1–6 (moves focus to first row) | No |
| `↑` / `↓` (or `J` / `K`) | Queue / Search | Move focus between visible class rows (skips group headers) | No |
| `Space` or `Enter` | Focused row / Search | Select focused class as **Draft** | No |
| `I` | Focused / Selected row | Open Inline Definition Drawer for that class | No |
| `G` | Queue | Toggle Inline Definition Drawer | No |
| `X` | Queue | Move focus to the **Non-class exit** dock (`←`/`→` + `Enter` picks exit) | No |
| `Cmd/Ctrl + S` | Queue | Save current draft immediately (`preventDefault()` suppresses browser save) | No |
| `Cmd/Ctrl + Enter` | Queue | Submit valid class (or confirm ready exit) & advance to next ticket | **Yes (chorded)** |
| `Z` or `Cmd/Ctrl + Z` | Queue (non-input only) | Undo last saved submission & reopen exact prior state | No |
| `P` | Queue | Open Pause / Take a break panel (flushes draft) | No |
| `?` | Queue | Open shortcut legend dialog | No |
| `Esc` | Layered | 1) Close open dialog → 2) Clear non-empty search → 3) Blur search → 4) Close unpinned drawer. **Never clears an active draft.** | No |

*Avoid `Alt/Option + letter` bindings globally because Option chords produce diacritics and special characters on macOS keyboards.*

### Mandatory listener guard rules
Every global `keydown` handler must return immediately (performing no action) if **any** of the following hold:
1. `event.target` (or active element inside Shadow DOM) matches `<input>`, `<textarea>`, `<select>`, `[contenteditable]`, `role="textbox"`, `role="searchbox"`, or `role="combobox"` — except the scoped search keys (`Esc`, `↑`, `↓`, `Enter`) and `Cmd/Ctrl + Enter`.
2. Any modal dialog is open (`[role="dialog"]` or `[aria-modal="true"]`) — allow only `Esc` to close.
3. Active **IME composition** is running: `event.isComposing === true` **or** legacy `event.keyCode === 229`.
4. `event.repeat === true` on `Cmd/Ctrl + Enter`, `Z` (Undo), `X`, `G`, `P`, or `1`–`6` (prevents key-hold double-submits or cascading Undos).
5. Unregistered modifier keys (`ctrlKey`, `metaKey`, `altKey`) are pressed during a single-key lookup.
6. Never override native `Tab`, `Shift + Tab`, screen-reader navigation keys, or text-editing `Cmd/Ctrl + C/V/X/Z` inside focused inputs.

### Visibility & accessibility toggle
- Footer status pill switches live between `Shortcuts active` and `Shortcuts paused while typing` whenever focus enters search, rationale, or a dialog.
- Include a persistent toggle in the `?` legend: **`Single-key shortcuts: On / Off`** (saved per reviewer). Turning it off disables bare `1–6`, `J/K`, `I`, `G`, `X`, `Z`, `P`, `/` while keeping click targets and chorded `Cmd/Ctrl + K`, `Cmd/Ctrl + S`, and `Cmd/Ctrl + Enter` intact.

---

## 5. Non-Class Exit Separation

`General Inquiry` stays strictly inside the 42-class taxonomy for **valid, readable, supported-language resident questions** that no specialized department covers (e.g., *"Where do I sign up to speak at Tuesday's council meeting?"*).

Operational exits sit in a **visually separate bottom-left row** captioned `Not a class — exit ticket:`, separated by space and a vertical divider from `Save Draft` / `Submit & Next`.

| Exit Action | When to Use | Rationale / Reason Field | Export `record_status` | Downstream Pipeline Handling |
| --- | --- | --- | --- | --- |
| **`Skip / Unclear`** | Valid ticket, but reviewer lacks confidence or needs a second pass | **Required** short note stating what is ambiguous | `skipped_unclear` | Re-queued for second review or adjudication; excluded from training until resolved |
| **`Corrupted / Blank`** | Empty text, garbled encoding/OCR junk, truncated payload, non-ticket noise | Optional quick-pick chip (`Blank`, `Garbled`, `Truncated`, `Non-ticket noise`) | `excluded_corrupted` | Excluded from classifier training |
| **`Unsupported Language`** | Readable ticket written outside Bluebell's configured supported-language list | Optional language tag (`Unknown` or selectable language) | `excluded_unsupported_language` | Routed to translation/language queue; excluded from classifier training |
| **`Flag Guideline Gap`** | Valid ticket, but taxonomy rules conflict or leave a genuine gap (not simply generic) | **Required** short note + optional closest candidate class | `guideline_gap_pending` | Held from training; logged directly to guideline-update backlog |

### Interaction & mutual exclusivity
- Selecting an exit does **not** immediately eject the ticket. It expands a compact inline exit bar directly above the footer showing the chosen exit, required/optional note field, `Cancel exit` (restores any suspended class draft untouched), and a distinct primary CTA labeled `Confirm Exit & Next`.
- If a reviewer had already picked a class draft before clicking an exit, the class row visually suspends (muted + strikethrough note `Suspended by exit: Corrupted / Blank`) rather than wiping silently — clicking `Cancel exit` restores it cleanly.
- Routine valid class submissions keep rationale **optional** (`+ Add optional note` collapsed by default). Written rationales are **forced only** on `Skip / Unclear`, `Flag Guideline Gap`, and downstream adjudications.

### Export payload separation (illustrative JSON shape)
```json
{
  "ticket_id": "B-4821",
  "record_status": "classified | skipped_unclear | excluded_corrupted | excluded_unsupported_language | guideline_gap_pending",
  "label_class": "pothole_repair | null",
  "exit_reason": "blank | garbled | truncated | non_ticket_noise | null",
  "language_tag": "en | es | unknown | null",
  "rationale": "string | null",
  "guideline_version": "vX.Y",
  "revision_count": 1,
  "undone_prior_attempt": false,
  "is_calibration_check": true,
  "adjudication_root_cause": "guideline_gap | reviewer_slip | damaged_source | null"
}
```
*Note: `is_calibration_check` is joined strictly server-side after batch lock — never sent to the labeling client.*

---

## 6. Draft, Submit & Undo States

```mermaid
stateDiagram-v2
    [*] --> Fresh
    Fresh --> DraftDirty: Pick class, note, or exit
    DraftDirty --> DraftSaving: Debounce or Save Draft
    DraftSaving --> DraftSaved: Server ack
    DraftSaving --> SaveFailed: Network / timeout error
    SaveFailed --> DraftSaving: Retry or connection restored
    DraftSaved --> DraftDirty: Any edit
    DraftSaved --> ValidationBlocked: Submit missing required note
    ValidationBlocked --> DraftDirty: Edit rationale
    DraftSaved --> SubmittedGrace: Submit & Next (or Confirm Exit)
    SubmittedGrace --> DraftSaved: Undo / Reopen (restores exact state)
    SubmittedGrace --> Locked: Batch / shift closes
```

| State | UI Indicator | Control Behavior | Data Guarantee |
| --- | --- | --- | --- |
| **Fresh** | No status pill | `Save Draft` & `Submit & Next` disabled | Queue read-only until interaction |
| **Draft (Dirty / Saving)** | Muted pill: `Unsaved changes` → `Saving draft…` | `Submit & Next` enabled once choice satisfies rules | Local draft saved immediately (`localStorage`/`IndexedDB`); debounced server PUT |
| **Draft Saved** | Muted pill: `Draft saved · 09:16` | Safe to pause shift, switch tabs, refresh, or browse guidelines | Survives reload; reopens exact class/exit, note, and scroll offset |
| **Save Failed / Offline** | Persistent warning pill with icon + text: `Not saved — retrying` + `Retry` | Blocks advancing past unconfirmed write (queues offline draft with clear `Pending sync` label) | Never displays fake `Saved` confirmation or drops user edits |
| **Validation Blocked** | Inline text + error icon beside required rationale (`Add a short note before skipping`) | Moves focus to note input; preserves all typed text and class state | No vanishing toast hiding why Submit failed |
| **Submitted (Undo Active)** | Reserved non-blocking bar: `#B-4821 saved → Pothole Repair · Undo (Z) · Reopen` | Loads next ticket immediately; **Undo bar persists** for a configurable window (e.g., 15–30s) **plus** stays available via a compact `Undo last (#B-4821)` action until the next submit | Backend records append-only revision (soft-commit grace before export lock). Clicking `Undo` reloads `#B-4821` in `Draft Saved` with exact prior class/exit, note, and scroll position — never blank |
| **Locked (Batch Closed)** | Read-only lock icon + `Batch locked` | Edits routed to adjudication/revision workflow rather than inline overwrite | Audit trail preserved cleanly |

- **Recent session list:** expose a calm `Recent (last 5)` popover beside `Undo last` so reviewers can reopen a ticket noticed two items later before the batch closes — strictly without revealing calibration correctness.
- **No chained blind Undo:** pressing `Z` once undoes the immediately preceding ticket and stops (`event.repeat` ignored) so accidental double-taps cannot wipe earlier items.

---

## 7. Blind Calibration-Item Hygiene

Removing the gray `QA Probe` pill fixes only the obvious leak. Audit **every visual, structural, network, and behavioral channel** so calibration/gold tickets are indistinguishable from ordinary tickets during live labeling.

### Parity audit checklist
- **Zero visible badges or DOM tells:** remove `QA Probe`, `Gold`, `Canary`, `Honeypot`, and `Benchmark` pills. Do not include `data-qa`, `data-gold`, distinct CSS classes, subtle opacity/border differences, or `is_calibration` booleans in client HTML, CSS, or JS state.
- **API / network payload stripping:** exclude calibration flags from every queue-fetch and ticket-detail response payload (DevTools Inspection reveals identical JSON keys and types as live records).
- **Ticket ID & metadata parity:** generate IDs using the exact same format/prefix sequence (no `QA-104` vs `B-4821` gap), plausible recent timestamps inside the active queue window, realistic channels, and identical attachment/ward formatting.
- **Behavior & timing parity:** serve from the same queue pipeline with identical load latency, identical shortcut grammar, identical Draft/Submit/Undo behavior, and all four operational exits enabled (never suppress `Flag Guideline Gap` or `Skip` on calibration checks).
- **No mid-shift item reveals:** suppress green checkmarks, red warnings, accuracy popups, or "Correct / Incorrect" hints immediately after submitting any ticket. Instant reveals teach surface tells and distract reviewers mid-shift.
- **Training-split isolation:** join `is_calibration_check: true` exclusively server-side on export so calibration records never leak accidentally into training splits (unless intentionally curated as seed examples).

### Coaching & dual-blind follow-through
- **Post-batch coaching review:** surface missed calibration items only in a separate review screen **after the batch or shift closes**, pairing the ticket with the exact rule passage and `Label this / Do not label this` boundary example. Frame calmly for alignment, never as punitive traps, streak resets, or rankings.
- **Inspect the rule before the reviewer:** if multiple reviewers disagree on the same calibration ticket, audit the guideline for gray zones (`guideline_gap`) before treating it as reviewer error.
- **If dual-labeling overlaps are active:** hide peer labels, rationales, and identities until both reviewers submit independently; route disagreements into a neutral adjudication screen with randomized equal-weight columns (`Annotator 1`, `Annotator 2` — no titles or seniority badges), field-level `Match` / `Disagree` text cues beyond color, an unprefilled neutral verdict form, and a separate root-cause selector (`Guideline gap`, `Reviewer slip`, `Damaged / out-of-scope source`).

---

## 8. Shift Pacing (280 Tickets)

### Honest progress bar (replaces tiny percentage bar)
- Show concrete remaining work in plain numbers: **`64 / 280`** (secondary text: `216 remaining`) paired with `Block 1 of 4`.
- Subtle segmented horizontal progress bar divided cleanly with vertical tick marks at block boundaries — calm muted fill, readable in grayscale.

### Gentle configurable break cadence
*Starting-point suggestion (not a fixed mandate): **4 blocks of 70 tickets** (fits a 50–75 item block range; adjust to e.g. 5×56 if tickets contain long multi-paragraph transcripts).*

- **Inter-ticket break card** appears calmly *after* submitting Ticket 70, 140, and 210 (never mid-ticket, never blocking an open draft):
  ```text
  Block 1 complete · 70 / 280 saved
  All submitted tickets and drafts are safely stored.
  Good moment to stand up, look away from the screen, or grab water.

  [ Pause for break ]     [ Continue to Block 2 ]
  ```
- **Manual Pause (`P` or top-bar `Pause`):** flushes any active draft cleanly, dims the ticket queue into a quiet paused state (`Paused · 64 / 280 saved · [Resume queue]`), and logs no penalty.

### Zero rush pressure
Omit tickets-per-minute counters, countdown clocks, quota warning colors, confetti, streaks, badges, and peer leaderboards. Raw speed cues increase guessing and push hard tickets into `General Inquiry`.

### End-of-shift summary (`280 / 280`)
Show **only** honest operational counts and recovery actions (no mid-day accuracy or calibration score):
- Illustrative readout: `Classified: 268 · Skipped / Unclear: 6 · Corrupted / Blank: 3 · Unsupported Language: 2 · Guideline gaps flagged: 1 · Drafts left: 0`.
- Actions: `Finish any skipped/draft items` (if applicable), `Review Recent (last 5)`, and `Close shift` (locks batch and notes that calibration coaching feedback, if scheduled, appears separately after batch review).
