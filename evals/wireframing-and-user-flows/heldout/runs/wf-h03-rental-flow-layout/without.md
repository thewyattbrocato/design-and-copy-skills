# Northstar Gear Rental — B2B Checkout User Flow & Wireframe Inventory

## 1. Scope, Routing Rules & Global Invariants

Northstar Gear Rental runs a **single entry funnel** that deterministically routes every order into one of two checkout tracks:

- **Track A — Instant Book**: Standard, in-stock equipment booked immediately via a **credit card deposit hold** (plus rental fee authorization/payment per store policy).
- **Track B — Custom Multi-Week Quote**: Manual sales/ops review for large, long-duration, custom-terms, or non-instant items. No card is charged or held on submission.

### Routing Priority Rules (Evaluated in Order)

Rules re-run automatically whenever cart items, quantities, rental dates, or fulfillment change:

| Priority | Condition | Routing Outcome | Customer Override Allowed? |
|---|---|---|---|
| 1 | Cart has **0 items** | `S-01E` Empty Cart | No |
| 2 | Any item is marked **`Call for availability`** (mixed with standard items) | `S-04` Routing Gate — **Mixed Cart** | Yes: split standard items to Track A, hold `Call for availability` items for Track B |
| 3 | **All** items are marked **`Call for availability`** | `S-04` Routing Gate → Track B | No (unless removed/swapped) |
| 4 | Order exceeds **instant-book threshold** (configurable: rental duration ≥ multi-week cutoff, total rental value > cap, total replacement value > cap, or bulk qty cap) | `S-04` Routing Gate → Track B | Yes, *only* by editing dates/items back under threshold |
| 5 | Customer selects **PO / Net Terms**, **custom delivery/rigging**, or **Request Quote** manually | Track B (`S-09`) | Yes: switch back to Track A (`S-05`) |
| 6 | Instant-bookable item(s) **unavailable** for selected dates/qty | `S-03U` Dates Unavailable | Escalate to Track B (sub-rental/alt warehouse check) or edit dates/items |
| 7 | Standard items, all in stock, within threshold | **Track A** directly (`S-03 → S-05`, skipping `S-04`) | Yes: optional "Need a quote / PO instead?" link in `C-01` |

### Global State & Navigation Invariants

- **Draft persistence**: One shared `CheckoutDraft` object holds items, dates, fulfillment, contact, company, venue, compliance docs, and notes across Track A and Track B. Moving backward or flipping tracks never wipes unrelated fields.
- **No silent track flips**: If a mid-checkout edit changes eligibility (A → B or B → A), `S-04M` explains *why* and confirms before rerouting.
- **No premature card holds**: Card details are entered/tokenized on `S-06`; the deposit hold only fires after explicit confirmation on `S-07`.
- **Single-use submission key**: `S-06P` uses an idempotency key so retries or timeouts cannot place duplicate holds on a corporate card.
- **Threshold copy uses live config values**: Screens display the active policy limits (shown below as `[N days]`, `[$X]`) rather than hard-coded numbers.

---

## 2. End-to-End Text Flow Diagram

### Part A — Shared Entry, Dates, Availability & Routing

```text
[Catalog / PDP / Saved Kit / Header Cart]
                 │
                 ▼
         ┌── Items > 0? ──┐
         │ NO             │ YES
         ▼                ▼
┌─────────────────┐   ┌───────────────────────────────┐
│ S-01E           │   │ S-01                          │
│ Empty Cart      │   │ Cart Review (Populated)       │
│ (NON-HAPPY)     │◄──┤ (remove last item + Undo)     │
└────────┬────────┘   └───────────────┬───────────────┘
         │ Browse / Restore           │ Proceed
         │ Saved Quote / Recent       ▼
         │                ┌───────────────────────────────┐
         └───────────────►│ S-02                          │◄──┐
                          │ Dates & Fulfillment Setup     │   │ Edit dates /
                          │ (Pickup vs. Venue Delivery,   │   │ fulfillment
                          │  Prep / Event / Return dates) │   │ (keeps draft)
                          └───────────────┬───────────────┘   │
                                          │ Check Availability│
                                          ▼                   │
                          ┌───────────────────────────────┐   │
                          │ S-03                          │   │
                          │ Availability & Routing Check  │   │
                          │ (live stock + soft hold +     │   │
                          │  threshold / flag evaluation) │   │
                          └──┬─────────────┬───────────┬──┘   │
                             │             │           │      │
          Stock shortfall /  │             │ Threshold │      │ Clean, in-stock,
          blackout date      │             │ exceeded, │      │ within threshold
                             ▼             │ Call-for- │      │
                  ┌─────────────────────┐  │ avail, or │      │
                  │ S-03U               │  │ Mixed Cart│      │
                  │ Dates Unavailable / │  │           │      │
                  │ Partial Shortfall   │  ▼           │      │
                  │ (NON-HAPPY)         │ ┌──────────┐ │      │
                  └─┬───┬─────┬──────┬──┘ │ S-04     │ │      │
    Change dates ───┘   │     │      │    │ Routing  │ │      │
    Apply alt / swap ───┼─────┼──────┼───►│ Gate     │ │      │
      (re-run S-03)     │     │      │    │ (Explain │ │      │
    Remove item(s) ─────┼──►S-01     │    │  why +   │ │      │
    Escalate to Quote ──┼────────────┘    │  split   │ │      │
                        │ (sub-rental)    │  option) │ │      │
                        │                 └─┬──┬──┬──┘ │      │
                        │    Edit to fit ───┘  │  │    │      │
                        │    threshold (S-01/  │  │    │      │
                        │    S-02)             │  │    │      │
                        │                      │  │    │      │
                        │  Split standard ─────┘  │    │      │
                        │  (queues Call items     │    │      │
                        │   as quote draft)       │    │      │
                        │                         ▼    ▼      │
                        │    ┌──────────────────┐ │ ┌───────┐ │
                        │    │ TO TRACK B: S-09 │◄┘ │ TO    │ │
                        └───►│ (Quote Flow)     │   │ TRACK │ │
                             └──────────────────┘   │ A:    │ │
                                                    │ S-05  │─┘ (via C-01 Edit)
                                                    └───────┘
```

### Part B — Track A: Instant Book (Credit Card Deposit Hold)

```text
(from S-03 clean pass, S-04 split-standard, or S-10 approved quote w/ card)
                                  │
                                  ▼
                  ┌───────────────────────────────┐
                  │ S-05                          │◄────┐ Back / Edit
                  │ Contact, Company, Venue &     │     │ Contact, COI,
                  │ Compliance (Account/Guest,    │     │ Tax-Exempt
                  │ COI/Waiver, Tax-Exempt)       │     │
                  └───────────────┬───────────────┘     │
                                  │ Continue            │
                                  ▼                     │
                  ┌───────────────────────────────┐     │
                  │ S-06                          │─────┘
                  │ Payment Method & Deposit Hold │◄────┐
                  │ (Card entry / tokenize only;  │     │ Back / Change Card
                  │  rental vs. hold breakdown;   │     │ (keeps all data)
                  │  no hold placed yet)          │     │
                  └───────────────┬───────────────┘     │
                                  │ Review Booking      │
                                  ▼                     │
                  ┌───────────────────────────────┐     │
                  │ S-07                          ├─────┘
                  │ Review & Confirm Booking      │
                  │ (Inline Edit: S-01/S-02/      │
                  │  S-05/S-06; edit triggers     │
                  │  S-04M if eligibility flips)  │
                  └───────────────┬───────────────┘
                                  │ "Authorize $X Hold & Confirm"
                                  ▼
                       ┌── Soft hold valid? ──┐
                       │ NO                   │ YES
                       ▼                      ▼
           ┌────────────────────┐   ┌───────────────────────┐
           │ S-07X              │   │ S-06P                 │
           │ Inventory Hold     │   │ Processing / 3DS /    │
           │ Expired            │   │ Gateway Timeout Guard │
           │ (re-checks S-03)   │   └──┬────────┬────────┬──┘
           └─┬────────────────┬─┘      │        │        │
             │ Still in stock │ Lost   │        │        │ Timeout /
             └─► S-07         └─►S-03U │        │        │ Pending bank
                                       │        │        └─► Hold status check
                                       │        │            (no re-charge)
                              Approved │        │ Declined / Insuff. limit /
                                       │        │ AVS or expired card
                                       ▼        ▼
                       ┌─────────────────┐   ┌─────────────────────────┐
                       │ S-08            │   │ S-06D                   │
                       │ Booking         │   │ Deposit Hold Declined   │
                       │ Confirmed       │   │ (NON-HAPPY)             │
                       │ (HAPPY TERMINAL)│   └─┬──────────┬──────────┬─┘
                       └─────────────────┘     │          │          │
                             Try another card ─┘          │          │
                               (→ S-06, draft kept)       │          │
                             Reduce order / dates ────────┘          │
                               (→ S-01 / S-02; re-check S-03/S-04)   │
                             Convert to Quote (ACH / PO / Net) ──────┘
                               (→ S-09, full draft carried over)
```

### Part C — Track B: Custom Multi-Week Quote & Resolution Lifecycle

```text
(from S-04 threshold/Call/mixed, S-03U escalation, S-06D fallback,
 or manual "Request Quote / PO" link on C-01 / S-05 / S-06)
                                  │
                                  ▼
                  ┌───────────────────────────────┐
                  │ S-09                          │◄────┐ Back / Edit
                  │ Quote Details & Project Scope │     │ (keeps draft)
                  │ (Company, Event/Multi-week    │     │
                  │  schedule, Rigging/Power/Crew,│     │
                  │  PO vs. Card pref, COI/Tax)   │     │
                  └───────────────┬───────────────┘     │
                                  │ Review Request      │
                                  ▼                     │
                  ┌───────────────────────────────┐     │
                  │ S-09R                         ├─────┘
                  │ Review & Submit Quote Request │
                  │ (Inline Edit: S-01/S-02/S-09; │
                  │  shortening order opens S-04M │
                  │  to offer switch to Track A)  │
                  └───────────────┬───────────────┘
                                  │ "Submit Quote Request" (no card held)
                                  ▼
                  ┌───────────────────────────────┐
                  │ S-09Q                         │◄────┐ Update saved /
                  │ Quote Pending Review          │     │ Info replied
                  │ (NON-HAPPY / ASYNC WAITING)   │     │
                  │ Confirmation + Status Portal  │     │
                  └─┬──────────┬───────────────┬──┘     │
                    │          │               │        │
      Request edit /│          │ Sales/Ops     │        │
      add COI /     │          │ sends Q&A or  │        │
      withdraw      │          │ formal quote  │        │
                    ▼          ▼               │        │
           ┌────────────┐ ┌──────────────────┐ │        │
           │ S-09E      │ │ S-10             │ │        │
           │ Edit /     │ │ Quote Ready /    │─┘ (Needs Info reply
           │ Withdraw   │ │ Resolution View  │    or Request Revision)
           │ Drawer     │ └─┬────┬─────┬───┬─┘
           └─────┬──────┘   │    │     │   │
     Save/Note ──┘          │    │     │   └── Expired → "Request Re-Quote" → S-09Q
     (→ S-09Q)              │    │     └────── Declined / Withdrawn (Clone → S-01)
     Withdraw ──────────────┼───►│ (Closed)
                            │    │
            Accept w/ Card  │    │ Accept w/ Approved PO / Net Terms
                            ▼    ▼
                      S-06→S-07  S-08 (PO-Confirmed variant;
                      →S-06P→    no card deposit hold)
                      S-08
                  (bypasses instant-book
                   threshold gate)
```

### Back / Edit & Re-Routing Matrix

| Origin Screen | Edit Action | Target | State Preserved? | Re-Checks Triggered |
|---|---|---|---|---|
| `S-02` | Edit cart items / quantities | `S-01` | Yes (dates & fulfillment kept) | Re-run `S-03` & `S-04` on return |
| `S-03U` | Change dates | `S-02` | Yes (cart & fulfillment kept) | Live availability re-check (`S-03`) |
| `S-04` | Trim qty / shorten duration / remove `Call` item | `S-01` or `S-02` | Yes (other fields kept) | Re-run `S-03` & routing rules; auto-drops into Track A if eligible |
| `S-05` / `S-06` | Browser Back or Stepper click | `S-02` / `S-05` | Yes (incl. card form notice*) | None unless dates/items change |
| `S-07` | Inline Edit: Items / Dates | `S-01` / `S-02` | Yes | `S-03` + `S-04M` if track flips A ↔ B |
| `S-07` | Inline Edit: Contact / Compliance / Card | `S-05` / `S-06` | Yes | Re-evaluates tax & deposit hold amount if COI/waiver/billing ZIP changed |
| `S-06D` | Try another card | `S-06` | Yes (all non-card fields) | Fresh idempotency key on re-submit |
| `S-06D` | Convert to Quote | `S-09` | Yes (contact/venue/dates copied) | Clears card entry; switches track to B |
| `S-09` / `S-09R` | Inline Edit: Dates / Items (now under threshold) | `S-01` / `S-02` → `S-04M` | Yes | Offers switch to Track A *or* stay on Track B (e.g., for PO/Net terms) |
| `S-09Q` | Modify items / notes / withdraw | `S-09E` | Original request snapshotted | Creates revision log; alerts assigned rep; keeps status Pending |

*\*Security note: Sensitive card PAN/CVV is never persisted across full reloads or track switches; only non-sensitive selections or saved-card token references persist.*

---

## 3. Screen-by-Screen Wireframe Inventory

### Shared Persistent Regions (Appear Across Checkout Screens)

#### `C-01` — Persistent Order / Quote Summary
- **Role**: Always-visible side rail (wide viewport) or collapsible summary bar/drawer (narrow viewport) on `S-02` through `S-07` and `S-09` through `S-09R`.
- **Content blocks**:
  1. Rental window readout (Pickup/Delivery → Return, billable days count) + `Edit dates` link → `S-02` (triggers `S-04M` if eligibility flips).
  2. Fulfillment summary (Will-Call branch name or Venue city/ZIP) + `Edit` link.
  3. Line-item list: item name, qty, unit day/week rate, status badge (`In stock`, `Low stock`, `Call for availability`, `Over cap`).
  4. Threshold meter / routing indicator: plain-language status (e.g., "Within instant-book limits" or "Multi-week quote required: [reason]").
  5. Financial summary:
     - **Track A**: Rental subtotal, Damage Waiver (if selected), Delivery/Freight, Est. Tax (or "$0.00 — Tax-exempt pending/verified"), **Due / Charged subtotal**, **Refundable Security Deposit Hold** (clearly separated, labeled *Authorized hold — not a charge*).
     - **Track B**: Estimated subtotal for priced items + "Custom pricing" for `Call for availability` items + "Deposit / Terms confirmed on quote."
  6. Escape link: "Need PO / Net terms or a custom quote? Switch to quote request" (Track A only → `S-04M` → `S-09`).
- **Actions**: Expand/collapse line items; `Edit cart` → `S-01`; `Edit dates` → `S-02`; optional `Switch to Quote` → `S-04M`.

#### `C-02` — Branch-Aware Checkout Progress Stepper
- **Role**: Orientation and clickable back-navigation across completed steps.
- **Step labels**:
  - **Before routing (`S-01`–`S-04`)**: `1. Cart` → `2. Dates & Delivery` → `3. Checkout Path` → `...` (future steps labeled "Details & Payment / Quote").
  - **Track A (`S-05`–`S-08`)**: `1. Cart` → `2. Dates & Fulfillment` → `3. Contact & Compliance` → `4. Payment & Hold` → `5. Review & Confirm`.
  - **Track B (`S-09`–`S-09Q`)**: `1. Cart` → `2. Dates & Fulfillment` → `3. Quote Details` → `4. Review & Submit`.
- **Behavior**: Completed steps are clickable back links; future steps are disabled; current step is announced clearly. If a user jumps back from `S-07` to `S-02` and triggers a Track B re-route, stepper updates after `S-04M` confirmation.

---

### Shared Funnel Screens (`S-01` – `S-04M`)

#### `S-01` — Cart Review (Populated)
- **Track / Type**: Shared | Entry step
- **Trigger**: Cart icon, "Add to Rental" drawer CTA, re-ordering past rental, or back link from checkout.
- **Purpose**: Confirm equipment mix, quantities, and accessories before locking dates; preview early flags (`Call for availability`, high-value notice).
- **Content blocks (top → bottom)**:
  1. Page heading + item count + optional `Save cart as draft` / `Share cart link` (B2B team approval).
  2. Notice banner (conditional): triggers if cart already contains `Call for availability` items or exceeds value/qty threshold ("This order will route to a custom quote after you pick dates").
  3. Equipment table/list grouped by category or pack: thumbnail placeholder label, SKU/model, badge (`Standard` / `Call for availability`), qty stepper, daily/weekly rate *or* `Quote required`, optional accessories/consumables disclosure (cables, gaff tape, spare batteries), `Save for later`, `Remove`.
  4. Compatibility/bundle helper (optional): flags missing essentials (e.g., wireless mic pack missing antenna kit) without blocking checkout.
  5. Saved-for-later / Split-hold tray (items previously parked when splitting a mixed cart).
  6. Order estimate summary: rough estimate note ("Exact rental pricing, multi-week discounts, delivery, and deposit hold calculate after dates are selected"), promo/account discount code input.
- **Fields / Controls**: Quantity steppers (`min 1`; `0` triggers remove with Undo), accessory checkboxes, optional PO/project nickname tag, promo code field.
- **Primary / Secondary Actions**:
  - Primary: `Select Dates & Fulfillment` → `S-02`
  - Secondary: `Continue Browsing`, `Request Quote Directly` → `S-02` (pre-flagged manual quote mode), `Remove` (if last item → `S-01E` with **Undo** banner restoring previous item).
- **Back / Edit & State**: Preserves saved cart; qty edits inline update threshold banner immediately.
- **Conditional States**: Quantity > warehouse max fleet shows inline hint ("Max [N] available — reduce or request quote for sub-rental"). Unsaved/stale catalog item warning (e.g., discontinued SKU prompts swap/remove before continuing).

#### `S-01E` — Empty Cart *(Non-Happy State)*
- **Track / Type**: Shared | Non-happy / Recovery
- **Trigger**: User opens cart/checkout with 0 items, removes last item in `S-01`, session clears after cart expiry, or follows a broken/cleared cart link.
- **Purpose**: Avoid a dead end; confirm whether cart was emptied intentionally or expired, and provide fast re-entry paths for B2B buyers.
- **Content blocks**:
  1. Contextual state header: "Your rental cart is empty" (or "Your session cart timed out — items returned to stock" if expired).
  2. Transient **Undo** control (only when reached by removing the last item in the current session): `Restore [Item Name]`.
  3. Recovery shortcuts: browse top AV categories (Audio, Video/LED, Lighting, Cameras, Rigging/Power), `Start from a past rental / template` (signed-in only), `View open quote requests` → `S-09Q` (if user has pending quotes — prevents confusion when someone thinks a submitted quote vanished from their cart!).
  4. Support contact line: "Need help building a gear list? Request a custom quote" → `S-09` (empty-cart advisory quote path with free-text gear list, optional).
- **Primary / Secondary Actions**:
  - Primary: `Browse Equipment` → Catalog
  - Secondary: `Undo Remove` → `S-01`; `View Pending Quotes` → `S-09Q`; `Request Custom Gear List` → `S-09`
- **Back / Edit & State**: No checkout draft created; prevents direct URL access to `S-02`–`S-07` (redirects here with inline message).

#### `S-02` — Rental Dates & Fulfillment Setup
- **Track / Type**: Shared | Step 2
- **Trigger**: `S-01` primary CTA, or `Edit dates / fulfillment` from `S-03U`, `S-04`, `C-01`, `S-07`, `S-09R`.
- **Purpose**: Capture exact operational rental schedule and how gear reaches the site so live inventory, delivery fees, and instant-book duration limits can be evaluated.
- **Content blocks**:
  1. Persistent `C-02` stepper + `C-01` summary rail.
  2. **Schedule selector**:
     - Pickup / Delivery Date + Time Window (or standard warehouse hours).
     - Optional **Show / Shoot Date(s)** vs. **Prep / Load-in** note (clarifies billing window vs. event day).
     - Return Date + Time Window.
     - Computed summary readout: total calendar days, billable rental days/weeks (e.g., 3-day week pricing rule explained plainly), and whether duration exceeds instant-book threshold (`≤ [N] days` vs. `Multi-week quote required`).
  3. **Fulfillment method** (mutually exclusive):
     - **Warehouse Will-Call Pickup** — location selector (branch hours, dock/loading access note, authorized pickup person note).
     - **Local Delivery / Pickup** — venue ZIP/address check (service area eligibility, load-in dock/elevator/stairs access checkboxes, time-window sensitivity).
     - **Regional / Freight Shipping** (auto-suggested if outside local radius; flags quote review if heavy/oversized).
  4. **Multi-site / Split-date indicator** (optional checkbox): "Items need different dates or venues" → flags order for Track B quote (`S-09`).
- **Fields / Controls**: Start date/time, End date/time (validates end > start, minimum lead time for prep/testing), Fulfillment radio, Branch selector OR Venue address/ZIP + access flags (loading dock, freight elevator, stairs only, parking restrictions), "Multi-site / staggered dates" toggle.
- **Primary / Secondary Actions**:
  - Primary: `Check Availability & Continue` → `S-03`
  - Secondary: `Back to Cart` → `S-01`
- **Back / Edit & State**: Retains previously entered venue/contact/PO info even if dates change. If returning from `S-07` or `S-09R`, shows a subtle reminder banner ("Updating dates or fulfillment will re-check stock and routing").
- **Conditional States**:
  - Same-day / urgent lead time (< warehouse prep cutoff): warns rush pickup unavailable online; offers next available slot or Track B call/quote.
  - Warehouse closed on selected pickup/return date (holiday/Sunday): blocks invalid selection inline and offers nearest open business day.
  - Out-of-service-area ZIP for local delivery: disables local delivery option, offers Will-Call or Freight Quote.

#### `S-03` — Availability & Routing Check *(System / Transitional Gate)*
- **Track / Type**: Shared | System evaluation (brief inline processing state; not normally lingered on)
- **Trigger**: Submitting `S-02`, applying a fix on `S-03U`, or re-verifying after `S-07X` hold expiry.
- **Purpose**: Atomically check warehouse inventory across selected dates (incl. QC/turnaround buffer), create a temporary soft hold for instant-bookable items (e.g., `[15 min]` TTL — only if Track A eligible), calculate exact rental + deposit hold amounts, and run routing priority rules.
- **Content blocks**: Minimal progress status line ("Checking real-time inventory, turnaround buffer, and pricing for [Date Range]...").
- **Automated Routing Outcomes**:
  - Shortfall on any instant-bookable item → `S-03U`
  - Exceeds threshold, contains `Call for availability`, mixed cart, or multi-site/freight flag → `S-04`
  - Clean instant-book pass → `S-05` (no extra interstitial screen)
  - API / inventory timeout → inline retry error card on `S-02` with "Retry check" and fallback "Submit as Quote Request instead" → `S-09` (never falsely reports "Available" or "Sold Out").

#### `S-03U` — Dates Unavailable / Partial Shortfall *(Non-Happy State)*
- **Track / Type**: Shared | Non-happy / Recovery
- **Trigger**: `S-03` detects zero availability, partial quantity shortfall, turnaround buffer collision, or date blackout on one or more instant-bookable items.
- **Purpose**: Keep the booking alive by clearly showing *which* items conflict, *why* (sold out vs. partial qty vs. maintenance/prep buffer), and offering fast one-click recoveries.
- **Content blocks**:
  1. Summary alert banner: count of conflicting items + selected date window + reassurance ("Nothing has been charged and your entered info is saved").
  2. **Conflict breakdown list** (one row per affected item):
     - Item name, requested qty, **available qty** (`0 of 2` or `1 of 4`), conflict reason (`Booked out`, `Insufficient qty`, `Warehouse QC buffer`, `Branch transfer unavailable`).
     - Per-item recovery options:
       - `Reduce qty to [available]` (when partial > 0)
       - `Swap to equivalent in-stock item` (expandable 1–3 comparable gear specs, price delta noted)
       - `Remove item` (returns to stock check; warns if removing last item → `S-01E`)
  3. **Alternative dates matrix** (for full-cart match): 2–3 nearest fully available windows matching requested duration (e.g., shifted ±1–3 days), showing delta from requested dates.
  4. **Other fulfillment branch option** (when available at a sibling Northstar warehouse): "Available for Will-Call in [Branch B]" or "Transfer available with quote."
  5. **Sub-rental / Quote escalation panel**: explains that Northstar may source shortfall via partner sub-rental network via custom quote (`S-09`).
- **Primary / Secondary Actions**:
  - Contextual Primary: `Update & Re-Check Availability` (after qty/swap/alt-date choice) → `S-03`
  - Secondary: `Change Dates Manually` → `S-02`; `Request Quote / Sub-Rental Check` → `S-09` (transfers entire cart including shortfall items); `Keep Available Items Only` (removes 0-qty items → `S-03` or `S-01`); `Back to Cart` → `S-01`
- **Back / Edit & State**: Preserves original draft; `Alt date` preview does not overwrite draft until clicked and confirmed.

#### `S-04` — Checkout Routing Gate (Quote Trigger / Split-Cart Decision)
- **Track / Type**: Shared | Decision Branch (shown **only** when Track B rules trigger or cart is mixed; skipped on clean Track A passes)
- **Trigger**: `S-03` detects threshold exceeded, `Call for availability` item(s), mixed cart, multi-site/freight flag, or user requested quote/PO.
- **Purpose**: Transparently explain *why* the order cannot book instantly and let the buyer choose the right path (single combined quote, split mixed cart, or trim order to fit instant book).
- **Content blocks**:
  1. Clear headline reflecting the exact trigger(s): e.g., "Custom quote required for this order" or "Split or quote: 2 items need availability check."
  2. **Trigger checklist** (shows every rule that fired, not just the first):
     - Duration exceeds instant-book cap (`[X] days` selected vs. `[N]-day` instant-book max).
     - Order / replacement value exceeds instant-book cap (`[$Y]` vs. `[$X]` max).
     - Bulk quantity cap exceeded on `[Item]`.
     - Contains `[K]` item(s) marked `Call for availability` (listed explicitly).
     - Custom flag selected (Multi-site delivery / Freight / PO-Net terms).
  3. **Decision option cards** (only relevant options rendered):
     - **Option 1 — Request One Combined Quote (Recommended for mixed/multi-week)**: keeps all items on one schedule, one quote, potential multi-week/package discount, zero card hold today. Shows typical response SLA (`[e.g., within 1 business day / 4 business hours]`).
     - **Option 2 — Split Cart & Instant Book Standard Items** *(shown only for Mixed Cart where standard portion is in stock & within threshold)*: lists *Instant-Book Now* items (with rental + deposit hold preview) vs. *Queued for Quote* items (saved to a separate quote draft so buyer can submit right after or from `S-08`).
     - **Option 3 — Edit Order to Qualify for Instant Book** *(shown only when no `Call for availability` items remain OR buyer wants to remove them)*: links to `S-02` (shorten dates) or `S-01` (reduce qty / remove flagged items).
- **Primary / Secondary Actions**:
  - Primary (varies by selected option): `Continue to Quote Request` → `S-09` OR `Instant Book Standard Items` → `S-05` (with queued items banner on `S-08`)
  - Secondary: `Edit Dates` → `S-02`; `Edit Cart` → `S-01`
- **Back / Edit & State**: If user picks Option 2 (Split), queued `Call for availability` items are stored in a separate `SavedQuoteQueue` — never silently deleted.

#### `S-04M` — Track Switch / Re-Route Confirmation *(Modal)*
- **Track / Type**: Shared | Interstitial confirmation
- **Trigger**: Mid-checkout edit (e.g., shortening a 21-day rental to 5 days on `S-09R`, lengthening a 4-day rental to 18 days on `S-07`, adding a `Call for availability` item, or clicking "Need a quote / PO instead?").
- **Purpose**: Prevent silent loss of context or unexpected payment/quote expectations when switching tracks.
- **Content blocks**:
  1. Explanation of trigger ("Changing dates from 5 days to 18 days moves this order to a Custom Multi-Week Quote" — OR — "This order now qualifies for Instant Book with a card deposit hold").
  2. What changes vs. what stays saved (table/bullets: "Kept: Dates, items, contact, company, venue, COI" / "Removed or cleared: Unsubmitted card fields / Quote-only rigging note [if switching B → A]").
  3. If switching **B → A** manually triggered by shortening dates: offers option to **stay on Track B** anyway (e.g., if buyer still needs PO/Net terms).
- **Primary / Secondary Actions**:
  - Primary: `Switch to [Quote Request / Instant Book]` → `S-09` or `S-05` (after `S-03` check)
  - Secondary: `Keep Current Track & Revert Edit` (restores prior dates/items) OR `Stay on Quote Request` (for B → A edits)

---

### Track A — Instant Book Screens (`S-05` – `S-08`)

#### `S-05` — Contact, Company, Venue & Compliance *(Track A)*
- **Track / Type**: Track A | Step 3 of 5
- **Trigger**: `S-03` clean instant-book pass, or `S-04` split-standard selection.
- **Purpose**: Capture B2B identity, on-site operational contact, equipment insurance/waiver choice, and tax-exempt status before payment.
- **Content blocks**:
  1. `C-02` stepper + `C-01` summary rail (showing soft-hold countdown timer if soft hold is active, e.g., "Items held for [MM:SS]").
  2. **Account / Express Fill bar**: "Sign in for saved venues, cards, COI on file, and tax-exempt status" *or* continue as Guest / New Business.
  3. **Company & Primary Contact**: Company / Production legal name, Contact name, Business email (order/COI receipts), Mobile phone (day-of pickup/delivery alerts), Optional Project / PO Reference label (note: label only; Net-30 invoicing requires Track B quote).
  4. **On-Site / Authorized Pickup Contact** (if Will-Call: name matching photo ID; if Delivery: on-site receiver + phone + "Same as primary" toggle).
  5. **Equipment Protection / Insurance (Required choice)**:
     - **Option A — Damage Waiver** (adds calculated % fee to rental subtotal; updates `C-01` live; displays key exclusions summary).
     - **Option B — Certificate of Insurance (COI)** (upload PDF now OR "Upload after booking before dispatch" — clearly labeled with dispatch cutoff deadline and minimum coverage requirements / Northstar loss-payee wording).
  6. **Tax Exemption (Optional toggle)**: "This production/organization is tax-exempt" → select cert on file OR upload exemption certificate (notes provisional review rule: hold/charge may adjust pending verification).
- **Fields / Controls**: Legal company name (req), Contact name (req), Email (req), Phone (req), PO/Project label (opt), On-site/pickup toggle + name/phone (req if different), Protection radio (req), COI file upload / defer checkbox, Tax-exempt checkbox + cert upload + cert state/ID.
- **Primary / Secondary Actions**:
  - Primary: `Continue to Payment & Deposit Hold` → `S-06`
  - Secondary: `Back to Dates & Fulfillment` → `S-02`; `Need PO / Net Terms? Request Quote` → `S-04M`
- **Back / Edit & State**: Inline validation on blur/submit; uploaded COI/tax-exempt files persist if user steps back to `S-02` or forward/back from `S-06`.
- **Conditional States**:
  - Expired COI on file: displays hard warning; forces re-upload, defer-before-dispatch, or Damage Waiver.
  - Upload error (wrong file type/size > limit): inline error; does not clear rest of form.

#### `S-06` — Payment Method & Deposit Hold Terms *(Track A)*
- **Track / Type**: Track A | Step 4 of 5 *(Entry/Tokenization Only — No Hold Placed Here)*
- **Trigger**: `S-05` primary CTA, `S-07` "Edit Payment", `S-06D` "Try Another Card", or `S-10` "Accept Quote & Pay Deposit Hold".
- **Purpose**: Collect/select a credit card, explain the **exact difference between the rental charge and refundable deposit hold**, and confirm billing details before final review.
- **Content blocks**:
  1. `C-02` stepper + `C-01` summary rail + active soft-hold timer (if Track A).
  2. **Charge vs. Deposit Hold Explainer** (prominent, plain-language table):
     - **Rental & Fees Total**: `[$A]` (rental + waiver + delivery + tax) — *charged per booking policy (at confirmation or pickup)*.
     - **Refundable Security Deposit Hold**: `[$B]` — *temporary pre-authorization hold on credit limit, NOT a charge; released within [N] business days after return inspection*.
     - **Total Available Credit Needed Today**: `[$A + $B]` (explicitly warns buyers using corporate cards with tight daily/single-transaction limits!).
  3. **Payment Method Selector**:
     - Saved corporate card(s) (signed-in accounts, last 4 + expiry + default badge) OR `New credit card`.
     - Card form: Cardholder name (matches ID/company), Card number, Expiry, CVC, Billing address/ZIP (toggle: "Same as company address").
     - Note explaining debit cards / prepaid cards are discouraged or blocked for holds (if policy restricts them, states why clearly).
  4. **Cardholder Verification Notice**: states whether cardholder name/ID is required at Will-Call pickup (or credit card auth form requirement for third-party payers).
  5. *(Track B → `S-10` conversion variant)*: banner showing Locked Quote ID, quote expiration date, and bypassed instant-book threshold note.
- **Fields / Controls**: Payment method radio, Cardholder name (req), Card number/exp/CVC (req, tokenized), Billing ZIP/address (req).
- **Primary / Secondary Actions**:
  - Primary: `Review Booking` → `S-07`
  - Secondary: `Back to Contact & Compliance` → `S-05`; `Need ACH / Invoice / PO instead? Request Quote` → `S-04M` → `S-09`
- **Back / Edit & State**: If returning from `S-06D`, displays a contextual banner at top ("Previous card ending in [XXXX] was declined — enter a different card below; your booking details are saved").
- **Conditional States**:
  - Corporate/debit card BIN warning (if debit detected and policy prefers credit): warns that bank holds may lock cash funds for longer.
  - Expired saved card: flags inline and prompts update or alternate card.
  - Inline Luhn/expiry/ZIP errors keep user on `S-06`.

#### `S-07` — Review & Confirm Instant Booking *(Track A)*
- **Track / Type**: Track A | Step 5 of 5
- **Trigger**: `S-06` primary CTA, or `S-07X` after successful inventory re-check.
- **Purpose**: Final pre-authorization checkpoint showing every operational, legal, and financial detail before placing a hold on the customer's card.
- **Content blocks**:
  1. `C-02` stepper + soft-hold countdown timer (shows urgency gently without dark patterns; warns hold auto-releases at `00:00`).
  2. **Read-only summary cards — each with its own inline `Edit` link**:
     - Equipment & Quantities (`Edit` → `S-01`)
     - Dates, Times & Fulfillment / Venue Access (`Edit` → `S-02`)
     - Contact, On-Site/Pickup Person, Protection (COI / Damage Waiver) & Tax-Exempt (`Edit` → `S-05`)
     - Payment Card (masked last 4 + Billing ZIP) (`Edit` → `S-06`)
  3. **Final Financial Breakdown**: Rental subtotal, Waiver, Delivery/Freight, Tax, **Rental Total**, **Refundable Deposit Hold**, **Total Credit Limit Required Today**.
  4. **Agreement Checkboxes** (required before button enables):
     - Rental Terms & Conditions + Cancellation/No-Show window summary (e.g., free cancel until `[X hrs]` before pickup).
     - Deposit Hold Authorization consent (authorizing `[$B]` hold + acknowledging late-return/damage fee terms).
     - Conditional: COI deadline acknowledgment (if deferred on `S-05`: "I understand gear cannot be dispatched without an approved COI or Damage Waiver").
- **Fields / Controls**: 2–3 explicit legal/hold consent checkboxes.
- **Primary / Secondary Actions**:
  - Primary: `Authorize [$A+$B] Hold & Confirm Booking` → checks soft-hold TTL: valid → `S-06P`; expired → `S-07X`.
  - Secondary: `Back to Payment` → `S-06`; per-section `Edit` links.
- **Back / Edit & State**: Editing `S-01` or `S-02` triggers `S-03` re-check (and `S-04M` if eligibility flips). Soft-hold timer refreshes/pauses properly during inline edit where allowed.

#### `S-06P` — Processing, 3DS Challenge & Timeout Guard *(System / Edge State)*
- **Track / Type**: Track A | Transitional / Edge
- **Trigger**: Submit click on `S-07` (with valid soft hold).
- **Purpose**: Execute deposit hold safely with duplicate-charge protection, handle bank 3D Secure / SCA challenges, and handle gateway timeouts cleanly.
- **Content blocks / Sub-states**:
  1. **Standard Processing**: Locks submit button ("Authorizing deposit hold & confirming reservation — do not refresh or press Back"), generates idempotency key.
  2. **3DS / SCA Verification**: Bank challenge container/redirect prompt; canceling returns to `S-06D` (verification cancelled variant) without charging.
  3. **Gateway Timeout / Indeterminate Result**: Displays attempt reference ID, explicit message ("We haven't confirmed whether your bank approved the hold yet — do not submit a second order"), `Check Reservation Status` polling action, and priority support phone/email.
- **Outcomes**: Approved → `S-08`; Declined / 3DS failed → `S-06D`; Timeout stays safely isolated until resolved.

#### `S-06D` — Deposit Hold Declined *(Non-Happy State)*
- **Track / Type**: Track A | Non-happy / Recovery
- **Trigger**: Card issuer declines rental charge or security deposit hold, 3DS fails, AVS/ZIP mismatch, insufficient credit limit for combined `Rental + Hold`, or suspected fraud flag.
- **Purpose**: Explain *why* the hold likely failed without leaking sensitive issuer details, protect the buyer's form progress, and provide clear paths to finish booking.
- **Content blocks**:
  1. Clear failure header: "We couldn't authorize the deposit hold on card ending in [XXXX]" + reassurance ("Your booking has NOT been placed, and your entered info is saved").
  2. **Specific plain-language reason + tip** (mapped from decline code):
     - *Insufficient credit limit*: highlights exact combined amount needed (`[$A + $B]`, not just rental fee `[$A]`).
     - *Bank security / corporate limit block*: suggests notifying card issuer or using another card.
     - *Billing ZIP / CVC / Expiry mismatch*: directs to verify card billing details.
     - *3DS verification cancelled/failed*: offers retry.
     - *Generic issuer decline*: neutral message + retry/alternate option.
  3. **Soft-hold grace notice**: shows remaining time left on reserved inventory (`[MM:SS] left` — or notifies if hold expired and offers quick re-check).
  4. **Recovery Action Cards**:
     - `Try a Different Card / Fix Details` → `S-06` (preserves all non-card draft data; pre-focuses card form).
     - `Reduce Order to Lower Deposit Hold` → `S-01` (or shorten dates → `S-02`; explains lower hold threshold; re-runs `S-03`/`S-04`).
     - `Convert to Quote (Request Invoice, ACH, or PO)` → `S-09` (transfers entire cart, dates, contact, venue, COI seamlessly — no card required today).
- **Primary / Secondary Actions**:
  - Primary: `Try a Different Card` → `S-06`
  - Secondary: `Convert to Quote` → `S-09`; `Edit Cart / Dates` → `S-01` / `S-02`; `Contact Rental Desk` (with Attempt Reference ID)
- **Back / Edit & State**: Retries increment attempt counter; after `[N]` consecutive declines (fraud-rate guard), hides quick-retry card button temporarily and highlights `Convert to Quote` + phone desk.

#### `S-07X` — Inventory Hold Expired *(Edge State)*
- **Track / Type**: Track A | Edge / Recovery
- **Trigger**: User idles on `S-05`–`S-07` past the soft-hold TTL (e.g., `[15 min]`) and clicks `Authorize Hold & Confirm`.
- **Purpose**: Prevent overbooking while giving the buyer a seamless one-click re-check.
- **Content blocks**: Header ("Your temporary hold expired"), automatic/one-click `Re-Check Availability` trigger → `S-03`:
  - If all items remain available: refreshes soft hold, notes any price change if applicable, and returns straight to `S-07` (nothing lost).
  - If any item was claimed in the meantime: transitions cleanly to `S-03U` showing the specific conflict.

#### `S-08` — Instant Booking Confirmed *(Track A Terminal Happy State)*
- **Track / Type**: Track A | Terminal Happy *(also serves as terminal view for `S-10` PO-confirmed quote conversion)*
- **Trigger**: `S-06P` approved, OR `S-10` accepted via approved PO/Net terms.
- **Purpose**: Deliver confirmation proof, clear operational next steps (pickup/delivery, ID/COI checklist), and deposit hold expectations.
- **Content blocks**:
  1. Confirmation header + Reservation Number (`#NGR-XXXXX`) + email receipt sent notice + `Download PDF / Print Summary` + `Add to Calendar`.
  2. **Financial Receipt**: Rental total, Payment status, and (Track A only) **Refundable Security Deposit Hold** status (`Authorized — pending release within [N] business days after return inspection`). *(PO variant shows PO #, Net terms, and "$0 card hold".)*
  3. **Dispatch / Pickup Checklist** (tailored to fulfillment & compliance state):
     - Will-Call: warehouse address, hours, dock instructions, bring valid photo ID (+ cardholder ID rule).
     - Delivery: confirmed window, venue contact, dock/access notes.
     - **Action Required Banner (conditional)**: if COI was deferred OR tax-exempt cert is pending review, shows clear upload link + deadline ("Upload COI by [Date/Time] to avoid pickup hold").
  4. **Queued Mixed-Cart Follow-up Banner (conditional)**: if buyer split a mixed cart on `S-04`, shows `Submit Your Quote for Remaining [K] Item(s)` → `S-09` (pre-populated with queued items & matching event dates!).
  5. Order management links: `View / Manage Reservation` (modify dates/add gear subject to policy, cancel window), `Start Another Rental`.
- **Back / Edit & State**: Browser Back from `S-08` must NOT re-submit `S-06P`; redirects to `S-08` receipt or empty cart / Account view.

---

### Track B — Custom Multi-Week Quote Screens (`S-09` – `S-10`)

#### `S-09` — Quote Details, Schedule & Project Scope *(Track B)*
- **Track / Type**: Track B | Step 3 of 4
- **Trigger**: `S-04` (threshold / `Call for availability` / combined mixed cart), `S-03U` escalation, `S-06D` fallback, `S-08` queued mixed-cart follow-up, `S-01E` advisory custom list, or `C-01` manual quote switch.
- **Purpose**: Gather everything an account rep and ops team need to price a multi-week or complex rental accurately *on the first reply* (avoiding slow back-and-forth emails).
- **Content blocks**:
  1. `C-02` stepper (Track B mode) + `C-01` summary rail (note: **no deposit hold / no card required**).
  2. Context banner (conditional, shows source trigger): e.g., "Escalated from date conflict — our team will check partner sub-rental stock," or "Transferred from declined card — request ACH/PO options below."
  3. **Account / Sign-in bar** (same prefill behavior as `S-05`).
  4. **Company & Requester Contact**: Company name, Contact name, Email, Phone, Billing/Accounts Payable email (optional, for PO/invoice quotes).
  5. **Project & Multi-Week Schedule Context**:
     - Project / Production / Event name & type (corporate event, tour, broadcast, film, long-term install).
     - Multi-week / staggered schedule notes (optional free text: load-in, rehearsal, dark weeks, strike, possible extension).
     - Flexible dates toggle ("My dates are flexible ± [N] days — show lowest-cost options").
  6. **Site, Freight & Crew Requirements** (progressive disclosure based on fulfillment/complexity):
     - Delivery / Venue notes (multi-site? load-in dock/parking? liftgate needed? after-hours access?).
     - Technical services checkboxes: Delivery & Setup, On-site Tech / Operator, Rigging / Power Distro review, Pre-prep/rack build.
  7. **Payment & Compliance Preferences**:
     - Preferred payment method: Credit Card (upon approval), Corporate PO / Net-30 (subject to credit check), ACH / Wire.
     - Protection preference: COI (upload optional now), Damage Waiver, or Discuss on quote.
     - Tax-exempt status toggle + optional cert upload.
     - Target budget / approval deadline (optional: "Need quote back by [Date] for production sign-off").
  8. **Additional / Missing Gear Notes** (free text or CSV/PDF gear list upload — handles `Call for availability` details and `S-01E` empty-cart requests).
- **Fields / Controls**: Company (req), Name (req), Email (req), Phone (req), Project/event name (req), Payment preference radio (req), Schedule/site/crew/notes (opt), Attachments (COI, tax cert, gear list / stage plot — opt).
- **Primary / Secondary Actions**:
  - Primary: `Review Quote Request` → `S-09R`
  - Secondary: `Back to Routing Options` → `S-04` (if came from `S-04`) or `Back to Dates` → `S-02`; `Edit Cart` → `S-01`.
- **Back / Edit & State**: Preserves all uploaded files & notes across edits. Shortening dates/removing flagged items via `S-01`/`S-02` triggers `S-04M` if order now fits Track A.

#### `S-09R` — Review & Submit Quote Request *(Track B)*
- **Track / Type**: Track B | Step 4 of 4
- **Trigger**: `S-09` primary CTA.
- **Purpose**: Let buyer verify all equipment, multi-week schedule, and technical notes before submitting, and set crisp expectations that **submitting a quote request does NOT reserve inventory or hold a card**.
- **Content blocks**:
  1. `C-02` stepper + disclaimer banner ("No payment or deposit hold today. Equipment is NOT reserved until your quote is approved and accepted.").
  2. **Read-only summary cards — each with inline `Edit` link**:
     - Equipment list (flagging `Call for availability` & escalated shortfall items) (`Edit` → `S-01`)
     - Dates, Times & Fulfillment (`Edit` → `S-02` → triggers `S-04M` if now Instant-Book eligible)
     - Company, Project Scope, Tech/Crew Needs, Billing & Compliance Prefs, Attachments (`Edit` → `S-09`)
  3. **Expected SLA notice**: "Estimated reply: within [e.g., 4 business hours / 1 business day]; urgent productions may call [phone]."
- **Primary / Secondary Actions**:
  - Primary: `Submit Quote Request` → `S-09Q`
  - Secondary: `Back to Quote Details` → `S-09`; `Save Draft Without Submitting` (returns draft to Account/saved cart).

#### `S-09Q` — Quote Pending Review *(Non-Happy / Async Waiting State)*
- **Track / Type**: Track B | Dual-purpose: **Post-Submit Confirmation** AND **Return-Visit Status Portal** (reachable from emailed tracking link or Account → Quotes).
- **Trigger**: Submitting `S-09R`, returning from `S-09E` edit, replying to a `Needs Info` prompt from `S-10`, or reopening a pending quote URL.
- **Purpose**: Eliminate "did it go through?" uncertainty and prevent stalled deals by clearly communicating current review status, SLA, what Northstar is verifying, and self-serve ways to update or withdraw.
- **Content blocks**:
  1. **Status Banner**: Quote Request ID (`#Q-XXXXX`), Current State pill (`Received — Pending Review` | `In Review — Checking Availability` | `Sub-Rental Sourcing` | `Revision Requested`), Submitted timestamp, **Target Response SLA** countdown/window.
  2. **Status Stepper (async lifecycle)**: `Submitted` → `Team Reviewing` → `Quote Ready` → `Accepted & Booked`.
  3. **No-Hold Reminder**: "Inventory is not locked and no card has been charged/held. If your shoot date is urgent, call [phone] and reference `#Q-XXXXX`."
  4. **What We're Checking Checklist** (dynamic based on triggers): e.g., multi-week discounted rate, partner stock on `[Call item]`, freight/dock estimate, Net-30/credit verification.
  5. **Read-only Request Snapshot** (collapsible): items, dates, venue, attachments, notes, requester & AP contacts, assigned rep (once assigned: name/email/direct line).
  6. **Activity Log / Message Thread**: timestamps of submission, customer edits, rep messages, and file uploads.
  7. **Fallback Instant-Book Reminder (conditional)**: if any subset of items *is* urgently needed and in stock, offers "Need standard items locked right now?" → clone standard items to `S-01`.
- **Primary / Secondary Actions**:
  - Primary (non-terminal): `Request Changes / Add Notes or Files` → `S-09E`
  - Secondary: `Download Request Summary (PDF)`, `Copy Share Link` (for internal producer/AP forwarding), `Withdraw Request` → `S-09E` (confirm mode), `Start New Rental` → Catalog.
- **Conditional States**:
  - Overdue SLA: auto-updates banner ("Taking longer than usual — escalated to our desk; reply expected soon") + direct phone/email CTA.
  - Guest magic-link security: accessing via emailed link shows masked sensitive fields or prompts lightweight email verification.

#### `S-09E` — Edit / Add Info / Withdraw Pending Quote *(Back/Edit Drawer)*
- **Track / Type**: Track B | Recovery / Edit drawer triggered from `S-09Q` or `S-10` (Revision Requested).
- **Trigger**: `Request Changes`, `Add COI / Notes`, `Request Revision`, or `Withdraw Request`.
- **Purpose**: Allow buyers to adjust quantities, dates, files, or cancel a pending quote cleanly while keeping an audit trail for the sales rep.
- **Content blocks / Modes**:
  - **Add Note / Attachment Mode**: free-text message + file upload (COI, tax cert, revised stage plot).
  - **Request Line-Item / Date Change Mode**: structured diff fields (revised start/end dates, qty adjustments, add/remove notes) — submits as a *Change Request* rather than silently mutating a quote currently being priced.
  - **Withdraw Mode**: confirmation dialog + optional reason dropdown (project postponed, sourced elsewhere, budget change, duplicate request).
- **Primary / Secondary Actions**:
  - Submit Change / Note → appends to Activity Log, notifies assigned rep, returns to `S-09Q` (`Revision Requested` or `Pending Review`).
  - Confirm Withdraw → marks quote `Withdrawn` (read-only archive with `Clone to Cart` → `S-01`).
  - Cancel → returns to `S-09Q` / `S-10` with zero changes.

#### `S-10` — Quote Ready — Review, Approve & Convert *(Track B Resolution View)*
- **Track / Type**: Track B | Resolution & Handoff *(covers 4 post-review sub-states)*
- **Trigger**: Sales/ops sends email link or updates quote status in Account.
- **Purpose**: Close the loop cleanly from custom quote into a confirmed booking without forcing the customer to re-enter their order.
- **Sub-states & Content Blocks**:
  1. **Sub-state A — Quote Ready (Active)**:
     - Formal Quote ID, Valid-Until expiration date, assigned rep contact.
     - Priced line-item breakdown (multi-week discount line, sub-rental fees, freight/rigging/crew, waiver/COI requirement, tax/exemption status, security deposit hold amount *or* PO/Net terms approved).
     - Substitutions/changes highlighted against original request (so buyer immediately sees if a rep swapped a sold-out SKU).
     - Actions:
       - **If Card + Deposit Hold**: `Accept Quote & Enter Payment` → `S-06` (locked quote pricing, bypasses instant-book cap → `S-07` → `S-06P` → `S-08`).
       - **If Approved PO / Net Terms**: PO # input + PO document upload + signed terms acceptance → `Confirm Booking with PO` → `S-08` (PO variant).
       - Secondary: `Request Revision` → `S-09E` → `S-09Q`; `Decline Quote` (optional reason → closed, `Clone to Cart` available); `Download PDF / Forward for Approval`.
  2. **Sub-state B — Needs Info** (rep asked a clarifying question):
     - Highlighted question card (e.g., dock height, indoor/outdoor, alternate model ok?) + reply box / file upload → submitting transitions back to `S-09Q`.
  3. **Sub-state C — Quote Expired** (past Valid-Until date):
     - Shows expired pricing as read-only (cannot accept stale price); CTA `Request Refreshed Quote` → `S-09Q` (clones line items & scope) or `Start New Cart` → `S-01`.
  4. **Sub-state D — Declined / Unavailable (Unable to Fulfill)**:
     - Reason note from rep (e.g., zero sub-rental stock across network), optional suggested alternatives, CTA `Modify Dates & Re-Request` → `S-09` or `Clone to Cart` → `S-01`.

---

## 4. Non-Happy & Edge-Case Recovery Matrix

| State / ID | Trigger | Cart & Form Preserved? | Customer Recovery Paths | Prevents What Failure? |
|---|---|---|---|---|
| **Empty Cart (`S-01E`)** | 0 items, removed last item, expired cart | Undo restores last removed item | Browse, Undo, Open Pending Quotes, Custom Gear List (`S-09`) | Dead-end URL; thinking a submitted quote vanished |
| **Dates Unavailable (`S-03U`)** | Zero stock, partial qty, QC buffer, blackout | Yes | Reduce qty, Swap SKU, Alt dates, Other branch, Remove, Escalate to Quote (`S-09`) | Losing the whole order over one conflicted SKU |
| **Mid-Checkout Re-Route (`S-04M`)** | Edit flips Track A ↔ B | Yes (except sensitive card PAN) | Confirm switch OR revert edit (OR stay on B if PO needed) | Silent track flips or surprise payment/quote rules |
| **Inventory Hold Expired (`S-07X`)** | Soft-hold TTL elapsed before `S-07` submit | Yes | One-click re-check `S-03` → `S-07` or `S-03U` | Double-booking limited gear |
| **Processing / Timeout (`S-06P`)** | 3DS challenge or gateway timeout | Yes (locked submit) | Complete 3DS, poll status with attempt ID, call desk | Duplicate holds on corporate card limit |
| **Deposit Hold Declined (`S-06D`)** | Issuer decline, limit too low for `A+B`, AVS/exp | Yes (all non-card data) | Try another card (`S-06`), Trim order (`S-01`/`S-02`), Convert to Quote (`S-09`) | Losing high-value booking on first corporate card block |
| **Quote Pending Review (`S-09Q`)** | Async ops/sales review after `S-09R` | Yes (read-only snapshot + revision log) | Add notes/COI, Request change/withdraw (`S-09E`), Clone urgent standard items, Call desk | Silent black-hole waiting or duplicate quote submissions |
| **Quote Expired / Needs Info (`S-10`)** | Rep question or past Valid-Until | Yes | Reply (`→ S-09Q`), Request Re-Quote (`→ S-09Q`), Clone to Cart (`S-01`) | Accepting stale pricing or stalled email chains |
| **Deferred / Expired COI (`S-05`/`S-08`)** | Missing/expired cert | Yes | Upload now, pick Damage Waiver, or upload before dispatch cutoff | Blocking conversion at checkout while protecting dispatch risk |

---

## 5. Open Policy Decisions to Finalize Before High-Fidelity Design

1. **Instant-book thresholds**: Exact max duration (e.g., 13 vs. 14 days), max rental subtotal, max replacement-value cap, and per-SKU bulk quantity cap.
2. **Rental charge vs. deposit hold timing**: Charge rental fee immediately at `S-06P` + separate deposit hold, OR single combined pre-auth captured at pickup/dispatch (impacts `S-06`/`S-07`/`S-08` wording and release timeline).
3. **Soft-hold TTL duration**: How long Track A reserves stock during checkout (e.g., 15 min) and whether it extends once on `S-06D` card retry.
4. **Debit/prepaid card policy**: Soft warning vs. hard block for security deposit holds.
5. **COI enforcement**: Allowed to book on `S-08` with upload deadline prior to pickup/dispatch vs. hard block at `S-05` if Damage Waiver is declined.
6. **Quote expiry & auto-reminders**: Default Valid-Until window (e.g., 5–7 business days) and whether automated reminders link straight to `S-10` vs. Account portal.
7. **Mixed-cart split shipping**: Confirm whether splitting on `S-04` charges separate delivery fees for Track A vs. the queued Track B quote so expectations are accurate upfront.
