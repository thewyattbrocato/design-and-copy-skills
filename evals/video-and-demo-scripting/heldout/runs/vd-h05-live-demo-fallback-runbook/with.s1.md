# DispatchGrid live demo: 6-minute slot

**Target runtime:** about 4:45 of demo plus 1:15 for questions or recovery. There are 258 spoken words, a little over 2 minutes of talking, which leaves room for typing, loading and pauses.

## Spoken flow

Bracketed items are yours to fill in.

| Time | Screen | Say |
|---|---|---|
| **0:00–0:30**<br>Payoff | Screenshot from rehearsal: the replayed event accepted locally | "A webhook fails, and you need to know why. Here's where we're headed: this failed event, replayed to code running on my laptop, and accepted. In the next few minutes, I'll catch it, check its headers, and send it again." |
| **0:30–1:10**<br>Checkpoint A: catch | Switch to live DispatchGrid. Open `[failed events view]` | "This is DispatchGrid, our webhook router. I've sent it a test event, and delivery failed on purpose. The router caught the payload, so it's here for us to work with. This is sample data, not a customer's." |
| **1:10–2:15**<br>Checkpoint B: inspect | Open the event's headers. Highlight content type and event ID | "Before replaying anything, I want to know what actually arrived. So I'll open the headers. I'm checking two things here. First, the content type, which tells my handler how to read the body. Second, the event ID, which lets me follow this same event through the replay. When you debug your own, this is also where you'd confirm a signature header is present." |
| **2:15–3:10**<br>Checkpoint C: tunnel ⚠️ | Terminal: handler already running. Run `[tunnel command]` | "Now I want this event on my machine, where I can watch my code handle it. My local handler is running, and I'm opening a tunnel to it. The tunnel gives the router a way to reach my laptop." |
| **3:10–4:10**<br>Checkpoint D: replay ⚠️ | Click `[replay control]`. Show the terminal and pause 3 seconds | "Here's the part that saves you from recreating the event by hand. I'll replay the one we caught. Watch the terminal."<br>*(wait for the result)*<br>"There it is. My handler received the request and accepted it. The event ID matches the one we just looked at." |
| **4:10–4:45**<br>Close | Return to the success view | "So that's the loop: catch the failure, read the headers, replay it locally. Next time a webhook fails, you can start from the real request instead of guessing. `[Next step]`. What would you like to see again?" |

## Resilience plan

**The biggest risk is losing the webinar itself, not just the tunnel.**
- Use wired Ethernet, or present from somewhere with a stable connection. Keep a phone hotspot ready as backup.
- Give a co-host on a **different network** the screenshots and a recording of checkpoints A–D. If you drop, they play it and narrate or hold until you're back.

**Recovery rule:** if nothing has happened after 10 seconds, say the line and move on. Don't debug on air.

| What breaks | Do this | Say this |
|---|---|---|
| Dashboard won't load | Show the screenshot for that step | "The connection's being slow, so here's the same step from rehearsal." |
| Tunnel won't connect | Play the recording from C | "I recorded this earlier. I'll walk you through it." |
| Replay doesn't arrive | Retry once, then play the recording from D | "Rather than wait, here's the recorded run." |
| Wi-Fi drops | Switch to hotspot, restart the tunnel if needed; co-host covers | Co-host: "We'll continue with the recording while they reconnect." |
| Question mid-demo | Park it | "Good one. Can I come back to that at the end?" |

**Before going live**
- Rehearse once on the hotspot. Check whether a restarted tunnel gets a new URL that DispatchGrid needs updated.
- Pre-load a failed event, plus a spare.
- Write a one-step reset so the handler and event are back to a known state.
- If your handler checks signature timestamps or ignores duplicate event IDs, confirm a replay still succeeds.
- Use test secrets only, since headers and terminal output will be visible to attendees.
- Turn off notifications and enlarge the terminal font.

**If you're behind at 3:10,** skip the signature sentence if you haven't said it, go straight to replay, and shorten the close.

## Placeholder payload

This is a made-up example; match it to what your handler expects.

```json
{
  "id": "evt_demo_001",
  "type": "order.created",
  "data": { "order_id": "ord_demo_42", "amount": 1999, "currency": "USD" }
}
```

Once you settle the tunnel command and payload, check that the script's claims match what's on screen, especially that the event ID stays the same on replay.
