**Platform assumption:** `1080×1920` (9:16) vertical export for **LinkedIn** (with conservative cross-platform safe margins so the same file posts cleanly to Reels, Shorts, and TikTok).  
**Final runtime:** **~36.5 seconds** (36.0s speech + ~0.5s clean settle hold) · **92 spoken words** (~153 wpm, conversational pace) · **One idea:** replacing fragmented Sunday-night shift handoffs with one shared, single-tap swap schedule.

---

### 1. Keep / Cut Decisions (Full 95s Breakdown)

| Source Timecode | Duration | Decision | Reason |
|---|---|---|---|
| `00:00–00:18` | 18s | **CUT** | Warm-up greeting and clinic-wing small talk ("paint just dried yesterday"). Delays the premise and loses muted scrollers immediately. |
| `00:18–00:26` | 8s | **CUT** | Interviewer transition ("Awesome. So tell us…"). Delays Priya's concrete stakes past the 0–3s window. Priya's line at `00:26` has no orphaned pronouns and establishes time, friction, and context on its own—no interviewer prompt needed. |
| **`00:26–01:02`** | **36s** | **KEEP** | **Complete standalone arc:** concrete before-state (Sunday 8 PM, three spreadsheets, 12 charge nurses, Friday swap missed, Monday 6 AM uncovered intake desk) → specific mechanism and turn (one shared schedule, single confirmation tap) → concrete first-weekend result (closed laptop at 6 PM, zero 6 AM panic text) → sharp emotional landing line. Preserves every exact number, timeframe, and qualifier ("first weekend") intact. |
| `01:02–01:35` | 33s | **CUT** | Generic vendor praise ("super responsive," "smooth onboarding," "account reps," "recommend checking them out"). Reads like an ad in a B2B feed, undercuts the credibility of the story, and pushes runtime to 69s. Skip reusing it as a separate promo reel unless paired with a specific proof moment. |

**Why this stays honest:** Do **not** cut the qualifier `"The first weekend"` or compress `"didn't get a single six-AM panic text"` into a blanket claim like `"zero staffing issues ever."` Keep natural ~0.3–0.5s breaths around the pivot between `"uncovered intake desk."` and `"The first weekend..."` so speech doesn't feel rushed or spliced.

---

### 2. The 0–3 Second Muted-Feed Opening Triad

Each channel does a distinct job—no verbatim duplication between spoken line and on-screen hook:

- **Visual frame 1 (`0.0s`):** Open directly on Priya mid-breath/entering `"Every"` in a re-centered medium close-up—zero fade from black, zero logo bumper, zero silent pause. Trim room tone tightly (~0.1–0.15s natural pre-roll breath so the initial `"E"` isn't clipped) with natural, crisp voice onset for sound-on viewers and no music swell over the opening words.
- **On-screen hook (upper-middle safe band, `0.0s–~4.0s`):** **`Why shift swaps broke Mondays`** (5 words). High-contrast white text on a dark translucent backing pill (minimum crisp shadow/scrim if placed over brighter wall tones). Complements—never repeats—her spoken words, and tells a muted B2B ops viewer both the topic and the stakes in under a second.
  - *Subtle credential tag (optional, `0.0s–~4.5s`, separated below captions or stacked compactly inside safe margins):* `Priya · VP of Operations, 180-person clinic network` (smaller muted weight, clearly subordinate to the hook).
- **First spoken beat (`00:26` source → `0.0s` clip):** *"Every Sunday around eight PM I had three spreadsheets and a group text with twelve charge nurses open on my kitchen table."* Keep `"open on my kitchen table"`—that concrete detail earns attention in a feed full of abstract B2B jargon.

**2-second sound-off check:** Muted viewers see an engaged operator framed clearly, read **`Why shift swaps broke Mondays`** + her role tag, and catch the opening caption (`Every Sunday around 8 PM...`) with clear stakes before deciding to tap sound on or keep scrolling. If QuarryHR wants stronger visual contrast during the story body, reserve an optional graphic rather than stalling frame 1: `[proof shot: sanitized mock of 3 spreadsheets + group text → single-tap swap confirmation UI, only if QuarryHR supplies an approved asset—no fabricated clinic data or fake screenshots]`.

---

### 3. Reframing & Safe-Zone Guidance (`16:9 → 9:16`, `1080×1920`)

**What a naive center crop breaks:** Because Priya sits slightly off-center in a horizontal conference room, a blind center crop leaves dead wall/room space on one side and risks clipping her shoulder, face edge, or gestures on the opposite side.

**Reframing pattern: Re-centered medium close-up**
- **Horizontal framing:** Pan the 16:9 source horizontally to center Priya inside the safe window (aim roughly around `x = 486–540 px`—slightly left of true canvas center only if needed to keep shoulders and hand gestures clear of right-side engagement buttons). Keyframe gently if she leans or shifts posture so her eyes stay steady.
- **Scale & source-resolution check:** A vertical crop from 1080p (`1920×1080`) pulls `608×1080` and upscales ~1.78× to `1080×1920` (fine for mobile feeds if lighting is clean; avoid heavy digital zoom). If shot in 4K (`3840×2160`), `1215×2160` downscales crisply to `1080×1920`.
- **Single restrained visual pivot (optional):** Skip rapid jump cuts and hype zooms. Use **one** gentle 5–8% scale punch-in at the before/after turn (`"The first weekend we moved handoffs..."`, *estimated* around `~00:43` source / `~0:17` clip) to mark the shift visually. If QuarryHR later supplies the `[proof shot: single-tap confirmation UI]` above, switch temporarily to a **split-stack** (Priya in the upper safe band, zoomed legible UI state change in the middle safe band—never shrink a full desktop screen into an unreadable strip).

**Cross-platform safe-zone budget (`1080×1920`)**

Keep all critical visual detail, hook text, faces, and captions inside the **756×960 px** shared safe box (`x = 108–864 px`, `y = 288–1248 px`):

- **Top 15% clear** (`y = 0–288 px`): platform headers, search/tabs, status bar.
- **Bottom 35% clear** (`y = 1248–1920 px`): creator name, expandable post text, audio bar, scrub bar.
- **Left 10% clear** (`x = 0–108 px`): rounded screen edges and horizontal clipping.
- **Right 20% clear** (`x = 864–1080 px`): like/comment/repost/save icon stack.

**Band placement inside the safe box:**

| Band (`y` range) | Contents |
|---|---|
| **Upper-middle (`~310–460 px`)** | 5-word hook pill (`Why shift swaps broke Mondays`), `0.0s–~4.0s` only, then clear. |
| **Middle (`~480–1040 px`)** | Priya's face and upper shoulders; eyes around **`y = 560–680 px`** with comfortable headroom. Keep mouth and chin clear of overlays. |
| **Lower-middle (`~1060–1220 px`)** | Concise feed-readable captions (and brief subtle role tag at `0.0s–~4.5s` if not tucked directly under the hook), stopping cleanly above `y = 1248 px`. Hand off exact `.srt`/`.vtt` timing, CPS limits, and line breaks to the captioning step. |

---

### 4. Clean B2B Ending & Restraint

- **Exact out-point:** End directly on Priya's closing line at `01:02` raw (`~0:36` clip): *"That sounds small until you've spent two years dreading Sunday night."*
- **Settle hold:** Hold **~0.4–0.5s** on her composed final expression with a soft 4–6 frame room-tone tail fade so the audio finishes naturally without a harsh pop (**~36.5s total**).
- **Omit:** No animated QuarryHR logo outro bumper, no multi-second fade-to-card, no `"Follow for more"` / `"Thanks for watching"`, and no forced seamless loop back to frame 1 (looks gimmicky on sincere customer proof).
- **Brand attribution & CTA placement:** If attribution is needed inside the frame while muted (since Priya doesn't say "QuarryHR" in the kept span), place a small, static low-profile `QuarryHR` wordmark in the lower-left safe area (`x ≥ 108 px`, `y ≤ 1230 px`) rather than adding a closing slate. Put the soft B2B call-to-action (link to case study or shift-handoff walkthrough) in the **social post caption**, not at the tail of the video.
- **Genre restraint:** Treat this as a calm, high-trust operational story—no all-caps clickbait banners, whoosh SFX, synthetic voiceover, or stalling teasers (`"Wait until you hear what happened Monday!"`).

---

### Pre-export checks
1. Confirm exact sub-second timestamps for the optional punch-in (`~00:43` estimated from the grouped `[00:26–01:02]` block) against the waveform.
2. Verify 1080p vs 4K source sharpness after the re-centered crop, especially on Priya's eyes and any low-light conference-room shadows.
3. Watch once at phone size **muted** with a platform UI safe-zone overlay toggled on to confirm zero collisions with her face, the hook pill, or captions.
