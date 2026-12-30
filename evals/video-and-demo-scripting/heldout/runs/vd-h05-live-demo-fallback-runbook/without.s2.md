# DispatchGrid 6-minute demo

Placeholders in `<ANGLE_BRACKETS>` are for your command, payload and UI names. I've assumed the flow is a failed event, then header inspection, then replay through a tunnel, so adjust any line that doesn't match how the product behaves.

## Spoken flow

| Time | On screen | Say |
|---|---|---|
| **0:00–0:40** | Title slide | "A webhook fails. The sender says they sent it, your service has no useful record, and you're digging through logs to reconstruct what happened. In the next few minutes I'll take one failed event, find out why it failed, and replay it to code running on my laptop." |
| **0:40–1:30** | Trigger `<FAILING_EVENT>` | "Here's a test event, `<EVENT_TYPE>`. I've set up the receiving end to reject it. There it goes… and DispatchGrid has caught it. The payload is kept, so we don't have to ask the sender to send it again." |
| **1:30–2:45** | Failed event detail, headers | "Let's open it. We have the status, `<STATUS_CODE>`, and the request as it arrived. In the headers I look at three things: content type, the event or delivery ID, and the signature. Here the problem is `<ROOT_CAUSE>`." |
| **2:45–3:30** | Editor, fix already staged | "The fix is small: `<ONE_SENTENCE_FIX>`. It's running locally now. The question is whether it handles the *actual* request that failed, not a hand-written imitation of it." |
| **3:30–4:45** | Run `<TUNNEL_COMMAND>`, then replay | "I'll open a tunnel from DispatchGrid to my machine. Once it's connected, I replay that same event. Watch the local terminal… there's the request, and there's our `<SUCCESS_STATUS>`." |
| **4:45–5:30** | Before and after | "So: the failure was caught, the headers told us why, and we checked the fix against the original payload without waiting for the sender to trigger it again." |
| **5:30–6:00** | CTA slide | "If you want to try this, `<CTA>`. I'm happy to take questions." |

## Resilience plan

**Reduce the network risk**
- Don't present on the staging Wi-Fi. Use wired Ethernet, with a phone hotspot as backup.
- Rehearse once entirely on the hotspot. Switching networks can drop the tunnel, so time how long reconnecting takes.
- Have a co-host who is on a different network, holds your slides and the backup video, and can take over screen share.

**Prepare three levels of fallback**
1. **Live:** the flow above.
2. **Pre-captured event:** a failed event already sitting in DispatchGrid, so a broken trigger doesn't stop you. A local copy of the request can be sent with `curl` to localhost if the tunnel fails. That tests your fix, but it isn't a DispatchGrid replay, so say so.
3. **Offline:** a 90-second screen recording plus screenshots of each step, saved on your laptop and your co-host's.

**The 10-second rule:** if something hangs, retry once. If it's still stuck after 10 seconds, switch. Don't debug on air.

| What breaks | Say this | Do this |
|---|---|---|
| Event doesn't appear | "I have one that failed earlier." | Open the pre-captured event |
| Tunnel won't connect | "The network isn't cooperating, so here's this step from a run I recorded." | Play the clip from the replay step |
| Replay hangs | "While that's in flight, here's what you'd expect to see." | Show the screenshot |
| UI won't load | "I'll walk you through the recording." | Play the video |
| Your connection drops | Co-host: "We'll pick up from the recording while they reconnect." | Co-host shares the video |

**If your mind goes blank,** say "We've caught it, now let's see why it failed," or whichever step is next. Keep a card with four words: **Catch, Inspect, Fix, Replay.**

## Day-before checklist
- [ ] Use test data only, and check that signatures, tokens, cookies and the tunnel URL are safe to show or masked.
- [ ] Confirm that replaying the event twice causes no side effects.
- [ ] Put the commands in a script or snippet so you aren't typing them live.
- [ ] Enlarge fonts and turn off notifications.
- [ ] Do two timed run-throughs, one with a deliberate failure.

Once you have the tunnel command and a sanitized payload, send them over and I'll fill in the placeholders and tighten the header narration to match.
