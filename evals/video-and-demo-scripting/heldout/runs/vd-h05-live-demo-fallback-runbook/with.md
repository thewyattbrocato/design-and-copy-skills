**The biggest risk is presenting over that Wi-Fi.** A drop can take out the tunnel and your webinar audio at once, and no recovery line helps if nobody can hear you. Use wired ethernet or present from somewhere else, with a tested phone hotspot as backup.

## Spoken demo flow

About 360 spoken words, or roughly 3 minutes of talking at 120 words per minute. That leaves time for clicks, pauses and about 45 seconds of slack in your 6 minutes. Brackets mark things to confirm.

### 1. Payoff first (0:00–0:35)
**Screen:** Successful replay result, captured in rehearsal

> "A webhook fails. The sender says it sent it. Your app says nothing useful. Here's where we're headed. In rehearsal, this event failed, we replayed it to a laptop, and the local handler accepted it. In the next few minutes, I'll show you how DispatchGrid catches it, what you can learn from its headers, and how you replay it while you debug."

### 2. Catch the failure (0:35–1:45)
**Screen:** Failed events list, then open `[test event]`

> "Let's start with the failure. This is a test event, with made-up data. DispatchGrid caught it when delivery failed, so we're not asking the sender to fire it again, and we're not digging through logs to rebuild it by hand. Here's the event in the failed list. When I open it, I get the payload as it arrived, along with the failure details. That's our starting point: the actual request that broke, not our best guess at it."

### 3. Inspect headers (1:45–3:00)
**Screen:** Header view, highlighting one header at a time

> "Before changing any code, check the headers. They can save you a lot of guessing. I look for three things. First, the content type: is the sender sending what our handler expects? Second, the signature header: is it there at all? Third, any event or delivery ID, so we can match this request to the sender's records. In this example, `[the problem you planted]`. That tells us where to look. We can now fix the handler and test it against this same event."

### 4. Replay to the tunnel (3:00–4:45)
**Screen:** Terminal with `[tunnel command]`, then the replay control, then the terminal again

> "Now let's replay it. On my laptop, the handler is running with the fix already in. A tunnel gives DispatchGrid a way to reach it. I've started that ahead of time, and here's the command. Next, I choose the tunnel address as the destination and replay the event. Watch the terminal."

*(Pause until the request appears.)*

> "There's the request arriving. Same event, now hitting code on my machine. And here's the response: `[status]`. If it had failed again, we'd change the code and replay again, without waiting for the sender to trigger a new one."

### 5. Close (4:45–5:15)
**Screen:** Successful result, plus `[next-step link]`

> "So that's the loop. DispatchGrid caught the failed payload, the headers showed us where to look, and we replayed the event to a local fix. Try it with one failed test event from your own setup. What questions do you have?"

## Resilience plan

**Rule:** wait 10 seconds, retry once, then switch. Don't debug on air.

| If this breaks | Do this | Say this |
|---|---|---|
| Event list won't load | Open the screenshot of the failed event | "The live view is slow, so here's the same event from rehearsal." |
| Headers won't render | Open the header screenshot | "I captured these earlier. The three things to check are the same." |
| Tunnel or replay fails | Play the local replay recording | "The connection isn't cooperating. This is a recording of this replay from rehearsal." |
| You drop off entirely | Co-host plays the full recording | Co-host: "We've lost the connection, so here's a recorded run while they rejoin." |
| Your mind goes blank | Look at your card | "Here's where we are: caught, inspected, now replay." |

**Before the day**
- Save screenshots and a captioned recording **on the laptop**, and give your co-host copies.
- Keep one tab open per stage so you can jump ahead.
- Print a card reading **Catch → Headers → Replay → Close**, with the recovery lines.
- Rehearse once with the network cut halfway through.

**30 minutes before**
- Start the handler and tunnel, then send one full replay.
- If the tunnel address changed, update the replay destination.
- Reset the test event.
- Turn off notifications and hide real tokens, secrets and customer data.

## Test these while finalizing the command and JSON
- **Signatures:** a replay can be rejected if the signature has an expired timestamp. Test with an event as old as the one you'll use live.
- **Duplicates:** if your handler ignores event IDs it has already seen, a second replay may do nothing. Your reset needs to clear that.
- **Payload:** keep it small and fake, with one obvious planted problem that you can explain in a sentence.

Send me the command, the JSON and the real screen labels when you have them, and I'll replace the placeholders. Also check that the script's claims match the product, especially that the payload is kept exactly as it arrived.
