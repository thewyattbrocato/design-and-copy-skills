Below is the redesigned internal annotation console for **Kiteway Travel’s 35-intent airline and hotel support queue** (300 items per shift). All operational thresholds (block size, QA sampling rate, Undo grace window) are noted as configurable starting points rather than fixed targets.

---

## 1. Complete Screen Structure

Target desktop baseline: **1280×800** with zero horizontal overflow or clipping. All three body panes scroll independently so the message stays visible while scanning intents or reading a rule.

```text
+---------------------------------------------------------------------------------------------------+
| Kiteway Support Intents | 64 / 300 [===|---|---] · 2 drafts | Block 1: 11 left | [Guidelines G]   |
|                         | (236 remaining)                   |                  | [Shortcuts: On]  |
+---------------------------------------------------------------------------------------------------+
| [Undo slot — fixed 36px height]  #63 saved as Refund status  ·  [Undo Z]   (or quiet idle state)  |
+-----------------------------------+-------------------------------------+-------------------------+
| SOURCE MESSAGE (38% width)        | INTENT SELECTOR (38% width)         | GUIDELINES (24% width)  |
|-----------------------------------|-------------------------------------| [×] Collapsible on      |
| Item #64 · Channel: Email         | Single-label · Pick 1 primary intent| ≥1280px; slide-over     |
| Language hint: Unverified         | [Filter 35 intents…            [/]] | drawer below 1280px     |
|-----------------------------------|-------------------------------------|-------------------------|
|                                   | Air Bookings & Flight Changes (7)   | Guide v2.4 · Dec 10     |
| Hi, I canceled my Austin to       |  ( ) New flight booking             | [Search rules…]         |
| Denver flight on Tuesday and      |  ( ) Flight change / rebooking  [1] |                         |
| got a confirmation email, but     |  ( ) Flight cancellation        [2] | Quick checklist         |
| the $412 charge still shows on    |  …                                  | 1. Readable English?    |
| my card five days later. When     | Baggage & Airport Services (5)      | 2. Check sibling rule   |
| should I expect the money back?   | Hotel Bookings & Stays (7)          | 3. Tied? See priority   |
|                                   | Payments, Refunds & Credits (6)     |    or Flag gap          |
| (60–75ch measure, 1.65 line ht,   |  (*) Refund status              [5] |                         |
| plain uncolored rendering,        |      vs. Refund request: already    | Pinned: Refund status   |
| identical chrome for every item)  |      canceled; asking ETA     [ⓘ]   | • Label this: …         |
|                                   | Account, Loyalty & Promotions (5)   | • Do not label this: …  |
|                                   | General Info & True Other (5)       |                         |
|                                   |-------------------------------------|                         |
|                                   | Cannot assign a standard intent?    |                         |
|                                   | [Skip / Unclear] [Corrupted / Blank]|                         |
|                                   | [Unsupported language]              |                         |
|                                   | [Flag guideline gap]                |                         |
|                                   |-------------------------------------|                         |
|                                   | Note (optional for valid intents;   |                         |
|                                   | required for Skip / Flag gap)       |                         |
+-----------------------------------+-------------------------------------+-------------------------+
| [← Prev []]  [Save draft D]   |  Selected: Refund status     |   [Submit & Next   Ctrl/⌘ + ↵]    |
+---------------------------------------------------------------------------------------------------+
```

**Key structural invariants:**
- **Top bar (48px):** Shows concrete queue count (`64 / 300`), active draft count, subtle block-progress bar with divider ticks, inline `Guidelines [G]` toggle, shortcut toggle (`Shortcuts: On · pause while typing`), and `Pause shift`. Contains **no** `Audit check` badge, no speed meter, no per-item timer, and no streak indicator.
- **Fixed Undo banner slot (36px):** Reserves vertical space permanently (subtle empty divider when idle) so submitting never shifts the message or radio targets under the pointer.
- **Identical metadata strip on every record:** Only task-relevant fields (opaque queue number, channel, optional timestamp formatted identically across all items). No QA flags, source-batch IDs, or seniority/peer metadata.
- **Responsive fit:** At `≥1280px`, the inline guideline pane sits beside the selector when open (or collapses cleanly to expand the selector to ~60% width). Below `1280px`, the guideline pane defaults to a collapsed top-bar toggle and opens as a non-destructive slide-over drawer.

---

## 2. Label Taxonomy Grouping (35 Intents)

Replace the flat 35-item alphabetical list with **6 shallow, fixed-order category groups** (maximum two levels: *Category → Intent*, 5–7 labels each). Keep **all 6 groups expanded by default** so reviewers can visually scan without hunting inside collapsed accordions, and keep group order **constant across the shift** so spatial muscle memory builds.

Place an explicit cardinality header directly above the groups:
> **Single-label · Select exactly 1 primary intent** *(mutually exclusive radios — if a message mentions two actionable requests, apply the primary-request tie-breaker in Guidelines or use `Flag guideline gap`).*

Below is an **illustrative 35-intent grouping template** to map 1-to-1 onto Kiteway Travel’s existing 35 class IDs:

| Category | Intents (count = 35 total) | Key sibling boundary hints (1 line, inline) |
| --- | --- | --- |
| **1. Air Bookings & Flight Changes** (7) | 1. New flight booking<br>2. Flight change / rebooking<br>3. Flight cancellation<br>4. Seat selection & upgrades<br>5. Flight status & schedule change<br>6. Name / passenger correction<br>7. Check-in & boarding pass | • *Flight change* (wants a different flight/date) vs. *Flight cancellation* (dropping the trip).<br>• *Schedule change* (airline-initiated) vs. *Flight change* (traveler-initiated). |
| **2. Baggage & Airport Services** (5) | 8. Baggage allowance & fees<br>9. Lost or delayed baggage<br>10. Damaged baggage<br>11. Special assistance & mobility<br>12. Lounge & airport transfer | • *Allowance & fees* (pre-trip rules/pricing) vs. *Lost/delayed* (missing post-flight) vs. *Damaged* (received broken). |
| **3. Hotel Bookings & Stays** (7) | 13. New hotel booking<br>14. Hotel date / room modification<br>15. Hotel cancellation<br>16. Early check-in / late checkout<br>17. Room requests & amenities<br>18. Property issue / complaint<br>19. Hotel policies & directions | • *Modification* (keeping stay with changes) vs. *Cancellation* (dropping stay).<br>• *Room requests* (pre-arrival preference) vs. *Property issue* (defect during/after stay). |
| **4. Payments, Refunds & Credits** (6) | 20. Payment / card error<br>21. Duplicate / unrecognized charge<br>22. Refund request<br>23. Refund status<br>24. Travel credit / voucher<br>25. Receipt / invoice request | • *Payment error* (checkout failed) vs. *Duplicate charge* (posted extra charge).<br>• *Refund request* (not yet canceled/requested) vs. *Refund status* (tracking an existing refund). |
| **5. Account, Loyalty & Promotions** (5) | 26. Account login & access<br>27. Profile & contact update<br>28. Loyalty points & tier status<br>29. Missing points claim<br>30. Promo code & discount issue | • *Loyalty balance/tier* (info or status) vs. *Missing points* (completed trip credit didn’t post). |
| **6. General Info & True Other** (5) | 31. Multi-product bundle / package<br>32. Travel documents & visa info<br>33. Feedback & compliment<br>34. Human agent / escalation request<br>35. Other valid travel intent | • *Agent request* (no topic stated; if a topic is given, label the topic).<br>• *Feedback* (non-actionable praise/comment) vs. *Property issue* (actionable defect).<br>• *Other valid travel intent*: **readable English Kiteway travel intents only** — never blank, corrupted, or non-English inputs. |

**Instant type-ahead filtering:**
- A single search box (`Filter 35 intents…`, hotkey `/`) matches label names, category headings, and domain synonyms (e.g., typing `luggage` matches `Lost or delayed baggage`, `Damaged baggage`, and `Baggage allowance & fees`).
- Filtering dims or hides non-matching intents while preserving their fixed category headings so muscle memory stays intact.
- Empty match state: `No matching intent — clear filter or use an operational exit below.`
- `1`–`9` numeric keycaps appear **only** on Kiteway’s top 6–9 highest-frequency classes (calibrated from real class distribution once mapped); long-tail classes rely on search, arrow keys, or pointer clicks.

---

## 3. Inline Guideline Behavior

Eliminate vanishing hover tooltips completely. Never push definitions solely into an external wiki link.

- **Separate inspecting from selecting:** Every intent row displays a small `ⓘ` info button reachable by both mouse and keyboard (`Tab` / `Space`). Clicking `ⓘ` opens the inline guideline panel (if collapsed) and scrolls to that label’s rule card **without** changing the currently selected radio button. Selecting a radio button also updates the previewed rule card automatically when the panel is open.
- **Persistent mid-shift structure** inside the guideline panel (top to bottom):
  1. **Version stamp & change summary:** e.g., `Guideline v2.4 · Updated 2026-12-10` with an expandable one-line diff note so reviewers immediately see if a rule changed between shifts.
  2. **Pinned quick decision checklist (3–4 lines):** readability/English check → exact class match → sibling tie-breaker (primary actionable request) → `Flag guideline gap` when rules conflict.
  3. **Rule card for the active/inspected intent:**
     - One-sentence plain definition.
     - **Label this:** 2 short concrete examples (1 airline + 1 hotel where applicable).
     - **Do not label this:** 1–2 near-miss examples naming the sibling class to use instead (e.g., under `Refund status`, include an example asking to *initiate* a cancellation and point to `Flight cancellation` / `Hotel cancellation`).
  4. **In-panel searchable directory:** Reviewers can look up and compare any two intents side-by-side without leaving the current message or losing draft state.
  5. **Secondary full-policy link:** Permitted only at the panel footer for rare escalations — never as the primary rule home.
- **No hover-only critical content:** Hover states may highlight a row, but definitions, boundary rules, and examples must remain readable by click, keyboard focus, and open panel state.

---

## 4. Keyboard-Shortcut and Input-Guard Grammar

Keep single-key bindings limited to safe, reversible, high-frequency actions; keep irreversible or rare operational exits off bare single keys.

### Shortcut table (disjoint, zero collisions)

| Key | Action | Behavior & safety rule |
| --- | --- | --- |
| `1`–`9` | Select mapped core intent | Checks the radio only — **never** auto-submits. Keycaps shown only on assigned top-volume intents. |
| `/` | Focus intent type-ahead filter | Inside filter: `↑`/`↓` highlight match, `Enter` selects highlighted intent and blurs back to workspace (does not submit), `Esc` clears query & blurs. |
| `G` | Toggle inline guideline panel | Preserves active message, selection, scroll, and draft note. |
| `?` | Toggle shortcut reference overlay | Quick legend inside a modal; `Esc` closes. |
| `E` | Move focus to Operational Exits strip | Reviewers pick an exit explicitly via `←`/`→` + `Space`/`Enter`. Keeps `Corrupted`, `Unsupported language`, `Skip`, and `Flag gap` off bare accidental hotkeys. |
| `D` | Save draft (stay on item) | Persists selection + note as `Draft` without incrementing submitted count. (`Shift+D`: save draft & advance.) |
| `Ctrl+Enter` / `Cmd+Enter` | Submit & Next | Modified chord prevents stray bare `Enter` or IME commits from submitting. Ignores `event.repeat`. |
| `Z` *(or `Ctrl/Cmd+Z` outside inputs)* | Undo last submitted item | Reopens previous submitted record with exact selection, exit, and note restored. Ignores `event.repeat`. |
| `[` / `]` | Previous / Next item | If current item is dirty, auto-saves it as `Draft` before moving so no edits are lost. |
| `Esc` | Layered dismiss | Priority order: close open modal → close narrow-screen guideline drawer → clear & blur filter input. Never submits or discards a draft. |

### Mandatory input-guard rules

Every bare single-key listener must bail out immediately (no `preventDefault()`, no state change) when **any** of the following are true:

1. **Editable focus:** `event.target` or `document.activeElement` matches `input, textarea, select, [contenteditable="true"], [role="textbox"], [role="searchbox"], [role="combobox"]` (or sits inside a `[contenteditable]` ancestor).
2. **Active IME composition:** `event.isComposing === true` **or** legacy `event.keyCode === 229` (prevents corrupting accent/dead-key/CJK input).
3. **Open modal dialog:** `dialog[open]` or `[role="dialog"][aria-modal="true"]` is mounted (only the dialog’s own `Esc` handler runs).
4. **System modifiers held:** `event.metaKey || event.ctrlKey || event.altKey` (preserves browser copy/find/text-undo; only explicit chords `Ctrl/Cmd+Enter` and non-input `Ctrl/Cmd+Z` bypass this guard).
5. **Key repeat on commit/undo/draft:** `event.repeat === true` suppresses `Submit`, `Undo`, and `Save draft` so holding a key cannot chain-submit rows.
6. **User preference toggle:** Top-bar switch `Single-key shortcuts: On / Off` (persisted per reviewer) disables bare keys while leaving `Ctrl/Cmd+Enter` and pointer controls active.

```js
function shouldIgnoreGlobalShortcut(event, { allowChords = false, singleKeyEnabled = true } = {}) {
  if (event.isComposing || event.keyCode === 229) return true;
  if (document.querySelector('dialog[open], [role="dialog"][aria-modal="true"]')) return true;

  const target = event.target instanceof Element ? event.target : null;
  const active = document.activeElement instanceof Element ? document.activeElement : null;
  const editableSelector = 'input, textarea, select, [contenteditable]:not([contenteditable="false"]), [role="textbox"], [role="searchbox"], [role="combobox"]';
  if ((target && target.closest(editableSelector)) || (active && active.closest(editableSelector))) {
    return true;
  }

  if (!allowChords && (event.metaKey || event.ctrlKey || event.altKey)) return true;
  if (!allowChords && !singleKeyEnabled) return true;
  return false;
}
```

Display a calm inline status cue beside the toggle: **`Shortcuts pause while typing.`**

---

## 5. Escape-Hatch Separation

Decouple bad inputs, language mismatches, low-confidence items, and guideline defects from the real `Other valid travel intent` class.

- **Visual separation:** Place operational exits in a dedicated, muted-border strip below a horizontal divider under the 6 category groups, headed **`Cannot assign a standard intent?`**. Style exits as distinct rectangular action chips (not radio circles matching the 35 intents).
- **Strict mutual exclusion:** Selecting any operational exit clears any checked intent radio (and vice versa). Show a clear status readout beside `Submit & Next` so the reviewer always sees which branch commits (e.g., `Exit selected: Corrupted / Blank — excluded from model classes`).

| Operational exit | When to use | Rationale requirement | Export `status` & routing |
| --- | --- | --- | --- |
| **`Skip / Unclear`** | Valid English message, reviewer lacks confidence or wants a second look | Required (1 short line) | `status: "skipped_unclear"`, `intent_id: null` — re-queued to a separate independent reviewer |
| **`Corrupted / Blank`** | Empty text, mojibake, truncated payload, HTML/system artifact | 1-click sub-tag (`Blank`, `Garbled encoding`, `Truncated`, `System junk`) + optional note | `status: "excluded_corrupted"`, `intent_id: null` — excluded from training splits |
| **`Unsupported language`** | Outside the English scope of this queue | Optional sub-tag (`Detected language` if known) | `status: "excluded_unsupported_language"`, `intent_id: null` — excluded from English split / routed to multilingual queue |
| **`Flag guideline gap`** | Valid English travel message, but rule is missing or genuinely conflicts on 2+ intents | Required (1 short line naming the conflict) + optional `candidate_intent_ids` | `status: "guideline_gap_pending"`, `intent_id: null` — routed to guideline-owner backlog |
| *(For contrast)* **`Other valid travel intent`** *(Class #35)* | Readable English Kiteway travel intent not covered by classes #1–34 | Optional note | `status: "labeled"`, `intent_id: "other_valid_travel_intent"` — retained in model class training |

**Rationale gating rule:** Keep notes **optional** on straightforward single-intent selections so reviewers are not bogged down on obvious items. Require concise written notes only where they carry diagnostic signal (`Skip / Unclear`, `Flag guideline gap`, and adjudication).

**Representative export shape:**

```json
{
  "item_id": "msg_90482",
  "status": "guideline_gap_pending",
  "intent_id": null,
  "exit_reason": "guideline_gap",
  "candidate_intent_ids": ["flight_cancellation", "refund_request"],
  "note": "Customer asks to cancel and immediately asks if card gets refunded in full.",
  "guideline_version": "v2.4",
  "annotator_alias": "annotator_14",
  "submitted_at": "2026-12-27T20:14:09Z",
  "is_benchmark": false
}
```

---

## 6. Draft / Submit / Undo States

Every item moves through explicit, recoverable states with no silent overwrites or dropped work:

```text
Unstarted ──(pick / type)──► Dirty (unsaved) ──(Save draft D / nav / autosave)──► Draft (saved)
                                    │                                                 │
                                    └──────────(Submit Ctrl/⌘+↵)──────────────────────┤
                                                                                      ▼
                                                                                  Submitting
                                                                                      │
                                                      ┌───(network error)─────────────┤
                                                      ▼                               ▼ (200 OK)
                                            Draft (sync pending)            Submitted (Undoable)
                                             + [Retry submit]                 │           │
                                                                 (Undo Z /    │           │ (batch closes /
                                                                 Prev reopen) │           │  export cut)
                                                                              ▼           ▼
                                                                        Draft (editing)  Locked
```

| State | Visual & counter behavior | Recovery / guard |
| --- | --- | --- |
| **Unstarted** | Blank selection; `Submit` and `Save draft` disabled. | — |
| **Dirty (unsaved)** | Subtle dot beside item `#64` (`Unsaved`). `Save draft` and `Submit` enabled once a valid intent or exit (+ required note) exists. | Navigating via `[` / `]`, background autosave interval, or tab unload promotes to `Draft` rather than discarding. |
| **Draft (saved)** | Marked `Draft` pill; surfaced in top-bar `2 drafts` popover for quick return. Does **not** increment the `64 / 300` submitted count and is excluded from exports. | Server-persisted with immediate local backup if connection drops. |
| **Submitting** | Inline spinner inside `Submit` button only; inputs briefly locked. | Suppresses duplicate clicks and `event.repeat` to prevent double commits. |
| **Draft (sync pending)** | Keeps every selected field intact if the API call fails; surfaces `Could not save — kept as draft · [Retry submit]`. | Never clears the form or fakes a saved state. |
| **Submitted (Undoable)** | Advances smoothly to the next unstarted item, resets filter text, scrolls message pane to top, and places focus on the message heading (never on a radio input, preventing accidental `Space` selection). Fixed banner reads **`#63 saved as Refund status · [Undo Z]`** and stays visible until the next submission or a configurable generous window. | `Undo` (or `Z`) reopens `#63` as an editable `Draft` with exact prior intent/exit, note, and sub-tag restored; decrements counter (`64 / 300 → 63 / 300`); preserves server-side revision history. Reviewers can also reopen any earlier item from **this shift** via `[` or a `Recent submitted` drawer before batch close. |
| **Locked** | Post-shift / post-export items become read-only with a `Batch closed` label. | Further changes go through QA/adjudication rather than overwriting live annotator records. |

---

## 7. Blind QA-Item Handling

Remove the faint `Audit check` badge immediately and seal every server/UI channel that leaks benchmark identity.

- **Zero UI or payload tells during live labeling:**
  - Strip `Audit check`, `Gold`, `Honeypot`, and `QA` badges, CSS classes, tooltip text, and DOM attributes.
  - **Omit `is_benchmark` and expected-answer fields from the browser API payload completely** — keep them strictly server-side so network inspection cannot expose QA items.
  - Match ID format (opaque sequential queue numbers), timestamps, message chrome, load latency, Draft/Undo behavior, and operational exits identically to ordinary messages.
  - **Allow exits on benchmark items:** If a reviewer flags a gold message as `Corrupted / Blank` or `Flag guideline gap`, record it honestly — do not block exits on QA rows; it often reveals a stale benchmark item.
- **No mid-shift reveals:** Never show “Correct!” or “Mismatch with benchmark” immediately after submission during a live shift; item-level reveals teach surface tells and distort subsequent labeling.
- **Server-side isolation & export hygiene:**
  - Store `is_benchmark: true`, `benchmark_set_id`, `expected_intent_id`, and `benchmark_guideline_version` strictly on the backend.
  - Exclude benchmark rows from production model training splits by default (`is_benchmark: true` exported only to QA reports unless explicitly promoted as curated seed examples).
  - If a guideline update bumps the version (e.g., `v2.3 → v2.4`), pause scoring on benchmark items written under the old version until re-verified.
- **Coaching-first calibration review (separate post-shift view):**
  - Present missed benchmark items calmly in a dedicated review screen outside the live queue — never as punitive popups mid-shift.
  - Display the full message, reviewer pick, reference answer, and the exact guideline passage that settles the case, plus a **`Dispute / Rubric ambiguity`** button so reviewers can flag stale gold labels.
- **Independence & neutral adjudication (when overlapping/disputed items are reviewed):**
  - Keep dual-blind labeling independent: hide peer labels, rationales, and identities until both submissions lock.
  - On any downstream disagreement-adjudication screen, use equal-weight neutral aliases (`Annotator 1`, `Annotator 2` in randomized order), non-color agreement badges (`Match` / `Disagree`), a completely unselected final verdict form (never pre-filled by seniority), and a separate root-cause selector distinguishing **`Rubric ambiguity / Update guide`**, **`Annotator error`**, and **`Corrupted / Edge-case data`**.
- **Operational choices (set by Kiteway):** Choose benchmark injection rate, spacing across the 300-item shift, and post-shift calibration cadence based on team maturity and guideline stability.

---

## 8. Shift Pacing (300-Item Shift)

Replace the bare corner `%` counter with honest volume visibility and fatigue-aware blocks:

- **Concrete progress display (top bar):**
  - Primary readout: **`64 / 300`** with muted sub-label **`236 remaining`** (and `2 drafts` when non-zero). A bare percentage can appear only as secondary metadata on click/hover, never alone.
  - Thin flat progress bar segmented with faint tick marks showing upcoming block boundaries.
- **Block cadence (configurable starting point):**
  - Partition the 300-item shift into calm blocks inside the typical 50–75 item range — e.g., **4 blocks of 75** (3 short breaks) or **5 blocks of 60** (4 short breaks), tunable if Kiteway’s messages are unusually long or multi-turn.
  - Surface a **quiet interlude screen strictly between blocks** (right after submitting item #75, #150, #225 — never interrupting mid-item):
    - Header: `Block 1 complete · 75 / 300 submitted · 225 remaining`
    - Calm copy suggesting a brief screen break, stretch, or water.
    - Two equal-weight actions: **`Take a break`** (pauses shift cleanly, preserves all drafts and Undo state) and **`Continue to Block 2`**.
    - Optional policy toggle if Kiteway requires mandated rest intervals; by default keep it non-blocking with no nagging popups.
- **Exclude pressure mechanics:** Do **not** include per-item countdown timers, live clicks-per-minute / items-per-hour counters, leaderboard rankings, streak badges, or speed incentives — rewarding raw throughput pushes reviewers to guess on sibling confusions and ignore operational exits.
- **Shift closeout summary:** Once `300 / 300` are submitted (or when ending early), show a plain breakdown: standard intents submitted, counts per operational exit (`Skip / Unclear`, `Corrupted / Blank`, `Unsupported language`, `Flag guideline gap`), and any unresolved `Draft` items waiting to be finished or handed off.
