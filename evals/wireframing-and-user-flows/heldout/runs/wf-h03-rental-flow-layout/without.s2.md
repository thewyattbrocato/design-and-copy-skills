# Northstar Gear Rental — B2B Checkout Flow & Wireframe Inventory

## 1. Assumptions & Configurable Thresholds

Numeric policies are parameterized so engineering and ops can tune them without altering screen flow:

- **`[THRESHOLD_AMOUNT]`** — Max order subtotal eligible for Instant Book (exceeding it routes to Custom Quote).
- **`[MAX_INSTANT_DAYS]`** — Max rental duration for Instant Book (multi-week orders beyond this route to Custom Quote).
- **`[DEPOSIT_RATE]`** — Refundable credit card deposit hold percentage (or per-SKU flat tier) placed separately from or alongside the rental charge.
- **`[HOLD_LOCK_MINS]`** — Soft inventory lock duration once a customer enters payment (`S05`), auto-released on timeout, exit, or switch to Quote.
- **`[QUOTE_SLA_HOURS]`** — Business-hour target response window shown after submitting a Quote request.
- **`[QUOTE_EXPIRY_HOURS]`** — Validity window for an approved quote's locked pricing and reserved inventory.
- **Pre-selected dates:** If the customer already set rental dates in the catalog header, `S01` opens pre-filled and immediately runs the availability check rather than forcing re-entry.
- **Shared steps with mode variants:** `S03` and `S04` are reused across both tracks, labeled `S03-I`/`S04-I` (Instant) and `S03-Q`/`S04-Q` (Quote) where fields differ.
- **Call for availability items:** Never block on live inventory in `S01`; they still require target dates so reps can quote accurately.

---

## 2. End-to-End Text Flow Diagram

```text
[Catalog / Product Detail / Saved List]
                  |
                  v
       +--------------------+       0 items / cleared / expired
       |     S00: Cart      |--------------------------------------> [S00-E: Empty Cart]
       +--------------------+                                         (browse, reorder,
                  | Proceed to Checkout                                restore saved list)
                  | (or "Request Quote" intent)
                  v
       +--------------------+       standard item conflict
       | S01: Dates & Live  |--------------------------------------> [S01-U: Dates Unavailable]
       |      Avail. Check  | <-------------------------------------  (shift dates, reduce qty,
       +--------------------+    new window / swap / qty edit          swap SKU, remove item)
                  |                                                          |
                  | Dates valid (or Call-for-Avail only)                     | Escalate conflict
                  v                                                          +--> [Jump -> S03-Q]
       < D01: Track Eligibility Evaluation >
         Triggers Quote if ANY of:
         (a) Item marked "Call for availability"
         (b) Subtotal > [THRESHOLD_AMOUNT]
         (c) Duration > [MAX_INSTANT_DAYS] (multi-week)
         (d) Customer chose "Request Quote" (e.g., PO/Net terms)
                  |
      +-----------+-----------------------+
      |                                   |
      | Standard & within limits          | Mixed (Std + Flagged)
      | (no explicit quote intent)        | OR Crossed threshold mid-flow
      |                                   v
      |                         +--------------------+
      |                         | S02: Track Decision|---- Trim / shorten ---> [Jump -> S00 / S01]
      |                         |  (Split / Bundle)  |
      |                         +--------------------+
      |                          |                  |
      |             Split order  |                  | Bundle all as Quote
      |         (Draft A Instant |                  | (or Quote-only cart
      |        + Draft B Quote)  |                  |  bypasses S02)
      v                          v                  v
  [INSTANT BOOK TRACK]                          [CUSTOM QUOTE TRACK]
  +------------------------------+              +------------------------------+
  | S03-I: Account, Company &    |              | S03-Q: Account, Company &    |
  |        Project Details       |              |        Project Details       |
  +------------------------------+              +------------------------------+
                 |                                             |
                 v                                             v
  +------------------------------+              +------------------------------+
  | S04-I: Fulfillment & Site    |              | S04-Q: Fulfillment & Site    |
  |        Logistics             |              |        Logistics             |
  +------------------------------+              +------------------------------+
                 |                                             |
                 v                                             v
  +------------------------------+              +------------------------------+
  | S05: Payment & Refundable    |              | S08: Quote Scope, Terms &    |
  |      Deposit Hold            |              |      Final Review            |
  |   [Soft-lock timer starts]   |              |   (no card / no hold)        |
  +------------------------------+              +------------------------------+
                 |                                             |
                 v                                             | Submit RFQ
  +------------------------------+                             v
  | S06: Final Review & Submit   |              +------------------------------+
  |  (re-checks avail. + hold)   |              | S09: Quote Pending Review    |
  +------------------------------+              |  (SLA timer, editable,       |
     |           |            |                 |   cancelable, no charge)     |
     | OK        | Race-cond  | Hold            +------------------------------+
     |           | unavail.   | declined            |          |           |
     |           v            v                     | Revise/  | Approved  | Declined/
     |        [S06-U]      [S06-D]                  | Q&A      | (locked)  | Expired
     |        fix dates/   retry card,              v          v           v
     |        swap/remove  switch card,          [S09-R]    [S09-A]     [S09-X]
     |        or -> S08    save draft,           Customer   Accept:     Clone/edit
     v                     or -> S08             responds   - Card  --> [Jump -> S05]
  +------------------------------+               |  |       - PO/Net -> [Jump -> S07]
  | S07: Instant Booking         |               |  +-----> [S09-X] if declined
  |      Confirmed               |               +--------> [S09-A] if accepted
  +------------------------------+
     |
     +--- (If Draft B pending from S02 split) ------------> [Jump -> S08, pre-filled]
```

> **Note on Back/Edit Paths:** Every checkout step (`S01`–`S06`, `S08`) supports direct **Back** navigation and section-level **Edit** jumps without wiping unrelated inputs. Full rules are mapped in Section 4.

---

## 3. Summary of Key Paths

### Happy Paths
- **Happy Path A — Instant Book (standard items, within threshold):**
  `S00` → `S01` → `D01` (auto-route) → `S03-I` → `S04-I` → `S05` → `S06` → `S07`
- **Happy Path B — Custom Multi-Week / Flagged Quote:**
  `S00` → `S01` → `D01` (auto-route, or `S02` if mixed/threshold crossed) → `S03-Q` → `S04-Q` → `S08` → `S09`
- **Happy Path C — Mixed Cart Split:**
  `S00` → `S01` → `D01` → `S02` (Split) → `Draft A`: `S03-I` → `S04-I` → `S05` → `S06` → `S07` → handoff to `Draft B`: `S08` (with `S03`/`S04` copied) → `S09`
- **Happy Path D — Approved Quote Conversion:**
  `S09` → `S09-A` → *(Card path)* `S05` (locked quote pricing, skips `S01`) → `S06` → `S07` **OR** *(Approved Net/PO path)* `S07` (`Confirmed — PO`)

### Non-Happy States Index

| Non-Happy State | Screen ID | Trigger | Recovery Exits |
| :--- | :--- | :--- | :--- |
| **Empty cart** | `S00-E` | Direct visit with 0 items, last item removed, cart cleared, or expired session | Browse catalog, reorder past rental, load saved gear list, sign in |
| **Dates unavailable (pre-checkout)** | `S01-U` | Standard SKU qty exceeds stock or blackout window in `S01` | Shift dates, accept nearest available window, reduce qty, swap equivalent SKU, remove item, escalate to Quote (`S03-Q`) |
| **Dates unavailable (at submit / race condition)** | `S06-U` | Inventory changed or soft-lock expired before `S06` capture | Same resolution options via `S01-U`, remove item (`S00`), or convert to Quote (`S08`); card is **not** charged |
| **Deposit hold declined** | `S06-D` | Issuer decline, insufficient credit limit for rental + hold, AVS/CVV mismatch, 3DS failure/abandon, gateway timeout | Retry same/new card (`S05`), trim order (`S00`/`S01`), convert to Quote (`S08`), message rep (if from `S09-A`), save draft & exit |
| **Quote pending review** | `S09` | RFQ submitted; awaiting rep review (no charge, no inventory lock) | Edit/update request (`S08`), upload missing COI/tax cert, withdraw/cancel, duplicate as new order, wait for `S09-R`/`S09-A`/`S09-X` |
| **Quote revised / expired / declined** | `S09-R`, `S09-X` | Rep counter-offers, needs info, item unavailable, or quote validity elapsed | Respond/accept revised terms, request re-quote, clone items to `S00`/`S01` |

---

## 4. Back, Edit & Re-Evaluation Matrix

| From | Edit Target | Trigger | Data Preserved | Invalidated / Re-Checked | Possible Track Switch? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `S01` | `S00` | Edit Cart / Back | Dates, entered notes | Re-runs `D01` and `S01` on return | Yes — adding flagged SKU or crossing `[THRESHOLD_AMOUNT]` switches to Quote |
| `S02` | `S00` / `S01` | Trim items / Shorten dates | Unchanged items, account info if saved | Re-runs `S01` + `D01`; dissolves any pending split | Yes — trimming below thresholds returns to Instant |
| `S03` | `S01` / `S00` | Back / Edit Dates or Cart | Company, contact, PO#, uploaded docs | Re-runs `S01` + `D01`; clears date-dependent delivery windows | Yes |
| `S04` | `S03` | Back / Edit Contact | Fulfillment choice, address, site notes | None (if contact stays valid) | No |
| `S04` | `S01` | Edit Dates | `S03` details, address, dock notes | Re-runs `S01` + `D01`; re-checks courier/pickup window availability & freight fee | Yes |
| `S05` | `S04` / `S03` | Back / Edit | Card token kept only within active session; `S03`/`S04` kept | Soft-lock paused/refreshed if editing `S04` (freight fee changes deposit/total if included) | No (unless date/item edited) |
| `S05` | `S00` / `S01` | Edit Cart / Dates | `S03`, `S04` | Releases soft-lock; re-runs `S01` + `D01`; recalculates total & deposit hold | Yes — crossing threshold moves to `S02`/`S08` |
| `S06` | `S05` | Edit Payment | All prior steps | Re-validates card & hold readiness before next submit | No |
| `S06` | `S04` / `S03` | Edit section link | All other sections | Re-calculates tax/freight & deposit hold amount if address/method changed | No |
| `S06` | `S00` / `S01` | Edit Cart / Dates | `S03`, `S04` | Releases soft-lock; re-runs `S01` + `D01`; requires re-accepting Terms | Yes (must explain track shift via `S02`) |
| `S08` | `S00` / `S01` / `S03` / `S04` | Edit section link | Quote notes, commercial prefs, all other sections | Re-runs `S01` + `D01` if cart/dates change | Yes — if all triggers clear, show optional "Switch to Instant Book" link |
| `S09` | `S08` | Edit Pending Request | Draft snapshot, uploaded docs, thread history | Marks quote `Updated — Re-queued for review`; resets/notes updated SLA | Only if withdrawn and rebuilt via `S00` |
| `S07` | Support / Order Detail | Modify or Cancel | Confirmed order snapshot | Post-booking changes follow cancellation/change policy (not checkout flow) | N/A |

**State-preservation rule:** Edits made inside a quote conversion (`S09-A` → `S05`/`S06`) do **not** allow silently changing items or dates without breaking the quote lock (prompt user: "Changing items or dates voids this locked quote and starts a re-quote in `S08`").

---

## 5. Screen-by-Screen Wireframe Inventory

*(Functional content and interaction inventory only — no HTML, CSS, or visual styling specs.)*

---

### `S00` — Rental Cart
- **Track:** Shared entry
- **Entry triggers:** Cart icon, "Add to Cart" confirmation, back/edit links from `S01`–`S08`, saved draft recovery
- **Purpose:** Inspect gear list, adjust quantities, surface eligibility flags before entering dates
- **Wireframe blocks & elements:**
  - Header with item count, saved-draft timestamp (if restored), and global rental date summary (if pre-set)
  - Line-item list: SKU/item name, category, day/week rate estimate, quantity stepper, remove button, accessory/required-cable indicator, availability badge (`Standard` vs `Call for availability`)
  - Instant-Book eligibility indicator: current subtotal vs `[THRESHOLD_AMOUNT]`, count of `Call for availability` items, explanation of why Quote may apply (non-blocking)
  - Order summary block: estimated subtotal (excl. delivery/tax/deposit), optional promo/contract code input
  - Utility bar: "Save Gear List", "Clear Cart" (with undo/confirmation)
- **Actions & transitions:**
  - Primary: **Continue to Dates & Availability** → `S01` (or `S00-E` if 0 items)
  - Secondary: **Request a Custom Quote Instead** → `S01` (with `quoteIntent = true`)
  - Secondary: **Continue Browsing** → Catalog
  - Row actions: Remove item (if last item → `S00-E`); edit quantity (updates threshold meter live)
- **Validation / rules:** Qty must be positive integer; optional per-SKU max instant qty notice. Bundle dependencies warn before removing required component (e.g., power supply/mount).
- **Back / edit behavior:** Persists cart across login and session timeouts where supported.
- **States:** Populated (Instant-eligible), Populated (Quote-likely / Mixed), Restored Draft, Loading/Syncing, Empty (`S00-E`).

---

### `S00-E` — Empty Cart *(Non-Happy State)*
- **Track:** Shared
- **Entry triggers:** Navigating to checkout/cart with 0 items, removing final item, clearing cart, expired anonymous cart
- **Purpose:** Explain why checkout can't proceed and provide low-friction re-entry paths
- **Wireframe blocks & elements:**
  - Status message explaining cart is empty (variant copy if triggered by clearing cart or session expiry)
  - Optional "Undo Clear Cart" link (when just cleared in session)
  - Re-entry block: link to Catalog categories, "Past Rentals / Reorder" (if signed in), "Saved Gear Lists" (if signed in), "Sign In to Retrieve Saved Cart" (if guest)
  - Direct contact line for urgent production requests
- **Actions & transitions:** Browse Catalog, Undo Clear → `S00`, Sign In → reloads account cart (`S00` or stays `S00-E`), Load Saved List → `S00`.
- **Validation / rules:** Direct URL access to `S01`–`S06`/`S08` with empty cart redirects here cleanly.
- **Back / edit behavior:** N/A (dead-end recovery screen).
- **States:** Default Empty, Just Cleared (with Undo), Session Expired.

---

### `S01` — Rental Dates & Availability Check
- **Track:** Shared
- **Entry triggers:** `S00` primary/quote action, edit-dates links from `S02`–`S08`
- **Purpose:** Capture exact rental window and verify live stock for all `Standard` items before routing
- **Wireframe blocks & elements:**
  - Rental schedule inputs: Start date & time (pickup/delivery), Return date & time (check-in/strike), computed rental duration (days/weeks), billing-days note (e.g., weekend/multi-week rule)
  - Multi-week / flexible-dates checkbox (useful for Quote orders; flags flexibility for rep)
  - Per-item availability status table: SKU, requested qty, status for selected window (`Available`, `Limited — X left`, `Unavailable`, or `Quoted by rep — Call for availability`)
  - Duration notice if window exceeds `[MAX_INSTANT_DAYS]` ("Multi-week orders route to Custom Quote")
  - Inline note explaining prep/buffer policy (not charged to customer unless applicable)
- **Actions & transitions:**
  - Primary: **Continue** → runs `D01`:
    - Any standard conflict → `S01-U`
    - All valid → `S03-I`, `S03-Q`, or `S02` depending on `D01`
  - Secondary: **Back to Cart** → `S00`
- **Validation / rules:** Return must be after start; start cannot violate minimum lead time (`[MIN_LEAD_HOURS]`); holiday/warehouse-closed dates flagged and blocked for pickup/return. `Call for availability` items bypass hard conflict blocking.
- **Back / edit behavior:** Preserves cart contents; returning with changed dates forces full re-check and notifies if threshold/track changed.
- **States:** Unselected dates (if no global dates), Pre-filled & Checking (loading), All Available, Conflict (`S01-U`), API Timeout/Check Failed (retry check or escalate to Quote `S03-Q`).

---

### `S01-U` — Dates Unavailable *(Non-Happy State)*
- **Track:** Shared (also reachable from `S06-U` race condition)
- **Entry triggers:** `S01` check returns insufficient stock or blackout date for ≥1 `Standard` SKU; or `S06-U`
- **Purpose:** Resolve conflicts inline without dumping the user back to an unguided catalog search
- **Wireframe blocks & elements:**
  - Conflict summary header: count of conflicting items vs. clear items; optional banner if redirected from `S06-U` confirming card was **not** charged
  - Per-conflicting-item resolution card:
    - SKU, requested qty, available qty for chosen window
    - **Suggested nearest available windows** (1-click apply to re-check full cart)
    - **Equivalent/substitute SKUs** available for current dates (shows rate delta)
    - Action controls: Reduce qty to available max, Swap to substitute, Remove item
  - Non-conflicting items collapsed summary ("X other items available for these dates")
  - Escalation option block: "Need this exact gear/dates? Request a Custom Quote — our ops team may source cross-branch stock"
- **Actions & transitions:**
  - **Apply New Dates / Updates & Re-Check** → re-runs `S01`
  - **Remove Item** → updates cart; if last item → `S00-E`; else re-checks `S01`
  - **Request Custom Quote With These Dates** → `D01` / `S03-Q` (attaches conflict flag so rep sees shortfall)
  - **Back to Cart** → `S00`
- **Validation / rules:** Swapping a substitute re-runs `D01` (substitute rate may push order over `[THRESHOLD_AMOUNT]`, or be `Call for availability`).
- **Back / edit behavior:** Preserves `S03`/`S04` data if user arrived from `S06-U`.
- **States:** Partial Conflict (some SKUs clear), Full Conflict (all SKUs unavailable), Zero Substitutes Found, Returned from `S06-U`.

---

### `S02` — Track Decision Gate *(Conditional Screen)*
- **Track:** Branching gate (`D01`)
- **Entry triggers:**
  1. Mixed cart (both `Standard` + `Call for availability` items), **OR**
  2. Cart crossed `[THRESHOLD_AMOUNT]` or `[MAX_INSTANT_DAYS]` after an edit from `S00`–`S06`, where user can still trim/shorten to stay Instant-eligible
- **Purpose:** Give transparent control over why Quote is required and offer Split vs. Bundle for mixed carts
- **Wireframe blocks & elements:**
  - Reason banner: explicitly lists each trigger (e.g., "Contains 2 'Call for availability' items", "Subtotal exceeds `[THRESHOLD_AMOUNT]`", "Duration exceeds `[MAX_INSTANT_DAYS]` days")
  - Breakdown groups: **Instant-Eligible Items** (subtotal + dates OK) vs. **Quote-Required Items** (flagged reason per item)
  - Choice options (radio cards):
    - *Option 1 (mixed cart only):* **Split Order** — Book standard items now (`Draft A` → Instant Track) and submit flagged items as a linked Quote (`Draft B` → Quote Track)
    - *Option 2:* **Bundle Everything as One Custom Quote** — Single PO/quote covering all items and combined logistics
    - *Option 3 (threshold/duration trigger):* **Edit Order to Stay Instant-Eligible** — Jump back to remove items, reduce qty, or shorten dates
- **Actions & transitions:**
  - **Continue with Selected Option** →
    - Split → saves `Draft A` & `Draft B`, routes `Draft A` to `S03-I` (note: if `Draft A` alone still exceeds threshold, split option warns and disables or requires trimming)
    - Bundle → `S03-Q`
    - Edit → `S00` (if item/value trigger) or `S01` (if duration trigger)
  - **Back to Dates** → `S01`
- **Validation / rules:** Pure quote-only orders (no split benefit and not mid-flow threshold switch) bypass `S02` straight to `S03-Q` to reduce friction.
- **Back / edit behavior:** Re-evaluated anytime items/dates change; changing choice resets draft split cleanly before submission.
- **States:** Mixed Cart (Split vs. Bundle), Over Threshold (Bundle vs. Trim), Multi-Week Duration (Bundle vs. Shorten), Combined Triggers.

---

### `S03` — Account, Company & Project Details
- **Track:** Shared (`S03-I` Instant variant / `S03-Q` Quote variant)
- **Entry triggers:** `D01`, `S02`, or Edit link from `S04`–`S08`
- **Purpose:** Identify the B2B buyer, attach production/PO metadata, and capture tax/insurance documents
- **Wireframe blocks & elements:**
  - Mode banner (persistent checkout indicator): `Instant Book` vs `Custom Quote` (plus `Draft A of 2 — Instant Items` if split)
  - Identity strip: Sign In / Create Account prompt (if guest; auto-fills company & saved certs if signed in)
  - Company & primary contact fields: Legal Company Name, Contact Full Name, Business Email, Phone
  - Project / production fields: Job or Production Name, Client PO / Reference # (optional), On-Site Contact toggle (same as primary vs. separate Name + Mobile)
  - Compliance / B2B docs (collapsible/optional):
    - **Tax-Exempt Status:** Checkbox + certificate file upload (note: `S03-I` explains tax is charged/adjusted once verified unless already approved on account; `S03-Q` applies after review)
    - **Certificate of Insurance (COI):** Status indicator (Required above gear-value threshold / Optional otherwise), upload now or "Provide before pickup/delivery" checkbox
  - Compact Order Summary sidebar: dates, item count, subtotal estimate (`Deposit Hold TBD` on Instant / `Quote TBD` on Quote)
- **Actions & transitions:**
  - Primary: **Continue to Fulfillment** → `S04-I` or `S04-Q`
  - Secondary: **Back to Dates** → `S01` (or `S02` if arrived via `S02`)
- **Validation / rules:** Required company name, contact name, valid email, reachable phone; upload file type/size check (PDF/JPG/PNG); PO# optional format check.
- **Back / edit behavior:** Retains all uploaded file references and form values on Back/Forward.
- **States:** Guest New, Signed-In Pre-filled, Split-Order (`Draft A` notice), File Upload Validating / Rejected, COI-Required Warning.

---

### `S04` — Fulfillment: Pickup, Delivery & Site Logistics
- **Track:** Shared (`S04-I` Instant variant / `S04-Q` Quote variant)
- **Entry triggers:** `S03` or Edit link from `S05`–`S08`
- **Purpose:** Confirm how gear leaves and returns to Northstar and capture venue/dock logistics
- **Wireframe blocks & elements:**
  - Mode banner + persistent Order Summary (dates, item count, subtotal)
  - Fulfillment method selector:
    - **Warehouse Will-Call Pickup:** Branch location selector (showing address + hours), Pickup time window, Return time window, Authorized pickup person name/ID note
    - **Local Courier / Freight Delivery:** Site/venue street address, Access type (loading dock / street / elevator / stairs / residential), Freight elevator / COI-for-building notes, Delivery window, Strike/pickup window, Dock contact (defaults to On-Site Contact from `S03`)
  - `S04-I` fee readout: Live estimated delivery & pickup fee (or `$0 — Will-Call`), updated instantly on address/method change
  - `S04-Q` fee readout: "Custom freight estimate provided in your quote" (plus optional "Need inside placement / tech assist?" checkbox)
  - Return logistics note: late-return rate policy summary
- **Actions & transitions:**
  - Primary (`S04-I`): **Continue to Payment & Deposit Hold** → `S05` *(starts `[HOLD_LOCK_MINS]` soft inventory lock)*
  - Primary (`S04-Q`): **Continue to Quote Scope & Review** → `S08`
  - Secondary: **Back to Company Details** → `S03`
  - Secondary: **Change Rental Dates** → `S01`
- **Validation / rules:** Pickup/delivery windows must fall within branch operating hours and match `S01` rental dates; out-of-zone delivery address on `S04-I` flags "Freight quote required — switch to Custom Quote (`S03-Q`/`S08`)" or Will-Call.
- **Back / edit behavior:** Switching Pickup ↔ Delivery preserves previously typed address fields in session so toggling back doesn't erase them.
- **States:** Will-Call Selected, Delivery Selected, Out-of-Zone / Freight Escalation Warning, Loading Fee Quote, Split-Order Notice.

---

### `S05` — Payment & Deposit Hold *(Instant Track Only)*
- **Track:** Instant Book (also re-entry target from `S09-A` approved Quote conversion)
- **Entry triggers:** `S04-I`, `S09-A` (locked quote conversion), or retry/edit from `S06` / `S06-D`
- **Purpose:** Collect credit card details for rental payment and clearly explain the refundable security deposit hold
- **Wireframe blocks & elements:**
  - **Soft-Lock Countdown Banner:** "Gear reserved for `[HOLD_LOCK_MINS]` mins while you complete checkout" (variant for `S09-A`: "Locked Quote #Q-XXXX valid until `[EXPIRY]`")
  - **Charges vs. Hold Breakdown (distinct blocks):**
    - *Due Today (Charge):* Rental subtotal + Damage Waiver (opt-in/out selector) + Delivery/Pickup fee + Estimated Tax = **Total Rental Charge**
    - *Refundable Security Deposit Hold (Pre-Authorization — not a charge):* Calculated hold amount (`[DEPOSIT_RATE]` or tier), release timing ("Released within X business days after return check-in inspection")
    - *Combined Card Authorization Check:* Total credit-limit headroom required (`Charge + Hold`), helping buyers avoid corporate card limit declines
  - Payment method block: Saved corporate cards (if signed in) or Add New Credit Card (card number, expiry, CVV, cardholder name, billing address/ZIP — same as company checkbox)
  - Note: Debit/prepaid cards may hold funds longer or be restricted for deposits; link "Need PO / Net-30 Terms or ACH? Request a Quote (`S08`)" *(hidden when converting an already-approved quote)*
- **Actions & transitions:**
  - Primary: **Continue to Final Review** → `S06`
  - Secondary: **Back to Fulfillment** → `S04-I` *(or back to `S09-A` if converting quote)*
  - Utility: **Edit Cart / Dates** → `S00` / `S01` *(releases soft lock; disabled/warns if converting locked quote)*
- **Validation / rules:** Tokenized card validation (Luhn, expiry, CVV, ZIP); billing address required; if soft-lock timer hits 0, prompts "Re-check Availability" (`S01` / `S06-U`) before proceeding.
- **Back / edit behavior:** Never stores raw PAN in URL/state; retains entered billing address & damage waiver selection.
- **States:** Standard Instant Entry, Approved-Quote Conversion Entry (`S09-A`), Saved Card Selected, New Card Entry, Soft-Lock Warning (<3 min), Soft-Lock Expired, Returned from `S06-D` (pre-shows reason summary).

---

### `S06` — Final Review & Submit *(Instant Track Only)*
- **Track:** Instant Book
- **Entry triggers:** `S05`
- **Purpose:** Final decision gate displaying full commitments, terms, and itemized hold vs. charge before executing payment
- **Wireframe blocks & elements:**
  - Soft-lock timer (continued from `S05`) or Quote-lock badge (`S09-A`)
  - Compact read-only review sections, each with an inline **Edit** link:
    - Items & Quantities (`Edit → S00`, locked notice if `S09-A`)
    - Rental Window (`Edit → S01`, locked notice if `S09-A`)
    - Company, Contact, PO & Uploaded Docs (`Edit → S03`)
    - Pickup / Delivery & Site Notes (`Edit → S04`)
    - Payment Method, Charge & Deposit Hold Summary (`Edit → S05`)
  - Terms & Legal acknowledgment checkboxes:
    - Rental Agreement, Late Fees & Damage Liability
    - Explicit authorization for **refundable deposit hold** amount + rental charge
    - Cancellation / modification cutoff disclosure
  - Submit note: "Your card will be charged `[CHARGE]` and a temporary hold of `[HOLD]` will be placed."
- **Actions & transitions:**
  - Primary: **Authorize Hold & Book Now** → runs atomic check:
    1. Live inventory re-check (unless valid locked quote) → if failed, **`S06-U`** (no charge/hold)
    2. Payment auth + deposit hold + 3DS if challenged → if failed, **`S06-D`** (rolls back lock only if user abandons, or retains brief grace period for retry)
    3. Success → **`S07`**
  - Secondary: **Back to Payment** → `S05`
- **Validation / rules:** Submit disabled until required agreement boxes are checked; double-submit protected via idempotency key; prevents duplicate orders on refresh.
- **Back / edit behavior:** Inline **Edit** links jump directly to the target step and show a "Return to Review" shortcut where track/availability didn't change.
- **States:** Default Ready, Submitting / 3DS Challenge Active, Unavailable Race (`S06-U`), Deposit Hold Declined (`S06-D`), Network Error (safe retry with idempotency key — warns not to resubmit blindly).

---

### `S06-U` — Availability Conflict at Submit *(Non-Happy State)*
- **Track:** Instant Book (race condition recovery)
- **Entry triggers:** Live inventory re-check on `S06` fails (another booking grabbed stock or soft-lock expired)
- **Purpose:** Reassure buyer no money was charged and guide straight back to conflict resolution
- **Wireframe blocks & elements:**
  - Clear reassurance banner: **"No charge or deposit hold was placed on your card."**
  - List of affected SKU(s) and updated available count
  - Brief options summary explaining next steps
- **Actions & transitions:**
  - Primary: **Resolve Availability** → `S01-U` (preserves `S03`/`S04`/`S05` data)
  - Secondary: **Remove Unavailable Item(s) & Review** → `S00` (or `S00-E` if none left)
  - Secondary: **Convert Entire Order to Custom Quote** → `S08` (preserves `S03`/`S04`; notes shortfall)
- **Validation / rules:** Releases any remaining partial soft-lock; clears idempotency attempt before retry.
- **Back / edit behavior:** `S03`, `S04`, and `S05` selections remain intact unless cart changes void eligibility.
- **States:** Single-SKU Drop, Multi-SKU Drop, Soft-Lock Timeout Variant.

---

### `S06-D` — Deposit Hold Declined *(Non-Happy State)*
- **Track:** Instant Book
- **Entry triggers:** Payment processor or issuing bank declines rental charge and/or deposit hold, AVS/CVV mismatch, or 3DS authentication fails/cancels
- **Purpose:** Explain the failure in plain language, protect all entered checkout data, and offer immediate recovery paths
- **Wireframe blocks & elements:**
  - Decline headline + safe plain-language reason category (never raw gateway codes):
    - *Insufficient funds / credit limit:* explicitly notes that **`Charge + Deposit Hold` combined** must fit within card's available credit
    - *Bank security block / 3DS failed:* suggests approving with issuer or retrying
    - *Billing ZIP / CVV / Expiry mismatch:* highlights field to fix
    - *Card type unsupported for deposit holds:* requests credit card
  - Soft-lock grace status: "Your gear is still held for `[GRACE_MINS]` minutes while you try another card" (or expired notice → triggers availability re-check)
  - Preserved order summary (no re-entry required)
  - Card reference masked (`•••• 1234`)
- **Actions & transitions:**
  - Primary: **Try Another Card / Update Card Details** → `S05` (with decline context banner)
  - Secondary: **Retry Same Card** *(shown only for soft declines / 3DS retry / bank-approval case)* → re-runs `S06` auth
  - Secondary (standard Instant): **Convert Order to Custom Quote (ACH / Net Terms)** → `S08` (releases soft-lock, preserves `S03`/`S04`)
  - Secondary (if from `S09-A` locked quote): **Message Rep / Request Alternative Terms** → `S09-R` (quote stays intact until `[QUOTE_EXPIRY_HOURS]`)
  - Secondary: **Trim Order to Lower Total & Hold** → `S00`
  - Utility: **Save Draft & Exit** → persists cart + contact, exits cleanly
- **Validation / rules:** Rate-limits repeated declines (fraud/velocity guard); after `[MAX_RETRIES]` failed attempts, steers user toward Quote/Sales assist.
- **Back / edit behavior:** All `S00`–`S04` inputs preserved; switching to `S08` releases inventory lock cleanly.
- **States:** Insufficient Limit, Hard Decline, Soft Decline / Retryable, AVS/CVV Mismatch, 3DS Cancelled, Retry Limit Reached, Lock Expired During Retry.

---

### `S07` — Instant Booking Confirmed *(Terminal — Happy Path)*
- **Track:** Instant Book (also terminal for `S09-A` approved quotes paid via card or PO/Net terms)
- **Entry triggers:** Successful `S06` authorization, or `S09-A` PO/Net-terms acceptance
- **Purpose:** Deliver authoritative receipt, logistics details, post-booking compliance tasks, and split-order handoff
- **Wireframe blocks & elements:**
  - Confirmation header: Booking ID, status (`Confirmed — Deposit Hold Active` or `Confirmed — PO / Net Terms`), confirmation email sent to `[EMAIL]`
  - **Split-Order Handoff Banner** *(only when `Draft B` exists from `S02`)*: "Your standard gear is booked. Finish your Custom Quote for the remaining `[N]` items — your company & site info is already filled in."
  - Payment & hold receipt: itemized Rental Charge (captured/pending) vs. Refundable Deposit Hold (auth reference, release policy) — or PO# reference if Net terms
  - Gear manifest & dates: exact pickup/delivery window, branch or dock address, on-site contact
  - Actionable pending items (if any): "Upload COI before `[DATE]`" or "Tax-exempt certificate under review"
  - Cancellation / modification policy link + cutoff timestamp
- **Actions & transitions:**
  - Primary (if `Draft B` exists): **Complete Remaining Custom Quote** → `S08` (pre-filled with `S03`/`S04` copied from `Draft A`)
  - Primary (single order): **Download Order Confirmation / Receipt (PDF)**
  - Secondary: **Add Pickup/Delivery to Calendar**, **Upload COI / Docs**, **View Order / Request Change**, **Return to Catalog**
- **Validation / rules:** Refresh-safe (read-only URL tied to order ID); does not re-trigger payment on reload.
- **Back / edit behavior:** Browser back should not return to an active `S06` submit button (redirects to order detail/confirmation or shows "Already Booked").
- **States:** Card Confirmed, PO/Net-Terms Confirmed, Split-Order (`Draft B` pending), Pending COI/Tax Review.

---

### `S08` — Quote Scope, Terms & Review *(Quote Track Only)*
- **Track:** Custom Quote
- **Entry triggers:** `S04-Q`, converted from `S06-D`/`S06-U`, split-order `Draft B` handoff from `S07`, or Edit from `S09`
- **Purpose:** Capture multi-week production context and commercial preferences, then submit an RFQ with no payment obligation
- **Wireframe blocks & elements:**
  - Clear expectation banner: **"No card required. No deposit hold is placed and inventory is not locked until quote approval."**
  - Read-only review blocks with **Edit** links:
    - Items & Quantities (`Edit → S00`; **`Call for availability`** and **conflict-escalated** items badged distinctly)
    - Requested Schedule (`Edit → S01`; flags multi-week duration & flexible-dates choice)
    - Company, Contact, PO & Docs (`Edit → S03`)
    - Pickup / Delivery & Site Notes (`Edit → S04`)
  - Quote-specific inputs:
    - Schedule nuance: load-in / rehearsal / show / strike days (optional free text or date notes)
    - Commercial preferences: Target budget (optional), Preferred payment method (`Credit Card`, `ACH`, `Net-30 / PO — subject to approval`)
    - Substitution preference: checkbox ("Open to equivalent gear if exact SKU is unavailable")
    - Production / rigging / power / technical notes
  - Reason-for-quote summary badge (e.g., `Over threshold`, `Multi-week`, `Call for availability`, `Converted after card decline`)
  - Conditional link: **"Switch to Instant Book"** *(shown only if every Quote trigger can now be cleared, e.g., user removed flagged items and is within limits)*
- **Actions & transitions:**
  - Primary: **Submit Quote Request** → `S09`
  - Secondary: **Back to Fulfillment** → `S04-Q`
  - Conditional: **Switch to Instant Book** → runs `D01` → `S03-I` / `S05`
  - Utility: **Save Draft Quote** → saved under account/session
- **Validation / rules:** No credit card field on this screen; at least valid contact info + desired dates + ≥1 item required. Editing an already-submitted quote (`from S09`) displays a "Resubmitting updates Quote #Q-XXXX" notice.
- **Back / edit behavior:** Edits to `S00`/`S01`/`S03`/`S04` preserve all `S08` quote notes and commercial preferences.
- **States:** Standard RFQ, Split-Order `Draft B` (pre-filled from `Draft A`), Converted from `S06-D`/`S06-U` (shows note), Editing Pending Quote (from `S09`), Instant-Eligible Return Link Visible.

---

### `S09` — Quote Pending Review *(Happy Path Terminal + Waiting Non-Happy State)*
- **Track:** Custom Quote
- **Entry triggers:** Submitting `S08`; reopening submitted quote from email link or Account → Quotes
- **Purpose:** Communicate clear review status, SLA expectations, and non-binding state while giving customers self-service updates
- **Wireframe blocks & elements:**
  - Status header: Quote ID (`#Q-XXXX`), Status badge (`Pending Review` / `Updated — Pending Review`), Submitted timestamp, **Expected Response SLA** (within `[QUOTE_SLA_HOURS]` business hours)
  - Explicit reassurance strip: **"No charge or deposit hold placed. Requested inventory is not reserved until you approve a final quote."**
  - Assigned specialist / sales team contact block (name if assigned, email, phone for urgent changes)
  - Status timeline tracker: `Submitted` → `Under Ops Review` → `Quote Sent / Approved` → `Booked`
  - Read-only snapshot of requested gear, dates, site logistics, and submitted notes (with `Call for availability` items highlighted)
  - Pending document checklist (e.g., COI / Tax-exempt cert upload slot)
  - Message / activity log (add quick note without rebuilding the whole request)
- **Actions & transitions:**
  - Secondary: **Edit Quote Request** → `S08` (update mode)
  - Secondary: **Add Note / Message Rep** → inline append (stays on `S09`)
  - Secondary: **Upload COI / Tax Certificate** → updates status inline
  - Destructive: **Withdraw / Cancel Quote Request** (confirmation prompt → moves to `S09-X`)
  - Utility: **Duplicate to New Cart** → `S00`, **Browse Catalog**
- **Validation / rules:** If user edits after rep already started reviewing (`Under Ops Review`), warns that SLA/pricing review restarts and flags diff for rep.
- **Back / edit behavior:** Refresh-safe status view; browser back does not re-submit duplicate RFQ (idempotent).
- **States:** Just Submitted (Confirmation view), Under Ops Review, Rep Assigned, Updated/Resubmitted, Missing Docs Prompt.

---

### `S09-R` — Quote Revised / Info Requested *(Downstream Quote State)*
- **Track:** Custom Quote
- **Entry triggers:** Rep sends counter-offer (custom multi-week pricing, freight quote, substitute SKU, shifted dates) or asks a clarifying question; or customer comes from `S06-D` asking for alternate terms
- **Purpose:** Show exact changes versus the original request so buyer can approve, reply, or reject fast
- **Wireframe blocks & elements:**
  - Diff summary: Original request vs. Rep proposal (price breakdown, multi-week discount, freight, substituted SKUs, adjusted dates)
  - Rep message / question thread + reply box
  - Quote expiry countdown (if priced offer attached)
- **Actions & transitions:**
  - **Accept Proposed Quote** → `S09-A`
  - **Send Reply / Request Changes** → stays on `S09` (`Pending Review` with message logged)
  - **Decline Proposal** → `S09-X`
- **Validation / rules:** Accepting requires acknowledging any substituted SKU or shifted date explicitly.
- **Back / edit behavior:** Preserves full version history (`v1`, `v2`).
- **States:** Clarification Needed (no price yet), Counter-Offer / Substitute Proposed, Revised Terms Attached.

---

### `S09-A` — Quote Approved (Ready to Book) *(Downstream Quote State)*
- **Track:** Custom Quote → Conversion bridge
- **Entry triggers:** Ops approves pricing & reserves inventory; or customer accepts `S09-R`
- **Purpose:** Convert locked quote into a confirmed booking without forcing re-entry of checkout
- **Wireframe blocks & elements:**
  - Locked Quote badge: Quote ID, **Expiration Countdown** (`[QUOTE_EXPIRY_HOURS]`), note that gear is held until expiry
  - Final itemized breakdown: Rental subtotal, multi-week discount, freight/delivery, tax (exempt status reflected), deposit hold amount (if Card) OR PO/Net-30 terms summary (if credit-approved)
  - Terms & Rental Agreement acknowledgment (required before Net/PO confirm)
  - Warning note: "Need to change items or dates? Modifying voids this locked quote and reopens review."
- **Actions & transitions:**
  - Primary (Card / Deposit Hold required): **Accept & Pay Deposit Hold** → `S05` (locked quote pricing; skips `S01`; proceeds `S05` → `S06` → `S07`)
  - Primary (Pre-approved Net-30 / PO): **Accept & Confirm on PO** → requires PO# + Terms checkbox → **`S07`** (`Confirmed — PO`)
  - Secondary: **Request Revision** → `S09-R`
  - Destructive: **Decline Quote** → `S09-X`
- **Validation / rules:** If `[QUOTE_EXPIRY_HOURS]` elapses before completion, blocks conversion and transitions to `S09-X`.
- **Back / edit behavior:** Returning from `S05` preserves quote lock until expiry.
- **States:** Card Required, Approved Net/PO, Both Eligible (choose Card vs. PO), Expiring Soon.

---

### `S09-X` — Quote Expired / Declined / Unavailable *(Downstream Terminal Non-Happy State)*
- **Track:** Custom Quote
- **Entry triggers:** `[QUOTE_EXPIRY_HOURS]` passed without booking, customer withdrew/declined, or ops cannot fulfill requested window/items
- **Purpose:** Close out cleanly while preserving the gear list for reuse
- **Wireframe blocks & elements:**
  - Terminal status & reason (`Expired`, `Withdrawn`, `Declined`, or `Unable to Fulfill — reason note`)
  - Read-only snapshot of original gear list & dates
  - Rep message (if ops declined/unfulfilled)
- **Actions & transitions:**
  - **Request Re-Quote / Clone to Cart** → `S00` (loads items; user picks fresh dates in `S01`)
  - **Contact Sales**
  - **Return to Catalog**
- **Validation / rules:** Expired quotes cannot jump to `S05`/`S07`; must clone or ask rep to reissue.
- **Back / edit behavior:** Historical record remains read-only in Account → Quotes.
- **States:** Expired, Customer Withdrawn, Customer Declined, Ops Unable to Fulfill.

---

## 6. Key Policy Decisions to Confirm Before Build

1. **Exact threshold logic:** Dollar value only, or `subtotal + estimated delivery`, and does a multi-week duration limit (`[MAX_INSTANT_DAYS]`) apply even when the subtotal is low?
2. **Rental charge vs. deposit hold timing:** Single card transaction followed by separate pre-auth, or auth-both now and capture rental at dispatch?
3. **COI enforcement:** Hard blocker before `S07` confirmation above a certain replacement value, or allowed post-booking with dispatch hold?
4. **Cross-branch fulfillment & partial holds:** When `S01-U` finds partial qty at the local branch, can customers request a split-branch quote (via `S03-Q`) automatically?
5. **Quote-expiry hold rule:** Does `S09-A` genuinely soft-reserve stock for `[QUOTE_EXPIRY_HOURS]`, or is inventory re-checked upon clicking "Accept & Pay"?
