# CrateKeep restock helper: setup and first week

Three principles drive the design: **it starts with no authority**, **limits are enforced outside the ordering logic**, and **when unsure, it asks instead of guessing**.

## Setup flow

### 1. Check the inputs
Before asking about autonomy, show what the helper knows for each item: on-hand count and its age, usage history, vendor, case size, price, lead time, order cutoff, and shelf life.

Items with gaps are marked **Not ready** and can't be automated. A stale flour count causes worse orders than a weak forecast.

### 2. Choose items and vendors
Everything is off by default. The manager turns on specific items, each tied to an approved vendor.

| Item setting | Example |
|---|---|
| Vendor | Primary only; a backup only if explicitly added |
| Keep at least | 6 bags of flour |
| Never hold more than | 20 bags (storage or shelf life) |
| Max per order | 12 bags |
| Ask me if unit price rises more than | 8% |

Suggested values come from order history and are labeled as suggestions. Substitutes, new products, and new vendors **always** need approval.

### 3. Set spending limits
- **Per order, per vendor**
- **Per week, all vendors (Monday to Sunday).** Manual orders for enrolled items count too.
- **Single order that needs approval**, set below the hard cap

A hard cap is never exceeded automatically. The helper holds the whole order and explains why. It doesn't silently drop lines, or pad an order to reach a vendor minimum.

### 4. Choose how much freedom it gets

| Level | What happens | Manager's job |
|---|---|---|
| **Draft only** (default) | It builds orders | Review and send |
| **Send unless I stop it** | Routine orders send after a review window | Veto or edit |
| **Send automatically** | Routine orders send at the scheduled time | Read the receipt, handle exceptions |

This is set **per item**, so flour and cups can be automatic while milk stays in draft. All three levels obey the same limits.

### 5. Preview
Three views, using the manager's real data:

**Next order**, with a reason on every line:
```
Vendor A · would send Mon 10:00 · arrives Wed
  Flour     8 bags    $176   4 on hand, ~7 used before the delivery after this
  Butter    3 cases   $285   2 on hand, ~4 used; price up 3%
  Total               $461   Cap $900 ✓
  Skipped: cups (enough on hand)
```

**Replay of the last four weeks:** what it would have ordered beside what you actually ordered, with differences highlighted, including likely shortages and overstock. The replay may use only what was known on each date.

**What would stop it:** simulate a price jump, a doubled order, a stale count, and a vendor minimum that breaks the cap, so the manager sees the limits work.

Editing a quantity here asks "Just this once, or change the rule?" One edit never silently becomes a rule.

### 6. Confirm the rules
One plain-language page, not a settings dump:

> **CrateKeep may** draft orders for flour, butter, and cups from Vendors A and B.
> **It will never** exceed $900 per order or $2,400 per week, use another vendor, or substitute a product.
> **It will ask** when an order is over $700, a price rises more than 8%, or a count is more than 3 days old.
> **If you don't answer** an approval request by the cutoff, **nothing is sent**. You and your backup are warned beforehand.
> **You can pause** at any time. This stops unsent orders; sent orders must be canceled with the vendor.
>
> [Start in draft mode]  Backup approver: ______

Record who confirmed and when. Tightening a rule applies immediately. Loosening one requires confirming again.

## First-week ramp

With two order cycles a week:

| When | Behavior | What the manager sees |
|---|---|---|
| Setup day | Nothing sends | Preview and confirmation |
| Order 1 | Draft only | Full review, edit reasons as one-tap choices |
| Delivery 1 | Nothing new | "Did it arrive as expected? Recount these two items." |
| Order 2 | Draft only | Changes since order 1 highlighted |
| End of week | Offer to promote | Item-by-item results |

**Promotion is offered, never automatic.** An item qualifies for "Send unless I stop it" if both drafts were approved with little or no change, its counts were fresh, and nothing was short. Two orders is thin evidence, so the screen should say so. Full automatic unlocks no sooner than a few weeks later.

The review window must end before the vendor cutoff and fall in working hours, so nobody has to check on Sunday night. The veto notice shows the total, the unusual lines, the send time, and a **Stop** button.

## Safeguards after launch
- **No duplicates:** open manual orders count as incoming stock, and retries can't create a second order.
- **Recheck at send time:** limits, price, and counts are verified again, not just at draft time.
- **Failed sends are loud:** no vendor acknowledgment means an alert, not an assumed success.
- **Automatic step-down:** a shortage, large correction, or repeated vetoes returns that item to draft.
- **Unusual weeks:** managers can mark holidays, closures, and catering jobs. This matters right now, since late-December usage is a poor baseline for January.

## How to tell it's working
Track manager minutes per order cycle (especially Sunday evenings), share of lines sent unedited, shortages, spoilage, and vetoes. Unedited approvals alone can just mean nobody is reading.

## To confirm before building
1. **Where do on-hand counts come from?** If they're manual and irregular, a quick count prompt has to be part of the product.
2. **How do orders reach vendors, and can they be canceled?** This determines what "pause" and "sent" can promise.
3. **Who may authorize spending?** I'd limit rule loosening to an owner or designated manager.
4. **Multiple locations?** I've assumed each has its own rules and caps.

All quantities and thresholds above are placeholders to test with a few bakery managers.
