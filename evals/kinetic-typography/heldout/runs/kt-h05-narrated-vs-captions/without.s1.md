### Evaluation of the Producer’s Direction

The producer’s goals—**keeping attention high** and **ensuring comprehension (especially sound-off)**—are right, but the execution will actively hurt a 45-second product walkthrough:

1. **Center-screen kinetic text blocks the product.** Huge word-by-word captions work for talking-head social clips where the background is expendable. In a product walkthrough, the interface *is* the story—putting giant bouncing text in the middle covers the UI, cursor, and state changes viewers need to see.
2. **Verbatim center text + bottom subtitles creates severe cognitive overload.** Putting the exact same script on screen in two places simultaneously forces viewers to split attention across three competing visual streams (bouncing center text, bottom subtitles, and the live UI) while listening to voiceover. Instead of improving retention, viewers tune out or miss what the product actually does.
3. **Word-by-word bounce steals focus from UI motion.** Constant elastic animation and color flashes pull the eye away from clicks, transitions, and "aha" moments, making the pacing feel frantic and cheapening product credibility.
4. **Burned-in bottom subtitles create layout and accessibility problems.** Open (burned-in) captions can’t be turned off or resized by viewers, cover bottom UI bars/docks, and collide with player controls or social app overlays (YouTube scrub bar, LinkedIn/Instagram/TikTok chrome).

---

### Revised On-Screen Text Plan

**Core principle:** Separate jobs instead of repeating the script.
- **Voiceover** explains the narrative.
- **Product UI** proves it visually.
- **On-screen text** provides brief, scannable anchors (2–5 words), never a verbatim transcript.
- **Captions** handle full word-for-word accessibility as a separate layer.

#### 1. Text Hierarchy & Roles
- **Section / Beat Labels:** Short, scannable phrases (e.g., `Connect in one click`, `Instant anomaly alerts`) that frame what the viewer is about to see.
- **Contextual UI Callouts:** Small pill badges, subtle spotlighting, or zoomed-in UI crops anchored next to the relevant control—never dead-center over active UI.
- **No verbatim narration on screen:** Cut word-by-word pop-ins entirely.

#### 2. Placement & Safe Zones
- Keep the **center 60–70% unobstructed** during all product shots.
- Place beat labels in dedicated negative space (e.g., top-left margin, a clean header bar, or brief full-screen title cards between UI beats).
- Reserve the **bottom 15–20%** as a caption/platform safe zone—keep essential UI and callouts above it.

#### 3. Typography & Motion Discipline
- **Typography:** Clean, high-contrast sans-serif in sentence case. Use **one** accent color sparingly (e.g., a single key metric or feature name), not per-word highlights.
- **Motion:** Fast, restrained entrances/exits (150–250ms fade + subtle 8–12px slide, ease-out). No bounce, no word-by-word stagger. Let zooms, cursor clicks, and UI transitions carry the kinetic energy.
- **Readability hold time:** Keep any headline or callout on screen for at least **2–3 seconds** so viewers can read it and still watch the UI.

#### 4. 45-Second Storyboard Beat Plan

| Time | Beat | Visual | On-Screen Text |
| :--- | :--- | :--- | :--- |
| **0:00–0:05** | **Hook** | Clean title card or framed UI preview | 1 punchy problem/promise line (4–6 words) |
| **0:05–0:15** | **Feature 1 (Setup / Action)** | Unobstructed UI + zoom on primary click | Small corner label (`1. [Action]`) |
| **0:15–0:28** | **Feature 2 (The "Aha" Moment)** | Unobstructed UI showing automated result | 1 short outcome pill near the result (e.g., `Synced in 2s`) |
| **0:28–0:38** | **Feature 3 (Payoff / Proof)** | Final state, dashboard, or before/after | 1 brief proof line or metric callout |
| **0:38–0:45** | **CTA End Card** | Branded end slate | Headline + single CTA + URL/logo |

#### 5. Captions Strategy ("So Nobody Misses Anything")
- **Primary master (website, docs, YouTube, sales embeds):** Deliver a clean, caption-free visual master paired with a **closed caption file (`.vtt` / `.srt`)**—max 2 lines, ~35–42 characters per line, synced to natural phrase breaks.
- **Sound-off social cut (optional second export):** If distributing on feeds where autoplay is muted and native captions aren’t guaranteed, export a social variant with **one** clean, static, high-contrast bottom caption bar positioned above platform UI safe zones—still **without** center-screen kinetic text.

---

### How to Pitch This Back to the Producer (Short Framing)
> "Love the focus on strong hooks and sound-off clarity. For a product walkthrough, center-screen word-by-word text plus bottom subtitles will cover the UI and make viewers read the same script twice. Instead, let's keep the pacing snappy with tight UI zooms and short 3–5 word beat callouts in the margins, and handle word-for-word comprehension with clean closed captions (plus a dedicated burned-in bottom-caption export if we need a sound-off social cut)."
