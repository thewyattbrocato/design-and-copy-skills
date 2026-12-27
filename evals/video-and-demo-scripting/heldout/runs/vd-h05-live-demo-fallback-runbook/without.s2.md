Below is a **6-minute spoken demo flow** (~700 spoken words, leaving ~35–40 seconds for clicks, scrolling, and delivery latency) followed by a **resilience plan** built specifically around flaky office staging Wi-Fi.

Because your CLI tunnel command and payload JSON aren’t finalized yet, unconfirmed values are marked in `<ANGLE_BRACKETS>` so you can slot them in cleanly without having to rewrite the script.

---

## 1. Placeholders to finalize before rehearsal

| Placeholder | What to plug in | Screen-share tip |
| :--- | :--- | :--- |
| `<EVENT_TYPE>` | Webhook event name you’re triggering (e.g., an invoice, order, or user event) | Keep it recognizable to your audience. |
| `<FAILED_STATUS>` | Failure code DispatchGrid catches (e.g., `500`, `401`, timeout) | Pick **one** clear failure mode. |
| `<KEY_HEADER_1>`, `<KEY_HEADER_2>` | The 1–2 headers worth calling out (e.g., signature, content-type, retry/idempotency header) | **Mask or use throwaway values** for any auth/secret header before going live. |
| `<PAYLOAD_JSON>` | Your finalized JSON body | Keep it under ~15 lines (or collapse unrelated keys) so it’s readable on screen share. |
| `<TUNNEL_CMD>` | Exact CLI command that opens your local tunnel | Wrap it in a short shell alias or copy-paste snippet so you aren't live-typing flags. |
| `<LOCAL_ENDPOINT>` | Local port/route receiving the replay | Make sure it returns a clean `200` and logs one readable line. |
| `<FIX_REASON>` | Why the replay succeeds locally when it failed before (e.g., fixed handler bug, started service, corrected signature secret) | One sentence max—don’t drift into a separate debugging tangent. |

---

## 2. Spoken demo flow (6:00)

**Window layout:** Split screen or two easy `Cmd+Tab` / `Alt+Tab` windows: **DispatchGrid dashboard** (125–150% zoom) and a **clean terminal** (16–18 pt font, cleared buffer, no Slack/email notifications).

### 0:00 – 0:35 · Frame the problem *(~75 words)*
- **On screen:** DispatchGrid dashboard (event list already visible—no login screen).
- **Say:**
  > “If you’ve ever debugged a broken webhook in production, you know the hardest part isn’t usually fixing the bug—it’s catching the exact event that failed and reproducing it on your own machine without asking the sender to fire it again.
  >
  > For the next five minutes, I’ll walk through three things in DispatchGrid: how it catches a failed payload, how we inspect the headers to see what went wrong, and how we replay that exact event straight to a local tunnel.”

### 0:35 – 1:45 · Catch the failed payload *(~130 words)*
- **On screen:** Events/deliveries view filtered to (or showing) the failed `<EVENT_TYPE>` entry. *(Pre-stage this event before you go live so you aren’t waiting on an upstream trigger during the opening minute.)*
- **Action:** Click into the failed delivery row.
- **Say:**
  > “Here’s a failed `<EVENT_TYPE>` delivery that DispatchGrid caught for us. Notice the status—`<FAILED_STATUS>`—and the fact that instead of silently vanishing into a retry loop or disappearing when our endpoint threw an error, the full attempt is sitting right here in the log.
  >
  > I’ll open it up. Down here is the raw payload we received: `<PAYLOAD_JSON>`—I’m not going to read every field, just notice this is the exact body that hit our router, preserved untouched. So even if the problem only happened for one weird customer record, we don’t have to guess what the request looked like or mock it by hand.”
- **Check:** You should be around **1:45** when you pause briefly on the payload.

### 1:45 – 3:05 · Inspect the headers *(~155 words)*
- **On screen:** Switch to or scroll to the **Headers** panel of the failed delivery.
- **Action:** Hover or highlight `<KEY_HEADER_1>`, then `<KEY_HEADER_2>`. *(Double-check no real secrets are visible.)*
- **Say:**
  > “Half the time, though, the bug isn’t in the JSON body at all—it’s in the headers. So let’s look right next to the payload.
  >
  > Here’s `<KEY_HEADER_1>`—this is the first thing I check when a webhook rejects or fails verification, because a wrong format or stale value here breaks processing before your handler even reads the body. Right below it is `<KEY_HEADER_2>`, which gives us the delivery context we need to trace this specific attempt end to end.
  >
  > That combination—raw payload plus exact inbound headers—means when I pull this event down locally, I’m reproducing the real request byte for byte, not a watered-down curl guess. So let’s send it to my laptop.”

### 3:05 – 4:45 · Start local tunnel & replay *(~185 words)*
- **On screen:** Switch to (or focus) the terminal side with two clean panes: **top pane** for the tunnel, **bottom pane** for your local app logs.
- **Action:**
  1. Run `<TUNNEL_CMD>` *(have it pasted/aliased, or already running if Wi-Fi feels shaky—see Tier 2 below)*. Wait 2–3 seconds for the tunnel URL.
  2. Switch back to DispatchGrid, select the **Replay** control, target the tunnel URL / `<LOCAL_ENDPOINT>`, and click send.
- **Say:**
  > “In my terminal, I’ll start the local tunnel using `<TUNNEL_CMD>`. *(Pause 2s for URL.)* That gives DispatchGrid a live route straight to `<LOCAL_ENDPOINT>` running on my machine—no staging deploy required to test a fix.
  >
  > I’ve already got `<FIX_REASON>` in my local handler. Back in DispatchGrid, I pick the failed event, hit replay, and point it at that tunnel. *(Click replay.)*
  >
  > What I like about doing it this way is that DispatchGrid replays the *original* captured event—same payload, same headers we just inspected—without changing the source system or waiting for another real event to happen. And notice I’m keeping the original failed entry in the log so we always have a clean audit trail of what broke versus what we replayed.”
- **Check:** Hit **4:45** as you flip back to the terminal to show it arriving.

### 4:45 – 5:35 · Verify the result *(~95 words)*
- **On screen:** Local terminal showing the received event + DispatchGrid showing the replayed delivery as succeeded (`200` / green).
- **Action:** Point to the matching event log in the terminal, then flick back to the dashboard status.
- **Say:**
  > “And there it is—arrived straight in my local terminal. Same payload, same `<KEY_HEADER_1>` header, and this time our local handler returned a clean success.
  >
  > Back in DispatchGrid, the replay shows up right alongside the original failure with its updated status, so anyone else on the team can see what failed, what we replayed, and that it actually succeeded. No guesswork, no copy-pasting giant JSON blobs into Postman, and no risky test pushes to staging.”

### 5:35 – 6:00 · Wrap *(~55 words)*
- **On screen:** Hold on the green replay result (or switch cleanly to your closing slide).
- **Say:**
  > “So that’s the whole loop in under six minutes: catch the failed webhook, inspect the exact headers and payload, and replay it straight into a local tunnel to verify the fix. That’s the difference between losing an afternoon chasing phantom webhook bugs and closing them in minutes. Happy to take questions on how it fits your stack.”

**If you’re running 30–45s long (your cut line):** At 4:00, skip talking through the audit-trail sentence in Beat 4 and shorten Beat 5 to *"There it is in the terminal, clean 200 in DispatchGrid—same payload, same headers."*

---

## 3. Live-demo resilience plan (for flaky staging Wi-Fi)

### A. Fix the network *before* you hit “Share Screen”
Don’t rely on office staging Wi-Fi during the broadcast—assume it *will* drop at minute 3.
1. **Primary connection:** Plug into **wired Ethernet** if available. If not, tether your laptop to a **phone over USB** (cell data + USB avoids congested office Wi-Fi channels and doesn’t degrade like a wireless hotspot).
2. **Disable auto-fallback:** Turn **off** office Wi-Fi completely once Ethernet/USB tether is up so your OS doesn't silently roam onto a flaky AP mid-demo.
3. **Run a 5-minute soak test** from the exact desk/room you’ll present from while running a screen share or test call + `<TUNNEL_CMD>`.
4. **Silence interruptions:** Quit Slack/email/Messages, turn on Do Not Disturb, plug into power, turn off VPN if it interferes with local tunnels, and disable screen sleep.

### B. Build a 3-tier fallback ladder (decide once, never improvise on air)

| Tier | Condition | What’s ready before you start | Action |
| :--- | :--- | :--- | :--- |
| **Tier 1 (Live)** | Connection solid, tunnel connects | Clean terminal, failed event pre-loaded in DispatchGrid, `<TUNNEL_CMD>` ready via alias/clipboard | Run the script as written. |
| **Tier 2 (Pre-warmed)** | Tunnel handshake is slow or upstream fails to trigger a new event | **Already have:** (1) the failed event saved in DispatchGrid, (2) `<TUNNEL_CMD>` started *before* going live, (3) a **second browser tab** showing a completed replay from rehearsal | Skip starting the tunnel live; show the already-open tunnel or flip to the pre-replayed tab. |
| **Tier 3 (Offline proof)** | Staging Wi-Fi drops, DispatchGrid won’t load, or tunnel times out | **1) A silent 1080p screen recording** (~2.5 min MP4, no audio) of the exact happy path, already open in QuickTime/VLC/pinned tab paused at frame 0. **2) Three static backup slides** (Failed payload, Header inspector, Green replay) right after your intro slide. | **Narrate live** over the silent video (or static slides if webinar upload bandwidth itself is choking). |

> **Why static slides *plus* video?** If the *office network* tanks your webinar upload, streaming video frames can turn into mush. Three crisp PNG screenshots in slides take almost zero bandwidth and keep your talk moving cleanly.

### C. The 10-second rule
Never debug in front of a webinar audience for more than **10 seconds**. Keep a phone stopwatch or count silently:
- **0–5s:** Wait calmly (webhooks and tunnel handshakes often take 2–4 seconds—silence feels longer to you than to viewers).
- **6–9s:** Try **one** clean retry (e.g., hit replay once or check the pre-opened tab).
- **10s:** Say the bail-out line and pivot immediately to Tier 2 or Tier 3. Don’t open DevTools, don’t read logs out loud, and don’t apologize repeatedly.

### D. Exact bail-out lines (print these on a sticky note by your camera)
- **Tunnel hangs or drops:**
  > “Looks like our staging tunnel is blinking on the office network—let me flip straight to a capture I recorded earlier today so I can keep you on schedule and show the exact same replay output.”
- **DispatchGrid UI spins or returns a staging error:**
  > “Staging is taking a breather on Wi-Fi right now, so I’ll walk through the exact same failed delivery and header view from our backup tab / capture.”
- **Replay fires in UI, nothing hits local terminal:**
  > “That’s classic tunnel latency—rather than make you watch a blinking cursor, here’s what lands in the terminal once the tunnel completes the handshake.” *(Flip to pre-warmed terminal screenshot/video.)*
- **Typo in `<TUNNEL_CMD>` or command error:**
  > “Classic live-demo typo—let me grab the saved command and run that cleanly.” *(Use alias or clipboard; never hand-edit flags on air.)*
- **Your webinar audio/screen drops completely:**
  > Brief your **co-host/moderator** in advance with one sentence to hold the room for 30–60 seconds: *“Looks like we just hit a brief Wi-Fi blip on the staging line—give us a quick moment to switch to backup slides and pick right back up at the header replay.”* Share the backup PDF/slides with them ahead of time so they can screen-share if needed.

### E. Short pre-flight checklist
- **Day before:**
  - Finalize `<TUNNEL_CMD>`, `<PAYLOAD_JSON>`, and confirm `<KEY_HEADER_1>`/`<KEY_HEADER_2>` contain **no live secrets**.
  - Run **one full timed dry run** (goal: 5:15–5:45 so you have cushion for live pacing).
  - Record your **silent 1080p backup video** + export the **3 static screenshots** with the exact same zoom/theme as your live demo.
  - Send the backup slide deck to your co-host.
- **T-30 minutes:**
  - Connect Ethernet or USB phone tether; turn **Wi-Fi off**.
  - Pre-create and verify the failed `<EVENT_TYPE>` event in DispatchGrid.
  - Test `<TUNNEL_CMD>` end-to-end once, then clear your terminal history view / screen so the terminal looks spotless.
  - Pause the backup video at frame 0 in a separate window (don’t leave it in Finder/Downloads).
- **T-5 minutes:**
  - Close Slack, email, extra tabs, and incognito windows.
  - Confirm DispatchGrid tab zoom (125–150%) and terminal font (16–18 pt).
  - Put your sticky note with `<TUNNEL_CMD>`, your 10-second rule, and the bail-out lines right under the webcam.

---

Once you finalize the CLI tunnel command and payload JSON, share them and I can drop them into the script, verify the exact header callouts, and re-check the 6-minute timing.
