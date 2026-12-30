# DispatchGrid webinar: demo script and backup plan

**Runtime:** about 5:05, leaving 55 seconds of your 6 minutes for trouble. **Spoken words:** 369, or about 3 minutes at 120 words per minute. The rest is screen action and pauses.

## Spoken flow

| Time | On screen | Say |
|---|---|---|
| **0:00–0:35**<br>Payoff | Local service showing a replayed event already received | "This webhook failed the first time. Here it is again, replayed and arriving at a service running on my laptop. I ran this just before we started. In the next few minutes, I'll show you how DispatchGrid gets you there. We'll find the failed event, look at what was actually sent, and replay it." |
| **0:35–1:35**<br>Catch | Failed event in DispatchGrid; open `[failed event view]` | "Start with the failure. When a delivery fails, you need to know it happened, and you need the payload itself. DispatchGrid catches it and holds on to it. This one is a test event, not customer data. Here's its status, and here's the response that came back. That tells us where to look first. Instead of digging through logs and trying to rebuild the request by hand, we can start from the event itself." |
| **1:35–2:50**<br>Inspect | Headers view; highlight each header as you name it | "Now the headers. The body tells you what happened in the sending system. The headers tell you how the request arrived. I'm checking three things. First, the content type, because a handler expecting JSON can reject anything else. Second, the signature, if your provider sends one. If verification fails, check the signing secret, and check whether something changed the raw body. Third, the event or delivery ID. That's how your handler can recognize a repeat. Which matters, because we're about to send this one again." |
| **2:50–4:25**<br>Replay | Local service and tunnel already running; trigger replay; **pause 3 seconds** | "Here's my local service. It's running on my laptop, with a tunnel so DispatchGrid can reach it. Watch this window. I'm replaying the same event now."<br><br>*(wait for it to arrive)*<br><br>"There it is. The request reached my machine. Now I can set a breakpoint, change the handler, and replay again, without waiting for the original system to trigger a new event. One caution. A replay can repeat real side effects, like a second email or a second charge. So point it at a safe environment, and make your handler safe to run twice." |
| **4:25–5:05**<br>Close | Received event, then `[link / next step]` | "So that's the loop. Catch the failed payload. Read the headers to narrow down why. Replay it to your own machine, and test your fix against the same request. Next time a webhook fails, you've got something concrete to work from. If you want to try it, here's where to start." |

## Resilience plan

**Your biggest risk is losing the webinar itself, not just the tunnel.**
- Present over wired Ethernet if you can, or from a network outside the office.
- Have a phone hotspot paired and tested, including the tunnel over it.
- Give a co-host **on a different network** the recording and this script, so they can take over if you disappear.

**Set up these tabs in order, so you can jump to any stage:**
1. A successful replay, already received
2. The failed event
3. Its headers
4. The local service and tunnel, running
5. A screenshot of each stage, plus the backup recording

**If something breaks, wait 10 seconds, try nothing more than once, then move on.**

| Failure | Switch to | Say |
|---|---|---|
| Dashboard won't load | Screenshots | "The connection's slow, so here's a capture of the same step from rehearsal." |
| Replay doesn't arrive | Recording of the replay | "That one hasn't arrived. Here's a recording from rehearsal showing this step." |
| Tunnel is down | Recording | "My tunnel has dropped. I'll show you the recorded replay and keep going." |
| Handler returns an error | Stay live if the error is readable; otherwise tab 1 | "It arrived, and the handler rejected it. Here's the successful run from earlier." |
| Your connection drops | Hotspot; co-host covers | Co-host: "We've lost our presenter's connection, so I'll play the recorded walkthrough." |

**Before going live**
- Rehearse once with Wi-Fi switched off partway through.
- Reset to one known failed event, and write that reset down as a single step.
- Check whether a replayed signature passes verification. Timestamped signatures can expire, and I don't know whether DispatchGrid re-signs on replay.
- Hide secrets, tokens, and notifications.

**Card to keep beside your screen**
> Breathe. Say what happened. Switch tabs. Keep going.
> Catch → Headers → Replay.

## Still to finalize

- **Tunnel command:** `[TUNNEL_COMMAND]`. Start it before the webinar, and don't read it aloud.
- **Payload:** this is a made-up sample to adapt, not DispatchGrid's format:

```json
{
  "id": "evt_demo_001",
  "type": "order.created",
  "data": { "order_id": "demo-1234", "amount": 4200, "currency": "USD" }
}
```

Check the script's claims about status, response, and replay against the real product, and record the backup only after the command and payload are final.
