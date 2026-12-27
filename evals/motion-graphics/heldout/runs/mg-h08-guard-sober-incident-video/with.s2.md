**Do not go with that style.** Reject the high-energy reel and ask for a calm, restrained editorial explainer instead.

A post-storm utility update is solemn, regulatory-facing, and information-dense. On this deliverable, "engagement" does not mean keeping someone hooked with kinetic energy—it means tired customers can verify what happened, trust the numbers, and complete the billing-credit steps on the first watch (often muted, on a phone).

*Assumptions:* 120-second runtime on a **30 fps** frame grid (3,600 integer frames), **muted-first** web/social delivery, and a calm, authoritative public-service tone.

---

### Why the contractor's proposal works against you

- **Whip pans and fast rhythmic cuts** force viewers to re-scan every scene, steal time from reading holds, and feel exhausting after a stressful outage. Rapid high-contrast transitions also risk accessibility issues.
- **Kinetic overshoot titles** (bouncy, elastic settle) read as playful or promotional—wrong register when customers lost power, refrigerated food, or business hours.
- **Camera push-ins on every statistic** create constant motion while viewers are trying to read, compare, and screenshot numbers. Stats feel more credible and legible when they sit still.
- **Uniform high-energy pacing** prioritizes rhythm over comprehension, turning dense timestamps and credit instructions into blur.

---

### What to do instead (creative & technical brief)

1. **Tone & persistent stage:** Lock a solid, high-contrast full-bleed background across the entire timeline so scenes never flash through to blank white or black. Use clean editorial plates, clear type hierarchy, and **zero idle floating, pulsing, or background wobble** behind readable text.
2. **Animate only when motion explains something:** Use movement to show sequence, cause, or progression (a timeline advancing, restoration zones completing, Step 1 → Step 2 → Step 3 highlighting). Hold still everywhere else.
3. **Frame rate, cadence, and motion blur:**
   - **30 fps on ones** across the whole timeline (clean vector/text motion, modest file size, reliable web/social playback). Bump to **60 fps** only if you ship a separate heavy screen-recorded portal walkthrough.
   - **Motion blur off or minimal (0°–90°)** on typography, stats, maps, and UI so labels stay crisp; use a 180° shutter only if you include an occasional slow geographic pan.
4. **Timing & spacing by role (no overshoot):** Vary duration and curve feel instead of pasting one preset onto every element—snap all keyframes and cuts to exact integer frames (`frame / 30`):
   - *Section headers / cards:* **12–18 frames (400–600 ms)**, clean ease-out into a firm stop (zero overshoot).
   - *Status dots / timeline nodes / active step indicators:* **2–4 frames (65–130 ms)**, crisp snap—no sluggish fades.
   - *Progress bars / timeline rail:* smooth ease-out along a straight rail.
5. **Transitions & eye-trace:** Replace whip pans with **deliberate straight cuts** between major chapters (Timeline → Numbers → Billing Credits → Support), with no fade-to-white/black gaps. Inside a chapter, use **shared anchors** (keep the timeline axis, map frame, or step header locked in place) so the viewer's eye does not jump across the screen.
6. **Protect reading holds:** Budget every readable beat as `entrance + clean still hold + exit`—never count entrance wipes or exit fades toward reading time. As a fast test, read every on-screen phrase aloud once at a natural pace during the still hold; if you run out of frames, extend the hold or cut words. Leave ~0.4–0.6 s of quiet stillness before a major reveal rather than constant motion.
7. **If billing-credit steps include a portal walkthrough:** Capture or render UI at 2× source resolution (e.g., 4K source for 1080p export), hold **0.8–1.5 s** on each new screen before moving, use a gently arced cursor enlarged **1.5×–2×** with a brief **4–10 frame** hover and **3–5 frame** press state, zoom smoothly into the active field with generous margin, compress any typing (**2–4 frames/character** instead of real time), and hold the confirmation state **2–3+ s**.
8. **Muted-first, safety, and fallback deliverables:**
   - Carry every timestamp, restoration figure, eligibility rule, and credit step as readable on-screen text (with high-contrast scrims over any imagery) **plus** synchronized captions and a plain-text transcript.
   - Stay strictly under **3 flashes per second** (be extra careful with saturated red storm-alert graphics or strobing outage icons).
   - Provide a **pause/stop control** on any player or embedded page loop longer than ~5 seconds.
   - **No blank or mid-fade frame 0:** start immediately on an informative poster frame showing the Meridian Grid mark, storm date, and headline summary.
   - Deliver a **static reduced-motion summary graphic** (or key resting frame) for `prefers-reduced-motion: reduce`.

---

### Proposed 2-minute beat sheet (30 fps · 3,600 frames exact)

Keep placeholder copy crisp and confirm exact figures, dates, and URLs before locking picture.

| Beat | Time (frames) | Dur. | Focal action | Entrance & spacing | Still hold strategy | Seam out | Muted-first on-screen text |
|---|---|---|---|---|---|---|---|
| **1. Headline / poster** | 0:00–0:10 (`0–299`) | 10 s (`300 f`) | Static opening poster; subtle rule draw under headline | Ready at `f0` (zero blank fade); 10 f rule ease-out | ~8.5 s clean hold | Straight cut (chapter) | `Meridian Grid · Storm Recovery Update [Date]`, 3-item agenda (Timeline · Restoration · Billing Credits) |
| **2. Outage timeline** | 0:10–0:38 (`300–1139`) | 28 s (`840 f`) | Horizontal timeline rail advances across 3–4 milestones (peak → crew dispatch → key restorations → current status) | 12–16 f ease-out rail step + 2–4 f node snap; 0 overshoot | ~4–6 s per milestone (total ~18–20 s still reading) | Straight cut (chapter) | Exact dates/times + 1 short line per milestone |
| **3. Restoration numbers** | 0:38–1:06 (`1140–1979`) | 28 s (`840 f`) | 3–4 calm metric cards (peak affected, restored, crews, any remaining pockets) + simple progress bar | 14 f ease-out card settle staggered 3–4 f; bars ease along rail; **camera stays locked** | ~0.5 s stillness pre-reveal, then ~18–20 s clean reading (screenshot-safe) | Straight cut (chapter) | Large static figures, clear units, `as of [time/date]` stamp |
| **4. Billing-credit steps** | 1:06–1:44 (`1980–3119`) | 38 s (`1,140 f`) | Step 1 → 2 → 3 numbered cards (or zoomed portal demo: eligibility, automatic vs. claim action, deadline) | Persistent top step header; 12–16 f gentle slide/reveal inside frame; cursor choreography only if UI capture | ~8–10 s readable hold per step; **no wobble** | Shared background; straight cut | `Step 1: Check eligibility` · `Step 2: [Auto/Submit]` · `Step 3: [Confirmation & deadline]` |
| **5. Support & end hold** | 1:44–2:00 (`3120–3599`) | 16 s (`480 f`) | Support URL, phone/TTY, credit deadline, transcript pointer | 12 f ease-out resolve; **no exit fade** | Final **8–10 s** fully opaque resting frame | End hold | `[meridiangrid.example/credits]`, `[phone / TTY]`, `Deadline: [date]`, `Full transcript linked below` |

`300 + 840 + 840 + 1,140 + 480 = 3,600 frames` (120.00 s exact at 30 fps).

---

### Acceptance check before publishing

Require the contractor to inspect the **exported MP4** (not just their editor preview) by extracting stills and checking:
1. **Frame 0 and poster:** Fonts loaded, branded, legible, zero blank or mid-fade frame.
2. **Every cut boundary (`cut − 1`, `cut`, `cut + 1`):** No 1-frame white/black flash, no opacity dip exposing empty canvas.
3. **Mid-motion & mid-hold:** Sharp readable numbers, safe margins (especially if cropped or overlaid on mobile/social), no competing background movement.
4. **Final frame:** Fully opaque, settled, screenshot-friendly end state—not truncated mid-fade.
5. **One muted 1× watch-through:** Every title can be read aloud comfortably inside its hold, with zero rapid flashing.

---

### Quick line you can send the contractor

> "Let's hold off on whip pans, overshoot titles, constant zoom-ins, and fast rhythmic cuts. Because this is a post-storm utility summary covering restoration figures and billing-credit steps, our priority is trust, readability, and screenshot-friendly holds for stressed viewers watching muted on phones. Please build it at 30 fps on ones with a locked background, straight cuts between chapters, restrained ease-out motion with no bounce, zero motion blur on text/numbers, full on-screen copy + captions + transcript, an informative frame-0 poster, and a calm end hold. I'll send our 5-beat frame plan and export QA checklist so we lock timing before animation starts."

If you want to tailor the shot sheet further, share: (1) primary channels/aspect ratios (16:9 web only vs. 9:16 social), (2) whether the billing-credit section needs a live portal screen recording or simple numbered cards, and (3) whether Meridian Grid already has motion/brand guidelines or regulatory review requirements.
