## 1. End-to-End User Flow Diagram

**Entry points:** Gear Catalog / Product Detail (`Add to cart` or `Request quote`) · Saved Gear List / Reorder past show · Header Cart icon · Email / Dashboard link to an open quote (enters `S5B` directly).

**Exit states:** `S5A` Confirmed instant booking (deposit hold authorized) · `S5B` Custom quote pending ops review (or later approved and looped back to `S4A` for deposit hold) · Abandoned/saved draft cart.

```text
ENTRY: Catalog / PDP / Saved List / Reorder
   |
   +--(click "Cart" or "Checkout")--> [S1. Rental Cart & Eligibility Gate]
   |                                     |-- cart count == 0 ------------------> [S1-E. Empty Cart]
   |                                     |                                          |-- "Browse Catalog" --> Catalog
   |                                     |                                          |-- "Open Saved List" -> Saved Lists
   |                                     |
   |                                     |-- DECISION: Eligibility Check (auto-evaluated live)
   |                                     |    Rule A: std items AND total <= $7,500* AND duration <= 13 days*
   |                                     |      --> Route = INSTANT BOOK
   |                                     |    Rule B: total > $7,500* OR duration >= 14 days*
   |                                     |      --> Route = CUSTOM QUOTE (all items stay together)
   |                                     |    Rule C: any item flagged "Call for availability"
   |                                     |      |-- (mixed cart: user picks "Split order")
   |                                     |      |     --> move flagged item(s) to draft quote queue;
   |                                     |      |         re-evaluate remaining cart on S1
   |                                     |      |-- (single quote: user picks "Quote entire order")
   |                                     |            --> Route = CUSTOM QUOTE
   |                                     |
   |  (click "Continue to dates")        v
   +------------------------------ [S2. Dates, Fulfillment & Availability Check]
                                      |-- (input invalid: end <= start, past cutoff) -> Inline error on S2
                                      |-- (checking inventory) -----------------------> [S2-L. Checking...]
                                      |-- (one or more items unavailable for dates) --> [S2-U. Dates Unavailable]
                                      |       |-- "Shift to next open dates" ---------> re-check S2-L
                                      |       |-- "Swap with substitute kit" ---------> update cart -> S2-L
                                      |       |-- "Remove unavailable item" ----------> update cart -> S1/S2-L
                                      |       |-- "Request custom quote / waitlist" --> Route = CUSTOM QUOTE -> S3
                                      |       |-- (zero substitutes exist) -----------> show shift/quote/remove only
                                      |
                                      |-- (Instant route: all items available)
                                      |-- (Quote route: dates validated; stock marked "To be confirmed")
                                      v
                                   [S3. Account, Production Contact & Compliance]
                                      |-- (validation fail: missing email/phone/billing) -> Inline error on S3
                                      |-- (Route == INSTANT BOOK) -------------------> [S4A. Review & Deposit Hold]
                                      |-- (Route == CUSTOM QUOTE) -------------------> [S4B. Quote Details & Submit]

[S4A. Instant Book Review & Deposit Hold]  <---(from S5B "Approve & Hold Deposit" when Quote Ready)---.
   |-- (click "Authorize hold & book", terms checked) -> [S4A-L. Authorizing... (submit locked)]      |
   |       |-- (deposit hold approved & inventory locked) -> [S5A. Instant Book Confirmation]         |
   |       |-- (card declined / insufficient limit / AVS) -> [S4A-D. Deposit Hold Declined]           |
   |       |       |-- "Retry card" (CVV re-entered, draft kept) -> S4A-L                             |
   |       |       |-- "Use different card" (draft kept) ---------> S4A                               |
   |       |       |-- "Request quote / Net-30 hold instead" -----> S4B (cart/dates/contact kept)     |
   |       |-- (last-second stock conflict at commit) -----> [S4A-R. Availability Changed]            |
   |               |-- (no hold captured; draft kept) ------------> S2-U                              |
   |                                                                                                  |
[S4B. Custom Quote Details & Submit]                                                                  |
   |-- (click "Submit quote request") -> [S4B-L. Submitting... (submit locked)]                       |
   |       |-- (success) --------------> [S5B. Quote Pending Review]                                  |
   |       |                                |-- (ops prices & confirms stock) -> [S5B: Quote Ready] --'
   |       |                                |-- (user clicks "Edit request") --> S4B (resets review SLA)
   |       |                                |-- (user clicks "Cancel quote") --> inline confirm -> Cancelled
   |       |                                |-- (quote TTL elapsed) -----------> [S5B: Expired] -> re-check S2
   |       |-- (network/server error) -> [S4B-F. Submit Failed (draft kept)] -> Retry or email ops

[*] Business policy limits to confirm with Northstar operations (e.g., $7,500 cap, 14-day multi-week cutoff).
```

---

## 2. Back, Edit & Input Persistence Rules

| From | Action / Trigger | Destination | Persisted Inputs | Cleared / Reset | Route Re-evaluation |
| --- | --- | --- | --- | --- | --- |
| `S1` | `Continue shopping` / header nav | Catalog / PDP | Full cart items, quantities, selected dates (if set) | None | Re-checks eligibility when user adds/removes items |
| `S2` | `Edit cart` (breadcrumb or summary link) | `S1` | Rental dates, fulfillment choice, delivery ZIP, job name | None | Live recompute; returning to `S2` re-runs availability check (`S2-L`) if qty/items changed |
| `S3` | `Change dates or delivery` | `S2` | Company name, contacts, PO #, tax-exempt/COI metadata | None | If dates change to >= 14 days* or trigger conflict, updates route badge and flags `S2-U` if needed |
| `S4A` | `Edit contact / COI` · `Change dates` · `Edit cart` | `S3` · `S2` · `S1` | All non-sensitive checkout fields & coupon/PO inputs | **Card CVV cleared**; card number stays tokenized/unsaved in URL | Cart/date edits crossing threshold switch route to `CUSTOM QUOTE` with notice banner |
| `S4B` | `Edit contact` · `Change dates` · `Edit cart` | `S3` · `S2` · `S1` | Production notes, flexibility window, target budget, contacts | None | Removing `Call for availability` items or dropping under threshold unlocks `INSTANT BOOK` with explicit banner |
| `S4A-D` | `Switch to quote / Net-30 request` | `S4B` | Cart, dates, fulfillment, contacts, PO #, COI draft | Declined card inputs | Route locked to `CUSTOM QUOTE` until user opts back into card |
| `S5A` | `Add gear` / `Modify booking` | New linked request or amendment form | Order ref ID linked in header | Never overwrites confirmed order silently | Amendments requiring extra stock or crossing threshold route to ops review |
| `S5B` (Pending) | `Edit quote request` | `S4B` (pre-filled) | All submitted line items, dates, notes, contacts | Previous queue position | Saves as revision; banner warns edits return status to `Pending Ops Review` |

---

## 3. Screen-by-Screen Wireframe Inventory

Hierarchy legend used in text wireframes: **`[P]` Primary** (1 dominant heading or action per screen) · **`[S]` Secondary** (2–4 section heads, key status tags, outlined buttons) · **`[T]` Tertiary** (metadata, helper copy, timestamps).

*Scope note: text blocks map layout regions, task priority, and realistic worst-case content only—no CSS, colors, spacing tokens, or typography styling.*

---

### S1 — Rental Cart & Eligibility Gate (`/cart`)

**Purpose:** Confirm gear quantities, spot `Call for availability` flags and threshold rules immediately, and commit to Instant Book vs Custom Quote (or split a mixed cart).

**Layout regions (desktop order):**
1. Header bar: `[S] Northstar Gear Rental` · Nav (`Catalog`, `Saved Lists`, `Quotes`) · Cart count
2. Page header & progress: `[P] Your Rental Cart (4 items)` · Step tracker (`1. Cart` [current] > `2. Dates` > `3. Details` > `4. Book or Quote`)
3. Route eligibility banner (conditional — shown above main columns when `CUSTOM QUOTE` or `MIXED CART`):
   - Explains *why* quote mode triggered and offers split action if mixed.
4. Two-column body:
   - **Left — Gear line items table/list** (includes worst-case wrapping title, flagged item, missing optional note):
     - Row 1: `[IMG: Wireless receiver rack]` `Shure ULXD4Q-G50 Quad-Channel Digital Wireless Receiver Rack (4× Handheld SM58 Transmitters, Antenna Distro)` · SKU `AUD-ULXD4Q` · `Std. Instant` · Day rate `$385/day` · Qty stepper `[1]` · Line subtotal `$385` · `Remove` | `Save for later`
     - Row 2: `[IMG: FX6 camera kit]` `Sony FX6 Full-Frame Cinema Camera Body w/ 24–70mm f/2.8 GM II Lens Kit` · SKU `CAM-FX6-KIT` · `Std. Instant` · Day rate `$295/day` · Qty stepper `[2]` · Line subtotal `$590` · `Remove` | `Save for later`
     - Row 3: `[IMG: 14K laser projector]` `Christie 14K-Lumen WUXGA Laser Projector — Rigging Cage & Short-Throw Lens` · SKU `VID-CHR14K` · **`[S] Call for availability`** · Rate `Quoted on review` · Qty stepper `[1]` · Line subtotal `TBD` · `Move to separate quote` | `Remove`
     - Row 4: `[IMG: Feeder cable]` `50-ft 3-Phase 100A Camlock Feeder Cable Set (5-Wire)` · SKU `PWR-CAM100` · `Std. Instant` · Day rate `$65/day` · Qty stepper `[2]` · Line subtotal `$130` · `Remove`
   - **Right — Sticky Booking Summary & Gate rail**:
     - `[S] Estimated Rental Summary`
     - Date preview: `No dates selected yet` *(or saved dates if returning from `S2`)*
     - Standard items est. (1-day base): `$1,105.00`
     - Flagged quote items: `1 item (TBD)`
     - Instant-book threshold bar: `$1,105 / $7,500 standard cap*` · `Duration checked in Step 2 (up to 13 days*)`
     - Deposit hold preview *(Instant only)*: `Est. refundable hold calculated after dates`
     - Primary CTA `[P]`:
       - If Instant-eligible: `Continue to dates & availability`
       - If Quote-required: `Continue to quote dates`
     - Secondary CTA `[S]` *(mixed cart only)*: `Move 1 flagged item to separate quote & instant-book 3 items`
     - Tertiary links `[T]`: `Add from saved gear list` · `Clear cart` (requires inline confirmation)

**Alternate state — `S1-E` Empty Cart:**
- Replaces two-column body with centered single region:
  - `[P] Your rental cart is empty`
  - `[T] Add cameras, audio racks, lighting, or rigging gear to check live dates or request a multi-week quote.`
  - `[P] Browse equipment catalog`
  - `[S] Open saved gear lists` · `[T] View pending quotes (1)` *(shown only if signed in with active quotes)*

**Behavior & handoff notes:**
- **Triggers:** Qty stepper updates totals and re-runs eligibility rule inline (debounced 250ms, no full-page reload). Clicking `Move to separate quote` moves flagged rows into a persisted `Saved Quote Queue` bucket and switches summary CTA to `Continue to dates & availability` with an undo toast (`Undo — move back to cart`).
- **Validation / errors:** Quantity exceeding total fleet count (even before dates) shows inline note under stepper: `Max 6 units in fleet — request a custom quote for higher quantities.`
- **Loading:** Brief inline recalculation spinner inside summary rail only; primary CTA disabled during recompute to prevent submitting a stale route.
- **Data bounds:** Line item titles wrap up to 2–3 lines without truncation; SKUs single-line. Max line items per cart `[confirm with backend, e.g., 100]`.
- **Narrow / mobile stacking:** Route banner -> Summary rail header (collapsed est. total + route tag) -> Line items -> Expanded summary & sticky bottom primary CTA.

---

### S2 — Rental Dates, Fulfillment & Availability Check (`/checkout/schedule`)

**Purpose:** Capture load-in/pickup through return/strike dates, fulfillment method, and venue context, then verify live stock (Instant) or validate date window (Quote).

**Layout regions:**
1. Progress bar: `1. Cart (Edit)` > **`2. Dates`** [current] > `3. Details` > `4. Book or Quote`
2. Two-column body:
   - **Left — Schedule & Fulfillment form:**
     - `[P] Set rental dates & fulfillment`
     - Date inputs: `Pickup / Delivery date` (start) · `Return / Strike date` (end) · Computed helper `[T] 3 rental days (Pick up Tue, Jan 19 · Return Fri, Jan 22)` — flags automatically if `>= 14 days*` (`Switches to Custom Multi-Week Quote — multi-week discounts reviewed by desk`).
     - Optional: `Event prep / rehearsal window note` (blank example tests missing optional field).
     - Fulfillment selector (radio group):
       - `Will-Call Warehouse Pickup — Dallas Depot (Free)` (shows dock hours `Mon–Fri 7:30 AM–5:30 PM`, dock address)
       - `Local Truck Delivery & Pickup` (reveals Street Address, ZIP zone check, Loading Dock / Freight Elevator Yes/No, Preferred Window)
       - `Third-Party Freight / Out-of-Market` (auto-routes to `CUSTOM QUOTE` with notice: `Freight quotes require weight/dock verification`)
     - Job identifier: `Project or Show Name` (required, e.g., `Q1 Regional Sales Kickoff — Omni Dallas`) · `PO / Cost Center` (optional, left blank by default)
     - **Availability status panel** (appears after dates entered or on submit):
       - Happy state: `All 3 standard items available for Jan 19 – Jan 22 (reserved after hold).`
       - Quote state: `Dates recorded. Live stock for "Christie 14K-Lumen..." will be confirmed during desk review.`
   - **Right — Persistent Order Summary rail:**
     - Item count (`Edit cart` -> `S1`), live duration multiplier (multi-day rate formula preview `[confirm with ops]`), estimated subtotal, estimated deposit hold (`Instant` only), current route badge (`Instant Book` vs `Custom Quote`).
     - `[P]` Primary CTA: `Check availability & continue` *(becomes `Continue to details` once `S2-L` passes for current dates)*
     - `[S]` Secondary link: `Back to cart`

**Alternate state — `S2-U` Dates Unavailable / Conflict State** *(replaces availability panel + pins conflict resolver card above CTA; never dead-ends)*:
- Header: `[S] 1 item isn't available for Jan 19 – Jan 22` *(explains exact shortfall: `Sony FX6 Camera Kit: 1 of 2 units available`)*
- Actionable resolution options per conflicted item:
  1. `Shift dates to next open window: Jan 21 – Jan 24` *(button — re-runs `S2-L`)*
  2. `Swap with available substitute` *(expandable list, e.g., `Sony FX3 Cinema Line Camera Body w/ 24–70mm GM II — 2 in stock · $240/day` + `Swap item`; **Zero-substitutes sub-state:** `No drop-in substitutes are available for those dates. Shift dates, remove this item, or ask our desk to source from a partner house.`)*
  3. `Remove Sony FX6 Kit from order` *(re-evaluates cart & updates totals)*
  4. `Request a custom quote / waitlist for original dates` *(keeps conflicted item, flips route to `CUSTOM QUOTE`, advances to `S3`)*
- Note: `Continue` remains disabled until every conflict is resolved or routed to quote/waitlist.

**Loading state — `S2-L` Checking Availability:**
- Inline skeleton rows inside availability panel (`Checking depot stock for Jan 19 – Jan 22...`).
- Primary CTA disabled with spinner to prevent double-submit; if check exceeds `10s*`, shows timeout notice: `Stock check is taking longer than expected. Retry or submit dates as a quote request.`

**Behavior & handoff notes:**
- **Inline validation:** Return before pickup; same-day cutoff passed (e.g., after `2:00 PM` for next-day AM delivery); delivery ZIP outside service radius (offers fallback to Will-Call or Freight Quote).
- **Duration threshold flip:** Extending dates from 5 days to 16 days inline shows an immediate non-blocking banner: `Rentals of 14+ days use multi-week custom quoting. No card is charged today.`
- **Data bounds:** Delivery instructions max `[500 chars]`. Show name max `[100 chars]`.
- **Narrow / mobile stacking:** Step bar -> Date pickers -> Conflict banner (if active) -> Fulfillment options -> Job info -> Collapsed summary drawer -> Sticky primary CTA.

---

### S3 — Account, Production Contact & Compliance (`/checkout/details`)

**Purpose:** Collect B2B billing identity, on-site contact, and optional insurance/tax-exempt compliance artifacts without losing checkout progress.

**Layout regions:**
1. Progress bar: `1. Cart (Edit)` > `2. Dates (Edit)` > **`3. Details`** [current] > `4. Book or Quote`
2. Two-column body:
   - **Left — Contact & Compliance form:**
     - `[P] Account & production contact`
     - Signed-in shortcut / Guest toggle: `Signed in as Maya Chen · Brightline Events LLC` *(or Email + Password / `Continue as guest business`)*
     - Billing / Primary Contact: `Company / Legal Entity Name` (req) · `Full Name` (req) · `Work Email` (req) · `Mobile Phone` (req — urgent pickup/delivery alerts)
     - On-site Contact *(optional)*: checkbox `[ ] Same as primary contact` (unchecked reveals On-site Name + Mobile — e.g., Stage Manager / Lead A1)
     - Compliance & Tax section *(labeled clearly with Instant vs Quote differences)*:
       - `Certificate of Insurance (COI)`: file upload (`PDF/PNG/JPG, max 10 MB*`) OR radio `I'll email COI before pickup` (`Instant` orders above `[COI threshold — confirm with ops]` mark COI required prior to dispatch, **not** blocking checkout submission if pending review).
       - `Tax-exempt organization`: checkbox revealing `State Exemption Certificate ID` + file upload (`Tax calculated until cert verified; exemption applies retroactively or on final quote`).
       - `PO / Reference Number` (optional — pre-filled if entered on `S2`).
     - `[If org role permissions apply]` Read-only badge when user is `Requester (No Card Access)`: replaces Instant Book CTA notice with `Your role requires a Billing Admin to authorize the deposit hold — submit as a quote/approval link instead.`
   - **Right — Summary rail:**
     - Dates & fulfillment snippet (`Change` -> `S2`), cart snippet (`Edit` -> `S1`), active route tag, total/deposit preview.
     - `[P]` Primary CTA:
       - Instant route: `Continue to review & deposit hold`
       - Quote route: `Continue to quote request`
     - `[S]` Secondary link: `Back to dates`

**Behavior & handoff notes:**
- **Inline validation:** Email format, 10-digit phone minimum, unsupported file type or oversized COI upload (`Max 10 MB PDF, JPG, or PNG — existing valid fields kept`).
- **Draft preservation:** Navigating back to `S2` preserves uploaded COI token for the active session so the user never has to re-upload.
- **Narrow / mobile stacking:** Step bar -> Contact fields -> On-site toggle -> Compliance accordion (COI & tax-exempt) -> Summary recap -> Primary CTA.

---

### S4A — Instant Book Review & Deposit Hold (`/checkout/payment`)

*Entered only on `INSTANT BOOK` route — or from `S5B` when a ready custom quote is accepted.*

**Purpose:** Clearly separate the **refundable security deposit hold** from the **rental charge**, verify all terms before authorization, and handle card decline / race-condition failures without wiping data.

**Layout regions:**
1. Progress bar: `1. Cart (Edit)` > `2. Dates (Edit)` > `3. Details (Edit)` > **`4. Review & Hold`** [current]
   *(If entered from `S5B Quote Ready`, bar shows `Quote #Q-48219 Approved > Hold Deposit`, and cart/date links lock with note `Contact desk to change quoted items`.)*
2. Two-column body:
   - **Left — Review & Payment:**
     - `[P] Review order & authorize deposit hold`
     - Compact editable review cards (each with right-aligned `Edit` link):
       - **Gear & Dates:** `3 items · Tue, Jan 19 – Fri, Jan 22 (3 days)` · `Will-Call — Dallas Depot` (`Edit` -> `S2` / `S1`)
       - **Contacts & Compliance:** `Maya Chen · Brightline Events LLC · COI: Will send before pickup` (`Edit` -> `S3`)
     - Damage waiver selector (optional radio/checkbox): `Add equipment damage waiver (+$110.50*)` vs `Decline (use own COI)` — updates hold preview if waiver affects deposit rule `[confirm with ops]`.
     - **Payment & Deposit Hold block:**
       - Callout distinguishing charge vs hold: **`Today's card action:`** `Rental charge ($1,196.16 est.) is NOT captured until dispatch/pickup* — a refundable security deposit hold of $1,500.00* is authorized now and released 2–3 business days after clean gear check-in.`
       - Saved corporate card radio (if signed in, e.g., `Corporate Visa ending 4821 · Exp 09/28`) OR `Enter new credit card` (Cardholder Name, Card Number, Expiry, CVV, Billing ZIP / Country; debit-card caution note if issuer holds longer).
     - Agreement checkbox (req): `[ ] I authorize the refundable deposit hold and agree to the Northstar Rental Terms & Cancellation Policy.`
   - **Right — Final Cost & Hold Breakdown:**
     - Rental subtotal (3 days): `$1,105.00` *(or multi-day formula)*
     - Delivery / Will-Call fee: `$0.00`
     - Damage waiver: `$0.00` *(optional)*
     - Estimated tax (`[state]`): `$91.16`
     - **Estimated rental total (billed at pickup):** **`$1,196.16`**
     - **Refundable security deposit hold (authorized today):** **`$1,500.00*`**
     - `[P]` Primary CTA: `Authorize $1,500.00 hold & book`
     - `[S]` Secondary link: `Need Net-30 or multi-week pricing? Request a quote instead` *(routes to `S4B`, inputs kept)*

**Non-happy states inside `S4A`:**
- **`S4A-L` Authorizing Pre-Auth:** Submit button disabled (`Authorizing hold...`); navigation-away warning (`Hold in progress — do not close or refresh`). No duplicate authorization keys (idempotency key per attempt).
- **`S4A-D` Deposit Hold Declined:**
  - Persistent alert anchored directly above Payment block: `[S] Deposit hold was declined — no booking was created and nothing was charged.`
  - Shows issuer reason category in plain words when safe (`Card limit reached`, `Billing ZIP didn't match`, `Issuer blocked hold`, or generic `Bank declined pre-authorization`).
  - **All cart, date, contact, and billing details stay intact** (only CVV resets).
  - Recovery actions: `Retry with updated details` · `Use a different credit card` · `Request quote / Net-30 invoice hold instead` (`S4B`) · `Call Dallas Desk: [phone]` (shows draft ref ID so ops can pull it up).
- **`S4A-R` Inventory Race Condition (last-second unavailable):**
  - Alert banner: `[S] One item was booked while you were checking out — your card was NOT held.`
  - CTA `[P] Choose dates or substitute` -> routes back to `S2-U` with all other selections preserved.

**Behavior & handoff notes:**
- **Validation:** Missing terms checkbox, expired card date, invalid ZIP, blank CVV — inline beside offending field, preserving everything else.
- **Data bounds:** Card data handled via tokenized payment iframe/SDK (never logged in client state or URL params).
- **Narrow / mobile stacking:** Step bar -> Compact editable summary -> Cost & Hold breakdown (expanded so buyer sees hold vs charge before typing card) -> Card form -> Terms checkbox -> Sticky CTA.

---

### S4B — Custom Quote Details & Submission (`/checkout/quote-request`)

*Entered on `CUSTOM QUOTE` route (threshold exceeded, >= 14 days*, `Call for availability` item, freight), from `S2-U` waitlist/quote option, or from `S4A-D` fallback.*

**Purpose:** Capture multi-week / rigging / flexibility details needed for a fast, accurate desk quote — with **zero payment required today**.

**Layout regions:**
1. Progress bar: `1. Cart (Edit)` > `2. Dates (Edit)` > `3. Details (Edit)` > **`4. Quote Request`** [current]
2. Two-column body:
   - **Left — Quote Scope & Requirements:**
     - `[P] Request a custom rental quote`
     - Callout explaining trigger: e.g., `Why this is a quote: includes "Christie 14K-Lumen..." (Call for availability) and order spans 21 days (multi-week pricing applies). No card is required today.`
     - `Date flexibility` (radio): `Dates are fixed` · `Flexible by ±2–3 days` · `Open to alternate load-in week`
     - `Production & technical notes` (multiline, optional): helper example (`Power/rigging specs, indoor vs outdoor use, operator/tech support needed, truck access window`)
     - `Preferred billing method if approved` (radio): `Credit card deposit hold` · `Company PO / Net-30 invoice (credit check)` · `Not sure yet`
     - `Target budget range` (optional, blank default) · `Preferred response channel` (`Email` [default] | `Phone call` + best window)
     - Compact summary cards with `Edit` links (`Gear & Quantities` -> `S1`, `Dates & Delivery` -> `S2`, `Contacts & COI` -> `S3`)
   - **Right — Request Summary rail:**
     - Requested window: `Tue, Jan 19 – Tue, Feb 9 (21 days / 3 weeks)`
     - Line items: `3 standard items (est. pending multi-week discount)` + `1 item "Call for availability" ($ TBD)`
     - `Due today:` **`$0.00`**
     - Expected response: `Within 1 business day* (urgent same-day show? Call desk)`
     - `[P]` Primary CTA: `Submit quote request`
     - `[S]` Secondary link: `Back to details`

**Non-happy states inside `S4B`:**
- **`S4B-L` Submitting:** Primary button disabled (`Submitting request...`); idempotency token prevents duplicate quote tickets.
- **`S4B-F` Submission Error:** Inline banner (`We couldn't submit your quote request. Your draft is saved on this device.`) with `Retry submission` + `Copy request summary to email ops`.

**Behavior & handoff notes:**
- **Data bounds:** Production notes max `[2,000 chars]`. Empty optional budget/notes allowed cleanly.
- **Narrow / mobile stacking:** Step bar -> Trigger explanation -> Scope form -> Edit cards -> Request summary (`$0.00 due today`) -> Sticky submit CTA.

---

### S5A — Instant Book Confirmation (`/checkout/confirmed/:orderId`)

**Purpose:** Confirm booking is locked, clarify deposit hold vs charge timing, and surface day-of pickup/delivery actions.

**Layout regions:**
1. Status hero block:
   - `[S] Confirmed — Deposit Held` · Order ID: `#NSR-2027-01842`
   - `[P] Your gear is reserved for Tue, Jan 19 – Fri, Jan 22`
   - `[T] Confirmation sent to maya.chen@brightlineevents.com`
2. Action strip: `[P] Download gear manifest (PDF)` · `[S] Add calendar reminder (.ics)` · `[S] Upload COI now` *(shown if marked "Will send before pickup")* · `[T] View order in account`
3. Two-column receipt & logistics:
   - **Left — Pickup / Delivery & Gear Manifest:**
     - Fulfillment block (Will-Call address, dock hours, photo ID reminder — OR Delivery address, window, on-site contact)
     - Full line-item list with quantities, SKUs, and accessories
   - **Right — Payment & Deposit Summary:**
     - `Card authorized:` `Visa ending 4821`
     - `Refundable deposit hold:` `$1,500.00 (held now; released 2–3 business days after clean return*)`
     - `Rental charge:` `$1,196.16 est. (charged at pickup/dispatch*)`
     - `Need changes?` link -> opens modification / add-gear request (`Does not cancel current reservation automatically`) · Cancellation policy summary line.

**Behavior & handoff notes:**
- **Refresh safety:** Refreshing confirmation URL reads persisted order record — never re-triggers payment authorization.
- **Empty/missing order guard:** Invalid/unauthorized `:orderId` shows plain access message (`Order not found or belongs to another account`) + `Sign in` / `Return to catalog`.
- **Narrow / mobile stacking:** Status hero -> Primary PDF/COI actions -> Fulfillment details -> Deposit/payment summary -> Gear manifest.

---

### S5B — Quote Pending Review (`/quotes/:quoteId`)

*Entered directly after `S4B` submission AND re-entered anytime via email link or Account -> Quotes.*

**Purpose:** Give clear async visibility into pending desk review, explicit ownership of the next move, safe edit/cancel actions, and a seamless return path to `S4A` once priced.

**Layout regions (default state: `Pending Ops Review`):**
1. Status header:
   - `[S] Quote Pending Review` · Quote Ref: `#Q-48219` · Submitted `Dec 26, 2026 at 9:17 PM`
   - `[P] Our rental desk is reviewing your 3-week quote`
2. **"What happens next" accountability strip (3-step tracker):**
   - `1. Submitted (Done)` — `You sent 4 items for Jan 19 – Feb 9`
   - `2. Desk review (Active — Northstar acts next)` — `Verifying stock on "Christie 14K-Lumen...", freight/rigging needs, and multi-week rate. Target reply: within 1 business day.*`
   - `3. Approve & reserve (You act next)` — `You'll receive an emailed link to review final pricing and hold your deposit (or finalize PO/Net-30).`
3. Action bar:
   - `[S] Edit quote request` *(returns to `S4B` pre-filled with warning: editing dates/gear resets queue SLA)*
   - `[S] Message desk about this quote` *(inline comment/note composer — does NOT wipe quote)*
   - `[T] Cancel quote request` *(two-step inline confirmation: `Confirm cancel` / `Keep open`)*
   - `[T] Print / download summary` · `Browse catalog`
4. Read-only submitted snapshot (2 columns):
   - **Left:** Requested gear manifest (showing `TBD` next to flagged item until priced) + Production notes + Contact/COI status.
   - **Right:** Requested dates (`Jan 19 – Feb 9 · 21 days`), flexibility note, fulfillment, preferred billing (`PO / Net-30` or `Card`), **`Charged today: $0.00`**.

**Downstream lifecycle states on this same URL (`/quotes/:quoteId`):**
- **`Quote Ready`:** Status flips to `Quote Ready — Valid until [date/time]`. Displays itemized multi-week pricing, confirmed stock/substitutes, and final deposit hold amount. Primary CTA **`[P] Approve & hold deposit`** -> opens `S4A` (locked quote pricing) — or if PO/Net-30 approved, `Confirm order with PO`. Secondary: `Request revision` (opens note -> back to `Pending Ops Review`).
- **`Revision Requested` / `Counter-offer`:** Shows diff of changed item/dates/price with timestamp and `Accept revision` / `Reply`.
- **`Quote Expired`:** Hold window passed (`Quote expired — prices & stock are no longer reserved`). CTA **`[P] Refresh availability & re-quote`** -> pre-fills `S1`/`S2` to check live stock.
- **`Cancelled`:** Shows who cancelled and timestamp; CTA `Clone items to new cart` -> `S1`.

**Behavior & handoff notes:**
- **Permission gate:** Viewing `/quotes/:quoteId` via emailed token grants read-only scope if unauthenticated (hides other company quotes) or prompts org sign-in for approve/cancel actions `[confirm auth model with backend]`.
- **Loading state:** Initial fetch shows skeleton for status header + manifest rows.
- **Narrow / mobile stacking:** Status header -> Next-step tracker (vertical) -> Primary action -> Requested snapshot -> Gear list.

---

## 4. Non-Happy States Cross-Screen Matrix

| State | Where It Appears | What User Sees | Recovery Path |
| --- | --- | --- | --- |
| **Empty cart** | `S1-E` | Plain explanation of zero items, no broken checkout bar | `Browse equipment catalog`, `Open saved gear lists`, or jump to active quote |
| **Dates unavailable / partial stock** | `S2-U` (and `S4A-R` race) | Exact item(s) & unit shortfall for selected dates; no card held | Shift to next open window, swap substitute kit (or see zero-substitute note), remove item, or convert to custom quote/waitlist |
| **Deposit hold declined** | `S4A-D` | Clear failure reason without blame; confirms nothing booked/charged; non-CVV inputs preserved | Retry card, switch card, convert to `S4B` quote / Net-30 hold, or call desk with draft ref |
| **Quote pending review** | `S5B` | Async badge, Quote Ref, target SLA, explicit "who acts next" tracker, `$0.00 charged` | Wait for email, edit request (warns of SLA reset), message desk, or cancel inline |
| **Loading / slow check or submit** | `S2-L`, `S4A-L`, `S4B-L` | Inline skeleton or button spinner; duplicate submits disabled; timeout alert past `10s*` | Wait, retry safely (idempotent), or fall back to quote request on `S2-L` |
| **Inline validation errors** | `S2`, `S3`, `S4A`, `S4B` | Rule message anchored right by offending input; other fields preserved | Correct field in place; clears on valid input |
| **Submit / network failure** | `S4B-F` (and COI upload on `S3`) | Draft preserved locally/session; no data wiped | Retry submit or copy summary to email ops |
| **Org role / permission gate** | `S3`, `S5B` | Explains requester cannot authorize card deposit | Submit for internal Billing Admin approval or request quote |
| **Quote expired / invalid order ID** | `S5B`, `S5A` | Clear expiry/not-found message; nothing silently billed | Re-check live availability (`S2`) or sign in / return to catalog |

---

## 5. Open Policy Confirmations & Boundary Note

Confirm these operational rules before engineering lock-in (placeholders marked `*` above):
- **Instant-book thresholds:** Max dollar total (assumed `$7,500`), max duration (assumed `13 days`), and max unit qty per SKU before forcing a custom quote.
- **Deposit hold policy:** Fixed % vs flat tier, whether damage waiver reduces/removes the hold, exact capture timing (at authorization vs dispatch/pickup), and bank release window (`2–3 business days` assumed).
- **Inventory reservation TTL:** Whether `S2` holds soft inventory during checkout (e.g., `15 min` timer) or checks again strictly at `S4A` commit (`S4A-R`).
- **Quote lifecycle & compliance:** Ops response SLA (`1 business day` assumed), `Quote Ready` expiration window (e.g., `72 hours`), COI requirement threshold (block dispatch vs block booking), and guest vs org-account approval links on `S5B`.
- **Boundary:** This deliverable covers flow logic, screen structure, states, copy realism, and functional handoff rules only; visual hierarchy styling, layout grid specs, colors, typography, and component tokens belong to the downstream UI design/CSS pass.
