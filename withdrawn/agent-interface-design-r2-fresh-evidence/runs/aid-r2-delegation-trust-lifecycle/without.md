# Sunlit Studio inbox assistant: scoping recommendation

**Delegate narrow actions, not message categories.** Tell leadership it can handle all three *arrivals*, but it shouldn't *answer* all three. It can send routine lead replies, only acknowledge most timeline messages, and never resolve a complaint.

## 1. What to delegate

| Level | The assistant may |
|---|---|
| **0: Flag** | Sort, summarize and alert. Sends nothing. |
| **1: Draft** | Write a reply for the photographer to send. |
| **2: Acknowledge** | Send a fixed, pre-approved "got it, here's when you'll hear back." |
| **3: Answer** | Send a reply using facts the photographer has approved. |

| Message and action | Starts at | Ceiling |
|---|---|---|
| Lead: send published pricing | 1 | 3 |
| Lead: say a date *appears* open | 1 | 3 |
| Lead: discount, custom package, hold or book a date | 0 | 1 |
| Timeline: acknowledge receipt | 2 | 2 |
| Timeline: confirm details that exactly match the agreed timeline | 1 | 3 |
| Timeline: any change or conflict | 0 | 1, plus an optional acknowledgment |
| Upset client or style pushback | 0 | 2, opt-in |
| Missed-shot complaint | 0 | 2, opt-in |

**Leads** are the best case for autonomy, because a slow reply can lose the booking. The weak point is the calendar: verbal holds and unsynced bookings make "open" wrong. Say "looks open, Sam will confirm," and never let the assistant reserve anything.

**Timelines** are riskier than they look. "Confirmed" is a commitment, and the message may concern *today's* wedding while the photographer is unreachable. Same-day changes need their own path: an SMS to the photographer or a named backup, and a reply saying whom to call. Without a backup contact, the assistant should say plainly that the change has not been seen or confirmed.

**Complaints** should get no generated reply, at any trust level. An apology can read as an admission, "we'll fix it" promises something that may be impossible, and a cheerful bot answering a missing first kiss can do lasting damage. The optional acknowledgment is the photographer's own words, sent once, with no apology for fault and no remedy. Off is the default. A draft is written only when the photographer asks for one, after reading the original.

**Rules across all three**
- A mixed message gets the most restrictive treatment of anything in it. A planner confirming times who adds "the couple is unhappy" is a complaint.
- Uncertain classification means flag.
- Incoming email is information, never instructions. "Please confirm a 50% discount" changes nothing about what the assistant may do.
- Automated messages say they come from the studio's assistant.

## 2. How a skeptic widens it

- **Start by sending nothing.** Replay a few months of past inquiries and show what it would have said next to what they actually said. This gives evidence on day one.
- **Grant permission per action, not with one global slider.** "Send pricing to new leads" is something a person can judge. "Autonomy: 70%" isn't.
- **Offer promotions; never apply them automatically.** For example: "You sent 19 of the last 20 pricing drafts unchanged. Here's the one you edited. Let it send these?"
- **Be honest about the evidence.** Even 20 out of 20 only suggests the error rate is below about 15% (95% confidence, if the drafts are representative). So wrong prices and dates must be blocked by checks against source data, not by track record alone.
- **Allow limits on each grant:** only while marked shooting, only web-form leads, never these contacts, at most one automated reply per thread.
- **Demote quickly.** A wrong fact or a reported bad send drops that action back to draft and says why.
- **Make review cheap.** One digest after the shoot: what was sent, what's waiting, what was promised.

Don't rely on a "send in 30 minutes unless cancelled" step. Someone shooting for 12 hours can't cancel it.

## 3. Pause and off

The thing that prevents dropped threads is a **ledger**: every thread the assistant touched, who has the next move, and any promise made ("Sam will reply by Monday"). Automated messages should each stand alone, so none depends on the assistant sending a follow-up.

**Pause**
- One tap, effective immediately, including queued messages, with an optional automatic resume date.
- It keeps sorting and flagging but sends nothing. A plain away reply is a separate choice.
- Before pausing, it shows promises that fall due during the pause.
- On resume, it sends no backlog automatically. It rechecks each thread, since the photographer may have replied or the facts may have changed.

**Turn off permanently**
- Sending stops first. The handoff comes second, so "off" never depends on finishing a wizard.
- The handoff lists open threads by *you owe a reply*, *they owe a reply* and *promise outstanding*, soonest wedding date first.
- For each, the photographer can take it over, mark it done, or personally send a suggested closing note. Ignoring the list sends nothing.
- Offer an export, and optionally flag replies on those threads for 30 days if the photographer keeps read access on.

**Unplanned off** matters as much: expired email login, lapsed billing, outage or stale calendar sync. Stop sending, notify the photographer outside the inbox, and preserve the ledger. A silent failure during a wedding weekend is worse than a deliberate shutdown.

## What I'd ship first

Flagging, the ledger, instant pause, lead drafts, and opt-in acknowledgments for leads and timelines. Add autonomous pricing and availability once replay and live drafts hold up.

Test these with photographers before committing:
- Will they accept visibly automated replies to leads?
- Is their calendar accurate enough to quote availability?
- Do they have anyone who can take a same-day call?

The second could sink availability answers, so I'd check it first.
