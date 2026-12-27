Below is a handoff-ready 60-second welcome script built strictly from the confirmed facts about Dockyard (active services, recent pull-request previews, and rolling back a bad release). It intentionally avoids unverified menu labels, rollback speed claims, and customer/usage numbers.

---

### Production Spec
- **Working Title:** Welcome to Dockyard
- **Runtime:** `0:60` exact
- **Audience:** Engineers opening Dockyard (internal deploy dashboard) for the first time
- **Tone:** Calm, clear, practical—colleague-to-colleague, not salesy
- **VO Length & Pace:** 107 fixed words + ~3 words for the rollback label placeholder (**~110 words total**; ~130 wpm during spoken segments, leaving room for intro, UI holds, and end card)
- **Visual Format:** `[PLACEHOLDER: aspect ratio / resolution, e.g., 16:9 1080p]` screen capture + clean motion graphics + burned-in or sidecar captions (`.srt`)

---

### Timecoded A/V Script

| Timecode | Voiceover (VO) | Visuals & Motion | On-Screen Text (OST) | Editor / Audio Notes |
| --- | --- | --- | --- | --- |
| **0:00 – 0:08**<br>*(8s, 15 words)* | Welcome to Dockyard—our internal deploy dashboard. *(beat)* Here’s a quick look at where to start. | Clean open on `[PLACEHOLDER: Dockyard logo / wordmark]`. At `0:04`, smooth transition onto the main Dockyard screen (sanitized demo/staging data). Gentle 2–3% slow push-in. | **Welcome to Dockyard**<br>Internal deploy dashboard | Start subtle, steady instrumental bed; duck under VO (`-18` to `-22 dB` relative to narration). Hold ~1.5s before first UI highlight. |
| **0:08 – 0:19**<br>*(11s, 22 words)* | First, check active services. Dockyard shows which services are currently active, so you can get your bearings the moment you open it. | Guide focus to the active-services area `[PLACEHOLDER: exact active-services menu/section label]`. Soft spotlight mask or thin highlight frame around the area; subtle scroll if helpful. | **1. Active services**<br>`[PLACEHOLDER: exact UI label, if different]` | Do not add unverified stats, health badges, or fake metrics in motion overlays. Hold ~1.5s after VO line ends. |
| **0:19 – 0:31**<br>*(12s, 22 words)* | Next, check recent pull-request previews. Dockyard shows recent previews right here, so you know where to look when following ongoing work. | Transition or pan to the pull-request previews view `[PLACEHOLDER: exact PR-previews menu/section label]`. Highlight the preview area cleanly; let cursor pause briefly rather than clicking rapidly. | **2. Pull-request previews**<br>`[PLACEHOLDER: exact UI label, if different]` | Match the actual click/scroll path from the final recording. Keep ~2s visual settle for the cut/transition. |
| **0:31 – 0:46**<br>*(15s, ~26 words)* | And when a release goes wrong, Dockyard lets you roll it back. Use `[PLACEHOLDER: exact rollback label]`—so you know where to go before you need it. | Cut to the release rollback entry point `[PLACEHOLDER: exact rollback path, button, or menu label]`. Slow zoom/spotlight on the actual control. **Stop before fabricating completion timing or a fake confirmation screen.** | **3. Roll back a bad release**<br>`[PLACEHOLDER: exact rollback label]` | **Wait for final UI label before locking VO.** Do not insert countdown timers, speed callouts, or phrases like “instant” or “one click.” ~3s visual breathing room here. |
| **0:46 – 0:54**<br>*(8s, 16 words)* | Three things to remember: active services, recent pull-request previews, and rolling back a bad release. | Clean 3-part recap card or side-by-side miniature callouts syncing one by one to each spoken phrase (no extra icons implying unconfirmed features). | **1.** Active services<br>**2.** Recent PR previews<br>**3.** Roll back a bad release | Rhythmic subtle pop/fade synced to each of the three items. Keep card uncluttered and high-contrast. |
| **0:54 – 1:00**<br>*(6s, 9 words)* | Take a moment to look around—and welcome aboard. | Fade cleanly to end card: Dockyard logo/wordmark + `[PLACEHOLDER: optional verified internal link / docs / help channel — leave blank if none]`. | **Welcome aboard.**<br>`[PLACEHOLDER: optional verified help link]` | Let music swell gently under final 2s and resolve cleanly to `1:00`. |

---

### Clean VO Copy (Teleprompter / Recording Ready)

> Welcome to Dockyard—our internal deploy dashboard. *(short pause)* Here’s a quick look at where to start.
>
> First, check active services. Dockyard shows which services are currently active, so you can get your bearings the moment you open it.
>
> Next, check recent pull-request previews. Dockyard shows recent previews right here, so you know where to look when following ongoing work.
>
> And when a release goes wrong, Dockyard lets you roll it back. Use **`[PLACEHOLDER: exact rollback label]`**—so you know where to go before you need it.
>
> Three things to remember: active services, recent pull-request previews, and rolling back a bad release.
>
> Take a moment to look around—and welcome aboard.

---

### Pre-Edit Inputs Needed (Do Not Guess)

| Item | Status | Needed For |
| --- | --- | --- |
| **Exact menu / section label for active services** | Required before final cut | Beat 2 OST + matching screen capture (swap into VO if it differs from “active services”) |
| **Exact menu / section label for pull-request previews** | Required before final cut | Beat 3 OST + matching screen capture (swap into VO if it differs from “pull-request previews”) |
| **Exact rollback menu path / action label & real UI flow** | Required before VO lock & final cut | Beat 4 VO line, OST, and screen recording |
| **Sanitized screen recording & brand assets** (logo, colors, font, target resolution) | Required before edit | Entire video—redact any real customer names, tokens, secrets, or sensitive internal hostnames/URLs |
| **End-card help link or internal docs destination** | Optional | Beat 6 end card (leave out if not confirmed) |
| **Rollback latency** | Optional — omit if unverified | Only if you want to state timing (see optional line below) |
| **Customer / internal team numbers** | Optional — omit if unverified | Only if you want a scale line (see optional line below) |

---

### Optional Verified-Only Lines (Do Not Record Until Confirmed)

The `0:60` script works as written without latency or usage numbers. If engineering later supplies **verified** figures and you want to include them, swap in one of these (trimming a few words of padding to keep timing under `1:00`):

- **If rollback latency is confirmed (Beat 4 replacement):**
  > And when a release goes wrong, Dockyard lets you roll it back using `[PLACEHOLDER: exact rollback label]`—a rollback typically takes `[PLACEHOLDER: verified rollback time range and conditions]`.
- **If customer / team adoption is confirmed (Beat 1 addition — trim Beat 5 or Beat 2 hold to compensate):**
  > Welcome to Dockyard—our internal deploy dashboard, used by `[PLACEHOLDER: verified team/user count and scope]`.

---

### Editor Guardrails
- **No invented claims or UI:** Do not add speed terms (*instant*, *seconds*, *one-click*, *zero-downtime*, *real-time*), adoption counts, health/alert badges, logs, or unconfirmed menu text to graphics, captions, or B-roll.
- **No placeholder text in final export:** Confirm every `[PLACEHOLDER: ...]` tag is either replaced with verified copy or removed cleanly before export.
- **Accessibility:** Deliver captions (`.srt` or burned-in) matching the final locked VO word-for-word, plus clear contrast on highlight boxes and lower-thirds.
- **Security review:** Have an engineer scan the final screen capture before publishing to confirm no real credentials, internal URLs, or restricted customer/service names appear on screen.
