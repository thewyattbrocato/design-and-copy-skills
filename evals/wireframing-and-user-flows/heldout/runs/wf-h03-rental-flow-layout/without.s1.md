Below is the complete checkout user flow and screen-by-screen wireframe inventory for **Northstar Gear Rental**. Exact business thresholds, hold percentages, and SLA windows are marked as `[configurable]` placeholders because they were not specified in the brief.

---

## 1. Routing Rules & Core System Assumptions

| Rule / Concept | Behavior |
|---|---|
| **Instant-Book Eligibility** | Allowed **only when all 3 are true**: (1) Every item is standard/instant-bookable (none flagged *Call for availability*), (2) Rental duration is within `[configurable, e.g., ≤ 13 days]`, and (3) Order subtotal is within `[configurable, e.g., ≤ $10,000]`. |
| **Quote-Track Trigger** | Required when **any 1 is true**: (1) Order contains ≥ 1 *Call for availability* item, (2) Rental duration exceeds instant-book max (multi-week), or (3) Order subtotal exceeds instant-book cap. |
| **Mixed Cart Handling** | If cart contains standard items *plus* *Call for availability* items, customer chooses in `S01-M`: **(A)** Request one combined custom quote *(default)*, or **(B)** Split order (Instant Book standard items now; spin *Call for availability* items into a separate quote draft). |
| **Inventory Lock Timing** | **Instant Book**: Real-time availability check on `S01` and on every date/qty edit; temporary soft lock `[configurable, e.g., 15 min]` starts entering `S02` and re-verifies before authorization on `S05`. **Quote Track**: *No inventory is locked* on submission; rep confirms stock during review. |
| **Payment & Deposit Hold** | **Instant Book**: Rental fee and refundable security deposit hold `[configurable % or tiered amount]` are clearly itemized as separate lines. Card must support the combined authorization limit. Approved Net-terms accounts (if supported) bypass card hold. |
| **Date & Timezone Basis** | Pickup/delivery and return timestamps are pinned to the servicing warehouse timezone (explicitly labeled on every date summary). |
| **Account Requirement** | Guest B2B checkout is permitted (Company Name + Business Contact required). Returning signed-in accounts pre-fill saved addresses, payment methods, tax-exempt certs, and COI records. |

---

## 2. Text Flow Diagrams

### Diagram A: Master Checkout Flow & Track Routing

```text
[Catalog / PDP / Saved Draft / Quote Email Link]
                      |
                      v
         +--------------------------+
         | S01: Rental Cart & Dates |<-------------------------------+
         +--------------------------+                                |
            |         |          |                                   |
   [0 items]|         |          | [has items]                       |
            v         |          v                                   |
     +-------------+  |   +------------------------------------+     |
     | E01: Empty  |  |   | Real-Time Availability Check       |     |
     | Cart State  |  |   +------------------------------------+     |
     +-------------+  |          |                    |              |
      (browse/restore |   [conflict/shortfall]  [all available]      |
       saved draft)   |          |                    |              |
                      |          v                    v              |
                      |   +------------------+  +-----------------+  |
                      |   | E02: Dates       |  | Routing Gate:   |  |
                      |   | Unavailable      |  | Eligibility?    |  |
                      |   +------------------+  +-----------------+  |
                      |    (edit dates, swap,    |       |        |  |
                      |     reduce qty, remove   |       |        |  |
                      |     -> re-check; if 0    |       |        |  |
                      |     left -> E01)         |       |        |  |
                      |                          |       |        |  |
       [Convert approved quote link]   [Instant] |  [Mixed*]  [Quote]|
                      |                          |       |        |  |
                      |                          |       v        |  |
                      |                          | +-----------+  |  |
                      |                          | | S01-M:    |  |  |
                      |                          | | Split or  |  |  |
                      |                          | | Quote All |  |  |
                      |                          | +-----------+  |  |
                      |                          |   |       |    |  |
                      |             [split: std] |       | [quote |  |
                      |             (saves CFA   |       |  all]  |  |
                      |             as draft)    |       |        |  |
                      v                          v       +--------+  |
            +-------------------+       +-------------------+  |     |
            | TRACK A:          |       | S02: Fulfillment  |  |     |
            | INSTANT BOOK      |       | & Job Details     |  |     |
            | (Starts soft lock)|       +-------------------+  |     |
            +-------------------+                |             |     |
                                                 v             |     |
                                        +-------------------+  |     |
                                        | S03: Protection   |  |     |
                                        | (Waiver vs. COI)  |  |     |
                                        +-------------------+  |     |
                                                 |             |     |
                                                 v             |     |
   [Approved Quote]                     +-------------------+  |     |
   +--------------------+               | S04: Payment &    |  |     |
   | S10: Approved      |-------------->| Deposit Hold      |  |     |
   | Quote Review       |  (skip S02-03 | (or Net Terms)    |  |     |
   | (Accept/Convert)   |   if locked   +-------------------+  |     |
   +--------------------+   in quote,            |             |     |
            ^               else S02)            v             |     |
            |                           +-------------------+  |     |
            |                           | S05: Review &     |  |     |
            |                           | Authorize Booking |  |     |
            |                           +-------------------+  |     |
            |                                    |             |     |
            |                     [submit -> re-check stock    |     |
            |                      + authorize card & hold]    |     |
            |                         |          |         |   |     |
            |                   [hold OK]  [declined]  [taken] |     |
            |                         |          |         |   |     |
            |                         v          v         v   |     |
            |                   +-----------+ +-----+  +-----+ |     |
            |                   | S06:      | | E03 |  | E02 | |     |
            |                   | Booking   | |Hold |  |Unav.| |     |
            |                   | Confirmed | |Decl.|  +-----+ |     |
            |                   +-----------+ +-----+          |     |
            |                                                  |     |
            |                       TRACK B: CUSTOM QUOTE      v     |
            |                       (No lock, no card)  +----------+ |
            |                                           | S07:     | |
            |                                           | Project  | |
            |                                           | Scope &  | |
            |                                           | Logistics| |
            |                                           +----------+ |
            |                                                |       |
            |                                                v       |
            |                                           +----------+ |
            |                                           | S08:     | |
            |                                           | Review & | |
            |                                           | Submit   | |
            |                                           | Quote    | |
            |                                           +----------+ |
            |                                                |       |
            |                                                v       |
            |                                           +----------+ |
            |                [Approved, unrevised]      | S09:     | |
            +-------------------------------------------| Quote    | |
                                                        | Pending  | |
                                                        | Review   | |
                                                        +----------+ |
                                                          |  |  |    |
                                      [Revise / edit]-----+  |  +----+
                                      (reopens S01/S07)      |
                                                             v
                                                  [E06: Counter-Offer /
                                                   Declined / Expired]

* Mixed cart also offers "Remove Call-for-availability items and Instant Book"
  if customer does not want a separate quote draft.
```

---

### Diagram B: Back / Edit Loops & Track-Flip Interruption

```text
Any Forward Step (S02, S03, S04, S05)        Quote Steps (S07, S08)
  |                                            |
  |-- "Back" (sequential) ----------------> Previous step (all inputs preserved)
  |-- "Edit Cart / Dates" (from summary) -> S01 (retains S02-S04 inputs in session)
  |-- "Edit" jump link on S05 ------------> Target step (S02 / S03 / S04);
  |                                         offers "Return to Review (S05)" once saved
  |
  v
If an edit in S01 changes Cart Items, Quantities, or Dates:
  |
  +--> Re-run Availability Check (failure -> E02 Dates Unavailable)
  +--> Re-run Pricing & Deposit Hold Calculation
  +--> Re-run Routing Eligibility Gate:
         |
         +-- Same Track ----------------------> Resume checkout (re-verify S05)
         +-- Instant --> Quote (exceeded cap,
         |   extended to multi-week, or added
         |   "Call for availability" item) ---> E04 Track-Flip Notice
         |                                      (Release soft lock; explain why;
         |                                       carry company/dates/delivery into S07;
         |                                       discard card input; options:
         |                                       "Continue to Quote" or "Undo Edit")
         +-- Quote --> Instant (reduced days,
             removed CFA items, or dropped
             under subtotal cap) -------------> E04 Track-Flip Notice
                                                (Offer "Switch to Instant Book (S02)"
                                                 OR "Stay on Quote Track (S07)" for
                                                 negotiated/custom needs)
```

---

### Diagram C: Key Non-Happy State Recovery Loops

```text
1. E01: EMPTY CART
   Entry: Direct cart click w/ 0 items | Removed last item | Session cleared
   Paths: -> Browse Catalog | Search SKU | Load Saved Project/Draft |
             Re-order Past Rental (logged-in) | View Active Quotes (S09)

2. E02: DATES UNAVAILABLE
   Entry: S01 date change | S01 -> checkout check | Final re-check at S05
   Variants: (a) Full-window conflict  (b) Partial-day overlap
             (c) Qty shortfall (e.g., 2 of 4 units free)
   Recovery Options per Flagged Item:
     -> Shift dates (shows next available window)
     -> Reduce qty to available count
     -> Swap for compatible equivalent (keeps dates)
     -> Remove flagged item (if 0 items left -> E01)
     -> Move flagged item to Quote / Waitlist (routes remaining via S01-M)
   Exit: All remaining items available -> Return to origin step (S01 or S05)

3. E03: DEPOSIT HOLD DECLINED
   Entry: Authorization failure on S05 submit
   Preserves: Cart, soft lock (extended `[e.g., +10 min]` once if available),
              S02-S04 non-card inputs, PO/COI
   Variants: (a) Insufficient limit (rental + hold combined)
             (b) Bank fraud/3DS challenge failed  (c) Card expired/bad CVV
             (d) Hard decline / issuer block
   Recovery Options:
     -> Retry 3DS / re-enter CVV (transient/auth failure)
     -> Use a different card (-> S04 card fields only)
     -> Split payment (rental on Card A, hold on Card B — if gateway supports)
     -> Remove/reduce high-deposit items (-> S01)
     -> Convert cart to Hold-Free Quote Request (-> S07) to pay via ACH/Wire/PO
     -> Save Draft & Exit (preserves cart; warns soft lock will expire)

4. S09 / E06: QUOTE PENDING REVIEW & ASYNC OUTCOMES
   Entry: Submit S08 | Return via account/email link
   Active State: S09 (Under Review -> Awaiting Ops Stock Check -> Pricing)
     -> Add note / upload file / message rep (stays S09)
     -> Modify items or dates (warns "Resets review SLA"; -> S01/S07 -> S08)
     -> Cancel quote request (confirm -> Archived; option to clone to S01)
   Outcomes:
     -> Approved as requested --------------> S10 (Convert to Booking)
     -> E06a: Counter-Offer / Revised Quote   (shows diff: dates, substituted gear,
                                               rate, terms) -> Accept (S10) |
                                               Request Revision | Decline
     -> E06b: Quote Declined / Unfulfillable  (reason + suggested alternatives)
                                               -> Clone w/ Changes (S01) | Contact Rep
     -> E06c: Quote Expired                   -> Request Re-Quote (clones to S01/S08
                                               with live availability re-check)

5. E05: INVENTORY LOCK EXPIRED (Instant Book)
   Entry: Soft-lock timer reaches 00:00 during S02-S05
   Actions:
     -> Re-check & Extend Lock (if still free -> resume exact screen, keep data)
     -> Conflict found during re-check -----> E02 Dates Unavailable
```

---

## 3. Screen-by-Screen Wireframe Inventory

### Shared Persistent Checkout Elements
- **Header Region**: Brand identity, *Back to Cart / Continue Browsing* escape link (warns if leaving active soft lock), account status / Sign In toggle, support phone & chat link.
- **Step Progress Indicator**:
  - Track A (Instant Book): `1. Fulfillment` → `2. Protection` → `3. Payment & Hold` → `4. Review` (with clickable completed steps).
  - Track B (Custom Quote): `1. Project Scope` → `2. Review & Submit` (distinct label: *Quote Request — No Charge*).
- **Soft-Lock Countdown** *(Track A, `S02`–`S05` only)*: Remaining time reservation is held, with inline explanation that expiring does not delete form inputs.
- **Persistent Order Summary Region** *(Track A & Track B)*: Item count, rental dates + warehouse timezone, fulfillment method, live cost breakdown (Track A: Rental Subtotal + Damage Waiver/Tax + Delivery + **separate Refundable Deposit Hold line**; Track B: Estimated Standard Subtotal + TBD count for quoted items), inline *Edit Cart / Dates* link (`→ S01`).

---

### Part A — Shared Entry, Routing & Cart States

#### `S01` — Rental Cart & Dates Review
- **Entry Conditions**: Clicking Cart, "Proceed to Checkout" from PDP/drawer, editing cart from any checkout step, or cloning a past/expired quote.
- **Purpose**: Single source of truth for gear, quantities, rental window, real-time availability, and automatic routing into Instant Book vs. Custom Quote.
- **Wireframe Zones**:
  1. Rental Window Bar (Pickup/Start date & time, Return/End date & time, Servicing Warehouse selector, Timezone label, Duration counter in days/weeks, quick inline "Apply to all items" indicator).
  2. Routing Status Banner (dynamically announces track: *Eligible for Instant Book*, *Requires Custom Quote* with exact reason chip[s], or *Mixed Order — Action Required*).
  3. Equipment Line-Item Table / List (per item: SKU/name, daily/weekly rate, Instant vs. *Call for availability* badge, live availability status, quantity stepper, remove control, inline optional-accessory prompt or substitute link when flagged).
  4. Threshold Meter / Breakdown (shows subtotal vs. instant-book cap, duration vs. instant-book max, and refundable deposit hold estimate for Instant Book).
  5. Track-Specific Summary & Primary CTA Block.
- **Key Fields & Controls**: Start/End date+time pickers; warehouse location selector; qty stepper (`1–N`); remove item; optional promo/contract code input; Save Cart as Draft; Sign In prompt for returning B2B pricing/history.
- **Validations & Guardrails**: Return must be after Start (minimum rental duration check); warehouse operating hours/closed days enforced; changing dates immediately triggers re-check across all line items.
- **Actions & Transitions**:
  - Primary (Instant eligible): *Continue to Instant Checkout* → `S02` (starts soft lock).
  - Primary (Quote required): *Request Custom Quote* → `S07`.
  - Primary (Mixed cart): *Choose How to Proceed* → `S01-M`.
  - Secondary: *Save as Draft*, *Clear Cart* (confirmation prompt → `E01`), *Continue Browsing*.
- **Back / Edit Paths**: If returning mid-checkout (`S02`–`S05` / `S07`–`S08`), displays a *Return to [Current Step]* action alongside the forward CTA unless edits invalidate the track (`→ E04`).
- **States**: Loading/checking availability; All clear (Instant); Quote-only; Mixed; Conflict flagged (`→ E02`); Empty (`→ E01`); Track flipped after edit (`→ E04`).

---

#### `S01-M` — Mixed-Cart Resolution Gate (Modal / Interstitial)
- **Entry Conditions**: Proceeding from `S01` with ≥ 1 Instant-eligible item *and* ≥ 1 *Call for availability* item (or moving an unavailable item to waitlist/quote in `E02`).
- **Purpose**: Prevent accidental split expectations or blocked checkouts by letting the customer pick one clear fulfillment track.
- **Wireframe Zones**:
  1. Summary Header (explaining X standard items vs. Y *Call for availability* items).
  2. Side-by-Side Item Lists (Group 1: Instant-Eligible; Group 2: Requires Quote).
  3. Three Decision Options (radio cards):
     - **Option 1 (Default)**: Request one combined custom quote for all items (no card today, single delivery/invoice).
     - **Option 2**: Split order — Instant Book Group 1 now; save Group 2 as a linked Quote Draft (notes potential separate freight/pickup fees).
     - **Option 3**: Remove Group 2 items and Instant Book Group 1 only.
- **Actions & Transitions**:
  - *Confirm Selection* → `S07` (Option 1), `S02` + background draft link (Option 2), or `S02` (Option 3).
  - *Back to Cart* → `S01` (no changes made).

---

#### `E01` — Empty Cart State (Cart View Variant)
- **Entry Conditions**: Cart has 0 items (first visit, cleared cart, all items removed during `E02` recovery, or expired un-saved guest session).
- **Purpose**: Explain why checkout cannot proceed (distinct message if items expired/were removed vs. fresh visit) and route users back to productive action.
- **Wireframe Zones**:
  1. Context Message (neutral empty message, or session-expired / last-item-removed explanation).
  2. Quick Recovery Actions (Browse Catalog, Search by SKU/Model, Load Saved Draft).
  3. Returning-Customer Strip (if signed in: Past Rentals to Re-order, Open Quote Requests link `→ S09`).
  4. Optional "Need help building a gear list?" contact sales / link to custom quote inquiry.
- **Key Edge Handling**: If user landed here via a bookmarked checkout URL (`/checkout/payment`), redirect cleanly to `E01` with a brief explanation instead of a broken form.

---

#### `E02` — Dates Unavailable Recovery (Inline Banner + Per-Item Resolution Panel / Interstitial)
- **Entry Conditions**: Any line item fails real-time availability on `S01` date/qty change, entering `S02`, or final re-check on `S05` submit.
- **Purpose**: Resolve conflicts item-by-item without losing the rest of the cart or checkout progress.
- **Wireframe Zones**:
  1. Conflict Summary Header (X of Y items unavailable for `[Date Range]`, clearly stating whether triggered at cart check or final booking check — apologizing if grabbed mid-checkout).
  2. Global Date Suggestion Strip (earliest window where *all* current items are simultaneously available, with 1-click *Shift Entire Order* action).
  3. Per-Item Resolution Rows (shows Requested Qty vs. Available Qty, conflicting sub-dates if partial overlap, and 4 recovery controls per item):
     - *Reduce Qty* (when partial stock exists).
     - *Swap Equivalent* (opens compact list of compatible alternate SKUs showing price delta + live availability).
     - *Move to Quote / Waitlist* (keeps item out of Instant check; flags `S01-M` handling if others remain Instant).
     - *Remove Item*.
  4. Summary Footer (remaining valid count + updated total; if 0 items remain, transitions to `E01`).
- **Back / Edit Paths**: Preserves all previously entered `S02`–`S04` fields in memory. *Re-check & Continue* resumes `S01`, `S02`, or `S05` (triggering `E04` if edits changed eligibility).

---

#### `E04` — Track-Flip Interruption Notice (Confirmation Interstitial)
- **Entry Conditions**: Returning to `S01` from a checkout step and making an edit that crosses the eligibility boundary (Instant → Quote or Quote → Instant).
- **Purpose**: Transparently explain why the workflow, pricing/lock model, and payment expectations just changed before continuing.
- **Wireframe Zones**:
  1. Trigger Reason Summary (e.g., *"Rental extended to 18 days — exceeds 13-day instant-book limit"* or *"Added 'Call for availability' item: Sony Venice 2"*).
  2. What Changes / What Stays Table:
     - **Instant → Quote**: Soft lock released; card inputs cleared (not needed); company name, contact, dates, and delivery details carried over to `S07`.
     - **Quote → Instant**: Now eligible for instant lock and booking; card deposit hold will be required on `S04`; option to stay on Quote Track if customer needs custom pricing/PO review.
  3. Actions: *Continue to New Track* (`→ S07` or `S02`), *Stay on Quote Track* (Quote→Instant variant only `→ S07`), *Undo Last Edit* (reverts cart/date change and restores prior track/step).

---

### Part B — Track A: Instant Book Checkout (Credit Card Deposit Hold)

#### `S02` — Fulfillment & Job Details
- **Entry Conditions**: Clicking Instant Checkout from `S01` / `S01-M`, or converting an approved quote from `S10` needing fulfillment confirmation. (Starts soft lock timer `[e.g., 15 min]`.)
- **Purpose**: Capture how equipment gets to/from the job, business identity, and B2B procurement details.
- **Wireframe Zones**:
  1. Fulfillment Method Toggle: **Warehouse Will-Call Pickup** vs. **Venue / Site Delivery & Pickup**.
  2. Conditional Logistics Section:
     - *If Pickup*: Servicing warehouse address & hours, selected pickup/return time slots, Authorized Pickup Person name/phone/email, Photo ID requirement note.
     - *If Delivery*: Saved venue selector (signed-in) or Street Address, Venue/Site name, On-Site Contact name & mobile, Load-in / Load-out time windows, Site Access flags (loading dock, freight elevator, stairs-only, parking clearance, union venue / crew note), live delivery/freight quote line.
  3. Company & Billing Contact Section: Company legal name, Primary Contact name, Email (order/receipt delivery), Mobile phone (day-of issues), Optional Account Login / "Save info for faster booking" prompt.
  4. B2B Procurement Details (collapsible/optional section): PO / Job Number, Production/Project Name (prints on packing list & invoice), Tax-Exempt Status toggle (certificate upload field or "On File" badge for verified accounts).
  5. Sticky Footer Actions + Persistent Order Summary Rail.
- **Validations**: Pickup/delivery windows within warehouse/carrier cutoff hours; required site-contact mobile if Delivery selected; delivery address serviceability check (out-of-area address prompts quote handoff or warehouse pickup).
- **Actions & Transitions**:
  - Primary: *Continue to Protection* → `S03`.
  - Secondary: *Back to Cart* → `S01` (retains inputs); *Edit Dates* in summary → `S01`.
- **States**: Delivery fee calculating; Out-of-zone delivery warning (offers pickup or `→ S07` custom freight quote); Tax-exempt pending verification note (states tax temporarily shown/held until verified, if applicable).

---

#### `S03` — Protection & Insurance (Damage Waiver vs. COI)
- **Entry Conditions**: Valid completion of `S02` (or direct jump from `S05` Edit link).
- **Purpose**: Satisfy AV rental liability requirements clearly so equipment release is never surprised at the dock.
- **Wireframe Zones**:
  1. Requirement Explainer (why coverage is required for equipment leaving Northstar).
  2. Primary Choice (radio options):
     - **Option A — Northstar Damage Waiver** (`[e.g., X% of rental subtotal]`): Coverage summary, key exclusions (loss/theft/negligence/water), deductible info; instant approval, no document required.
     - **Option B — Provide Certificate of Insurance (COI)**:
       - Signed-in with valid COI on file → displays carrier, expiration date, coverage limit vs. gear replacement value, *Verified* badge.
       - Upload now → PDF upload input, insurer name/policy #, expiration date (must cover entire rental window), sample/certificate-holder requirements block (Northstar legal entity & address + copy button).
       - Provide later (before pickup/dispatch) → explicit acknowledgment that gear *will not be released* without approved COI by `[cutoff, e.g., 24h prior]`; optional higher deposit hold disclosure if policy dictates.
  3. Optional Prep / Operational Add-Ons (compact, skippable): e.g., *Pre-ship testing / gear prep checklist note* or *Extra battery/cable check* (free text, no upsell bloat).
- **Validations**: COI expiration date must be ≥ Return Date; file type/size validation (PDF/JPG/PNG); Waiver vs. COI choice required before continuing.
- **Actions & Transitions**:
  - Primary: *Continue to Payment* → `S04` (or *Return to Review* → `S05` if entered via edit link).
  - Secondary: *Back to Fulfillment* → `S02`.
- **States**: COI on file (valid); COI on file (expired / limit too low → prompts upload or Waiver); COI pending ops review (non-blocking w/ dock-release warning).

---

#### `S04` — Payment & Deposit Hold
- **Entry Conditions**: Completion of `S03`, or from `S10` (approved quote conversion), or from `E03` (change card recovery), or `S05` edit link.
- **Purpose**: Collect payment method while unambiguously distinguishing the **rental charge** from the **refundable security deposit hold**.
- **Wireframe Zones**:
  1. Charge vs. Hold Explainer Box (plain breakdown):
     - **Charge Today / At Dispatch**: Rental fee + Delivery + Waiver + Tax = `$X`.
     - **Refundable Deposit Hold (Authorization Only)**: `$Y` — not a charge; reduces available credit limit; released `[configurable, e.g., 2–5 business days]` after gear check-in.
     - **Total Card Limit Needed**: `$X + $Y` (explicitly prevents surprise limit declines).
  2. Payment Method Selector:
     - Credit / Debit Card (saved cards for logged-in accounts with expiry check + *Use a new card*).
     - *(Conditional B2B branch)* Approved Net Terms / House Account (shown only if account has active credit line & available credit ≥ `$X`; waives or reduces deposit hold per terms).
     - *(Fallback helper note)* "Card limit too low for deposit hold? Switch to a Quote Request for ACH/Wire invoicing" link (`→ S07` via confirmation).
  3. Card Entry Fields: Cardholder name, card number, expiry, CVV, Billing address (default checkbox: *Same as Company/Venue address*), Billing/AP email (for invoice/receipt copy).
  4. Optional Deposit Release Contact / Note.
- **Validations**: Client-side card format/Luhn/expiry check; billing postal code required; credit card vs. prepaid card warning (many rental systems disallow prepaid cards for deposit holds).
- **Actions & Transitions**:
  - Primary: *Review Order* → `S05` (no charge or hold executed yet — clearly labeled!).
  - Secondary: *Back to Protection* → `S03`; *Request Quote / Pay by ACH* → confirmation → `S07`.
- **States**: Returning user with expired default card; Net-terms limit exceeded (prompts card fallback); Prepaid card rejected warning; Soft-lock expiring warning (`< 2 min` remaining).

---

#### `S05` — Review & Authorize Instant Booking
- **Entry Conditions**: Valid completion of `S04` (or returning from an inline *Edit* jump).
- **Purpose**: Final zero-surprise verification of gear, dates, logistics, COI status, rental charge, and deposit hold before committing the authorization.
- **Wireframe Zones**:
  1. Compact Review Sections — **each with a direct *Edit* link** preserving all other steps:
     - Equipment & Rental Dates (`Edit → S01`).
     - Fulfillment, Site Contact, PO & Tax-Exempt Status (`Edit → S02`).
     - Damage Waiver / COI Status (`Edit → S03` — repeats *required before pickup* callout if COI pending).
     - Payment Method & Billing Email (`Edit → S04`).
  2. Full Financial Breakdown: Rental items, multi-day discount (if any), Delivery/Pickup, Damage Waiver, Est. Tax (or *Tax-Exempt Pending*), **Order Total**, and separated **Refundable Deposit Hold** line + **Combined Authorization Needed** note.
  3. Mandatory Policy Agreements (single compact group): Cancellation/no-show window, late-return daily rate rule, gear care/damage responsibility & deposit-hold release terms, Terms of Rental checkbox.
  4. Final Action Bar: Explicitly states exact dollar amounts being charged/held (e.g., *Authorize $X Charge & $Y Hold*).
- **Submission Sequence (System Behavior)**:
  1. Re-run real-time availability check (`fail → E02`).
  2. Authorize rental charge + deposit hold (`3DS challenge` if required; `fail → E03`).
  3. Convert soft lock to confirmed booking (`success → S06`).
- **Back / Edit Paths**: Direct *Edit* jumps to `S01`–`S04`; *Back to Payment* → `S04`. Note: double-submit disabled with idempotency lock during authorization request.
- **States**: Submitting/authorizing (progress state warning not to close/refresh); 3DS verification modal; Lock expired (`→ E05`); Hold declined (`→ E03`); Late inventory conflict (`→ E02`).

---

#### `E03` — Deposit Hold Declined (Recovery View)
- **Entry Conditions**: Payment gateway declines rental charge, deposit hold, or combined auth on `S05`.
- **Purpose**: Diagnose the likely cause clearly and recover the booking without forcing the user to re-enter logistics, dates, or PO details.
- **Wireframe Zones**:
  1. Clear Error Summary: States **Booking NOT confirmed**, no funds captured, soft lock preserved for `[remaining / +10 min grace period]`.
  2. Decline Reason & Specific Guidance (tailored by gateway code):
     - *Insufficient credit limit / funds*: Highlights combined `$X Rental + $Y Hold` total and suggests using a higher-limit corporate card or bank call.
     - *Authentication / 3DS failed*: Prompt to retry verification.
     - *Incorrect card details / expired*: Direct inline correction link.
     - *Issuer/fraud block*: Suggest contacting issuer to whitelist Northstar charge, or trying another card.
     - *Generic / hard decline*: Advises contacting bank or switching method.
  3. Recovery Action List (in order of speed):
     - *Retry Verification / Re-enter CVV* (transient/3DS).
     - *Try a Different Card* (opens `S04` card section only; preserves everything else).
     - *Remove/Swap High-Deposit Items* (`→ S01`).
     - *Convert to Custom Quote for ACH/Wire/PO* (`→ S07` — carries full cart + logistics).
     - *Save Order Draft & Exit* (emails cart resume link; warns inventory won't stay locked after timer).
- **Back / Edit Paths**: Preserves `S02`, `S03`, billing address, PO, and COI upload across all retries.

---

#### `E05` — Inventory Lock Expired (Interruption Modal)
- **Entry Conditions**: Soft-lock countdown reaches `00:00` while on `S02`–`S05` (or returning to an idle tab).
- **Purpose**: Keep checkout honest about live stock while preserving the user's form inputs.
- **Wireframe Zones**:
  1. Status Notice (*Your 15-minute reservation hold ended; your entered details are saved*).
  2. Actions: *Re-Check Availability & Continue* (all free → restarts lock timer & closes modal on current step; conflict → `→ E02` preserving inputs) or *Return to Cart* (`→ S01`).

---

#### `S06` — Instant Booking Confirmed
- **Entry Conditions**: Successful stock commit + payment/hold authorization on `S05`.
- **Purpose**: Confirm the rental cleanly, hand off day-of logistics, and surface any remaining pre-dispatch requirements (e.g., pending COI or tax-exempt cert).
- **Wireframe Zones**:
  1. Confirmation Header: Booking Confirmation #, Status (*Confirmed*), timestamp, email-sent confirmation notice (primary + billing email).
  2. Pre-Dispatch Action Checklist *(conditional — shown if items pending)*: e.g., Upload missing COI by `[deadline]`, Pending Tax-Exempt certificate review, Authorized Pickup ID reminder.
  3. Logistics Card: Pickup warehouse address/hours/slot *or* Delivery window/venue/site contact; Rental dates + return deadline + warehouse timezone; PO / Project Name.
  4. Financial & Deposit Hold Recap: Rental charge status, **Deposit Hold ID & Amount**, expected hold release window after gear return check-in.
  5. Itemized Gear & Packing Summary (printable/PDF-downloadable invoice & gear list links).
  6. Next Steps & Self-Service Actions: *Download Receipt / Packing List*, *Add to Calendar*, *Manage / Request Modification* (dates/qty), *Cancel Booking* (shows cutoff window), *Create Account* (guest only — pre-filled from order).

---

### Part C — Track B: Custom Multi-Week Quote Checkout

#### `S07` — Project Scope & Logistics (Quote Request Step 1)
- **Entry Conditions**: Quote-eligible cart from `S01`, combined/draft path from `S01-M`, Track-Flip `E04`, or fallback from `S04`/`E03` (ACH/Wire/high-limit fallback).
- **Purpose**: Give sales/ops enough schedule, gear, and site context to return an accurate multi-week quote on the first pass — *without* asking for a credit card.
- **Wireframe Zones**:
  1. "No Payment / No Lock" Reassurance Strip: States *No card required today · Gear availability confirmed by our team within `[configurable SLA, e.g., 4 business hours / 1 business day]`*.
  2. Trigger Explanation Banner (e.g., *Multi-week duration: 24 days*, *Includes "Call for availability" items*, *Over $10,000 instant-book cap*, or *Requested ACH/PO payment*).
  3. Multi-Week Schedule & Flexibility Fields: Target Start/End dates (pre-filled from `S01`), *Are dates flexible?* toggle (+ optional shift range/backup dates), Optional prep/shoot/wrap milestone note (helpful for long rentals/multi-week billing).
  4. Fulfillment Preference: Pickup vs. Delivery (if Delivery: city/ZIP or venue address, site access flags like dock/freight elevator/stairs, multi-location drop note).
  5. Company & Contact Details: Company name, Contact name, Work email, Phone, Preferred contact method (email/phone), Optional PO / Production name, Optional Billing/Tax-Exempt/COI-ready checkboxes (signals faster conversion).
  6. Project Notes & Attachments: Free-text field (*substitutions OK?*, operator/crew needs, target budget, custom rigging notes) + optional attachment upload (gear list PDF, tech rider, COI draft).
- **Validations**: Company, contact name, valid email, phone, and delivery ZIP/city (if Delivery) required. No card or deposit inputs.
- **Actions & Transitions**:
  - Primary: *Review Quote Request* → `S08`.
  - Secondary: *Back to Cart / Edit Items* → `S01` (retains `S07` notes in session).
- **States**: Carried-over data banner when coming from `E04` or `E03` (notes which fields transferred).

---

#### `S08` — Review & Submit Quote Request (Quote Request Step 2)
- **Entry Conditions**: Valid completion of `S07`.
- **Purpose**: Let the customer verify every requested item, date, *Call for availability* flag, and logistics detail before sending to sales.
- **Wireframe Zones**:
  1. Review Sections with Direct *Edit* Links:
     - Equipment List & Dates (`Edit → S01`) — groups **Standard Items** (showing catalog est. rate) separately from **Call for Availability Items** (marked *Price/Stock TBD*).
     - Schedule Flexibility, Logistics & Contact Details (`Edit → S07`).
     - Attachments & Notes (`Edit → S07`).
  2. Transparent Pricing & Hold Summary: Known subtotal estimate (standard items only, labeled *Subject to multi-week package pricing*), *TBD items count*, estimated delivery/waiver note, **Due Today: $0.00**, explicit disclaimer that *Submitting does NOT reserve inventory*.
  3. Response Expectation Strip: Estimated turnaround SLA, business hours, and urgent-need phone number if shoot starts within `[e.g., 48 hours]`.
  4. Primary Submit Action: *Submit Quote Request* (disables duplicate clicks via idempotency).
- **Back / Edit Paths**: Direct *Edit* jumps back to `S01` or `S07`; if an `S01` edit drops the order back into Instant eligibility, triggers `E04` (still offering *"Stay on Quote Track"*).
- **States**: Submitting spinner; Urgent/last-minute start date warning (suggests calling immediately alongside submission).

---

#### `S09` — Quote Pending Review / Status Tracker
- **Entry Conditions**: Submitting `S08`, returning via quote-link email, or selecting an open quote in Account → Quotes (`E01`).
- **Purpose**: Keep the customer informed during asynchronous ops/sales review and give clear self-service actions without double-booking or losing visibility.
- **Wireframe Zones**:
  1. Quote Header & Status Tracker: Quote ID (e.g., `Q-10482`), Current Status (`Received` → `Checking Stock` → `Building Quote` → `Ready for Approval` / `Revision Requested` / `Expired` / `Declined`), Submitted timestamp, Target response window, Assigned Rep name/email/phone (once assigned).
  2. Availability Disclaimer: Clearly notes *Pending Review — equipment is not yet reserved*.
  3. Request Snapshot (read-only): Dates, fulfillment preference, items list (standard vs. *Call for availability* badges), notes/attachments, customer contact & PO.
  4. Activity / Message Thread: Customer can reply/add notes or upload missing files (e.g., revised tech rider, tax-exempt cert, COI).
  5. Self-Service Actions:
     - *Modify Items or Dates* (shows confirmation: *"Editing resets your review queue position"* → reopens `S01` or `S07` linked to Quote ID; resubmitting `S08` updates thread).
     - *Cancel Quote Request* (confirmation prompt → moves quote to Cancelled; offers *Clone Items to Cart* `→ S01`).
     - *Download Request PDF*.
- **Key States**: Pending / Checking Stock; Urgent SLA escalated; Revised Quote Received (`→ E06a`); Approved (`→ S10`); Declined (`→ E06b`); Expired (`→ E06c`). *(Guest access uses a secure tokenized email link without forcing full account creation.)*

---

#### `S10` — Approved Quote Review & Convert-to-Booking
- **Entry Conditions**: Sales approves and prices quote (via email link or `S09` status button).
- **Purpose**: Close the Quote-to-Booking loop smoothly by letting the customer accept terms and complete payment/deposit hold without re-entering project data.
- **Wireframe Zones**:
  1. Approval Header & Validity Countdown: Quote ID, *Approved & Ready to Book*, **Quote Expiration Date/Time** (plus explicit note on whether stock is tentatively held until expiry or subject to final check).
  2. Final Quoted Pricing Table: Itemized multi-week/discounted rates, freight/delivery, Damage Waiver / COI requirement status, estimated tax, **Total Rental**, and **Payment Terms** (e.g., Credit Card + Refundable Deposit Hold, or Approved Net-30 / Deposit Invoice / ACH instructions).
  3. Locked Logistics & Notes (read-only snapshot with *Request Change* link back to rep/`S09` — prevents silent drift from approved quote pricing).
  4. Actions:
     - Primary: *Accept Quote & Proceed to Checkout* → `S04` (if logistics & COI already verified in quote) or `S02` (if site contact/pickup/COI still needed), followed by `S05` → `S06`.
     - Secondary: *Request Changes* (opens note to rep → `S09`), *Decline Quote* (optional reason → archived), *Download Approved PDF*.
- **Guardrails**: If quote requires changes (dates, qty, address), routes back to rep instead of letting client silently alter approved multi-week discount pricing. If quote expires before checkout completion, transitions to `E06c`.

---

#### `E06` — Non-Approved Quote Outcome States (Sub-States on `S09` / `S10`)
- **`E06a` — Counter-Offer / Revised Quote**: Side-by-side diff highlighting what changed vs. original request (alternate dates, substituted equipment SKU, adjusted qty, updated rate/terms) + rep explanation. Actions: *Accept & Convert* (`→ S10`), *Request Further Adjustment* (note → `S09`), *Decline*.
- **`E06b` — Declined / Unfulfillable**: Clear reason (no stock across window, out of freight range, spec mismatch) + optional suggested alternative dates/gear. Actions: *Clone to Cart & Adjust* (`→ S01`), *Contact Rep*, *Close*.
- **`E06c` — Expired Quote**: Shows original expiration date and explains pricing/stock are no longer valid. Actions: *Request Re-Quote* (clones items/dates to `S01` or `S08` with live availability check), *Contact Rep*.

---

## 4. Back / Edit & State-Preservation Matrix

| Origin → Edit Target | Preserved Data | Re-Computed / Invalidated | Lock / Track Impact |
|---|---|---|---|
| `S02–S05` → `S01` (change dates or qty) | Company, contact, PO, fulfillment prefs, waiver/COI draft, non-card fields | Availability (`→ E02` on fail), subtotal, tax, deposit hold, delivery fee | Re-evaluates routing (`→ E04` if flipped Instant→Quote); refreshes lock if Instant |
| `S02–S05` → `S01` (add *Call for availability* item) | Company, contact, PO, delivery prefs, dates | Routing eligibility; card inputs **cleared** | Flips Instant → Quote (`→ E04`); releases soft lock |
| `S05` → `S02` (switch Pickup ↔ Delivery) | Cart, dates, COI/Waiver, billing contact | Delivery fee, tax (destination-based), deposit hold if tied to total | Stays Track A; offers *Return to Review (`S05`)* |
| `S05` → `S03` (switch Waiver ↔ COI) | Cart, dates, `S02`, card fields | Waiver fee, tax, order total, deposit hold rule | Stays Track A; offers *Return to Review (`S05`)* |
| `S05` → `S04` (change card / Net terms) | Everything in `S01–S03`, PO | Authorization check only | Stays Track A; returns to `S05` |
| `S07–S08` → `S01` (shorten dates / remove CFA) | Notes, contact, logistics, attachments | Availability, subtotal, routing eligibility | Offers Instant Book *or* Stay on Quote (`→ E04`) |
| `S09` (Pending) → Edit Request | Original quote thread & history | Resets review SLA; warns user | Remains Track B; resubmission updates existing Quote ID |
| `S10` (Approved) → Change dates/qty | Quote ID & rep thread | Cannot self-edit approved pricing inline | Routes back to rep (`S09`) for re-approval |

---

## 5. Open Business Decisions to Confirm Before Wireframing
1. **Exact Instant-Book Thresholds**: Confirm the hard dollar cap, max rental days (e.g., 13 vs. 14 days), and whether *total rental* or *total replacement value* triggers the quote track.
2. **Deposit Hold Formula & Timing**: Fixed % of rental, tiered by equipment value, or waived for Net-terms accounts; plus whether the rental charge itself is **captured immediately** or **authorized and captured at dispatch**.
3. **Soft-Lock Duration & Grace Extension**: Default reservation timer length (e.g., 15 min) and whether `E03` (hold decline) grants a one-time grace extension so users can call their bank or switch cards.
4. **COI Verification Policy**: Can users complete Instant Book with *COI Pending* (hard-blocked only at dock pickup/dispatch), or must they either upload a valid COI or buy the Damage Waiver during `S03`?
5. **Mixed-Cart Split Policy**: Confirm whether splitting an order (Instant + linked Quote Draft) is supported at launch, or if mixed orders should force a single combined quote for v1.
6. **Approved Quote Conversion (`S10`)**: Confirm whether sales holds stock tentatively for approved quotes (e.g., 48 hours) and whether quotes always convert via card deposit hold or also support ACH/Wire/PO invoicing.
