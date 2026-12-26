# DocketFlow: review and rule-tuning design

Three principles drive the design:

1. **Every sort explains itself.** A user can't prevent an error if they can't see what caused it.
2. **Fixing an item and changing future behavior are separate steps.** The fix is instant. Prevention is optional and previewed.
3. **Errors aren't equal.** A newsletter in Case Files is a nuisance. A hearing notice in Archive is potential malpractice, so anything that hides mail gets more friction.

Names and numbers below are invented.

## 1. Fixing a bad sort

**Flow:** open item → see why → move it (done) → optionally prevent a repeat → preview → publish.

```
┌ Notice of Hearing: Ruiz v. Harmon ──────────────────────────────────┐
│ From notices@countycourt.example · Received Dec 18 · PDF (2 pages)  │
│                                                                     │
│ ⚠ ARCHIVED for 7 days. Mentions a hearing on Jan 8 (14 days away).  │
├──────────────────────────────┬──────────────────────────────────────┤
│ [document preview, with the  │ WHY IT WENT TO ARCHIVE               │
│  date and case number        │ Rule 12: subject contains "Notice"   │
│  highlighted]                │ Added by Dana, Nov 3                 │
│                              │                                      │
│                              │ Also noticed, but overruled:         │
│                              │  • Court sender   → suggests Urgent  │
│                              │  • Future date    → suggests Urgent  │
├──────────────────────────────┴──────────────────────────────────────┤
│ Move to: [Urgent Deadlines] [Case Files] [Billing]                  │
│ ☑ Add Jan 8 to deadlines (confirm date)   Assign to: [M. Okafor ▾]  │
└─────────────────────────────────────────────────────────────────────┘
```

After the move, a panel asks **"Should this happen again?"** It offers remedies based on the actual cause:

| Cause | What the user sees | Offered remedy |
|---|---|---|
| Rule too broad | "Rule 12 caught this" | Add an exception or narrow the rule |
| No rule, classifier judgment | "No rule applied" | Create a rule, or save as a correction example |
| Two rules conflict | "Rules 4 and 12 both matched; 12 won" | Change priority |
| Content misread | "We couldn't read the date on page 2" | Report the extraction failure; hold similar scans for review |
| Genuine one-off | n/a | "Just this one" |

```
┌ Moved to Urgent Deadlines ✓                                  [Undo] ┐
│ Should this happen again?                                           │
│ (•) Stop Rule 12 from archiving anything from court senders         │
│ ( ) Stop Rule 12 from archiving anything with a future date         │
│ ( ) Edit Rule 12 myself                                             │
│ ( ) Just this one                                                   │
│                                                                     │
│ Rule 12 has archived 30 other items from court senders.             │
│                              [Review those 30]  [Preview change →]  │
└─────────────────────────────────────────────────────────────────────┘
```

"Review those 30" matters most here. One discovered miss usually means there are others, and fixing the rule alone leaves them buried.

Don't promise that a correction example will prevent recurrence. Label it "helps future sorting, not guaranteed." Only rules get deterministic language.

## 2. Auditing archived and missed items

There are two different jobs here: routine checking, and hunting for a specific missing thing.

### Archive check (routine, about 5 minutes)

```
┌ Archive check · Dec 18–25 ──────────────────────────────────────────┐
│ 412 archived · 9 flagged as risky · 20 random spot-checks           │
├─────────────────────────────────────────────────────────────────────┤
│ RISKY (review all)                               Why flagged        │
│ ▸ Court clerk · "Notice of Hearing"              court + date       │
│ ▸ j.ruiz@… · "Fwd: papers I got today"           client + "served"  │
│ ▸ scan_0093.pdf                                  unreadable         │
│                          [Keep archived]  [Move ▾]  (per row)       │
├─────────────────────────────────────────────────────────────────────┤
│ SPOT-CHECK (random, so we can catch what the flags miss)     0 / 20 │
│ ▸ …                                                                 │
├─────────────────────────────────────────────────────────────────────┤
│ Last 8 weeks: 160 spot-checked, 1 miss found                        │
└─────────────────────────────────────────────────────────────────────┘
```

- **Risk flags:** known client or opposing party, court sender, date or deadline language, open case number, low confidence, first-time sender, unreadable attachment.
- **Random sample:** flags only find what you already suspect. Report it honestly: zero misses in 20 items still allows a miss rate of up to about 15%. Never show a green "Archive is clean."
- **Ownership:** each check has an assignee and a sign-off. An overdue check appears on the attorney's home screen.

### "I can't find something"

A single search across all four buckets **plus** items that failed to process, such as password-protected PDFs, bounced uploads and OCR failures. Each result shows its current location, the reason, and who has moved or opened it. An empty result says what was searched and since when, then suggests checking the mail server or spam filter.

## 3. Previewing a rule change

Every rule create, edit, delete or reorder goes through this screen. It replays the change through the **whole pipeline, including rule priority**, and shows only what would differ.

```
┌ New rule: subject or body contains "invoice" → Billing ─────────────┐
│ Tested on last 90 days                                              │
│ 132 match · 85 already in Billing · 47 WOULD MOVE                   │
│                                                                     │
│ From Urgent 4 ⛔    From Archive 2    From Case Files 41 ⚠          │
├─────────────────────────────────────────────────────────────────────┤
│ CHECK THESE FIRST                                                   │
│ ⛔ "Invoice question, also I was served today"       Urgent→Billing │
│ ⚠ "Exhibit C: disputed invoices" (Harmon)             Files→Billing │
│ ⚠ Client reply quoting an old invoice footer          Files→Billing │
│   each: [Correct move] [Wrong, exclude things like this]            │
│                                                                     │
│ Grouped: 28 from clients · 11 from vendors · 8 other     [See all]  │
├─────────────────────────────────────────────────────────────────────┤
│ SUGGESTED TIGHTER VERSION                                           │
│ Sender is a known vendor AND has "invoice"       47 moves → 11      │
│                                                   [Compare]         │
├─────────────────────────────────────────────────────────────────────┤
│ [Save draft]  [Start 7-day trial]  [Publish: blocked, 4 Urgent]     │
└─────────────────────────────────────────────────────────────────────┘
```

- **Order by danger, not date:** leaving Urgent, then entering Archive, then client mail, then everything else. Show distinct patterns before near-duplicates.
- **Show the other direction:** narrowing or deleting a rule lists what it would *stop* catching and where that would land.
- **Protected examples:** any item a human has corrected becomes a test. A change that would re-break one says so by name.
- **Safety floor:** a rule alone can't move court or deadline-flagged mail out of Urgent or into Archive. An attorney can override for a specific sender, with a recorded reason.
- **Sparse history:** if there are only a few matches, say "Too little history to judge" instead of showing a reassuring zero.

### Trial and publish

A preview only covers the past, so it can't settle the "next week" fear. **Trial mode** does: the rule tags what it *would* move, but moves nothing.

```
Rule 18 · TRIAL day 4 of 7
Would have moved 6 · 5 confirmed · 1 marked wrong        [Edit] [Discard]
```

After publishing, the rule **pauses itself** and notifies its author if it matches far more than forecast, or catches court or deadline mail. While paused, matches follow the previous routing. Every version has **Revert**, which restores moved items, but skips any a person has since handled and lists them.

## What engineering needs first

- **A decision trace per item:** rules evaluated, winner, classifier signals, confidence and rule-set version. All three workflows depend on it, and it's hard to backfill.
- **Replayable history:** stored extracted text and signals, so previews run against what the system actually saw.
- **An event log** of moves, views, rule edits and overrides.

**Suggested build order:** decision trace and fix drawer, then safety floor, rule preview, Archive check, and trial mode.

## Decisions for you

1. **Who can publish?** I'd let paralegals publish most rules, and require attorney approval for anything that archives or moves mail out of Urgent.
2. **How long may you retain extracted text for replay?** Client confidentiality and firm retention policy may limit the 90-day window.
3. **Who owns the Archive check in a two-person office?** If nobody does, send a short daily digest of only the risky items.

To test this, give a paralegal the "invoice" rule and see whether they spot the served-papers email before publishing. I can also turn these screens into a clickable prototype.
