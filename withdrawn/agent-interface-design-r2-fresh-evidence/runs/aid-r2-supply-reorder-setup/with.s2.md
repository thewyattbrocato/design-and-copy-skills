# CrateKeep restock helper: setup and first week

**Assumptions:** CrateKeep has vendor catalogs, PO history, delivery receiving and on-hand counts that may be stale. A sent PO spends real money and may not be cancellable. All numbers below are starting values to test.

**The promise, shown first:** "I'll build your restock orders from approved vendors and items, within your limits. I won't add vendors, accept substitutes or go over a limit."

## 1. Setup

Start from a draft based on their PO history, so the manager corrects it instead of filling in blank forms.

### Step 1: How much freedom?

| Choice | What happens | Default |
|---|---|---|
| **Suggest** | Builds a list. You create and send the PO. | |
| **Draft and wait** | Builds the PO. You tap Send. | Everyone starts here |
| **Order routine items** | Sends in-limit orders after a review window. Exceptions wait for you. | Chosen now, unlocked later |

A manager can pick the third as their goal, but it doesn't switch on during setup. It can also differ by vendor: cups may be ready to automate before milk.

### Step 2: What may it buy?

"Here's what you've ordered regularly. Uncheck anything I should leave alone."

Each item row shows vendor, exact product and pack size, reorder point, order-up-to level, maximum quantity per order, and shelf life for perishables. New and one-off items are off.

### Step 3: Hard limits

- **Spend:** per order, per vendor per week, and total per week. The manager enters each; history is shown beside the field but not pre-filled.
- **Frequency:** one PO per vendor per delivery window.
- **Price:** ask if a unit price rose more than 5%, or is unknown.
- **What counts:** manual POs, open orders, fees and tax all count against weekly limits.

The helper never splits an order to fit under a limit, pads one to reach a vendor minimum, or converts pack sizes by guesswork. It asks instead.

### Step 4: Timing and people

- Delivery days, order cutoffs and closed dates for each vendor
- Weeks that need a person (holidays, catering, events)
- Who approves, who is backup, and how each is reached
- A review window before automatic sends, such as 4 hours, ending before the vendor cutoff and within hours the manager chooses

## 2. Preview before anything is live

Label every screen **"Preview: nothing will be sent."** Show three things.

**What it would order today**

> **Dairy vendor · for Tuesday delivery**
> Whole milk: 6 cases. *2 on hand, 0 on the way, expected use 7, keep 1 spare. Counted yesterday.*
> Butter: none. *Enough on hand through the next delivery.*
> Estimated total: $[amount] of your $[limit] order limit

**Replay of the last four weeks.** Put its orders beside what the manager actually ordered, with the largest differences first. Each difference gets **My order was right**, **Yours is better** or **One-off**. Say plainly that replay can only use the data CrateKeep recorded at the time.

**Edge cases from their own catalog**
- Butter price up 8%: **waits for you**
- Milk count is 4 days old: **won't auto-order, asks for a count**
- Flour order $1 over the limit: **holds the whole PO**
- Cups out of stock, substitute offered: **asks; never accepts it**

## 3. Confirm the rules

One page in plain words, editable line by line:

> **For the first week, I will:**
> - Draft orders for [3 vendors, 18 items] before each cutoff
> - Send **nothing** unless you or [backup] approve it
> - Never exceed $[order] per order or $[week] per week
> - Ask about price jumps, old counts, substitutes and unusual quantities
>
> **If nobody approves in time, the order is not sent.** I'll alert you and [backup] while there's still time.
>
> **[Start drafting orders]** · Change rules · Not now

## 4. First-week ramp

| When | Helper | Manager |
|---|---|---|
| Day 0 | Previews and replays | Fixes rules, confirms counts |
| First order cycle | Drafts POs | Edits and approves |
| Second order cycle | Applies confirmed corrections | Edits and approves |
| End of week | Shows changes, misses and shortages | Decides whether to continue drafting |

Two cycles aren't enough evidence to automate. Offer it vendor by vendor after **four consecutive cycles** with no quantity edits, shortages or wrong items.

> "You approved the last 4 cup orders unchanged. Let me send routine cup orders under $[limit] after a 4-hour review window?"
> **[Review rules]** · Keep approving

Accepting opens a second confirmation listing the vendor, items, limits, review window, first possible send time and how to pause. The button reads **Allow automatic cup orders**.

If setup falls in a holiday period like this one, exclude unusual weeks from the replay and don't count them toward the four.

## 5. After it's running

**Status card**
> **Running** · Next check Sun 6 PM · Last sent: cups, Thu
> $[used] of $[week limit] · 1 order waiting · **[Pause]**

**Messages**

| Type | Example | Delivery |
|---|---|---|
| Problem | "Milk order not sent. Approve by 2 PM for Tuesday delivery." | Immediately, then backup |
| Concern | "Dairy spend is at 85% of this week's limit." | Once per limit per week |
| Review | "Cup order sends at 4 PM. Edit or cancel." | Each automatic order |
| Summary | Sent, held and skipped items with reasons | Weekly |

**Corrections.** Each line offers **Not this time** and **Change the rule**. A rule change shows what it would do differently before saving.

**Pause** stops all unsent orders, including those in a review window. It lists orders already sent and the vendor contact for changes, without implying they can be undone. Turning the helper off keeps the history and manual ordering.

**Failures**
- **Unclear send result:** don't retry blindly. Show "May have been sent. Check with [vendor]" and hold further orders to that vendor.
- **Helper or data outage:** alert both people with the next cutoff and a link to order manually. This alert should come from a monitor that still works if the helper stops.
- **Human help:** every failure message links to CrateKeep support.

## Check before building

1. **How accurate are on-hand counts?** If managers don't count regularly, add a short count step before each cycle and keep automation off for unverified items.
2. **Can you confirm or cancel orders with each vendor?** Without confirmation, that vendor should stay on **Draft and wait**.
