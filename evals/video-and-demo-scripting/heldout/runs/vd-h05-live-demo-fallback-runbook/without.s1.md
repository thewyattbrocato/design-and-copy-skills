# DispatchGrid: 6-minute demo

`[BRACKETS]` mark what you still need to fill in. I haven't assumed any command syntax, payload fields or UI labels, so check the described actions against what the product actually does.

## Spoken flow

**0:00–0:40 | The problem**
*On screen: one title slide*
> "A webhook fails. Maybe your service was mid-deploy, maybe a field changed. Now you're digging through logs, trying to reconstruct what was sent. In the next few minutes I'll show how DispatchGrid catches that failed payload, lets you inspect it, and replays it to code running on your laptop."

**0:40–1:30 | Trigger a failure**
*Send `[TEST EVENT]` to an endpoint that's set to fail*
> "I'm sending a test `[EVENT TYPE]` event to an endpoint I've deliberately broken. It returns `[STATUS CODE]`. The important part is that the event isn't gone. DispatchGrid caught it."

**1:30–3:00 | Inspect**
*Open the failed event, then headers, then body*
> "Here's the failed delivery. I'll start with the headers, because that's often where the answer is: content type, signature, timestamp, delivery ID. In this case, look at `[HEADER OR FIELD]`."
>
> "And here's the body as it arrived. No adding log statements, no asking the sender to fire it again."

**3:00–3:30 | Open the tunnel**
*Switch to the terminal, with the local handler already running*
> "My handler is running locally with the fix in place. This command connects it to DispatchGrid."

*Run `[TUNNEL COMMAND]`*

**3:30–4:50 | Replay**
*Replay the event, with the local log visible*
> "Now I'll replay that same event to my machine. Watch the terminal."
>
> *(pause until it lands)*
>
> "There it is, returning `[SUCCESS STATUS]`. Same event that failed, now running against the fixed code, where I can set a breakpoint if I need one."

**4:50–5:30 | Recap**
> "So: the failure was captured, we read the headers and payload, and we replayed it locally. The loop from 'something broke' to 'I've verified the fix' stays in one place."

**5:30–6:00 | Close**
> "If you want to try it, `[CALL TO ACTION]`. I'm happy to take questions."

## Resilience plan

**The biggest Wi-Fi risk is you dropping off the webinar, not just the tunnel failing.** Don't present on office Wi-Fi. Use wired Ethernet, or present from somewhere with a connection you trust. Keep a phone hotspot ready, and test the full demo and the webinar software on it beforehand.

**Have these ready**
- A screen recording of the full successful run, saved locally, with chapter points at inspect and replay
- Screenshots of the failed event, headers, body and successful replay
- A co-host who has the slides, recording and screenshots and can share them if you disconnect
- A pre-captured failed event, so you can skip the trigger step
- The commands in a text file, ready to paste

**The 10-second rule:** if something hasn't responded in 10 seconds, say your line and move on. Don't debug on air, and retry only once.

| What breaks | What you do | What you say |
|---|---|---|
| Test event doesn't arrive | Open the pre-captured failure | "Here's one I captured earlier." |
| Dashboard won't load | Switch to screenshots | "I'll walk you through this from a capture." |
| Tunnel won't connect | Play the recording from replay | "The network isn't cooperating, so here's this exact step recorded." |
| Replay hangs | Show the success screenshot | "This is what lands on the local side." |
| Your connection drops | Switch to hotspot; co-host takes over | Co-host: "While they reconnect, I'll pick up at the payload." |

**If you blank**, return to the three words: **catch, inspect, replay.** Put them on a sticky note by your camera.

## Before you go live
- [ ] Finalize the command and payload, then freeze them
- [ ] Use fake data and test credentials only, since headers can expose tokens and signing secrets on screen
- [ ] Confirm that replaying the event has no real side effects (charges, emails)
- [ ] Rehearse twice with a timer, once with the network deliberately cut
- [ ] Turn off notifications and enlarge the terminal and browser fonts
- [ ] 30 minutes before: run the whole flow once, then reset it

Send me the tunnel command and a sample payload when you have them, and I'll fill in the brackets and tighten the inspect section around the actual bug.
