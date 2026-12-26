**Don't build this as written.** It gives software permission to speak in a contractor's name to their prospects, and the only controls are an on/off switch and a complaint button that works after the damage is done.

## What breaks

**1. The trigger is wrong.** "Requested a quote and hasn't replied in 3 days" doesn't tell you who owes whom a response.

- The homeowner submits a request, the contractor hasn't sent the quote yet, and on day 3 we nudge the homeowner for not replying.
- They replied by calling, texting the estimator's personal phone, or talking at a site visit. The CRM sees silence.
- They have an appointment booked for next Tuesday, already signed, declined, or are upset about something.
- A spouse replied from a different email address.
- One homeowner has two quote records and gets two messages.

**2. The toggle can cause a mass send.** When someone flips it on, every stale lead may qualify at once, including people from last year. "Allow Auto Follow-Up" doesn't say who gets contacted, how often, on which channel, or with what words.

**3. Nothing says when it stops.** Does it send every 3 days forever? Does a reply cancel a queued message? What about 2 a.m., Sundays, or today, Christmas?

**4. Texting carries legal exposure.** A quote request is not automatically consent to automated texts, especially ones that could count as marketing. You need legal review covering:

- TCPA and stricter state laws, including consent records and quiet hours
- Opt-outs (STOP and plain-language equivalents such as "please quit texting me"), applied across the CRM
- CAN-SPAM for email
- A2P 10DLC registration for business texting, without which carriers may block messages

**5. "Done!" arrives too late.** The user learns what was said after the homeowner does. There's no preview, cancel, or delivery status, and "Done!" may be false if the text bounced. At 30 leads, it's also 30 pushes, so people mute notifications and miss actual replies.

**6. Thumbs-down has no meaning.** It could mean wrong person, wrong time, bad wording, "I already called them," or "never do this." One tap can't separate those, and it doesn't stop the next message. "Learns over time" promises behavior nobody has specified, and a small contractor may never produce enough signal to learn from.

## What it needs instead

**Eligibility rules, visible to the user.** Send only if all of these are true:

- The quote has actually been sent
- There has been no inbound or logged contact since
- No appointment or next step is scheduled
- The lead is open, not paused, and has valid consent for that channel

Recheck at the moment of sending.

**Approve-first by default.** Show a daily queue:

> **3 follow-ups ready**
> Dana R. · Kitchen quote sent Dec 18 · No reply logged · Text
> *"Hi Dana, it's Mike at Ridgeline. Any questions on the kitchen quote?"*
> [Send] [Edit] [I already talked to them] [Don't follow up]

Autopilot can be an opt-in upgrade once users have seen enough drafts to trust it. It should still have a visible scheduled state and a cancel window.

**Real setup, not one toggle:**

- Editable templates in the contractor's voice
- Channel choice (one per touch, not email and text together)
- Delay, a cap such as two follow-ups, and sending hours in the homeowner's time zone
- A preview of who qualifies now, with existing leads excluded unless selected

**Controls where people work:** pause on each lead, pause all, and an owner-level permission for enabling automation. Define whose name and number each message comes from.

**Replies end the sequence.** Route them to the assigned person and notify immediately. That notification matters far more than "we sent something."

**An honest activity log** with scheduled, sent, delivered, failed, replied, and cancelled states, the exact message, and why it was sent.

**Specific feedback instead of a thumb:** "Already contacted," "Wrong timing," "Wrong wording," "Don't contact again." Each should have an immediate, predictable effect. Drop "learns over time" from the pitch for now.

## What I'd ship first

Email only, approve-first, one follow-up, with the eligibility rules, cancel on reply, and a log. Add texting after consent capture and opt-out handling exist, then autopilot.

Measure reply and booking rates against leads without follow-ups, plus edit rate, dismissal reasons, opt-outs, and complaints. Messages sent is not a success metric.

## Answer before engineering starts

1. Can we reliably tell that a quote was sent?
2. What share of homeowner contact happens outside TrellisCRM? If it's large, full autopilot is unsafe.
3. What consent language is on the quote request form today?
4. Have contractors asked for automatic sending, or for help remembering to follow up? The second is a much cheaper and safer feature.
