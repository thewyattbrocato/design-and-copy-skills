Here is the redesigned layout and interaction spec for Kiteway Travel’s 35-label intent-classification queue. No unconfirmed metrics, agreement targets, or injection rates are assumed; operational thresholds (block size, undo window, QA ratio) are framed as configurable starting points.

---

## 1. Screen Structure

Fit the primary workspace inside **1280×800** with independent scrolling per pane so the message, label picker, and guidelines never push each other off screen. Omit unrelated evaluation chrome (no A/B blinding notice, no adjudication columns, no peer-label preview).

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│ TOP BAR (48px, persistent)                                                   │
│ Kiteway Intent Queue · v2.4   [Block 2: 24/60 · Shift 84/300 ▓▓▓░░]          │
│                               Drafts (2) · [?] Shortcuts · [G] Guidelines    │
├───────────────────────────┬──────────────────────────┬───────────────────────┤
│ SOURCE PANE (36%)         │ LABEL PICKER (38%)       │ GUIDELINE DRAWER (26%)│
│ Message #142  (Draft)     │ Single label · pick 1    │ Rulebook · v2.4  [×]  │
│ Channel: Hotel chat       │ [/] Filter 35 labels...  │ Search rules...       │
│ ───────────────────────── │ ──────────────────────── │ ───────────────────── │
│                           │ ▾ Booking & Res. (6)     │ ACTIVE LABEL          │
│  Support message body     │   ○ New reservation      │ billing.refund_status │
│  60–75ch max measure      │   ○ Modify dates         │                       │
│  line-height: 1.6         │   ○ ...                  │ Use when: customer    │
│  Scrolls independently    │ ▾ Flights & Disrupt. (6) │ asks progress on an   │
│                           │ ▾ Baggage & Property (6) │ existing/approved     │
│  (Optional metadata:      │ ▾ Billing & Refunds (6)  │ refund.               │
│   channel, locale,        │   ● Refund status  [!]   │                       │
│   timestamp — NO QA tag)  │     ↳ vs Refund request  │ Do not use when:      │
│                           │ ▾ Account & Loyalty (6)  │ requesting a new      │
│  [Optional note box]      │ ▾ Info, Feedback &       │ refund (use           │
│  "Shortcuts paused while  │   Fallback (5)           │ billing.refund_req.)  │
│   typing" shown on focus  │                          │                       │
│                           │                          │ [Examples] [Checklist]│
├───────────────────────────┴──────────────────────────┴───────────────────────┤
│ NON-BLOCKING STATUS / UNDO STRIP (when active, 36px)                         │
│ #141 saved as baggage.lost_or_delayed · [Undo (Ctrl/Cmd+Z)]         [Dismiss]│
├──────────────────────────────────────────────────────────────────────────────┤
│ BOTTOM ACTION BAR (56px, pinned)                                             │
│ Exits (not model classes): [Skip/Unclear] [Corrupted/Blank] [Non-English]    │
│                            [Flag guideline gap]                              │
│                                     [Save Draft]  [Submit & Next →]          │
└──────────────────────────────────────────────────────────────────────────────┘
```

### Pane roles & responsive fallback
- **Top bar:** Queue name, active rulebook version (`v2.4`), concrete shift and block counts with a thin progress bar, `Drafts (n)` drawer link, `Shortcuts` toggle/legend (`?`), and `Guidelines` drawer toggle (`G`).
- **Source pane:** Full message text constrained to `60–75ch` (`line-height: 1.6`) with neutral metadata (record ID, channel, timestamp, thread turn if needed). Optional short note input anchored below the message; expands only when populated or required by an exit. **No QA badge, no confidence meter, no peer pick.**
- **Label picker pane:** Independent vertical scroll. Sticky header holds the single-label rule statement and type-ahead filter input. Bottom of the picker stays visually above the pinned action bar so operational exits never blur into valid classes.
- **Guideline drawer:** Persistent right column on viewports `≥ 1200px` (collapsible via `G` or `[×]`). Below `1200px`, collapses by default to a keyboard-reachable slide-over drawer so the source message and taxonomy stay readable without horizontal overflow.
- **Undo strip & action bar:** Separate left-aligned operational exits (muted outline/neutral styling, divider gap) from right-aligned `Save Draft` (secondary) and `Submit & Next` (primary). Nothing auto-submits on label click.

---

## 2. Label Taxonomy Grouping

Replace the flat 35-item alphabetical radio list with a **2-level taxonomy: 6 named families of 5–6 labels each** (35 total). The sample below illustrates how Kiteway’s real 35 airline and hotel intents should be mapped and ordered by workflow frequency rather than alphabet.

### Selector header & multi-intent rule
- Pin right above the filter: **`Single label — select the primary intent`** (radio buttons enforce mutual exclusivity).
- Provide a short inline tie-break line beside the header: *If a message has two intents, pick the one requiring immediate operational action first; see Checklist (`G`) for ties.*
- Include **instant type-ahead filtering** (`/`): matches label name, slug, synonym keywords (e.g., typing `"folio"` matches `billing.invoice_or_tax_receipt`; `"wheelchair"` matches `flight.special_assistance`), and family heading. Pressing `↑`/`↓` moves focus through filtered radios; `Space`/`Enter` selects the highlighted radio without submitting the record. Clear query with `Esc` (first press clears query; second press exits input focus).
- Show **concise boundary hints** directly beneath easily confused siblings so reviewers catch distinctions before opening the drawer.

### Representative 35-label grouping (6 families)

| Family | # | Sample intent labels (radio buttons) | Inline sibling boundary hints |
|---|---|---|---|
| **Booking & Reservations** | 6 | `booking.new_reservation` · `booking.modify_dates` · `booking.modify_guests_or_pax` · `booking.room_or_seat_upgrade` · `booking.cancel_reservation` · `booking.confirmation_resend` | *Room/seat upgrade* = higher tier; same-cabin seats go under *Flights → Seat selection*. |
| **Flights & Disruptions** | 6 | `flight.delay_status` · `flight.cancelled_rebook` · `flight.missed_connection` · `flight.seat_selection` · `flight.checkin_boarding_pass` · `flight.special_assistance` | *Delay status* = status/ETA only; active rebooking after a cancellation goes to *Cancelled/rebook*. |
| **Baggage & Property Issues** | 6 | `baggage.lost_or_delayed` · `baggage.damaged_or_pilfered` · `baggage.allowance_or_fees` · `hotel.early_late_checkin` · `hotel.room_issue_or_cleanliness` · `hotel.amenities_and_policies` | *Lost/delayed* = missing bag; *Damaged/pilfered* = broken or missing contents. *Room issue* = in-stay fix, not post-stay refund claim. |
| **Billing, Refunds & Credits** | 6 | `billing.charge_dispute` · `billing.refund_status` · `billing.refund_request` · `billing.travel_credit_voucher` · `billing.invoice_or_tax_receipt` · `billing.promo_code_issue` | *Refund status* = tracking an existing refund; *Refund request* = asking for a new refund. |
| **Account, Loyalty & Access** | 6 | `account.login_or_2fa` · `account.profile_correction` · `account.passport_or_docs` · `loyalty.points_balance_or_missing` · `loyalty.tier_or_benefits` · `account.delete_or_privacy` | *Profile correction* = account contact info; traveler name mismatch on a booked ticket belongs under booking/flight modification. |
| **Info, Feedback & Fallback** | 5 | `info.visa_or_entry_rules` · `info.partner_or_policy_question` · `feedback.complaint_service` · `feedback.compliment_or_suggestion` · `intent.other_in_scope` | *Complaint (service)* = no active refund/rebook ask. **`intent.other_in_scope` = readable English travel intent only — never blank, corrupted, or non-English rows.** |

*Total: 6 + 6 + 6 + 6 + 6 + 5 = **35 labels**.*

- All 6 groups default to **expanded** on `≥ 1280px` using compact single-line rows (or two-column sub-grid inside wider panes) so experienced reviewers scan without clicking accordion headers; individual groups can collapse manually and persist across the shift.
- Place `intent.other_in_scope` inside the final family with a subtle `Note required` chip, never beside operational exits.

---

## 3. Inline Guideline Behavior

Replace hover-only tooltips with a **keyboard- and mouse-reachable inline guideline drawer** that never disappears when the pointer moves.

- **Active-label pinning:** Hovering previews a label’s definition lightly; focusing (via keyboard) or clicking/selecting **pins** that label’s rule card at the top of the drawer until another label is focused/selected. Moving the mouse back to the source message keeps the rule visible so reviewers can compare phrases word-for-word.
- **No external wiki dependency:** Every label’s concise rule lives inline. An external link may exist only as a secondary changelog reference (`Full release notes ↗`), never as the sole definition.
- **Fixed card structure (mid-shift lookup speed):**
  1. **Rulebook version stamp** at top (`v2.4 · updated 2026-12-10`) plus a quiet `Changed in v2.4` tag on newly edited rules so returning reviewers spot updates immediately.
  2. **Quick decision checklist** (collapsible top block): 3–4 priority rules (e.g., actionable disruption beats general complaint; refund ask beats refund status; unreadable text goes to exit row, not `Other`).
  3. **Active label definition:** One-sentence observable criterion, **Label this** (1–2 short realistic message snippets), and **Do not label this** (1–2 counter-examples naming the sibling label that wins instead).
  4. **In-drawer rule search** independent of the label filter so reviewers can query concepts like `"voucher expired"` or `"double charge"` without losing their active selection.
  5. **Direct escalation link:** `Rule unclear for this message? Flag guideline gap` opens the `Flag guideline gap` exit pre-linked to the currently pinned label and rule version.

---

## 4. Keyboard-Shortcut & Input-Guard Grammar

Assign **bare single keys only to high-frequency non-destructive actions** (do not invent 35 conflicting single-letter label shortcuts). Keep rare/destructive actions behind modifiers, the filter input, or pointer clicks.

### Keybinding table

| Scope | Key | Action | Rationale |
|---|---|---|---|
| **Category quick-jump** | `1`–`6` | Jump focus to family 1–6 & expand if collapsed | 6 compact keycaps printed on family headers; avoids memorizing 35 keys |
| **Option navigation** | `↑` / `↓` (or `J` / `K`) | Move radio focus across visible labels | Works whether all 6 groups or filtered subset are shown |
| **Label selection** | `Space` | Select currently focused radio label | Explicit select without submitting |
| **Filter** | `/` | Focus type-ahead label filter | Fastest path to any of the 35 labels |
| **Guideline drawer** | `G` | Toggle / focus inline guideline drawer | Check definitions without touching mouse |
| **Note input** | `N` | Focus optional reviewer note field | Keeps bare keys paused while typing |
| **Shortcut sheet** | `?` | Open shortcut legend + toggle bare keys off | Discoverable and respects accessibility needs |
| **Save draft** | `Ctrl/Cmd + S` | Save current work as draft (`preventDefault`) | Works even when note or filter is focused |
| **Submit & advance** | `Ctrl/Cmd + Enter` | Submit active label/exit and load next item | Modifier prevents accidental Enter submits mid-scan |
| **Undo last submit** | `Ctrl/Cmd + Z` | Restore previous submitted record *(outside text inputs)* | Avoids overriding native text undo inside note/filter fields |
| **Dismiss / unfocus** | `Esc` | Close modal → clear filter → blur input (in that order) | Predictable layered exit |

### Input-guard rules (must hold on every global listener)
1. **Editable-target exclusion:** Ignore bare single-key shortcuts (`1`–`6`, `J`, `K`, `G`, `N`, `/`, `?`, `Space`) when `document.activeElement` (or `event.target`) matches `input`, `textarea`, `select`, `[contenteditable="true"]`, `[role="textbox"]`, or sits inside an open dialog (`[role="dialog"]`, `[aria-modal="true"]`).
2. **IME composition guard:** Ignore all shortcut handlers when `event.isComposing === true` **or** `event.keyCode === 229` (legacy Safari/IME fallback).
3. **Key-repeat suppression:** Ignore `event.repeat === true` on `Submit & Next`, `Save Draft`, `Undo`, `Skip`, and drawer toggles so a held key cannot blow through multiple queue items.
4. **Modifier isolation:** Ignore bare-key bindings if `event.ctrlKey`, `event.metaKey`, or `event.altKey` is `true` so browser shortcuts (`Cmd+G`, `Ctrl+K`, etc.) remain intact.
5. **Text-undo protection:** Inside text inputs, let native browser `Ctrl/Cmd+Z` undo typing. Only trigger queue-level `Undo` when focus is outside editable text fields, or by clicking the `Undo` button in the status strip.
6. **Visible guard status & opt-out:** Show a calm micro-label beside the note/filter field when focused (*`Shortcuts paused while typing`*). Include a persistent preference toggle inside `[?]` (`Enable single-key shortcuts: On / Off`) so reviewers using assistive tech or alternate layouts can disable bare keys entirely while keeping modifier chords.

---

## 5. Escape-Hatch Separation

Remove operational exits from the taxonomy entirely so `intent.other_in_scope` stops absorbing garbage data.

### Bottom-left exit controls (visually separated by divider + neutral styling)

| Exit button | When to use | Note / metadata requirement | Export `record_status` | Included in intent-model training split? |
|---|---|---|---|---|
| **`Skip / Unclear`** | Valid-looking message, but reviewer lacks confidence or needs a second pass | Short required note (what is unclear) | `skipped_unclear` | **No** — routed to re-label / adjudication |
| **`Corrupted / Blank`** | Empty text, mojibake, truncated string, broken HTML payload | Optional subtype select (`blank` / `encoding` / `truncated`); free text optional | `excluded_corrupted` | **No** — data-pipeline defect log |
| **`Non-English`** | Outside task language scope (even if intent looks guessable) | Optional detected-language dropdown; free text optional | `excluded_language` | **No** — routed to multilingual queue if available |
| **`Flag guideline gap`** | Readable English message where two rules conflict or no label clearly fits | Short required note + auto-attaches pinned candidate label & `guideline_version` | `guideline_gap_pending` | **No** — sent to taxonomy/guideline backlog |
| *(Taxonomy class)* **`intent.other_in_scope`** | Readable English, genuine travel-support intent not in the 34 named intents | Short required note naming the missing intent topic | `labeled` (`label: "intent.other_in_scope"`) | **Yes** (real model class) |

**Mutual exclusivity & submit rule:** Clicking any operational exit highlights it with an explicit text chip (`Exit selected: Corrupted / Blank — will not assign a model label`), clears any active taxonomy radio selection (keeping the prior selection in memory so canceling the exit restores it), and switches the primary CTA label to `Log Exit & Next →`. Switching back to a taxonomy radio clears the exit.

### Representative exported record schema
```json
{
  "record_id": "msg_10482",
  "record_status": "labeled",
  "label": "billing.refund_status",
  "exit_reason": null,
  "exit_subtype": null,
  "reviewer_note": "",
  "guideline_version": "2.4",
  "draft_saved_at": null,
  "submitted_at": "2026-12-27T19:45:12Z",
  "undo_count": 0,
  "is_benchmark": false
}
```
For exits, `label` is always `null` (never `"other"`). `is_benchmark` is appended **only server-side during export** so QA items are excluded from training splits unless deliberately seeded.

---

## 6. Draft / Submit / Undo States

Replace immediate irreversible overwrite on submit with an explicit draft lifecycle and a visible Undo buffer.

| State | Visual indicator | Allowed actions | Queue counter effect |
|---|---|---|---|
| **Unstarted** | Neutral header, empty radio group, `Submit` disabled | Select label, choose exit, save note, toggle guidelines | Not counted in completed |
| **Editing (Unsaved)** | Subtle `Unsaved changes` text beside record ID; `Save Draft` enabled | Switch label/exit, `Save Draft`, `Submit & Next` (if valid + required note met) | Not counted |
| **Draft Saved** | `Draft saved · HH:MM` pill; listed under top-bar `Drafts (n)` | Keep editing, jump to next item (`Next without submitting`), reopen later from `Drafts`, or `Submit & Next` | Counted under `Drafts (n)`, **not** shift completion |
| **Submitting** | Primary button locked (`Saving…`), keyboard submit & repeat blocked | Wait for server ack (prevents duplicate writes) | Pending |
| **Submitted (Undo Window Active)** | Advances to next item; persistent bottom strip displays `#141 saved as billing.refund_status · Undo (Ctrl/Cmd+Z)` | Work on next item immediately, OR click `Undo` / press `Ctrl/Cmd+Z` (outside text inputs) | Incremented (`85 / 300`) |
| **Undone / Reopened** | Restores record `#141` in full (prior label or exit, subtype, note text, scroll position) with `Reopened from Undo` notice | Edit and re-submit, save as draft, or switch to an exit | Decremented (`84 / 300`) until re-submitted |
| **Committed** | Undo strip clears after configurable window (or when next item commits if single-slot buffer; configurable as 1-item or multi-item stack) | Accessible later only via supervisor/audit reopen, not accidental queue keypress | Locked in shift count |
| **Save / Submit Failed** | Inline error banner in action bar preserving every selection & note in memory | `Retry` or `Save Draft locally` (never wipes form or silently drops data) | Unchanged |
| **Conflict (Stale Version)** | Inline notice if record changed server-side while open | Reload current state or save note for review; never silently overwrites | Unchanged |

- **Autosave safety net:** Optionally persist dirty edits locally as a recovery draft if a tab crashes or reviewer pauses mid-record, clearly labeled `Recovered unsaved draft — Review before submitting`.
- **No blind double-advance:** `Submit` remains disabled while an exit or `intent.other_in_scope` is missing its required note, showing an inline prompt directly above the button (`Add a brief note explaining why this is unclear`).
- **Drafts queue & shift exit:** Leaving mid-shift prompts only if there are unsaved changes (not yet drafted) — `Save Draft & Pause` saves cleanly so reviewers never lose half-read messages.

---

## 7. Blind QA-Item Handling

Remove the faint `Audit check` badge permanently. Visible QA markers corrupt both reviewer behavior and dataset validity.

### Live-queue parity checklist
- **Zero visual tells:** No `Audit check`, `Gold`, `Honeypot`, or `QA` badge, no altered border/opacity, no different typography or metadata fields, no distinct spacing or icon.
- **Zero API / DOM leaks:** Do not send `is_benchmark`, `expected_label`, `qa_id`, or `audit_flag` to the browser payload, DOM attributes, CSS classes, or analytics events. Match QA items strictly server-side against record IDs.
- **Zero behavioral tells:** Identical keyboard shortcuts, loading timing, `Save Draft` availability, `Flag guideline gap` availability, and `Undo` window as ordinary items. Never block `Undo` or trigger a slower response on a QA item. (Score the final committed label once the undo window closes.)
- **Included normally in counts:** QA items increment the shift/block counter identically so reviewers cannot spot them via skipped numbers or sudden counter jumps.
- **Random dispersion:** Draw benchmark checks from ordinary record IDs distributed randomly across blocks rather than clumped at fixed intervals (e.g., never "every 20th item").

### Post-shift reveals & coaching framing
- **No mid-shift pass/fail popups:** Holding back item-level reveals until after the batch closes (or a dedicated calibration session) prevents reviewers from memorizing surface tells or treating QA as a gotcha quiz.
- **Calm calibration review view:** Surface disagreements on benchmark items separately as alignment coaching — showing the source message, the reviewer’s committed pick, the benchmark label, and the exact guideline passage side by side.
- **Audit the benchmark itself:** If multiple reviewers select `Flag guideline gap` or pick the same alternative intent on a benchmark item, route that benchmark record to guideline review rather than counting it as reviewer error.
- **Clean export isolation:** Server-side export tags benchmark records with `is_benchmark: true` and keeps them out of training splits unless explicitly pulled into a seed/eval set.

---

## 8. Shift Pacing

Replace the lone `%` counter with concrete progress counts, structured blocks, and calm fatigue breaks that do not reward rushing.

### Progress display (top bar)
- Show concrete remaining counts: **`Block 2: 24 / 60 · Shift: 84 / 300`** alongside a thin, muted linear progress bar (no spinning rings or loud percentage badges).
- Show neutral secondary counters in a compact popover or top-bar hover/click (`Drafts: 2 · Skipped: 4 · Flagged: 3`) — informational only, never styled as penalties.

### Block cadence & break prompt
- Split the 300-item shift into manageable blocks as a **configurable starting point** (e.g., **5 blocks of 60 items**, fitting comfortably inside a 50–75 item block guideline, with 6×50 or 4×75 as straightforward alternatives).
- At the end of each block (after item `60`, `120`, `180`, `240`), display a **calm, non-blocking break card** in the queue area instead of auto-loading item `61`:
  - Message: *`Block 2 complete (60 / 60). 180 items left in this shift.`*
  - Neutral summary: count labeled, drafts waiting, exits logged, guideline gaps flagged.
  - Two clear buttons: **`Take a break`** (pauses session cleanly, preserves drafts, clears active undo strip once committed) and **`Start Block 3`** (no lockouts, no countdown wait gate, no guilt wording).
- **What stays out:** No clicks-per-minute targets, no countdown timers, no streak flames, no leaderboards, and no bonus badges tied to raw speed — all of which push reviewers to guess on ambiguous messages rather than check the guideline drawer.
- **Clean resume across sittings:** Reviewers can stop mid-block, leave drafts saved, and return later straight to their exact block position (`Resume at item 142 · 2 drafts saved`).

---

## Quick Verification Checklist Against Original Defects

- **35 ungrouped radio buttons** → 6 named families (5–6 labels each), single-label rule header, `/` type-ahead filter, sibling boundary hints.
- **Vanishing hover tooltips** → Persistent collapsible inline guideline drawer pinned on focus/selection, version-stamped, searchable, with `Label this / Do not label this` examples.
- **`Other` polluted by broken inputs** → Separate bottom-left exit row (`Skip / Unclear`, `Corrupted / Blank`, `Non-English`, `Flag guideline gap`) with distinct export statuses; `intent.other_in_scope` reserved strictly for valid English travel intents.
- **No draft or undo** → Full state machine (`Draft Saved`, `Undo` strip naming prior record & label, `Ctrl/Cmd+Z` guarded outside text fields, `event.repeat` + in-flight submit locks, save-error recovery).
- **Visible `Audit check` badge** → Stripped from UI, API, DOM, and timing; randomized server-side matching; deferred coaching review; `is_benchmark` isolated only in export.
- **Bare `%` over 300 items with no breaks** → Concrete block + shift counts (`24 / 60 · 84 / 300`), calm non-blocking break card between blocks, no speed pressure or timers.
