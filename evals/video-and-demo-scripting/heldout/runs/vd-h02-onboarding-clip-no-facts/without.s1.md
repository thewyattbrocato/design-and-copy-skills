Here is an editor-ready 60-second script written so it works **as-is with zero missing facts in the voiceover**. Unknown UI labels and optional details are isolated as `[TBD: ...]` placeholders in the visuals, on-screen text, and handoff list—nothing about menu labels, rollback speed, or usage numbers is invented.

---

### Dockyard — 60-Second Welcome Video

- **Audience:** Engineers opening Dockyard for the first time
- **Runtime:** `1:00` (115 spoken words; leaves room for short UI holds and an end-card fade)
- **Format:** `[TBD: 16:9 widescreen or square/modal embed]` · Add captions (`.srt` or burned-in) for muted playback
- **Tone:** Calm, direct, peer-to-peer—skip the hype
- **Audio:** Light, understated instrumental bed under VO (`-18` to `-22 dB`), rising gently on the end card. Optional subtle UI click SFX on cursor selections.

| Timecode | Visual / Screen Direction | On-Screen Text | Voiceover (VO) |
| --- | --- | --- | --- |
| **0:00–0:08** *(18 words)* | Fade in on the `[TBD: Dockyard home/landing view]` or simple logo card transitioning into the dashboard. Keep cursor still. | **Welcome to Dockyard** / *Internal deploy dashboard* | Welcome to Dockyard, our internal deploy dashboard. Here's a quick look at the three things to know first. |
| **0:08–0:20** *(25 words)* | Move cursor to `[TBD: exact menu label — active services]` and click. Gently zoom/highlight the active services area; hold ~1.5s so viewers can scan it. | `[TBD: exact menu label]` / **See what's currently running** | First, active services. This is where you'll see what's currently running—handy for checking in on a service or getting your bearings before a change. |
| **0:20–0:34** *(22 words)* | Navigate to `[TBD: exact menu label — recent pull-request previews]`. Highlight the recent previews view; pan briefly over entries without lingering on private/sensitive names. Hold ~2s. | `[TBD: exact menu label]` / **Find recent PR previews** | Next, recent pull-request previews. When you want to check work tied to a pull request, start here to find recent previews. |
| **0:34–0:49** *(26 words)* | Show the rollback path starting from `[TBD: exact navigation label]` through `[TBD: exact rollback button/control label]`. **Do not animate fake progress timers or speed numbers.** Hold ~2s on `[TBD: confirmation/result state, if shown]`. | `[TBD: exact rollback label]` / **Roll back a bad release** | And if a release goes bad, Dockyard lets you roll it back right from the dashboard—so you have a clear path to recover without scrambling. |
| **0:49–1:00** *(24 words)* | Pull back to full dashboard view, then crossfade cleanly into the Dockyard end card. Let music lift slightly for the final ~1.5s and fade out. | **Dockyard** · Active services · Recent PR previews · Rollbacks *(optional line: `[TBD: docs link or team channel]`)* | Active services, recent pull-request previews, and rollbacks when you need them. That's the core of Dockyard—take a look around whenever you're ready. |

---

### Editor Handoff Checklist (Fill Before Final Export)

1. **Exact UI labels to swap into Visuals & On-Screen Text:**
   - Active services: `[TBD: nav / view label]`
   - Recent pull-request previews: `[TBD: nav / view label]`
   - Rollback flow: `[TBD: nav label, action button label, and any confirmation text]`
2. **Screen recording / demo data:** Capture against approved staging or sanitized data. Blur or replace any sensitive internal service names, PR links, or credentials—and leave out placeholder metrics or fabricated counts.
3. **Brand & delivery specs:** Confirm `[TBD: Dockyard logo/colors/font]`, export resolution/aspect ratio, and caption style.
4. **Optional end-card details:** Add `[TBD: internal docs URL or support channel]` only if you have a live destination ready.

### Optional Verified Add-Ins (Skip Unless Confirmed)

The script is complete without these. Only add them once you have verified specifics (and re-time `0:34–0:49` or `0:49–1:00` if they add words):

- **Rollback latency / behavior:** Do not use phrases like *"instant," "one-click,"* or *"in seconds"* unless confirmed. Once verified, you can swap the `0:34–0:49` middle clause to cite the real behavior or measured timing (e.g., *"[TBD: verified rollback timing/scope]"*).
- **Customer or usage numbers:** Not needed for an internal first-run tour. If you later want a single proof point on the intro or end card, insert only a current, sourced figure with its date/scope—otherwise omit it.
