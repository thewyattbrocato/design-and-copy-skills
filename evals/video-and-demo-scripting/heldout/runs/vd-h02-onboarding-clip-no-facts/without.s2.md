## Production Specs

- **Runtime:** `0:60` exact
- **Audience:** Engineers opening Dockyard for the first time
- **Tone & Pace:** Calm, practical, peer-to-peer—no hype. ~130–140 wpm conversational read (**~108–111 spoken words** including the 3 UI labels, leaving room for pauses and screen reading).
- **Audio & Accessibility:** Clear VO with optional subtle, low-level music bed (duck under VO). Export with **captions/SRT** (on-screen text doubles as muted-viewing support).
- **Aspect Ratio / Format:** `[16:9 / embed spec TBD]`
- **Placeholder Convention:** Every item in `[BRACKETS]` must be confirmed, filled, or cut before recording. Search `[` before final export so nothing ships unresolved.

---

## 60-Second A/V Script

| Time | Voiceover (VO) | Visual & Editor Notes | On-Screen Text / Graphics |
| :--- | :--- | :--- | :--- |
| **0:00–0:08** *(8s)* | Welcome to Dockyard, our internal deploy dashboard. Here's a quick look at what you'll see first. | Open on a clean title card, then crossfade (`0.3–0.5s`) into a wide shot of the Dockyard landing screen using sanitized/non-production capture data. Keep the cursor still. | **Dockyard**<br>Internal deploy dashboard |
| **0:08–0:21** *(13s)* | First, active services. In `[MENU LABEL: ACTIVE SERVICES]`, you can see which services are currently running. Start here whenever you open Dockyard and want a snapshot of what's live. | Gently zoom/spotlight the `[MENU LABEL: ACTIVE SERVICES]` control and its corresponding view/list. Move cursor steadily; hold 1.5–2s on the settled view so viewers can scan it. Do **not** add unverified status badges or callouts beyond what appears in the real UI. | **1. Active services**<br>`[EXACT MENU LABEL]` |
| **0:21–0:34** *(13s)* | Next, recent pull-request previews. In `[MENU LABEL: PR PREVIEWS]`, you'll find them right inside Dockyard. Pause here whenever you want to check recent previews. | Navigate to (or pan smoothly to) `[MENU LABEL: PR PREVIEWS]`. Hold 2–3s on the preview list as captured. Highlight only real columns/links visible in the recording. | **2. Pull-request previews**<br>`[EXACT MENU LABEL]` |
| **0:34–0:49** *(15s)* | Finally, rollbacks. If a bad release goes out, Dockyard lets you roll it back right from the dashboard. Use `[ACTION LABEL: ROLLBACK]` to revert it. `[OPTIONAL: ~6-word verified timing line—cut if unconfirmed.]` | Spotlight `[ACTION LABEL: ROLLBACK]` and capture the real rollback sequence end-to-end (include any confirmation step if one exists; omit if not). Keep speed normal—avoid jump-cuts that imply instant completion unless verified. Hold ~2s after the UI settles. | **3. Roll back a bad release**<br>`[EXACT ACTION LABEL]`<br>`[OPTIONAL: verified timing]` |
| **0:49–1:00** *(11s)* | That's Dockyard: active services, recent pull-request previews, and rollbacks when you need them. `[Default: Go ahead and explore. / Swap with: Questions? Check <doc or channel>.]` | Pull back to the full dashboard view, then dissolve to a clean end card (`~2–3s` hold). Keep fade-out crisp at `1:00`. | **Active services · PR previews · Rollbacks**<br>`[OPTIONAL: doc or support channel]` |

---

## Editor & Producer Handoff Checklist

Fill or confirm these before final VO recording and export:

- **Exact UI labels (required):** Replace the three bracketed labels (`[MENU LABEL: ACTIVE SERVICES]`, `[MENU LABEL: PR PREVIEWS]`, `[ACTION LABEL: ROLLBACK]`) in both the VO and on-screen graphics with verbatim strings from Dockyard.
- **Rollback latency (optional—left out by default):** Do **not** say "instant," "one click," "in seconds," or "zero downtime" unless verified by engineering. If confirmed and consistent, add one short line (`~6 words max`) at `0:44–0:48` (pushes total VO to **~115–118 words**, still comfortable for 60s). If it varies by service or isn't confirmed yet, delete the optional slot and hold on the UI clip.
- **Customer / usage numbers (intentionally omitted):** No counts, percentages, or uptime claims are included. Leave them out unless you later confirm verified figures *and* want them in an internal onboarding video.
- **Optional end-card destination:** Either keep *"Go ahead and explore."* or swap in a verified internal doc/support channel (keeps the `0:49–1:00` beat under 11s).
- **Screen-capture hygiene:** Record in a staging/demo view or blur real hostnames, tokens, secrets, and customer identifiers. Match every visual state strictly to the live UI (don't mock up unbuilt features, filters, alerts, or confirmation modals).
- **Pacing check:** Record VO before locking final cuts; if your exact menu labels run longer than 2–3 words each, shave a filler word or trim 1s from the intro/end-card holds rather than speeding up the read.
