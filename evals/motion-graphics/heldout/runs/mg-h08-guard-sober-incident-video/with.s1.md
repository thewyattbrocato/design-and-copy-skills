**No — reject the high-energy proposal.** A post-storm outage summary covering timeline, restoration numbers, and billing-credit steps is solemn, regulatory/public-service, and dense informational material. Whip pans, kinetic overshoot, constant push-ins, and fast rhythmic cuts actively hurt comprehension, break trust with frustrated customers, and risk reading as celebratory over an outage.

What keeps viewers watching here isn't visual adrenaline—it's **fast scannability, calm authority, and effortless reading** (especially on muted phones with spotty post-storm service).

*Assumptions (baseline defaults):* 30 fps frame grid, muted-first web/social delivery, calm public-utility tone, 2:00 (3,600 frames) total runtime.

### What to cut vs. what to use instead

| Contractor proposal | Why it fails here | Do this instead |
|---|---|---|
| **Whip pans** | Disorients viewers trying to track dates/numbers; adds motion blur over text and feels like a promo hype reel. | **Intentional straight cuts** on exact integer frames for chapter shifts (Timeline → Numbers → Billing steps), zero fade-to-white/black gaps. Inside the timeline, glide along one locked horizontal rail with consistent eye-trace. |
| **Kinetic overshoot titles** | Bouncy/rubbery motion undercuts seriousness and delays the moment a title becomes readable. | **Zero overshoot, crisp ease-out** (`12–18 f` / `400–600 ms` at 30 fps) to a dead stop. Use `1–4 f` snaps only for small status checkmarks/indicators so motion still feels intentional, not flat linear. |
| **Camera push-ins on every statistic** | Competes with reading, creates fatigue across a 2-minute video, and crops margins on mobile. | **Static, high-contrast number frames** with zero background wobble or idle pulsing. Reserve gentle contextual zoom *only* for a billing-portal screen walkthrough so small form fields stay legible on phones. |
| **Fast rhythmic cuts** | Cuts away before viewers finish reading dates, totals, or credit eligibility steps—forcing replays or generating support calls. | **Generous still holds** built as `entrance + clean still hold + exit`. Read every on-screen phrase aloud once at a natural pace inside the hold alone (never count wipes/fades toward reading time). Use `0.4–1.0 s` of stillness before major milestones. |

### Recommended technical spec

- **Frame rate & cadence:** **30 fps on ones** (clean balance of smooth vector motion and compact file size for degraded post-storm bandwidth). Step up to **60 fps on ones** only if the billing-credit section leans heavily on scrolling or live cursor UI movement.
- **Motion blur:** **Off or minimal (`0°–90°` shutter)** across titles, timelines, numbers, and billing-portal UI so small text and digits stay razor-sharp. Avoid heavy `180°+` smear on readable type.
- **Persistent stage ground:** One solid, full-bleed background layer running `f0–f3599` beneath all scenes so no cut can ever drop to a 1-frame white or black flash.
- **Integer frame grid:** Express every cut, hold, and keyframe as exact integer frames (`frame / 30`) summing cleanly to `3,600` frames.
- **Restrained secondary motion:** Offset supporting captions/badges by `2–5 f` behind the main card if helpful, then lock everything completely still during the reading hold.

### Starter 2:00 shot sheet (3,600 frames @ 30 fps)

| Beat & frames (time) | Focal action | Timing & spacing | Hold budget | Seam out | On-screen text / muted read |
|---|---|---|---|---|---|
| **1. Opener**<br>`f0–f239` (0:00–0:08, 240 f) | Informative title card already visible on frame 0; no fade from black. | Secondary subtitle settles `14 f`, ease-out, zero overshoot. | ~6.5 s full still hold | Intentional straight cut on locked background | Storm name/date, service area, "Outage Summary & Billing-Credit Steps" |
| **2. Outage timeline**<br>`f240–f1139` (0:08–0:38, 900 f) | Persistent horizontal rail advances through 3–4 timestamped milestones (one stop at a time). | `12–16 f` straight-rail glide between nodes, ease-out; `2–4 f` node indicator snap. | ~6–7 s clean still hold per milestone | Intentional straight cut | Exact timestamps + plain-language event (e.g., peak fault, staging, full restoration) |
| **3. Restoration numbers**<br>`f1140–f1979` (0:38–1:06, 840 f) | 2–3 sub-beats grouping 1–2 related metrics per screen (peak affected/restored, crew effort, remaining exceptions). | `12–15 f` ease-out card entry, dead stop; no push-ins or counter spin bloat that delays reading the real figure. | ~7–9 s clean still hold per sub-beat | Intentional straight cut | Verified figures, time window, and reporting line for isolated outages |
| **4. Billing-credit steps**<br>`f1980–f3179` (1:06–1:46, 1,200 f) | 3–4 numbered steps. If showing the web portal: enlarged cursor (`1.5x–2x`), curved eased arcs, gentle zoom with comfortable margin. | Portal steps: `0.8–1.5 s` orientation dwell, `4–10 f` hover dwell, `3–5 f` click press, `2–4 f/char` compressed typing. One focal action per step. | ~8–10 s total per step with generous result hold (`1.5–3.0 s` after each confirmation) | Intentional straight cut | Step number, exact action, eligibility rule, and submission deadline |
| **5. End checklist**<br>`f3180–f3599` (1:46–2:00, 420 f) | Full summary of where to go, deadline, phone line, and outage-map link. | `12 f` settle, then locked completely still. | ~13+ s fully opaque end hold (well above `1.5–3.0 s` floor) | Final resting frame | Credit URL, deadline, phone number, and customer-support link |

### Safety, muted-first & fallback requirements

- **Flash safety:** Keep luminance/color transitions strictly below **3 flashes per second** (with extra caution on saturated red outage warnings). Avoid simulated power-flicker or lightning strobe effects entirely. *(Follows WCAG 2.3.1 / ITU-R BT.1702 intent; confirm current thresholds for broadcast distribution.)*
- **Silent-first clarity:** Every date, restoration figure, eligibility rule, deadline, phone number, and URL must appear in high-contrast on-screen text (use solid scrims/plates over any storm photos). Ship **synchronized captions plus a plain-text transcript**.
- **Pause controls:** Any web embed that auto-plays past ~5 seconds must expose visible pause/stop controls so customers can copy details calmly *(WCAG 2.2.2 intent)*.
- **Frame 0 / poster & reduced-motion fallback:** Make frame 0 a legible, informative poster frame (never blank or mid-fade), and publish a matching **static summary graphic/card** for `prefers-reduced-motion: reduce` and low-bandwidth visitors.

### Before approving animation (contractor handoff gate)

1. **Lock the shot sheet first:** Have the contractor return a frame-aligned table with exact integer cut frames, hold durations, on-screen copy, and a transition ledger before animating.
2. **Inspect the exported MP4 — not the preview:** Request frame-exact stills (or a labeled contact sheet) pulled from the **final rendered file** covering:
   - **Frame 0 / poster:** Styled, fonts loaded/bundled, informative immediately.
   - **Every cut boundary (`cut - 1`, `cut`, `cut + 1`):** Zero 1-frame white/black gaps or unintended opacity dips.
   - **Mid-motion & mid-hold frames:** Razor-sharp text (no blur smear), safe margins clear of mobile/social overlays, strong contrast, no idle clutter.
   - **Final hold + muted 1x watch-through:** Fully opaque end frame and every line comfortably readable aloud.

If you'd like to lock this into a contractor-ready production sheet, three quick details would shape it: target aspect ratio / channels (e.g., 16:9 YouTube/web vs. 9:16 social), whether the billing-credit section uses a recorded web-portal walkthrough or text-only cards, and whether voiceover is expected alongside muted playback.
