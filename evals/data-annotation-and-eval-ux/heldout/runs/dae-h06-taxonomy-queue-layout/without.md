Below is a complete, implementation-ready specification for Kiteway Travel’s 35-label intent-classification screen (300 items/shift), resolving all six failure modes without breaking keyboard speed or QA validity.

---

## 1. Complete Screen Structure

Target desktop baseline: **`1440×900`** (cleanly fits down to **`1280×720`** with light inner scroll). **No full-page scrolling**: the shell is locked to `100vh` with independent scroll containers per pane so the customer message, taxonomy, and guideline panel never scroll each other out of sight.

```text
+---------------------------------------------------------------------------------------------------+
| Kiteway · Support Intents   [====][====][==--][----][----][----]   Drafts(3) Recent(R) Pause(P) ? |
|                             Block 3 of 6 · 118/300 · 32 to meal    (no % badge, no red timer)     |
+--------------------------+-------------------------------------------+----------------------------+
| MESSAGE READER (25%)     | INTENT TAXONOMY & ESCAPE HATCH (47%)      | GUIDELINE INSPECTOR (28%)  |
| 320–460 px               | 480–720 px                                | 340–420 px                 |
|                          |                                           |                            |
| [Email · Dec 18 · Web]   | [/] Filter 35 intents or keywords...  35  | 3.3 Stay dates / room      |
| (Identical metadata for  | (Chord HUD: "Group 3 · 1–6 · Esc cancel") | Hotel Booking · [Pin] [C]  |
|  live & blind QA items)  |                                           |                            |
|                          | +-------------------+-------------------+ | DEFINITION                 |
| Earlier context (1) [>]  | | 1 Flights: Book   | 2 Flights: Day-of | | Guest asks to change hotel |
| ------------------------ | | ( ) 1 Fare quote  | ( ) 1 Check-in    | | check-in/out dates, nights,|
| CURRENT MESSAGE          | | ( ) 2 New booking | ( ) 2 Delay/status| | or room category.          |
| "Hi, my BOS-MIA flight   | | ( ) 3 Date/time   | ( ) 3 Cancel/rebk | |                            |
|  was cancelled so I need | | ( ) 4 Route chg   | ( ) 4 Missed conn | | INCLUDE WHEN               |
|  to push my hotel check- | | ( ) 5 Name fix    | ( ) 5 Bag fees    | | - Moving nights earlier/   |
|  in to Friday night."    | | ( ) 6 Cancel bkg  | ( ) 6 Lost/dmg bag| |   later on existing stay   |
|                          | | ( ) 7 Seat/upgrd  | ( ) 7 Special asst| | - Room upgrade/downgrade   |
|                          | +-------------------+-------------------+ |                            |
| [Safe attachment chip]   | | 3 Hotels: Book    | 4 Hotels: Stay    | | NOT THIS -> USE INSTEAD    |
| (if body references an   | | ( ) 1 Search/rate | ( ) 1 Stay issue  | | -> 2.3 Cancel/rebook if    |
|  unrendered file/image)  | | ( ) 2 New booking | ( ) 2 Post-stay   | |    flight is primary block |
|                          | | (*) 3 Dates/room  | ( ) 3 Deposit hold| | -> 3.4 Hotel cancellation  |
| [v] Annotator note (N)   | | ( ) 4 Cancel stay | ( ) 4 Folio/rcpt  | |                            |
| [ optional text box... ] | | ( ) 5 Check-in/out| ( ) 5 Loyalty pts | | EXAMPLES                   |
|                          | | ( ) 6 Amenities   |                   | | [+] "Can I add Thursday    |
|                          | +-------------------+-------------------+ |     night to res #881?"    |
| (Shown only if reopened: | | 5 Pay & Refunds   | 6 Account & Gen   | | [-] "My room AC is broken" |
|  "Previously: 2.3 · r1") | | ( ) 1 Pay failure | ( ) 1 Login/MFA   | |     -> use 4.1 Stay issue  |
|                          | | ( ) 2 Dup/bad chg | ( ) 2 Profile upd | |                            |
|                          | | ( ) 3 Refund stat | ( ) 3 App/web bug | | [Compare C] [All Rules G]  |
|                          | | ( ) 4 Credit/vchr | ( ) 4 Agent only  | | Guidelines v4.2 · Dec 12   |
|                          | | ( ) 5 Invoice/prm | ( ) 5 Other*      | | Flag unclear rule          |
|                          | +-------------------+-------------------+ |                            |
|                          | ========================================= |                            |
|                          | CANNOT CLASSIFY — excludes from training  |                            |
|                          | [E] Blank · Corrupted · Non-English ·     |                            |
|                          |     Spam/bot · Broken redaction · Lead    |                            |
+--------------------------+-------------------------------------------+----------------------------+
| * Autosaved locally      | Selected: 3.3 Stay dates / room           | [Save ⌘S] [Draft+Next D]   |
|   (Undo toast floats up) | (flips to amber if Escape Hatch active)   | [ Submit Intent & Next ⌘↵ ]|
+--------------------------+-------------------------------------------+----------------------------+
```

### Pane Specs & Responsive Rules
- **Top Bar (`56 px`, fixed):** Queue title, 6-segment shift bar (see §8), `Drafts (N)` button, `Recent (R)` drawer trigger, `Pause (P)`, and `?` shortcut sheet. Zero QA badges, zero leaderboards, zero per-item stopwatches.
- **Left Pane — Message Reader (`25%`, `320–460 px`):** Plain-text sanitized message body (`15–16 px`, `1.55` line height, `max-width: 60ch`). Prior thread messages collapse above the divider labeled `Earlier message — context only`; target message carries a clear `CURRENT MESSAGE` anchor. Collapsible `Annotator note (N)` sits below. Unrendered attachments appear as explicit neutral chips (e.g., `[Image attachment failed to load]`) so corrupted/image-only messages are immediately identifiable.
- **Center Pane — Taxonomy & Escape Hatch (`47%`, `480–720 px`):** Sticky `/` search input at top, **2-column × 3-row group grid** (all 35 labels visible simultaneously with no tabs or accordions—7 rows × `25 px` + header fits `~210 px` per row, fitting cleanly inside `1440×900` with minimal scroll on `1280×720`), and a **pinned Escape-Hatch tray** below a hard visual divider at the bottom of the pane.
- **Right Pane — Guideline Inspector (`28%`, `340–420 px`):** Permanently visible inline reference pane; never collapses on mouseout.
- **Bottom Action Bar (`64 px`, fixed):** Left = save/sync status (`Autosaved locally`, `Draft saved · 14:22`, `Offline — queued locally`, or `Editing reopened #118 · rev 2`); Center = unambiguous summary chip of current outcome; Right = `Save Draft (⌘S)`, `Defer to Drafts (D)`, and primary commit CTA (`Submit Intent & Next`, dynamically switching color and label for exclusions/escalations).
- **Breakpoints:**
  - `≥1280 px`: full 3-column layout above.
  - `1024–1279 px`: 2-column (`Message 36%` | `Taxonomy 64%`) with Guideline Inspector sliding open as a persistent dockable right drawer (pinned open by default for the first shift or toggled via `I`).
  - `<1024 px`: warning banner recommending desktop width for 300-item shifts; stacked tabs (`Message` / `Labels` / `Guidelines`) with sticky bottom action bar.
- **Accessibility:** Color is never the sole state signal (pair icons + text + border style). Enforce WCAG AA `≥4.5:1` contrast, `prefers-reduced-motion`, and an `aria-live="polite"` region announcing item load, chord state, save status, and undo toasts without moving keyboard focus.

---

## 2. Label Taxonomy Grouping (35 Intents)

Replace the flat alphabetical list with **6 domain- and lifecycle-ordered groups (5–7 labels each)**. Preserve existing backend `intent_id` keys via a display/config map so historical model labels remain intact while UI names stay compact (≤26 characters to fit 2-column cards without wrapping).

| Group | Key | Count | Labels (ordered by workflow lifecycle, not A–Z) |
| :--- | :---: | :---: | :--- |
| **1. Flights: Booking & Changes** | `1` | 7 | `1.1` Flight search & fare quote · `1.2` New flight booking · `1.3` Date / time change · `1.4` Route / destination change · `1.5` Passenger name correction · `1.6` Flight cancellation *(customer-initiated)* · `1.7` Seat selection & upgrade |
| **2. Flights: Travel Day & Disruptions** | `2` | 7 | `2.1` Check-in & boarding pass · `2.2` Flight status / delay · `2.3` Carrier cancel & rebooking · `2.4` Missed connection · `2.5` Baggage allowance & fees · `2.6` Lost / damaged baggage · `2.7` Special assistance / ADA |
| **3. Hotels: Booking & Changes** | `3` | 6 | `3.1` Hotel search & availability · `3.2` New hotel booking · `3.3` Stay dates / room change · `3.4` Hotel cancellation · `3.5` Check-in / check-out req. · `3.6` Amenities & special req. |
| **4. Hotels: Stay Issues & Billing** | `4` | 5 | `4.1` Issue during active stay · `4.2` Post-stay complaint · `4.3` Deposit / incidental hold · `4.4` Receipt & folio request · `4.5` Hotel loyalty / points |
| **5. Payments, Refunds & Credits** | `5` | 5 | `5.1` Payment failed / declined · `5.2` Duplicate / bad charge · `5.3` Refund status & timeline · `5.4` Credit / voucher redeem · `5.5` Tax invoice & promo code |
| **6. Account, App & General** | `6` | 5 | `6.1` Login / password / MFA · `6.2` Profile & traveler update · `6.3` App / web technical error · `6.4` Agent escalation *(no topic)* · `6.5` **Other valid intent** *(catch-all)* |

**Total: 7 + 7 + 6 + 5 + 5 + 5 = 35 labels.** *(Note: replace display labels 1:1 with Kiteway’s canonical 35 `intent_id`s in config; keep the 6-group structure and `5–7` cap per group.)*

### Multi-Intent & Top Confusable Tie-Breakers
Display these rules in the Inspector’s default/empty state and inside each affected label’s `Not this` links:
- **Customer cancel vs. carrier disruption:** Customer wants out voluntarily → `1.6`; airline cancelled/delayed the flight and traveler needs recovery → `2.3` (even if they ask for a refund).
- **Multi-intent message** *(e.g., flight cancelled + push hotel dates)*: Classify by the **earliest blocking travel event** (here `2.3`), and optionally record the downstream need in `Annotator note` (do not emit a second training label unless the classifier schema moves to multi-label).
- **Explicit topic + "let me talk to a human":** Always pick the underlying topic; reserve `6.4 Agent escalation (no topic)` strictly for messages giving *zero* topic.
- **Active stay vs. post-stay vs. request:** Pre-arrival room wish → `3.6`; broken AC while checked in → `4.1`; complaint after checkout → `4.2`.
- **`6.5 Other valid intent`:** Only for **readable English Kiteway support messages** whose genuine intent isn’t in `1.1–6.4`. Selecting `6.5` reveals a **required inline field** (`Suggested topic`, e.g., `"travel insurance claim"` or `"pet carrier fee"`), feeding quarterly taxonomy reviews.

---

## 3. Inline Guideline Behavior

**Hard rule: zero hover-only tooltips.** Every label definition stays accessible without holding a pointer over a tiny target.

1. **Pinned Right-Hand Inspector (always populated):**
   - **Focus updates preview, mouseout never clears it.** Moving keyboard focus (`j`/`k`, arrows, chord group) or hovering a row for `≥250 ms` (hover-intent delay) loads that label’s card with a subtle `Previewing` badge; on `mouseleave`, the Inspector **reverts to the currently selected label** (or stays pinned if locked via `[Pin]`).
   - Before any label is focused on the item, the Inspector shows the **3 Quick Disambiguation Rules** (`Flight vs Hotel`, `Cancel vs Disruption`, `Other vs Cannot Classify`) rather than blank space.
   - **Fixed 5-block card layout** (no accordion hiding critical distinctions):
     1. Label title, Group tag, `intent_id` slug, version badge.
     2. **Definition** — 1–2 sentences starting with the action verb.
     3. **Include when** — 2–3 terse bullets.
     4. **Not this → Use instead** — clickable/keyboard-focusable sibling links jumping directly to the confusable label (`-> 2.3 Carrier cancel & rebooking`).
     5. **Examples** — 2 positive snippets (1 airline + 1 hotel/edge) + 1 negative near-miss explaining why it belongs elsewhere.
2. **Side-by-Side Compare Mode (`C`):**
   - When torn between a selected label and another focused label, press `C` (or click `Compare`) to split the Inspector vertically (`Selected` on top, `Candidate` below), highlighting their `Not this` cross-reference lines so the annotator makes the call in place without losing selection.
3. **Full Searchable Guidelines Sheet (`G`):**
   - Opens a modal/drawer indexing all 35 definitions, synonyms, edge cases, and examples with highlighted matches. Selecting a match closes the drawer and selects that label (does not submit).
4. **Inline Micro-Hints & Version Stability:**
   - High-confusion labels (`1.6`, `2.3`, `4.1`, `4.2`, `6.4`, `6.5`) display a permanent 3–4 word muted parenthetical inline (e.g., `6.4 Agent escalation (no topic)`).
   - Inspector footer shows **`Guidelines v4.2 · Dec 12`** and a non-blocking **`Flag unclear rule`** link (files a policy ticket referencing `item_id` + `intent_id` without altering the label). Never silently change definitions mid-shift; updated labels carry a subtle `Updated` pill for 7 days after a version bump.

---

## 4. Keyboard-Shortcut & Input-Guard Grammar

### Core Grammar Principles
- **Two-stroke home/number-row chords** let annotators hit all 35 labels (plus all 6 escape hatches) directly without memorizing 35 arbitrary letters.
- **Select ≠ Submit.** Chords and `Space` only *select* a label and show its guideline card; submitting is always a separate, deliberate action so mis-keys cost one tap to fix.
- **Zero OS/browser shortcut hijacks.** Never override `⌘/Ctrl+C`, `⌘/Ctrl+F`, `⌘/Ctrl+A`, `⌘/Ctrl+R`, or native text-input `⌘/Ctrl+Z`.

### Conflict-Free Shortcut Map

| Key | Context / Effect |
| :--- | :--- |
| **`1`–`6`** | Enters **group chord** for `1.5 s` (`Group 3 · Press 1–6 to select · Esc to cancel`). Highlights that group card, displays numeric badges `1`–`7` beside each row. Second digit selects the label and exits chord mode. |
| **`e`** | Focuses **`Cannot Classify` Escape-Hatch tray** and enters escape chord for `1.5 s` (`Press 1–6`). Second digit selects disposition (see §5). |
| **`j` / `k`** or **`↓` / `↑`** | Moves focus highlight across visible labels (or filtered matches in `/`). |
| **`Space`** | Selects the currently focused label or disposition (never submits). |
| **`/`** | Focuses the sticky **Label Filter** input (fuzzy matches name, `intent_id`, synonyms like `"folio"`, `"rebook"`, `"mfa"`). Inside: `↓`/`↑` moves match, `Enter` selects label & returns focus to canvas, `Esc` clears & exits. |
| **`c`** | Toggles **Compare mode** between selected label and currently focused label. |
| **`g`** | Opens/closes full searchable **Guidelines Reference Sheet**. |
| **`n`** | Focuses **Annotator note** textarea. |
| **`Ctrl/Cmd + S`** | **Save Draft** on server and stay on current item. |
| **`d`** | **Defer to Drafts & Next** (parks item in `Drafts`, loads next live item; does not count as completed). |
| **`Ctrl/Cmd + Enter`** | **Primary Commit:** `Submit Intent & Next` / `Exclude & Next` / `Escalate & Next` (disabled until valid selection + any required field passes). |
| **`u`** | **Undo** last submit, exclude, or draft-defer within the `10 s` grace window (when focus is outside text inputs). |
| **`r`** | Toggles **Recent Submissions** drawer (last 20 committed items / current shift). |
| **`p`** | **Pause shift** / start break immediately (freezes active-time metric, saves draft). |
| **`Esc`** | Layered cancel in strict priority order: `1)` active chord → `2)` topmost modal/drawer → `3)` search filter / text-input blur → `4)` Compare mode. |
| **`?`** | Opens/closes keyboard shortcut cheat sheet. |

*Note on bare `Enter`*: Keep bare `Enter` **disabled** for submission by default to eliminate accidental commits after clicking a link or navigating focus; offer an opt-in user setting (`Allow Enter to submit outside inputs`, default **OFF**) only for experienced annotators if desired.

### Input-Guard Rules (Mandatory)
1. **Editable-Target Guard:** Compute `isTyping = target.matches('input, textarea, select, [contenteditable="true"], [role="combobox"]')`. When `true`, suppress **all** bare single-key shortcuts (`1–6`, `e`, `j/k`, `d`, `u`, `p`, `r`, `c`, `g`, `n`, `/`, `?`, `Space`). Only `Esc`, `Tab`/`Shift+Tab`, `Ctrl/Cmd+S`, and `Ctrl/Cmd+Enter` remain active.
2. **Native Undo Guard:** Inside any text box, `Ctrl/Cmd+Z` performs standard browser text undo; queue undo lives on `u` (outside inputs) and the toast button, so text editing is never broken.
3. **IME Composition Guard:** Ignore shortcut handlers when `event.isComposing === true` or `event.keyCode === 229`.
4. **Modifier Guard:** Ignore bare-key bindings whenever `event.metaKey || event.ctrlKey || event.altKey` is held.
5. **Key-Repeat Guard:** Reject `event.repeat === true` on `Ctrl/Cmd+Enter`, `d`, `u`, `p`, and chord digits so holding a key never blasts through multiple items.
6. **Chord Timeout & Invalid-Key Guard:** Group/escape chords expire after `1.5 s` or on blur; pressing an out-of-range key (e.g., `9` inside Group 4) cancels the chord silently with a brief HUD shake/hint (`No label 4.9 — cancelled`) and never fires another shortcut.
7. **Post-Load Arming Window (`300 ms`):** After advancing to item `N+1`, reject commit shortcuts (`Ctrl/Cmd+Enter`, `d`) for `300 ms` so a rapid double-tap never commits the next unseen message.
8. **Double-Submit & Idempotency Guard:** On commit click/shortcut, immediately transition CTA to `submitting` (disabled + spinner) with a per-attempt `client_request_id` UUID until server ACK or error.
9. **Overlay Focus Trap:** While a modal, break prompt, or Guidelines sheet is open, pause all queue shortcuts; `Esc` closes only the top layer and restores focus to the exact element that opened it.
10. **Text-Selection Safety:** Drag-selecting or copying text inside the Message Reader never shifts label focus or triggers clicks.
11. **Validation Gate:** Block `Ctrl/Cmd+Enter` with a crisp inline focus jump if: no intent or disposition is picked, `6.5 Other valid intent` is missing `Suggested topic`, or `Escalate to lead` is missing a 1-line note.

---

## 5. Escape-Hatch Separation

**Goal:** Guarantee corrupted, blank, non-English, or bot messages can *never* enter the 35-label intent dataset or contaminate `6.5 Other valid intent`.

### Dual-Track Layout & Mutual Exclusivity
- In the DOM, render **two separate `<fieldset role="radiogroup">` regions**:
  - Track A: `Intent Classification (35 English support intents)` — clean white/neutral group cards.
  - Track B: **`CANNOT CLASSIFY — Excludes from training set`** — separated below a `2 px` divider in a visually distinct muted-amber/slate tray with a warning icon and `[E]` badge.
- Selecting any Escape Hatch **clears** any selected Track A intent (showing an inline notice: `"Excluded as Non-English — intent cleared · Switch back to intent"`), and vice versa.
- **CTA visually changes track:**
  - Track A active → Primary brand button: **`Submit Intent & Next  ⌘↵`**
  - Exclude disposition active → Amber/slate button: **`Exclude & Next  ⌘↵`**
  - Escalation active → Neutral outline-accent button: **`Escalate to Lead & Next  ⌘↵`**

### Escape-Hatch Dispositions (`[E]` then `1`–`6`)

| Code | Label | Routing Destination | Required Input? |
| :--- | :--- | :--- | :--- |
| `E1` | **Blank / empty** (`blank_or_empty`) | Data-ops drop log *(also pre-filter 0-char/whitespace upstream)* | None |
| `E2` | **Corrupted / garbled** (`corrupted_encoding`) | Ingestion / encoding bug queue *(mojibake, broken HTML, unrendered-only image)* | Optional tag (`Encoding` / `Truncated` / `Missing image`) |
| `E3` | **Non-English** (`non_english`) | Multilingual / translation queue | Optional language dropdown (incl. `Mixed / unknown`) |
| `E4` | **Spam / bot noise** (`spam_or_bot`) | Noise filter dataset *(auto-replies, OOO, promos, smoke tests)* | None |
| `E5` | **Broken redaction / PII** (`pii_redaction_broken`) | Security & redaction QA *(meaning wiped by `[REDACTED]` or exposed card/passport)* | Optional 1-line note |
| `E6` | **Escalate to lead** (`needs_specialist_review`) | Lead adjudication queue *(ambiguous policy gap; keeps item out of `Other`)* | **Required** 1-line note |

### API / Database Guardrail
Never store exclusions as pseudo-labels inside `intent_id`. Enforce mutual exclusivity in the database schema:

```sql
outcome_type     TEXT NOT NULL CHECK (outcome_type IN ('intent', 'exclude', 'escalate')),
intent_id        TEXT NULL,
disposition_code TEXT NULL,
CHECK (
  (outcome_type = 'intent'   AND intent_id IS NOT NULL AND disposition_code IS NULL) OR
  (outcome_type IN ('exclude', 'escalate') AND intent_id IS NULL AND disposition_code IS NOT NULL)
)
```

Training pipelines query `WHERE outcome_type = 'intent' AND is_latest = true AND status = 'committed'`—making escape-hatch pollution structurally impossible.

---

## 6. Draft, Submit & Undo States

Replace destructive immediate overwrites with an **append-only revision model**, local + server drafts, and a 10-second live undo window plus session history.

### State Machine

```text
  [unseen] --(select/type)--> [editing_dirty] --(400ms)--> autosaved locally (IndexedDB)
                                 |        |
             (⌘S / Draft+Next)---+        +---(⌘Enter, valid)---> [submitting]
                     v                                             /    |    \
               [draft_saved] <----(Keep draft / Retry)---- [failed]   (409)  (200 OK)
                 (in Drafts;                                          |         v
                  excluded from                             [conflict_modal] [submitted_undoable]
                  training & quota)                          (side-by-side)  (rev n+1 written;
                                                                              10s Undo toast)
                                                                              /           \
                                                                    (Undo U / Recent)   (window/batch lock)
                                                                            v                  v
                                                                 [reopened_editing]        [locked]
                                                                 (appends rev n+2;   (lead-only rework
                                                                  queue cursor kept)  request required)
```

### State & Transition Rules
| State | Persistence | Counts toward `300` quota? | Included in training export? | User Feedback / Controls |
| :--- | :--- | :---: | :---: | :--- |
| **`unseen`** | Queue lease | No | No | Clean state; default Quick Rules in Inspector. |
| **`editing_dirty`** | Local `IndexedDB` (`annotator_id + item_id`, `400 ms` debounce) | No | No | `● Unsaved — local backup` pill; `beforeunload` warning only if offline/un-synced. |
| **`draft_saved`** | Server draft table (`status = 'draft'`), separate from committed rows | **No** | **No** | `Draft saved · HH:MM`; increments `Drafts (N)` badge; `D` parks item & loads next live item. |
| **`submitting`** | Disabled UI + `client_request_id` idempotency key | Pending | No | Spinner on primary CTA; ignores repeat submits. |
| **`submitted_undoable`** | **Append-only** `annotation_revisions` row (`rev = prev + 1`, `supersedes_revision_id`) | **Yes** | Yes (after batch lock) | Non-shifting floating toast above footer with `10 s` countdown + `Undo (U)`. |
| **`submit_failed`** | Local draft preserved untouched | No | No | Persistent inline error banner; **never advances & discards work**. Exposes `[Retry]` and `[Save as draft]`. |
| **`conflict_stale_revision` (409)** | Local draft preserved | No | No | Side-by-side comparison (`Your draft` vs `Saved rev 2 by <user> at HH:MM`): `[Reload latest]` · `[Save mine as new rev]` · `[Park in Drafts]`. Zero silent overwrites. |
| **`reopened_editing`** | Loaded via `Undo (U)` or `Recent (R)` / `Drafts` | Holds prior count until updated/undone | Prior rev remains until replaced | Banner: `"Editing #118 (previously 2.3 · rev 1)"` + `[Save New Revision ⌘↵]` & `[Cancel & Return to Queue]`. Preserves annotator’s exact live queue cursor. |
| **`locked`** | Post-batch export / QA adjudication | Yes | Yes | Read-only in `Recent`; exposes `[Request Re-annotation]` instead of silent edit. |

### Why Append-Only + Immediate Commit (Not a 5 s Client Delay)
Writing immediately on `Submit` and letting `Undo (U)` post a reverting revision (`rev n+2` restoring prior draft/state and decrementing the completed counter `119 → 118`) eliminates lost labels if a browser tab closes or Wi-Fi drops during a client-side countdown. Offline drops flip the top status chip to `Offline — edits saved locally` and disable final commits while still allowing drafting.

### Exact Toast & Status Microcopy
- Intent submit: `Saved · 3.3 Stay dates / room  |  Undo (U) · 10s`
- Exclusion: `Excluded · Non-English  |  Undo (U) · 10s`
- Draft defer: `Moved to Drafts (3 open)  |  Undo (U) · 10s`
- Undo executed: `Restored #118 for editing`
- Submit failure: `Couldn't save #118. Your choice is kept locally. [Retry] [Save as draft]`

---

## 7. Blind QA-Item Handling

Removing the faint `Audit check` badge alone is insufficient—subtle DOM hints, ID patterns, or timing leaks still let annotators game audits. Enforce **4-layer blinding**:

1. **Visual & DOM Parity:**
   - Remove the `Audit check` badge, CSS classes, icons, borders, and tooltips entirely.
   - Strip all QA-specific attributes (`data-qa`, `data-gold`, `aria-label` hints). Live items and blind QA items render from the **exact same React/HTML component branch**.
   - Match all visible metadata chips (channel, redacted booking ref pattern, realistic relative timestamp, thread length) to the live queue distribution.
2. **API, Payload & Timing Parity:**
   - **Same endpoints** (`/api/queue/next`, `/api/annotations`), identical JSON schema, keys, HTTP status codes, and headers. Never serialize `is_gold`, `expected_intent`, `qa_source`, or `audit_id` to the client.
   - Use opaque server-issued `task_token` UUIDs (never sequential or prefixed IDs like `gold-042` vs `prod-91834`).
   - **Asynchronous scoring:** Persist the annotation and return `200 OK` identically for both item types; evaluate QA match on a background worker after commit so DevTools latency shows zero delta.
   - Isolate all QA fields, expected answers, and scores behind a separate `/admin/qa` endpoint and role permission.
3. **Behavioral & Injection Parity:**
   - Identical `Draft`, `Undo`, `Note`, `Escalate`, and Escape-Hatch behavior on gold items.
   - **Score only the final committed revision** (post-`10 s` undo window / post-batch lock) so fixing a typo via `Undo` never triggers a false QA miss.
   - **No mid-shift right/wrong pop-ups** on live items (immediate feedback teaches annotators which items are gold). Keep instant-feedback drills strictly inside a separate *Onboarding / Calibration Practice Mode*.
   - **Jittered cadence & mixed types:** Inject **4–6% blind QA items (12–18 per 300-item shift)** at randomized positions across *all 6 blocks* (never fixed slots like #50 or #100) to measure fatigue drift accurately. Include **1–2 escape-hatch gold items** (e.g., corrupted encoding, non-English) per shift so annotators cannot assume every QA check is a valid intent.
   - Render blind QA items identically inside `Recent Submissions`, `Drafts`, and `Undo` toasts.
4. **Deferred Coaching & Gold-Set Hygiene:**
   - Release aggregate accuracy, confusion pairs, and *retired/rotated* example reviews **after shift close** (or during a weekly calibration session), never mid-shift or on break cards.
   - **Audit the auditors:** Flag any gold item where `≥40%` of calibrated reviewers choose the same *alternative* label and route it to Lead review—it often reflects a stale or ambiguous guideline, not reviewer error.

---

## 8. Shift Pacing (300 Items / Shift)

Replace the tiny `%` corner readout with **6 manageable blocks of 50 items** (~50–62 min active per block at ~60–75 s/item ≈ **5.5–6.25 hrs active labeling** + **~70–85 min breaks & closeout** inside an 8-hour shift).

### Block & Break Schedule

| Block | Items | Target Focus | Post-Block Cue (between items only) |
| :---: | :---: | :--- | :--- |
| **1** | `1–50` | Warm-up | **5-min micro-break** (eye rest / stretch / water) — *soft prompt* |
| **2** | `51–100` | Peak focus | **15-min paid break** (away from screen) |
| **3** | `101–150` | Mid-shift | **30–45-min meal break** (midpoint checkpoint) |
| **4** | `151–200` | Post-lunch reset | **5-min micro-break** (eye rest / stretch) — *soft prompt* |
| **5** | `201–250` | Late shift | **15-min paid break** (final reset) |
| **6** | `251–300` | Closing sprint + `Drafts` pass | **Shift Complete Closeout** (must review open Drafts) |

### Progress Display & Break Mechanics
- **Header Progress Bar:** 6 segmented bars showing exact state (`[====][====][==--][----][----][----]`), paired with **`Block 3 of 6 · 118/300 · 32 to meal`** (and hovering/expanding shows `18/50 this block`). Keep **`Drafts (3)`** clearly separate so deferred items never masquerade as finished progress.
- **No per-item countdown clock or red timer:** Per-item stopwatches punish careful guideline lookups and inflate error rates. Offer an optional, **toggleable** calm estimate (`~52m left in block` / `Hide pace estimate`). **No peer leaderboards** and **no mid-shift QA accuracy scores** on break cards (prevents both rushing and gold-block anxiety).
- **Safe Break Triggers (item boundaries only):**
  - Fire **after** the `Submit` / `Exclude` completing item `50`, `100`, `150`, `200`, or `250`—never interrupt mid-message.
  - **Time-based fallback:** If an unusually tough batch hits **`60` continuous active minutes** without reaching item 50, offer the micro-break prompt after the next submission so hard queues never starve breaks.
  - **Break card options:** `Start Break (5 min)` (primary focus, calm ambient timer + `20-20-20` eye-rest cue, saves drafts automatically so locking the screen is safe) or `Snooze 10 items` (max **1 snooze** on 5-min micro-breaks; `15-min` and meal breaks re-prompt calmly without blocking voluntary overrides logged neutrally).
- **Voluntary Pause (`P`) & Idle Guard:** Pressing `P` pauses the queue and freezes active-time tracking immediately (`Shift paused — all drafts saved`). After **`3 min` of zero interaction**, auto-pause active-time tracking so water/Slack/restroom breaks never skew pace metrics.
- **Anti-Fatigue Gentle Cue:** Only if an annotator submits an unusually fast streak (e.g., **`≥8` consecutive items `<10 s` each**), show a calm, dismissible, non-punitive nudge (`"Moving quickly on this stretch — take a short breather?"`) rather than a disciplinary warning.
- **End-of-Shift Closeout (Item 300):** Summarizes **`274 Labeled · 19 Excluded · 7 Escalated · 2 Drafts open`**. Highlights **`[Resolve 2 Drafts]`** above **`[End Shift]`** so drafts never go orphaned; if a shift ends early (part-time/overtime cap), displays **`Shift saved · 242/300`** neutrally and resumes at Block 5 cleanly next session.

---

## Implementation Rollout Checklist (Suggested Order)
1. **Backend & DB first (non-breaking):** Add `outcome_type` + `CHECK` constraint, `annotation_revisions` append-only table, server draft endpoints, idempotency key, and strip all QA fields/IDs/sync scoring from client endpoints.
2. **Taxonomy config:** Map existing 35 `intent_id`s into the 6 workflow groups with guideline JSON (`definition`, `include`, `not_this_links`, `examples`, `version`).
3. **UI shell & input guards:** Ship 3-pane layout, chord grammar + input-guard hook, separate Escape-Hatch tray, persistent Inspector, and `Draft`/`Undo`/`Recent` drawer.
4. **Pacing & QA blinding verification:** Enable 6×50 shift bar + break triggers, run a DevTools/DOM audit confirming zero QA leaks across HTML, CSS, network payload, and latency, and calibrate block targets after Week 1 pilot data.
