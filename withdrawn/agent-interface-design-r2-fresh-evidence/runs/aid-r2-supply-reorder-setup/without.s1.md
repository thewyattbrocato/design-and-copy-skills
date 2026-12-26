# CrateKeep restock helper: setup and first week

The principle behind this design: **the manager grants freedom in small pieces, and code enforces the limits.** The helper's forecasting can propose anything, but a separate rules check decides what gets sent.

I've assumed CrateKeep has purchase order history, vendor catalogs with prices, and some stock count data.

## Setup flow

Aim for about 15 minutes, saveable at any point. Nothing is ordered during setup.

### 1. Check what it knows
Before any settings, show the items it can forecast and the ones it can't.

> **38 items ready · 6 need attention**
> Oat milk: no count in 19 days · 12 oz cups: two vendors, pick a preferred one · Rye flour: pack size missing

Items with gaps stay manual until fixed. Also collect delivery days, order cutoffs, vendor minimums, storage capacity (especially fridge space) and upcoming closures or big orders.

### 2. Set limits
Pre-fill from history so the manager edits instead of inventing. Numbers here are examples.

| Limit | Suggested default |
|---|---|
| Weekly spend, all vendors | $2,400 (typical week $2,050) |
| Per order, per vendor | 125% of that vendor's typical order |
| Vendors | Only ones used in the last 90 days, each switched on individually |
| Items | Checklist; new or one-off items off |
| Quantity per item | Max on hand plus incoming; perishables capped by shelf life |
| Price change | Ask if unit price rose more than 8% |
| Substitutions | Never without asking |

- Spend includes fees and tax, and counts from the moment an order is sent.
- Manual POs count toward the weekly total.
- An order that breaks a limit is **held whole**, not silently trimmed to fit.

### 3. Choose freedom
Offer three levels, set **per category**, so cups can be automatic while milk isn't.

| Level | What it does |
|---|---|
| **Draft for me** (default) | Builds orders; you send them |
| **Send the routine ones** | Sends orders that look normal; asks about anything unusual |
| **Send everything within limits** | Sends without asking; holds only on limit breaks |

"Unusual" must be spelled out on screen: quantity well above or below the usual, a new item, a price jump, a stale count, or a holiday week.

### 4. Preview
Show two views side by side with the limits, so edits update the results immediately.

**Next order, as of today:**
```
Valley Dairy · send by Sun 6pm · arrives Tue · $312.40
  Whole milk   12 gal   on hand 3, uses ~6/day, covers to Fri   [why?]
  Butter        2 case  ⚠ one more than usual: catering order Thu
```

**Last 8 weeks, what it would have done:**
> 16 ordering days · $15,900 vs. your $16,400 · 3 orders held for you · 2 times it would have ordered less than you did and you later rush-ordered

Show the misses as prominently as the savings. If past stock counts are too sparse to replay honestly, say so and label the view an estimate. Holiday weeks should be flagged and excluded from "typical," which matters if anyone sets this up right now in late December.

Every line takes a correction: "too much," "too little," "never order this."

### 5. Confirm the rules
One plain-language page:

> Starting Sunday, CrateKeep will **draft** orders from Valley Dairy, Millstone and PackRight.
> It will never exceed **$2,400 a week**, use another vendor, order an unchecked item, or accept a substitute.
> Questions go to **Dana**, then **Luis**. If nobody answers, **the order is not sent**.
> You can pause it from any screen. Orders already sent may not be cancellable after the vendor's cutoff.

The button reads **"Start drafting"**, or **"Start ordering automatically"** if that's what was chosen. Record who confirmed and when. Later, tightening a rule applies immediately; loosening one requires confirmation again.

## First week

Everyone starts with drafts for the first two ordering days, whatever level they picked. The chosen level is the destination.

| When | What happens |
|---|---|
| Setup day | Preview and confirm. Any manual PO already open is counted as incoming stock. |
| Order day 1 | Drafts arrive at least 4 hours before cutoff. Manager edits and sends. Each edit asks for an optional one-tap reason. |
| Delivery | "Did this arrive as ordered?" Also count milk and butter. |
| Order day 2 | Same, showing what changed because of day 1 edits. |
| After order day 2 | **Graduation card**, per category: "Cups: 9 of 9 lines sent unchanged. Let it send routine orders?" |
| Order days 3–4 | Graduated categories send themselves, with a notice before and a receipt after. |

Graduation is always a tap, never automatic. Two orders is thin evidence, so suggest promoting only stable dry goods and packaging in week one. Keep milk in draft until at least four clean cycles.

## When things go wrong

- **No reply to a question:** remind, escalate to the backup, then give a final warning with the consequence: "Milk runs out Wednesday if this isn't sent by 6pm."
- **Stale count:** ask for a count of just those items, and don't auto-send them.
- **Possible duplicate with a manual PO:** hold and show both.
- **Send fails or vendor doesn't acknowledge:** don't blindly retry; show "status unknown" and ask someone to check.
- **Pause:** stops all sending at once and lists what's already in flight.
- **Running short or over-ordering:** drop that category back to draft and explain why.

## What to measure and decide

Track lines sent unedited, stockouts and rush orders, spoiled perishables, time spent per order day, and pauses or demotions. Time saved means little if stockouts rise.

Three questions would change the design:
1. **How fresh are stock counts?** If they're unreliable, a quick count step matters more than anything above.
2. **Can vendors acknowledge or cancel orders electronically?** Email-only vendors should probably stay in draft longer.
3. **Who can raise spend limits?** I'd restrict that to owners if managers aren't the budget holders.
