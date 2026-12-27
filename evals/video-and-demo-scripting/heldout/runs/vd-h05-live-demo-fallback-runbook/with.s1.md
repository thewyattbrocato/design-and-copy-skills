# DispatchGrid 6-Minute Live Webinar Demo Runbook

**Target runtime:** 6:00 (360 seconds)  
**Spoken word count:** 622 words (~104 WPM including pauses; ~5:11 speaking at 120 WPM, leaving ~49s for terminal output, screen scans, and transitions; fits even at 110 WPM with 21s to spare)  
**Format:** Annotated live-checkpoint runbook (written for developer CLI/UI pace, 110–130 WPM active). Exact syntax stays on screen; narration covers intent and outcome.

---

## Live Checkpoint Script

Every checkpoint is self-contained. If a risky step stalls past **5 seconds**, jump straight to its fallback without waiting on air.

### Checkpoint 1 — Hook & Outcome Preview (`0:00–0:40` | 71 words | **Low risk — pre-staged**)

- **Pre-staged state:** `Tab 1` open to `[failed-events view]` showing one seeded failure row. Bottom of screen clear of live caption bar.
- **Fallback:** Static screenshot `Tab 1B` (same view).

| Time | Visual / On-Screen | Audio / Voiceover |
|---|---|---|
| `0:00–0:15` | Hold on seeded failed delivery row in DispatchGrid (`[failed-events view]`). Highlight status, source, and timestamp visually (no scrolling yet). | A failed webhook shouldn't turn into a guessing game after someone reports missing data. Here's the flow you get with DispatchGrid instead. |
| `0:15–0:40` | Optional 2–3s quick pan or subtle callouts for `1. Catch`, `2. Inspect headers`, `3. Replay local`. Keep UI uncluttered. Pause ~4s before advancing. | It catches the failed payload, opens the exact request headers, and replays that same event straight into a local tunnel on your machine. You don't dig through scattered logs or ask an upstream sender to fire that event again. Let's start with a delivery that just missed its target. |

---

### Checkpoint 2 — Catch a Failed Payload (`0:40–2:15` | 158 words | **High risk if triggered live / Low risk if pre-staged**)

- **Pre-staged state:** `Tab 1` already contains one seeded failed event using `[payload JSON]` (synthetic, no customer data). Live trigger is optional only on wired/stable network.
- **Fallback:** Skip live trigger; stay on the seeded row in `Tab 1` (or play captioned clip `Clip-2-Catch.mp4` if demonstrating arrival animation).
- **Calm recovery line:** *"Staging network is lagging here, so I'm jumping straight to the pre-staged failure we captured right before the session using the same sample payload."*

| Time | Visual / On-Screen | Audio / Voiceover |
|---|---|---|
| `0:40–1:30` | Trigger sample failure against staging only if wired network is green; otherwise focus directly on seeded failed row showing `[failure status code]`, `[webhook source]`, and timestamp. Hold ~6s on row. | When an upstream sender fires a webhook and the target rejects it, that failure shouldn't vanish. DispatchGrid routes the webhook and catches the failed delivery instead. Right here, you can see the failed status, the source, and the timestamp without digging into server logs. Notice we didn't have to guess whether the sender fired at all. DispatchGrid confirms the event arrived and flags the failure status right on screen. That gives you a clear starting point before you touch a single line of code. |
| `1:30–2:15` | Open `[payload JSON]` inside `[delivery detail panel]`. Zoom text so keys stay legible on small screens. Hold ~8s silently at the end so viewers scan the structure. | Now let's open the payload body it captured. This is a synthetic sample event, so there's no customer data on screen. DispatchGrid keeps the original JSON intact, so you can read the exact fields the sender shipped instead of parsing escaped logs. That matters when a bug only shows up for one specific field shape or edge case. Instead of writing a mock by hand, you already have the real payload ready to inspect. |

---

### Checkpoint 3 — Inspect Request Headers (`2:15–3:40` | 154 words | **Low risk — read-only UI**)

- **Pre-staged state:** `Tab 2` opened directly to the headers view of the same seeded failed event, with sensitive header values masked/redacted.
- **Fallback:** Static screenshot `Tab 2B` with three headers highlighted.

| Time | Visual / On-Screen | Audio / Voiceover |
|---|---|---|
| `2:15–2:55` | Switch to `[headers view]` on the same failed event. Do not scroll rapidly through raw header tables. Pause ~4s as view settles. | Often the bug isn't inside the JSON body at all. It hides in the request headers, where signatures, content types, and event IDs travel alongside the payload. If you only log the body, you miss the exact metadata your handler uses to verify and route the call. Let's switch to the captured headers for this same delivery. When you share this view with teammates, everyone checks the same source of truth. |
| `2:55–3:40` | Visually highlight three rows in sequence: `[content-type header]`, `[signature header — masked value]`, `[event-id header]`. Never read raw hashes or IDs aloud. Pause ~3–4s. | Instead of reading raw hashes aloud, look at three highlighted lines. Content type tells you the format your handler expected to parse. The signature header shows what arrived for verification, with sensitive values redacted for this demo. The event identifier ties this call back to the sender without guesswork. Notice how checking these takes a moment once they're sitting right beside the payload body. Now that we know what arrived, we can stop reading logs and replay this exact event into local code. |

---

### Checkpoint 4 — Replay to a Local Tunnel (`3:40–5:20` | 173 words | **High risk — external tunnel + Wi-Fi**)

- **Pre-staged state:** Split screen or side-by-side layout: zoomed terminal pre-loaded with `[CLI tunnel command]` (no live flag typing) + DispatchGrid `[replay control label]`. Local listener already running.
- **Fallback:** Muted, captioned backup clip `Clip-4-Replay.mp4` in `Tab 3` (disclose any trimmed wait with on-screen label `Wait time trimmed — unedited duration: [measured duration]`). Tier-3 fallback: static screenshot `Tab 4` showing terminal log + succeeded replay row.
- **Calm recovery line (tunnel fails to connect):** *"Our office staging connection just dropped the tunnel handshake, so I'm switching to a pre-recorded capture of this exact command and replay run from earlier so you can see both sides update."*
- **Calm recovery line (replay hangs >5s):** *"That replay call is stalling on staging Wi-Fi, so let's pull up the pre-recorded result from earlier using the same payload and tunnel setup."*

| Time | Visual / On-Screen | Audio / Voiceover |
|---|---|---|
| `3:40–4:30` | Run pre-staged `[CLI tunnel command]` (exact syntax readable on screen, font bumped). Wait up to 5s for connected/listening line; trigger fallback immediately if stalled. Hold ~6s once connected. | Next, I need a path from DispatchGrid back to the service running on my laptop. In this terminal, I've already got our local tunnel command ready so you don't have to watch me fight flags. Running it opens a temporary tunnel straight to my local listener, and we'll share the exact command syntax in the written guide after the webinar. Watch the terminal confirm the tunnel is connected and listening before we send anything. Keeping that check visible prevents guessing whether a replay failed locally or upstream. |
| `4:30–5:20` | In DispatchGrid, target local tunnel URL (do not read URL aloud) and trigger `[replay control label]`. Show both updates: incoming log line in terminal + replay status updating to succeeded (`[success status code]`) in DispatchGrid. Hold ~7s on dual end state. | Now, back in DispatchGrid, we point the replay at that local tunnel and send the same captured event again. Nothing gets retyped, and the headers travel right alongside the original payload. Once that call finishes, two things update so you know the loop worked. First, my local terminal logs the incoming request arriving through the tunnel. Second, DispatchGrid shows the replay attempt succeeded against our local endpoint. That means you can set a breakpoint, fix your handler, and replay the exact failing delivery until it passes. |

---

### Checkpoint 5 — End State & Next Step (`5:20–6:00` | 66 words | **Low risk — static hold**)

- **Pre-staged state:** Stay on completed dual view (or `Tab 4` fallback screenshot showing `[success status code]` + terminal hit). Small overlay or chat link ready for `[quickstart link]`.

| Time | Visual / On-Screen | Audio / Voiceover |
|---|---|---|
| `5:20–6:00` | Hold steady on final state (DispatchGrid succeeded replay + terminal request log). Post `[quickstart link]` in webinar chat for copy-pasteable `[CLI tunnel command]` and `[payload JSON]`. Pause ~7s before Q&A. | That's the whole workflow. DispatchGrid caught the failed payload, preserved the headers you need to diagnose it, and replayed that exact event straight to a local tunnel so you can fix the bug in place. Next, grab the written quickstart linked in chat to copy the tunnel command and sample payload when you test it yourself. I'll leave the final state up while we open questions. |

---

## Live-Demo Resilience Plan (Unstable Office Wi-Fi)

### 1. Triage: Live vs. Pre-Staged vs. Pre-Recorded

| Step | Mode on air | Risk | Backup asset | Trigger to switch |
|---|---|---|---|---|
| Failed-event overview (`CP1`) | Pre-staged UI | Low | `Tab 1B` screenshot | Browser unresponsive |
| Catching failed payload (`CP2`) | Pre-staged (live trigger optional only on wired Ethernet) | High | `Tab 1` seeded row / `Clip-2-Catch.mp4` | >5s spinner or drop |
| Header inspection (`CP3`) | Pre-staged read-only UI | Low | `Tab 2B` screenshot | UI lag/crash |
| Tunnel startup + replay (`CP4`) | Live CLI + replay | High | `Clip-4-Replay.mp4` + `Tab 4` screenshot | Handshake failure or >5s replay stall |
| **Broadcast stream itself** | Webinar platform | High | Co-host / cellular hotspot | Audio crackle or disconnect warning |

### 2. Harden the Network Before Going Live

Do not run either the webinar stream or the live tunnel over dropping staging Wi-Fi.

- **Primary:** Wired Ethernet connection at the office (or run the webinar from a known-stable location).
- **Backup network:** Phone hotspot on a separate cellular carrier, tethered and tested before the call—do not rely on switching Wi-Fi SSIDs mid-demo while sharing screen.
- **Broadcast safety:** Keep a co-host/moderator signed in from a different network with a copy of `Clip-4-Replay.mp4` and the screenshot deck (`Tab 1B`, `Tab 2B`, `Tab 4`). Agree on one phrase (*"If I freeze, share backup clip and hold Q&A while I reconnect on hotspot"*).
- **Quiet machine:** Close Slack, cloud-sync apps, Docker pulls, and extra browser tabs. Turn on Do Not Disturb so popups cannot cover terminal output or leak internal messages.

### 3. Pre-Staged Browser Tabs, Terminal, and One-Command Reset

Set this up in a clean browser profile (no extensions, bookmarks bar hidden, zoomed to 125–150%):

- `Tab 1`: Seeded failed event (`[failed-events view]`) ready to expand `[payload JSON]`
- `Tab 1B`: Static screenshot of `Tab 1`
- `Tab 2`: Same event open to `[headers view]` (secrets masked)
- `Tab 2B`: Static screenshot of `Tab 2` with the three headers boxed
- `Tab 3`: Local video player / browser tab queued at frame 0 of muted, captioned `Clip-4-Replay.mp4` (and `Clip-2-Catch.mp4` if showing live arrival)
- `Tab 4`: Static screenshot of completed replay + terminal hit
- `Tab 5`: `[quickstart link]` / written docs page (for Q&A reference)
- **Terminal:** Font large enough to read on a phone viewport, history cleared except `[CLI tunnel command]` and `[local listener start command]`. Keep a single `[reset command / script]` ready to clear replayed test rows and re-seed one clean failure before rehearsal or a second take—never delete records manually on air.

### 4. Accessibility Built Into the Run

- **Integrated description:** Already written into the spoken script—status changes, header roles, and both replay confirmations are voiced naturally rather than called out as "look at this red box."
- **Live captions:** Turn on webinar closed captions and label speakers if a co-host steps in. Note any audible alert chime if one fires during delivery/replay. Keep the bottom ~15% of the shared window clear of terminal output and `[replay control label]` so captions do not cover them.
- **Post-webinar transcript + written companion:** Export a clean descriptive transcript (spoken lines plus short `[screen action]` brackets) and link the written quickstart so viewers copy `[CLI tunnel command]` and `[payload JSON]` instead of pausing video frames.

### 5. Day-Of Rehearsal & Pacing Safety

- Do two timed run-throughs with the **fallback path triggered on purpose** once so switching tabs feels automatic rather than startling.
- **If running 30 seconds late:** Drop the final sentence of Beat 2a, Beat 3a, and Beat 4a (saves ~42 words / ~21s) and shorten the silent JSON hold from 8s to 3s instead of speeding up your voice.
- **Honesty rule:** Always say plainly when you switch to a pre-staged row or pre-recorded clip; never frame a backup clip as live execution or leave edited waits unlabeled.

---

**Follow-up notes:**
1. **Placeholders to finalize before rehearsal and backup recording:** `[CLI tunnel command]`, `[local listener start command]`, `[payload JSON]` (confirm synthetic/no PII), `[failed-events view]`, `[delivery detail panel]`, `[headers view]`, `[replay control label]`, `[failure status code]`, `[success status code]`, `[webhook source]`, exact header names (and confirm secret masking), `[reset command / script]`, `[measured duration]` if any backup clip is trimmed, and `[quickstart link]`.
2. **Recording order:** Lock `[CLI tunnel command]` and `[payload JSON]` first, verify once end-to-end, *then* record `Clip-2-Catch.mp4` and `Clip-4-Replay.mp4` (muted, captioned, same zoom level) plus the three static screenshots so the backup matches the live UI verbatim.
