## 1. Flow Anchors & Routing Rules

- **Entry points:** Catalog/gear detail page (`Add to rental cart`), persistent header cart link, saved equipment list / past-order re-rent link, or direct quote-status email link (`View quote #Q-XXXX`).
- **Exit states:**
  1. **Instant Booking Confirmed (`S5`):** Inventory reserved, deposit card authorization hold placed, reservation ID and dispatch/pickup details issued.
  2. **Custom Quote Submitted (`S6`):** Request logged for sales review with quote ID, submitted snapshot, and target SLA; no card charged or held.
  3. **Approved Quote Converted (`S7` -> `S4` -> `S5`):** Customer accepts an approved multi-week/custom quote and completes deposit authorization (or ops-approved billing path `[confirm whether PO/Net-30 skips card hold]`).
  4. **Saved / Abandoned Draft:** Unsubmitted cart contents persist for `[confirm session/account retention window]` so users can exit without losing selections.

**Routing gate (evaluated on Cart `S1` and re-evaluated after any date, quantity, or item edit):**

| Condition | Route |
| --- | --- |
| Cart has `0` items | `S1-E` Empty Cart (blocks checkout) |
| All items standard, dates available, order subtotal `<= [instant-book threshold, confirm — e.g., $7,500]`, duration `<= [max instant-book duration, confirm — e.g., 14 days]`, no `Call for availability` SKU | **Instant Book** (`S2` -> `S3` -> `S4` -> `S5`) |
| Subtotal `> [instant-book threshold]`, OR duration `> [max instant-book duration]`, OR any item flagged `Call for availability` | **Custom Quote** (`S2` -> `S3Q` -> `S6` -> `S7`) — with option on `S1`/`S2` to remove flagged items or reduce scope to re-qualify for Instant Book |
| One or more items unavailable for requested dates (Instant Book path) | `S2-U` Dates Unavailable recovery screen (blocks payment until resolved) |

---

## 2. End-to-End Text User Flow Diagram

```text
ENTRY POINTS
  Catalog / Gear Page ("Add to cart")
  Saved List / Re-rent Order
  Header Cart Icon
  Email Link: "View quote #Q-XXXX" ----------------------------------------+
        |                                                                  |
        v                                                                  |
+----------------------------------------------------------------+         |
| [S1] Rental Cart & Dates                                       |         |
|  - Items, quantities, rental start/end dates                   |         |
|  - Live routing banner: Instant Book vs Custom Quote           |         |
+----------------------------------------------------------------+         |
   |            |                                       |                  |
   | (0 items   | (Click "Continue" — items >= 1;       | (User removes    |
   |  on load   |  dates valid; check inventory &       |  flagged SKU or  |
   |  or last   |  routing rules)                       |  lowers qty/days |
   |  item      v                                       |  below threshold |
   |  removed) {D1: Availability & Eligibility Check}   |  -> re-eval S1)  |
   v            |                                       +------------------+
[S1-E]          |
Empty Cart      |-- (Instant-eligible, ALL items open) --> [S2] Fulfillment & Job Details
  |             |                                            (Will-call vs Delivery,
  | ("Browse    |                                             company/contact, PO, COI)
  |  gear" /    |                                            |      ^
  |  "Restore   |-- (Instant-eligible, >=1 item              |      | ("Edit details"
  |  last       |    UNAVAILABLE for selected dates)         |      |  from S3/S4;
  |  cleared")  v                                            |      |  inputs kept)
  +--------> [S2-U] Dates Unavailable Recovery               |      |
               |-- "Apply suggested dates" (re-run D1) ------+      |
               |-- "Swap for compatible SKU" (re-run D1) ----+      |
               |-- "Remove unavailable item(s)" (re-run D1) -+      |
               |-- "Request custom quote for conflict" ------+------+--+
               |-- "Edit cart & dates" -------------------> [S1]    |  |
                                                                    |  |
                |-- (Exceeds threshold / multi-week /               |  |
                |    contains "Call for availability" SKU)          |  |
                v                                                   |  |
             [S3Q] Custom Quote Request <---------------------------+  |
               (Uses same job/contact/fulfillment fields               |
                + multi-week notes, venue load-in, flex dates)         |
               |   ^                                                   |
               |   | ("Back to Cart" / "Modify order" -> S1;           |
               |   |  entered contact/notes/dates kept)                |
               |   |                                                   |
               | (Click "Submit quote request" — valid)                |
               v                                                       |
             [S6] Quote Submitted Confirmation                         |
               (Quote ID, SLA window, snapshot, no charge)             |
               |                                                       |
               | (Click "Track quote status" or return via email)      |
               v                                                       v
             [S7] Quote Pending Review / Quote Status View <-----------+
               |-- Status: Pending Sales Review
               |     |-- "Request edits" -> opens [S3Q] (or message thread)
               |     |-- "Withdraw request" -> confirm -> [S1] (re-open as draft)
               |     |-- "Browse gear" -> Catalog (status remains live)
               |-- Status: Approved (revised pricing / dates confirmed)
               |     |-- "Review & book approved quote" -> [S4] (locked snapshot)
               |     |-- "Request revision" -> reply / note back to Pending
               |-- Status: Expired / Unable to Fulfill
                     |-- "Request updated dates" -> [S1] pre-filled

  (Continuation of Instant Book path from [S2])
  [S2] Fulfillment & Job Details
    |-- "Back to Cart" -> [S1] (dates/items editable; delivery/contact drafts kept)
    |-- "Continue to review" (fields valid; soft inventory hold starts [confirm TTL])
         |
         v
  [S3] Order Review & Deposit Terms
    (Line items, rental dates, delivery window, refundable deposit hold formula,
     damage/cancellation policy acknowledgment, optional promo/tax-exempt upload)
    |-- "Edit items / dates" -> [S1] (re-runs D1; releases/updates hold; warns if
    |                                 change crosses into Custom Quote threshold)
    |-- "Edit fulfillment / contact" -> [S2] (keeps dates, items, draft inputs)
    |-- "Continue to deposit hold" (terms checkbox checked)
         |
         | (Soft hold expired while idle on S3 or S4)
         +--> [S2-U] Dates Unavailable / Hold Expired (re-check inventory;
         |     if still open, renew hold and return to S3/S4)
         v
  [S4] Deposit Hold Authorization (Card Entry)
    (Billing address, card details, explicit "Authorize $X hold — not a charge" copy,
     summary rail)
    |-- "Back to review" -> [S3] (all non-card details kept; card inputs cleared
    |                             for PCI safety or tokenized [confirm with payments])
    |-- Click "Authorize hold & book order"
         |
         v
       {D2: Payment Processor Authorization}
         |-- (Approved) -------------------------------> [S5] Instant Booking Confirmed
         |                                                 - Reservation #NS-XXXX
         |                                                 - Active deposit hold amount &
         |                                                   release timing
         |                                                 - Pickup/delivery instructions,
         |                                                   COI upload link, calendar export
         |                                                 - "Print / download receipt"
         |                                                 - "View order / request change"
         |
         |-- (Declined: insufficient funds / issuer /    +--> [S4-D] Deposit Hold Declined
         |    AVS / CVV / fraud / expired card)          |      (Inline error on S4; all S1–S3
         |                                               |       inputs & hold timer kept)
         |                                               |-- "Try another card" -> [S4]
         |                                               |-- "Review / reduce order" -> [S1]
         |                                               |-- "Convert to custom quote
         |                                               |    (hold declined)" -> [S3Q]
         |                                               |-- "Save draft & exit" -> saved cart
         |
         |-- (Timeout / network error — unknown state)   +--> [S4-D] Timeout Variant
                                                                (Prevents double submit; runs
                                                                 status check before retry)
```

---

## 3. Global Back / Edit & Persistence Rules

| From Screen | Trigger | Destination | What Persists | What Resets / Re-runs |
| --- | --- | --- | --- | --- |
| `S2` | `Back to cart` | `S1` | Items, qty, dates, fulfillment type, contact/company/PO/address drafts | Inventory & routing gate re-evaluates on next `Continue` |
| `S3` | `Edit items / dates` | `S1` | All `S2` form inputs, terms check if unchanged `[confirm]` | Soft inventory hold updates or releases; routing re-runs (may flip Instant Book <-> Custom Quote) |
| `S3` | `Edit fulfillment / contact` | `S2` | Cart items, dates, delivery/contact drafts | Delivery fee and tax recalculate if venue ZIP or method changes |
| `S4` | `Back to review` | `S3` | Items, dates, `S2` drafts, billing name/ZIP | Raw card number/CVV cleared (unless tokenized by payment provider) |
| `S4-D` | `Try another card` | `S4` | Entire order, `S2` drafts, active soft hold timer | Error cleared on first edit to card field; failed card number cleared |
| `S4-D` | `Convert to custom quote` | `S3Q` | Items, dates, company/contact, venue/delivery details, PO | Deposit hold attempt aborted; cart routed as quote draft with decline context tag (internal) |
| `S3Q` | `Back to cart` | `S1` | Items, dates, quote contact/project notes draft | Routing gate re-evaluates (if flagged SKU removed, offers Instant Book) |
| `S7` (Pending) | `Request edits` | `S3Q` (edit mode) | Current quote items, dates, notes, attachments | Quote version increments; SLA clock behavior `[confirm with sales ops]` |
| `S2-U` | `Remove item` leaving 0 items | `S1-E` | Preserved `Undo / Restore cleared cart` link `[confirm]` | Soft hold released; checkout blocked |

---

## 4. Screen-by-Screen Wireframe Inventory

All screens below define **structure, content priority, realistic copy, actions, and state behavior only** (no visual styling, colors, spacing tokens, or typography specs).

---

### `S1` — Rental Cart & Dates

- **Purpose:** Confirm gear selection, quantities, and rental window; show upfront whether the order qualifies for Instant Book or requires a Custom Quote and why.
- **Entry / Exit:** From catalog/header/re-rent -> `S2` (Instant Book), `S2-U` (conflict), or `S3Q` (Custom Quote).
- **Regions & Hierarchy:**
  1. **Header & progress strip (Secondary):** `Northstar Gear Rental` · `Step 1 of 4: Cart & Dates` (switches dynamically to `Step 1 of 2: Cart & Quote Request` when Custom Quote is triggered) · `Continue shopping` link.
  2. **Rental window bar (Primary):** Start date (load-out/pickup) · End date (return) · Calculated duration (`4 rental days` or `3 weeks`) · Fulfillment preview toggle (`Will-call pickup` / `Venue delivery — ZIP`).
  3. **Equipment line-item list (Primary):** Each row shows: equipment thumbnail placeholder, SKU title (must accommodate wrapping 2-line titles), availability status badge (`In stock for dates` / `Call for availability` / `Only 1 available`), quantity stepper, day/week rate, line subtotal, `Remove` link.
     - *Sample row (standard, long wrapping title):* `Sony FX6 Full-Frame Cinema Camera Package (with 24–70mm GM II Lens, V-Mount Batteries & CFexpress Cards)` · Qty `2` · `In stock`
     - *Sample row (standard):* `Shure ULXD4Q Quad Digital Wireless Receiver Kit (J50A Band, 4x Handhelds)` · Qty `1` · `In stock`
     - *Sample row (standard):* `QSC K12.2 Powered 12" PA Speaker Pair (with Stands & XLR Loom)` · Qty `2` · `In stock`
     - *Sample row (flagged trigger):* `ROE Visual Black Pearl BP2 V2 LED Wall Tile Bundle (2.8mm, 12-Panel Touring Kit)` · Qty `1` · `Call for availability`
  4. **Routing & eligibility callout (Secondary — conditional):** Plain-language reason whenever Custom Quote applies:
     - *Threshold exceeded:* `Order subtotal ($9,420) exceeds the $7,500 instant-book limit. Request a custom quote or reduce items to book instantly.`
     - *Multi-week duration:* `Rentals over 14 days qualify for multi-week pricing via custom quote.`
     - *Flagged SKU:* `1 item marked "Call for availability" requires a quick stock check. Remove it to book the remaining 3 items instantly.` (+ secondary link: `Book standard items separately`)
  5. **Sticky summary rail (Primary action):** Estimated rental subtotal · Estimated multi-day/week discount (if any) · Estimated refundable deposit hold (`25% auth hold — not charged` `[confirm]`) or `TBD in quote` · Primary CTA: `Continue to fulfillment` *(Instant Book)* OR `Request custom quote` *(Custom Quote)* · Secondary link: `Save list for later`.
  6. **Supporting metadata (Tertiary):** `Delivery fees and tax calculated after venue address is entered.` · `Gear pickup hours: Mon–Fri 7:00 AM–6:00 PM CT`.
- **State Matrix:**
  - *Initial / unentered dates:* Dates field prompts `Select pickup & return dates`; primary CTA disabled until valid date range is chosen; displays baseline daily rate estimates.
  - *Loading:* Changing dates or quantity displays inline availability check indicator on affected rows and summary rail; primary CTA temporarily disabled (`Checking stock...`).
  - *Inline validation:* End date before start date (`Return date must be on or after pickup date`); past date blocked; quantity `< 1` prompts removal; quantity exceeding fleet cap shows max available.
  - *Partial/full date conflict on submit:* Routes to `S2-U` (or highlights affected rows inline first if preferred `[confirm]`).
  - *Zero items:* Transitions to `S1-E`.
- **Data Bounds & Narrow-Screen Stacking:**
  - Max line items per cart `[confirm with backend — e.g., 50 SKUs]`; max quantity per SKU capped at total fleet count; titles wrap cleanly to 2–3 lines without pushing qty/remove controls off-screen.
  - Narrow screen: Order summary rail collapses to a bottom sticky action bar (subtotal + primary CTA + expandable line breakdown); line-item rows stack title -> badge -> rate/qty/remove.

---

### `S1-E` — Empty Cart *(Non-Happy State)*

- **Purpose:** Explain plainly why checkout cannot proceed and give immediate routes back to browsing or recovering previous items.
- **Entry / Exit:** Visiting cart with 0 items, removing final item on `S1`/`S2-U`, or expired cart session.
- **Regions & Hierarchy:**
  1. **Empty state message (Primary):** Heading (`Your rental cart is empty`) · Reason text (varies by trigger: default visit vs `You removed all items` vs `Your previous rental session expired after [X] hours`).
  2. **Recovery actions (Primary / Secondary):** Primary CTA `Browse AV equipment catalog` · Secondary CTA `Restore removed items` (shown only if items were just cleared; single-session undo) · Tertiary link `View saved lists & past quotes`.
  3. **Quick-start category shortcuts (Supporting):** `Camera Packages` · `Wireless Audio` · `PA & Lighting` · `LED Walls & Rigging`.
- **State Matrix:**
  - *Logged-out vs logged-in:* Logged-out users see `Sign in to view saved gear lists and quotes`; logged-in users see `Your recent quotes (count)` if any exist.
  - *Undo clicked:* Restores removed items and routes straight back to `S1` with prior dates if still in the future.
- **Data Bounds & Narrow-Screen Stacking:** Show at most 4 category shortcuts; stack primary button full-width above secondary actions on narrow screens.

---

### `S2-U` — Dates Unavailable Recovery *(Non-Happy State)*

- **Purpose:** Turn an inventory conflict into an actionable choice instead of a dead end.
- **Entry / Exit:** From `S1` availability check failure, OR from `S3`/`S4` if the checkout soft hold expires and another customer claims the stock.
- **Regions & Hierarchy:**
  1. **Conflict banner (Primary):** Plain explanation: `2 items aren't fully available for May 12–15, 2027` *(or if hold expired: `Your 15-minute checkout hold expired and stock changed while you were away`)* · Note confirming no card was charged or held.
  2. **Conflict item breakdown (Primary):** Each affected SKU shows: requested qty vs available qty (`Requested: 2 · Available: 1`), exact conflict dates, and per-item actions:
     - `Substitute similar gear` -> inline drawer/list of compatible SKUs with live stock (e.g., `Swap Sony FX6 package for Sony FX3 Cinema Package — available May 12–15, -$120/day`)
     - `Reduce qty to 1` (when partial stock exists)
     - `Remove item`
  3. **Whole-order date shift options (Secondary):** Up to 3 nearest open date windows with identical duration (e.g., `May 18–21, 2027 — all 4 items available`) with `Apply dates` button.
  4. **Escalation & edit footer (Secondary):** `Request custom quote with waitlisted gear` (routes to `S3Q` with conflicting items tagged `Alternate sourcing needed`) · `Back to cart & dates` (`S1`).
- **State Matrix:**
  - *All items unavailable / no alternate dates within 30 days:* Hides date-shift chips; highlights `Request custom quote (partner sourcing)` as primary CTA and `Change dates in cart` as secondary.
  - *Loading (applying substitute or new dates):* Re-runs availability check inline; disables competing buttons until result returns.
  - *Zero compatible substitutes:* Shows `No direct substitutes in stock for these dates` rather than an empty picker.
  - *Last item removed:* Transitions to `S1-E`.
- **Data Bounds & Narrow-Screen Stacking:** Display up to 3 suggested date windows and up to 3 substitutes per conflicted SKU (with `Search all [category]` link if more exist). Narrow screen: Conflict summary -> affected SKU cards -> date shifts -> escalation CTA.

---

### `S2` — Fulfillment & Job Details *(Instant Book Path)*

- **Purpose:** Collect the minimum B2B operational details needed to release/deliver gear and attach the order to a company account before showing final total and deposit hold terms.
- **Entry / Exit:** From `S1` (or `S2-U` resolved) -> `S3` Review. Back -> `S1`.
- **Regions & Hierarchy:**
  1. **Progress strip (Secondary):** `Step 2 of 4: Fulfillment & Job Details` + `Back to cart` link.
  2. **Fulfillment method & window (Primary):** Radio selector:
     - `Will-call pickup` — Warehouse selector (`Austin Depot — 4100 Industrial Blvd`), pickup time slot, authorized pickup person name & government ID reminder.
     - `Courier / freight delivery` — Venue name, street address, loading-dock / elevator access notes, delivery window selector, on-site contact name & mobile number.
  3. **Company & project details (Secondary):**
     - Required: Company legal name (`Harborline Event Productions LLC`), Primary contact (`Maya Patel`), Email (`m.patel@harborlineprod.com`), Mobile phone.
     - Optional: Project / show name (`Q1 Partner Summit — Austin Convention Center`), PO / cost-center number *(blank — tests missing optional field)*, Tax-exempt certificate upload (PDF/PNG), Certificate of Insurance (COI) upload (`Upload now` OR `Email before pickup` checkbox `[confirm COI policy with risk/ops]`).
  4. **Summary rail (Supporting — read-only with `Edit cart`):** Gear count, dates, live delivery estimate once ZIP/address validates, estimated refundable deposit hold, soft-hold status (`Check stock at review` or countdown timer if started on `S2` `[confirm where TTL begins]`).
  5. **Primary action:** `Continue to order review` -> `S3`.
- **State Matrix:**
  - *Loading:* Address autocomplete / delivery zone & freight fee lookup displays inline indicator on fee row.
  - *Inline validation:* Invalid email/phone; delivery outside local courier zone (`Outside same-day van zone — switch to freight quote or Will-call`); missing required on-site contact when delivery is selected; unsupported file type/size on COI upload (e.g., max 10 MB `[confirm]`).
  - *Delivery fee / zone forces Custom Quote:* If freight pushes total over `[instant-book threshold]` (if threshold is total-based vs subtotal-based `[confirm]`), show clear inline banner and offer `Continue as custom quote` -> `S3Q`.
- **Data Bounds & Narrow-Screen Stacking:** Address/notes character limits (e.g., dock instructions max 500 chars); 1 file each for tax-exempt cert and COI (replaceable before submit). Narrow screen: Fulfillment -> Contact/Company -> Optional uploads -> Sticky CTA bar (`Continue to order review`).

---

### `S3` — Order Review & Deposit Terms *(Instant Book Path)*

- **Purpose:** Present the exact binding breakdown (rental cost, delivery, tax, refundable deposit hold amount and release rule) and require explicit consent before entering card details.
- **Entry / Exit:** From `S2` (or back from `S4`) -> `S4`. Edit links -> `S1` or `S2`.
- **Regions & Hierarchy:**
  1. **Progress strip & soft-hold timer (Secondary):** `Step 3 of 4: Review & Terms` · `Inventory reserved for [14:32]` countdown (when TTL is active).
  2. **Order snapshot blocks (Secondary — each with inline `Edit` link):**
     - `Items & Rental Dates` (`Edit` -> `S1`): Condensed SKU list, qty, dates, unit rates, line totals.
     - `Fulfillment & On-Site Contact` (`Edit` -> `S2`): Method, warehouse or venue address, time window, PO number (displays `None provided` when blank), COI status (`Pending — send before load-out`).
  3. **Charges vs Deposit Hold separation block (Primary):** Two clearly separated groups so B2B buyers never confuse the hold with a double charge:
     - *Rental charges (charged when order is dispatched/confirmed `[confirm timing]`):* Subtotal + Delivery/freight + Damage waiver option (if offered `[confirm]`) + Tax = **Total rental charge**.
     - *Refundable deposit hold (authorized today, released `[3–5 business days]` after clean gear return `[confirm]`):* **Deposit hold amount** (e.g., `25% of order value` `[confirm formula]`).
     - *Total temporary card authorization check:* explicit line showing combined limit the card must clear.
  4. **Agreement & consent (Primary):** Unchecked required checkbox: `I accept Northstar Gear Rental terms, cancellation cutoff ([48 hrs before load-out — confirm]), and deposit hold authorization.` + inline link to printable summary.
  5. **Primary action:** `Continue to deposit hold` -> `S4`.
- **State Matrix:**
  - *Validation:* Submitting with terms unchecked highlights the checkbox inline with plain error (`Confirm rental terms and deposit hold policy to continue`).
  - *Hold warning (`< 2 min` remaining):* Surfaces urgent banner: `Hold expiring soon — complete checkout or renew hold` with `Extend 10 min` (if policy permits `[confirm]`).
  - *Hold expired:* Transitions to `S2-U` (hold-expired variant) to verify stock and protect against double-booking.
  - *Price/threshold mismatch after editing:* If returning from `S1` changed subtotal across the threshold, intercepts back on `S1`/`S3` with clear message routing to `S3Q`.
- **Data Bounds & Narrow-Screen Stacking:** Line items show up to 8 rows expanded with `Show all [N] items` toggle for larger standard carts. Narrow screen: Charges & deposit block sits immediately above the agreement checkbox and full-width primary CTA; snapshot blocks collapse into expandable headers with `Edit` still visible.

---

### `S4` — Deposit Hold Authorization *(Instant Book Path)*

- **Purpose:** Collect payment card details and place the refundable deposit authorization hold (plus rental charge capture per billing policy `[confirm]`).
- **Entry / Exit:** From `S3` (or from `S7` Approved Quote conversion) -> `S5` on approval, or `S4-D` on decline/timeout. Back -> `S3` (or `S7` when converting an approved quote).
- **Regions & Hierarchy:**
  1. **Progress strip & hold timer (Secondary):** `Step 4 of 4: Deposit Hold` · `Inventory reserved for [11:48]` · `Back to review` link.
  2. **Payment & billing block (Primary):**
     - Explicit statement above card inputs: `This places a temporary $[hold] authorization hold on your card. Final rental charges are billed per your order summary.` *(Adjusted accurately when converting an approved quote.)*
     - Cardholder name, Card number, Expiry, CVC (hosted/tokenized fields).
     - Billing address (checkbox: `Same as company address`, or editable street/city/state/ZIP).
     - Optional: Save card to company account `[confirm if B2B accounts support stored cards]`.
  3. **Compact summary rail (Secondary — read-only):** Reservation dates, item count, **Rental total**, **Deposit hold authorized today**, **PO / Ref** (`None provided` if omitted).
  4. **Primary action:** `Authorize $[X] & book order` · Secondary link: `Need PO / Net-30 invoicing? Request a custom quote` (`S3Q`).
- **State Matrix:**
  - *Loading / in-flight:* Button changes to `Authorizing deposit hold...` and is locked to prevent duplicate holds; page warns not to refresh or close tab.
  - *Inline validation:* Missing/malformed card number, expired date, CVC length, blank billing ZIP — checked before hitting processor.
  - *3DS / bank verification challenge:* Handled inside inline/modal step `[confirm provider]`; canceling returns to `S4` with hold timer active and message `Verification canceled — no hold placed`.
  - *Soft-hold expiry while typing:* Checks hold status before submission; if expired, pauses payment and runs availability check (`S2-U` if stock lost).
  - *Declined / Gateway failure:* Transitions to `S4-D` (same screen error state).
- **Data Bounds & Narrow-Screen Stacking:** Standard card input masks; billing ZIP supports US/international formats `[confirm operating countries]`. Narrow screen: Summary collapses to a top expandable bar showing total + deposit hold; card form and `Authorize` button stay directly visible without horizontal scroll.

---

### `S4-D` — Deposit Hold Declined *(Non-Happy State inside `S4`)*

- **Purpose:** Preserve the entire order and soft hold while clearly explaining the decline and offering concrete paths forward (retry, reduce cart, or escalate to quote).
- **Entry / Exit:** Triggered by payment processor decline or timeout on `S4`. Returns to `S4` retry, `S1` edit cart, `S3Q` custom quote, or saved cart exit.
- **Regions & Hierarchy:**
  1. **Alert banner (Primary):** Clear, non-blaming headline + plain action (distinct copy per failure type):
     - *Insufficient funds / credit limit:* `Your card couldn't cover the $[X] authorization hold (common on corporate cards with daily limits). No money was taken and your gear is still held for [MM:SS].`
     - *CVV / AVS mismatch:* `Your card's security code or billing ZIP didn't match bank records. Check those fields and try again.`
     - *Generic / issuer decline:* `Your bank declined this authorization. Try another card or contact your card issuer to approve Northstar Gear Rental.`
     - *Timeout / unknown response:* `We didn't get confirmation from your bank yet. Wait a moment before retrying so you aren't authorized twice.` (+ `Check payment status` button before re-enabling card submit.)
  2. **Recovery actions (Primary / Secondary):**
     - `Try a different card` (clears failed card input, keeps billing address & all `S1`–`S3` data)
     - `Lower order total in cart` -> `S1`
     - `Switch to custom quote request` -> `S3Q` (transfers all items, dates, contact info, PO; lets sales arrange wire/ACH/split cards)
     - `Save draft & exit` (releases soft hold only after confirming `[confirm]`, keeps cart contents)
  3. **Supporting metadata (Tertiary):** Reference attempt ID `[TXN-XXXX]` for customer support / bank call; support phone hours.
- **State Matrix:**
  - *Repeated declines (`>= 3` attempts `[confirm cap]`):* Temporarily rate-limits new card submissions, keeps cart intact, and elevates `Switch to custom quote / call support` as primary action.
  - *Hold timer expires during retry:* Displays `Hold expired — we'll re-verify stock when you resubmit` and runs availability check before charging/holding.
- **Data Bounds & Narrow-Screen Stacking:** Never echo raw card number or sensitive bank decline codes; show mapped human-readable reason + safe attempt ID. Narrow screen: Alert banner and recovery buttons appear directly above the cleared card entry fields.

---

### `S5` — Instant Booking Confirmed *(Success Exit — Instant Path)*

- **Purpose:** Confirm inventory is locked and deposit hold is active, and hand the customer clear operational next steps before load-out.
- **Entry / Exit:** From approved `S4`. Terminal success state with links to print receipt, upload COI, view order, or start another booking.
- **Regions & Hierarchy:**
  1. **Confirmation header (Primary):** `Booking confirmed — Reservation #NS-48219` · Plain confirmation line: `Confirmation sent to m.patel@harborlineprod.com. Your deposit hold is active.`
  2. **Logistics & checklist block (Secondary):**
     - Pickup/delivery date, time window, warehouse or venue address, on-site contact.
     - Actionable checklist items (only shown when relevant): `Upload Certificate of Insurance (due by May 10, 2027)` · `Bring photo ID matching pickup contact` · `Add PO / billing reference` (if left blank).
  3. **Financial summary (Secondary):** Rental total + Active refundable deposit hold (`$[hold]` — release timing note) + Card ending in `[4242]` (masked).
  4. **Next actions (Primary / Secondary):** `Download confirmation PDF` · `Add pickup/delivery to calendar (.ics)` · `Upload COI now` · `Request a change or cancel` (policy link) · `Browse more gear`.
- **State Matrix:**
  - *Email delivery lag / failure:* Shows inline note `Downloading your PDF works immediately; email delivery can take up to 5 minutes` with `Resend email` option.
  - *COI uploaded post-booking:* Inline checklist item updates from `Pending` to `Submitted — under review`.
- **Data Bounds & Narrow-Screen Stacking:** Support long multi-line venue notes cleanly; `.ics` and PDF download buttons stack below confirmation summary on narrow screens.

---

### `S3Q` — Custom Quote Request *(Custom Quote Path)*

- **Purpose:** Capture the extra scheduling, multi-week, sourcing, and venue context sales needs to price and confirm availability accurately—without asking for a credit card.
- **Entry / Exit:** From `S1` (over threshold / multi-week / `Call for availability` SKU), `S2-U` (waitlist escalation), `S4-D` (declined hold escalation), or `S7` (`Request edits`). Submits -> `S6`. Back -> `S1`.
- **Regions & Hierarchy:**
  1. **Progress strip & why-quote banner (Secondary):** `Step 2 of 2: Custom Quote Request` · `Back to cart` link · Explicit trigger summary (e.g., `Why this is a quote: 3-week rental window + 1 "Call for availability" item (ROE Visual LED Wall)`).
  2. **Gear & dates snapshot (Secondary — collapsible with `Edit in cart`):** Items listed with tags showing which ones triggered review (`Call for availability`, `Waitlisted / alternate sourcing`, or `Exceeds instant-book limit`).
  3. **Project & fulfillment form (Primary):**
     - Required: Company name, Contact name, Email, Mobile phone, Delivery city/ZIP (or Will-call warehouse choice), Primary event/shoot dates.
     - Optional: Flexible backup dates (`Yes, +/- 3 days`), Target budget range, PO / job code, Venue & load-in notes (`Dock height, freight elevator, overnight strike`), Preferred response channel (`Email` / `Phone`).
     - Optional attachment: Technical rider, floor plan, or equipment list PDF/CSV (`[confirm file size/types]`).
  4. **Summary rail (Secondary):** Estimated subtotal for priced items (`+$[TBD] for "Call for availability" items`) · **Due today: $0 — no credit card required** · Typical turnaround: `Within 4 business hours (Mon–Fri 8 AM–6 PM CT) [confirm SLA]`.
  5. **Primary action:** `Submit quote request` -> `S6`.
- **State Matrix:**
  - *Loading:* Button locks to `Submitting quote request...`; preserves draft if request fails.
  - *Inline validation:* Required contact/date fields; attachment over size cap or invalid extension; invalid email/phone.
  - *Submission API failure:* Keeps every entered field and uploaded file attached; shows plain retry banner (`We couldn't submit your request right now. Nothing was lost—try again or call [phone].`).
  - *Edit mode (from `S7`):* Primary CTA reads `Send updated quote request`; shows current quote ID `#Q-10482` and change-summary note field.
- **Data Bounds & Narrow-Screen Stacking:** Project/venue notes max 2,000 chars; up to 3 file attachments (max 10 MB each `[confirm]`). Narrow screen: Why-quote banner -> form fields -> collapsed gear snapshot -> sticky `Submit quote request` bar ($0 due today visible).

---

### `S6` — Quote Submitted Confirmation *(Success Exit — Quote Path)*

- **Purpose:** Confirm the quote request landed safely, set a concrete response expectation, and confirm zero financial obligation today.
- **Entry / Exit:** From valid `S3Q` submit. Links -> `S7` Quote Status View, Download PDF summary, Browse catalog.
- **Regions & Hierarchy:**
  1. **Confirmation header (Primary):** `Quote request received — #Q-10482` · `No card was charged and no deposit hold was placed.`
  2. **What happens next timeline (Primary — 3 short rows):**
     1. `Sales reviews stock & multi-week pricing` (target response: `within 4 business hours`, next cutoff timestamp)
     2. `Receive itemized quote by email` (includes freight, volume discounts, and confirmed availability)
     3. `Approve & reserve` (complete checkout once approved — valid for `[72 hours / confirm quote validity window]`)
  3. **Submitted snapshot (Secondary):** Company, contact email, dates (`May 12 – Jun 2, 2027 · 3 weeks`), fulfillment choice, item count, attached files list.
  4. **Actions (Primary / Secondary):** `Track quote status` -> `S7` · `Download request summary (PDF)` · `Browse catalog`.
- **State Matrix:**
  - *After-hours submission:* Adjusts SLA wording transparently (e.g., `Submitted after business hours — expect a reply by 11:00 AM CT next business day`).
  - *Duplicate-click protection:* Redirect/PRG pattern ensures browser refresh reloads `#Q-10482` rather than creating a second quote.
- **Data Bounds & Narrow-Screen Stacking:** Same compact reading order vertically on narrow screens; primary status link sits above PDF and browse links.

---

### `S7` — Quote Pending Review / Status View *(Non-Happy & Conversion State)*

- **Purpose:** Give buyers a live view of an unapproved, approved, or expired quote so they can check who acts next, edit or withdraw, or convert an approved quote into a confirmed booking.
- **Entry / Exit:** From `S6` (`Track quote status`), emailed quote link (secure token or sign-in), or account dashboard.
- **Regions & Hierarchy:**
  1. **Status header (Primary):** Quote ID `#Q-10482` · Status label (`Pending sales review` / `Quote ready — awaiting your approval` / `Revision requested` / `Expired` / `Unable to fulfill`) · **Who acts next:** e.g., `Waiting on Northstar Sales (est. response by May 1, 2:00 PM CT)` vs `Waiting on you — approve before May 4, 5:00 PM CT`.
  2. **Line items & pricing block (Secondary):**
     - *Pending:* Original requested SKUs, `TBD` on `Call for availability` rows and freight.
     - *Approved:* Final quoted unit rates, multi-week discount, freight, deposit hold required, and any sales notes/proposed substitutes flagged cleanly (`Substituted: Sony FX3 Kit`).
  3. **Action bar (Primary — swaps by status):**
     - *Pending review:* `Request changes` -> `S3Q` (edit mode) · `Withdraw request` (confirmation dialog -> returns items to `S1` draft) · `Send message to rep`.
     - *Approved:* `Accept & book with deposit hold` -> `S4` (locked quote snapshot; skips `S1`–`S3`) · `Request revision` -> inline message box back to `Pending` · `Decline quote`.
     - *Expired / Unable to fulfill:* `Duplicate request with new dates` -> `S1` pre-filled with original items.
  4. **Activity / history log (Supporting):** Timestamped trail (`Submitted`, `Opened by rep`, `Revised`, `Approved`).
- **State Matrix:**
  - *SLA overdue:* Surfaces proactive banner: `This quote is taking longer than expected — call [phone] with #Q-10482 for priority handling` (never leaves buyer guessing).
  - *Unauthorized / invalid token link:* Clear prompt to `Sign in to view quote #Q-10482` or `Request a fresh email link`.
  - *Quote expired on click of "Accept":* Blocks `S4` entry, flips status to `Expired`, explains why pricing/stock cannot be guaranteed, and surfaces `Request updated quote`.
  - *Withdraw confirmation:* Requires explicit confirmation (`Withdraw #Q-10482? Sales will stop reviewing this request. Your items return to your cart.`) with `Keep open` default.
- **Data Bounds & Narrow-Screen Stacking:** History log shows newest 5 entries with `View full history` toggle; message box capped at 2,000 chars. Narrow screen: Status banner & `Who acts next` -> primary action button -> pricing/item list -> history log.

---

## 5. Open Backend Rules & Structural Review Questions

**Fidelity note:** Everything above specifies flow logic, content priorities, state behavior, and data bounds only; visual design, layout grid, tokens, and component styling belong to the downstream UI phase.

**Limits & policies to confirm with backend / ops:**
1. Exact instant-book dollar threshold (e.g., `$7,500`) — evaluated on **equipment subtotal** or **total incl. freight/tax**?
2. Maximum instant-book rental duration (e.g., `14 days`) before auto-routing to multi-week quote.
3. Deposit hold formula (e.g., `%` of order vs flat tier), card capture timing (auth-only at checkout vs immediate rental charge + separate hold), and release window after check-in.
4. Soft inventory hold TTL during checkout (e.g., `15 minutes`) and whether it starts entering `S2` or `S3`.
5. Quote validity window (e.g., `72 hours`) and SLA wording (standard vs after-hours).
6. Whether approved quotes allow **PO / Net-30** buyers to bypass `S4` deposit hold completely.
7. Whether `COI` upload is a hard blocker before `S5` or an allowed post-booking checklist item.

**Structural questions for stakeholder review:**
1. **Mixed-cart handling (`S1`):** When a cart has 3 standard items plus 1 `Call for availability` LED wall, should the default button send the **whole order** as a quote (with a secondary link to split), or should the UI auto-split into two parallel paths?
2. **Post-decline escalation (`S4-D`):** When a corporate card deposit hold is declined, should `Switch to custom quote` lock the inventory briefly while sales calls, or release the soft hold immediately?
3. **Quote conversion entry (`S7` -> `S4`):** Does accepting an approved quote skip `S2` and `S3` directly into `S4`, or do buyers need to re-confirm venue dock notes and COI terms on `S3` before authorizing the hold?
