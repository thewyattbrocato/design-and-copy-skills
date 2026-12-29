Below is a complete UX, interaction, and data-contract specification for Kiteway Travel’s 35-label intent-classification workspace (300 messages/shift).

---

## 1. Screen Structure

A fixed-viewport (`100vh`) **three-pane workspace** with independent vertical scrolling per pane, eliminating page-level scroll fighting and hover hunting.

```text
+---------------------------------------------------------------------------------------------------+
| Kiteway · Intent v2.4 | [■■][■░][  ][  ][  ][  ] Batch 2/6 · 18/50 (68/300) | Saved 2s | Pause | ?|
+---------------------------------+-----------------------------------+-----------------------------+
| LEFT: Source Message (34–38%)   | CENTER: Taxonomy & Actions (38–42%)| RIGHT: Inline Guide (22–26%)|
|                                 |                                   |                             |
| Channel: Chat · Turns: 2        | [ / Filter labels, synonyms…    ] | D5 · Lost/damaged bag  [Pin]|
| Received: 14:12 · Locale: en-US | --------------------------------- | Updated 6d ago · baggage_err|
| [Raw bytes (r)]  [Collapse hdr] | A · Flights: Booking (f1–f6)      |                             |
| ------------------------------- | B · Flights: Disruption (d1–d6)   | Definition:                 |
| Customer message (60–68ch,      |   [d4] Baggage allowance          | Checked or carry-on item    |
| 15–16px / 1.55 line height):    | > [d5] Lost, delayed, or damaged  | missing, late, or broken... |
|                                 |        Missing, late, broken bag  |                             |
| "My checked bag didn't arrive   |   ...                             | Use when: • ... • ...       |
|  on KW412 to Austin..."         | C · Hotels: Booking (h1–h6)       |                             |
|                                 | D · Hotels: Stay Issues (s1–s4)   | Don't confuse with:         |
| ------------------------------- | E · Payments & Refunds (p1–p5)    | [D4 Baggage allowance] ->   |
| v Quoted thread / footer (dim)  | F · Account & Loyalty (l1–l5)     | [D3 Rebook disruption] ->   |
|                                 | G · Cross-Cutting (o1–o3)         |                             |
|                                 | --------------------------------- | Examples (+ / -):           |
|                                 | CAN'T CLASSIFY · EXCLUDE (x1–x5)  | + "No suitcase at belt 3"   |
|                                 | [x1] Corrupted  [x2] Blank        | - "How much for a 2nd bag?" |
|                                 | [x3] Non-English [x4] PII/Abuse   |                             |
|                                 | [x5] Unclassifiable / Escalate    | Multi-intent tie-breaker:   |
| ------------------------------- | --------------------------------- | Active unresolved issue wins|
| Recent (20) · Drafts (1)        | Toast: Submitted D5 · [Undo · z]  |                             |
+---------------------------------+-----------------------------------+-----------------------------+
| ACTION DOCK (60px): Intent · D5 Lost/damaged bag | [ ] Uncertain  | Draft | Skip | Submit & Next  |
+---------------------------------------------------------------------------------------------------+
```

### Pane sizing & responsive breakpoints

| Breakpoint | Layout behavior |
|---|---|
| **`≥ 1440px`** | All 3 panes visible. Center pane may render label groups in 2 compact columns (`f–d–g` left, `h–s–p–l` right) so almost all 35 labels fit above the fold. |
| **`1280–1439px`** | All 3 panes visible (`35% / 41% / 24%`, Right Guide min `280px`). Center pane renders single-column grouped rows for comfortable label names and micro-glints. |
| **`1024–1279px`** | Left + Center stay side-by-side (`44% / 56%`). Right Guide becomes a persistent slide-over drawer (`Guide` tab, stays open if pinned — never degrades back to hover tooltips). |

### Key structural rules
- **Top bar (48px):** Queue name + version, segmented **6-batch progress bar** (50 items each, break ticks between batches), batch & shift counters, live save-state pill, `Pause` break control, `?` shortcut overlay toggle. **Never displays** any QA, benchmark, difficulty, or source-table indicator.
- **Left pane:** Uniform metadata strip (renders `—` when a field is absent rather than omitting the field), readable message body, always-available **`Raw bytes` toggle (`r`)** for inspecting mojibake/HTML dumps/zero-width chars, explicit empty-body rendering (`[Empty message body — 0 printable characters · 0 bytes]`), collapsed quoted thread/signature block, and a collapsible **`Recent (20) / Drafts / Deferred`** drawer at the bottom.
- **Center pane:** Type-to-filter bar on top, fixed-order 7-group taxonomy in the primary surface, and a visually detached **Exclusion Tray** below a horizontal rule and `20px` gap.
- **Right pane:** Persistent inline guideline card bound to focus/selection (and optional `Pin to compare`).
- **Action dock (60px):** Left shows a color-coded outcome chip (`Intent · …` vs `Exclude · …` vs `No selection`) plus an optional `Uncertain` checkbox (adds metadata without replacing the label) and `Mixed language` flag; right holds `Save Draft`, `Skip for now`, and primary `Submit & Next`.

---

## 2. Label Taxonomy Grouping (35 Real Model Classes)

*(The 35 label names below are a concrete Kiteway travel-support example structured to your exact 35-class budget. Swap in your existing 35 production slugs 1:1 while preserving the 7-group hierarchy and `G3` vs escape-hatch boundary.)*

**Ordering invariant:** Never reorder groups or labels dynamically by shift frequency or recency. Fixed spatial positions build muscle memory across 300 items.

Each row shows: **chord badge** · **plain-language label** · **4–7 word always-visible micro-glint** · **active state** (left accent bar + tinted fill + checkmark, replacing bare radio circles).

### Group A — Flights: Booking & Changes (`f`, 6 labels)
| Key | Label | Micro-glint |
|---|---|---|
| `f1` | New flight booking | Search, quote, or book a flight |
| `f2` | Change flight date or route | Voluntarily modify time, date, or airport |
| `f3` | Cancel flight reservation | Voluntarily cancel an upcoming flight |
| `f4` | Passenger name or detail edit | Fix spelling, DOB, gender, or passport |
| `f5` | Seat selection or upgrade | Pick seat, legroom, or cabin upgrade |
| `f6` | Flight fare or fee quote | Fare rules, pricing, or change fees |

### Group B — Flights: Day-of-Travel & Disruptions (`d`, 6 labels)
| Key | Label | Micro-glint |
|---|---|---|
| `d1` | Check-in or boarding pass | Online check-in, mobile pass, kiosk |
| `d2` | Flight status or schedule | Delay check, gate, arrival/departure time |
| `d3` | Rebook after disruption | Airline delay, cancel, or missed connect |
| `d4` | Baggage allowance or add-on | Weight limits, carry-on rules, buy bag |
| `d5` | Lost, delayed, or damaged bag | Missing, late, or broken checked luggage |
| `d6` | Special assistance or items | Wheelchair, pet, minor, sports equipment |

### Group C — Hotels: Booking & Stay Changes (`h`, 6 labels)
| Key | Label | Micro-glint |
|---|---|---|
| `h1` | New hotel booking | Availability, quote, or book a room |
| `h2` | Modify hotel reservation | Change dates, room type, or guests |
| `h3` | Cancel hotel reservation | Voluntarily cancel an upcoming stay |
| `h4` | Early check-in or late check-out | Adjust arrival or departure window |
| `h5` | Room preferences or amenities | Bed type, floor, crib, Wi-Fi, parking |
| `h6` | Property policy or info | Resort fee, pet rule, shuttle, address |

### Group D — Hotels: Stay Issues & Requests (`s`, 4 labels)
| Key | Label | Micro-glint |
|---|---|---|
| `s1` | Reservation missing at check-in | Hotel can’t find booking or overbooked |
| `s2` | Room quality or maintenance | Cleanliness, noise, HVAC, broken item |
| `s3` | Staff or front-desk complaint | Service behavior or front-desk dispute |
| `s4` | Lost item left at hotel | Valuables or belongings left in room |

### Group E — Payments, Refunds & Invoices (`p`, 5 labels)
| Key | Label | Micro-glint |
|---|---|---|
| `p1` | Refund status or request | Track or ask for money returned |
| `p2` | Travel credit or voucher | Issue, check balance, or redeem credit |
| `p3` | Billing error or duplicate charge | Wrong amount or double charge |
| `p4` | Payment or checkout error | Declined card, promo fail, split pay |
| `p5` | Receipt, folio, or tax invoice | Copy of receipt, VAT, or hotel folio |

### Group F — Account, Loyalty & Alerts (`l`, 5 labels)
| Key | Label | Micro-glint |
|---|---|---|
| `l1` | Login, password, or access | Locked account, MFA reset, email verify |
| `l2` | Profile or contact update | Update email, phone, or traveler list |
| `l3` | Loyalty points or tier status | Missing points, tier match, redemption |
| `l4` | Travel insurance or protection | Coverage terms, add plan, claim link |
| `l5` | Notifications or privacy request | Unsubscribe, alerts, data export/delete |

### Group G — Cross-Cutting & General (`o`, 3 labels)
| Key | Label | Micro-glint |
|---|---|---|
| `o1` | Travel documents or visa info | Passport validity, entry or health rules |
| `o2` | Compliment or general feedback | Praise, survey, non-actionable comment |
| `o3` | **Other in-scope travel inquiry** | Valid English travel ask not in 1–34 *(note required)* |

**Total: 6 + 6 + 6 + 4 + 5 + 5 + 3 = 35 real intent labels.**
`o3` is explicitly renamed from bare `Other`, requires a 1-line note describing the missing intent (feeding taxonomy v2.5 discovery), and is never used for bad/blank/non-English messages.

---

## 3. Inline Guideline Behavior

Hover-only tooltips are **banned** across the entire screen (no `title=""` definitions, no vanishing popovers). Guidelines use a **3-tier persistent model**:

1. **Tier 1 — Always-visible micro-glint (inside each row):** 4–7 words distinguishing sibling labels during rapid scanning.
2. **Tier 2 — Persistent Right-Rail Detail Card (updates on focus, arrow-key navigation, selection, or clicking a row’s `i` icon — never on casual cursor sweep):**
   - **No-focus default:** 3-step triage rubric (*1. Readable English? → 2. Single primary ask? → 3. Flight / Hotel / Payment / Account?*) + recent guideline changelog + top 3 confused pairs in this queue.
   - **Fixed card anatomy** (same vertical layout every time so eyes never hunt):
     1. Header: Chord badge, Label name, Slug, **`Updated Nd ago`** dot if modified in the last 14 days, `Pin` button.
     2. **Definition:** 1–2 plain-English sentences.
     3. **Use when:** 2–4 concrete inclusion bullets.
     4. **Don’t confuse with:** Clickable jump-chips to boundary siblings (e.g., `d3 Rebook after disruption` ↔ `f2 Change flight date or route`, `f3 Cancel flight` ↔ `p1 Refund status`, `h2 Modify hotel` ↔ `h4 Early check-in / late check-out`). Clicking previews the sibling without dropping the active draft.
     5. **Examples:** 1–2 short **Matches** (`+`) and 1–2 short **Does NOT match** (`−`) excerpts.
     6. **Multi-intent tie-breaker:** Which intent wins when two appear together (e.g., unresolved operational disruption beats retrospective feedback).
   - **When an Escape Hatch is focused/selected:** Right rail swaps to that disposition’s exact inclusion rules, edge cases (e.g., mixed-language vs non-English), and subtypes.
3. **Tier 3 — Side-by-Side Compare Mode (`c`):** Pin Label A on top and focus Label B below it. Highlights the **exact boundary rule** separating A and B in one glance.

- **Accessibility:** `aria-describedby` links focused label rows to the Right Rail summary; full keyboard reachability; `≥ 4.5:1` contrast; guideline state preserved during search (`g` focuses/opens full searchable guide without clearing draft).

---

## 4. Keyboard-Shortcut & Input-Guard Grammar

Pure `1–9` shortcuts cannot fit 35 labels cleanly, and bare single-letter label selection causes mislabels. Use **two-key taxonomic chords** (`group + digit`) for selection, **modifier keys** for state-changing actions, and **strict separation between Select and Submit**.

### Complete Keymap (Zero Collisions)

| Key | Scope | Action |
|---|---|---|
| `f` then `1–6` | Outside inputs | Select Group A (`f1–f6`) as **draft** (does not submit) |
| `d` then `1–6` | Outside inputs | Select Group B (`d1–d6`) as **draft** |
| `h` then `1–6` | Outside inputs | Select Group C (`h1–h6`) as **draft** |
| `s` then `1–4` | Outside inputs | Select Group D (`s1–s4`) as **draft** |
| `p` then `1–5` | Outside inputs | Select Group E (`p1–p5`) as **draft** |
| `l` then `1–5` | Outside inputs | Select Group F (`l1–l5`) as **draft** |
| `o` then `1–3` | Outside inputs | Select Group G (`o1–o3`) as **draft** |
| `x` then `1–5` | Outside inputs | Select Escape Hatch (`x1–x5`) as **draft** |
| `/` | Outside inputs | Focus taxonomy search/filter bar |
| `↑`/`↓` or `j`/`k` | Outside inputs / filter | Move focus ring & load inline guideline (does **not** select) |
| `Enter` | Focused label row or filter | Select highlighted label as **draft** (does **not** submit) |
| `c` | Outside inputs | Pin/unpin focused label for side-by-side **Compare** |
| `g` | Outside inputs | Focus/expand Right Guideline pane (drawer below `1280px`) |
| `r` | Outside inputs | Toggle **Raw bytes / encoding** view in message pane |
| `[` / `]` or `Alt+←/→` | Outside inputs | Step through Recent / Drafts drawer items |
| `z` | Outside inputs (8s window) | **Undo last submit** |
| `Cmd/Ctrl + Enter` | Global (when valid) | **Submit & advance to next item** |
| `Cmd/Ctrl + S` | Global | **Save Draft** (suppresses browser Save dialog) |
| `Cmd/Ctrl + Shift + S` | Global | **Skip for now** (defers to end of current batch; keeps draft) |
| `Cmd/Ctrl + Z` | Outside inputs / inside input | Outside inputs: Undo last submit (8s window); inside text fields: native text undo |
| `Esc` | Global (layered) | 1. Close modal/overlay → 2. Cancel active chord → 3. Clear search filter → 4. Blur text input *(never clears selection or deletes draft)* |
| `?` | Outside inputs | Toggle keyboard-shortcut cheat sheet |

*(Bare-letter group/exclusion set `{f, d, h, s, p, l, o, x}` and bare utility set `{j, k, c, g, r, z, /, [, ], ?}` are completely disjoint. Browser-reserved combos `Cmd/Ctrl + W/T/N/R/F/P/L/D` and `Backspace` are never hijacked.)*

### Input-Guard Rules (9 safeguards)
1. **Text-focus guard:** While `activeElement` is `<input>`, `<textarea>`, `<select>`, or `[contenteditable]`, all bare-key shortcuts are disabled. Inside a note box, plain `Enter` inserts a newline; `Cmd/Ctrl + Enter` submits only if validation passes.
2. **IME / composition guard:** Ignore `keydown` when `e.isComposing === true` or `e.keyCode === 229`.
3. **Key-repeat suppression:** Ignore `e.repeat === true` on chords, `Submit`, `Skip`, `Undo`, and toggles so a held key cannot tear through multiple messages.
4. **Modifier isolation:** Ignore bare shortcuts whenever `ctrlKey || metaKey || altKey` is held (preserves `Cmd+F` Find, `Cmd+P`, etc.).
5. **Chord timeout & invalid-key capture:** Prefix key displays a bottom-left pill (`Chord: F · press 1–6 or Esc`), auto-expires after **1,500 ms**, rejects invalid second keys with a subtle message instead of leaking them to another binding.
6. **In-flight lock + 300 ms post-advance dwell:** Submit button disables immediately with a per-revision `idempotency_key` (stops double-click/double-tap duplicates). After the next item renders, `Cmd/Ctrl + Enter` is suppressed for **300 ms** so a trailing keypress from item *N* can never submit item *N+1*.
7. **Uniform long-text speed guard:** If a message exceeds 200 words and submit fires in `< 1.0 s`, show a lightweight confirmation prompt (`Submit after <1s?`) **identically** on live and QA items (triggered purely by word count, never item type).
8. **Incomplete-state guard:** `Submit & Next` stays disabled with an explicit inline reason beside it (e.g., `Select a subtype for "Corrupted"` or `Add a 1-line note for "Other in-scope"`).
9. **QA-parity guard:** Every chord latency, dwell timer, and guard behaves identically on live and blind QA items.

---

## 5. Escape-Hatch Separation (Protecting `Other` & Model Classes)

Intent labels and data exclusions occupy **two strictly disjoint namespaces**. Selecting any escape hatch clears any selected intent label (and vice versa).

### Visual & spatial separation
- Sits **below** the 35-label area behind a `1px` divider, `20px` gap, neutral-slate / amber-bordered tray titled **`Can't classify — Exclude from model training`**.
- Uses distinct **exclusion icons** (broken/blank/globe/shield/flag) vs intent checkmarks, plus the persistent subtitle: *"Routes to ops/cleanup — never trains `o3 Other`."*

### The 5 Escape-Hatch Dispositions (`x` chord)

| Key | Disposition (`exclusion_code`) | When to use | Required companion field | Downstream route |
|---|---|---|---|---|
| `x1` | **Corrupted or unreadable** (`corrupted_encoding`) | Mojibake, garbled bytes, HTML/JSON dump, broken OCR. Confirm via `Raw bytes (r)`. | Subtype: `Mojibake`, `Markup/log dump`, `Truncated` | Engineering / ingestion cleanup |
| `x2` | **Blank or no text** (`blank_empty`) | Empty body, whitespace, signature-only, or attachment with zero text. Neutral hint flags `0 printable chars` — **still requires human submit**. | Subtype: `Empty body`, `Signature/disclaimer only`, `Attachment-only` | Ingestion / upstream filter |
| `x3` | **Non-English** (`non_english`) | Not enough English to determine intent reliably. *(If mixed-language with clear English intent, classify normally + tick `Mixed language`.)* | Language selector (`ISO-639-1` or `Unknown`) | Multilingual queue |
| `x4` | **Spam, abuse, or exposed PII** (`spam_abuse_pii`) | Bot/marketing spam, abusive threats, or unredacted card/SSN dumps. | Subtype: `Spam/bot`, `Abuse/threat`, `Unredacted PII` | Restricted T&S / redaction queue |
| `x5` | **Unclassifiable / Escalate** (`needs_adjudication`) | Readable English travel message that is genuinely ambiguous, tie-broken multi-intent, or missing required context (e.g., `"Fix it please"`). | Short note (`≥ 10 chars`, candidate labels or what’s missing) | Senior Lead adjudication queue |

### `o3 Other in-scope` vs Escape Hatches
| Question | `o3 Other in-scope travel inquiry` | Escape Hatches (`x1–x5`) |
|---|---|---|
| Readable English travel request? | **Yes** | No (`x1–x3`), non-support/risk (`x4`), or ambiguous/missing context (`x5`) |
| Trains the intent model? | **Yes** (valid 35th class; note feeds future taxonomy splits) | **No** (`outcome_type = "excluded"`) |
| Example | *"Do you sell charter ferry transfers with flights?"* | `Ã¢Â€Â” %PDF-1.4`, `""`, `"Quiero cambiar mi vuelo"`, `"Fix it"` |

### Mutually Exclusive Persistence Schema
```json
{
  "queue_item_id": "9f3c2d81-…",
  "revision_number": 1,
  "supersedes_revision_id": null,
  "idempotency_key": "c7a104e2-…",
  "guideline_version": "2.4",
  "outcome_type": "excluded",
  "intent_code": null,
  "exclusion_code": "non_english",
  "exclusion_subtype": null,
  "language_code": "es",
  "note": null,
  "uncertain_flag": false,
  "mixed_language_flag": false
}
```
Database `CHECK` constraint enforces:
- `outcome_type = 'intent'` ⇒ `intent_code IS NOT NULL` and `exclusion_code IS NULL`
- `outcome_type = 'excluded'` ⇒ `exclusion_code IS NOT NULL` and `intent_code IS NULL`

ML training queries filter `WHERE outcome_type = 'intent'`, making accidental pollution impossible.

---

## 6. Draft / Submit / Undo States

No destructive `UPDATE` overwrites. Every submit, edit, and revert writes an **immutable append-only revision event**; the item points to its `effective_revision_id`.

```text
UNTOUCHED ──(pick/type)──> DIRTY_LOCAL ──(800ms debounce / Cmd+S / Pause)──> DRAFT_SAVED
                                │                                              │  ▲
                                │ (Cmd+Shift+S)                                │  │ (Undo z,
                                v                                              │  │  <= 8s)
                        SKIPPED_DEFERRED                                       v  │
                          (end of batch)                              SUBMITTING ─┴─> SUBMITTED_UNDO_WINDOW
                                                                          │                  │
                                                                    (offline/err)      (8s elapses)
                                                                          v                  v
                                                                    PENDING_SYNC      SUBMITTED_REVISABLE
                                                                  (IndexedDB FIFO)      (Recent drawer)
                                                                                             │
                                                                                     (batch locked/export)
                                                                                             v
                                                                                     FINALIZED_READONLY
```

| State | Visual Indicator / Microcopy | Key Behavior |
|---|---|---|
| **`UNTOUCHED`** | No pill; `Submit & Next` disabled (`Select a label or exclusion`) | Clean slate. |
| **`DIRTY_LOCAL`** | Pulsing dot · `Unsaved changes…` | Triggers autosave debounce at `800 ms`, on blur, on `Cmd/Ctrl + S`, and on `Pause`. |
| **`DRAFT_SAVED`** | Slate pill · `Draft saved · 14:22` | Persisted server-side across reloads, logouts, and breaks. Does **not** count toward the `300` completion counter. |
| **`SKIPPED_DEFERRED`** | Soft chip `Deferred` when item cycles back | Moves item to end of **current 50-item batch** with its draft intact. Must be resolved (or escalated via `x5`) to close the batch. |
| **`SUBMITTING`** | Spinner + locked action bar | Sends unique `idempotency_key`; duplicate presses cannot double-write. |
| **`SUBMITTED_UNDO_WINDOW`** | Non-blocking toast (bottom center, **8 s**): `Submitted "d5 · Lost/damaged bag"  [Undo · z]` with shrinking hairline (pauses on hover) | Advances immediately to next item. Hitting `Undo` writes a `REVERT` event, pulls the prior item back with its **entire draft and note intact**, and decrements the counter cleanly by 1. |
| **`PENDING_SYNC`** | Amber pill · `Offline — 2 queued locally` | Stores payload in IndexedDB; lets user keep reading/drafting; prompts `beforeunload` warning if closing tab; replays FIFO with idempotency keys on reconnect. |
| **`SUBMITTED_REVISABLE`** | Appears in `Recent (20)` drawer with `Revise` action | Within the open shift/batch (before export lock), reopening displays `Rev #1 submitted 14:21 — saving creates Rev #2 (history kept)`. |
| **`CONFLICT_409`** | Inline banner (never silent overwrite) | Triggered when `expected_revision_version` mismatches (e.g., two tabs or lead edit). Offers `Keep my draft` vs `Load latest`. |
| **`FINALIZED_READONLY`** | Lock icon · `Locked after batch close` | Read-only for annotators; only Lead adjudication may append a new revision. |

---

## 7. Blind QA-Item Handling

Removing the `Audit check` badge is only step one — sharp annotators spot planted gold items through side channels. Enforce **full parity across UI, DOM, API, timing, and workflow**:

1. **Zero UI & DOM leaks:**
   - Remove the `Audit check` badge completely.
   - No special icons, borders, CSS class names (`audit-item`, `is-gold`), `data-*` attributes, or aria labels.
   - **Uniform metadata normalization:** Render the exact same metadata rows (`Channel`, `Received`, `Locale`, `Turns`, `Raw bytes` toggle) with `—` when missing. Never show `Ticket #KW-…` on live items while omitting it or showing `GOLD-…` on QA items.
   - Shift gold timestamps dynamically into the same rolling window as surrounding live messages (never stale `2023-01-12 00:00` dates).
2. **Zero API, schema & timing leaks:**
   - Pre-stage QA items into the same batch assignment table before the shift starts (no separate `/qa` endpoint, no fetch-time latency spike).
   - Assign an **opaque UUIDv4 `queue_item_id`** per assignment. Never transmit `item_type`, `is_qa`, `gold_label`, `source_table`, or sequential internal IDs to the client.
   - Return identical JSON shape, key order, and submit acknowledgement (`{ revision_id, saved_at, status: "accepted" }`) for both live and QA items.
   - Perform all gold-label comparison **server-side asynchronously** in a restricted worker; annotator session tokens have **zero read scope** on the QA mapping table.
3. **Zero behavioral or counter leaks:**
   - Identical support for `Draft`, `Skip/Defer`, `8s Undo`, `Revise`, `Escalate (x5)`, `Min-dwell`, and long-text confirmation.
   - **Progress counter parity:** QA items occupy real slots inside the 300 total (e.g., ~5% = 15 QA + 285 live = 300). The counter always increments by 1 — never stalls on a QA item.
   - **Placement constraints:** Pseudo-randomly spaced across all 6 batches — never item `#1` of a shift, never two consecutive QA items.
   - **Representative gold mix:** Include **escape-hatch gold items** (corrupted, blank, non-English) alongside tricky boundary pairs — otherwise reviewers learn "blank/non-English can never be QA."
4. **Fair scoring & anti-memorization:**
   - Score only the **effective final revision** after the undo window / batch lock (fixes inside 8 s are not penalized; `undo_count` stays neutral telemetry).
   - Version gold keys by `guideline_version`; re-verify planted items whenever rules shift so annotators aren’t graded against obsolete instructions.
   - Rotate the QA pool continuously so repeat reviewers cannot memorize fixed tickets.
   - If multiple annotators escalate (`x5`) a gold item, flag the gold item itself for Lead review.
5. **Delayed, constructive feedback:** Never show inline `"Correct / Wrong"` feedback on submit. Deliver calibration strictly in **post-shift or weekly coaching summaries** aggregated by confusion pair (e.g., `d3 vs f2 — 3 disagreements this week`), using retired calibration examples.

---

## 8. Shift Pacing (300 Items / Shift)

Replace the tiny corner `%` counter with **6 structured batches of 50 items** (`6 × 50 = 300`, blind QA included).

### Schedule & Break Cadence
*(Baseline estimate assuming ~45–60 s average per message ≈ 3.75–5.0 h active labeling + 50–60 min breaks within an 8 h shift alongside huddle/calibration/buffer; adjust batch estimate dynamically to Kiteway’s real median handle time.)*

| Milestone | Cumulative | Suggested Break | Purpose |
|---|---|---|---|
| **Batch 1** (Items 1–50) | 50 / 300 | **5 min micro-break** | Eye reset (20-20-20), stretch, hydrate |
| **Batch 2** (Items 51–100) | 100 / 300 | **5–10 min short break** | Posture & wrist relief |
| **Batch 3** (Items 101–150) | 150 / 300 | **30 min meal / reset break** | Mid-shift cognitive reset |
| **Batch 4** (Items 151–200) | 200 / 300 | **5–10 min short break** | Refocus before final third |
| **Batch 5** (Items 201–250) | 250 / 300 | **5 min micro-break** | Final stretch eye break |
| **Batch 6** (Items 251–300) | 300 / 300 | **Shift closeout** | Reconcile drafts, sign off |

### Pacing UI & Anti-Fatigue Safeguards
- **Top-bar segmented progress strip:** Shows 6 equal segments (`50` items each) with thin break ticks between them. Format: **`Batch 2 of 6 · 18 / 50  ·  Shift 68 / 300 (23%)`**.
- **Calm, opt-outable time estimate:** Displays `~24m left in batch` (rolling median, toggleable off for reviewers who dislike clocks). **No** red countdown timers, **no** streak flames, and **no** items/minute leaderboards (speed pressure degrades multi-class accuracy).
- **Batch-complete checkpoint screen (after items 50, 100, 150, 200, 250):**
  - Prompts resolution of any `Deferred` / `Draft` items in the batch first (or 1-click carry-forward).
  - Shows a neutral breakdown: `Batch 2 complete · 46 classified · 3 excluded · 1 escalated` (**zero QA scores**).
  - Primary CTA: **`Start 5:00 break`** (auto-saves draft state, blurs next ticket so eyes rest, logs break status so active-handle-time metrics aren’t skewed). Secondary quiet link: `Continue now` (prevents hostile lockouts; orgs may optionally enable a soft 2-min pause after Batch 3).
- **Non-blocking fatigue & stuck nudges:**
  - *Single item > 3 min:* Subtle inline hint — *"Stuck? Defer to end of batch (`Cmd+Shift+S`) or escalate (`x5`)."*
  - *75 min continuous active labeling without a break:* Dismissible banner — *"Recommended 5-min reset after this item."*
  - *5 min zero interaction:* Auto-pauses active-time tracking with a calm `Still here? Resume` overlay while keeping all drafts safe.
- **Shift closeout (`300 / 300`):** Reconciles any lingering drafts/deferred items (`0 remaining`), displays full shift outcome summary (`classified` / `excluded` by subtype / `escalated` — no QA score), and includes an optional 1-line **"Flag unclear guideline or emerging intent"** field feeding directly into taxonomy maintenance.

---

### Quick Rollout Checklist
1. **Back end first:** Enforce the disjoint `outcome_type` schema constraint, append-only revisions, UUIDv4 blind assignment payloads, and async server-side QA scoring with zero client scope on QA tables.
2. **UI & interaction next:** Ship the 3-pane workspace, 7-group fixed taxonomy, persistent inline guideline rail, exclusion tray, chords + input guards, and draft/undo toast.
3. **Pacing & QA hygiene last:** Enable 6×50 batch checkpoints, auto-idle pause, and rotate blind QA pools (including escape-hatch gold items) aligned to `guideline_version`.

If you want to paste your actual 35 label names and typical channel mix (email vs chat vs SMS), I can map them directly into Groups A–G with tailored boundary pairs and guideline templates.
