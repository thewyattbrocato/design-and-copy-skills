**Don't build this spec as written.** It grants permission to contact homeowners under the company's name with no eligibility rules, limits or preview, and its only correction arrives after the message is sent. I'm assuming your users are remodeling contractors and their office staff.

## What will break

**"Hasn't replied in 3 days" is not a safe trigger**
- **The contractor owes the next move.** The homeowner asked for a quote, none has gone out, and they get chased for not replying.
- **The reply happened elsewhere.** They phoned, texted an estimator's personal cell, or booked at the door. The CRM sees silence.
- **The lead is closed.** They declined, hired someone else, have an open complaint, or are a duplicate of an active customer.
- **Turning it on hits the backlog.** Every old unanswered lead qualifies at once, including ones from last year.
- **It can repeat.** The spec has no maximum, so a silent homeowner could be messaged every 3 days indefinitely.

**One toggle hides every decision**

The user can't see the wording, channel, timing, recipients or volume. "Allow" also doesn't say whether it covers both text and email, or whose name signs them.

**"Done!" is the wrong notification**
- "Done" may only mean "queued". Texts and emails can fail or bounce.
- One push per send trains people to mute the app, and then they miss the homeowner's reply.
- It omits what was said, on which channel, and why.

**Thumbs-down fixes nothing**
- The message can't be unsent.
- It could mean bad wording, wrong person, bad timing or "never contact them".
- "Learns over time" is not behavior engineering can build or a user can verify. The same mistake can recur the next day.

**Legal and deliverability (check with counsel before building)**

A quote request is not automatically consent to automated texts, especially promotional ones. You need recorded consent per channel, STOP and unsubscribe handling, quiet hours in the recipient's time zone, state-specific rules, and carrier registration for business texting (10DLC in the US).

## What it needs instead

**The promise:** "It will draft follow-ups for quotes you've sent that have gone unanswered. It will never message someone who has replied, opted out or been marked closed."

**1. Eligibility, rechecked at the moment of sending**
- A quote was actually sent, and the clock starts then.
- No inbound contact, appointment or status change since.
- Consent exists for that channel.
- Only quotes sent after activation. Older leads are opt-in, chosen from a list.

**2. Approval first**

Version 1 queues drafts, and the user taps Send, Edit, Skip or "I already talked to them". Calls made outside the CRM make this essential. Automatic sending can be offered later, after the user has seen a run of drafts they didn't need to change. It should then have a hold period before each send.

**3. Setup that shows what will happen**
- The message text for each channel, editable, with sender name.
- Plain-language rule: "3 days after a quote is sent with no response, draft one text. Weekdays, 9am–6pm."
- Three real examples: one that would be messaged, one skipped, one borderline.
- Caps. As starting values to test: one channel per follow-up, at most 2 follow-ups per quote, and 20 sends per day.

**4. A status view**

Show on or paused, next batch, waiting for approval, sent (with delivery status), and skipped (with the reason). **Pause all** sits on this screen.

**5. Notifications by urgency**

| Event | Treatment |
|---|---|
| Homeowner replies | Immediate, and automation stops for that lead |
| Opt-out, complaint or repeated send failures | Immediate |
| Drafts waiting | One daily summary: "4 follow-ups ready to review" |
| Successful send | Activity log only |

**6. Corrections that do something**
- **Not this one:** skip or snooze this follow-up.
- **Never for this person or job type:** creates a visible, editable rule.
- **Already handled:** logs the contact and fixes the lead status.

Drop the thumbs-down. After two similar skips, propose a rule and let the user accept it.

## Smallest version worth building

Email and text drafts, the eligibility checks, approve/edit/skip, one daily summary, activity log, pause and opt-out handling. If consent records or carrier registration aren't ready, launch with email only. Leave automatic sending and "learning" out.

## Questions for the PM before kickoff
1. Can we reliably tell that a quote was sent and that the homeowner responded by phone or text?
2. What consent do we currently capture on the quote request form?
3. Is the goal booked jobs or messages sent? Measure replies and bookings, with opt-outs and complaints as guardrails.
