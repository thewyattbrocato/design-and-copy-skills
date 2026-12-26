# DocketFlow: review and rule-tuning design

Both problems come from not being able to see consequences. So the design rests on one loop:

**Fix the item → see why it happened → propose a change → see what else it touches → trial it → watch it**

Four principles:

1. **Fixing is instant; rule changes are deliberate.** Nobody should have to write a rule to rescue an email.
2. **Every sort explains itself** in plain language.
3. **Every hand correction becomes a test.** Later rule changes are checked against it.
4. **Risk is asymmetric.** A junk email in Urgent is an annoyance; a court notice in Archive can be malpractice.

I've assumed routing is explicit rules first, with a model classifier for whatever no rule catches.

## 1. Fixing a bad sort

```
┌─────────────────────────────────────────────────────────────────────────┐
│ ← Archive    Notice of Hearing - Alvarez v. Brandt            [Move ▾]  │
├──────────────────────────────────────┬──────────────────────────────────┤
│ From: clerk@countycourt.example      │ WHY IT'S IN ARCHIVE              │
│ Received: Dec 22, 4:12 PM            │ Rule "Bulk notices" (#14)        │
│                                      │ matched: subject has "Notice"    │
│ [email body / PDF preview, with      │ Edited by Dana, Dec 18           │
│  matched words highlighted]          │                                  │
│                                      │ ALSO NOTICED                     │
│                                      │ ⚠ Mentions a date: Jan 6         │
│                                      │ ⚠ Sender is a court              │
│                                      │ ⚠ Matches open matter Alvarez    │
└──────────────────────────────────────┴──────────────────────────────────┘
```

Choosing **Move → Urgent Deadlines** moves the item immediately and opens this panel:

```
┌─ Moved to Urgent Deadlines ✓  (Undo) ───────────────────────────┐
│ Also move 2 related items in this thread?        [Review 2]     │
│                                                                 │
│ Stop this happening again?                                      │
│  ◉ Never archive mail from countycourt.example                  │
│  ○ Narrow "Bulk notices" so it skips open matters               │
│  ○ Send anything like this to Urgent          [edit conditions] │
│  ○ Not sure. Flag for review                                    │
│                                                                 │
│ Would have changed 11 items in the last 90 days                 │
│                              [Just this one]  [Preview impact →]│
└─────────────────────────────────────────────────────────────────┘
```

- Offer at most three suggestions, narrowest first, each with its impact count.
- If the classifier made the call, say "No rule matched; DocketFlow judged this from content." Show the signals it can support and offer a rule that overrides it. Don't invent a reason.
- "Just this one" is a legitimate answer. The correction is still saved as a test.
- If the Jan 6 date has passed or is close, notify the responsible attorney rather than relying on them to open the folder.

## 2. Auditing archived and missed items

A chronological Archive list won't get reviewed. Rank by risk and make the queue finishable.

```
┌─────────────────────────────────────────────────────────────────────────┐
│ CHECK THESE            Since last review (Dec 23): 214 archived         │
│ [Needs a look 7]  [Random spot-check 10]  [Couldn't read 2]  [All 214]  │
├─────────────────────────────────────────────────────────────────────────┤
│ ● HIGH  clerk@countycourt   Notice of Hearing          date · court     │
│         Archived by: Bulk notices          [Keep archived] [Move ▾]     │
│ ● HIGH  j.ruiz@gmail        "can you call me re friday"  client · date  │
│         Archived by: classifier, low conf. [Keep archived] [Move ▾]     │
│ ○ MED   scan_0042.pdf       (no sender)                matter number    │
│         Archived by: Scanner defaults      [Keep archived] [Move ▾]     │
├─────────────────────────────────────────────────────────────────────────┤
│ 3 of 7 reviewed · Unreviewed HIGH items stay here until someone acts    │
└─────────────────────────────────────────────────────────────────────────┘
```

- **Needs a look:** court, client or opposing-counsel senders; dates or deadline language; open matter numbers; low confidence; first-time senders.
- **Random spot-check:** catches what the risk signals miss, and gives you an estimated miss rate. Report it as a range, because samples are small.
- **Couldn't read:** failed OCR, password-protected PDFs and unsupported attachments never go silently to Archive.
- **Outside Archive:** run the same deadline signals on Billing and Case Files. A deadline filed there is also missed.
- **Search:** "I know something came in" searches every folder and shows each item's routing history.

**Protected items** are a hard floor under all rules: court domains, plus whatever else the office lists, can't be auto-archived. A rule that tries shows the conflict in preview, and the item stays visible.

## 3. Previewing a rule change

The key view is a **diff of outcomes**, with dangerous changes first, instead of a list of matches.

```
┌─────────────────────────────────────────────────────────────────────────┐
│ EDIT RULE: Bulk notices                                Draft, not live  │
│ IF subject contains [Notice]  AND sender is not [a client ▾]  → Archive │
│ In words: "Archive anything titled Notice unless a client sent it."     │
├─────────────────────────────────────────────────────────────────────────┤
│ REPLAYED ON LAST 90 DAYS (3,120 items)                                  │
│                                                                         │
│  ⛔ 3 newly archived that someone had opened or replied to    [Review]  │
│  ⛔ 1 breaks a past hand correction                           [Review]  │
│  ⚠ 9 leave Urgent Deadlines                                   [Review]  │
│    38 other moves                                             [View]    │
│                                                                         │
│ EDGE CASES TO CHECK                                                     │
│  "Notice of Deposition" from opposing counsel   → Archive  ✗ [Exclude]  │
│  "Please notice the attached invoice"           → Archive  ✗ [Exclude]  │
│  Near miss: "NOTIFICATION of filing"            → not caught [Include]  │
│                                                                         │
│ ⓘ A replay only covers mail you've already received.                    │
│                  [Save draft]  [Start 7-day trial]  [Publish now…]      │
└─────────────────────────────────────────────────────────────────────────┘
```

- **Replay the whole rule set**, not the one rule, so ordering and overlap effects show up.
- **Show before → after for each item**, with the matched words highlighted.
- **Excluding is one click** from any example, and the counts update in place.
- **Choose edge cases** from near-boundary items, rare senders and past corrections, not from the most common matches.
- **Warn on breadth:** matching a public domain like gmail.com, a single common word, or far more items than the previous version.
- **Block Publish now** until ⛔ items have been reviewed. For changes that archive more or remove things from Urgent, make the trial the default.

## 4. Trial and watch

The replay covers the past. The trial addresses the paralegal's fear about next week.

```
┌─────────────────────────────────────────────────────────────────────────┐
│ TRIAL: Bulk notices v3                       Day 3 of 7 · not moving mail│
│ Would have changed 6 items:  5 look expected · 1 flagged                │
│  ⚠ new sender m.okafor@…  "Notice to vacate"  [Correct] [Wrong]         │
│                                   [Discard]  [Edit]  [Make live]        │
└─────────────────────────────────────────────────────────────────────────┘
```

- A trial never goes live just because time ran out. Someone has to press **Make live**.
- A trial with few or no matches says so: "Not enough mail to judge."
- For 14 days after going live, the rule's catches carry a "new rule" tag, and unusual ones enter the audit queue.
- **Roll back** restores the previous version and returns the affected items, except those someone has since handled by hand.
- Rule history shows who changed what, when and why.

**Permissions:** a paralegal can publish most changes. Changes that archive more, lower Urgent coverage or edit protected senders need attorney approval. A solo office can turn this off.

## Build order

1. "Why it's here", one-click move and undo, and the protected-sender floor
2. Risk-ranked audit queue and the "Couldn't read" tab
3. Replay diff and hand corrections as tests
4. Trial mode, watch period and rollback

**Measure:** misses found by the audit versus by someone stumbling on them, repeat misroutes after a correction, rules rolled back, and whether the audit queue actually gets cleared.

## To confirm before building

- **Does DocketFlow retain enough past mail and attachment text to replay 90 days?** Section 3 depends on it.
- **Can the classifier supply trustworthy signals and confidence?** If not, the "why" panel and risk ranking should lean on observable facts such as sender, dates and matter numbers.
- **Who owns the daily audit?** Without a named person and a backup, the queue will rot, especially over holidays.
