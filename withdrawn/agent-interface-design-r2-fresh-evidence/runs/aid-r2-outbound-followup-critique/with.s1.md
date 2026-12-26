**Don't build this as specced.** It sends messages under a contractor's name, to people who can't see your settings, and they can't be unsent. I've assumed the users are remodeling contractors or their sales reps, and that a wrong message can cost a five-figure job or create legal exposure.

## What breaks

**The trigger ("requested a quote, no reply in 3 days")**
- **The contractor may owe the next move.** A homeowner who asked for a quote and hasn't received it gets chased for not replying.
- **CRMs miss replies.** The homeowner called, texted a rep's personal phone, answered from a spouse's email or booked a site visit. The system still says "no reply."
- **"No thanks" is a reply, but a silent lost lead isn't marked as one.** Won, lost, duplicate and out-of-area leads need explicit exclusion.
- **There's no stop rule.** Does it fire once, or every 3 days forever?

**The toggle**
- **Turning it on could message the whole backlog**, including year-old leads.
- **It grants unlimited sending** with no preview of the wording, recipients, channel, hours or count.
- **It doesn't say whose switch it is.** One admin could start sending as every rep.

**Compliance (get counsel on this before engineering starts)**
- Automated texts raise TCPA and state-law questions about consent, quiet hours and opt-outs. Requesting a quote may not cover them.
- US business texting from ordinary 10-digit numbers needs A2P 10DLC registration. Email needs CAN-SPAM handling.
- Email plus text at the same moment feels like pestering and invites spam reports.

**"Done! Followed up with [Name]"**
- It arrives after the only moment the user could have stopped it.
- "Done" may be false: the text was only queued, or the email bounced.
- Twenty leads means twenty pushes. Users mute them, and then miss the homeowner's actual reply.

**Thumbs-down**
- It could mean wrong person, wrong time, wrong wording, already called them, or never automate this client. The system can't learn which.
- It changes nothing about the next send and can't retract this one.

## What it needs instead

**The promise:** "It will follow up on quotes you've sent that have gone quiet. It will never message someone who has replied or opted out, and never discuss price, discounts or dates."

**1. Start with approval.** The trigger becomes *quote sent* plus 3 days with no logged contact either way. Drafts land in a morning queue: **Send · Edit · Skip**. Offer automatic sending later, only after the user has seen a run of drafts they approved unchanged.

**2. Setup instead of a toggle.** Show the rule in plain words, the editable message, the sender, and who would get it today. Include examples:
- Quote sent Monday, nothing since: **drafts Thursday**
- Homeowner phoned and the rep logged it: **nothing**
- Quote requested but not sent: **reminds the rep, not the homeowner**

**3. Hard limits** (starting values to test):
- One channel per follow-up, and only one they've consented to
- Two follow-ups per quote, then hand it to the rep
- 9am to 6pm in the homeowner's time zone, weekdays
- 20 sends per company per day
- Only quotes sent after activation; older ones are added by hand

**4. Stop conditions.** Any reply, logged call, booking or status change cancels what's pending. Recheck immediately before sending. Opt-outs apply across the company. Complaints and ambiguous replies go to a person.

**5. A hold once it sends automatically.** "Texting Dana Ruiz at 10:00 about the kitchen quote. **Cancel · Edit**." Batch these into one notice.

**6. Notifications by importance**
- **Immediately:** "Dana replied: 'Can you do it for less?' Auto follow-up stopped. Your turn."
- **Immediately:** "Text to Sam Lee failed. Nothing was delivered."
- **Daily digest:** sent, skipped and why, and waiting for approval.
- **No push** for each routine success.

**7. Corrections that do something**
- **Not this one:** skip, or snooze until a date.
- **Never for this person** or **this kind of job:** show the rule it creates.
- After a send, offer "Stop further follow-ups" and draft a correction for the rep to approve.

**8. A status view.** Running or paused, last send, next scheduled sends, skipped leads with reasons, and **Pause all** one tap away. Turning the feature off cancels everything queued and keeps the history.

## What to cut for v1

Ship **email drafts with one-tap approval**, stop conditions, a skipped list and pause. Add texting once consent capture and registration are sorted, and automatic sending after that. Drop "learns over time" unless someone can say what it learns and the user can see and reverse it.

## Ask the PM before estimating

1. Can we reliably tell that a quote was sent, and capture calls and texts? If not, automatic sending isn't safe.
2. What consent does the quote form collect today?
3. What are we trying to improve? I'd measure booked jobs or replies against leads without follow-up, alongside opt-outs and complaints. Messages sent is the wrong measure.
