Because the CLI command and payload JSON aren't finalized yet, the flow below uses bracketed placeholders so nothing fake sneaks into your rehearsal or live screen. The spoken script totals **~625 words** (~4:35 spoken at a calm 135 wpm, leaving ~1:25 for clicks, waiting on output, and letting viewers read the screen).

---

## 1. Fill-In Slots (Lock Before Final Rehearsal)

| Placeholder | What to plug in | Good-demo criteria |
| :--- | :--- | :--- |
| `[STAGING_URL]` | DispatchGrid staging dashboard URL | Logged in before air; browser zoom at 125–150%. |
| `[TUNNEL_COMMAND]` | Your finalized CLI command to open the local tunnel | Put it in a short shell alias or have it already running—don't type flags live. |
| `[LOCAL_TUNNEL_TARGET]` | The tunnel URL/destination DispatchGrid replays to | Confirm whether a Wi-Fi blip rotates this URL (see resilience plan below). |
| `[SAMPLE_PAYLOAD_JSON]` | Test event JSON (file or sender script) | **8–15 lines max** so it fits unclipped on screen; fake/non-sensitive data. |
| `[EVENT_ID_FIELD]` | One recognizable ID inside the JSON | Pick something short and visually distinct so viewers can match it from UI → terminal. |
| `[HEADER_TO_CALL_OUT]` | 1–2 real headers worth highlighting | E.g., delivery/idempotency ID, content type, or signature—no live secrets/tokens. |
| `[FAILURE_TRIGGER]` | How you force the initial failed delivery | Simplest & cleanest: local listener returning a non-2xx or temporarily stopped. |
| `[FIX_ACTION]` | How you make the replay succeed | Opposite of `[FAILURE_TRIGGER]` (e.g., flip handler back to 200 or start it). |
| `[BACKUP_EVENT_ID]` | ID of a **pre-seeded** failed delivery in staging | Created 30 min before air in case live ingestion stalls. |
| `[CTA / NEXT_STEP]` | Docs link, trial link, or Q&A handoff | One link or action only. |

> **Tip for the spoken lines:** Once you lock `[TUNNEL_COMMAND]`, describe what it does in plain English on air ("my local tunnel pointing at my machine") rather than reading CLI flags aloud.

---

## 2. Six-Minute Spoken Demo Flow

**Window setup before `0:00`:** Browser (DispatchGrid staging) on the left ~60% of the screen, terminal (large 18–20pt font, already running `[TUNNEL_COMMAND]`) on the right ~40%. Close Slack, notifications, and any unrelated tabs.

### 0:00–0:40 (40s) · Hook & Framing (~77 words)
- **On screen:** Clean split view—DispatchGrid staging list + live tunnel terminal. Keep cursor still.
- **Say:**
  > "Webhooks rarely fail neatly when someone is watching. A deploy hiccups, a downstream service times out, or a bad response gets swallowed in a log line. Over the next six minutes, I'll walk through one end-to-end recovery flow in DispatchGrid: catching a failed payload, inspecting the headers to figure out what happened, and replaying that exact event straight to a local tunnel so we can verify the fix without asking the sender to resend anything."

### 0:40–1:50 (70s) · Beat 1: Catching the Failed Payload (~122 words)
- **On screen:** Trigger `[FAILURE_TRIGGER]` and send `[SAMPLE_PAYLOAD_JSON]`. *(If you want zero live-ingress risk, skip sending live and start straight on `[BACKUP_EVENT_ID]` with: "Here's a delivery that just failed in staging...")*
- **Wait:** Up to **5 seconds** for the failed event to appear. **10-second rule:** if it doesn't show up, click `[BACKUP_EVENT_ID]` immediately.
- **Say:**
  > "I've got DispatchGrid open on the left, pointed at our staging environment, and a local listener running behind a tunnel on the right. Right now, I'm going to simulate `[FAILURE_TRIGGER]` so the next delivery fails. Let's send our test event through.
  >
  > *[Pause 3–5s for failure to land]*
  >
  > There it is. Instead of disappearing into a retry loop or getting lost, DispatchGrid caught the failed payload and flagged the delivery status right away. Notice this `[EVENT_ID_FIELD]` here—keep an eye on that value, because we're going to follow this exact event all the way to my terminal.
  >
  > Even before we touch a terminal log, we already know what failed, when it hit, and we have the original delivery preserved and ready to inspect."

### 1:50–3:15 (85s) · Beat 2: Inspecting Headers & Payload (~141 words)
- **On screen:** Open the failed delivery. Put the **headers** view on screen first, highlight `[HEADER_TO_CALL_OUT]`, then scroll briefly to the JSON body (`[SAMPLE_PAYLOAD_JSON]`).
- **Wait:** Pause **2–3s** once the JSON is centered so viewers can actually scan it.
- **Say:**
  > "Let's click into the failed delivery.
  >
  > Before I even scroll down to the JSON body, I usually check the headers first. In real debugging, headers answer half the story right away—`[HEADER_TO_CALL_OUT]`, content type, and any signature or correlation IDs the sender attached. You can tell in seconds whether the request came from the right source, whether it arrived in the format you expected, and whether it carries a unique delivery identifier you can trace elsewhere.
  >
  > Now let's glance at the payload itself.
  >
  > *[Pause 2–3s to let viewers scan JSON]*
  >
  > It's clean, readable, and intact. That distinction matters: this isn't a corrupted payload we should drop—it's a valid event our target just failed to accept. DispatchGrid kept the exact headers and the exact body together, so we aren't guessing or reconstructing a curl command by hand."

### 3:15–4:45 (90s) · Beat 3: Replaying to a Local Tunnel (~146 words)
- **On screen:** Move focus to the terminal showing the running tunnel (`[TUNNEL_COMMAND]` already active—don't re-launch live). Perform `[FIX_ACTION]`. Switch back to DispatchGrid and trigger replay to `[LOCAL_TUNNEL_TARGET]`. Watch terminal output arrive, then refresh/check status in DispatchGrid.
- **Wait:** Up to **10 seconds** for the local terminal hit. If it hangs past 10s, pivot straight to your backup recording/screenshot (Section 3).
- **Say:**
  > "Now let's fix the cause and replay it locally.
  >
  > Over in my terminal, I already have my local tunnel open, forwarding traffic directly to my local app. Before we replay, I'll `[FIX_ACTION]` so the endpoint is ready to accept the request.
  >
  > Back in DispatchGrid, I'll replay this failed event straight to `[LOCAL_TUNNEL_TARGET]`. Watch the right-hand terminal when I trigger it.
  >
  > *[Pause 4–6s for replay + terminal log]*
  >
  > And there it hits locally. Same headers, same payload body, and right there in the log is the exact same `[EVENT_ID_FIELD]` we saw fail a minute ago. Refreshing the delivery view in DispatchGrid, we can confirm the replay went through and see the updated status. No guessing, no waiting for staging traffic to fire again, and no hunting down someone on another team to re-trigger the webhook."

### 4:45–5:35 (50s) · Payoff & Why It Matters (~93 words)
- **On screen:** Hold the split view showing succeeded status on the left and matching `[EVENT_ID_FIELD]` in the terminal on the right. Don't click around.
- **Say:**
  > "Take a quick step back at what just happened in under five minutes. One failed delivery hit the router, and DispatchGrid kept everything together in one place—the failure state, the original headers, and the exact JSON body. We confirmed the event was valid, routed a replay straight into a local tunnel on this machine, and verified the fix against the real event instead of a hand-typed mock.
  >
  > When something breaks in production or staging, that's the difference between chasing logs for an hour and closing the loop in minutes."

### 5:35–6:00 (25s) · Close & Q&A Handoff (~48 words)
- **On screen:** Stay on the clean finished state or advance to your single closing/Q&A slide.
- **Say:**
  > "I'll stop right there so we have time for questions. If you want to try this exact flow after the session, `[CTA / NEXT_STEP]` has the details. Happy to jump into how header inspection, local tunnels, or replay behavior fit your setup—what questions do you have?"

---

## 3. Live-Demo Resilience Plan

### A. Pre-Demo Hardening (Built for Flaky Staging Wi-Fi)

**Day before (after locking `[TUNNEL_COMMAND]` and `[SAMPLE_PAYLOAD_JSON]`):**
- **Record one clean 90–120s backup clip** (no audio, crisp screen resolution, MP4/MOV stored **locally**, not Google Drive or YouTube) covering: failed delivery → headers → replay → terminal hit.
- **Export 4 local static screenshots** into one PDF or slide deck sitting right behind your browser window:
  1. Failed delivery row showing `[EVENT_ID_FIELD]`
  2. Expanded headers view (`[HEADER_TO_CALL_OUT]`)
  3. Payload JSON view (`[SAMPLE_PAYLOAD_JSON]`)
  4. Replay succeeded + local terminal showing matching `[EVENT_ID_FIELD]`
- **Secret hygiene:** Use demo/staging-only keys and fake payloads so nothing real shows in the headers on the webinar recording. Note down any staging token visible on screen to rotate afterward if needed.

**T-30 minutes (network & tunnel traps):**
- **Get off office Wi-Fi entirely** if possible: plug into **wired Ethernet**. If Ethernet isn't available, test a **dedicated phone hotspot** beforehand and commit to it for the whole webinar—**do not** plan to switch networks mid-broadcast (switching drops your webinar stream and audio).
- **Watch the tunnel-reconnect trap:** When flaky Wi-Fi drops and reconnects, a local tunnel often silently disconnects or **assigns a new public URL**, which leaves DispatchGrid replaying to a dead endpoint. Test once before air what happens to `[LOCAL_TUNNEL_TARGET]` on reconnect, and pin/reuse a stable endpoint if your CLI supports it.
- **Pre-seed staging state:**
  - Leave `[BACKUP_EVENT_ID]` already failed in DispatchGrid so you can inspect headers even if live ingestion stalls.
  - Ideally leave **one already-replayed success** in the list too, so you can show the end state instantly if replay times out.
- **Lock your machine:** Turn on Do Not Disturb, close VPN/Docker/browser tabs you don't need, disable automatic sleep, plug into power, and make sure your laptop won't roam back onto the flaky office Wi-Fi if you're using Ethernet/hotspot.

**T-5 minutes (one-keypress backups):**
- Window stack: **Browser + Terminal** on top; **local backup video player** (cued to `0:00`, muted, controls hidden until needed) right behind; **4-slide offline PDF** behind that. You should be able to switch with a single `Cmd+Tab` / workspace swipe—never hunt through Finder on screen share.
- Confirm your webinar co-host/producer has your phone number and a quick holding line if *your* broadcast audio drops.

---

### B. Tiered No-Freeze Recovery Ladder

**Core rules:**
1. **The 10-Second Rule:** If any spinner, request, or terminal log takes longer than **10 seconds**, speak your bridge line and pivot. Never debug live.
2. **The 1-Retry Cap:** Retry a failed click or command **once max**. If it fails a second time, jump to the next tier.
3. **Never narrate panic:** No "uh oh," "sorry, our Wi-Fi is terrible," or sighing. Acknowledge briefly in one calm sentence and keep moving forward.

| Failure Scenario | Trigger | Immediate Action | Word-for-Word Recovery Line |
| :--- | :--- | :--- | :--- |
| **Live test payload doesn't show up** | 10s wait | Click straight into pre-seeded `[BACKUP_EVENT_ID]`. | *"That staging event is taking a few extra seconds to land, so let me jump straight into an identical failed delivery I queued up right before we started so we don't wait on it."* |
| **Header/detail view lags** | 10s wait (1 refresh max) | Switch to Screenshot 2 & 3 (local PDF). | *"Staging is moving a touch slow today—let me pull up a clean capture of this exact view so you can actually read the headers and payload clearly."* |
| **Replay fails or local tunnel died from a Wi-Fi blip** | Non-2xx, connection error, or 10s with no terminal hit | Do **not** restart the tunnel or edit URLs live. Switch to **local backup video** (muted) and talk over the replay beat. | *"Looks like our staging tunnel just hiccuped—classic live demo. Rather than make you watch me restart a tunnel, here's a quick clean capture of this exact replay hitting my local terminal."* |
| **Total staging outage (DispatchGrid unreachable)** | Blank page / 502 / timeout | Switch to the **4-slide offline PDF** and keep the exact same 6:00 pacing. | *"Staging just went out for a moment on our office network, so I'm going to walk the rest of this flow from static captures taken on this exact build—you'll see every header and terminal line the same way."* |
| **Typo or accidental error in terminal** | Red error text | Clear/ignore—don't edit flags live. Use the already-running tab or pivot to backup clip. | *"I mistyped that—let me skip straight to the clean run so we keep our six-minute pace."* |
| **Accidental secret/token flashes briefly** | Visible real credential | Move off screen immediately, note the timestamp to redact the recording, rotate the key right after the webinar. | *(Don't draw attention to it on air—just continue moving to the next view smoothly.)* |
| **Webinar stream / audio freezes** | Host flags you or meeting app reconnects | Stay muted during reconnect; if audio stays bad, switch to phone dial-in while producer displays the Q&A/holding slide. | *"Sorry folks, my connection briefly dipped—I'm back on. Let's pick up right at the replay step using this clean capture."* |

---

### C. Chaos Rehearsal Drill (Before Next Week)

Do **three** timed passes once `[TUNNEL_COMMAND]` and `[SAMPLE_PAYLOAD_JSON]` are locked:
1. **Clean run (stopwatch on):** Hit every beat within ±15 seconds of the timestamps above. Trim any phrasing you stumble on out loud.
2. **Pull-the-plug run:** Midway through Beat 3 (right before clicking Replay), turn off Wi-Fi or kill the tunnel process on purpose. Practice saying the bridge line and switching to the local backup video in **under 5 seconds** without touching Finder or squinting.
3. **Cold offline run:** Turn Wi-Fi off completely before `0:00` and walk through the full 6-minute talk track using only your 4-slide PDF so you prove to yourself you can deliver a strong demo even if staging is 100% dead.

---

## 4. One-Page On-Air Desk Card (Copy or Print Beside Your Monitor)

```text
DISPATCHGRID 6-MIN LIVE DEMO — DESK CARD
--------------------------------------------------
NETWORK:  [ ] Ethernet / Hotspot ON  [ ] Office Wi-Fi OFF
WINDOWS:  1) Browser+Terminal  2) Backup MP4 (cued, muted)  3) 4-Slide PDF
PRE-SEED: Failed ID: [BACKUP_EVENT_ID]  |  Tunnel: [LOCAL_TUNNEL_TARGET]
RULES:    10s max wait · 1 retry max · NEVER restart tunnel live

TIMING & BEATS
  0:00–0:40  Hook + 3-step promise (catch, headers, replay)
  0:40–1:50  Beat 1: Failed payload + call out [EVENT_ID_FIELD]
  1:50–3:15  Beat 2: Headers first ([HEADER_TO_CALL_OUT]) -> JSON body
  3:15–4:45  Beat 3: [FIX_ACTION] -> Replay -> Terminal match + status
  4:45–5:35  Payoff: Valid event reproduced locally, zero resends
  5:35–6:00  Close + [CTA / NEXT_STEP] + Q&A

ESCAPE LINES
  Slow ingress -> "I queued an identical failed delivery right before air..."
  Tunnel drop  -> "Tunnel hiccuped—here's a clean capture of that exact replay..."
  Staging down -> "Switching to static captures from this exact build..."

POST-CALL: Rotate any staging key/token shown on screen.
```

Once you finalize the exact `[TUNNEL_COMMAND]` and `[SAMPLE_PAYLOAD_JSON]`, paste them in and I can drop them into the script, verify the exact words-per-minute timing, and trim any line that's clunky to read aloud.
