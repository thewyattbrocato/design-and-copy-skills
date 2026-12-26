**I wouldn't build this as specced.** It lets software speak to a contractor's prospects in the contractor's name, and they find out only after it's sent.

## What breaks

**1. The first flip of the toggle**
"Haven't replied in 3 days" matches every old quiet lead. Someone turns it on Monday, and homeowners from last spring, including ones who hired someone else, get texted at once. This is the first thing I'd fix.

**2. "Hasn't replied" is often false**
The CRM only sees what flows through it. The homeowner may have:
- called the office, or texted the estimator's personal phone
- booked a site visit
- emailed from a spouse's address
- said no in person

Each one gets a "just checking in!" that makes the contractor look like they aren't paying attention. The spec also doesn't say whose turn it is. If the homeowner asked for a quote and *the contractor* never sent it, the system chases the customer for the company's own delay.

**3. Nothing says when to stop**
Is it one message or one every 3 days? Does it stop on reply, booking, lost or opt-out? What if one homeowner has two quote records, or a reply arrives a minute before the send?

**4. Legal and deliverability**
Automated texting can fall under the TCPA and stricter state laws, and asking for a quote doesn't necessarily grant consent for it. You need consent records, STOP handling, quiet hours in the recipient's time zone, and A2P 10DLC registration for US business texting. Email has CAN-SPAM duties. Get counsel involved before engineering estimates this.

**5. "Done! Followed up with Dana"**
- It doesn't say what was sent, on which channel, or whether it arrived.
- It can't be undone.
- "Done!" is wrong if the text bounced or hit a landline.
- Twenty of these a day and users mute notifications, including the one that says Dana replied.

**6. Thumbs-down teaches nothing**
It could mean wrong person, bad timing, bad wording, already talked, or never automate this client. It arrives after the damage, and the spec defines no behavior that changes. A user will reasonably assume "don't do that again," then watch it happen again.

## What it needs instead

**Setup, not a bare toggle**
- Show the actual message per channel, editable, with sender name and reply destination.
- Set delay, send window and a maximum (I'd start with one follow-up).
- Apply only to leads that become eligible *after* enabling. Older ones are opt-in, from a reviewable list.

**Strict eligibility**
- A quote was sent, and no activity has occurred in either direction.
- Consent exists for that channel.
- The lead isn't booked, won, lost, paused or opted out.
- Recheck all of this at send time.
- Default to one channel, not email and text together.

**Review before send**
A daily "5 follow-ups ready" queue with **Send, Edit, Skip, I already talked to them**. Offer full auto later, per user, once they've approved enough unchanged. In auto mode, show scheduled sends in advance with a cancel option.

**Controls on the lead**
"Follow-up scheduled Tue 10am" with **Pause** and **Never for this contact**.

**Honest status and quieter alerts**
Log the exact text and whether it was scheduled, sent, delivered or failed. Push for replies and failures that need action; put routine sends in a digest.

**Explicit feedback**
Replace the thumb with the reasons behind a skip, each with a visible effect: "Already talked" logs contact, "Not this person" excludes them, "Wording" opens the template. Drop "learns over time" unless someone can say what it learns.

## What I'd ship first

Quote-sent trigger, one channel (email is the lower-risk start), editable template, approval queue, stop conditions and activity log. Then add texting once consent capture and registration are in place, and auto-send after that.

Measure replies and booked visits against leads without follow-up, plus opt-outs, skip reasons and failed sends. Messages sent is not a success metric.

## Questions for the PM
1. Which event starts the 3-day clock?
2. Which calls and texts can TrellisCRM actually see?
3. What consent does the current quote form capture?
4. Who is the sender when a lead has both a salesperson and an estimator?

The underlying idea is good, since quotes that go quiet are worth chasing. The promise to make is "you won't forget a lead," not "we'll talk to your leads for you."
