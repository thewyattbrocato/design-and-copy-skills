Below is the complete redesign specification for the **Bluebell Municipal 311** classification triage screen (42 classes, 280 tickets/shift).

---

## 1. Complete Screen Structure

Target desktop-first **3-pane, fixed-viewport shell** (minimum `1280×720`, tuned for `1440×900+`). There is no outer page scroll—each pane scrolls independently, while the header and action footer stay anchored.

```text
+------------------------------------------------------------------------------------------------------+
| Bluebell 311 · #311-884120     [■][■][◐][ ][ ][ ][ ]  Block 3/7 · 18/40 · Next break ~24m   Saved 2s |
|                                                                           [Recent(10)] [Pause] [?]   |
+----------------------------------+----------------------------------+--------------------------------+
| TICKET EVIDENCE  (~38% / >=420px)| TAXONOMY & DECISION (~36%/>=380) | DEFINITION DRAWER (~26%/>=300) |
|                                  |                                  | (Open & pinned by default)     |
| Ch: Web Form · Dec 28, 14:22     | [Filter name, synonym, code  /]  | ST-01 · Pothole & Asphalt [L]  |
| District: Ward 4                 | [ST][SW][UT][PK][PT][CA][CS]     | Streets & Roads · v3.2    [C]  |
| -------------------------------- | -------------------------------- | ------------------------------ |
| Subject: Deep hole on Elm St     | v ST · Streets & Roads (7)       | Core Definition                |
|                                  |   (o) ST-01 Pothole & Asphalt    | Paved roadway surface crater,  |
| "There's a tire-busting pothole  |   ( ) ST-02 Sidewalk Damage      | sinkage, or broken asphalt...  |
|  right in front of 412 Elm by    |   ...                            |                                |
|  the bus stop. Almost lost my    | > SW · Sanitation & Waste (6)    | Use When                       |
|  hubcap this morning."           | > UT · Water & Utilities (6)     | • Vehicle-bearing road surface |
|                                  | ...                              | • Public right-of-way          |
| [Attachments (0)] [Thread (1)]   | -------------------------------- |                                |
|                                  | NON-CLASS EXITS (no ML training) | Do NOT Use When                |
| > Internal note (optional)       |   ( ) EX-01 Blank / No Content   | • Footpath → ST-02 Sidewalk    |
|                                  |   ( ) EX-02 Garbled / Unreadable | • Open drain → UT-03 Sewer     |
|                                  |   ( ) EX-03 Unsupported Language | • Blank text → EX-01 Exit      |
|                                  |   ( ) EX-04 Spam / Test / Bot    |                                |
|                                  |   ( ) EX-05 Duplicate Ticket     | Examples (+ / -)               |
|                                  |   ( ) EX-06 Safety / Emergency   | • + "Huge crater on 3rd Ave"   |
|                                  |   [Defer to Adjudicator...]      | • - "Cracked walkway" → ST-02  |
|                                  |                                  |                                |
|                                  |                                  | Aliases: crater, chuckhole     |
|                                  |                                  | [Flag ambiguous definition]    |
+----------------------------------+----------------------------------+--------------------------------+
| Draft: ST-01 Pothole & Asphalt   |  [Toast: Submitted #311-884119 -> SW-01 · Undo (Mod+Z) · 10s]     |
| Saved · 14:23:08                 |  [Clear (Alt+Shift+X)]           [Classify as ST-01 & Next (Mod+⏎)] |
+----------------------------------+-------------------------------------------------------------------+
```

**Responsive & layout rules:**
- **Top header (`48px`):** Opaque ticket ID only (no status/source pills), segmented 7-block pacing bar, sync indicator, `Recent (10)` popover, `Pause` (`Alt+P`), `? Shortcuts`, and settings menu (density, font size `14–18px`, high contrast, single-key shortcut toggle).
- **Left pane (Ticket Evidence, read-only):** Normalized metadata strip, selectable ticket body, tabs for attachments/transcripts/threads, and a collapsed optional `Internal note` field (distinct from exit reasons).
- **Center pane (Taxonomy & Decision):** Sticky search bar + domain jump pills, mutually exclusive single-select **radio** list for the 42 classes, and a physically separated **Non-Class Exits** zone pinned above the footer (never scrolled out of reach inside an accordion).
- **Right pane (Inline Definition Drawer):** Open and pinned by default on `>=1280px`. Below `1200px`, converts to a toggleable slide-over drawer (`D`) that never covers the bottom Submit bar.
- **Bottom footer (`56px`):** Displays active decision summary, draft sync timestamp, floating post-submit Undo toast, and a dynamic primary button whose label/color always matches the decision (`Classify as <code> & Next` vs `Record Exit (<EX-##>) & Next` vs crimson `Escalate Safety Issue`).

---

## 2. Grouped Taxonomy & Search Behavior

### Reference 42-Class Grouping (7 Domains)
Replace the flat alphabetical checklist with **7 semantic domains** of 5–7 classes each (`7 + 6 + 6 + 6 + 6 + 6 + 5 = 42`), using stable `DOMAIN-##` codes and muted, colorblind-safe badges (code + shape/icon + tint—never color alone). *(Map Bluebell's canonical class names onto these slots while keeping 5–7 items per group.)*

| Domain (Chord) | Count | Classes |
| :--- | :---: | :--- |
| **Streets, Roads & Sidewalks** (`G 1` · `ST`) | 7 | `ST-01` Pothole & Asphalt Defect · `ST-02` Sidewalk Damage & Trip Hazard · `ST-03` Streetlight Outage / Flicker · `ST-04` Traffic Signal & Crosswalk Fault · `ST-05` Street Sign Missing / Damaged · `ST-06` Road Debris / Obstruction / Snow & Ice · `ST-07` Street Sweeping & Curb Cleaning |
| **Sanitation & Waste** (`G 2` · `SW`) | 6 | `SW-01` Missed Residential Trash Pickup · `SW-02` Missed Recycling / Compost Pickup · `SW-03` Illegal Dumping & Bulk Debris · `SW-04` Bulky-Item / Special Pickup Request · `SW-05` Overflowing Public Trash Bin · `SW-06` Damaged / Replacement Cart or Bin |
| **Water, Sewer & Utilities** (`G 3` · `UT`) | 6 | `UT-01` Water Main Break / Active Street Leak · `UT-02` Low Water Pressure or Discoloration · `UT-03` Sewer Backup / Storm Drain Clog · `UT-04` Hydrant Leak / Damage / Tampering · `UT-05` Water Meter / Utility Billing Dispute · `UT-06` Downed Utility Line / Street Flooding |
| **Parks, Trees & Environment** (`G 4` · `PK`) | 6 | `PK-01` Fallen or Hazardous Street Tree · `PK-02` Tree Pruning / Stump Removal · `PK-03` Park Equipment / Playground Damage · `PK-04` Park Trail / Restroom Maintenance · `PK-05` Overgrown Weeds / Tall Grass (Public) · `PK-06` Air, Odor, or Runoff Pollution Report |
| **Parking, Vehicles & Transit** (`G 5` · `PT`) | 6 | `PT-01` Abandoned or Inoperable Vehicle · `PT-02` Illegal Parking / Blocking Driveway · `PT-03` Parking Meter / Pay-Station Fault · `PT-04` Residential Permit / Parking Citation · `PT-05` Bus Stop Shelter / Transit Signage · `PT-06` Speeding / Traffic Calming Request |
| **Code, Buildings & Animals** (`G 6` · `CA`) | 6 | `CA-01` Building Code / Unsafe Structure · `CA-02` Noise Complaint (Non-Emergency) · `CA-03` Graffiti & Vandalism · `CA-04` Rodent / Vector / Pest Infestation · `CA-05` Stray, Loose, or Injured Animal · `CA-06` Short-Term Rental / Zoning Violation |
| **Permits, Civic Services & General** (`G 7` · `CS`) | 5 | `CS-01` Business / Construction Permit Status · `CS-02` Event / Right-of-Way Permit Request · `CS-03` Tax, Fee, or Fine Payment Question · `CS-04` Public Records / FOIA Request · `CS-05` General Inquiry *(valid, legible, supported-language, unmapped only)* |

### Scan & View Mechanics
- **Single-select radio semantics:** Enforces one primary label per ticket (mutually exclusive with Non-Class Exits). If Bluebell also collects secondary tags, place them in a separate collapsed `Optional secondary tag` field so primary radio clarity stays intact.
- **Two persisted view modes:**
  1. **Compact Grouped List (default):** All 7 groups expanded at ~`32px`/row under sticky domain headers, paired with a top jump-pill rail (`ST · SW · UT · PK · PT · CA · CS`) for 1-click navigation without extra expansion clicks.
  2. **Accordion Focus Mode:** Only the active/selected group expands (best for `1280×720` or onboarding).
- **Ticket transition hygiene:** Search input **always clears** on advancing to the next ticket to prevent stale filters from hiding valid classes.

### Search & Ranking Behavior
Client-side instant filter (`<10 ms`, deterministic—**never** ML-personalized or ticket-text-aware so calibration remains blind).

1. **Match ranking tiers:**
   1. Exact code (`ST-01`, `st01`)
   2. Exact / prefix class name (`pothole` → `ST-01`)
   3. Word-boundary resident synonyms/aliases (`totter`, `bin`, `cart` → `SW-06`; `chuckhole` → `ST-01`; `drain`, `clog` → `UT-03`)
   4. Fuzzy typo match (Damerau-Levenshtein distance `≤ 1` for 4–6 chars, `≤ 2` for `≥ 7` chars)
   5. Definition / example / exclusion text match (grouped under a lower divider: `Matches in definition`)
2. **Scoped prefix:** Typing `sw:` or `sw ` restricts results to Sanitation & Waste.
3. **Explainable matches:** Highlight the matched substring; show faint `alias: "totter"` chips when matched by synonym, or the matched line snippet when matched by definition.
4. **Layout switching:** Empty query keeps canonical 7-group order (muscle memory). Active query switches to a flat ranked list keeping each row's `[CODE]` and domain chip visible, pre-highlighting result `#1`.
5. **Non-class exit matches:** Queries like `blank`, `garbled`, `spanish`, `duplicate`, `spam`, or `general` surface matching exits in a visually separated bottom group titled `Non-Class Exits (excluded from training)`—never interleaved inside ranked taxonomy results.
6. **Zero-results state:** Displays `No class matches "<query>"`, offers `Clear search [Esc]`, and reminds the reviewer: *"If blank, unreadable, or unsupported language, pick a Non-Class Exit below—do not file under General Inquiry."*

---

## 3. Inline Definition Drawer

Replaces disappearing hover tooltips with a persistent, keyboard-navigable reference pane.

- **Persistence model (no mouse-leave vanish):**
  - Displays whichever item is currently **focused** (`PREVIEWING` badge—updated via arrow keys, clicking the row's `ⓘ` inspect icon, or hovering for a **250 ms intent dwell**) or **selected** (`SELECTED` badge).
  - Moving the cursor away into the ticket body **never** closes or clears the drawer.
  - **Lock (`L`):** Freezes the current card while scanning other classes or re-reading the ticket.
  - **Compare A vs B (`C`):** Splits the drawer to display two candidates side by side (stacked on narrow panes), prioritizing **boundary differentiators** (e.g., `ST-01 Pothole` vs `ST-02 Sidewalk`, `SW-03 Illegal Dumping` vs `SW-04 Bulky Pickup`, `UT-01 Main Break` vs `UT-03 Storm Drain` vs `UT-06 Flooding`).
- **Card anatomy (scannable in ~3–4 seconds):**
  1. **Header:** `[CODE]`, title, domain chip, taxonomy version badge (e.g., `v3.2 · updated 14d ago` with a subtle `Updated` dot for recent policy changes), `Lock [L]`, and `Compare [C]`.
  2. **Core definition:** 1–2 plain-language sentences, never truncated.
  3. **Use When (Inclusions):** 2–4 concise bullets.
  4. **Do NOT Use When (Exclusions):** 2–4 bullets with clickable jump links that **preview** the alternative class or Non-Class Exit without overwriting the active draft selection.
  5. **Examples:** 2 positive + 1 boundary counter-example (synthetic/retired snippets only—never pulled from live or gold pools).
  6. **Resident phrases / aliases:** Mirrors the active search synonyms.
  7. **Steward feedback:** `Flag ambiguous definition` opens a 1-line note tied to `(ticket_id, class_code)` and submits asynchronously to the taxonomy steward inbox without interrupting triage.
- **Same drawer for Non-Class Exits:** Focusing `EX-01`–`EX-06` shows its exact policy rules (including the supported-language allowlist for `EX-03` and escalation criteria for `EX-06`).
- **Initial empty state:** Before focusing any row, displays active taxonomy version, recent policy change highlights (e.g., *"`CS-05` excludes blank/unsupported-language tickets"*), and a 1-click `Top 5 Confusion Pairs` cheat sheet.
- **Accessibility:** Updates announced via `aria-live="polite"` (debounced `250 ms`, reading only code + title + 1-line summary), independently keyboard-scrollable, clean tab order.

---

## 4. Guarded Keyboard-Shortcut Grammar

### Safety Guardrails
1. **Zero bare single-key commits or destructive exits:** Bare `Enter`, `Space`, `Delete`, `Backspace`, `Y`, `N`, or `X` never submit a ticket.
2. **Dwell & repeat guards on Submit (`Mod+Enter`):** Disabled if `event.repeat === true`, within **`600 ms` of loading a new ticket** (prevents accidental double-tap skipping), within **`250 ms` of changing the draft selection**, or while any required exit sub-field is incomplete.
3. **Input-focus suppression:** Inside `<input>` (search), `<textarea>` (note), or `<select>` (language), all letter shortcuts are disabled. Inside those fields, `Mod+Z` performs native **text undo**—never ticket-submit undo.
4. **Two-key prefix chords (`G`, `E`) with timeout HUD:** Pressing `G` or `E` opens a slim inline chord banner (`E + 1–6: EX-01..06 · Esc cancels`) that auto-cancels after **`2.0 s`**.
5. **No hostile browser overrides:** Never hijacks `Mod+F` (in-ticket find), `Mod+C`, `Mod+W`, `Mod+T`, `Mod+R`, or `Mod+N`.
6. **WCAG 2.1.4 compliance:** All bare-letter shortcuts can be toggled off in Settings for speech-input/assistive-tech users.

### Complete Conflict-Free Keymap (`Mod` = `Cmd` on macOS, `Ctrl` on Windows/Linux)

| Scope | Key / Chord | Action | Guard / Behavior |
| :--- | :--- | :--- | :--- |
| Search | `/` | Focus taxonomy filter | Suppressed inside text fields |
| Unwind | `Esc` | Layered cancel | 1. Cancel chord → 2. Close modal → 3. Clear search → 4. Blur input (never clears saved draft) |
| Browse | `J` / `↓`, `K` / `↑` | Move row focus | Previews item in drawer; does **not** select |
| Draft Select | `Space` / `Enter` | Select focused row as draft | Only on focused class/exit row; never submits |
| Search Pick | `Enter` (in search) | Select highlighted result as draft & blur search | Never submits; requires deliberate `Mod+Enter` next |
| Group Chord | `G` then `1`–`7` | Jump to & expand domain `ST`–`CS` | `G` then `A` = Expand all · `G` then `C` = Collapse all |
| Exit Chord | `E` then `1`–`6` | Select Non-Class Exit `EX-01`–`EX-06` | Sets draft only; still requires `Mod+Enter` to commit |
| Drawer | `D` | Toggle Definition Drawer | Persists preference |
| Drawer | `L` | Lock / unlock preview card | Prevents focus changes from replacing card |
| Drawer | `C` | Toggle Compare mode (`A vs B`) | Keeps `A` pinned; arrow to `B` |
| Note | `N` | Expand & focus optional internal note | Suppressed inside text fields |
| Recent | `[` / `]` | Inspect prev / next recent submitted ticket | Within active Undo/revision window only |
| **Commit** | **`Mod+Enter`** | **Submit decision & load next** | Requires valid complete selection + `600 ms` load / `250 ms` edit dwell + non-repeat |
| Draft Sync | `Alt+S` | Force-save draft immediately | Auto-save already runs every `500 ms` |
| Clear | `Alt+Shift+X` | Clear current draft selection | Shows local undo pill |
| **Undo** | **`Mod+Z`** | **Undo last submission** | Suppressed inside text fields; auto-saves current ticket's draft first |
| Pacing | `Alt+P` | Pause queue / PII-mask screen | Flushes draft immediately |
| Help | `?` | Open shortcut cheat-sheet modal | Suppressed inside text fields |

---

## 5. Non-Class Exit Separation

Keeps invalid or unprocessable tickets completely out of `CS-05 General Inquiry` and out of the 42-class training dataset.

### Exit Definitions & Downstream Routing

| Code | Exit Disposition | Criteria | Required Sub-Field | Downstream Route |
| :--- | :--- | :--- | :--- | :--- |
| `EX-01` | **Blank / No Content** | Empty body, whitespace/punctuation/emoji only, or empty attachment | None | Auto-reply asking resident for details |
| `EX-02` | **Garbled / Unreadable** | Mojibake, OCR gibberish, truncated voicemail transcript with zero recoverable topic | Optional checkbox: `Suspected encoding / ASR failure` | Data/ASR engineering QA queue |
| `EX-03` | **Unsupported Language** | Legible text outside Bluebell's supported triage allowlist *(e.g., EN, ES)* | **Language selector** (includes `Unknown / Unsure` so reviewers never guess) | Multilingual / translation vendor routing |
| `EX-04` | **Spam / Test / Bot** | Marketing blast, automated ping, accidental pocket-dial | None | Suppress + periodic audit sample |
| `EX-05` | **Duplicate Ticket** | Resend of an active ticket already in queue | Optional `Original ticket ID` | Link & close without weighting class priors |
| `EX-06` | **Safety / Active Emergency** | Imminent danger, gas leak, live arcing wire, crime/medical emergency | **Confirm escalation banner** | Immediate priority dispatch/supervisor alert |

*Non-terminal routing (separate from exits):* **`Defer to Adjudicator`** (ghost button below exits) handles genuine edge cases (`Uncertain between two classes`, `Taxonomy policy gap`, `Missing/broken attachment`). It writes `status = 'deferred'` and sends the item to a senior reviewer without fabricating either a class label or an exit.

### UI & Data-Pipeline Separation
- **Visual separation:** Pinned divider zone labeled `Non-Class Exits · Excluded from ML Training`, muted warm-slate/amber accent (crimson reserved strictly for `EX-06`), `EX-##` prefix pills instead of domain codes.
- **Mutual exclusivity:** Picking an exit clears any selected class (showing an inline notice: `Cleared ST-01 — one decision per ticket`), and vice versa. Temporarily retain sub-field draft values in memory during the current ticket session so accidental toggles don't wipe a chosen language.
- **`General Inquiry` protection:** `CS-05` carries a permanent inline line in both row and drawer: *"Valid, legible, supported-language requests only—never blank, garbled, or unsupported language."* Purely syntactic cues computed identically from raw text (e.g., `0–2 alphanumeric chars` → neutral badge `No text detected`, or replacement character ``) are safe; never auto-select an answer and never trigger cues using QA metadata.
- **Hard schema contract:**
  - `ticket_disposition`: `'classified' | 'exit' | 'deferred'`
  - Database `CHECK` constraint:
    - `'classified'` ⇒ `class_code IS NOT NULL AND exit_code IS NULL`
    - `'exit'` ⇒ `class_code IS NULL AND exit_code IS NOT NULL`
    - `'deferred'` ⇒ `class_code IS NULL AND exit_code IS NULL`
  - Training export view enforces `WHERE ticket_disposition = 'classified'` plus a CI row assertion rejecting any non-class exit leaking into model datasets.

---

## 6. Draft / Submit / Undo States

Replace destructive overwrites with **auto-saved drafts, an append-only revision ledger, a fast Undo toast, and a bounded recent-edits strip**.

### State Transitions

```text
UNTOUCHED ──(select/note)──> DRAFT_DIRTY ──(500ms debounce / pause / blur)──> DRAFT_SAVED
                                  ^                                                │
                                  │ (edit)                                  (Mod+Enter / Submit)
                                  │                                                v
                       (Undo / reopen) <── COMMIT_WINDOW (12s toast; 5m/last-10) <─┘
                                                  │
                                         (window / block lock)
                                                  v
                                              COMMITTED  (append-only; amendment requires supervisor)

Any write error ──> SYNC_FAILED / OFFLINE (IndexedDB queue, exponential backoff 2→4→8→15→30s)
Version mismatch ─> CONFLICT (side-by-side resolution modal, zero silent overwrite)
```

| State | Persistence & Server Behavior | Reviewer UI Feedback |
| :--- | :--- | :--- |
| **`UNTOUCHED`** | No draft record yet | `No decision yet` · Submit disabled |
| **`DRAFT_DIRTY`** | Immediately mirrored to local `IndexedDB` keyed by `(reviewer_id, ticket_id)` | Amber dot `Saving draft…` |
| **`DRAFT_SAVED`** | `PATCH /tickets/:id/draft` confirmed; survives reload, crash, break, or device switch (cleared from shared workstation on logout) | Subtle check `Draft saved · HH:MM:SS` |
| **`COMMIT_WINDOW`** | Immediately advances to Ticket #B (`rev_1` persisted as provisional in ledger, held from downstream export for e.g. `60 s`); **Layer 1:** `12 s` floating Undo toast (`Submitted #311-884119 → SW-01 · Undo [Mod+Z]`). **Layer 2:** `Recent (last 10)` strip editable for up to `5 min` or until block lock. | Toast countdown + `Recent(N)` counter in header |
| **`EDITING_SUBMITTED`** | Reopening from `Recent` displays amber banner `Revising rev 1 → rev 2 · Audit logged` | Saves new revision referencing `supersedes_revision_id` |
| **`COMMITTED`** | Finalized append-only row (`revision_id`, `ticket_id`, `reviewer_id`, `decision_type`, `class_code`/`exit_code`, `sub_reason`, `note`, `supersedes_revision_id`, `dwell_ms`, `action_source`, `created_at`) | Read-only; further changes require supervisor amendment |
| **`SYNC_FAILED / OFFLINE`** | Queued in `IndexedDB`; auto-retries with backoff (`2, 4, 8, 15, 30 s`) | Persistent badge `Offline · N queued — keep tab open`; pauses crossing block boundary if `>5` unsynced or `>2 min` offline |
| **`CONFLICT`** | Optimistic concurrency via `expected_revision` / lease token detects concurrent edit (e.g., two open tabs) | Modal compares `Your draft` vs `Saved revision` (`Keep mine [new rev]`, `Use saved`, `Defer`) |

### Exact `Undo` Mechanics
1. Pressing `Mod+Z` (outside text inputs) or clicking `Undo` first **auto-saves any dirty draft on the currently open Ticket #B** so zero work is lost.
2. Appends an `undo_reopen` audit event for Ticket #A (removing `rev_1` from training export eligibility—never deleting ledger history).
3. Restores Ticket #A with its previous class/exit/sub-field/note loaded as `DRAFT_DIRTY`, focuses the center pane, and shows `Undid submission for #311-884119 — edit and re-submit`.
4. Decrements the completed block counter by `1` so re-submitting never double-counts the ticket.

---

## 7. Blind Calibration-Item Hygiene

Deleting the faint `QA Probe` pill removes only the obvious leak. Reviewers quickly spot calibration items through metadata, UI quirks, network payloads, or feedback timing. Close every vector:

### 1. Visual, DOM & CSS Parity
- Completely delete the `QA Probe` pill, its CSS rules, conditional wrapper nodes, and any reserved spacing.
- Render gold and live items through the **exact same component tree** with identical DOM structure, class names, margins, channel badges, and attachment viewers.
- Route gold items through the same opaque ID generator (`#311-XXXXXX` random token)—never prefixes (`QA-`, `G-`), never out-of-range sequential numbers (`900001+`).

### 2. Payload, Network & Timing Parity
- Strict **JSON allowlist** on `GET /queue/next`: never ship `is_gold`, `is_calibration`, `qa_probe`, `expected_label`, `source_pool`, `gold_id`, or `batch_type` in responses, GraphQL schemas, HTML `data-*` attributes, WebSocket frames, or client telemetry.
- Serve gold items from the **same endpoint and pre-staged queue table** (never a separate `/qa` fetch visible in DevTools) with normalized response caching so p50/p95 latency matches live items.
- Emit only generic telemetry (`ticket_viewed`, `draft_saved`, `ticket_submitted`) keyed by opaque `queue_item_token`.

### 3. Content & Distribution Parity
- **Timestamp normalization:** Shift displayed timestamps into the current shift's realistic live-ticket arrival curve (no 9-month-old ticket appearing inside today's queue).
- **Channel, length & Exit parity:** Gold pool must match live channel mix, typo patterns, attachment frequency, **and include Non-Class Exit checks** (`EX-01`–`EX-06`) so weird/blank/foreign-language items aren't assumed "never gold."
- **Pool rotation & freshness:** Retire gold items after bounded exposure counts or taxonomy version bumps; continuously replenish with freshly adjudicated decoy items from recent live traffic.

### 4. Behavioral & Workflow Parity
- **Identical controls:** `Draft`, `Save`, `Defer`, `Non-Class Exits`, `Internal Note`, `Flag Ambiguous Definition`, and **`Undo`** work identically on gold items (blocking Undo would immediately out the item!). Score calibration strictly on the **final committed revision** after the Undo/block window closes.
- **No instant feedback inside the live queue:** Never flash `Correct!` / `Mismatch!` after submitting. Put immediate-feedback exercises inside a **separate, explicitly labeled Onboarding / Practice Sandbox** outside the 280-ticket queue.
- **Hint parity:** If any automated suggestion or syntactic banner exists (e.g., `No text detected`), it must run identically from raw text on both live and gold items—never suppress a widget only on gold tickets.
- **Randomized stratified injection:** Embed ~`1–3` blind checks per 40-ticket block (`~3–5%`, or `8–14` per 280-ticket shift) at jittered positions—never fixed slots like `#10, #20, #30` or the first item of a block.
- **Aggregated coaching feedback:** Share calibration agreement and theme-level confusion pairs at shift end or weekly 1:1s using retired/held-out coaching examples—never revealing IDs from the active reusable gold pool.

### 5. Automated CI Leak-Audit Checks
- Schema test asserting `/queue/next` returns only approved allowlisted keys.
- Visual/DOM diff snapshot comparing rendered live vs gold card with identical content stub (zero diff allowed).
- Periodic latency parity alert (flags `>30 ms` median drift between live and gold hydrations).

---

## 8. Shift Pacing (280 Tickets / Shift)

Replace the tiny percentage bar with **7 sustainable 40-ticket blocks** (`7 × 40 = 280`), tuned to an 8-hour (`480 min`) shift at a humane, configurable `~67–75 s/ticket` pace.

### Reference 8-Hour Shift Schedule (`480 min` total)

| Segment | Tickets | Target Active Time | Break Immediately After | Cumulative |
| :--- | :---: | :---: | :--- | :---: |
| Pre-shift huddle / policy diff | — | ~15 min | — | 15 min |
| **Block 1** | 1–40 | 45–50 min | **5-min micro-break** (eyes / stretch) | 65–70 min |
| **Block 2** | 41–80 | 45–50 min | **15-min paid break** | 125–135 min |
| **Block 3** | 81–120 | 45–50 min | **5-min micro-break** | 185–200 min |
| **Block 4** | 121–160 | 45–50 min | **30-min meal break** *(statutorily configurable)* | 260–280 min |
| **Block 5** | 161–200 | 45–50 min | **15-min paid break** | 320–345 min |
| **Block 6** | 201–240 | 45–50 min | **5-min micro-break** | 380–410 min |
| **Block 7** | 241–280 | 45–50 min | Wrap-up & buffer (**40–75 min** incl. huddle margin) | **480 min** |

*Totals:* `315–350 min` active triage + `75 min` scheduled breaks (`5 + 15 + 5 + 30 + 15 + 5`) + `55–90 min` huddle/wrap-up/escalation buffer = **`480 min`**.

### Pacing UI & Break Mechanics
- **Header Segmented Block Track:** 7 rounded segments with proportional inner fill on the current block, break-duration dots between segments, and calm copy: `Block 3 of 7 · 18 / 40 (98 / 280)` + secondary hint `Next break in ~22 tickets (~24 min)`. No red countdowns or `"BEHIND TARGET"` alarms; optional **Focus Mode** toggle hides global `98/280`, showing only `18/40` and the next break cue.
- **Dual break trigger (whichever hits first):** Completing ticket `#40` of the block **OR** `50–55 continuous active minutes` without a break (protects reviewers on dense, slow ticket mixes). Always triggers *after* submitting—never mid-ticket.
- **Inter-Block Pause Screen:** Replaces the ticket pane with:
  - Neutral operational receipt (`40 triaged · 34 classified · 4 exits · 2 deferred`—**zero** gold/accuracy/speed-shaming metrics).
  - Quick `Undo / Review recent` strip before the block's undo grace window seals.
  - Non-alarming break timer ring (e.g., `5:00` eye-rest prompt or `30:00` meal break).
  - `Start Break Timer` (primary) and `Snooze 10 tickets` (secondary, max **1 snooze** for non-statutory breaks; meal/rest breaks can be hard-enforced when required by municipal labor policy).
- **Manual Pause (`Alt+P`):** Available anytime; flushes draft immediately, pauses active-time pacing clock (so restroom/supervisor questions never skew pace stats), and **blurs/masks ticket text** to protect resident PII on office monitors.
- **Supportive fatigue cues (private, non-punitive):** After `>55 min` continuous work, sustained rapid-clicking (`<4 s` median dwell), or prolonged stall (`>4 min`), display a gentle post-submit prompt: *"Looks like a long stretch—take a 5-min reset?"* Never notifies supervisors or reveals calibration status.
- **End-of-Shift Wrap-Up (after Ticket 280):** Shows totals (classified / exits / deferred / ambiguity flags raised / breaks taken), blocks logout confirmation if offline items remain unsynced, keeps blind calibration out of the live screen, and makes overflow tickets strictly opt-in behind a fresh break.

---

## Traceability Summary

| Original Problem | Addressed By |
| :--- | :--- |
| Flat 42-class alphabetical checklist | 7 semantic domains (`ST`, `SW`, `UT`, `PK`, `PT`, `CA`, `CS`), jump pills, radio semantics, deterministic alias/code/typo search (§2) |
| Disappearing hover tooltips | Persistent docked Inline Definition Drawer, 250 ms dwell focus, `Lock [L]`, `Compare [C]`, inclusions/exclusions/examples (§3) |
| Blank/garbled/foreign tickets forced into `General Inquiry` | Separate `EX-01`–`EX-06` Exit Zone, `Defer` adjudication path, narrowed `CS-05`, DB `CHECK` constraint excluding exits from ML export (§5) |
| Immediate Submit overwrite, no draft or Undo | `500 ms` server + `IndexedDB` draft auto-save, append-only revision ledger, `12 s` Undo toast + `5 min`/`last-10` edits, offline queue & conflict modal (§6) |
| Visible `QA Probe` pill in card header | Full blind parity across DOM/CSS, JSON allowlist, opaque IDs, timestamps, exit mix, latency, Undo, delayed feedback, and CI leak audit (§7) |
| Tiny % bar and no break pacing across 280 tickets | `7 × 40` block track, `75 min` scheduled breaks, dual ticket/time trigger, PII-masking manual pause, non-punitive fatigue cues, wrap-up screen (§8) |
