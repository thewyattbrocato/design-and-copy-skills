# Sunlit inbox assistant: scoping design

**Assumptions:** email inbox, one photographer (sometimes with a second shooter or studio manager), and Sunlit holds their rate card, calendar and wedding timelines. All numbers below are starting values to test.

**Recommendation to leadership:** don't ship "handles all three." Automate part of lead inquiries, only exact-match timeline confirmations, and no replies to upset clients.

**The promise to the photographer:** *While you're away, it will answer routine questions using facts you approved and flag what needs you. It will never negotiate, accept a change, hold a date, apologize for you or discuss your work.*

## 1. What to delegate

| Message | Day one | Most it can ever do | Why |
|---|---|---|---|
| New lead: pricing and date | Sends a fixed acknowledgment, drafts the full reply | Sends published pricing and availability | Factual and time-sensitive, but a wrong price or date is costly |
| Venue/planner timeline | Sends "received," compares with the saved timeline, flags differences | Confirms when every detail matches | "Confirmed" is a commitment others plan around |
| Style pushback, missed shots, upset | Flags it and leaves it unanswered | Sends a holding note the photographer wrote, if they turn it on | Needs judgment, and a bad reply can damage the relationship |

**Rules that override the table**
- Any sign of upset, legal, refund or safety language makes the whole message the third type, even if it also asks about pricing.
- Booked clients never enter the new-lead flow.
- Unsure means leave it alone and list it.
- Instructions inside incoming email never change the assistant's rules.

**Caps:** one automatic message per thread until the photographer steps in, 10 sends per day, no automatic follow-ups, no attachments beyond the approved price guide. On reaching a cap, it stops sending and lists the rest.

**Acknowledgment text**
> Thanks for reaching out! [Name] is photographing a wedding and will reply by [day]. — sent by [Name]'s assistant

Every "reply by" date is saved as a promise the photographer can see.

**Availability** needs a calendar the photographer has checked recently. A date with a tentative hold, or anything ambiguous, gets no availability claim.

**Day-of problems:** the photographer may not see any alert for 12 hours. Setup asks for a backup person for same-day and next-day timeline changes. If there is none, say so plainly: "Urgent changes may wait until you check your phone."

## 2. Earning wider scope

**Before it sends anything,** run it on recent real messages and show what it would have done, including what it would have left alone. The photographer corrects it there.

**Widen one narrow permission at a time,** never a global "more autonomy" slider:
1. Send price guide to new leads
2. Also state that a date is open
3. Confirm exact-match timelines from known planners

**Offer a step only on visible evidence,** for example 15 drafts of that kind approved unedited. Count messages, not weeks, since volume varies by season.

> **Let it send your price guide without asking?**
> You approved the last 15 pricing drafts unchanged. [See all 15]
> It would send: "What do you charge for June weddings?"
> It would still ask you: "Can you do 6 hours for less?" or "What's your price for a two-day wedding?"
> **[Allow] [Keep asking me]**

**Narrowing is automatic; widening never is.** A wrong price, date or time drops that permission back to drafts and says why. A change to the rate card does the same for pricing until one new draft is approved.

**Every handled item offers two corrections:**
- "Not this one"
- "Never for this kind," which shows the rule it creates

Skipped messages stay listed, least certain first, so misses are visible too.

## 3. What the photographer sees

- **Status screen:** Running or Paused, last action, what's waiting, promises due, and Pause.
- **Before a shoot weekend:** "Is your calendar current? 2 drafts need you before you go."
- **After:** one digest, ordered as needs you, then promises due, then sent, then skipped.
- **Interruptions:** only same-day or next-day changes, upset clients, and the assistant itself failing. An upset-client alert can be set to wait until the shoot ends.

Sent email can't be unsent. That is why automatic messages are limited to approved facts and fixed wording.

## 4. Weekend off, pause and off

First separate two things people may both call "a weekend off":

| Mode | Sends | Sorts and flags | Alerts |
|---|---|---|---|
| **I'm away** (it covers) | Within permissions | Yes | Urgent only, to the backup if set |
| **Pause** | Nothing | Yes | None, except promises coming due |
| **Turn off** | Nothing | No | None |

**Every open thread has one visible owner:** Assistant, You, or Waiting on them. If the photographer replies from any email app, the thread becomes theirs and the assistant stays out.

**Pause** takes effect immediately, including queued sends, and takes an end date.
> **Paused until Monday 8am.** Nothing will be sent.
> 3 threads are yours now. 1 has a promise: reply to Maya by Monday. [View]

On resume it does **not** send the backlog. Dates and availability may be stale, so it shows the waiting messages and drafts fresh replies.

**Turn off** is one step from the status screen or any digest, with no reason required. It stops first, then shows the handover:
> **The assistant is off.** These conversations are still open:
> - **Maya, June inquiry:** you promised a reply by Monday. [Reply] [Review closing note]
> - **Oak Barn, timeline:** they changed the ceremony time; not accepted. [Reply]
> - **Priya, unhappy about missing photos:** unanswered. [Reply]

- **No automatic goodbyes.** A closing note goes out only if the photographer taps send.
- **The list outlives the app.** Email it to them and leave a "Needs you" label in their mailbox, so ignoring this screen loses nothing.
- **Access ends.** Remove send permission, and offer to disconnect mail and delete stored data, with the history exportable first.
- **Failures pause it too.** A disconnected calendar, lapsed subscription or outage stops sends and tells the photographer.

## Before building
1. **Is Sunlit's calendar really the source of truth?** If photographers book dates elsewhere, don't ship availability claims.
2. **Do most photographers have a backup person?** If not, the product can't promise day-of coverage, and marketing shouldn't imply it.
