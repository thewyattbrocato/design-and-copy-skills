**Format:** Annotated live-checkpoint runbook  
**Target runtime:** 6:00 (360 seconds)  
**Spoken word count:** 596 words (~120 WPM active speaking pace over 4:58 of speech, leaving ~1:02 for visual-scan pauses, replay waits, and a 15-second live buffer; ~99 WPM effective across the full 6:00)

## Spoken Demo Flow (Independent Checkpoints)

Keep spoken lines free of URLs, raw JSON, and CLI flags—the zoomed screen carries exact syntax while your voice explains intent and outcomes. All pause cues stay in the Visual column so the Spoken Audio column can be read straight off the page.

| Time | Checkpoint & Visual / On-Screen | Spoken Audio | Risk & Fallback |
|---|---|---|---|
| **0:00–0:40** *(40s · 75w)* | **CP0 — Hook & payoff.** Pre-opened browser tab showing DispatchGrid with a failed event already captured (`[status label]`), zoomed clearly above the bottom 15% caption band. Side terminal pre-opened and blank. *Pause ~2.5s on initial view.* | When a webhook fails silently, debugging turns into guesswork. You dig through partial logs, or you ask an upstream sender to fire the event again. In the next six minutes, you'll see a cleaner loop in DispatchGrid. We'll catch a failed payload before it vanishes, inspect the exact headers it arrived with, and replay that same event straight into a local tunnel. No upstream resend needed, and no guessing about what actually hit your endpoint. | **Low.** Pre-loaded tab. If DispatchGrid fails to refresh, stay on the cached view or static screenshot (`backup-overview.png`). |
| **0:40–1:55** *(75s · 139w)* | **CP1 — Catch failed payload.** Trigger `[finalized payload JSON]` against `[staging endpoint]` from pre-staged sender pane. *Wait ~3s for failure entry to appear.* Open the failed record to display the captured JSON body (zoomed readable, no raw IDs read aloud). *Pause ~2.5s for attendees to scan payload shape.* | Let's start with what happens when a delivery fails. I'm firing a test event at our staging route now. Give it a moment to land. There it is. When a downstream endpoint fails to accept it, DispatchGrid keeps the attempt instead of dropping it silently. You can see the failed status right away, plus when it arrived and which route received it. Opening that entry shows the exact JSON body the sender posted. That matters because webhook bugs often hide in unexpected fields or subtle shape changes. You're reading what actually crossed the wire, not a sample copied from docs. And if you work with an external partner, you don't have to wait on them to trigger a second event just to capture the problem. I'll pause briefly so you can scan the body before we move to headers. | **High** (staging Wi-Fi + live POST). **Fallback:** Skip live send after 5s and open Tab 1 (pre-captured failed event seeded before air). Use Recovery Line A below. |
| **1:55–3:10** *(75s · 130w)* | **CP2 — Inspect headers.** Switch to the headers panel for the same failed event. Zoom so rows stay legible on small screens and above the caption area. *Pause ~5s after opening.* Hover or highlight `[key header to inspect]` without reading raw values character by character. *Pause ~3s while body stays visible or tabbed beside it, ~2s transition.* | Sometimes the payload looks completely fine, and the delivery still fails. That's often a header issue. Here are the request headers stored right alongside that failed event. DispatchGrid keeps them attached to the original body instead of stripping them after the error. I'll leave this zoomed in for a few seconds so you can read the rows clearly. When you're debugging a rejected request, headers answer questions the JSON alone can't. You can check details like content type, request signatures, or routing metadata before you touch a line of code. This highlighted header is the one we'll watch when we replay the event. Both the headers and the body stay anchored to this single record. You aren't copying values into a scratchpad or stitching them back together from separate logs. | **Medium** (fetches event detail over staging Wi-Fi). **Fallback:** Switch directly to pre-loaded Tab 2 (or `backup-headers.png`). Use Recovery Line B below. |
| **3:10–4:00** *(50s · 88w)* | **CP3A — Open local tunnel.** Switch to pre-opened terminal (large high-contrast font, cleared scrollback, active prompt above bottom caption band). Paste/run `[exact CLI tunnel command]` targeting `[local port]`. *Pause ~4s for connection line to print; ~2s transition.* | Now let's reproduce that exact request on my own machine. I'm switching to the terminal to start a local tunnel. You won't hear me read the flags out loud, and the full command stays visible here if you want to reference it later. All it's doing is opening a path from DispatchGrid to the handler running locally. Give it a couple seconds to connect. Okay, the tunnel is live and listening. That means I can test a fix against real captured traffic without pushing unfinished code to staging. | **High** (staging Wi-Fi + outbound tunnel). **Fallback:** Switch to pre-connected tunnel tab—or play `backup-replay.mp4` from the tunnel step (muted, captioned, labeled as rehearsal capture). Use Recovery Line C below. |
| **4:00–5:05** *(65s · 104w)* | **CP3B — Replay & verify.** Return to DispatchGrid and trigger replay (`[replay control]`) targeting the active tunnel. *Pause ~5s for round-trip delivery.* Switch to terminal showing the incoming event, highlighting `[finalized payload JSON]` and `[key header to inspect]` arriving intact. Return briefly to DispatchGrid showing `[replay status indicator]`. *Pause ~5s on result.* | Back in DispatchGrid, I'll replay this failed event straight to that local tunnel. Notice I'm not editing the body or mocking up a substitute request by hand. It replays the original captured payload and headers from that failed attempt. Watching the terminal now. There's the incoming request arriving locally. Both the JSON body and the header we flagged earlier came through intact. That means your local handler gets the exact same input it saw in staging. Back in DispatchGrid, the replay status updates to confirm delivery. And the original record is still here whenever you want to replay it again after a code change. | **High** (live replay over staging Wi-Fi + tunnel). **Fallback:** Play `backup-replay.mp4` (or switch to `backup-replay-result.png` if video lags). Label any trimmed wait with real duration (`[measured replay time]`). Use Recovery Line D below. |
| **5:05–5:45** *(40s · 60w)* | **CP4 — Recap & single next step.** Hold on clean final view showing the replayed result next to DispatchGrid status, with a crisp corner callout displaying `[next-step link or CTA]`. *Pause ~10s on final state.* | That's the full loop in one place. DispatchGrid caught the failed payload and kept its headers intact. Then it replayed that exact event straight to a local tunnel. No second trigger needed from the upstream sender. If you want to try this flow with your own webhook payloads, follow the link on screen to get started. Ready for your questions. | **Low.** If a fallback clip or pre-captured tab was used, add one brief plain sentence acknowledging what ran from rehearsal before taking Q&A. |
| **5:45–6:00** *(15s · 0w)* | **Live buffer.** Hold final state silently or hand directly to Q&A if ahead of time. | *(No scripted speech—absorbs a single network stall or fallback switch without running past 6:00.)* | — |

---

## Live-Demo Resilience Plan

### 1. Triage: Live vs. Pre-Staged vs. Pre-Recorded

| Step | Mode | Why | Required safety asset |
|---|---|---|---|
| Failed event capture (CP1) | Live trigger **with pre-staged primary backup** | Staging Wi-Fi is dropping randomly; an inbound webhook stall shouldn't block the rest of the demo. | Pre-captured failed event seeded from deterministic `[finalized payload JSON]` sitting in Tab 1 before air. |
| Header inspection (CP2) | Live tab switch **(pre-loaded)** | Avoids waiting on a fresh network fetch mid-demo. | Event already opened to its headers view in Tab 2 + `backup-headers.png`. |
| Local tunnel start (CP3A) | Live command **with pre-connected tab backup** | Tunnel handshakes fail fast on flaky office Wi-Fi. | Spare terminal tab already connected, or queued video backup. |
| Event replay & arrival (CP3B) | Live replay **with recorded video backup** | Multi-hop network step (DispatchGrid → tunnel → local listener) carries the highest drop risk. | `backup-replay.mp4` (muted, captioned, real duration noted as `[measured replay time]`) + `backup-replay-result.png`. |
| Final CTA / Q&A hold (CP4) | Static view | Zero network dependency. | Clean slide or cached tab with `[next-step link or CTA]`. |

### 2. Five-Second Rule (Never Retry Twice on Air)

If any network step hangs or errors, **wait no more than 5 seconds**, do **not** re-run the command or refresh repeatedly, and switch straight to the next checkpoint or fallback tab. Every checkpoint above is independently enterable so a break in CP1 or CP3A never cascades.

### 3. Calm Recovery Lines (Read Verbatim)

Keep one copy of these lines off-screen so you don't improvise under pressure:

- **A — Staging send stalls or fails (CP1):** *"Staging Wi-Fi is dropping here, so let's skip the live trigger and jump straight to the same failed payload we captured before the call."* → Switch to Tab 1.
- **B — Headers fail to load (CP2):** *"That detail view is waiting on the staging network—here's the pre-loaded header panel for that exact event so you can see every row clearly."* → Switch to Tab 2 or `backup-headers.png`.
- **C — Tunnel command won't connect (CP3A):** *"The office network isn't letting the live tunnel complete right now, so let's switch to a backup recording from rehearsal showing the full tunnel connection and replay."* → Start `backup-replay.mp4` (state clearly that it's recorded).
- **D — Replay doesn't arrive locally within 5 seconds (CP3B):** *"That replay is stalled on the office connection, so I'm switching to the rehearsal capture from `[rehearsal capture timestamp]` so you can see the intact headers and payload land locally."* → Play `backup-replay.mp4` at the replay beat.
- **E — Fallback video stutters or won't play:** *"Skipping straight to the captured before-and-after view so we keep moving—here's the replayed request beside the DispatchGrid status."* → Open `backup-replay-result.png`.
- **F — Chat says text is too small or blurry:** *"Good catch—zooming in one step now and pausing for two seconds so it settles."* → Press zoom once; wait silently for video compression to sharpen.

### 4. Pre-Show Staging & Office Wi-Fi Setup

**Network & machine hardening (30 minutes before air):**
- **Take staging Wi-Fi out of the critical path:** Connect to wired Ethernet if available, or tether from a dedicated cellular hotspot. Disable auto-join on the flaky office SSID so your OS doesn't hop networks mid-stream. (If the webinar call itself uses office Wi-Fi, dropping packets kills audio too—test upload stability on your chosen connection before opening the room.)
- **One-step reset path:** Save `[reset command / script]` to restore deterministic sample state between rehearsals and clear test replays in one command, plus keep a clean backup workspace/tab pre-seeded so you never manually delete records on air.
- **Clean presentation profile:** Dedicated browser window (no extensions, bookmarks bar hidden, Do Not Disturb on, Slack/email/auto-updaters quit).
- **Pre-ordered tabs & windows:**
  - `Tab 1`: DispatchGrid list with the pre-captured failed event visible.
  - `Tab 2`: That exact failed event opened directly to its headers panel (pre-loaded).
  - `Tab 3`: Static backup images (`backup-overview.png`, `backup-headers.png`, `backup-replay-result.png`).
  - `Terminal`: Two tabs — Tab A clean prompt ready for `[exact CLI tunnel command]`; Tab B backup/pre-connected listener (if safe on your setup). High-contrast theme, ≥18–20pt monospace font, zero low-contrast red/green text.
  - `Video player` (queued behind terminal, paused on frame 1, muted, captions on): `backup-replay.mp4`. If any wait time is trimmed in that clip, add a visible label: `Wait time trimmed — real duration: [measured replay time]`.

**Accessibility built into the run:**
- Turn on live closed captions in the webinar platform, and keep the bottom ~15% of both the browser and terminal free of key JSON lines, headers, or replay status text so captions never obscure them.
- Rely on spoken words (*"failed"*, *"connected"*, *"delivered"*) rather than color cues alone for every state transition.
- Plan a post-webinar descriptive transcript combining the spoken lines above with brief bracketed visual descriptions of the payload, headers, and tunnel output for replay viewers who cannot watch video.

**5-minute go-live check:**
1. Confirm Ethernet/hotspot active and flaky office Wi-Fi disconnected.
2. Confirm deterministic `[finalized payload JSON]` failed event is visible in Tab 1 and pre-loaded in Tab 2.
3. Run one test replay using `[reset command / script]` afterwards if you want a clean slate—or leave a fresh backup event untouched for air.
4. Confirm `backup-replay.mp4` opens immediately on pause with captions visible, and print/pin Recovery Lines A–F off-screen.
5. Start a quiet 6:00 countdown timer off-camera; aim to reach CP3A by **3:10** so you never rush the replay payoff.

---

**Placeholders to finalize before rehearsal:** `[exact CLI tunnel command]`, `[finalized payload JSON]`, `[staging endpoint]`, `[local port]`, `[key header to inspect]`, `[status label]`, `[replay control]`, `[replay status indicator]`, `[reset command / script]`, `[measured replay time]`, `[rehearsal capture timestamp]`, and `[next-step link or CTA]`.

**Kept out of the 6-minute slot (good follow-up clip or written guide):** CLI flag reference and installation steps (better as a copyable quickstart), batch replay, retry/backoff configuration, and signature-verification code walkthroughs—keeping these out preserves room to pause cleanly on the live terminal and headers.
