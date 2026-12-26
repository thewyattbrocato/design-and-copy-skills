**Assumptions:** DocketFlow only files; it never sends or deletes. A missed court or filing date is the worst outcome, and attorneys and paralegals share one queue. Names, counts and time limits below are placeholders.

**The promise to users:** *DocketFlow sorts what arrives. It never deletes, and it never archives anything it can't read or that trips a protection.*

## Core decisions

1. **Protections outrank rules.** Court and agency senders, known client contacts, date or deadline language and unreadable PDFs can't be auto-archived.
2. **Doubtful archives are held.** They go to a **Needs a look** queue. This adds one state to your four folders, and I think it's worth it.
3. **Every item records why it was filed.** Without that, a correction can't lead to prevention.
4. **Fixing, rule-writing and rule-testing share one preview.** People learn it once.

## 1. Home: what needs a person

```
DocketFlow ● Sorting · last item 4 min ago                     [Pause]
──────────────────────────────────────────────────────────────────────
NEEDS YOU
  ⚠ 2 urgent items not yet opened                              [Open]
  ? 5 held: might be archive, not sure                       [Review]
CHECK WHEN YOU CAN
  Archived since your last review: 38        [Audit]
  Rules on trial: 1 · 3 catches waiting      [See]
──────────────────────────────────────────────────────────────────────
Search all mail…          Rules          Change history
```

- **Interrupt** only for a new urgent item, or for sorting that has stopped.
- **Batch** held items and trial catches into one daily digest.
- **When paused,** show a banner: "Sorting is paused. New mail is staying in the inbox, unsorted. [Resume]"

## 2. Fixing a bad sort

Every item carries a one-line reason and a **Wrong place?** control.

```
"Re: Hartley — revised hearing notice"          In: Archive
Why: rule "Newsletters" matched "unsubscribe" in the footer
──────────────────────────────────────────────────────────────
1. Move it to   [Urgent] [Case Files] [Billing]

2. ✓ Moved to Urgent.  [Undo]
   Should this happen again?
   ( ) Just this one                          ← default
   ( ) Always treat this sender this way
   ( ) Change the "Newsletters" rule that caused it
   ( ) Not sure: flag for rule review
                                  [Preview effect]
```

- **The item moves first.** The urgent fix never waits on a rule decision.
- **The cause decides the offer.** If a rule did it, offer to edit that rule. If the classifier's judgment did it, offer a sender or matter rule. Don't stack new rules on top of a broken one.
- **Repeats prompt a rule.** After two matching corrections: "You've moved 2 notices from this court out of Archive. Always treat them as urgent? [Preview] [No]"
- **The result is stated exactly.** "Saved. Future mail from this sender goes to Urgent. 3 older items are still in Archive. [Review them]"

## 3. Auditing archived and missed items

Sort by risk, not date. Confidence alone isn't enough, because the sorter can be confidently wrong.

```
AUDIT · Archive        Since your last review ▾        Search…
[Risky 6]  [Held 5]  [Spot check 10]  [All 38]
──────────────────────────────────────────────────────────────
⚠ County Clerk · "Notice of…"       has a date: Jan 9
   Why: rule "Bulk mail"            [Rescue ▾] [Correct as is]
⚠ m.okafor@… · "quick question"     sender's domain matches a client
   Why: looked like marketing       [Rescue ▾] [Correct as is]
──────────────────────────────────────────────────────────────
Reviewed 2 of 6 risky                        [Next item →]
```

- **Risky:** items with near-protection signals, such as a partial client match, a date or a first-time sender.
- **Spot check:** a random draw from *confident* archives, to catch errors nothing else flags.
- **Search:** covers everything, including attachment text, for "I know they sent it."
- **Rescue:** opens the same correction panel as above.
- **Ownership:** name one person per day for this queue, with a backup. Otherwise everyone assumes someone else checked it.

## 4. Previewing a rule before it goes live

The paralegal writes a sentence with editable parts, and DocketFlow restates it:

> Send to **Billing** when **the sender is Lakeside Reporting** or **the subject contains "invoice"**, except **mail from clients**.

```
PREVIEW against the last 90 days                 compared with today
──────────────────────────────────────────────────────────────────────
⛔ TOUCHES PROTECTED MAIL (2)        decide each before turning on
   J. Hartley (client contact's personal address) · "invoice question"
      Matched: subject contains "invoice"      [Exclude sender]
⇄ WOULD MOVE (14)                    all listed, grouped by sender
   9 Lakeside (Archive → Billing) · 5 from 4 other senders  [Expand]
≈ BARELY MATCHES (3)                 only one weak condition met
○ BARELY MISSES (4)                  e.g. "Inv. #2201" from Lakeside
──────────────────────────────────────────────────────────────────────
[Narrow the rule]      [Start trial]      [Request attorney approval]
```

- **Show every item that would move,** grouped by sender. A random sample can hide the one client email.
- **Clicking a match highlights the words that triggered it,** with "Exclude things like this."
- **Editing the sentence updates the groups** and marks what changed since the last draft.
- **Overlaps are spelled out:** "The 'Court notices' rule wins on 2 of these."

### The trial, which covers next week

A preview only shows past mail, so a new or edited rule starts on trial (try 7 days):

- It **labels matches without moving them**: "New rule would send this to Billing. [Agree] [No]"
- At the end, it shows what it caught, especially **senders that weren't in the preview**.
- Someone must turn it on. An unreviewed trial doesn't go live on its own.
- Urgent fixes can skip the trial, but only for narrow rules that move mail *into* Urgent.

**Approval:** I'd require an attorney only for rules that archive, move mail out of Urgent or override a protection. Paralegals can turn on the rest.

## 5. Rolling back

```
RULE: Vendor invoices · Live since Jan 4 · edited by Dana
Moved 23 items · 2 corrected by hand          [Turn off]  [Edit]
Turn off and also: [✓] put back the 21 items nobody has touched since
```

Hand-corrected items stay where people put them. Change history records who changed what, with before and after wording.

## What to test first

- **Can a user explain why an item was misfiled,** and stop a repeat, without help?
- **Can a paralegal spot a planted client email** in the preview?
- **Does anyone actually work the audit queue after two weeks?** If not, shrink Risky and Spot check until they do.
- **How often do protections and holds fire?** If Needs a look floods, people will rubber-stamp it.
