# CrateKeep auto-restock: setup and first week

**Assumed:** CrateKeep has purchase-order history, vendor catalogs with pack sizes and prices, delivery days and order cutoffs, and some inventory count. Orders bill to the bakery's vendor account. All names, prices and thresholds below are examples or starting values to test.

**The promise, shown first:** "I'll build restock orders from your approved vendors and items, within your limits. I won't add a vendor, accept a substitute or go over a limit."

## 1. How much freedom

| Level | What the manager sees | What it does |
|---|---|---|
| **Suggest** | "Show me what to order" | Builds a list. The manager creates the PO. |
| **Approve** (starting level) | "Draft it, I'll send it" | Builds the PO. One tap sends it. |
| **Auto** | "Send it unless I stop it" | Shows the PO, holds it, then sends if it passes every rule. |

The level is set **per vendor**, so dry goods can be on Auto while dairy stays on Approve. There is no silent mode.

## 2. Setup

**Step 1: Correct a draft.** Don't start with a blank rule builder. Fill it from past POs: "You usually order flour, butter and milk from these vendors, on these days. What's wrong or missing?"

**Step 2: Check the counts.** Show on-hand figures for the drafted items, with the age of each. A wrong count is probably the likeliest route to a bad order. An item with no count, or one older than the manager's freshness limit, can be drafted but never auto-sent.

**Step 3: Set limits.** Show their own recent spend beside each money field, but don't pre-fill it. Auto can't be turned on with a blank limit.

| Limit | Rule |
|---|---|
| Weekly spend | Monday to Sunday by order date, all vendors, **including manual POs** |
| Per order | One ceiling per vendor |
| Vendors | Approved list only |
| Items | Approved list only, no substitutes or pack-size changes |
| Quantity | Maximum on hand plus on order for each item (shelf and fridge space, spoilage) |
| Price change | Hold if unit price rose more than 8% since the last order |
| Blackout dates | No auto-sends on these days, such as closures and holidays |
| Approvers | Primary and backup, each with authority to spend |

If any line breaks a rule, **hold the whole vendor order** and say why. Silently trimming it could leave the bakery short.

**Step 4: Choose the level** for each vendor.

## 3. Preview

Nothing is sent from this screen. It has three tabs.

**What I'd order now**
```
Dairy vendor · order by Tue 2:00 PM · delivers Wed

Whole milk   5 cases (4 gal each)   $90   [Why] [Change]
  6 gal on hand (counted today). About 22 gal needed before
  the following delivery, plus 4 gal spare.
Butter       1 case (36 lb)         $130  [Why] [Change]

Order $220 · Week so far $610 of $1,500

NOT ORDERING
Cream        enough on hand
Oat milk     last count 9 days old. Please count.
```

**Compared with your last 4 weeks:** its orders side by side with what the manager actually bought, biggest differences first. Label it "a replay, not proof," and reconstruct only what was known on each date. If old counts weren't recorded, say the comparison is limited.

**Try a situation:** buttons for "price jumps," "count is stale," "big catering order," "over weekly limit" and "nobody approves." Each shows what would be sent or held, and the message the manager would get.

## 4. Confirm

```
YOUR RULES

Dry goods: Auto, after your first 2 approved orders.
Dairy: I draft, you send.
Never more than $1,500 a week or $600 per order.
Only your 14 listed items from these 2 vendors.

For example:
• Flour is low and all checks pass: I show the order, then
  send it at the stated time unless you stop it.
• Butter is up 12%: I hold the dairy order and ask you.
• An order would take the week to $1,540: I hold it and ask.

Approver: Sam · Backup: Priya

[Start with approval]   [Edit rules]
```

The button says what happens now. Auto gets its own confirmation later.

## 5. First week

The first week replaces the two manual ordering sessions, and **every order needs approval**.

| When | What happens |
|---|---|
| At setup | Status screen shows the next run, next cutoff and counts needed. |
| 24 hours before cutoff | Draft arrives, uncertain lines first. |
| 4 hours before cutoff | If unapproved, remind the approver and alert the backup. |
| At cutoff | If still unapproved, **nothing is sent**. Say which items may run short. |
| After delivery | Ask one question: "Did everything arrive, and was anything too much or too little?" |
| After 2 approved orders for an Auto vendor | Show what changed and ask for the final go-ahead. |

A week may not give every vendor two orders. Those vendors stay on Approve until they do.

**The final go-ahead**
> "You approved 2 dry goods orders. You changed 1 line: flour, 4 bags to 5. From Thursday I can send these myself. You'll see each one at 9 AM, and it sends at 1 PM unless you stop it. Limit: $600 per order.
> **[Let it send]** **[Keep approving]**"

If they changed lines, offer the matching rule change before this screen. Changing a limit or adding an item later shows the new rule and its effect on the next order before saving.

## 6. After it's live

**Status screen:** Running or Paused, the last order, the next check, the next send time, week spend against the limit, stale counts, and a one-tap **Pause**. Pausing stops all unsent orders. It does not cancel orders the vendor already has.

**Messages**

| Kind | Example | Delivery |
|---|---|---|
| Problem | "Dairy order is held: butter is up 12%. Decide by 2 PM or it won't be sent." | Immediately, to approver |
| Concern | "Week is at $1,320 of $1,500 and Friday's order is still to come." | Once |
| Completion | "Sent $340 to dry goods, delivery Friday." | Digest |
| Suggestion | "You've raised flour twice. Make 5 bags the usual?" | In the draft |
| Check-in | "Nothing needed this week. Next check Tuesday." | Weekly, can be turned off |

Held orders can't be muted while the helper is running; the manager can change who receives them.

**Corrections**, from any order line: **Skip this time**, or **Always change this** (shows the new rule first). Skipped items stay listed, so a missed reorder is visible.

**Undo:** before sending, edit or cancel freely. After sending, offer **Cancel with vendor** only where the integration supports it. Otherwise show the vendor's contact and say the order may be binding.

**Failures:** if a send isn't confirmed, don't retry blindly, because that can duplicate an order. Mark it "Unconfirmed," alert the approver, and count it against the weekly limit until resolved.

**Turning it off:** one control on the status screen, no reason required. Unsent drafts stay available as manual POs, and order history remains.

## Check before building

1. **How accurate are inventory counts?** If they're only updated occasionally, ship Suggest and Approve first.
2. **Which vendors confirm receipt and allow cancellation?** Don't offer Auto for a vendor that can't confirm receipt.
3. **Can the displayed price differ from the invoice?** If so, the spending limit covers estimated order value, and the setup screen must say that.
