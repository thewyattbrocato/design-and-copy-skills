# DocketFlow: review and rule-tuning design

## Principles

1. **Every sort has a receipt** showing what decided it, what it read, and what else it considered.
2. **Fixing an item and changing behavior are separate choices.** Moving one email never silently teaches the system.
3. **No rule goes live without a diff** of what would have been sorted differently.
4. **A preview can't predict next week's mail**, so new rules also need limits after launch.
5. **Archiving carries a higher bar than any other destination.** Nothing is deleted, and possible court dates or deadlines can't be auto-archived.

Navigation: `Inbox views · Review (3) · Rules · History`

---

## Workflow 1: Fix a bad sort

`Open item → Move → See why → Choose the scope of the fix → Preview if it's a rule → Confirm`

```
┌─ Archive › "RE: Hearing moved – Alvarez" ────────────────────────────────┐
│ From: clerk@county-court.example        Received Tue 9:14  [Move to ▾]  │
├───────────────────────────────┬──────────────────────────────────────────┤
│                               │ WHY IT WENT TO ARCHIVE                   │
│  [email / PDF preview]        │ Rule: "Newsletters & notices" (v3)       │
│                               │   ✓ subject contains "notice"            │
│  "...hearing is ▓reset to     │   added by J. Park, Mar 4                │
│   January 14▓..."             │                                          │
│                               │ WHAT IT MISSED                           │
│                               │ ⚠ Date "January 14" not treated as a     │
│                               │   deadline                               │
│                               │ ⚠ Sender is a court domain               │
│                               │                                          │
│                               │ ALSO MATCHED (lower priority)            │
│                               │ "Court correspondence" → Case Files      │
└───────────────────────────────┴──────────────────────────────────────────┘
```

Choosing **Move to ▸ Urgent Deadlines** moves the item immediately and opens this panel:

```
┌─ Moved to Urgent Deadlines ✓  [Undo] ────────────────────────────┐
│ Deadline: [ Jan 14 ] (read from the email, please confirm)       │
│                                                                  │
│ Stop this from happening again?                                  │
│ ◉ Add exception: "Newsletters & notices" skips court senders     │
│     would have changed 6 past items          [Preview]           │
│ ○ Change priority: "Court correspondence" runs first             │
│     would have changed 11 past items         [Preview]           │
│ ○ Just this one                                                  │
│                                                                  │
│ 5 other archived items have the same problem  [Review them]      │
└──────────────────────────────────────────────────────────────────┘
```

The suggested fix depends on the cause:

| Cause | Suggested fix |
|---|---|
| Rule too broad | Add an exception or narrow a condition |
| Two rules collided | Change priority |
| No rule; the classifier guessed | Create a rule, or save as a correction example |
| Text or date misread (bad scan) | Fix the extracted field and flag the scan; **don't offer a rule** |
| Genuinely ambiguous | "Always ask me about items like this" |

For classifier decisions, label the explanation **"Likely signals"**, not "Why". An invented certainty would cost more trust than admitting the guess.

A correction example must not be a hidden rule. It appears under Rules, shows what it has influenced, and can be removed.

---

## Workflow 2: Audit missed and archived items

Nobody will read the whole Archive, so rank it by risk and sample the rest.

```
┌─ Review ─────────────────────────────────────────────────────────────────┐
│ This week: 412 sorted · 138 archived · 3 need a look · last check Fri    │
├──────────────────────────────────────────────────────────────────────────┤
│ NEEDS A LOOK                                                             │
│ ● Possible deadline in Archive   "Stipulation…"  date: Jan 9    [Open]   │
│ ● Active client archived         M. Alvarez, "quick question"   [Open]   │
│ ● Unreadable PDF                 scan_0412.pdf                  [Open]   │
├──────────────────────────────────────────────────────────────────────────┤
│ SPOT CHECK (10 random archived items, about 2 min)              [Start]  │
├──────────────────────────────────────────────────────────────────────────┤
│ ALL ARCHIVED   Group by: [Rule ▾]   Filter: [sender, client, date]       │
│ ▸ Newsletters & notices    71   2 corrected this month  ⚠                │
│ ▸ Vendor marketing         52   0 corrected                              │
│ ▸ No rule (classifier)     15                                            │
└──────────────────────────────────────────────────────────────────────────┘
```

- **Risk flags:** a date or deadline language, a court or opposing-counsel sender, an active client or matter number, a first-time sender, a reply in a thread the firm took part in, or failed text extraction.
- **Spot check:** one item at a time, with `Correct / Wrong / Not sure`. The random sample is the only check that can catch misses the flags don't anticipate. Report it plainly, for example "0 wrong in the last 200 sampled", and never as "0 missed".
- **"I expected something that isn't here":** a search across all folders, plus intake failures such as bounced, oversized or password-protected files. Each result shows its receipt.
- **Other folders:** run the deadline flags on Billing and Case Files too. A deadline filed there can be missed just as easily.
- **Ownership:** each flag has an assignee and stays open until resolved. Unresolved deadline flags escalate to an attorney the same day.

---

## Workflow 3: Preview a rule change

`Draft → Replay on history → Review changes and edge cases → Go live with limits → Watch → Keep or roll back`

```
┌─ Edit rule: Billing – invoices ──────────────── DRAFT (live: v4) ────────┐
│ IF   subject or PDF contains [invoice] [statement] [+ payment]           │
│ AND  sender is not [court domains]                                       │
│ THEN move to [Billing ▾]                                                 │
├──────────────────────────────────────────────────────────────────────────┤
│ IMPACT: last 90 days (4,980 items)                                       │
│ 214 match · 187 no change · 27 WOULD MOVE DIFFERENTLY                    │
│                                                                          │
│ ⛔ 2 have possible deadlines        must resolve before going live       │
│ ⚠ 9 are from active clients                                              │
│ ⚠ 4 were previously moved by hand; this rule would undo that             │
├──────────────────────────────────────────────────────────────────────────┤
│ CHANGES  [By risk ▾]                                                     │
│ Item                              Now → With change       Matched on     │
│ ⛔ "Payment due per court order"  Urgent → Billing        "payment" [👁] │
│ ⚠ "Question about my statement"   Case Files → Billing    "statement"    │
│   "Invoice #2291"                 Archive → Billing       "payment"      │
│   …grouped by sender: acme-supply (14) ▸                                 │
├──────────────────────────────────────────────────────────────────────────┤
│ BY CONDITION: "payment" adds 25 of the 27 changes   [Remove and re-run]  │
│ NEAR MISSES: 12 items that almost matched                        [View]  │
│ TRY ONE: [drop an email or PDF here]                                     │
├──────────────────────────────────────────────────────────────────────────┤
│ [Save draft]   [Run silently for 7 days]   [Go live ▸]                   │
└──────────────────────────────────────────────────────────────────────────┘
```

- **Show the changes first**, not the match count. "214 matches" says little; "27 move, 9 from clients" supports a decision.
- **Mark items "should not match".** These become saved test cases that every later edit, to this or any overlapping rule, is checked against.
- **Replay the whole pipeline**, including priority order, so shadowing and collisions show up.
- **State the sample honestly.** If a sender or topic has little history, say "Only 3 similar items. This preview tells you little."

### Protection for next week's mail

```
┌─ Go live: Billing – invoices v5 ───────────────────────────────┐
│ Applies to: ◉ new mail only  ○ also re-sort the 27 past items  │
│ For the first 14 days, HOLD a match for review if:             │
│   ☑ sender has never matched this rule                         │
│   ☑ sender is an active client                                 │
│   ☑ it contains a possible deadline                            │
│   ☑ daily matches exceed 3× the preview rate (pauses the rule) │
│ Expected holds: about 4 per week       Reviewer: [ Me ▾ ]      │
│ [Cancel]                                         [Go live]     │
└────────────────────────────────────────────────────────────────┘
```

Held items stay **visible in the inbox**, tagged `Held: would go to Billing`, with `Approve` and `Keep where it was`. An unreviewed hold never ends up archived.

**Rules page:** one row per rule showing status (draft, silent, probation, live, paused), matches per week, corrections, and one-click **Roll back**. Rolling back also offers to restore the items that version moved.

**Permissions:** paralegals can publish rules freely, except that a change which sends more mail to Archive or less to Urgent Deadlines needs attorney approval. The approver sees the same diff.

---

## Build order

1. **Receipts, undo and version history.** Everything else depends on logging the rule version and inputs behind each decision, so start capturing these now.
2. **Deadline floor on Archive, plus the Needs a Look queue.**
3. **Replay preview.**
4. **Probation holds and rollback.**
5. **Spot checks, silent runs, saved test cases.**

## To check before building

- **Can you replay history faithfully?** You need stored extracted text and, for classifier decisions, the model version. Otherwise the preview can differ from live behavior.
- **How good is deadline detection?** It backs several safeguards, so measure its misses on real firm mail, especially scans. The interface shouldn't imply it catches everything.
- **What hold volume will people tolerate?** The numbers above (14 days, 3×, 10 samples) are starting guesses to test with paralegals.

A good usability test: give a paralegal a deliberately over-broad rule and see whether they catch it before publishing, and how long that takes. I can turn any of these screens into a clickable HTML prototype for that test.
