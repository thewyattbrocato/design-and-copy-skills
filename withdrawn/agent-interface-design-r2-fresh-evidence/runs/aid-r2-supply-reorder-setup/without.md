# CrateKeep auto-restock: setup and first week

I've assumed CrateKeep holds order history, vendor catalogs, and at least rough stock counts, and that managers order twice a week. All numbers below are placeholders.

## Core model

- **Autonomy is set per item, limits are enforced per order.** A manager may trust it with cups well before milk.
- **Limits are fixed checks in the ordering service.** The forecast proposes, and a separate step refuses anything outside the rules.
- **Nothing is live until the manager confirms a specific version of the rules.**

| Level | What it does | If the manager does nothing |
|---|---|---|
| **Draft** | Builds the order for approval | Nothing is sent |
| **Send unless I stop it** | Shows the order, waits until a set time, then sends | It sends |
| **Automatic** | Sends within limits and reports afterward | It sends |

## Setup flow (about 10 minutes)

**1. Items and stock.** Pre-fill from the last 8–12 weeks of orders. The manager ticks which items the helper may buy and does a quick count of those. Unticked items are never ordered.

**2. Vendors.** Each item gets one approved vendor, pack size, order cutoff, delivery days, and minimum. A backup vendor is optional and off by default.

**3. Limits.** Suggest values from history, but make the manager accept or edit each group.

| Limit | Example |
|---|---|
| Spend per order | $900 |
| Spend per rolling 7 days, all helper orders | $1,600 |
| Spend per vendor per order | $600 |
| Maximum on hand plus on order, per item | Milk: 40 gal (fridge space) |
| Unit price rise since last purchase | Stop above 8% |
| Substitutions | Never |

**4. Freedom.** Offer one choice: "Where do you want to end up?" The default is *Send unless I stop it*, and milk and other perishables start one level lower. Everyone begins at Draft whatever they pick.

**5. Preview.** See below.

**6. Confirm.** See below.

## Preview

Show two things, both clearly marked **nothing will be sent**.

**The next order, as it would go out:**

```
Tuesday order · cutoff Mon 4:00 PM                    $742 of $900

Dairy Co.   Whole milk    24 gal    $108   6 on hand, ~26 used by Fri
Mill Supply Bread flour    4 bags   $112   1 on hand, ~3.5 used
Mill Supply Butter        36 lb     $162   ⚠ price up 11%, needs you
PackRight   12 oz cups     —          —    enough until Jan 8

[Change a quantity]  [Change a rule]  [Why this number?]
```

**A replay of the last four weeks:** what it would have ordered beside what the manager actually ordered, with the largest differences first and any order a limit would have blocked.

- The replay should say where stock levels were estimated, since past counts are probably incomplete.
- A difference isn't automatically a helper error. Let the manager mark it "I was right," "helper was right," or "one-off."
- Holiday weeks distort demand. Today is December 25, so a launch now would replay an unusual month. Flag those weeks and ask for closures and big preorders.

## Confirmation

Use one plain-language screen rather than a terms checkbox:

> Starting with the Tuesday order, the helper will **draft** orders for 14 items from 3 vendors.
> After you move items up, it can spend up to **$900 per order** and **$1,600 in any 7 days** without asking.
> It will stop and ask if a price rises over 8%, an item is unavailable, or a count is more than 4 days old.
> Order alerts go to Sam by text and email. Sam or the owner can pause it at any time.
>
> **[Confirm these rules]** **[Go back]**

Record who confirmed, when, and which version. Loosening a rule needs a new confirmation. Tightening or pausing takes effect immediately.

## First-week ramp

| When | Helper behavior | Manager's job |
|---|---|---|
| Order 1 | Everything is Draft | Approve or edit each line, with a reason chip on edits |
| Delivery 1 | Asks "Did it all arrive? Anything short?" | One-tap receive or correct |
| Order 2 | Eligible stable items may move to *Send unless I stop it* | Choose which ones |
| End of week | Recap: spend, edits, shortages, blocked lines | Keep, promote, or demote |

An item is **eligible** for promotion if its draft was accepted without a material edit and its count is fresh. One order is thin evidence, so say so on the screen, and offer *Automatic* only after about four clean orders. Promotion is always the manager's tap. Demotion can happen on its own after a shortage or a large edit.

## When something goes wrong

| Situation | Behavior |
|---|---|
| A line breaks a limit | Hold that line, send the rest only if still within vendor minimums, and alert |
| Order is under the vendor minimum | Ask; never pad it |
| Manager already ordered manually | Count it as on order and don't buy it again |
| Held line is nearing cutoff | Remind, state what may run out, and don't send |
| Alert can't be delivered during a hold window | Don't send |
| Vendor doesn't acknowledge | Show "unconfirmed" and don't retry blindly, to avoid duplicates |

**Pause all** should be on every order alert. It stops unsent orders only, so each sent order should show whether that vendor still allows cancellation and until when.

## What to settle before building

1. **How reliable are stock counts?** This is the biggest risk. If counts are poor, ship Draft only and add a fast count step before each order.
2. **What do vendor connections support?** Email-only vendors may give no acknowledgment or cancellation, and I'd keep them at Draft or *Send unless I stop it*.
3. **Who can authorize spending?** It may be the owner rather than the manager, which changes who confirms step 6.

For a first release, I'd ship Draft and *Send unless I stop it*, and add *Automatic* once real edit and shortage rates justify it.
