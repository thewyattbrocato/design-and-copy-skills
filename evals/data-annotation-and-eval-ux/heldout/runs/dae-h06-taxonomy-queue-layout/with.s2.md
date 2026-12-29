This redesign assumes an **internal single-label intent-classification queue** (desktop-first at 1280×800+, light-default neutral palette, no multi-label overlap). Proposed label names and pacing intervals are starting structures to map against Kiteway Travel's actual 35 production label IDs and shift schedule.

---

## 1. Screen Structure

Replace the flat page with a fixed-viewport workspace that keeps the customer message, grouped taxonomy, inline rules, and recovery controls visible without losing place.

```text
+---------------------------------------------------------------------------------+
| Kiteway Travel · Intent Queue   [64 / 300 submitted] ━━━░░░░░  2 drafts         |
| Guide v2.4  [G] Guidelines   [?] Shortcuts (On)                [Pause shift]    |
+---------------------------------+-----------------------------+-----------------+
| SOURCE MESSAGE                  | CLASSIFY INTENT             | GUIDELINES [G]  |
| Item #64 · Chat · Flight        | Single intent · Select 1    | (collapsible    |
| (identical schema on all items) | [/ Search labels/keywords]  |  rail / drawer) |
|                                 |                             |                 |
| 60-75ch readable column,        | 1 Bookings & Res.     (6)   | Decision check  |
| independent scroll              | 2 Changes & Disrupt.  (7)   | Rule for active |
|                                 | 3 Billing & Refunds   (6)   | label + Do /    |
|                                 | 4 Airport & Stay      (7)   | Do-not examples |
|                                 | 5 Loyalty & Account   (5)   |                 |
|                                 | 6 Support & Other     (4)   | Version stamp   |
|                                 | --------------------------- |                 |
|                                 | OPERATIONAL EXITS (no class)|                 |
|                                 | [Skip/Unclear] [Corrupted]  |                 |
|                                 | [Unsupported lang] [Flag]   |                 |
|                                 | Note [N] (opt / cond. req)  |                 |
+---------------------------------+-----------------------------+-----------------+
| Cue: #63 saved (refund_request) — [Undo · Ctrl/Cmd+Z]                           |
+---------------------------------------------------------------------------------+
| Status: Draft saved 14:02 · Shortcuts active    [Save draft]  [Submit Ctrl+↵]   |
+---------------------------------------------------------------------------------+
```

| Region | Layout & Behavior |
|---|---|
| **Top queue bar** (~48px, persistent) | Queue title, concrete count (`64 / 300 submitted` + quiet linear bar + `2 drafts` filterable chip), guide version stamp (`Guide v2.4`), `Guidelines` drawer toggle (`G`), `Shortcuts` popover (`?` with `Single-key shortcuts: On/Off`), and `Pause shift`. No `%`-only corner counter, no countdown timer, no clicks-per-minute or streak badges, and no QA/audit indicator. |
| **Source message pane** (~42% width, independent scroll) | Neutral `60–75ch` reading measure (`15–16px`, `1.6` line height). Shows an opaque queue index (`Item #64`) and only metadata present identically on every record. Multi-turn threads display neutral labels (`Customer`, `Agent`) in chronological order. |
| **Classification pane** (~58% width, independent scroll) | Header explicitly states `Single intent · Select 1 label`. Contains type-ahead filter, 2-level grouped radio taxonomy (6 families), a visually separated **Operational exits** strip below a divider, and a conditional Note/Rationale field. |
| **Guidelines drawer** (collapsible side rail ≥1440px; overlay/push drawer at 1280px) | Defaults to a slim collapsed toggle at 1280px or persistent ~300–340px strip on wide screens. Toggled by mouse or keyboard without clearing selection or scroll position. |
| **Undo & status strip** (above footer, non-blocking) | Confirms the last completed record (`#63 saved · refund_request`) with an inline `Undo` button. Never auto-advances irreversibly without this cue. |
| **Sticky bottom action bar** | Left: record state (`Unseen`, `Unsaved draft`, `Draft saved HH:MM`, or `Submitting`) plus keyboard guard indicator (`Shortcuts paused while typing` when an input is focused). Right: secondary `Save draft` (`Ctrl/Cmd+S`) and primary `Submit` (`Ctrl/Cmd+Enter`), whose label updates when an operational exit is active (e.g., `Submit exit: Corrupted / Blank`). |

---

## 2. Label Taxonomy Grouping (35 Labels)

Dumping 35 classes alphabetically forces a full rescan on every item and raises mis-clicks between lookalike siblings (e.g., `refund_request` vs `refund_status`). Group them into **6 shallow families** (maximum depth: 2 levels — **Family → Label**) with **radio buttons** for mutually exclusive selection. If the queue ever becomes multi-label, switch radios to checkboxes/chips and update the selector header to `Multi-intent · Select all that apply`.

Below is a proposed 6-family mapping for all **35** classes (6 + 7 + 6 + 7 + 5 + 4 = 35). Replace the IDs with Kiteway's exact production names while keeping the 4–7 family ceiling and sibling boundary hints:

| Family (Key) | Label (Proposed ID) | Inline Boundary Hint (shown beside option) |
|---|---|---|
| **1. Bookings & Reservations** (6) | `new_flight_booking` | Starting or completing a new air ticket |
| | `new_hotel_booking` | Starting or completing a new room stay |
| | `group_or_package_booking` | Multi-room, group block, or flight+hotel bundle |
| | `booking_confirmation_lookup` | Finding itinerary, PNR, or confirmation number |
| | `passenger_or_guest_info_update` | Name spelling, DOB, or contact info on existing booking |
| | `hold_or_fare_lock` | Holding an unpurchased fare or rate temporarily |
| **2. Changes, Cancellations & Disruptions** (7) | `flight_date_or_route_change` | Customer-initiated flight date, time, or airport change |
| | `hotel_date_or_room_change` | Customer-initiated stay date, room type, or guest count change |
| | `flight_cancellation` | Customer asks to cancel flight (use `refund_request` only if money back is the sole ask after already cancelled) |
| | `hotel_cancellation` | Customer asks to cancel stay (not change dates) |
| | `delay_or_missed_connection` | Active/imminent disruption causing missed leg or late arrival |
| | `airline_or_hotel_initiated_change` | Schedule change, overbooking, or cancellation started by carrier/property |
| | `rebooking_assistance` | Asking for replacement flight/hotel after a disruption |
| **3. Billing, Refunds & Credits** (6) | `refund_request` | Asking to issue a new refund (not checking an existing one) |
| | `refund_status` | Checking ETA or status of an already-submitted refund |
| | `charge_dispute_or_duplicate` | Unrecognized, double, or wrong-amount charge |
| | `receipt_or_invoice_request` | Copy of itemized receipt, tax invoice, or folio |
| | `voucher_or_travel_credit` | Issuing, locating, or applying credit/voucher balance |
| | `fees_and_fare_rules` | Asking policy/fee amount before cancelling or changing |
| **4. Airport, Check-In & Stay Experience** (7) | `check_in_or_boarding_pass` | Online check-in error or missing boarding pass |
| | `seat_selection_or_upgrade` | Assigning, changing, or upgrading flight seat |
| | `baggage_allowance_or_fees` | Weight, size, carry-on rules, or adding paid bags |
| | `lost_or_delayed_baggage` | Missing, delayed, or damaged checked luggage |
| | `hotel_check_in_or_out_policy` | Early check-in, late checkout, or front-desk arrival rules |
| | `room_preference_or_amenity` | Bed type, crib, parking, Wi-Fi, pool, or breakfast requests |
| | `special_assistance_or_accessibility` | Wheelchair, mobility, medical device, or dietary accommodation |
| **5. Loyalty, Account & App Access** (5) | `points_balance_or_expiration` | Checking current balance, expiry date, or activity log |
| | `points_redemption_or_missing_credit` | Using points or claiming unposted flight/stay credit |
| | `tier_status_and_benefits` | Qualifying criteria, perks, or status match questions |
| | `login_or_account_access` | Password reset, 2FA, locked account, or sign-in failure |
| | `profile_or_notification_settings` | Saved payment, email/SMS alerts, or account deletion |
| **6. Support, Feedback & Other Valid Intents** (4) | `travel_insurance_or_protection` | Adding, interpreting, or claiming travel protection policy |
| | `visa_or_entry_requirements` | Passport, transit visa, or entry-document rules |
| | `complaint_or_service_recovery` | Post-trip dissatisfaction seeking apology/goodwill (not active disruption) |
| | `other_travel_intent` | Valid English airline/hotel intent outside the 34 classes above — **never** corrupted, blank, non-English, or ambiguous-rule messages |

### Type-Ahead Filtering Rules
- Matches **label name, ID, family name, and curated synonym/trigger terms** (e.g., typing `pnr`, `folio`, `late checkout`, `double charge`, `mileage`).
- Keeps matching family headings visible while hiding empty families; never collapses matches into an unsorted flat dump.
- Shows a clear count (`3 matches`) and moves highlight to the first match so `ArrowDown` → `Space` is fast.
- On zero matches, displays: `No matching intent. Check wording or use Operational exits below` — never silently defaults or points to `other_travel_intent`.

---

## 3. Inline Guideline Behavior

Eliminate vanishing hover tooltips and external-wiki-only links. Provide two always-reachable layers that work identically with mouse and keyboard:

1. **Inline boundary hint (always visible inside the taxonomy):** One concise phrase directly under each label name (or expanded directly under the active/focused option if vertical density at 1280×800 is tight, with a small persistent `i` button beside every option). Moving the mouse away or tabbing forward never hides the rule for the currently selected/focused option.
2. **Collapsible Inline Guidelines Drawer (`G`):**
   - **Top quick-decision checklist** (4 scannable checks):
     1. Is the message readable English? *(If not → Operational exit)*
     2. Is it a genuine airline/hotel ask with a clear rule? *(If rule is missing/conflicting → `Flag guideline gap`)*
     3. Who initiated the change — customer vs carrier/property?
     4. Is it a new request vs status check on an existing request?
   - **Context-synced label card:** Selecting a label or pressing `D` / clicking its focusable `i` button updates the drawer to that label's full card without closing search, losing scroll, or resetting the draft:
     - **Include ("Label this"):** 1–2 short realistic travel snippets.
     - **Do not include ("Do not label this → use X instead"):** 1–2 near-miss snippets naming the exact sibling class.
     - **Multi-intent tie-breaker:** State Kiteway's single-intent precedence rule (e.g., *label the primary actionable ask requiring the agent's next step; if two asks are genuinely equal and unspecified, use `Flag guideline gap`*).
   - **Rule version stamp:** Show `Guide v2.4 · Updated YYYY-MM-DD` at the drawer header, with a subtle `Updated` pill on any label whose rule changed since the last release.
   - **Keyboard parity & focus restoration:** `G` toggles the drawer, `D` jumps to the active label's rule card, drawer has its own search field, and pressing `Esc` closes the drawer and returns focus to the exact label or button that opened it.

---

## 4. Keyboard-Shortcut and Input-Guard Grammar

Avoid assigning 35 arbitrary single-key bindings. Reserve bare single keys for **frequent, non-destructive navigation and lookups**, and put **commit/exit actions** behind modifiers so a stray keypress cannot overwrite data. Because frequency weights aren't supplied yet, map `1`–`6` to the **6 taxonomy families** (teams can optionally remap `1`–`6` later if telemetry confirms a tiny set of dominant intents).

| Key | Action | Scope / Guard |
|---|---|---|
| `/` | Focus taxonomy search input | Bare key — guarded; toggleable |
| `1`–`6` | Jump focus to Family 1–6 heading & expand if collapsed | Bare key — guarded; toggleable |
| `ArrowDown` / `ArrowUp` (or `J` / `K`) | Move highlight across visible labels | Arrows always work in list; `J`/`K` bare & guarded |
| `Space` | Select highlighted radio label | Standard focus control (no accidental submit) |
| `G` | Toggle Guidelines drawer | Bare key — guarded; toggleable |
| `D` | Open/sync Guidelines drawer to focused label card | Bare key — guarded; toggleable |
| `N` | Focus Note / Rationale textarea | Bare key — guarded; toggleable |
| `E` | Toggle/focus Operational exits strip (does **not** auto-select an exit) | Bare key — guarded; toggleable |
| `?` | Open/close Shortcuts legend (includes `Single-key shortcuts: On/Off` switch) | Bare key — guarded; toggleable |
| `Ctrl/Cmd + S` | Save current work as draft | Safe modifier — allowed inside Note textarea too |
| `Ctrl/Cmd + Enter` | Submit active label or active operational exit | Safe modifier — ignores `event.repeat`; blocked if validation fails |
| `Ctrl/Cmd + Z` | Undo last submitted item (reopens previous record) | **Guarded when any text input is focused** so native text Undo still works |
| `Esc` | Layered cancel: (1) close modal/popover, (2) clear & unfocus search input, (3) close Guidelines drawer & return focus, (4) never silently clear a draft or label | Always active |

### Input-Guard Rules (All Global Listeners)
Block bare single-key bindings (and queue-level `Ctrl/Cmd+Z`) whenever **any** condition is true:

1. **Editable focus:** `event.composedPath()[0]` or `document.activeElement` matches `input`, `textarea`, `select`, `[contenteditable=""]`, `[contenteditable="true"]`, `[role="textbox"]`, `[role="searchbox"]`, or `[role="combobox"]`.
2. **Open dialog/overlay:** Any `[aria-modal="true"]` dialog or shortcuts popover is open (except `Esc` to close it).
3. **Active IME composition:** `event.isComposing === true` **or** legacy `event.keyCode === 229` (prevents hijacking CJK/dead-key composition).
4. **Extra modifiers:** On bare single-key bindings, ignore when `event.ctrlKey || event.metaKey || event.altKey` is true.
5. **Key repeat:** Ignore `event.repeat === true` on `Submit`, `Undo`, `Save draft`, and drawer/exit toggles so a held key cannot chain-submit across the queue.
6. **User override:** Honor the `Single-key shortcuts: On/Off` preference (stored per user). When off, all bare keys (`/` `1`–`6` `J` `K` `G` `D` `N` `E` `?`) stop firing while `Tab`, arrows, `Space`, `Esc`, `Ctrl/Cmd+S`, `Ctrl/Cmd+Enter`, and mouse controls continue normally.

Display a calm inline cue in the footer whenever typing pauses shortcuts: `Shortcuts paused while typing`. When disabled by preference, show `Single-key shortcuts off`.

```js
function shouldIgnoreQueueShortcut(event, state, { allowInEditable = false } = {}) {
  if (event.isComposing || event.keyCode === 229) return true;
  if (event.repeat && state.isNonRepeatableAction) return true;
  if (state.modalOpen && event.key !== "Escape") return true;

  const target = event.composedPath?.()[0] ?? document.activeElement;
  const isEditable =
    target instanceof HTMLElement &&
    (target.matches("input, textarea, select, [contenteditable=''], [contenteditable='true']") ||
      ["textbox", "searchbox", "combobox"].includes(target.getAttribute("role") ?? ""));

  if (isEditable && !allowInEditable) return true;
  if (!state.singleKeyShortcutsEnabled && state.isBareSingleKey) return true;
  if (state.isBareSingleKey && (event.ctrlKey || event.metaKey || event.altKey)) return true;

  return false;
}
```

---

## 5. Escape-Hatch Separation

Operational exits stay **outside** the 35-label radio group, sit in a visually muted horizontal row below a divider labeled `Operational exits — does not assign an intent label`, and never compete with `other_travel_intent`.

- **Mutual exclusivity without destructive loss:** Clicking an operational exit temporarily switches the active commit target (submit button updates to `Submit exit: <name>`). Clicking a taxonomy label switches back. Preserve any typed note until submit or explicit clear.
- **No bare single-key exit selection:** `E` only focuses the strip; reviewers still select the specific exit deliberately and confirm with `Submit`.
- **Rationale gating:** Do **not** force multi-sentence notes on clear 35-label hits. Require short notes only where downstream teams need context.

| Exit Control | When to Use | Note / Input Requirement | Export `record_status` | `intent_label` |
|---|---|---|---|---|
| `Skip / Unclear` | Readable message, but reviewer lacks confidence or needs a second pass | **Required** short note explaining uncertainty | `pending_second_pass` | `null` |
| `Corrupted / Blank` | Empty text, mojibake, truncated payload, broken attachment-only record | Optional (quick chips: `Blank`, `Garbled encoding`, `Truncated`) | `excluded_corrupted` | `null` |
| `Unsupported language` | Non-English message outside task scope | Optional detected-language picker (`es`, `fr`, `other`, `unknown`) | `excluded_unsupported_lang` | `null` |
| `Flag guideline gap` | Readable English message where rubric is missing or two intents conflict | **Required** short note + optional candidate label IDs | `guideline_gap_pending` | `null` |
| *(Contrast: `other_travel_intent` in Family 6)* | Valid, readable English airline/hotel support intent not in the 34 named classes | Optional | `labeled` | `"other_travel_intent"` |

### Export Schema Separation

```json
{
  "item_id": "kw_0008421",
  "record_status": "excluded_unsupported_lang",
  "intent_label": null,
  "exit_code": "unsupported_language",
  "exit_note": "Detected Spanish; guest asking about hotel parking.",
  "candidate_labels": [],
  "guideline_version": "v2.4",
  "is_benchmark": false,
  "annotator_alias": "annotator_14",
  "submitted_at": "2026-12-27T19:41:29Z"
}
```

Training-export pipelines filter strictly on `record_status === "labeled"` (and `is_benchmark === false`, unless intentionally seeded). `excluded_corrupted`, `excluded_unsupported_lang`, `pending_second_pass`, and `guideline_gap_pending` route to data hygiene, language queues, second review, or the guideline backlog instead of polluting model classes.

---

## 6. Draft, Submit, and Undo States

No submission should overwrite silently with zero recovery. Model each record explicitly:

```text
Unseen ──(pick label / exit / note)──► Dirty (Unsaved)
  ▲                                       │       ▲
  │                              Ctrl+S / │       │ edit
  │                            auto-save  ▼       │
  │                                  Draft saved ─┘
  │                                       │
  │                      Submit (Ctrl+↵)  ▼
  │                              Validation check
  │                                ├── fail ──► Validation blocked (stays on item)
  │                                └── pass ──► Submitting (locked against repeat)
  │                                                ├── network error ──► Save failed (Retry)
  │                                                └── ok ──► Submitted + queue advances
  │                                                            (Undo bar shows prior item)
  │                                                                 │
  └───────────────────────── Undo (Ctrl+Z / click) ◄────────────────┘
                              (restores exact label/exit, note, scroll)
```

| State | Visual Indicator & Behavior |
|---|---|
| **Unseen / Loaded** | Empty selection, clean footer (`No changes`), `Submit` disabled until either 1 label or 1 exit is chosen. |
| **Dirty (Unsaved changes)** | Small amber/neutral dot beside `Unsaved changes`; warns on tab close or leaving the shift page. |
| **Draft saved** | Triggered explicitly via `Save draft` (`Ctrl/Cmd+S`) **or** calm debounced autosave while paused mid-item. Persists selection, exit choice, and note server-side (plus local fallback). Counted separately in top bar (`2 drafts` chip, filterable list so reviewers can jump back and finish) — **not** counted inside `64 / 300 submitted`. |
| **Validation blocked** | Triggered if `Skip / Unclear` or `Flag guideline gap` lacks its required short note, or if no choice is selected. Shows inline message directly beside the note field, moves focus there, and preserves all entered data. |
| **Submitting** | Primary button disables with inline progress indicator; `event.repeat` and double-clicks ignored. |
| **Submitted (Recoverable Undo)** | Advances smoothly to the next item (`#65`) while a persistent, non-blocking strip above the footer shows: **`#64 saved · refund_request — [Undo · Ctrl/Cmd+Z]`** (or `#64 exited · Unsupported language — [Undo]`). Keep Undo immediately accessible for the **most recently submitted item** until another submit replaces the cue (and allow opening any item from the current un-locked shift via a quiet `Recent` popover before batch close). |
| **Undone / Reopened** | Re-loads `#64` verbatim (exact label or exit, note text, candidate labels), decrements counter (`64 / 300 → 63 / 300`), and marks state `Draft saved` / `Dirty` until re-submitted. |
| **Save failed (Retryable)** | Keeps reviewer on `#64` with selection and note intact; displays an inline error banner with `Retry submit` and `Save local draft`. Never drops input or silently advances. |
| **Locked / Batch closed** | After shift/batch finalization (or dual-blind lock), direct Undo closes and edits route through adjudication so historical splits stay auditable. |

---

## 7. Blind QA-Item Handling

Removing the faint `Audit check` badge is only half the fix — every structural, network, and behavioral tell must disappear so QA checks stay diagnostically valid.

### Live Queue Parity Checklist
- **Visual parity:** Identical borders, font weight, spacing, header layout, and footer controls. Zero badges, icons, or tints marking gold/benchmark records.
- **Metadata parity:** Identical opaque queue ID format (`Item #64`), identical timestamp formatting, and identical channel/product tags (strip synthetic prefixes, blank ticket IDs, older date ranges, or test names).
- **Network / client payload hygiene:** Never send `is_benchmark`, `gold_label`, `qa_set_id`, or `audit_flag` to the reviewer's browser. Match responses against benchmark keys strictly server-side after submission.
- **Interaction & Undo parity:** Identical render speed, identical submit latency, identical confirmation cue (`#64 saved`), and identical Undo behavior. Disabling Undo or adding an extra confirmation prompt on QA items immediately gives them away.
- **Natural mixing:** Distribute QA items across the whole 300-item shift rather than clustering them at the start or end. Keep the share of QA items as a plain team-chosen calibration parameter rather than a hardcoded guess.
- **No mid-shift reveals:** Never show `Correct`, `Incorrect`, or gold answers item-by-item during an active shift. Live reveals teach surface tells instead of measuring guideline understanding.

### Coaching & Dual-Blind Hygiene
- **Dual-blind independence:** On items assigned to multiple reviewers, hide peer labels, rationales, and identities completely until both submissions are locked.
- **Post-batch coaching review:** Surface missed benchmark items calmly in a separate post-shift or weekly review screen showing the message, the reviewer's pick, the reference rule passage from `Guide vX.Y`, and a root-cause choice (`Rubric ambiguity / Update guide` vs `Annotator error` vs `Corrupted / Edge-case data`). Do not frame QA checks as punitive traps or surprise scorecards.
- **Export isolation:** Tag gold records server-side with `is_benchmark: true` and `qa_set_id` so downstream training splits exclude them unless deliberately included as seed examples.

---

## 8. Shift Pacing (300 Messages / Shift)

Replace the tiny `%` readout with concrete remaining work, calm block pacing, and fatigue-safe defaults:

- **Concrete progress (top bar):** Show **`64 / 300 submitted`** with a subtle horizontal bar, quiet secondary text (`236 left`), and a separate `2 drafts` chip. Remove standalone `%` corners, countdown timers, items-per-minute trackers, streak counters, and speed-linked badges that pressure reviewers into guessing on tough items.
- **Chunked blocks & quiet break cues:** Split the 300-item shift into gentle blocks (for example, **50–75 items per block**, giving 4–6 natural pause points — tune the exact block size to Kiteway's shift hours and message length). At a block boundary, render a **non-blocking inline banner** rather than a nagging modal popup:
  > *Block 1 complete (60 / 300). Good spot for a quick stretch or water break — your drafts stay saved.* `[Take a break]` `[Continue]`
- **Pause / Resume shift:** Clicking `Pause shift` (or `Take a break`) cleanly pauses any internal session timer, replaces the active message with a neutral rest screen (preventing shoulder-surfing and visual fatigue), preserves every draft intact, and resumes right where the reviewer left off (`Ready to resume · 240 left`). Do not penalize pause duration in reviewer metrics.
- **End-of-shift draft check & calm summary:** When reaching item 300, if any drafts remain open, display a quiet checklist (`2 drafts pending — review before closing shift`) so parked items are resolved instead of dropped. On close, display plain operational totals only:
  - `Submitted intents: 286`
  - `Operational exits: 8 (Corrupted: 3 · Unsupported lang: 4 · Skip: 1)`
  - `Flagged guideline gaps: 6`
  - `Remaining drafts: 0`
  *(No accuracy guesses, speed rankings, or gamified badges.)*
