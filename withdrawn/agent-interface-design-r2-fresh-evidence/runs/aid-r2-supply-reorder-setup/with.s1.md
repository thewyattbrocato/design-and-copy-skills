# CrateKeep restock helper: setup and first week

**Assumptions:** CrateKeep has stock counts, vendor price lists, order cutoffs and past purchase orders, and vendors receive orders electronically but may not allow cancellation. All names, prices and limits below are made-up examples.

**The promise, shown first:**
> "I'll watch your stock and prepare orders from vendors you choose, within limits you set. I won't add a vendor, swap a product or go over a limit. Nothing is sent without your approval unless you turn that on."

## 1. Setup

Start with a draft built from past purchase orders, so the manager corrects it instead of filling in a blank form.

### Step 1: Vendors and items
Nothing is selected until the manager checks it. Each item shows:

| Field | Example |
|---|---|
| Vendor | Mill Road Wholesale only |
| Reorder when below | 5 bags |
| Fill up to | 10 bags |
| Most per order | 8 bags |
| Freedom | Ask me / Send automatically later |

- Perishables such as milk and butter also get **"never hold more than __ days' worth."**
- Substitutes are never ordered. An out-of-stock item comes back to the manager.

### Step 2: Spending limits
The manager types these; the fields are not prefilled. Recent spending appears beside them for reference.

- **Per order** and **per week** (Monday to Sunday), including fees and tax.
- **Per vendor per week.**
- **Price change:** ask if a unit price rose more than __% since the last order.

If an order would break a limit, the helper holds the **whole order** and asks. It doesn't quietly drop items, and it doesn't pad an order to reach a vendor's minimum.

### Step 3: Freedom
| Choice | What happens |
|---|---|
| **Suggest** | Shows a shopping list. The manager orders as they do now. |
| **Ask me** (starting choice) | Builds the order. One tap sends it. |
| **Send within limits** (locked until step 6) | Schedules the order, gives notice, then sends it after a hold. |

### Step 4: Timing and people
- When approvals arrive. Suggest a weekday time ahead of each vendor's cutoff, **not Sunday night**.
- A backup approver.
- Dates to leave alone, such as holiday closures.
- Who counts stock, and when.

## 2. Preview

Show what it would order **today**, including what it left out.

> **Mill Road Wholesale: $474, preview only, nothing sent**
> - **Flour, 7 bags, $154.** 3 counted, below your 5. Fills to 10.
> - **Butter, 4 cases, $320.** 2 counted, below your 3. Fills to 6.
>
> **Not ordered**
> - **Milk:** 5 crates counted; you reorder below 4.
> - **Cups:** ⚠ last counted 12 days ago. **Count now**

Then offer two more checks:

- **Try a situation:** change a count or price and see the result. "Flour at 5: no order. Flour at 4: order 6 bags. Butter up 15%: held for you, if your price limit is lower."
- **Compare with past orders:** replay recent weeks beside what the manager actually bought. Show the differences first. If historical counts are missing, say the comparison can't be made rather than estimating them.

Each difference can be fixed in place. Every rule change shows what would newly be ordered and what would no longer be.

**Stale counts are the biggest risk**, because a correct rule applied to a wrong count places a wrong order. Set a maximum count age per item. Older than that, the helper asks for a count and won't auto-send the item.

## 3. Confirm the rules

One plain-language page, used to start "Ask me" mode:

> **Here's what I'll do**
> - Check Mill Road items Mondays and Thursdays at 10am.
> - Order flour when below 5 bags, up to 10, never more than 8 at once.
> - Spend no more than **$700 per order** and **$1,200 per week**.
> - Send nothing until you or Sam approves.
> - If nobody approves before the cutoff, **not order**, and alert you both.
>
> **[Start, with approval on every order]** · Edit · Not now

## 4. First week

Twice-weekly ordering means only about two orders per vendor, so treat week one as a supervised start.

| When | What happens |
|---|---|
| Setup day | Preview. Count anything stale. |
| First order | Manager reviews each line and reason, edits, then sends. |
| On delivery | "Did it all arrive?" Yes, or mark what's short or wrong. |
| Second order | Same, showing what changed because of earlier edits. |
| End of week | Summary of proposed, edited and sent, plus any shortages or excess reported. |

**Corrections** sit on each line:

- **"Not this time"** changes this order only.
- **"Change the rule"** shows the new rule and its effect before saving.
- After the same edit twice, propose the rule change.
- **"We ran out"** and **"Too much"** capture mistakes that no order screen would reveal.

## 5. Turning on automatic sending

Offer it per vendor or item, never all at once. My starting bar to test is two consecutive orders approved unchanged and delivered without reported problems. Items that don't qualify stay on "Ask me".

> **Let me send Mill Road flour orders on my own?**
> - Up to 8 bags per order, within your $700 order and $1,200 weekly limits.
> - I'll tell you 4 hours before sending. You can edit or cancel until then.
> - After sending, cancellation depends on Mill Road and may not be possible.
> - Stale counts, price jumps and anything over a limit still come to you.
>
> **[Turn on for flour]** · Keep asking me

The hold must end before the vendor's cutoff. The first automatic order gets its own notice and a delivery check.

## 6. While it runs

**Status at the top of the purchasing page:**
> ● On · Next check Thu 10am · $474 of $1,200 this week · Last: sent to Mill Road Mon · **[Pause]**

Pausing stops unsent orders, including scheduled ones. It lists orders already sent, which pausing does not cancel. The paused state stays as a banner: "Paused. You're ordering manually."

**Messages:**

| Type | Delivery |
|---|---|
| Problem: missed cutoff approaching, send failed, limit hit | Immediately, to manager and backup |
| Approval or pre-send notice | At the chosen time |
| Concern: weekly spend nearing limit | In the next summary, or sooner if it affects an order |
| Completed orders | Weekly summary |

Example problem: "Mill Road's order isn't approved. Cutoff is 2pm today. Flour and butter won't be ordered unless you or Sam sends it."

**Turning it off** is on the same page, needs no reason, keeps order history and lists anything still arriving. A link to CrateKeep support appears there and on failure messages.

## Build requirements
- Enforce limits in the order-sending code, not only in the screens or a model's instructions.
- Count manual and in-transit orders as incoming stock, so nothing is bought twice.
- If a send's outcome is unknown, don't retry blindly. Flag it for a person to check.

**Confirm before building:** how reliable are CrateKeep's stock counts, and which vendors allow cancellation? If counts are only rough, launch with "Suggest" and "Ask me" and hold back automatic sending.
