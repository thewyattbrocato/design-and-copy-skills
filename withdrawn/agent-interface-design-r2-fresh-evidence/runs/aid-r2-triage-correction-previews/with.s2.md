# DocketFlow: review and rule tuning

**The promise:** DocketFlow files incoming mail and PDFs into four buckets. It never deletes, and it never archives something with a warning sign without a person seeing it.

**Assumptions:** It only sorts (no replying or deleting), a paralegal does daily review, and an attorney owns deadline risk. Names, counts and time windows below are made-up examples or starting values to test.

## 1. Safety floors

No rule or model judgment can send these straight to Archive:

- Mail from a court, opposing counsel or an active client
- Anything with date or deadline language ("hearing", "respond by", "within 14 days")
- PDFs it can't read (bad scan, password, failed text extraction)
- Replies on a thread already in Case Files or Urgent

They go to **Needs a look**. This is a new holding state I'm adding, not a fifth bucket. It catches quiet failures before anyone has to go hunting for them.

## 2. Home

```
┌ DocketFlow ── ● Sorting · last item 9:42 · mail checked 9:45 ── [Pause] ┐
│                                                                         │
│  NEEDS YOU                                                              │
│  ▲ 3 held in Needs a look          oldest 2h            [Review]        │
│  ▲ 7 risky archives not reviewed   oldest 1 day         [Audit]         │
│  ◆ Rule "Vendor invoices" matching more than expected   [See why]       │
│                                                                         │
│  TODAY   Urgent 4 · Case Files 22 · Billing 6 · Archive 31              │
│                                                                         │
│  [Activity]  [Rules]  [Find a missing item]                             │
└─────────────────────────────────────────────────────────────────────────┘
```

When paused, a banner stays on every screen: "Sorting is paused. New mail is collecting unsorted (12). Deadlines in it are not being flagged. [Resume]"

## 3. Fixing a bad sort

Every item has **Move** and a one-line "why". Moving happens immediately. Preventing a repeat is offered next, in the same panel.

```
┌ Re: Alvarez deposition scheduling ──────────────────────────────┐
│ From: j.kim@opposingfirm.example      Filed: ARCHIVE, Tue 4:10p │
│ Why: rule "Newsletters" matched the word "unsubscribe"          │
│      in the email footer.                                       │
│                                                                 │
│ Move to:  [Urgent] [Case Files] [Billing]                       │
├─────────────────────────────────────────────────────────────────┤
│ ✓ Moved to Case Files.  [Undo]                                  │
│                                                                 │
│ Should this happen again?                                       │
│  ( ) Just this one. Change nothing.                             │
│  (•) Fix "Newsletters": ignore matches found only in footers    │
│  ( ) Always send j.kim@opposingfirm.example to Case Files       │
│  ( ) I'm not sure. Flag for later.                              │
│                                                                 │
│ This fix would have caught this email ✓                         │
│ It also changes 4 other past items.        [Preview and save]   │
└─────────────────────────────────────────────────────────────────┘
```

- **Name the cause.** If a rule did it, offer to fix that rule. If the model judged it with no rule, say so and offer a new rule. If the cause is unknown, say that too.
- **Prove the fix.** Run the proposed change against this item before saving. A fix that wouldn't have caught it can't be presented as one.
- **Handle the other affected items.** After saving, list other past items the old logic misfiled, with checkboxes to move them.
- **Ask again on repeats.** If someone picks "Just this one" twice for the same pattern, propose a rule.
- **State what moving can't reverse.** For example: "This sat in Archive for 2 days. No deadline reminder was created. Check the date in paragraph 2. [Add deadline]"

## 4. Auditing archived and missed items

Sort by risk, not by time, and say why each item is risky.

```
┌ Archive audit ── Since last sign-off (Thu) ─────────────────────────────┐
│ [Risky 7]  [Almost went elsewhere 5]  [Spot check 5]  [All 31]          │
├─────────────────────────────────────────────────────────────────────────┤
│ ▲ notice.pdf        unknown sender · contains "hearing"                 │
│                     [Preview]        [Rescue ▾]  [Archive is right]     │
│ ▲ "Quick question"  first email from this address                       │
│                     [Preview]        [Rescue ▾]  [Archive is right]     │
│ ▲ "Updated terms"   domain matches a client                             │
│                     [Preview]        [Rescue ▾]  [Archive is right]     │
├─────────────────────────────────────────────────────────────────────────┤
│ 0 of 7 reviewed                                [Sign off on reviewed]   │
└─────────────────────────────────────────────────────────────────────────┘
```

- **No bulk approval of unseen risky items.** Ordinary archives can be bulk-cleared.
- **Unreviewed risky items never age out.** They stay on Home, and after one business day (starting value) go to the attorney.
- **Spot check** shows a few random low-risk archives, to catch what the risk ranking misses.
- **Rescue** opens the same panel as section 3, so every rescue can become a fix.

**Find a missing item** is for "the clerk says they sent it Monday". Search by sender, date or words across all buckets, including attachment text. Each result shows its history. An empty result must separate two cases:

> "No match in anything DocketFlow received. Mail was last checked 9:45; there was a connection gap Mon 2:00–2:40. Check the mailbox directly or the sender's spam bounce."

## 5. Previewing a rule change

The paralegal edits a sentence or types in plain words, and always sees how it was read:

> Send to **Billing** when the sender is **anyone at lexvendor.example** *or* the subject contains **"invoice"**, unless **the sender is an active client**.

```
┌ Edit rule: Vendor invoices ── DRAFT, not live ───────────────────────────┐
│ Tested on the last 90 days of your mail                                  │
│                                                                          │
│ ▲ CHECK THESE FIRST                                                      │
│   2 would leave URGENT           "Invoice dispute, response due Fri"     │
│   3 are from client contacts not marked active        [see all]          │
│                                                                          │
│ NEWLY CAUGHT (14)     grouped by sender        [✓ right] [✗ exclude]     │
│ BARELY CAUGHT (4)     only "invoice" matched, sender unfamiliar          │
│ BARELY MISSED (6)     "statement of fees" from a known vendor            │
│ CONFLICTS (1)         "Alvarez matter" rule also claims this; it wins    │
│ NO LONGER CAUGHT (0)                                                     │
├──────────────────────────────────────────────────────────────────────────┤
│ Preview covers past mail only. New senders may behave differently.       │
│ [Save draft]   [Watch for 7 days]   [Go live with guard]                 │
└──────────────────────────────────────────────────────────────────────────┘
```

Clicking ✗ on an example proposes an exception and reruns the preview.

**Covering next week.** A backtest can't predict new mail, so there are two ways to publish:

- **Watch:** The rule moves nothing. Matching items get a "would go to Billing" tag, and the paralegal gets a summary before turning it on.
- **Live with guard:** The rule acts, but holds matches in Needs a look if the sender is new, the item has deadline language, or volume exceeds a cap set from the preview.

Watch is the default for anything that sends items to Archive or takes them out of Urgent. I'd also require **attorney approval** for those two. Other changes a paralegal can publish alone.

## 6. After a rule goes live

```
Vendor invoices · live 3 days · edited by Dana · [Pause rule] [History]
Moved 9 · held 2 · corrected by a person 1        [See all 12]
[Roll back] → restores previous version; choose which of the 9 moves to reverse
```

Rollback leaves alone any item a person has since moved by hand.

## Interruptions

| Event | How it arrives |
|---|---|
| Urgent item arrives, or one is held | Immediately, to the assigned person |
| Sorting stopped or mail connection broken | Immediately |
| Rule over its cap | Same day, and the rule holds further matches |
| Routine sorting, near-misses, rule activity | One daily digest |

## Build order and open dependencies

1. Safety floors, Needs a look, and the "why" line
2. Fix panel and Archive audit
3. Rule preview, watch mode and rollback

Confirm these with engineering first:

- **Explanations:** Can the sorter report the actual cue behind a decision? A plausible explanation generated afterward would mislead people.
- **Borderline cases:** "Almost went elsewhere" needs a usable model score. Without one, rely on near-matches to rule conditions.
- **History:** Preview and rollback need stored mail, attachment text and every past routing decision.

**To test with users:** give a paralegal a deliberately over-broad rule and see whether they catch it in the preview before publishing.
