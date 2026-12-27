## 1. End-to-End User Flow Diagram

**Assumed Routing Rules** *(confirm exact values with Northstar ops/backend)*:
- **Instant-Book Path (Path A):** Rental duration `<= 14 days`, equipment subtotal `<= $7,500`, zero items flagged `Call for availability`, and all dates in stock.
- **Custom Quote Path (Path B):** Any of — duration `> 14 days`, subtotal `> $7,500`, `>= 1` item flagged `Call for availability`, or customer voluntarily chooses `Request quote for PO / Net-30 approval`.

```text
ENTRY POINTS
  • Catalog / Gear Detail ("Add to Rental Cart")
  • Header Cart Icon (0+ items)
  • Saved Gear List / Past Order ("Reorder")
  • Email Link ("View Quote #Q-...") ───────────────────────────────┐
         │                                                           │
         v                                                           │
[S1: Cart & Rental Dates Review]                                     │
   ├── (cart = 0 items OR last item removed)                         │
   │      v                                                          │
   │   [S1-Empty: Empty Cart] ──("Browse Equipment" / "Load Saved")──┼──> Catalog / Lists
   │                                                                 │
   ├── (user clicks "Change Dates" / edits qty / adds-removes item)  │
   │      └─> inline live re-check (stock + threshold gate)          │
   │                                                                 │
   ├── (dates unavailable on 1+ standard items)                      │
   │      v                                                          │
   │   [S5: Availability Conflict Resolver]                          │
   │      ├── ("Shift to next open window") ───> updates S1 dates    │
   │      ├── ("Swap equivalent model") ───────> replaces line in S1 │
   │      ├── ("Remove item") ─────────────────> updates S1 cart     │
   │      └── ("Keep item & request quote") ───> flags Path B ──┐    │
   │                                                            │    │
   ├── (decision gate on "Continue")                            │    │
   │      │                                                     │    │
   │      ├─ standard + <=14 days + <=$7,500 + all in stock     │    │
   │      │   AND user does NOT opt into Quote                  │    │
   │      │      ──(Path A: "Continue to Event & Delivery")──┐  │    │
   │      │                                                  │  │    │
   │      ├─ >14 days OR >$7,500 OR "Call for availability"  │  │    │
   │      │  OR user clicks "Request Quote Instead"          │  │    │
   │      │      ──(mixed cart option: "Split instant items  │  │    │
   │      │         vs. Quote entire order")                 │  │    │
   │      │         ├── ("Remove flagged & instant-book") ───┼──┘ (loops back to S1 re-eval)
   │      │         └── ("Quote entire order") ──────────────┼──┼──> [Path B]
   │                                                         │  │
   v                                                         v  v
[S2: Event, Fulfillment & Billing Details] <────────────────────┘
   │   (shared step; optional multi-week notes hidden on Path A)
   │   ← Back to S1 (all S2 inputs persist in draft)
   │
   ├── (inline validation fails: missing dock window, return < pickup, bad phone/email)
   │      └─> stays on S2, field-level errors, other fields kept
   │
   ├── (Path A: Instant Book) ──("Continue to Deposit Hold")──> [S3A: Review & Deposit Hold Auth]
   └── (Path B: Custom Quote) ──("Continue to Quote Notes")───> [S3B: Custom Quote Request]

-------------------------------------------------------------------------------------------
PATH A — INSTANT BOOK (CREDIT CARD DEPOSIT HOLD)
-------------------------------------------------------------------------------------------
[S3A: Review & Deposit Hold Auth]
   │   • Shows 15-min inventory lock countdown
   │   • Splits "Due on pickup/ship (Rental)" vs "Temp Credit Card Hold (Deposit)"
   │   ← Edit Dates/Items -> S1 (releases lock, draft persists)
   │   ← Edit Event/Fulfillment -> S2 (draft persists; resets hold check if venue/tax changes)
   │
   ├── (15-min lock expires before submit) ──> [S3A-HoldExpired: Re-check Inventory]
   │      ├── (still available) ──> refreshes lock & totals on S3A (card re-entry only if reset)
   │      └── (sold out) ─────────> [S5: Conflict Resolver] -> returns to S1
   │
   ├── (clicks "Authorize Hold & Reserve") ──> [S3A-Authorizing: Locked / Disabled Submit]
   │      ├── (last-second inventory race conflict) ──> [S5: Conflict Resolver] -> S1
   │      ├── (card / 3DS / hold limit declined) ────> [S3A-Declined: Inline Error, Draft Kept]
   │      │      ├── ("Retry / Use different card") ──> stays on S3A (non-card fields kept)
   │      │      ├── ("Reduce order / remove items") ─> ← Back to S1
   │      │      └── ("Switch to Quote / Net-30") ────> routes S1+S2 draft directly to S3B
   │      └── (deposit hold authorized)
   │             v
   │      [S4A: Booking Confirmed & Manifest]
   │         • Confirmation #, packlist PDF, hold-release policy, COI upload shortcut
   │         • Actions: "Download Packlist" | "Add/Edit COI" | "Modify Order" -> S1/support

-------------------------------------------------------------------------------------------
PATH B — CUSTOM MULTI-WEEK QUOTE
-------------------------------------------------------------------------------------------
[S3B: Custom Quote Request]
   │   ← Edit Dates/Items -> S1 (all S3B notes & attachments persist)
   │   ← Edit Event/Fulfillment -> S2 (all S3B notes & attachments persist)
   │
   ├── (inline validation fails: missing schedule flex/contact or oversized attachment)
   │      └─> stays on S3B, errors beside field, uploads & text kept
   │
   ├── (clicks "Submit Quote Request") ──> [S3B-Submitting: Disabled Submit]
   │      ├── (network/upload failure) ──> stays on S3B, "Retry Submit" (draft & files kept)
   │      └── (submission saved)
   │             v
   │      [S4B: Quote Submitted — Pending Review]
   │         • Quote #Q-..., SLA window, assigned desk, "What happens next"
   │         • Actions: "Track Quote Status" -> S6 | "Back to Catalog" | "Edit / Add Notes" -> S6
   │
   v                                                                 │
[S6: Quote Status & Approval Portal] <───────────────────────────────┘ (from email or Account)
   ├── Status: Pending Review ──> read-only line items, add message/file, or "Withdraw Quote"
   ├── Status: Revision Needed / Counter-Offer ──> review updated price/dates, ask question
   ├── Status: Approved (Ready to Book) ──("Accept & Book with Deposit")──> [S3A] (locked quoted prices)
   │                                    └──("Accept via Approved Net-30 PO")──> [S4A]
   └── Status: Expired / Declined ──> "Request Re-Quote" -> S1 (re-loads items with fresh dates)
```

---

## 2. Back / Edit & Draft Persistence Rules

| Navigation / Event | Returns To | Persisted | Reset / Cleared |
| --- | --- | --- | --- |
| `Edit Cart / Dates` from S2, S3A, or S3B | S1 | Items, quantities, fulfillment selection, venue, PO, crew contacts, S3B notes & uploaded files | Inventory lock timer (released on exit from S3A); calculated tax/freight recomputed on re-entry |
| `Edit Delivery & Billing` from S3A or S3B | S2 | All S1 + S2 + S3B entries | Deposit hold consent checkbox & card verification token (if billing address or total changed) |
| Removing flagged/over-threshold item on S1 | Stays on S1 | Remaining items, dates, S2/S3B draft in background | Gate re-evaluates to **Path A**; shows inline notice explaining why CTA switched to Instant Book |
| `Switch to Quote / Net-30` from S3A-Declined | S3B | All S1 items/dates + S2 venue/contact/PO | Card fields purged immediately (never carried into quote request) |
| Removing last item in cart (from S1) | S1-Empty | Previously selected dates (remembered briefly for next add) + saved lists | Checkout draft cleared after confirmation if user navigates away |

---

## 3. Screen-by-Screen Wireframe Inventory

| ID | Screen Name | Path | Triggered By | Core Non-Happy States | Primary Exit |
| --- | --- | --- | --- | --- | --- |
| S1 | Cart & Rental Dates Review | Shared | Header Cart, Add to Cart, Back from S2/S3 | Empty (`S1-Empty`), Date Conflict, Mixed-Cart Gate, Loading re-check | S2 (Path A or B) or S5 |
| S2 | Event, Fulfillment & Billing Details | Shared | S1 `Continue` | Inline validation, loading freight estimate, narrow-screen stack | S3A (Path A) or S3B (Path B) |
| S3A | Review & Deposit Hold Authorization | Path A | S2 (Instant Book) or S6 (Approved Quote) | Authorizing lock, Declined/3DS fail, 15-min Hold Expired, Late Stock Conflict | S4A, S5, or S3B fallback |
| S3B | Custom Multi-Week Quote Request | Path B | S2 (Quote) or S3A-Declined fallback | Validation error, Upload failure, Submit timeout | S4B |
| S4A | Booking Confirmed & Manifest | Path A | S3A Hold Success or S6 Net-30 PO Accept | Partial COI pending banner, Email send delayed | Portal / Catalog / Download |
| S4B | Quote Submitted — Pending Review | Path B | S3B Submit Success | Delayed confirmation email notice | S6 or Catalog |
| S5 | Availability Conflict Resolver (Drawer/Modal) | Recovery | S1 conflict or S3A late stock race | Zero equivalent gear found, sub-rental only | Returns to S1 (or flags Path B) |
| S6 | Quote Status & Approval Portal (Async) | Path B | S4B link, Email link, Account > Quotes | Pending review, Counter-offer, Expired/Declined, Withdraw confirm | S3A / S4A / S1 re-quote |

---

## 4. Detailed Screen Breakdowns

*(Hierarchy levels per screen: **1 = Primary**, **2 = Secondary**, **3 = Tertiary**.)*

### S1 — Cart & Rental Dates Review

- **Purpose:** Verify gear list, set pickup/return dates, resolve availability conflicts, and route transparently to Instant Book or Custom Quote.
- **Layout Regions (Top → Bottom / Two-Column Desktop: Main Left, Summary Right):**
  1. **Header & Progress Stepper** *(Tertiary)*: Breadcrumb (`Catalog > Rental Cart`), 3-step indicator (`1. Gear & Dates` -> `2. Event & Delivery` -> `3. Deposit Hold` **or** `3. Quote Request` — dynamically labeled once gate triggers).
  2. **Date Range & Duration Bar** *(Secondary)*: `Pickup / Ship Date`, `Event Start–End` *(optional)*, `Return Date`, calculated rental days/billing days (e.g., 3-day week rate note), `Update Dates` trigger.
  3. **Routing Status Banner** *(Secondary — shown conditionally)*: Explains *why* the order routes to Quote when triggered (e.g., `"Order exceeds $7,500 instant-book limit"`, `"Contains 1 'Call for availability' item"`, or `"21-day multi-week rental"`), plus inline action on mixed carts: `Split order & instant-book eligible items` vs `Keep together for quote`.
  4. **Equipment Line-Item Table** *(Main)*: Columns — Item & SKU (wrapping title allowed), Unit Rate (`$/day` or `$/wk`), Qty stepper, Availability status tag (`In stock`, `Only 1 left`, `Unavailable`, `Call for availability`), Line Subtotal (or `Quoted on review`), `Remove` / `Move to Saved List`.
  5. **Sticky Summary Rail** *(Primary CTA lives here)*:
     - Rental Days, Equipment Subtotal, Estimated Damage Waiver (toggleable if non-COI), Estimated Deposit Hold Amount *(Path A only — labeled "Temp hold, not charged")*, `Tax & freight calculated next`.
     - **Primary Button (1):** `Continue to Event & Delivery` *(Path A)* OR `Continue to Quote Request` *(Path B)*.
     - **Secondary Link:** `Request custom quote instead (for PO / Net-30)` *(shown on Path A orders)*.
     - **Tertiary Link:** `Save Cart as Gear List` / `Continue Browsing`.
- **Realistic Sample Content:**
  - `Barco E2 Gen 2 Event Master Screen Management Processor — 4K/60 Switcher (SKU: NGR-VID-204)` — Qty `1` — Status: `Call for availability` — Subtotal: `TBD on quote`.
  - `Shure ULXD4Q Quad-Channel Digital Wireless Receiver Kit (Band G50, 4× SM58 Handheld)` — Qty `2` — `$185/day` — Status: `Unavailable Oct 14–16` -> inline link `Resolve conflict` (opens S5).
  - `QSC K12.2 2000W 12" Powered Loudspeaker + Speaker Stand Pair` — Qty `4` — `$45/day` — Status: `In stock (9 units)`.
  - `25 ft Heavy-Duty 12-Gauge Edison Quad Box Extension Loom` — Qty `6` — `$8/day` — Status: `In stock`.
- **Key States:**
  - **S1-Empty (Zero Items):** Replaces table + rail with plain statement (`"Your rental cart is empty."`), primary button `Browse Rental Catalog`, secondary action `Load a Saved Gear List`, and tertiary quick list of `Recently Rented Kits` (if signed in). If the user removed their last item mid-session, shows brief inline note: `"Removed QSC K12.2. Undo remove"` *(single-step undo before leaving page)*.
  - **Loading (Date / Qty Re-check):** Per-row skeleton status tags + subtle spinner inside Summary Rail; primary `Continue` disabled until live inventory check resolves (`"Checking stock for Nov 2–Nov 23..."`). Timeout after 10s shows inline retry without wiping cart.
  - **Dates Unavailable (Partial/Full):** Conflicting rows highlighted at top of list + top alert banner naming count (`"2 items aren't available for Oct 14–16. Resolve them or request a sub-rental quote."`). Primary `Continue` blocked for Path A until resolved; `Keep & Request Custom Quote` remains enabled.
  - **Inline Validation:** Return date before pickup date, pickup date inside warehouse prep cutoff (`< 4 hours` lead time), qty `<= 0`, or qty exceeding max instant-book stock (`"Only 3 available — lower to 3 or quote 4+"`).
- **Handoff & Data Bounds:**
  - Debounce date/qty availability checks (~400ms); reject stale out-of-order responses.
  - Cap qty per line to numeric integer `1–99` *(confirm warehouse max)*; show multi-line titles without single-line truncation.
  - **Narrow / Mobile Stack:** Order Summary total + primary `Continue` button docks to a collapsible bottom summary bar; full line items stack as single-column rows above. Conflict banner stays pinned above the first item.

---

### S2 — Event, Fulfillment & Billing Details

- **Purpose:** Collect site, logistics, schedule, and business contact data once—shared by both paths so users never re-enter information if their path changes.
- **Layout Regions (Top → Bottom / Two-Column Desktop):**
  1. **Step Indicator + Back Link** *(Tertiary)*: `← Back to Cart & Dates` (persists inputs).
  2. **Fulfillment Method Toggle** *(Primary group choice)*:
     - `Will-Call Pickup` (warehouse address, pickup window dropdown, vehicle/loading check e.g., `"Sprinter van / box truck dock"`).
     - `Freight / Local Truck Delivery` (venue name, street address, loading dock height / elevator access, load-in window, strike/pickup window).
  3. **Event & On-Site Contact Block** *(Secondary)*: Production / Company Name, On-Site Contact Name, Mobile Phone (SMS for driver updates), Project / Event Name *(e.g., "Q1 Regional Sales Kickoff — Hall B")*, Purchase Order / Job # *(optional — left blank in sample to verify empty optional display)*.
  4. **Business Account, Tax & Insurance Block** *(Secondary)*: Billing Email, Tax-Exempt Certificate Toggle (`Attach now` / `On file` / `Charge tax`), Certificate of Insurance (COI) notice (`"Required before gear leaves dock on orders over $2,500"` — checkbox `"I'll email or upload COI prior to pickup/delivery"`).
  5. **Persistent Order Summary Rail** *(Tertiary + Primary CTA)*: Compact list of dates, item count, subtotal (or `Custom quote`), estimated delivery fee (`"Calculated by zip"` or `$165.00 local round-trip`), and **Primary Button:** `Continue to Deposit Hold` *(Path A)* **or** `Continue to Quote Details` *(Path B)*.
- **Realistic Sample Content:**
  - Fulfillment: `Freight / Local Truck Delivery` — `Austin Convention Center — Exhibit Hall 4 (South Dock)`.
  - Dock Constraint: `"Timed dock access 6:00 AM–8:00 AM; freight elevator max 8 ft clearance; union crew required."`
  - Optional PO #: *(blank — placeholder `"Optional: e.g., PO-2026-0842"`).*
- **Key States:**
  - **Initial (Unauthenticated / Guest vs Signed-In):** Guest sees empty form with `"Already have a Northstar account? Sign in to autofill company & COI."` Signed-in user sees prefilled company, billing email, and `"COI on file — expires 2027-03-31"` *(or expired warning)*.
  - **Loading (Freight Quote Lookup):** Shows `"Calculating delivery estimate for 78701..."` inside Delivery row; user can keep filling contacts.
  - **Inline Validation:** Missing dock/venue address when Delivery selected, strike time before load-in, invalid phone format, missing billing email, or expired COI on file without acknowledgment. Focus moves to first invalid field on submit; other fields stay intact.
  - **Delivery Out of Service Area:** Plain message (`"Outside our 150-mile local truck zone — switch to Will-Call or convert to Custom Quote for common-carrier freight."`) with 1-click button `Switch to Custom Quote`.
- **Handoff & Data Bounds:**
  - Switching `Delivery <-> Will-Call` preserves entered address in draft memory for the session in case the user toggles back.
  - Dock notes capped at `500` chars *(confirm backend)* with live counter shown only past `400` chars.
  - **Narrow / Mobile Stack:** Summary rail collapses into an expandable top accordion `"Order Summary (6 items · $2,430)"`; form groups stay linear; single sticky bottom primary button.

---

### S3A — Review & Deposit Hold Authorization *(Path A: Instant Book)*

- **Purpose:** Lock inventory briefly, present the exact charge vs refundable authorization hold split, capture card authorization, and commit the reservation.
- **Layout Regions (Top → Bottom / Two-Column Desktop):**
  1. **Inventory Lock Bar** *(Secondary)*: `"Items held for 14:22 to complete booking. Expired holds release stock back to catalog."`
  2. **Payment & Hold Breakdown** *(Primary decision clarity)*:
     - **Table 1 — Rental Charges (charged on dispatch / pickup):** Equipment rental, freight/delivery, optional damage waiver, tax *(or `$0.00 — tax-exempt pending verification`)*.
     - **Table 2 — Refundable Security Deposit Hold (pre-authorized now):** Card hold amount (e.g., `$1,500.00` — clearly labeled `"Temporary hold placed today; released 2–3 business days after gear returns undamaged."`).
     - *(Note: If arriving from Approved Quote S6, displays `"Locked Quote #Q-4812 — expires Nov 8"` and disables price edits.)*
  3. **Read-Only Order Recap with Edit Links** *(Tertiary)*: Gear + dates (`Edit`), Fulfillment & Venue (`Edit`), On-site contact (`Edit`).
  4. **Credit Card Input & Billing Address** *(Secondary)*: Cardholder Name, Card Number, Expiry, CVC, Billing ZIP (`Same as company billing` toggle), optional `"Save card to company account"` *(off by default)*.
  5. **Terms & Agreement** *(Secondary)*: Checkbox — `"I authorize Northstar Gear Rental to place a temporary $1,500.00 hold on this card and accept the Rental Terms, late-return rates, and damage policy."`
  6. **Primary CTA**: `Authorize $1,500.00 Hold & Confirm Booking` + Secondary: `Need PO / Net-30 instead? Request Custom Quote` *(routes draft to S3B, clears card data)*.
- **Key States:**
  - **Authorizing / Submitting (`S3A-Authorizing`):** Button changes to `"Authorizing hold — do not close..."`, disabled to prevent double authorization; edit links temporarily disabled. Uses idempotency key.
  - **Deposit Hold Declined (`S3A-Declined`):** Top error banner directly above Payment section — *never wipes cart, venue, PO, or cardholder name*. Displays processor-safe plain reason + distinct next actions:
    - Insufficient hold limit / bank decline (`"Your bank declined the $1,500.00 temporary hold. Many corporate cards cap single holds — try another card, split via quote, or call your issuer."`)
    - AVS / ZIP mismatch or CVC error (inline highlight beside offending field).
    - 3DS verification canceled or timed out (`"Bank verification didn't finish. Retry authorization or pick another card."`).
    - Recovery actions: `Retry with Same Card`, `Enter Different Card`, `Edit Items to Lower Hold` (`-> S1`), or `Switch to Quote / Net-30 Review` (`-> S3B`, preserves S1+S2).
  - **15-Min Hold Expired (`S3A-HoldExpired`):** Overlay/banner: `"Your 15-minute hold expired. We're re-checking availability before authorizing your card."` Action: `Re-check & Refresh Hold` -> if available, resets timer and keeps all inputs; if now unavailable, opens S5.
  - **Late Inventory Race Conflict:** If another customer books the last unit before auth settles, aborts/voids card hold automatically, states plainly `"Card was NOT charged/held"`, and sends user to S5.
  - **Inline Validation:** Unchecked Rental Terms box, incomplete card number/expiry/CVC, blank billing ZIP.
- **Handoff & Data Bounds:**
  - Show exact hold vs charge currency formatting (`USD`, 2 decimals) — never bundle deposit hold into `"Total Due Today"` ambiguously.
  - Card fields handled via payment processor hosted fields / iframe (wireframe notes field placement only; never store raw PAN in draft).
  - **Idempotency & timeout:** If auth API times out (>20s), poll booking state before letting user re-submit to avoid duplicate holds.
  - **Narrow / Mobile Stack:** Lock timer stays pinned at top; Charge vs Hold summary stacks directly above Card Inputs; full-width primary button sits immediately after Terms checkbox.

---

### S3B — Custom Multi-Week Quote Request *(Path B: Custom Quote)*

- **Purpose:** Capture multi-week scheduling nuance, pricing requests, rigging/operator needs, and supporting production files so an account manager can quote accurately in one pass.
- **Layout Regions (Top → Bottom / Two-Column Desktop):**
  1. **Step Indicator + Quote Reason Recap** *(Secondary)*: `← Back to Event & Delivery` + concise pills explaining trigger (e.g., `21-day rental`, `Subtotal > $7,500`, `Includes Call for Availability item`).
  2. **Schedule & Multi-Week Flexibility** *(Secondary)*: Pre-filled pickup/return dates (`Edit`), Checkbox `"My dates are flexible (±3 days)"`, Weekly shooting schedule note (`"e.g., Dark days Nov 9–11; gear stays rigged on stage"`), Optional `Need gear longer than 4 weeks?` checkbox.
  3. **Production Scope & Add-On Requests** *(Secondary)*: Multi-select checkboxes: `On-site AV technician / A1 / V1`, `Spare / backup unit pricing`, `Pre-show prep day at Northstar warehouse`, `Net-30 invoicing request`, `Multi-venue transfer`. Free-text `Technical & Rigging Notes` *(e.g., stage plot specs, power drop limits, wireless frequency coordination zip)*.
  4. **File Attachments** *(Tertiary)*: Upload dropzone (`Stage plot, gear list, tax-exempt cert, or COI — PDF, XLSX, PNG, JPG; max 10 MB per file, up to 5 files`). Shows uploaded rows with file size + `Remove`.
  5. **Preferred Contact & Urgency** *(Secondary)*: `Email` / `Phone` toggle, Target Event Lock / Decision Deadline *(date input, e.g., `"Need quote before Nov 1"`)*, Expected Turnaround notice (`"Standard response: 1 business day (same day for orders loading in < 5 days)"`).
  6. **Summary Rail + Primary CTA**: Non-binding list of requested gear (standard items show list price reference; `Call for availability` items show `Priced on quote`), `Estimate before multi-week discounts & freight`, **Primary Button:** `Submit Quote Request` *(explicitly notes: `"No credit card required today"`).*
- **Key States:**
  - **Upload Error:** Oversized file (`> 10 MB`) or unsupported type (`.exe`, `.zip`) shows inline error beside file row while preserving other valid files and text notes.
  - **Submitting (`S3B-Submitting`):** Button disabled with `"Sending quote request..."`; blocks double submit.
  - **Submit / Network Failure:** Inline top banner (`"Couldn't submit your request. All notes and attachments are still here."`) + `Retry Submit` + fallback direct desk phone/email.
  - **Inline Validation:** Missing decision deadline warning (non-blocking) vs invalid email/missing required production notes if `On-site technician` is checked without event hours.
- **Handoff & Data Bounds:**
  - Free-text notes max `2,000` chars *(confirm backend)*; attachment virus scan / upload status tracked per file before enabling `Submit`.
  - If customer switched here from `S3A-Declined`, pre-check `Net-30 invoicing request` *(editable)* and show a one-line note: `"Your gear list and delivery details carried over. No card was charged."`
  - **Narrow / Mobile Stack:** Summary rail collapses above form as `"Requested Gear (8 items)"`; upload zone becomes tap-to-browse button; `Submit Quote Request` anchors bottom.

---

### S4A — Booking Confirmed & Manifest *(Path A End State)*

- **Purpose:** Confirm instant reservation, document deposit hold vs rental payment terms clearly, and hand off operational next steps (packlist, COI, dock arrival).
- **Layout Regions (Top → Bottom):**
  1. **Confirmation Header** *(Primary)*: `Reservation Confirmed — #NR-2026-8841`, confirmation email address sent to, rental dates + warehouse/venue summary.
  2. **Money Summary Card** *(Secondary)*:
     - `Temporary Deposit Hold Authorized:` `$1,500.00` (card last 4, release timing).
     - `Rental & Delivery Total:` `$2,430.00` (status: `Scheduled for charge on dispatch`).
  3. **Action Required Banner** *(Secondary — conditional)*: Shown if COI was deferred (`"Upload Certificate of Insurance by Oct 12 at 5:00 PM to avoid hold on release."` + button `Upload COI Now`).
  4. **Itemized Packlist Preview & Logistics** *(Tertiary)*: Gear table, pickup/load-in time, dock contact, cancel/modify cutoff notice (`"Free changes up to 48 hrs before pickup"`).
  5. **Next Actions Row**: Primary `Download Packlist PDF`, Secondary `Add to Calendar (.ics)` / `View Order Details`, Tertiary `Rent More Gear` (`-> Catalog`).
- **Key States:**
  - **Email Delivery Delay:** If transactional email hasn't confirmed send, note `"PDF is ready below; confirmation email may take a few minutes. Check spam or resend."` with `Resend Email`.
  - **Modified/Late COI Pending:** Status badge reads `Confirmed — Pending COI` until uploaded.
- **Handoff & Data Bounds:**
  - Do not display full card numbers—brand + last 4 digits only. Refreshing confirmation page stays idempotent (read-only view, never re-triggers payment).

---

### S4B — Quote Submitted — Pending Review *(Path B Confirmation)*

- **Purpose:** Replace payment receipt ambiguity with clear async status, ownership, SLA, and a concrete route back to view/update the quote.
- **Layout Regions (Top → Bottom):**
  1. **Confirmation Header** *(Primary)*: `Quote Request Received — #Q-4812`, Status Tag: `Pending Review`.
  2. **What Happens Next (3-step timeline)** *(Secondary)*:
     - `1. Submitted` (timestamp, confirmation sent to `[billing email]`).
     - `2. Northstar Review` (Assigned queue: `Commercial AV Desk`, target response: `By Thu, Oct 8 at 5:00 PM CT` — highlights `"Your gear is NOT held yet"` plainly so expectations stay accurate!).
     - `3. Approve & Book` (`Approve with deposit hold or Net-30 PO to lock inventory`).
  3. **Read-Only Request Recap** *(Tertiary)*: Trigger reason(s), requested dates, venue/dock details, uploaded attachments, submitted notes.
  4. **Actions Row**: Primary `Track Quote Status` (`-> S6`), Secondary `Download Request Summary (PDF)`, Tertiary `Start Another Rental` (`-> Catalog`).
- **Key States:**
  - **Urgent Load-In Flag (`< 72 hrs` to pickup):** Adds priority banner with direct desk phone number for same-day escalation.
- **Handoff & Data Bounds:**
  - Quote status page link (`S6`) must work via magic-link token for guest requesters or authenticated session for returning accounts *(confirm auth policy)*.

---

### S5 — Availability Conflict Resolver *(Modal / Side Drawer)*

- **Purpose:** Resolve unavailable dates or late inventory races without sending the user back to browse from scratch.
- **Layout Regions (Top → Bottom):**
  1. **Header** *(Primary)*: Conflicting item name + requested dates (`"Shure ULXD4Q Quad Wireless Kit · Requested Oct 14–16 (Qty 2)"`) + plain reason (`"0 available Oct 14–15; 2 available starting Oct 17"`).
  2. **Resolution Options (ranked mutually exclusive choices)**:
     - **Option 1 — Shift Dates:** Shows next 2 available date windows matching requested duration (`Oct 17–19`, `Oct 21–23`) + button `Apply New Dates to Entire Cart` *(warns if shifting breaks another item in cart before applying)*.
     - **Option 2 — Swap Equivalent Gear:** Shows up to 3 in-stock compatible substitutes with spec delta & rate delta (e.g., `Sennheiser EW-DX EM 4 Quad Receiver Kit — +$15/day · In stock`). Button: `Swap into Cart`.
     - **Option 3 — Partial Qty / Split:** If 1 of 2 is in stock, button `Lower Qty to 1` *(shown only when `available > 0`)*.
     - **Option 4 — Request Sub-Rental via Quote:** `"Need this exact model on Oct 14–16? We may source it from a partner house."` Button: `Keep & Switch Order to Custom Quote` (`-> flags Path B`).
  3. **Footer Escape Hatches**: `Remove Item from Cart` (secondary/destructive) and `Cancel — Keep Current Cart` (dismisses drawer untouched).
- **Key States:**
  - **Zero Equivalent Models Found:** Hides Option 2 cleanly, explains `"No in-stock quad-channel digital equivalent for Oct 14–16"`, and surfaces `Shift Dates` + `Request Sub-Rental Quote` first.
  - **Loading Alternatives:** Inline skeleton rows while checking compatibility and adjacent dates.
- **Handoff & Data Bounds:**
  - Applying `Shift Dates` immediately triggers a full-cart inventory re-check on S1; never silently drops another item.
  - **Narrow / Mobile Stack:** Opens as full-screen sheet with sticky header and bottom `Cancel` button.

---

### S6 — Quote Status & Approval Portal *(Async Lifecycle View)*

- **Purpose:** Serve as the single return destination from email links or Account > Quotes for the full multi-week quote lifecycle.
- **Layout Regions (Top → Bottom):**
  1. **Status Header** *(Primary)*: `Quote #Q-4812` + live status tag (`Pending Review` | `Revision Requested` | `Approved — Ready to Book` | `Expired` | `Withdrawn` | `Declined`) + expiration date (when approved) + Account Manager name/email/phone.
  2. **Status-Driven Action Bar** *(varies strictly by state)*:
     - **Pending Review:** Disabled note `"Awaiting Northstar review — target Oct 8, 5:00 PM CT"`, actions: `Add Note / Upload File`, `Withdraw Quote` *(triggers inline confirm: "Withdraw request #Q-4812?")*.
     - **Revision Requested / Counter-Offer:** Highlights changed line items / substituted gear / adjusted multi-week rate vs original request; actions: `Reply to Account Manager` or `Request Date Change`.
     - **Approved — Ready to Book:** Displays locked quoted subtotal, multi-week discount, freight, COI requirement, and expiration countdown (`"Quote valid through Nov 8"`). Primary button: `Accept & Authorize Deposit Hold` (`-> S3A` with prices locked) **or** `Accept with Approved Net-30 PO` *(shown only if account has Net-30 credit enabled -> `S4A`)*. Secondary: `Ask for Revision`.
     - **Expired / Declined / Withdrawn:** Explains reason plainly; Primary button: `Duplicate to New Cart` (`-> S1` with fresh live availability & pricing check).
  3. **Activity & Message Thread** *(Secondary)*: Reverse-chronological log of submissions, Northstar replies, attached revised PDFs, and customer comments.
  4. **Line-Item Comparison Table** *(Tertiary)*: Original vs Quoted qty, model, weekly rate, discount, freight, and status.
- **Key States:**
  - **Empty Message Thread:** `"No messages yet. Add stage plots, power notes, or schedule updates below."`
  - **Expired While Viewing:** If quote expires or gear sells out between approval and clicking `Accept`, stops booking cleanly with `"Quote expired / unit no longer held — request refreshed pricing"` (`-> S1` or reply to AM).
  - **Unauthorized / Invalid Magic Link:** Plain error `"This quote link expired or doesn't match your account"` with `Request Fresh Link` email input.
- **Handoff & Data Bounds:**
  - Customers cannot directly alter line-item quantities on a `Pending` or `Approved` quote without triggering a revision/message (prevents price mismatch against an issued quote).
  - **Narrow / Mobile Stack:** Status header and primary action bar stay at top; Original vs Quoted table collapses into stacked item cards showing `Requested -> Quoted` diff.

---

## 5. Open Decisions to Confirm Before High-Fidelity Design

1. **Instant-book threshold rules:** Confirm exact numeric ceiling (`$7,500` subtotal and `14 days` assumed above) and whether threshold is evaluated *before* or *after* damage waiver, freight, and tax.
2. **Mixed-cart behavior:** Should customers with `4 standard + 1 'Call for availability'` item be encouraged to **split into two orders** (instant-book + separate quote) or default to **one combined quote** so freight isn't double-charged?
3. **Deposit hold calculation & release:** Confirm whether multi-week instant bookings (e.g., 10–14 days) place a flat percentage hold (e.g., 25–50% of replacement/order value), and whether approved quotes booked on credit card re-verify the hold inside S3A or convert to a partial prepayment.
4. **COI hard-stop vs soft-stop:** Does missing COI block instant checkout at S3A, or allow S4A booking (`Confirmed — Pending COI`) with a warehouse dispatch hold until uploaded?
