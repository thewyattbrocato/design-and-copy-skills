**Don't build this as written.** It gives software permission to contact your customers' prospects in their name, with no limits, no preview and no way to stop a specific send. I'm assuming the users are remodeling contractors or their office staff, and that messages go out under the contractor's name.

## What will break

**The trigger is wrong.** "Requested a quote and hasn't replied in 3 days" will match people who:
- **Are still waiting on your quote.** The homeowner gets chased for the contractor's own delay.
- Replied by phone, at the site visit, or to an estimator's personal cell.
- Already signed, declined or hired someone else, but the record wasn't updated.
- Are in a dispute or complaint, or asked for time ("after the holidays").
- Replied from a spouse's number or a second email, or exist as duplicate records.

**Turning it on may blast the backlog.** Every old unanswered lead already qualifies. One tap could text hundreds of people, some from years ago.

**The sequence is undefined.** Does it repeat every 3 days forever? Do email and text both fire? At 3 a.m.? On Christmas?

**Texting has legal and carrier exposure.** Get counsel on consent (TCPA and state rules) before any build; a quote request doesn't necessarily cover automated texts. You also need opt-out handling, quiet hours in the recipient's time zone, sender registration for US business texting (10DLC), and CAN-SPAM compliance for commercial email.

**The toggle isn't informed permission.** The contractor never sees who gets contacted, what it says, how often or from which number.

**The push arrives too late and too often.** A sent text can't be recalled. Twenty "Done!" pings teach people to mute the app, which also buries the one saying a homeowner replied angrily. "Done!" may also be false if the text was filtered or the email bounced.

**Thumbs-down fixes nothing.** It could mean wrong person, wrong timing, bad wording or "never do this." It doesn't stop the next message. "Learns over time" is a promise with no described mechanism, so don't put it in the product.

## What it needs instead

**The promise:** "It will follow up on quotes you've sent that have gone quiet. It will never contact someone who has replied, opted out or not yet received a quote."

**1. A strict trigger.** Start the clock at *quote sent*, not requested. Require an open deal status and valid consent for that channel. Any inbound reply, logged call, booked appointment or status change cancels the sequence. Recheck all of this at the moment of sending. If the CRM can't see calls or personal phones, say so in setup and keep approval on.

**2. Setup that shows consequences.** Replace the bare toggle with:
- The rule in plain words, and the actual message, editable.
- Example cases: "Would follow up with A (quote sent 4 days ago). Would skip B (called yesterday) and C (no quote yet)."
- A list of who qualifies today, with **existing leads excluded** unless individually selected.

Starting limits to test: 2 follow-ups per quote, one channel per touch, weekdays 9–6 recipient time, and 20 sends per day per account.

**3. Approval first.** Each morning: "5 follow-ups ready. Review and send." Each can be edited or skipped. Offer automatic sending only after the contractor has seen a run of drafts they didn't need to change, and only as something they accept. Automatic sends wait in a visible queue for a set period (say 2 hours) so they can be cancelled.

**4. A status view instead of per-send pushes.** Show on/paused, last run, next queued sends, today's count against the cap, and **Pause all** one tap away.

| Event | Delivery | Example |
|---|---|---|
| Homeowner replies | Immediate | "Dana replied: 'Can we talk Friday?' Follow-ups stopped." |
| Opt-out or complaint | Immediate | "Dana asked you to stop. We won't contact them again automatically." |
| Sending failed | Immediate if it needs action | "Text to Dana didn't deliver. Check the number or call." |
| Routine sends | One daily summary | "4 sent, 2 skipped. Review." |

**5. Corrections that say what they do.** Replace thumbs-down with:
- **Skip this one** (or snooze until a date)
- **Never auto-follow-up with this person**
- **Change the rule**, with a preview of who would newly be included or dropped
- **This shouldn't have sent**, which stops the sequence and drafts an apology for the contractor to review

Keep a list of skipped leads with the reason for each, so missed follow-ups are visible.

**6. An owner for replies.** Name who receives each reply, with a backup. A follow-up that gets an answer nobody reads is worse than silence.

## Before engineering starts

**Scope for v1:** quote-sent trigger, stop conditions, consent and opt-out, approval queue, caps, pause, activity log and reply alerts. **Defer** automatic sending and any "learning."

**Questions for the PM and engineering:**
1. Do we reliably record when a quote was sent? If not, that's the first thing to build.
2. Which replies can we detect: email, SMS, calls?
3. What consent do we capture on quote requests today?
4. What happens to queued messages when someone pauses? They should all be held.
5. How will we judge it? I'd track replies and booked jobs alongside opt-outs, complaints, and drafts skipped or edited. Messages sent is not a success measure.
