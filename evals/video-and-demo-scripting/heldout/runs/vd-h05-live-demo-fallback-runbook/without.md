# DispatchGrid live demo (6:00)

Placeholders are in `[BRACKETS]`. The script assumes a deliberately broken local handler that you fix before replaying, so adjust it if your failure works differently.

## Spoken flow

| Time | On screen | Say |
|---|---|---|
| **0:00–0:40** | Title or architecture slide | "Webhooks usually fail quietly. A provider sends an event, your service returns an error, and you're left digging through logs to work out what arrived. In the next five minutes I'll catch a failed delivery in DispatchGrid, inspect it, and replay it to code on my laptop." |
| **0:40–1:30** | Trigger `[TEST_EVENT]` | "I'm sending a test `[EVENT_TYPE]` event. My handler is broken on purpose, so this should fail. Here it is: `[STATUS_CODE]`. DispatchGrid has kept the payload, so I don't need the sender to send it again." |
| **1:30–2:45** | Event detail, headers, body | "First question: what did we actually receive? `[HEADER_1]` tells me `[MEANING]`. `[HEADER_2]` is how I'd trace this delivery. And in the body, here's the field my handler choked on: `[FIELD]`." |
| **2:45–3:45** | Terminal: run `[TUNNEL_CMD]` | "Now I want this same event to reach my machine. This command opens a tunnel to my local server on port `[PORT]`. Once it's connected, DispatchGrid has somewhere to send the replay." |
| **3:45–4:50** | Apply fix, click replay | "Here's the bug, and here's the fix. I'll replay the original event instead of crafting a fake one. There it is arriving locally, and the handler returns `[SUCCESS_CODE]`." |
| **4:50–5:30** | Before and after | "So: a failed delivery was captured, we read the headers and body, fixed the code, and verified the fix against the same event." |
| **5:30–6:00** | CTA slide | "Try it at `[LINK]`. I'm happy to take questions." |

## Resilience plan

**Your biggest Wi-Fi risk is the webinar itself dropping, not just the tunnel.** Present on wired Ethernet, or from somewhere with a connection you trust. Keep a phone hotspot ready and test the whole demo on it. Ask a co-host to hold your slides and backup video so they can take over if you disappear.

**Prepare these fallbacks**
- A screen recording of a successful full run, cut into four clips: failure, headers, tunnel, replay
- A pre-captured failed event already sitting in DispatchGrid
- Screenshots of each step, stored offline
- A one-page card with the commands, event ID and recovery lines

**The 10-second rule:** if nothing has happened after 10 seconds, say the line and switch. Don't debug on air.

| What breaks | Do this | Say this |
|---|---|---|
| Event doesn't appear | Open the pre-captured event | "Here's one I captured earlier, with the same failure." |
| Tunnel won't connect | Retry once, then play the tunnel and replay clips | "The network isn't cooperating, so here's this exact step recorded earlier." |
| Replay fails | Show the response, then play the replay clip | "Let me show you what a successful replay looks like." |
| UI won't load | Screenshots | "I'll walk you through it from here." |
| You lose your place | Go to the next table row | "Let's recap where we are: we have a failed event, and next we..." |
| Your connection drops | Rejoin on hotspot while the co-host plays the video | Co-host: "We'll keep going with the recording while they reconnect." |

## Before you finalize the command and payload

- **Use fake data only.** Header inspection can expose authorization tokens, signing secrets and cookies on screen. Check the terminal output too.
- **Test replay with an old event.** If your handler verifies signature timestamps, a pre-captured event may be rejected as expired. Duplicate-event protection can also block a second replay.
- **Keep the payload small**, with one obvious cause of failure. For example:
  ```json
  {"id": "evt_demo_001", "type": "order.created", "data": {"order_id": "ord_123", "amount": "49.00"}}
  ```
  Here the handler expects `amount` as a number and gets a string. This is illustrative, not your actual schema.

**Rehearse three times:** once normally, once with Wi-Fi switched off just before the tunnel step, and once entirely on the hotspot. Aim to finish at 5:30.

Send me the real tunnel command, payload and headers when you have them, and I'll fill in the placeholders.
