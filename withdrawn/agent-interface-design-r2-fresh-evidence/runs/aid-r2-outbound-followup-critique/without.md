**Don't build this as specced.** The idea is good, because slow follow-up does lose remodeling jobs. But the spec sends messages in the contractor's name with no preview, limits or way to stop them, and tells the contractor only after it's done.

## What breaks

**1. "Haven't replied" is usually unknowable or wrong**
- The homeowner called, texted the estimator's personal cell, or booked a site visit in person. The CRM sees silence and nags someone who is already engaged.
- A spouse replied from another address.
- **The contractor never sent the quote.** The homeowner is waiting on *you*, and gets a "just checking in!"
- They declined, hired someone else or complained, but nobody updated the record.

**2. Turning on the toggle could be a disaster**
Every unanswered lead from the past two years may qualify at once. Contractors will message dead leads, past customers and duplicate records in one burst, and you can't unsend any of it.

**3. Texting carries legal and deliverability risk**
- Requesting a quote isn't necessarily consent to automated texts. TCPA and stricter state laws need counsel review before launch.
- You need consent records, opt-out handling (STOP and plain "please stop texting me"), quiet hours in the recipient's time zone, and A2P 10DLC registration for US business texting.
- Follow-up emails need sender identification and a working unsubscribe.

**4. Timing and volume are undefined**
- "3 days" from what? A Friday quote triggers on Monday. A December 22 quote triggers today, Christmas.
- Does it repeat every 3 days forever? Do the text and email fire together?
- A homeowner with a kitchen lead and a bathroom lead gets two of each.

**5. "Done!" arrives too late and may be false**
The message has already gone, so the contractor can only watch. "Followed up" may also mean a bounced email or a carrier-filtered text. With 15 leads, the pushes become noise and get muted, including the important ones.

**6. Thumbs-down teaches nothing**
It could mean wrong person, wrong time, bad wording, already called them, or never automate this. Nothing says what changes afterward, and it doesn't stop the next send. "Learns over time" is a promise with no mechanism behind it.

## What it needs instead

**Default to draft and approve.** On day 3 (business days), the contractor gets one morning digest: "4 follow-ups ready." Each shows the recipient, channel, exact message, and why it qualified ("Quote sent Tue, no logged reply"). Actions are **Send**, **Edit**, **Snooze** and **I already talked to them**.

**Make eligibility strict.** Send only if all of these are true:
- The quote is marked sent and the lead is still open.
- No inbound or outbound contact is logged since.
- Consent exists for that channel.
- The lead entered this state *after* the feature was enabled.

Re-check at the moment of sending, because a reply may have arrived after drafting.

**Set hard limits.** For example, at most 2 follow-ups per homeowner (not per lead), one channel at a time, daytime only, no holidays. Any reply stops the sequence and hands it to a person.

**Make setup more than a toggle.** It should cover the sender name and number, editable templates, timing, channels, who can approve, and a preview of which leads qualify. Add per-lead exclusion and a global pause.

**Earn autopilot.** After a contractor has approved a number of drafts mostly unedited, offer automatic sending as an opt-in. Show a scheduled queue with a window to cancel.

**Report status honestly.** Log Scheduled, Sent, Delivered, Failed and Replied. Push only for replies and for failures that need action.

**Replace thumbs-down with actions that do something:** "Stop for this lead," "Already contacted," "Wrong info," "Edit template." Each has an immediate, visible effect.

A starting message: *"Hi Dana, this is Mike at Oakline Remodeling. Any questions on the kitchen quote I sent Tuesday? Reply STOP to opt out."* Don't have it pose as a freshly typed personal note if nobody saw it.

## Scope for v1

Ship email and text **drafts with approval**, eligibility rules, opt-outs, limits and the activity log. Leave out autopilot and learning. If consent or 10DLC isn't ready, launch with email only.

## Questions for the PM before estimating
1. Which replies can we actually detect today? If calls and personal texts are invisible, auto-send isn't safe.
2. Do we reliably know when a quote was sent?
3. What consent does the quote request form capture now?
4. What's the success measure? I'd use replies and booked jobs per follow-up, with opt-outs and complaints as guardrails, not messages sent.
