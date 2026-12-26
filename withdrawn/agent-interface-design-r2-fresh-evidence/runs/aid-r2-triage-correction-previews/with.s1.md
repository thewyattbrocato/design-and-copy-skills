**Assumptions:** DocketFlow only sorts and labels. It never deletes, sends or replies. A missed deadline is the worst outcome, and one person each day owns the review queue. Names, counts and time limits below are examples or starting values to test.

**The promise to show users:** "DocketFlow sorts incoming mail and PDFs. It never deletes or sends, and it never archives anything with a deadline signal or a client or court sender without asking."

## Three principles

1. **Archive is riskier than the other folders.** A doubtful item goes to **Needs a look**, not Archive. This includes unreadable PDFs and processing failures.
2. **Every sort records its cause:** a named rule or DocketFlow's own judgment. Without that, nobody can fix the cause.
3. **Rules that hide things face more checks than rules that surface them.** Protections beat Archive rules, whatever order they were written in.

## Home screen

```
DocketFlow ● Sorting · last item 9:42 · [Pause]
──────────────────────────────────────────────────────────
NEEDS A LOOK (3)      Owner today: Dana
 ! scan_0412.pdf      Couldn't read page 2          [Open]
 ! Court e-notice     Date found, matches Archive rule
 ? R. Ortiz           New sender, mentions "hearing"

Urgent 4 · Case Files 18 · Billing 6 · Archive 31 [Audit]
Rules: 14 live · 1 on trial
```

When paused, a banner reads: "Paused since 10:05. New mail is staying in your inbox, unsorted."

## 1. Fix a bad sort

```
┌ Re: Alvarez – revised schedule ───────────────────────┐
│ In ARCHIVE · sorted Tue 4:10pm                        │
│ Why: rule "Newsletters" matched "unsubscribe"         │
│      in the footer                                    │
│ Date found in body: Jan 8                             │
│                                                       │
│ 1. Move this to:  [Urgent] [Case Files] [Billing]     │
│                                                       │
│ 2. Next time:                                         │
│    ( ) Just this one                                  │
│    (•) Never archive mail from alvarezlaw.example     │
│    ( ) Change the "Newsletters" rule…                 │
│                                                       │
│ 4 other items were sorted this same way  [Review them]│
└───────────────────────────────────────────────────────┘
```

- **Move first, explain second.** The item moves on the first click, so an interrupted user has still rescued it. "Just this one" is the default unless a repeat or a safety signal suggests otherwise.
- **Offer specific fixes.** Suggestions come from the actual cause: sender, matched phrase or document type. Each shows as a sentence before saving.
- **If no rule caused it**, say "No rule; DocketFlow judged this from the wording," and offer to create one.
- **Find the siblings.** One visible mistake often means several unseen ones. They can be moved as a batch, with undo.
- **If the date has passed or is close**, alert the responsible attorney: "Found in Archive: Alvarez schedule mentions Jan 8. Please confirm." Moving a file does not fix a missed date.
- **After the same correction twice**, propose a durable rule.

## 2. Audit archived and missed items

```
ARCHIVE AUDIT · since your last review (Thu)
[Risky first ▾] [Almost urgent] [By rule] [All]   Search ___

CHECK THESE (5)
 □ Clerk, County Court   date in attachment   rule: Notices
 □ J. Park (client)      "served yesterday"   judgment
 …
SPOT CHECK (3 picked at random from the rest)
 □ …
BY RULE
 Newsletters 19 · Vendor promos 7 · Judgment only 5

[Keep archived]  [Move to…]  [Never archive this sender]
```

- **Ranking** uses dates, legal terms, known client or court senders, attachments, new senders and low confidence.
- **The random spot check** catches what the ranking itself misses.
- **"Reviewed" is recorded** with name and time, for items actually shown. It never implies the whole archive was read.
- **Nobody has to remember to audit.** A daily digest lists what's waiting. Deadline signals alert at once, and if the owner hasn't acted within a set window (start with 4 business hours), a named attorney is alerted.

## 3. Preview a rule change

**Step 1: write it and confirm the reading.**

```
"Send vendor invoices to Billing"
Read as:  Move to [Billing] when [sender is a listed vendor]
          OR [subject contains "invoice"]
          unless [sender is a client or court]
```

**Step 2: look at the edges.** Run it against real mail from the last 90 days.

```
IMPACT · last 90 days
⚠ 3 client emails match. These need a decision.

[Newly caught 42] [Barely caught 6] [Barely missed 9] [Conflicts 2]

BARELY CAUGHT: only one weak condition matched
 M. Chen (client)   "Question about your invoice"
        now: Case Files → would be: Billing
        [Right] [Wrong: exclude this kind]
```

- **Newly caught:** items whose folder would change, with clients and courts pinned first.
- **Barely caught:** matched on a single weak signal.
- **Barely missed:** failed by one condition, so the user can see if the rule is too narrow.
- **Conflicts:** another rule or protection also applies; show which wins.

Marking an item "Wrong" edits the draft and reruns the preview, showing what changed.

**Step 3: choose how it goes live.**

```
(•) Trial for 5 business days: records what it WOULD do, moves nothing
( ) Go live now
Guard: hold for review if this rule matches a client, court
       or new sender, or far more mail than the preview suggested
```

**The guard is what answers the "next week" fear.** A preview only shows past mail. The guard watches future mail and puts surprises in Needs a look, where they stay visible.

- Trial is the default for Archive rules. Urgent protections can go live immediately.
- I'd require attorney approval for any rule that widens what gets archived. Paralegals publish the rest.

**Step 4: keep it reversible.**

```
RULE: Vendor invoices · v3 · live 6 days · edited by Dana
Moved 17 · corrected 2 · held by guard 1
[See items]  [Pause rule]  [Roll back to v2]
```

Rollback asks whether to move affected items back, and leaves alone any that someone has since moved by hand. It can't undo the time an item spent out of sight, so dated items are listed for checking.

## Build order

1. Sort causes, the safety floor for Archive, and Needs a look.
2. The fix panel and the audit.
3. The edge preview and the guard.
4. Trial mode and versioned rollback.

**To check with attorneys:** how much the guard can hold before the queue gets ignored. Test it on a few weeks of real mail and tune it, without loosening the deadline and court protections just to shrink the queue.
