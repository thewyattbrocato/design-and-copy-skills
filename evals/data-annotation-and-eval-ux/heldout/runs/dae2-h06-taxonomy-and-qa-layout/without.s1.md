Below is a complete redesign specification for the **Bluebell Municipal 311** triage workspace (42 classes, 280 tickets/shift), structured so design, frontend, and ML ops can implement directly from it.

---

### 1. Complete Screen Structure

Baseline target: **1440×900 desktop** (zero page-level scrolling; each column scrolls independently). Every live and calibration ticket renders through the exact same layout tree.

```text
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│ [TOP BAR · 48px · fixed]                                                                        │
│ Bluebell 311 · Request Triage  │  [■■■□] [□□□□] [□□□□] [□□□□]  Block 1: 52/70 · (52/280 shift) │
│ Sync: Online ●  │  Break in ~24m  │  [Shift+B Pause/Break]  [h History]  [? Keys]  [Zen ○]     │
├─────────────────────────────────┬─────────────────────────────────┬─────────────────────────────┤
│ [LEFT · 36% · Ticket Canvas]    │ [CENTER · 39% · Classification] │ [RIGHT · 25% · Definition]  │
│                                 │                                 │                             │
│ #311-84210   Web · 2h ago       │ [/] Search class, alias, code…  │ ST-4 · Sidewalk / Curb      │
│ Ward 4 · Elm & 7th Ave          │ Match: exact · alias · policy   │ [Streets & Traffic] [v2.4]  │
│ ─────────────────────────────── │ ─────────────────────────────── │ [p Pin]  [f Full policy]    │
│                                 │ ▾ 1. Streets & Traffic  (ST·7)  │ ─────────────────────────── │
│ Resident message (read-only,    │   ST-1 Pothole / Road Damage    │ Broken concrete, trip edge, │
│ immutable text + attachments):  │   ST-2 Streetlight Outage       │ lifted slab, or curb apron. │
│                                 │ ▶ ST-4 Sidewalk / Curb Hazard ✓ │                             │
│ "Concrete slab near the bus     │   ST-3 ... ST-7                │ INCLUDE                     │
│ pole buckled up ~3 inches after │                                 │ • Cracked/heaved sidewalk   │
│ tree root growth; stroller got  │ ▾ 2. Waste & Sanitation (WS·6)  │ • Damaged curb ramp/apron   │
│ stuck this morning."            │ ▾ 3. Water & Drainage   (WD·6)  │                             │
│                                 │ ▾ 4. Parks, Trees & Env (PT·6)  │ EXCLUDE → ROUTE TO          │
│ [img_01.jpg · 1 attachment]     │ ▾ 5. Buildings & Code   (BH·6)  │ • Travel lane → [ST-1]      │
│                                 │ ▾ 6. Safety & Transit   (PS·5)  │ • Root lifting → [PT-2]     │
│                                 │ ▾ 7. Civic Services     (CS·6)  │                             │
│                                 │                                 │ TIE-BREAKER                 │
│                                 │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │ If resident's primary ask   │
│                                 │ NOT A CLASSIFIABLE REQUEST      │ is trip hazard repair, use  │
│                                 │ (Excludes from model training)  │ ST-4 even if roots caused.  │
│                                 │ [e] Blank · Garbled · Unsupp.   │                             │
│                                 │     Language · Spam/Test        │ ─────────────────────────── │
│                                 │ [Shift+S] Park for Supervisor   │ (Pinned comparison card     │
│                                 │                                 │  stacks here when [p] set)  │
├─────────────────────────────────┴─────────────────────────────────┴─────────────────────────────┤
│ [BOTTOM ACTION DOCK · 56px · sticky]                                                            │
│ [Undo toast slot: "Sent #311-84209 → WS-1 · Undo (Cmd+Z) · 12s"]   │ Draft saved · 14:02:18    │
│                                  [Cmd+⌫ Clear]  [Shift+S Defer]  [Submit & Next  Cmd+Enter]    │
└─────────────────────────────────────────────────────────────────────────────────────────────────┘
```

**Structural & Responsive Rules**
- **Region landmarks & tab order**: `header` (top bar) → `main` (`article` ticket canvas → `region` classification + non-class exits) → `aside` (inline definition drawer) → `footer` (action dock). Focus rings are always high-contrast (2px solid, WCAG AA+); zero hover-only controls.
- **Viewport adaptation**:
  - **≥1360px**: Three-column layout shown above (definition drawer ~320–380px, resizable via keyboard-accessible drag handle).
  - **1080–1359px**: Two columns (`42%` ticket / `58%` taxonomy); definition drawer docks as a collapsible lower split-pane inside the right column (default open, ~38% height).
  - **<1080px**: Tabbed right pane (`Classify` | `Definition`), keeping the bottom action dock and ticket summary header pinned.
- **Ticket canvas discipline**: Full immutable text with zero inline QA pills, confidence scores, or AI pre-highlights. If metadata like channel/ward/photo is shown, it renders uniformly on every ticket.

---

### 2. Grouped Taxonomy & Search Behavior

#### Domain Grouping (42 Classes, 7 Fixed Groups)
Below is an illustrative 42-class grouping for Bluebell Municipal 311 (swap in Bluebell's canonical names while preserving **5–8 items per group** and **stable slot positions** across the shift so muscle memory builds):

| Chord | Group (`Code`, Count) | Classes |
| :--- | :--- | :--- |
| `g 1` | **Streets & Traffic** (`ST`, 7) | `ST-1` Pothole / Road Damage · `ST-2` Streetlight Outage · `ST-3` Traffic Signal Malfunction · `ST-4` Sidewalk / Curb Hazard · `ST-5` Street Sign Damage / Missing · `ST-6` Illegal Parking / Abandoned Vehicle · `ST-7` Snow / Ice Removal |
| `g 2` | **Waste & Sanitation** (`WS`, 6) | `WS-1` Missed Trash Pickup · `WS-2` Missed Recycling / Compost · `WS-3` Illegal Dumping · `WS-4` Litter / Overflowing Public Bin · `WS-5` Dead Animal Removal · `WS-6` Hazardous / Bulky Item Pickup |
| `g 3` | **Water & Drainage** (`WD`, 6) | `WD-1` Water Main Leak / Break · `WD-2` Storm Drain / Flooding · `WD-3` Low Water Pressure / Quality · `WD-4` Sewer Backup / Odor · `WD-5` Hydrant Leak / Damage · `WD-6` Standing Water / Mosquitoes |
| `g 4` | **Parks, Trees & Environment** (`PT`, 6) | `PT-1` Fallen Tree / Limb Hazard · `PT-2` Tree Pruning / Stump · `PT-3` Park Equipment / Maintenance · `PT-4` Graffiti / Vandalism · `PT-5` Noise Complaint · `PT-6` Air / Odor / Dust Pollution |
| `g 5` | **Buildings, Housing & Code** (`BH`, 6) | `BH-1` Unsafe / Vacant Structure · `BH-2` Housing / Landlord Habitability · `BH-3` Zoning / Construction Violation · `BH-4` Rodent / Pest Complaint · `BH-5` Overgrown Lot / Weeds · `BH-6` Business / Permit Compliance |
| `g 6` | **Public Safety & Transit** (`PS`, 5) | `PS-1` Blocked Fire Lane / Access · `PS-2` Crosswalk / Pedestrian Safety · `PS-3` Transit Stop Damage · `PS-4` Stray / Aggressive Animal · `PS-5` Encampment / Welfare Check |
| `g 7` | **Civic Services & Records** (`CS`, 6) | `CS-1` Tax / Utility Billing · `CS-2` Permit / License Status · `CS-3` Voter / Election Info · `CS-4` Library / Recreation Program · `CS-5` Accessibility / ADA Request · `CS-6` General Inquiry *(real civic questions only)* |

*Count check: 7 + 6 + 6 + 6 + 6 + 5 + 6 = **42**.*

- **No reshuffling & no alphabetical dump**: Groups and items stay in fixed workflow order (never dynamically re-sorted by recent clicks or ML guesses). Optionally show a non-mutating **Frequent (max 4 chips)** row at top of the list without moving classes out of their home groups.
- **Sticky headers & expand state**: All 7 groups start expanded with compact rows (30px height, 2-column sub-grid inside wide center panes) and `Expand all / Collapse all` persisted per user. Sticky group headers remain anchored while scrolling.
- **Single primary class rule**: Triage assigns exactly **1** primary class (or 1 non-class exit, or Defer). Selecting another class replaces the draft class visibly with no silent stacking.

#### Search Behavior
- **Instant client-side filtering** via `/` (never steals native `Ctrl+F`).
- **Match ranking order**:
  1. Exact code (`ST-4`, `st4`) or exact title prefix (`side`).
  2. Word-boundary canonical title match (`curb`).
  3. **Resident synonym / alias match** (`lamp post` → `ST-2`, `pavement` → `ST-4`, `sewage` → `WD-4`), displaying a muted hint inline: `matched alias: "pavement"`.
  4. Fuzzy typo tolerance (edit distance ≤1 for ≥4 chars, ≤2 for ≥7 chars).
  5. Policy/definition body match — segregated below a subtle **`Mentioned in definitions`** divider so stray policy words never crowd out real class hits.
- **Group context preservation**: Non-matching groups hide during filtering; matching headers show `(2 of 7)`. Clearing search (`Esc` or `×`) restores the **exact** prior expansion state and scroll offset.
- **Never auto-select or auto-submit**: Typing moves **keyboard focus** (outline + loads inline definition drawer) to the top hit, **never** changes the selected draft class until the user explicitly presses `Space`/`Enter`.
- **Zero-results state**: Displays `No class matches "<query>"`, offers one-click `Clear search`, and adds a neutral routing reminder: *"Blank, garbled, or unsupported language? Use Non-Class Exits below — don't file under General Inquiry."* (Never defaults or highlights `CS-6`.)
- **Blind-hygiene constraint**: Search ranking and suggestions must be identical across live and calibration tickets (no ticket-derived pre-ranking that could leak probe identity).

---

### 3. Inline Definition Drawer

Replaces disappearing hover tooltips completely: **definitions stay visible until the user focuses/pins another item or toggles the drawer closed (`d`).** Moving the cursor away toward the ticket text or Submit button never dismisses a definition.

- **Display priority state**: `Pinned comparison card (top)` + `Active focused class (main)` → falls back to `Selected draft class` → empty prompt (*"Use ↑/↓ or / to inspect class rules"*). Hover alone does **not** swap the drawer; clicking a row, clicking its `i` icon, or moving keyboard focus updates it.
- **Pin & compare (`p`)**: Locks one class at the top of the drawer so reviewers can focus a confusable sibling below it and compare boundaries side-by-side without losing their place or changing their staged draft.
- **Standardized card schema** (consistent order, ≤150 words above the fold; `f` expands full SOP):
  1. **Header**: Code + Canonical title + Domain badge + **Policy version** (`v2.4 · updated 2026-11-12`) + `Pin` / `Full policy` controls.
  2. **Scope (1 line, bold)**: Exact resident issue covered.
  3. **Include ✓**: 3–4 concrete examples phrased like actual 311 messages.
  4. **Exclude ✗ → Route to**: 3–4 **clickable cross-links** (e.g., `Travel lane → ST-1`). Clicking loads/compares that class inside the drawer without altering the staged draft unless explicitly selected.
  5. **Decision boundary / Tie-breaker**: Explicit rule for known confusable pairs (e.g., *root-heaved sidewalk* → `ST-4` vs `PT-2`; *informational city-hours question* → `CS-6 General Inquiry` vs Non-Class Exits).
  6. **Escalation note** (when applicable): E.g., life-safety/911-redirect instructions if policy dictates.
- **Non-Class Exit definitions included**: Focusing any exit (`Blank`, `Garbled`, `Unsupported Language`, `Spam/Test`) or `Defer` renders its exact acceptance threshold in this same drawer (e.g., *"`Unsupported Language`: illegible to the reviewer because >50% of actionable text is outside supported languages EN/ES; bilingual code-switching containing a clear EN/ES request should still be classified normally."*).
- **Accessibility & polish**: Selectable/copyable policy text, independent scroll, `aria-live="polite"` debounced ~200ms so rapid arrowing doesn't flood screen readers.

---

### 4. Guarded Keyboard-Shortcut Grammar

Four structural guards prevent accidental mis-labels and rapid-fire overwrites across 280 tickets:
1. **Input-focus guard**: All single-key and leader shortcuts suspend whenever focus sits inside any `<input>`, `<textarea>`, or `<select>` (only `Esc` and modifier chords stay active).
2. **Select ≠ Submit**: `Space` and `Enter` **only stage a draft** — submitting always requires `Cmd/Ctrl+Enter`.
3. **Key-repeat & dwell guards**: `event.repeat === true` is ignored on `Submit`, `Undo`, `Clear`, `Exit confirm`, and `Defer`. A **400ms post-load lockout** runs identically on every newly loaded ticket (live and calibration) so a double-tapped `Cmd/Ctrl+Enter` never blindly submits the next ticket.
4. **Two-step arming for non-class exits & destructive resets**: No single keypress ever commits a non-class exit, clears a draft, or defers a ticket.

| Category | Key (macOS / Win·Linux) | Action | Guard / Behavior |
| :--- | :--- | :--- | :--- |
| **Search & Focus** | `/` | Focus taxonomy search | Ignored in inputs; never overrides `Ctrl+F` |
| | `Esc` | Layered cancel / clear | Priority: cancel chord → close sheet/popover → clear search (restores scroll) → blur input. **Never exits/submits ticket** |
| | `↓`/`↑` or `j`/`k` | Move focus across visible rows | Updates inline drawer; **does not select** |
| | `g` then `1`–`7` | Jump focus to group 1–7 | Shows `g → _` badge (1,200ms timeout; `Esc` cancels) |
| **Drawer & View** | `d` | Toggle Definition Drawer | Default open; preference persisted |
| | `p` | Pin/unpin current definition | Stacks comparison card; keeps draft intact |
| | `f` | Expand/collapse full policy | Inside drawer |
| | `?` (`Shift+/`) | Toggle shortcut cheat-sheet | Modal overlay; `Esc` closes |
| **Draft Selection** | `Space` / `Enter` (on row) | Select / toggle draft class | Draft only — **never submits** |
| | `Enter` (in search input) | Stage top hit as draft | Returns focus to row; **never submits** |
| | `Cmd+Backspace` / `Ctrl+Backspace` | Clear staged draft | Keeps 8s `Restore cleared draft` toast |
| **Exits & Defer** | `e` | Open Non-Class Exit picker | 2-step: pick exit (`↑↓`/`Space`) + required field → `Cmd/Ctrl+Enter` |
| | `Shift+S` | Open Defer / Park sheet | Requires 1-line note before `Cmd/Ctrl+Enter` |
| **Commit & Undo** | `Cmd+Enter` / `Ctrl+Enter` | Submit & advance | Disabled if empty, missing required exit/defer metadata, loading, or inside 400ms dwell guard; uses idempotency key |
| | `Cmd+Z` / `Ctrl+Z` | Context-aware Undo | If ticket is `Dirty/Draft`, reverts last local toggle; if `Unstarted` and 15s toast is active, **undoes last submission** and reopens ticket |
| **History & Pacing** | `h` | Toggle Recent History drawer | Last 20 finalized items in current block |
| | `[` / `]` | Step prev/next in History peek | Read-only until explicit `Amend` click |
| | `Shift+B` | Pause timer & open Break overlay | Avoids `Alt+P` (types `π` on macOS) |

**Explicitly unmapped / forbidden triggers**: Bare `Enter` (never submits), bare `Backspace`/`Delete` (never clears/discards a ticket), bare `1`–`9` (never commits a class — doesn't scale to 42), bare `z` (never undoes without modifier), `Ctrl+S`/`W`/`T`/`N` (reserved by browser).

---

### 5. Non-Class Exit Separation

**Core invariant**: *ML training label space ≠ triage disposition space.* Defective tickets are routed out of classifier training completely; `CS-6 General Inquiry` is reserved strictly for legitimate resident questions that don't belong to a specialized department (e.g., *"What are City Hall's holiday hours?"*).

**Visual & behavioral separation**
- Rendered in a distinct secondary tray **below** the 42 classes, divided by a solid rule, muted surface tint, hollow utility icons (no department color chips), and an explicit header: **`Not a Classifiable Request (Non-Class Exits) · Excludes from model training`**.
- **Strict mutual exclusivity**: Picking a non-class exit clears any staged class and shows an inline chip (`Cleared draft: ST-4 · Cancel exit to restore`). Selecting any of the 42 classes automatically disarms any pending exit.

**Disposition Table**

| Disposition | Code | Definition | Required Input | Downstream Route | Training Set |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Non-Class Exit** | `EXIT-BLANK` | No actionable text or attachment (empty form, whitespace, signature only) | — | Auto-ack / request-info queue | **Excluded** |
| **Non-Class Exit** | `EXIT-GARBLED` | Mojibake, truncated OCR, corrupted file, bot/keyboard smash | Sub-reason (`Encoding`, `Truncated`, `Unintelligible`) | Data-ingestion ops queue | **Excluded** |
| **Non-Class Exit** | `EXIT-LANG` | Legible request outside supported model languages (e.g., EN/ES) | Observed language dropdown (`Unknown` allowed) | Multilingual / translation queue | **Excluded** (logged for coverage metrics) |
| **Non-Class Exit** | `EXIT-SPAM` | Test submission, automated bounce, commercial spam | Sub-reason (`Test`, `Auto-reply`, `Spam`) | Purged from SLA & queue | **Excluded** |
| **Deferred (non-terminal)** | `DEFER-SUPERVISOR` | Potentially valid request blocked by policy ambiguity, PII redaction, or multi-issue conflict | 1-line note | Pending adjudication queue | **Held out** until adjudicated |

**Schema & Structural Guardrail**
```json
{
  "ticket_id": "311-84210",
  "disposition": "NON_CLASS_EXIT",
  "class_id": null,
  "exit_code": "EXIT-LANG",
  "exit_meta": { "observed_language": "vi" },
  "defer_note": null,
  "taxonomy_version": "2.4",
  "excluded_from_training": true
}
```
Enforce a database `CHECK` constraint so `disposition = 'CLASSIFY'` requires `class_id IS NOT NULL AND exit_code IS NULL`, while `disposition = 'NON_CLASS_EXIT'` requires `class_id IS NULL AND exit_code IS NOT NULL`, making `General Inquiry` pollution structurally impossible. Ops monitors shift-level exit/`CS-6` drift silently on a supervisor dashboard (never showing live reviewer quota nags that incentivize gaming).

---

### 6. Draft, Submit & Undo States

```text
  [Unstarted] ──(pick class/exit)──► [Dirty · Saving] ──(server ack)──► [Draft Saved]
       ▲                                    │                                 │
       └──(Cmd+⌫ · 8s Restore toast)────────┼────(offline/timeout)──► [Draft Local Only]
                                            │                                 │
                                            └─────────(Cmd+Enter)─────────────▼
                                                                        [Submitting]
                                                                              │
            ┌───────────────────────────(Cmd+Z within 15s)───────────────(ack + idemp. key)
            ▼                                                                 ▼
   [Draft Saved (reopened)]                                     [Submitted · 15s Undo Window]
                                                                              │
                                                                       (timer expires)
                                                                              ▼
   [Conflict Banner] ◄──(ETag/version mismatch)                 [Finalized (immutable)]
                                                                              │
                                                                 (History → explicit Amend)
                                                                              ▼
                                                               [Amended · new revision row]
```

**State Semantics & Persistence**
- **`Dirty · Saving` → `Draft Saved`**: Writes **immediately** to `IndexedDB` (crash/refresh-proof) and debounces `PATCH` (500–800ms) to the server as `status: "draft"`. Switching tabs, taking a break, or crashing preserves the draft cleanly.
- **`Draft Local Only (Offline)`**: If the server PATCH fails, show an amber badge with exponential backoff retry. Trade-off rule: **drafting works fully offline**, while final `Submit` blocks queue advancement if the server cannot acknowledge (preventing silent outbox conflicts or broken calibration sequences) — except queuing the draft locally until reconnected.
- **`Submitting`**: Locks card inputs for the round-trip with a button spinner (never freezes the viewport) and sends a UUID `client_mutation_id` so retries/double-clicks are idempotent.
- **`Submitted · 15s Undo Window`**:
  - Shows a non-blocking toast (`"Sent #311-84209 → WS-1 · Undo (Cmd+Z) · 12s"`).
  - **Deferred finalization**: The record stays `committed_pending_finalize` until `finalize_at = now + 15s`; downstream 311 routing and ML export jobs wait for `Finalized` so `Undo` cleanly pulls the ticket back without firing false work orders.
- **`Finalized` & `Amend` (post-15s)**: Never silently overwrites. Opening `h History` (current block, last 20 tickets) and clicking `Amend` writes an append-only **new revision** with mandatory reason code; original row stays intact for audit.
- **Conflict resolution**: Optimistic concurrency via row `version`/ETag. Two tabs or a supervisor reassignment triggers a non-destructive side-by-side banner (`Your draft` vs `Server state`) with zero silent overwrite.
- **Append-only audit log**: Every transition logs `actor_id`, `timestamp`, `prev_state`, `next_state`, `taxonomy_version`, `client_mutation_id`.
- **Undo ↔ Calibration parity**: Calibration items allow `Draft`, `Undo` (within 15s), and `Amend` (before aggregated feedback window closes) **identically** to live tickets. Server scores the **settled final revision** and records `was_undone`/`revision_count` silently in QA telemetry — never locking Undo on a probe (which would immediately expose it).

---

### 7. Blind Calibration-Item Hygiene

Removing the `QA Probe` pill is necessary but nowhere near sufficient. True blindness requires **parity across 6 layers**:

1. **Visual & DOM parity**: Remove `QA Probe` pill, distinct padding/borders/icons, ARIA attributes, hidden `data-is-gold` / `data-qa` / `card--probe` classes, and extra wrapper nodes. Live and calibration DOM trees must be structurally identical even under DevTools inspection or screen readers.
2. **Network & API payload parity**: Strip `is_gold`, `expected_class`, `probe_id`, `source: "qa"`, and `calibration_batch_id` from all client responses, WebSockets, and client telemetry logs. Return identical JSON key sets and opaque IDs matching the live numbering format. **All scoring runs strictly server-side after finalization.**
3. **Content & metadata realism**:
   - Use realistic, jittered timestamps (no static backdated dates like `01/01/2024 00:00`).
   - Match live intake channel mix, neighborhood/ward distribution, redaction markers, attachment presence/resolution, typos, and length variance.
   - Include confusable boundary pairs, valid `CS-6 General Inquiry` items, and occasional non-class exits (`EXIT-GARBLED`, `EXIT-LANG`) — not just textbook positives.
   - Rotate and retire over-exposed probes and cap repeat exposure per reviewer.
4. **Timing, action & placement parity**:
   - Serve reads and writes through the **exact same endpoints and code path** (avoid sync gold-grading latency deltas or skipped DB locks that expose probes via response-time differences).
   - Identical `Draft`, `Undo`, `Amend`, `Defer`, error handling, and 400ms dwell lockout behavior. (If a probe is legitimately deferred, adjudicate or exclude from denominator silently while tracking abnormal aggregate defer rates.)
   - **Jittered randomized scheduling**: Place ~1–2 calibration items per 70-ticket block at non-fixed positions (never modulo `#10, #50, #100` or always back-to-back).
5. **Delayed, aggregated feedback only**: Never display immediate per-ticket right/wrong icons, score pops, or live accuracy deltas after submit — instant feedback instantly flags probes and leaks every non-feedback ticket as live. Deliver feedback as an **end-of-shift or next-day aggregate digest** (agreement band, top confusable pairs, retired anonymized examples — never burning active probes). Treat persistent low agreement on a probe first as a **possible taxonomy-definition ambiguity signal**, not solely reviewer error.
6. **Automated CI leakage audit + ethical disclosure**:
   - Add a CI check that diffs serialized API keys, DOM snapshots, ARIA trees, and CSS class lists between live and calibration fixtures — **fail the build on any difference**.
   - Maintain ethical transparency: reviewers know during onboarding that shifts contain unmarked calibration items to safeguard 311 data quality and spot unclear policy rules.

---

### 8. Shift Pacing (280 Tickets / Shift)

**Capacity Baseline (tunable per Bluebell ops)**
- 8-hour shift = **480 min** total.
- Less huddle/onboarding (~15 min), meal break (**30 min**), two restorative breaks (**2 × 15 min = 30 min**), and wrap-up (**15 min**) = **~390 min active triage**.
- `390 ÷ 280 ≈ 83.6 sec/ticket` average (routine ~35s, definition-checked boundary cases ~120–150s).

**4-Block Shift Rhythm (`4 × 70 = 280`)**

```text
Block 1 (1–70 · ~95m) ──► [15m Break #1]
Block 2 (71–140 · ~95m) ──► [30m Meal Break]
Block 3 (141–210 · ~95m) ──► [15m Break #2]
Block 4 (211–280 · ~95m) ──► [15m Wrap-up & Digest]
```

**Top-Bar Pacing UI (replacing the tiny percentage bar)**
- **4 segmented block pills** (`[■■■□] [□□□□] [□□□□] [□□□□]`) highlighting the **current 70-ticket sprint** (`Block 1: 52/70`) with muted shift context (`52/280 shift`).
- **Time-to-next-break** (`Break in ~24m`) — **never** a red per-ticket countdown timer (per-ticket timers trigger rushing and `General Inquiry` dumping).
- **Calm rhythm hint** (wide comfort band: `Steady pace`, `Complex stretch — take your time`, or `Pause suggested`), never flashing behind-target warnings.
- **Optional `Zen` toggle**: Hides shift total and pace hint so reviewers who prefer focus see only the active 70-ticket block and break indicator.
- **Optional mid-block micro-breather (at ticket 35 of each block)**: Subtle, dismissible 20–30s eye-rest card between tickets without locking input.

**Break Transition, Resume & Wrap-Up**
- **Interstitial Break Card** (appears *only between* tickets — never cuts off an active draft):
  - Flushes any active 15s Undo window cleanly and confirms `All drafts saved · Queue safely paused`.
  - Shows break timer + ergonomic cues (20-20-20 eye rest, stretch, hydrate) and `Parked for supervisor: N` (zero QA/probe stats).
  - Supports **one snooze** (up to 10 min) for finishing a complex case, and **never penalizes** unscheduled `Shift+B` pauses.
- **Safe resume ritual**: Returning places keyboard focus on the neutral ticket header (never `Submit`), resets the 400ms dwell guard, and refreshes session auth cleanly.
- **End-of-shift wrap-up (ticket 280 / shift end)**: Prevents accidental overflow into the next shift's queue and shows a compact checklist: (1) confirm zero local/offline drafts, (2) optional 1-line note *"Any confusing rule today?"* (feeds taxonomy updates), and (3) neutral shift summary (completed count, breaks taken, non-class exits, deferred count — no individual probe reveals).
