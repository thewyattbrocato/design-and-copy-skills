Below is a complete UX, interaction, data-contract, and operations specification for Kiteway Travel’s 35-label intent-classification screen (300 airline + hotel support messages per shift).

---

## 1. Screen Structure

### Desktop Wireframe (1440 × 900 baseline; min supported 1024px)

```text
┌──────────────────────────────────────────────────────────────────────────────────────────┐
│ Kiteway Support · Intent v3.2   [■■■□□□] Block 3 of 6 · 34/50 · 134/300   2 drafts  [Break] │ 48px
├───────────────────────────┬───────────────────────────────┬──────────────────────────────┤
│ MESSAGE PANE (35%)        │ DECISION PANE (38%)           │ GUIDELINE PANE (27%, pinned) │
│                           │                               │                              │
│ Chat · Apr 12 · Long(420w)│ [ /  Search 35 intents…     ] │ [● Selected]   [Pin] [? v3.2]│
│ ───────────────────────── │ [1][2][3][4][5][6][7]  [✈⌂⇄] │ Refund request               │
│ Diagnostics (facts only): │                               │ refund_request               │
│ · 0 replacement chars     │ 1. Booking & Pre-Trip (6)     │                              │
│ · Script: Latin (English) │   ○ New booking               │ Customer asks for a new      │
│ ───────────────────────── │   ○ Modify dates or route     │ refund, fee waiver, or       │
│ Customer turn 1 (collapsed│   …                           │ reimbursement.               │
│   "Hi, I booked..." [+]   │ 2. Payments & Refunds (6)     │                              │
│                           │   ◉ Refund request            │ USE FOR                      │
│ Customer turn 2 (latest): │     Ask for new refund/waiver │ · Requesting money back      │
│ "Flight KW402 was held    │   ○ Refund status             │ · Asking to waive a fee      │
│  for 5 hours and now my   │     Check pending refund ETA  │                              │
│  hotel won't refund the   │   …                           │ NOT FOR (click to compare)   │
│  first night. I want a    │ 3. Check-In & Docs (5)        │ [refund_status]              │
│  full refund for the room │   …                           │ [billing_or_charge_dispute]  │
│  plus my seat fee back."  │ 4. Flight Ops & Disrupt (5)   │                              │
│                           │ 5. Baggage & Property (4)     │ EXAMPLES                     │
│                           │ 6. Stay & Property Issues (5) │ IN  "Cancel & refund room"   │
│                           │ 7. Account & Catch-All (4)    │ OUT "When will my refund hit"│
│                           │   ○ Other (in-domain) *note   │                              │
│                           │ ═════════════════════════════ │ TIE-BREAK                    │
│                           │ NON-CLASSIFIABLE? (Exclude)   │ Prefer actionable refund ask │
│                           │ [Blank] [Corrupted] [Non-EN]  │ over disruption status.      │
│                           │ [Too short] [Auto] [Spam][PII]│                              │
│                           │ (Separates from intent model) │ [Flag unclear guideline]     │
├───────────────────────────┴───────────────────────────────┴──────────────────────────────┤
│ ● Draft saved 2s ago · [Recent 25] │ Selected: Refund request │ [Defer] [Save draft] [Submit & next ⌘↵]│ 60px
└──────────────────────────────────────────────────────────────────────────────────────────┘
  ↳ Bottom-left toast (non-blocking): "Submitted #133 · Delayed flight  [Undo ⌘Z · 11s]"
```

### Zone Layout & Responsive Rules

| Zone | Width / Height | Scroll & Behavior | Visual Role |
|---|---|---|---|
| **Top Bar** | 100% × 48px | Fixed. No `%` panic badge, no QA/accuracy metrics, no item ID leak. | Quiet context + block pacing + manual Break trigger. |
| **Message Pane** | 35% (min 360px) | Independent vertical scroll; 60–68ch measure; monospace fallback on corrupted bytes. | Highest readability. Neutral diagnostic strip gives facts only—never pre-selects. |
| **Decision Pane** | 38% (min 400px) | Independent scroll; sticky search + group jump chips (`1`–`7`). Escape-hatch tray pinned or separated below Group 7 by a hard rule + tinted header. | Single primary decision surface. Compact `34–36px` row targets (WCAG AA click height). |
| **Guideline Pane** | 27% (min 300px) | Pinned open by default at ≥1280px; softly tinted neutral surface so Message + Decision lead hierarchy. Collapses to slide-over drawer (`G`) on 1024–1279px without clearing selection or scroll. | Persistent reference & side-by-side sibling comparison. |
| **Action Bar** | 100% × 60px | Fixed bottom. Always mirrors the exact active choice (`Selected: …` or `Exclude: …`) so annotators never submit blindly while scrolled. | Commit surface; primary button label changes dynamically (`Submit & next` vs `Exclude & next`). |

* **No pre-selected default:** Every new item loads with zero intent and zero exclusion selected; the previous item’s choice never carries over.
* **Domain parity:** The Message Pane shows only metadata consistently present on production and QA items (channel, normalized timestamp, turn count, optional `Long thread` tag at >400 words).

---

## 2. Label Taxonomy Grouping (35 Real Model Intents)

Replace the flat A–Z list with **7 task/lifecycle groups** ordered by customer journey (not alphabetical, eliminating A–C position bias). Keep **group order and label order fixed** across the shift so muscle memory builds reliably; pin `other_in_domain_intent` dead last inside Group 7 so it can never become a top-of-list crutch.

> **Governance note:** Keep Kiteway’s existing immutable model `class_id`s mapped 1:1 to these 35 slots. Rename raw `Other` only in the display layer to `Other (in-domain)` (or migrate with a version bump `v3.2`) so historical eval metrics remain comparable.

### Complete 35-Label Reference Taxonomy (`6 + 6 + 5 + 5 + 4 + 5 + 4 = 35`)

| # | Group | Labels (`class_id` — 2–5 word inline subtitle) | Count |
|---|---|---|---:|
| **1** | **Booking & Pre-Trip Changes** | `new_booking` (Start a reservation) · `modify_dates_or_route` (Change dates/times/route) · `modify_guest_or_passenger` (Name, headcount, room type) · `upgrade_or_addon` (Seat, cabin, early/late check-in) · `cancel_reservation` (Cancel upcoming trip) · `booking_confirmation_missing` (No itinerary or e-ticket) | 6 |
| **2** | **Payments, Pricing & Refunds** | `refund_status` (Check pending refund ETA) · `refund_request` (Ask for refund or waiver) · `billing_or_charge_dispute` (Duplicate, fee, wrong total) · `receipt_or_invoice` (Folio or tax invoice) · `promo_credit_or_voucher` (Coupon, credit, price match) · `payment_method_update` (Card update or failed checkout) | 6 |
| **3** | **Check-In, Access & Documents** | `online_check_in` (Mobile check-in / boarding pass) · `travel_documents_and_id` (Passport, visa, ID rules) · `room_access_or_key` (Mobile key or late arrival) · `accessibility_or_special_assist` (Mobility, medical, crib) · `pet_travel` (Carrier rules, pet rooms) | 5 |
| **4** | **Flight Ops & Disruption** | `flight_status_check` (Gate or on-time check) · `flight_delay_or_cancellation` (Delay, cancel, missed connect) · `rebooking_after_disruption` (Move to another flight) · `irrops_hotel_or_meal_voucher` (Disruption hotel/meal/transport) · `oversold_or_denied_boarding` (Bumped / denied boarding comp) | 5 |
| **5** | **Baggage & Property** | `baggage_allowance_and_fees` (Size, weight, bag fees) · `delayed_or_missing_baggage` (Lost bag, PIR tracking) · `damaged_or_pilfered_baggage` (Broken bag, missing contents) · `hotel_lost_and_found` (Item left at property) | 4 |
| **6** | **Stay Experience & Property Issues** | `room_condition_or_maintenance` (Cleanliness, HVAC, noise, pests) · `hotel_amenity_or_policy` (Wi-Fi, pool, shuttle, rules) · `overbooked_or_walked_room` (No room / walked guest) · `safety_or_security_incident` (Injury, theft, urgent threat) · `service_complaint_or_feedback` (Staff conduct or compliment) | 5 |
| **7** | **Account, Loyalty & Catch-All** | `account_access_or_login` (Password, MFA, deletion) · `loyalty_points_or_status` (Points, missing credit, tier) · `technical_app_or_site_bug` (App crash, error code) · `other_in_domain_intent` (**Valid English travel ask not above; note required**) | 4 |

### Taxonomy UI Mechanics
* **All 7 groups expanded by default:** Zero hidden labels behind closed accordions. Group jump chips (`1`–`7`) scroll directly to each group header without selecting a label.
* **Domain filter chips (`✈ Airline` · `⌂ Hotel` · `⇄ All`):** Subtle optional visual filter (and tiny monochrome glyph per row) to help scan without breaking keyboard order. Default is always `⇄ All`.
* **Instant alias search (`/`):** Matches label names, `class_id`, and synonyms (e.g., typing `luggage` surfaces Group 5; `folio` surfaces `receipt_or_invoice`; `bumped` surfaces `oversold_or_denied_boarding`).
* **Single primary intent + multi-intent tie-break:** Preserve radio-button single-class output. For multi-intent messages, show the standard tie-break order in guidelines: *explicit actionable request > informational question; active disruption > general policy; customer’s latest unresolved ask in multi-turn threads*.
* **Required inline note on #35:** Choosing `other_in_domain_intent` expands a 1-line inline field directly underneath (min 8 characters, e.g., *"Charter bus transfer question"*) so ops can cluster emerging intents over time.

---

## 3. Inline Guideline Behavior

No definition ever lives solely in a vanishing hover tooltip.

### Three-State Precedence Model (Prevents Flicker & Anchoring Bias)

1. **Fresh Item Load (`Neutral`):** Never leave the *previous* item’s label definition open (reduces anchoring bias). Show a compact **Triage Reminder Card**: multi-intent tie-break rule, `Non-English` rule (greetings/place names alone stay English), and top 3 confusable pairs for the queue.
2. **Previewing (`Focused` via `↑↓`/`J`/`K`, info icon click, or sustained hover):**
   * Hovering triggers preview only after a **350ms hover-intent delay** (prevents strobing as the pointer crosses rows diagonally).
   * Moving the mouse away **leaves the card displayed**—guidelines never disappear on mouseout.
   * Shows a muted `Previewing` badge so annotators distinguish it from their selected answer.
3. **Selected / Pinned (`Locked`):**
   * Clicking or pressing `Space`/`Enter` selects a label and binds the pane to it (`● Selected`).
   * Clicking `Pin` (or pressing `P`) locks Card A so moving focus/hover to Card B opens **Split Compare Mode** (Card A stacked on top, Card B below, highlighting mutual `Not for` boundary lines).
   * Pressing `Esc` unwinds compare/preview back to the selected label (or Neutral card if nothing is selected).

### Guideline Card Anatomy
* **Header:** Display name + muted monospace `class_id` + version stamp (`v3.2`).
* **Core Definition:** 1 plain-English sentence (≤20 words).
* **Use for:** 2–3 concrete trigger bullets.
* **Not for (interactive):** Clickable sibling chips (e.g., `refund_status`, `billing_or_charge_dispute`). Clicking a chip enters Split Compare Mode without changing the selected answer.
* **Examples:** 1 `IN` airline example, 1 `IN` hotel example, 1 `OUT` boundary counter-example.
* **Tie-break note:** Short rule when this label commonly collides with another.
* **Feedback affordance:** `Flag unclear guideline` opens a lightweight inline box tied to `class_id` + `guideline_version` (does not alter the item’s label or halt the queue).

### Row-Level Micro-Definitions & Accessibility
* Every row shows a 2–5 word disambiguating subtitle in quiet secondary ink (toggleable between `Standard` and `Compact` density) so near-siblings (`Refund request` vs `Refund status`) read apart before glancing right.
* Link focused options to the guideline region via `aria-describedby`. All `Not for` chips are keyboard-focusable (`C`).

---

## 4. Keyboard-Shortcut & Input-Guard Grammar

### Three Input-Mode States

| State | Trigger | Shortcut Rule |
|---|---|---|
| **A — Navigation** | Default on item load (focus outside text inputs) | All navigation, selection, guideline, and modified lifecycle shortcuts active. |
| **B — Text Entry** | Focus inside Search (`/`), `Other` note, `Non-English` picker, `Skip`/`Flag` input | **All single-key shortcuts suppressed** (`j`, `k`, `1`–`7`, `p`, `e`, `g`, `c`, `?`). **`⌘/Ctrl+Z` reverts strictly to native text undo**—never triggers queue undo. |
| **C — Overlay** | Shortcut sheet (`?`), conflict modal, break checkpoint, shift summary | Only `Esc` and overlay-local controls active. |

### Complete Shortcut Map

| Category | Key (`macOS / Win-Linux`) | Action | State & Guard |
|---|---|---|---|
| **Move** | `↑`/`↓` or `J`/`K` | Move highlight across visible rows; updates preview | State A only. Gentle key repeat allowed. |
| **Group Jump** | `1`–`7` | Scroll & focus first label in Group 1–7 | State A only. Never selects or submits. |
| **Search** | `/` | Focus alias search input | State A. |
| **Search Accept** | `Enter` *(in search)* | Select top/highlighted match & return to State A | State B (search only). Never submits item. |
| **Select** | `Space` or `Enter` | Select highlighted intent or escape hatch | State A only. **Bare `Enter` never submits.** |
| **Clear** | `Alt+Backspace` | Clear active selection/exclusion | State A. Avoids bare `Backspace` surprises. |
| **Guideline** | `P` / `C` / `G` | Pin for Compare / Focus `Not for` chips / Toggle drawer | State A only. |
| **Escape Hatch** | `E` | Jump focus to Non-classifiable tray | State A only. **Never auto-selects or submits.** |
| **Unwind** | `Esc` | Clear search text → exit State B → exit Compare → close overlay | Progressive single-step unwind. |
| **Save Draft** | `⌘+S` / `Ctrl+S` | Explicit save draft (`preventDefault` blocks browser Save) | States A & B. `event.repeat` blocked. |
| **Submit & Next** | `⌘+Enter` / `Ctrl+Enter` | Commit selection/exclusion and load next item | States A & B. Validated + guarded (see below). |
| **Undo Submit** | `⌘+Z` / `Ctrl+Z` | Reopen previous submitted item inside 15s window (or top recent) | **State A only.** `event.repeat` blocked. |
| **Defer / Skip** | `Shift+S` | Open Defer reason popover (temporary hold) | State A only. Never fires bare `S`. |
| **Break / Pause** | `Shift+B` | Manual break + privacy curtain | State A only. |
| **Help** | `?` | Toggle shortcut reference overlay | State A only. |

### Input & Mistake Guards
* **IME guard:** Ignore all custom shortcuts when `event.isComposing === true`.
* **Key-repeat guard:** Block `event.repeat` on `Submit`, `Save`, `Undo`, and `Defer` so a held key cannot tear through multiple items.
* **Item-load arming cooldown:** Disable `⌘/Ctrl+Enter` for **400ms** after a new item mounts, and lock the button during the in-flight request (`~150–250ms` + idempotency key). Eliminates accidental double-commits rolling into the next item.
* **Rapid-submit soft nudge:** Never block obvious blank/corrupted exclusions (`< 1.5s` allowed freely). For *classified* messages submitted in `< 1.5s` **3 times consecutively**, show a non-blocking amber hint: *“Rapid submits detected — double-check message before advancing.”*
* **Browser shortcuts preserved:** Never intercept `⌘/Ctrl+C/V/X/A/F/R/T/W/N/±`. Native `⌘/Ctrl+F` searches the message text; `/` searches labels.
* **WCAG 2.1 SC 2.1.4 toggle:** Settings toggle disables single-character shortcuts (`J`/`K`/`1–7`/`P`/`E`/`G`/`C`/`?`) while keeping `Tab`, arrows, and `⌘/Ctrl+*`.
* **Validation on commit:** If `⌘/Ctrl+Enter` fires with no selection or a missing required `other_in_domain_intent` note, keep the item open, show inline error text, and focus the missing control.

---

## 5. Escape-Hatch Separation

Corrupted, blank, non-English, or unclassifiable inputs must never pollute `other_in_domain_intent` or skew accuracy metrics.

### Disjoint Data Contract

```json
// Classified item (trained into the 35-class model)
{
  "disposition": "classified",
  "intent_label": "refund_request",      // or "other_in_domain_intent" (requires note)
  "exclusion_reason": null,
  "metadata": { "other_note": null }
}

// Excluded item (NEVER enters model training; routed to data/eng queues)
{
  "disposition": "excluded",
  "intent_label": null,                  // enforced NULL by DB check constraint
  "exclusion_reason": "non_english",
  "metadata": { "detected_language": "es" }
}
```

### Three-Way Decision Separation

| Bucket | Codes / Options | Required Detail | Downstream Owner | Shift Credit |
|---|---|---|---|---|
| **Real Model Class #35** | `other_in_domain_intent` | Valid English travel ask not in classes 1–34. Required 1-line note (≥8 chars). | Taxonomy / ML backlog | Yes |
| **Escape Hatches (`disposition: "excluded"`)** | 1. `blank_or_empty` — whitespace/HTML shell/attachment-only<br>2. `corrupted_or_unreadable` — mojibake (``), truncated gibberish<br>3. `non_english` — primary ask not in English *(minor foreign greetings/place names stay classified)*<br>4. `insufficient_context` — `"hi"`, `"help"`, `"?"` with no ask<br>5. `system_or_auto_generated` — bounce, OOO, automated receipt echo<br>6. `spam_or_off_topic` — phishing, marketing, wrong company<br>7. `unredacted_pii_or_unsafe` — raw card/SSN/severe safety content | #1, #4–#6: zero typing.<br>#2: optional brief note.<br>#3: quick language picker (`unknown` allowed).<br>#7: **no text entry**—never copy PII into notes; preview masks immediately on submit. | Ingestion bugs (#1–2), Language-ID queue (#3), Bot/pre-filter (#4–6), Security/redaction (#7) | Yes *(prevents forcing bad guesses to hit quota)* |
| **Temporary Hold (`disposition: "deferred"`)** | `Defer / Skip` (`Shift+S`) — needs lead ruling, broken thread rendering | Short preset reason (`Needs policy check`, `Rendering bug`, `Hold for lead`) | Returned to annotator’s `Deferred` list or lead queue | Not until resolved |

### UI Separation & Mutual Exclusivity
* Placed in a **separate container below Group 7** (hard divider + neutral slate/amber header: *“Not classifiable? Remove from intent model”*) using chip-style buttons instead of the 35 radio rows.
* Primary CTA dynamically switches from **`Submit & next`** (brand primary) to **`Exclude & next`** (amber/neutral secondary) whenever an escape hatch is active.
* **Strictly mutually exclusive:** Picking an escape hatch clears any selected intent (showing a quiet inline notice: *“Cleared Refund request — item will be excluded instead”*); picking any of the 35 intents clears any active escape hatch.
* **Message-pane diagnostics strip:** Surfaces read-only factual cues (`0 readable chars`, `42 replacement chars ()`, `Script hint: Non-Latin`). Never pre-selects an exclusion.
* **Aggregate abuse guard:** Ops dashboards quietly compare each reviewer’s exclusion rate against peer median (flagging, e.g., a >3× spike in `insufficient_context` for coaching—no punitive mid-shift popups).

---

## 6. Draft / Submit / Undo States

### State Machine

```text
Unreviewed ──(select/edit)──► Dirty ──(300ms)──► Draft (local IndexedDB)
                                                     │
                   ┌───(offline / 5xx)───────────────┤(2s idle or ⌘+S)
                   ▼                                 ▼
         Draft (pending sync)               Draft (saved on server; lease held)
                   │                                 │
                   └──────────(retry / reconnect)────┤(⌘+Enter + idempotency key)
                                                     ▼
                                                Submitting (locked)
                                                     │
                   ┌────(409 version mismatch)───────┼────(network fail)───► Retry queued
                   ▼                                 ▼                      (preserves edit)
           Conflict modal                  Submitted (rev N)
          (view latest vs                  [15s Undo toast open]
           keep as note)                    │               │
                                    (⌘+Z / Undo)      (after 15s)
                                            ▼               ▼
                                 Draft (reopened,     Same-shift History
                                  audit: reverted)    (editable as rev N+1)
                                                            │
                                                      (batch export /
                                                       adjudication)
                                                            ▼
                                                       Locked (read-only)
```

### Append-Only Revision & Undo Rules
* **Immediate durable write (no fragile client delay):** Submitting immediately writes an immutable `revision` row to the server with an `Idempotency-Key` and `expected_version`—so closing the browser 2 seconds after submitting never loses work.
* **No silent overwrites:** Reopening a submitted item creates `revision = N + 1` with `supersedes_revision = N`, preserving the full history for QA audits and conflict recovery.
* **15-second Undo Toast:** After submit, anchor a non-blocking toast bottom-left: `Submitted #133 · Delayed flight [Undo ⌘Z · 15s]`. Triggering Undo:
  1. Auto-saves any in-progress selection on the newly loaded item (#134) as a **Draft** so zero work is lost.
  2. Reopens item #133 with its exact previous selection loaded as `Draft (Reopened)` and logs a `reverted_by_annotator` event.
  3. Restores the queue cursor cleanly once resubmitted.
* **Same-shift History (`Recent 25`):** Annotators can revisit and revise earlier items from their current shift as long as the batch is not `Locked`. Opened history items display a calm top banner: `Editing submitted revision v1 — saving creates v2`.
* **Draft lease & recovery:** Server-saved drafts stay assigned to the annotator for 4 hours / end of shift, then release back to the pool if abandoned. Top bar shows live counts (`2 drafts`). Reloading restores local IndexedDB drafts automatically with a resume notice; end-of-shift checkout warns if `drafts > 0`.
* **`409 Conflict` handling:** If two tabs or a lead edit collides, never overwrite. Show a side-by-side choice: *Open latest saved version* or *Copy my note before discarding*.
* **Reload guard:** Fire `beforeunload` *only* when unsynced local edits haven’t flushed to IndexedDB/server.
* **Identical QA behavior:** The 15s Undo window, revision history, and save states behave **identically** on production and blind QA items. QA scoring evaluates the **final settled revision** after batch lock.

---

## 7. Blind QA-Item Handling

Remove the `Audit check` badge immediately. Any visible or inspectable cue invalidates the QA signal by inducing selective caution.

### Full Parity & De-Biasing Controls

| Layer | Requirement |
|---|---|
| **Visual & DOM** | Zero badges, borders, icons, wrappers (`class="qa-item"`), `data-qa` attributes, ARIA labels, or distinct DOM nesting. Blind QA items must be byte-for-byte structurally identical to production items. |
| **API Serialization** | Server strips `is_gold`, `gold_label`, `source`, `benchmark_batch`, and `qa_weight` **before** leaving the API gateway. Returns an opaque randomized UUID `queue_item_id` (no sequential ranges or prefixes). |
| **POST Response Parity** | Submit endpoint returns identical schema `{ queue_item_id, revision, status: "submitted", undo_expires_at, next_item_token }` for both item types. Never push `qa_pass`, live accuracy %, or hit counters to the client during the shift. |
| **Content & Metadata Parity** | Normalize timestamps to the live queue window (never visibly stale dates), strip internal tags, and match channel formatting, attachment placeholders, redaction tokens, and encoding-diagnostic strip behavior. |
| **Injection & Sampling** | Inject **12–18 blind QA items per 300-item shift (4–6%)** using jittered stratified sampling (≥2 per block, never back-to-back, never fixed intervals like every 10th item). Cover airline + hotel, rare classes, **and** escape-hatch gold items so exclusion accuracy is audited too. |
| **Latency & Action Parity** | Serve from the same pre-fetched queue buffer (no slower DB hop). Allow **identical** `Draft`, `Undo`, `History edit`, and `Defer / Skip` behavior—blocking skip on a QA item immediately unmasks it. Track QA skip rates server-side instead. |
| **Gold Pool Hygiene** | Rotate gold items past exposure limits and mix in newly adjudicated production items + a small % of **double-blind inter-annotator overlap items**. If ≥2 senior reviewers consistently disagree with a gold label, flag the *gold label* for review rather than penalizing reviewers. |

### Separate Feedback From Blind Measurement
* **Never give live right/wrong feedback** on blind QA items (exposes the pool and rewards memorization).
* **Asynchronous coaching:** Aggregate QA results flow exclusively to a separate `qa_lead` / `ops_admin` console and return to annotators in next-shift huddles or weekly digests using representative patterns—not live alerts.
* **Visible warm-up calibration (separate mode):** When launching a guideline update (e.g., `v3.2`), run an *explicitly labeled* 5-item practice deck **outside** the 300-item live queue where instant explanations teach edge cases. Never blend practice items with blind QA items.

---

## 8. Shift Pacing (300 Items / Shift)

Replace the tiny corner `%` counter with calm, fatigue-aware **block pacing** that protects accuracy without punitive speed pressure.

### Block & Break Cadence (`6 blocks × 50 items = 300`)

| Segment | Items | Typical Active Time | Checkpoint Action |
|---|---:|---|---|
| **Start-of-shift** | — | ~5 min | Optional `What changed in v3.2` diff card (+ 5-item labeled warm-up only on policy updates). |
| **Block 1** | 1–50 | ~55–60 min | **5-min micro-break** (eyes/stretch/hydrate) |
| **Block 2** | 51–100 | ~55–60 min | **5-min micro-break** |
| **Block 3** | 101–150 | ~55–60 min | **30-min meal / reset break** (halfway: `150/300`) |
| **Block 4** | 151–200 | ~55–60 min | **5-min micro-break** |
| **Block 5** | 201–250 | ~55–60 min | **5-min micro-break** |
| **Block 6** | 251–300 | ~55–60 min | **End-of-shift wrap + 5-min draft sweep** |

*Total envelope:* ~6h focused labeling + 50m breaks + 10m start/end ≈ **7 hours active window** inside a standard 7.5–8h shift, leaving buffer for complex threads and questions.

### Top-Bar Progress & Break Mechanics
* **Segmented progress rail:** `[■■■□□□] Block 3 of 6 · 34/50 · 134/300` (with quiet `2 drafts` chip when > 0). Optional `%` appears only in the click-open progress popover—no live red pace-deficit warning, no per-item countdown timer, no streaks or leaderboard ranks on screen.
* **Dual-trigger checkpoint:** Triggers on **50 items OR 55 continuous active minutes** (whichever comes first; active timer pauses automatically after 2 minutes idle or during breaks) so dense hotel-dispute threads never force a 90-minute nonstop stretch.
* **Non-interrupting Break Checkpoint screen:** Appears strictly *between* items (immediately after committing item #50, etc., never mid-draft):
  * Calm closure summary: *“Block 2 complete · 50 items · 52 min active”*
  * Clear safety assurance: *“Queue position & 2 saved drafts are held”*
  * Controls: **Start 5-min break** *(ambient timer runs during break, not during labeling)* · **Snooze 5 min** *(respects momentum; a second snooze notes gently that accuracy tends to dip past 60 min; ops can enforce mandatory meal break after Block 3 per local policy)*.
  * Rotating 1-line ergonomic prompt (20-20-20 eye rest, shoulder drop, stand & refill water).
* **Manual break (`Shift+B` / Top Bar `Break`):** Pauses active-time tracking immediately, displays a neutral privacy curtain hiding message text, and preserves exact draft + scroll state.
* **Balanced queue pacing:** Interleave `Long thread` items evenly across Blocks 1–6 rather than letting deferred/hardest messages pile up in Block 6.
* **End-of-shift wrap (`300/300`):** Neutral breakdown (`284 classified · 16 excluded`), draft sweep prompt if `drafts > 0`, total active time & breaks taken, and an optional 1-line *“Flag a confusing guideline pattern for tomorrow’s huddle”* note before sign-out.

---

## Implementation & Acceptance Checklist

- [ ] **Taxonomy:** All 35 real model classes mapped 1:1 to fixed Groups 1–7 (`6+6+5+5+4+5+4`); `other_in_domain_intent` pinned last with required ≥8-char note; zero pre-selected defaults.
- [ ] **Guidelines:** Hover tooltips removed; 350ms hover preview, persistent pane on mouseout, Neutral load card, `Pin` split-compare, clickable `Not for` chips, `aria-describedby` linked.
- [ ] **Shortcuts & Guards:** Single-key shortcuts suppressed in State B; `⌘/Ctrl+Z` stays native text undo in inputs; bare `Enter` never submits; `isComposing` & `event.repeat` guarded; 400ms arming cooldown on item load; WCAG 2.1.4 toggle verified.
- [ ] **Escape Hatches:** DB enforces `intent_label IS NULL` when `disposition = 'excluded'`; `Exclude & next` button swap; mutual exclusivity clears opposite choice; `unredacted_pii_or_unsafe` masks preview immediately.
- [ ] **Draft / Submit / Undo:** IndexedDB local save (300ms), server autosave (2s), append-only revisions + `Idempotency-Key` + `expected_version`, 15s Undo toast preserving edits on the next item, `409` conflict resolution modal.
- [ ] **Blind QA Parity:** Zero DOM/ARIA/CSS/timing/payload differences between production and blind QA items (verified by inspecting network responses + DOM snapshots as annotator role); live feedback disabled; `4–6%` jittered stratified injection including exclusions.
- [ ] **Shift Pacing:** 6 × 50 block rail, checkpoint at 50 items *or* 55 active min, manual break privacy curtain, zero per-item countdowns/leaderboards, draft-sweep end-of-shift screen.
