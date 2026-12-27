Below is a **5:45 spoken demo script** (leaving a 15-second buffer inside your 6-minute slot) paired with a **live-demo resilience plan** built specifically around flaky office staging Wi-Fi.

Because your CLI tunnel command and payload JSON aren't finalized yet, I've kept those as explicit `[PLACEHOLDERS]`—don't improvise flags on air; swap them in once locked and run the checklist at the end.

---

## Part 1: 6-Minute Spoken Demo Flow

**Target pace:** ~135 words/min (~650 spoken words total + ~60–75 seconds of clicks, terminal glance, and letting attendees read the screen).
**Screen layout:** Split screen or two easy-to-toggle windows—**DispatchGrid dashboard** (browser, zoomed to 125–150%) and **Terminal** (large font, running your local listener + tunnel).

### 0:00–0:40 | Frame the Problem & Promise *(~80 words)*
**On screen:** DispatchGrid dashboard (clean inbox/failures view).

> "When a webhook fails silently, debugging is painful—you're usually digging through logs or asking an upstream provider to re-fire an event while hoping you catch it.
>
> Over the next five minutes, I'll show you how DispatchGrid handles that whole loop in one place: catching a failed payload instead of dropping it, inspecting the exact headers it arrived with, and replaying that same event straight into a local tunnel on my laptop so you can fix and verify it in seconds."

---

### 0:40–1:30 | Show the Local Tunnel Ready *(~95 words)*
**On screen:** Switch to Terminal. Keep `[CLI_TUNNEL_COMMAND]` pre-staged (either already running or ready on Enter via arrow-up—don't type it live).

> "First, let's get our local target wired up. Here in my terminal, I've got my local webhook handler running, and I'm opening a tunnel with `[CLI_TUNNEL_COMMAND]`.
>
> *(Hit Enter only if not already running; pause 2 seconds for `[LOCAL_TUNNEL_URL]` to appear.)*
>
> That gives me a reachable endpoint pointing straight to my machine—no redeploying to staging just to test a fix. Now I'll switch back to DispatchGrid and look at what happens when a delivery fails."

---

### 1:30–2:30 | Catch the Failed Payload *(~115 words)*
**On screen:** Switch to DispatchGrid. Either trigger `[TRIGGER_COMMAND_OR_BUTTON]` *(only if pre-flight looked rock solid)* or click directly into your fresh failed event. Open the **Payload** tab/view showing `[SAMPLE_PAYLOAD_JSON]`.

> "Here's an incoming event—I'll trigger it now *(or: 'from a few minutes ago')*—and you can see the downstream destination returned `[FAILURE_STATUS_CODE]`.
>
> Instead of losing that event or kicking off guesswork, DispatchGrid catches and holds it right here in the failure queue. Clicking in gives me the full picture: delivery status, timestamp, and the exact raw body—`[SAMPLE_PAYLOAD_JSON]`—preserved untouched as it came in.
>
> *(Pause 2–3 seconds so viewers can read the JSON.)*
>
> Notice the key field we care about here: `[KEY_FIELD_TO_POINT_OUT]`. No copy-pasting from stripped-down application logs."

---

### 2:30–3:45 | Inspect the Headers *(~140 words)*
**On screen:** Click the **Headers** tab/panel on that same event. Visually hover or highlight the 2–3 headers that actually matter for debugging (confirm none contain live secrets before sharing).

> "Most of the time, the payload body is only half the story. When a webhook breaks in production, the bug is often in the headers.
>
> So let's open the headers view. Because DispatchGrid captures the original request intact, I'm looking at the exact headers sent over the wire—things like `[CONTENT_TYPE_OR_KEY_HEADER]`, the unique event or delivery ID (`[EVENT_ID_HEADER]`), and the signing header (`[SIGNATURE_HEADER]`).
>
> *(Pause 2 seconds.)*
>
> Having these right beside the payload lets you answer the three questions that usually waste twenty minutes: Is this the right content type? Is this a duplicate delivery? And did signature verification fail because of a mismatch rather than bad code? Here, everything we need is visible—no extra logging deploy required."

---

### 3:45–5:00 | Replay to the Local Tunnel *(~135 words)*
**On screen:** Click **Replay** (or route target) → choose/paste `[LOCAL_TUNNEL_URL]` → send replay. Switch to Terminal to show the request landing with `200 OK` (or expected response), then switch back to DispatchGrid to show the replay/attempt log.

> "Now that we know what broke, I want to reproduce it locally and verify my fix. I'll hit Replay and point this event straight at `[LOCAL_TUNNEL_URL]`—the tunnel we opened at the start.
>
> *(Click Replay. Pause 2–3 seconds.)*
>
> Look over in the terminal—there it is, arriving on my machine immediately with the same payload and headers intact. I can inspect it, patch my handler locally, and hit Replay again until it goes green—without ever asking the sender to trigger another event.
>
> Flipping back to DispatchGrid, the replay attempt is tracked right alongside the original failure, so I have a clear audit trail of what failed and what succeeded."

---

### 5:00–5:45 | Recap & Clean Handoff *(~80 words)*
**On screen:** Leave the DispatchGrid event view showing original failure + successful replay (visual proof).

> "So in about five minutes, that's the loop: DispatchGrid caught the failed payload without dropping it, gave us the exact wire headers to diagnose why it broke, and replayed the original event straight into a local tunnel so we could verify the fix cleanly.
>
> The takeaway isn't just faster retries—it's shortening the debug loop from 'ask a partner to resend' to one click on your own laptop. Happy to take questions."

---

## Part 2: Live-Demo Resilience Plan

### 1. Fix the Wi-Fi Risk Before Air Time
Flaky office Wi-Fi threatens **two** things at once: your staging demo *and* your webinar audio/video feed. Solving this physically beats any clever recovery trick.

- **Get off the staging Wi-Fi completely** for the broadcast. Use **wired Ethernet** if available; otherwise tether to a **5G/LTE phone hotspot** (and verify upload speed + stability in the webinar tool beforehand).
- **Disable auto-join** on the flaky office Wi-Fi on your demo machine so macOS/Windows doesn't silently roam back onto it mid-demo.
- **Avoid double-hop risk if possible:** If you run a co-host or producer on a separate connection, give them the slide/backup cue card so they can cover the room if *your* webinar stream blips.

### 2. Build a 3-Tier Backup Stack (Before Clicking "Share Screen")

| Tier | What it is | How to prep it | When to use |
| :--- | :--- | :--- | :--- |
| **Tier 1 (Plan A)** | Live DispatchGrid staging + live local tunnel | Start tunnel before sharing; run one test replay during pre-flight. | Pre-flight check is green. |
| **Tier 2 (Safety Net Tab)** | Pre-seeded failed event already loaded in a **second pinned browser tab** | Trigger 2 identical failed events 15 min before air. Open one in Tab 2, load its Payload and confirm Headers work. **Never refresh Tab 2.** | Live trigger hangs, staging hiccups on ingest, or new events stop arriving. |
| **Tier 3 (Offline Backup)** | **Local 1080p MP4 screen recording** (no audio, ~3:30–4:00 min) | Record the exact finalized flow once CLI/JSON are locked. Open in QuickTime/VLC **from disk** (never Drive/Loom/YouTube—they die with Wi-Fi) and cue to `0:00`. | Staging goes down, tunnel refuses to reconnect, or repeated errors occur. |

*Bonus safety net:* Keep **3 high-res static screenshots** (Failed Payload, Headers tab, Terminal receiving replay + DispatchGrid success) in a local folder right beside the MP4 in case you even want to pause and talk through headers calmly during Q&A.

### 3. The Anti-Freeze Recovery Playbook
The biggest live-demo trap is saying *"hold on, let me try that one more time"* for 90 seconds. Commit to two hard clocks:

- **5-second rule** on clicks/requests: Wait at most 5 seconds. Do **not** mash Refresh.
- **15-second rule** on fixes: One quick retry max. If it's still broken at 15 seconds, **pivot to Tier 2 or Tier 3 immediately** and keep talking.

| What breaks on air | Immediate action (≤15s) | Exact line to say (so you don't freeze) |
| :--- | :--- | :--- |
| **Live webhook trigger hangs / never shows up** | Switch to pre-loaded **Tab 2** (Tier 2). | *"Staging's being a little slow to reflect the new event, so I'll jump straight to an identical failure we already captured—same payload and headers."* |
| **Headers tab spins or UI freezes** | Switch to **Tier 3 local MP4** scrubbed to ~1:30 (or Headers screenshot). | *"Looks like staging just blipped on our end—classic live demo. Rather than make you watch a spinner, I'll flip to a clean capture of this exact view so we keep moving."* |
| **Tunnel disconnects / replay fails to reach localhost** | Hit Up-Arrow + Enter **once**. If still failing at 15s, jump to **Tier 3 MP4** at the Replay beat (or static terminal screenshot). | *"My local tunnel just dropped on this connection—let me flip to the capture of that replay landing so you can see the exact response and audit trail."* |
| **Running behind (at 4:15 and haven't replayed yet)** | Skip reading individual headers—just name them in one breath—and go straight to Replay. | *"We've got the exact headers right beside the payload for debugging—let's jump straight to replaying this into the local tunnel."* |
| **You hit a typo / leak a real secret in Headers** | Immediately switch windows (Terminal or slide) and stop sharing that tab; fix off-screen or jump to Tier 3. | *"Quick swap—that tab had a staging token I'll keep off screen; let's look at the sanitized capture of the same flow."* |
| **Webinar audio/video drops entirely** | Don't fight office Wi-Fi—flip to phone hotspot / dial-in audio immediately. Let co-host cover for 30–60s. | *(When back:)* *"Sorry about that drop—switched over to a backup line. Let's pick right back up at [Replay / Headers]."* |

### 4. Placeholders & Secret-Safety Checklist (Run Once CLI + JSON Are Finalized)
Fill these in before you record the Tier 3 backup MP4:

- [ ] `[CLI_TUNNEL_COMMAND]` — exact command saved in a local text note **and** primed as the last entry in terminal history (never retype flags live).
- [ ] `[LOCAL_TUNNEL_URL]` — copied to clipboard manager / scratchpad so pasting takes 1 second.
- [ ] `[SAMPLE_PAYLOAD_JSON]` — realistic, readable (**10–15 lines max** so attendees can actually parse it on a compressed webinar stream), synthetic data only.
- [ ] `[KEY_FIELD_TO_POINT_OUT]` — pick **one** field to verbally highlight so your eye doesn't wander.
- [ ] `[FAILURE_STATUS_CODE]` — confirm the exact status/label DispatchGrid displays.
- [ ] `[HEADER_NAMES]` — verify the 2–3 exact header names shown (`Content-Type`, event/delivery ID, signature header) and **scrub/use test secrets**—inspecting headers on a live stream is one of the easiest places to accidentally leak an API key, bearer token, or real email address.
- [ ] `[TRIGGER_COMMAND_OR_BUTTON]` — decide whether you'll trigger live (snappy staging) or start from a pre-captured failure (zero ingest risk).
- [ ] **Re-time out loud once with real clicks.** Silent reading runs ~20–30% faster than live speaking; confirm you land around 5:30–5:45.
- [ ] **Record Tier 3 MP4 *after* locking the above** so the fallback matches the exact command, JSON, and headers you narrated.

### 5. T-Minus Runbook (Copy Next to Your Camera)
- **T-30 min:** Switch to wired Ethernet or phone hotspot (disable auto-join on staging Wi-Fi). Quit Slack, email, calendar popups; turn on Do Not Disturb. Close all unrelated tabs and hide bookmarks bar. Bump browser to 125–150% zoom and terminal font up.
- **T-15 min:** Start the local handler + tunnel, trigger 2 test failed events, do 1 full replay smoke test to confirm green. Open Tab 2 (pre-seeded failed event, do **not** refresh). Open Tier 3 MP4 in QuickTime/VLC locally behind your browser, muted, paused at the start.
- **T-5 min:** Verify no real tokens/emails appear in headers or terminal history (`clear` messy scrollback). Decide right then: *"If staging felt sluggish in my smoke test, I'm skipping the live trigger and opening the pre-captured failure directly."*
- **T-1 min:** Have the DispatchGrid failures view visible, terminal one `Cmd+Tab` / `Alt+Tab` away, and your exact recovery lines printed or open on a side screen.

---

Once you finalize the CLI tunnel command, sample payload JSON, and exact header names you want to highlight, paste them here and I can slot them directly into the script and trim it to the exact second.
