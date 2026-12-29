### Core Assumption & Format

This specification treats Bluebell Municipal 311 triage as **single-label classification** (one primary class per ticket, enforced via radio selection). If Bluebell requires secondary routing tags later, keep the primary class single-select radio and place secondary tags in a separate optional chip field rather than turning all 42 labels into checkboxes.

---

### 1. Complete Screen Structure

Target desktop fit: **1280×800** with zero horizontal scroll; each of the three main columns scrolls independently inside the `692px` middle viewport so the progress header, search box, exits divider, and Submit/Undo bar stay anchored.

```text
+---------------------------------------------------------------------------------------------+
| Bluebell 311 Triage   142 / 280 reviewed · 3 drafts · 135 left   [----|--|--|--|]  v2.4     |
|                                   [Keys: Active · On/Off]  [? Keys]  [Pause (P)]  [Defs (D)]|
+---------------------------------+-----------------------------------+-----------------------+
| TICKET CONTEXT (~510px / 42%)   | CLASSIFICATION (~420px / 34%)     | DEFINITION DRAWER     |
|                                 |                                   | (~300px / 24%,        |
| #311-48220 · Email · Ward 4     | Select 1 primary class            | collapsible via D)    |
| Received 2026-12-28 09:14       | [/ Search class, alias, rule... ] |                       |
| ------------------------------- |                                   | Taxonomy v2.4         |
| Subject: Streetlight dark...    | v 1. Street & Mobility (7)        | Quick check:          |
|                                 |   ( ) Pothole / Roadway Damage    | 1. Readable & in      |
| Body (60–75ch measure,          |   ( ) Sidewalk Damage             |    supported language?|
| 1.6 line-height, plain neutral  |   (•) Streetlight Outage          | 2. One main request?  |
| card with no badges/tints)      |       Fixed pole lamp; traffic    | 3. Check sibling rule.|
|                                 |       lights -> Traffic Signal    | --------------------- |
| Attachments: none               |   ( ) Traffic Signal Malfunction  | Streetlight Outage    |
|                                 |   ...                             | Definition: ...       |
| [v] Reviewer note (optional)    | > 2. Sanitation & Waste (7)       | Label this: ...       |
|   [ textarea - hidden unless    | > 3. Water, Sewer & Utilities (7) | Do NOT label this:    |
|     expanded or exit requires ] | > 4. Parks, Trees & Space (7)     |   -> Traffic Signal   |
|                                 | > 5. Housing, Code & Safety (7)   | [Flag unclear rule]   |
|                                 | > 6. Licensing & Civic Svcs (7)   |                       |
|                                 | --------------------------------- |                       |
|                                 | Cannot classify (Exits) [E]       |                       |
|                                 | [Skip / Unclear] [Corrupted/Blank]|                       |
|                                 | [Non-supported lang] [Flag gap]   |                       |
+---------------------------------+-----------------------------------+-----------------------+
| #311-48219 saved: Pothole / Roadway Damage · [Undo (U)]    [Save draft (S)] [Submit Ctrl+↵] |
+---------------------------------------------------------------------------------------------+
```

* **Top utility bar (`52px`):** Queue identity, concrete counts (`142 / 280 reviewed · 3 drafts · 135 left`), clickable `3 drafts` filter pill, thin segmented progress rail (milestone ticks at `70`, `140`, `210`, `280`), shortcut status indicator with `Single-key: On / Off` toggle, `? Keys` modal trigger, `Pause (P)` break toggle, and `Defs (D)` drawer toggle.
* **Ticket Context pane (`~42%`):** Identical neutral card chrome on every ticket. Plain metadata row (`ticket ID`, `channel`, `ward/district`, `received timestamp`). Constrained `60–75ch` reading measure with `1.6` line height. Attachments rendered inline as neutral filename chips. Optional `Reviewer note` stays collapsed on normal tickets so reviewers are not pressured to type prose on straightforward items.
* **Classification & Exits pane (`~34%`):** Explicitly states `Select 1 primary class` in the header. Houses the sticky type-ahead search bar, 6 collapsible category groups (max 2 levels deep), and—below a visual divider and whitespace gap—the separated **Operational Exits** row.
* **Inline Definition Drawer (`~24%`):** Docked persistent side column at `≥1280px` (user-collapsible with `D`, state remembered). Below `1280px`, opens as a right slide-over panel without pushing ticket text horizontally.
* **Bottom sticky action bar (`56px`):** Reserves a fixed left slot for the Undo cue (or `"Shortcuts paused while typing"` notice) so appearing/disappearing Undo notices never shift the ticket body. Right side pairs `Save draft (S)` with the primary submit button (`Submit classification` or `Log exit: <Exit Name>` when an exit is selected).

---

### 2. Grouped Taxonomy & Search Behavior

#### Shallow 6-family grouping (illustrative mapping for 42 classes)
Group Bluebell's exact 42 class IDs into 6 logical civic families (max 2 levels: Group → Class) rather than one flat alphabetical scroll:

| Key | Family | Illustrative classes (replace with Bluebell's exact IDs) | Count |
| :-: | :--- | :--- | :-: |
| `1` | Street & Mobility | Pothole / Roadway Damage, Sidewalk Damage / Trip Hazard, Streetlight Outage, Traffic Signal Malfunction, Signage Missing or Damaged, Parking / Abandoned Vehicle, Bike Lane / Curbing Obstruction | 7 |
| `2` | Sanitation & Waste | Missed Trash Pickup, Missed Recycling Pickup, Bulky Item Pickup Request, Illegal Dumping / Debris, Overflowing Public Bin, Hazardous Waste Inquiry, Dead Animal Removal | 7 |
| `3` | Water, Sewer & Utilities | Water Main / Service Leak, Low Water Pressure / Quality, Sewer Backup / Odor, Storm Drain Clog / Flooding, Hydrant Leak or Damage, Billing / Meter Issue, Downed Utility Line Referral | 7 |
| `4` | Parks, Trees & Public Space | Fallen Tree / Limb, Tree Pruning / Hazard, Park Maintenance / Turf, Playground Equipment Defect, Graffiti on Public Property, Snow / Ice Clearance, Public Restroom / Facility | 7 |
| `5` | Housing, Code & Safety | Noise Complaint, Rental Habitability, Overgrown Lot / Weeds, Pest / Rodent Infestation, Construction / Permit Violation, Unsafe Structure, Animal Control / Loose Pet | 7 |
| `6` | Licensing, Records & Civic Services | Business / Vendor License, Parking Permit / Residential Pass, Public Records Request, Zoning / Parcel Question, Election / Voter Info, Tax / Fee Payment Help, **General Inquiry** | 7 |

* **Default expansion state:** Start each fresh ticket with all 6 group headers visible (showing counts and active selection dot when a child is picked) so the whole taxonomy scans in one glance without scrolling. Remember whether reviewers prefer compact-collapsed groups or last-expanded groups.
* **Radio semantics:** Single-select radio buttons inside groups; selecting a class in one group automatically clears any prior selection elsewhere and marks that group header with a tiny selected-class indicator pill when collapsed.
* **Inline sibling boundary hints:** Place a single calm helper line directly beneath commonly confused siblings (always visible when that row is focused or selected, compact muted text otherwise):
  * *Streetlight Outage* vs *Traffic Signal Malfunction* — `"Pole lamp lighting roadway; intersection/crosswalk lights go to Traffic Signal."`
  * *Missed Trash Pickup* vs *Illegal Dumping / Debris* — `"Scheduled bin left behind vs unscheduled pile dumped on public/vacant land."`
  * *Sidewalk Damage* vs *Pothole / Roadway Damage* — `"Pedestrian walkway/curb ramp vs vehicle travel lane."`
  * *General Inquiry* — `"Valid, readable civic question fitting no department class — never blank, garbled, or unsupported language."`

#### Type-ahead search behavior
* **Activation:** `/` focuses search from anywhere outside text inputs; clicking the field works normally.
* **Matching scope:** Instant substring + token match across class display name, resident-facing synonyms/aliases (e.g., `"lamp post"` → *Streetlight Outage*, `"trash"` → *Missed Trash Pickup*), parent group name, and short definition keywords. Rank exact/prefix class-name matches above alias and definition matches.
* **Flat filtered result view:** While a query is non-empty, collapse empty groups and show matching rows with their parent family tag (e.g., `Street & Mobility · Streetlight Outage`) and bolded matched text. Automatically highlight the top match so `↓` + `Enter` commits rapidly.
* **Zero-results state:** Never fall back to `General Inquiry`. Display: `"No class matches '<query>'."` with two quiet actions: `Clear search (Esc)` and `Flag guideline gap (uses '<query>' in note)`.
* **Clear & reset rules:** `Esc` clears the query and returns to the grouped list (preserving any selected class). Submitting a ticket resets the search field cleanly for the next record.

---

### 3. Inline Definition Drawer

Replaces vanishing hover tooltips entirely—nothing is hidden behind mouse hover alone.

* **Reachability & persistence:** Open by default at `≥1280px`; toggle anytime via mouse or `D`. When open, moving cursor away never closes or clears it.
* **Focus- and selection-synced:** Updates automatically when a class row receives keyboard highlight (`↑`/`↓`), pointer click, or radio selection—plus a small clickable `i` icon on each row so reviewers can inspect a sibling *without* changing their selected radio answer.
* **Structure for mid-shift lookup:**
  1. **Header + version stamp:** `Taxonomy v2.4 · Updated YYYY-MM-DD` (visually flags when a rule changed since the last shift) + close button (`D`).
  2. **Quick decision checklist (pinned compact top card):**
     * Readable and in a supported language? *(No → Operational Exits)*
     * Single primary request? *(If multiple, pick primary resident action)*
     * Checked the sibling boundary rule?
  3. **Active class card (synced live):**
     * Exact class name, parent family, and internal code.
     * 1–2 sentence observable definition (no vague circular wording).
     * **`Label this:`** 1–2 short realistic ticket snippets.
     * **`Do not label this:`** 1–2 short counter-examples, each with a clickable link jumping directly to the contrasting sibling class (e.g., `-> Traffic Signal Malfunction`).
  4. **Rule search / browse:** Switching a compact toggle (`Selected class` | `All rules`) lets reviewers read rules without altering their ticket choice or leaving the screen.
  5. **Direct escalation link:** `Flag unclear rule` button opens the `Flag guideline gap` exit with the current `guideline_version` and displayed class ID pre-attached to the rationale draft.

---

### 4. Guarded Keyboard-Shortcut Grammar

Because 42 classes cannot safely map to bare `1`–`9` keys without inviting constant mis-keys, single numeric keys jump to the **6 category families**, keeping the grammar small, learnable, and conflict-free. *(Alternative choice if ticket logs show a handful of classes dominate volume: reassign `1`–`4` to those top pinned classes and use `Shift+1`–`6` or search for groups.)*

| Key | Action | Behavior & safety note |
| :--- | :--- | :--- |
| `/` | Focus taxonomy search | Works when shortcuts are active |
| `1`–`6` | Jump to category family | Expands group `1`–`6` and highlights its first class; never submits |
| `↑` / `↓` (or `J` / `K`) | Move class highlight | Moves through visible/filtered classes and updates the definition drawer |
| `Space` | Toggle highlighted radio | Selects the highlighted class without submitting |
| `Enter` *(in search)* | Pick highlighted result | Selects highlighted filtered match, clears focus from search; never submits |
| `Ctrl+Enter` / `Cmd+Enter` | Submit ticket | Submits active class or selected exit; suppressed on `event.repeat` |
| `S` | Save draft | Saves partial selection/note locally and on server without finalizing |
| `D` | Toggle definition drawer | Opens/collapses inline rules drawer |
| `E` | Focus Operational Exits | Moves focus to the exits row; requires explicit exit choice + confirm |
| `U` | Undo last saved ticket | Reverts the immediately preceding saved record (ignored inside text inputs so browser native `Ctrl/Cmd+Z` keeps working for typing) |
| `P` | Pause / break screen | Opens calm paused state preserving draft |
| `Esc` | Layered cancel | Closes modal → clears search query → blurs focused input (resuming shortcuts) |
| `?` | Shortcut legend | Opens/closes compact reference dialog |

#### Mandatory listener guards
* **Input & modal exclusion:** Ignore bare single-key shortcuts whenever `document.activeElement` is `<input>`, `<textarea>`, `<select>`, `[contenteditable="true"]`, or inside an open dialog/modal (except `Esc` to dismiss/blur).
* **IME composition guard:** Ignore all shortcut triggers when `event.isComposing === true` or `event.keyCode === 229`, protecting multilingual search queries and typed rationales.
* **Repeat suppression:** Ignore `event.repeat === true` on `Ctrl/Cmd+Enter` (submit), `S` (draft), `U` (undo), and exit confirmation so holding a key cannot overwrite consecutive tickets.
* **Visible status & kill switch:** Display `"Shortcuts active"` or `"Shortcuts paused while typing"` in the top bar (and reserved action-bar slot during typing), plus a persistent `Single-key shortcuts: On / Off` toggle persisted per reviewer account.

---

### 5. Non-Class Exit Separation

`General Inquiry` is reserved strictly for valid, readable, supported-language civic questions with no dedicated class. Blank, garbled, unsupported-language, and ambiguous-rule tickets leave the taxonomy through a **visually separated Operational Exits band** below the 42-class list (muted neutral border, clear spacing gap, heading `Cannot classify — Operational exits`).

| Exit control | When to use | Sub-reason chips / rationale rule | Export `record_status` | Downstream handling |
| :--- | :--- | :--- | :--- | :--- |
| `Skip / Unclear` | Valid ticket; reviewer lacks confidence or needs another pair of eyes | Short optional note or chip (`Ambiguous`, `Needs context`, `Verify dept`) | `skipped_unclear` | Re-queued for second reviewer / senior pass; excluded from single-pass labels |
| `Corrupted / Blank` | Empty text, mojibake/encoding break, truncated body, missing required attachment | Optional chip (`Blank`, `Garbled`, `Truncated`, `Missing attachment`) | `excluded_corrupted` | Excluded from training & eval splits; logged for ingestion debugging |
| `Non-supported language` | Written outside Bluebell 311's supported classification languages | Optional chip (`Detected language` dropdown incl. `Unknown`) | `excluded_unsupported_lang` | Routed to multilingual/translation queue; excluded from supported-language training |
| `Flag guideline gap` | Valid, readable ticket, but rubric rule is missing, contradictory, or overlaps | **Required** concise rationale (auto-attaches `guideline_version` + candidate class IDs if checked) | `guideline_gap_flagged` | Logged to guideline-update backlog; never silently mapped to `General Inquiry` |

* **Mutual exclusivity:** Picking any operational exit automatically clears any selected 42-class radio button and changes the primary button text from `Submit classification` to `Log exit: <Exit Name>`. Selecting a 42-class radio button clears any active exit. Submitting never records both a class and an exit code simultaneously.
* **Rationale discipline:** Keep notes optional on straightforward 42-class decisions—never force multi-sentence rationales on every routine ticket. Require a brief rationale only for `Flag guideline gap` (and keep optional one-tap sub-reason chips for the other three exits).
* **Export schema separation:** Every finalized record exports distinct fields: `ticket_id`, `record_status` (`classified` | `skipped_unclear` | `excluded_corrupted` | `excluded_unsupported_lang` | `guideline_gap_flagged`), `class_id` (`null` on all non-class exits), `exit_subreason`, `rationale`, `guideline_version`, and `include_in_training` (`false` for all exits; `true` only for verified valid classifications).

---

### 6. Draft, Submit & Undo States

```mermaid
stateDiagram-v2
    [*] --> Unreviewed
    Unreviewed --> Dirty : Pick class, exit, or type note
    Dirty --> DraftSaved : Save draft (S) or quiet auto-save
    DraftSaved --> Dirty : Resume & edit
    Dirty --> Submitting : Submit / Log exit (Ctrl/Cmd+Enter)
    DraftSaved --> Submitting : Submit / Log exit
    Submitting --> Submitted : Server revision accepted (Undo active)
    Submitting --> SaveFailed : Network / server error
    SaveFailed --> Dirty : Keep inputs & Retry
    Submitted --> Dirty : Undo (U) restores exact prior state
    Submitted --> [*] : Next ticket submitted (previous record locked)
```

| State | Visual cue on screen | Queue & data behavior |
| :--- | :--- | :--- |
| **Unreviewed** | Nothing checked; `Submit` disabled | Not counted in reviewed total |
| **Dirty / In-progress** | Subtle `"Unsaved changes"` dot next to Submit | Local storage auto-saves debounced edits so tab refresh never drops work |
| **Draft saved** | `"Draft saved · HH:MM"` badge; appears in header `3 drafts` pill | Server stores partial draft (class/exit + note) without finalizing or incrementing `142 / 280`; reviewer can pause or move to next ticket safely |
| **Submitting** | Button disabled with `"Saving…"` indicator | Locks out double-click and `event.repeat`; holds payload locally until ack |
| **Submitted (Undo active)** | Queue advances to next ticket; reserved left slot in sticky footer reads: `"#311-48219 saved as Pothole / Roadway Damage · Undo (U)"` | Server records a **reversible revision entry** (never destructive overwrite). Cue stays visible until the next ticket is submitted (or shift ends / user dismisses), giving calm recovery without a stressful blink timer |
| **Restored via Undo** | Returns directly to `#311-48219` in `Dirty` state with exact class/exit, sub-reason chip, and note restored | Progress counter decrements cleanly (`142 / 280` → `141 / 280`); the ticket you briefly saw stays untouched at the head of the remaining queue; audit trail logs the revert |
| **Save failed / Offline** | Non-blocking error bar above sticky footer with `Retry` and `Keep as draft` | Never advances, never wipes selection or note |
| **Shift-end with open drafts** | Calm confirmation dialog if `drafts > 0`: `"3 saved drafts remain unfinished"` | Options: `Review drafts` (opens filtered draft list) or `Release drafts to queue` |

---

### 7. Blind Calibration-Item Hygiene

Removing the visible `QA Probe` pill fixes only the loudest leak; reviewers spot secondary tells within a shift if the surrounding data or behavior differs.

* **Strip every client-visible label and code tell:**
  * Remove `QA Probe` pill, CSS classes, `data-qa` / `aria-label` attributes, hover titles, and DOM comments.
  * Never send `is_benchmark`, `expected_class`, `gold_label`, or `qa_cohort` in the API response delivered to the reviewer's browser. Hold benchmark flags exclusively server-side.
* **Match metadata and timing:**
  * Use identical ticket-ID formatting, realistic current timestamps, normal channel/ward fields, and normal attachment layouts (never synthetic IDs like `GOLD-004`, backdated timestamps, or stripped sender metadata).
  * Match API latency and payload shape (serve calibration items through the same endpoint/cache path as ordinary tickets so instant renders do not expose them).
* **Full interaction parity:**
  * Identical draft saving, Undo, inline definition drawer, shortcut behavior, and Operational Exits. Reviewers must be able to flag a poorly written calibration ticket as `Flag guideline gap` or `Corrupted / Blank` just like live mail—which surfaces broken gold items.
* **No live mid-shift reveals:**
  * Do **not** flash `"Correct"` / `"Missed QA check"` messages or reveal gold labels after submit during the 280-ticket shift. Instant reveals teach surface patterns and turn labeling into test-taking.
  * Surface calibration results calmly in a **separate post-shift or scheduled review view**, pairing the ticket, the reviewer's choice, the reference class, and the cited guideline rule passage.
* **Coaching & root-cause separation:**
  * Frame calibration items as guideline alignment and calm coaching, not punitive scoring. When several reviewers miss the same calibration item, route that ticket to `Guideline gap` / gold-label audit rather than attributing it solely to reviewer error.
  * If Bluebell also runs dual-blind overlap tickets or disagreement adjudication, hide peer selections/identities until both submit independently; in adjudication, display `Annotator 1` / `Annotator 2` in randomized order with equal card chrome, non-color `Match` / `Disagree` badges, an unselected neutral final-verdict form, and a separate root-cause selector (`Guideline gap`, `Reviewer slip`, `Damaged/out-of-scope source`).
* **Export isolation:** Attach `is_benchmark: true` and `benchmark_set_id` only in server-side exports so calibration records stay out of live training splits (unless explicitly promoted as curated seed rows) and distinct from live resident volume metrics.

---

### 8. Shift Pacing (280 Tickets)

* **Concrete counts over bare percentages:** Replace the tiny percentage bar with `142 / 280 reviewed · 3 drafts · 135 left` beside a calm, thin muted progress bar. Separate finalized counts from drafts clearly so reviewers never think saved drafts are finished.
* **Block milestones across 280 tickets:** Divide the shift bar with subtle vertical tick marks into **4 equal blocks of 70 tickets** (`70 · 140 · 210 · 280`). *(Adjustable plain-prose alternative: 5 blocks of 56 tickets if Bluebell prefers shorter intervals.)*
* **Gentle, non-blocking break cue:** Upon completing tickets `70`, `140`, and `210`, show a calm inline banner at the top of the workspace (never a modal trap that blocks clicking or imposes a forced timer):
  * `"Block 2 of 4 complete (140 / 280). Good stopping point for a break — your queue and drafts stay saved."`
  * Two quiet actions: `Take a break` and `Keep going`.
  * Break length follows Bluebell's shift policy; the UI does not nag or scold.
* **Paused / Break view (`Pause (P)` or `Take a break`):** Replaces the live ticket canvas with a calm neutral screen hiding ticket content, showing current shift progress (`140 / 280`), open draft count (`3 drafts saved`), and a single `Resume queue` button. Also accessible manually anytime mid-block.
* **Anti-rushing guardrails:** Exclude per-ticket countdown timers, raw clicks-per-minute counters, gamified streaks, speed leaderboards, and red `"behind pace"` alerts—all of which push careless guessing on ambiguous 311 requests.
* **Shift-complete summary (`280 / 280`):** Show a calm breakdown separating finalized `Valid classifications`, `Operational exits logged` (grouped by the 4 exit types), and any remaining `Saved drafts` so reviewers close cleanly with accurate counts.

---

### Problem-to-Fix Summary

| Current issue | Resolution |
| :--- | :--- |
| Flat 42-class alphabetical list | 6 shallow families (max 2 levels) + instant alias/rule search + sibling boundary hints |
| Vanishing hover tooltips | Persistent/collapsible inline definition drawer with version stamp and Do/Don't examples |
| Bad tickets polluting `General Inquiry` | Separated Operational Exits band with 4 export codes and `include_in_training: false` |
| Instant overwrite, no draft or Undo | Explicit/auto-saved drafts + submit lock + persistent server-backed Undo slot |
| Visible `QA Probe` pill | Blind UI/DOM/API/timing parity, no mid-shift reveals, post-shift coaching view, export isolation |
| Tiny `%` bar, no breaks over 280 tickets | Concrete counts, 4 quiet 70-ticket milestones, dismissible break cues, manual Pause view |
