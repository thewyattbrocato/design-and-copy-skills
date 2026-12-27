**Target runtime:** 6:00 live webinar demo (360 s) | **Format:** Annotated live-checkpoint runbook | **Actual spoken word count:** 634 words (~106 WPM overall; ~125 WPM active speaking with ~56 s reserved for pauses, screen reads, switches, and live waits)

## Spoken Demo Flow (6:00 Runbook)

Keep every checkpoint independently enterable. If a step stalls past 5 seconds, jump straight to the matching recovery line in the resilience plan below instead of debugging on air.

| Time / Checkpoint | Visual / On-Screen | Spoken Script (634 words total) |
|---|---|---|
| **0:00–0:30**<br>Cold Open & Payoff<br>*(CP0 — Cached tab, low risk)* | Pre-staged DispatchGrid view showing one caught failed event (clear stale rows before air time) alongside an idle local terminal pane. **Hold 3 s.** | A dropped webhook rarely announces itself. When an incoming event fails silently, you usually find out after something downstream breaks. Here's DispatchGrid holding onto that failed payload instead of losing it. We'll walk through how it caught the failure, inspect the headers, and replay that exact event to a local tunnel. |
| **0:30–1:20**<br>Catch Failed Payload — Trigger<br>*(CP1A — High network risk)* | Pre-staged sender or terminal zoomed to readable font size with `[sample payload JSON]` aimed at `[failure condition, e.g., offline endpoint or error response]`. Trigger once, switch to DispatchGrid `[failed-events view]`. **Wait 3–4 s** for entry to appear. | Let's start with what happens the moment a delivery goes wrong. We've staged a small sample payload on screen, and we're sending it toward a target that fails to accept it. Without a router sitting in front, that event disappears once the sender gives up. Here, DispatchGrid sits between the sender and your app. As soon as delivery fails, DispatchGrid catches the request instead of letting it drop. Notice we didn't have to ask the sender to resend anything. The failed event is already captured and waiting. |
| **1:20–2:10**<br>Catch Failed Payload — Verify Body<br>*(CP1B — Medium risk; pre-staged fallback)* | Open the caught event at `[click target]` (or pre-staged identical row). Zoom `[sample payload JSON]` body so keys fit without horizontal scrolling. **Hold 3 s** silently while viewers read. | Take a look at the caught entry right here. You can see the failed event in the list, along with the JSON body that arrived. I won't read every field aloud, because the point is you're looking at the payload that actually showed up. When you're debugging a broken integration, trusting the original payload matters. If a field changed shape or came through empty, you see it straight away instead of guessing from partial app logs. That gives you a clean snapshot before you touch a single line of local code. |
| **2:10–2:50**<br>Inspect Headers — Open View<br>*(CP2A — Medium risk; cached tab)* | Switch to `[headers tab or panel]` on the same caught event. Zoom `[key header 1]` and `[key header 2]` into view; do not scroll rapidly or read raw strings aloud. **Hold 3 s.** | Now let's check the headers, because the JSON body rarely tells the whole story. On screen you'll see the incoming request headers attached to that same failed delivery. I'm skipping the raw strings here so you don't have to watch me read long header values aloud. What matters is having them right beside the payload. When a webhook breaks, the culprit is often outside the body. Think of a missing header, a version mismatch, or a content type your handler didn't expect. |
| **2:50–3:30**<br>Inspect Headers — Debug Decision<br>*(CP2B — Low risk)* | Visually highlight `[key header to point out]` and pause cleanly without clicking around. **Hold 2–3 s** before switching to terminal. | Checking these headers helps you separate a bad incoming request from a bug in your own handler. That distinction keeps you from chasing the wrong fix. If the sender sent bad headers, you report it upstream with proof. If the headers look right, you know it's safe to pull the exact same event down to your machine and reproduce it locally. |
| **3:30–4:05**<br>Replay — Local Tunnel Ready<br>*(CP3A — Pre-connected before air)* | Switch to pre-opened zoomed terminal showing `[CLI tunnel command]` already running and listening, plus local app server log pane below or beside it. Do not read CLI flags aloud. **Hold 3 s.** | Here's the local tunnel I started before we went live, so it's already listening and pointed at my dev server. I'm not reading the flags aloud, though you can see the tunnel command at the top of the terminal. In practice, this keeps you from writing fragile fake payloads by hand just to test a fix. Your local code gets the real failed event. |
| **4:05–4:40**<br>Replay — Trigger Replay<br>*(CP3B — Highest network risk)* | Switch to DispatchGrid `[replay control]`, select `[local tunnel destination]`, trigger replay once. Immediately bring terminal into view. **Wait 4–5 s** for delivery. | Now let's send that caught event down the tunnel. Back in DispatchGrid, we point the replay action at the local tunnel destination and trigger it once. You don't have to copy the JSON or rebuild the headers by hand. DispatchGrid replays the captured event straight through to the running listener, so we can watch the request land. Give it a quick second to arrive. |
| **4:40–5:20**<br>Replay — Confirm Receipt<br>*(CP3C — Verify state)* | Terminal shows `[local handler output]` matching the payload/headers; DispatchGrid shows `[replay confirmation state]`. Briefly highlight one matching field visually without reading IDs aloud. **Hold 4 s.** | There it is inside the local handler terminal. The exact payload and headers came across through the tunnel, and DispatchGrid shows the replay result on screen. If my handler throws an error, I fix the code locally and replay that same event again without waiting for another webhook to fire. That turns a guesswork reproduction into a repeatable local check. |
| **5:20–6:00**<br>Final State & Next Step<br>*(CP4 — Cached / static, low risk)* | Hold side-by-side on the caught event / replay result and local handler output. Overlay or show `[next-step link]`. **Hold 4 s** silently before handing to Q&A. | That's the full loop in three steps. DispatchGrid caught a failed payload instead of dropping it, surfaced the headers right beside the body, and replayed that exact event into a local tunnel so you can debug with real data. When you're ready to test it with your own webhooks, open the link on screen to get started. Drop any edge cases you hit into the chat, and we'll tackle them in Q and A. |

---

## Live-Demo Resilience Plan

### 1. Live vs. Pre-Staged vs. Backup Triage

| Step | Mode | Risk | Primary Fallback (Local Disk) |
|---|---|---|---|
| **CP0** Cold Open | Pre-staged cached tab | Low | Static screenshot (`CP0-payoff.png`) |
| **CP1A** Trigger failure | Live | **High** (staging Wi-Fi) | Pre-seeded `CP1` tab + muted captioned clip (`CP1-capture.mp4`) |
| **CP1B / CP2** Body & headers | Pre-loaded tab (avoid refreshing) | Medium | Static screenshots (`CP1-payload.png`, `CP2-headers.png`) |
| **CP3A** Local tunnel | Pre-connected *before* air | **High** (drops break tunnel) | Muted captioned clip (`CP3-replay.mp4`) |
| **CP3B / CP3C** Replay & receipt | Live | **Highest** (outbound replay + tunnel) | Muted captioned clip (`CP3-replay.mp4`) + side-by-side PNG (`CP3-result.png`) |
| **CP4** Closing state | Cached tab / static frame | Low | Static screenshot (`CP4-summary.png`) |

### 2. Pre-Flight Hardening for Dropping Staging Wi-Fi

- **Keep the webinar stream off staging Wi-Fi.** Put the presenter laptop on wired Ethernet or a tested cellular hotspot for both the webinar broadcast and demo traffic; if staging Wi-Fi drops mid-demo, you lose audio and screen share alongside DispatchGrid.
- **Pre-connect the tunnel before going live.** Run `[CLI tunnel command]` 5–10 minutes early and confirm one dry-run event hits `[local handler output]`, then run your reset step. Never start or authenticate the tunnel cold on air.
- **Stage 4 independent browser tabs + 1 local backup folder.** Label tabs `CP0`, `CP1`, `CP2`, `CP3` with data already fetched and auto-refresh disabled so a drop does not blank loaded screens. Store backup MP4s and PNGs locally on disk — never in Google Drive, Notion, or YouTube.
- **One-command reset path.** Keep `[reset script or clean workspace tab]` ready so rehearsal and showtime start from a single caught event using deterministic `[sample payload JSON]` instead of manual record cleanup.
- **Test legibility and silence distractions.** Turn on Do Not Disturb, hide bookmarks and Slack badges, and zoom browser/terminal text so JSON and headers read clearly on smaller webinar windows. If possible, give a co-host the backup PNG/MP4 deck in case your connection stalls entirely.

### 3. Five-Second Rule & Calm Recovery Lines

Wait no more than **~5 seconds** (one slow breath) for any network step. Do not improvise CLI flags or claim a failed step succeeded — disclose the switch plainly and keep moving:

- **CP1A capture stalls or drops:** *"Staging network is lagging here, so I'm jumping straight to the same failed event I staged right before we went live."* → Switch to pre-staged `CP1` tab.
- **CP1B / CP2 tab fails to load headers:** *"That tab is taking a beat to load, so let's pull up the captured snapshot of the exact same event and headers."* → Switch to `CP1-payload.png` or `CP2-headers.png`.
- **CP3A tunnel dropped before replay:** *"Our connection to the tunnel dropped just now, so rather than reconnect live on air, I'll play the short captioned clip recorded from the same workflow."* → Play local `CP3-replay.mp4` (keep any real delivery wait disclosed rather than implied instantaneous).
- **CP3B / CP3C replay hangs past 5 s:** *"The replay isn't arriving over this connection within a few seconds, so let's switch to the pre-recorded clip of the event landing in the local handler."* → Play `CP3-replay.mp4` and finish on `CP3-result.png`.

### 4. Accessibility Built In

- **Integrated description:** Spoken narration names each essential outcome (caught event, headers beside the body, replay arriving locally) instead of relying on pointer cues alone.
- **Captions:** Enable live webinar captions and include captions on backup MP4 clips (plus speaker labels if a co-host joins and any meaningful alert/error sound cues), placed clear of bottom terminal output.
- **Descriptive transcript:** For the replay page, pair the spoken script with brief bracketed notes describing `[sample payload JSON]`, `[key header to point out]`, `[CLI tunnel command]`, and `[local handler output]`.

---

**Follow-up notes:**
1. **Finalize before shooting backup assets:** Lock `[CLI tunnel command]`, `[sample payload JSON]`, `[failure condition]`, `[click target]` / `[failed-events view]` / `[headers tab or panel]` / `[replay control]` / `[local tunnel destination]` / `[replay confirmation state]` / `[local handler output]`, `[key header to point out]`, `[reset script or clean workspace tab]`, and `[next-step link]` first, then record `CP1-capture.mp4`, `CP3-replay.mp4`, and the matching screenshots from that exact run so live and fallback frames match.
2. **Intentionally left out to hold 6:00:** Tunnel installation and auth setup, reading JSON/header keys line by line, retry-policy internals, and multi-error edge cases belong in the follow-up setup doc or Q&A rather than inside the demo clock.
