### Adaptation Summary
* **Goal:** Turn a 95-second horizontal (`16:9`) conference-room interview into a high-trust, sound-off-ready **40-second vertical (`9:16`, `1080×1920`)** clip for a B2B social feed.
* **Runtime math:** `36.0 s` kept story (`00:26–01:02`) + `4.0 s` clean end card = **40.0 s total** (center of the 35–45 s target).
* **Editorial call:** Start cold inside Priya’s Sunday-night problem, cut both the interviewer warm-up and the vendor-praise tail, and let QuarryHR appear on the end card only after the story earns attention.

---

### 1. Exact Keep / Cut Decisions (with Timecodes)

> **Timecode note:** Only the four block boundaries (`00:00`, `00:18`, `00:26`, `01:02`, `01:35`) come from the source log. Internal beat splits marked `~` are proportional to word count (~152 WPM) and should be frame-snapped to Priya’s actual audio waveform on the timeline.

| Source Timecode | Output Timecode | Decision | Content / Beat | Rationale |
| :--- | :--- | :--- | :--- | :--- |
| `00:00–00:18` (18 s) | — | **CUT** | Interviewer greeting + *"new clinic wing… paint just dried"* | Small talk burns 18 seconds with zero hook or operational relevance. |
| `00:18–00:26` (8 s) | — | **CUT** | Interviewer setup question (*"Awesome. So tell us…"*)| Dead setup lag; Priya’s next sentence establishes the Sunday-night context on its own and avoids an off-camera voice jump. |
| `00:26–~00:35` (~9 s) | `00:00.0–~00:09.0` | **KEEP** | *"Every Sunday around eight PM I had three spreadsheets and a group text with twelve charge nurses open on my kitchen table."* | Concrete, vivid scene right on frame 1. Immediately credible to ops leaders. |
| `~00:35–~00:44` (~9 s) | `~00:09.0–~00:18.0` | **KEEP** | *"Someone would swap a Monday morning shift on Friday, forget to update the sheet, and Monday at six AM we'd have an uncovered intake desk."* | Names the exact operational failure mode and consequence. |
| `~00:44–~00:57.5` (~13.5 s) | `~00:18.0–~00:31.5` | **KEEP** | *"The first weekend we moved handoffs into one shared schedule where swaps required a single confirmation tap, I closed my laptop at six PM on Sunday and didn't get a single six-AM panic text."* | Clear mechanism (*single confirmation tap*) + tangible before/after contrast (`8 PM` → `6 PM`, panic → none). |
| `~00:57.5–01:02` (~4.5 s) | `~00:31.5–00:36.0` | **KEEP** | *"That sounds small until you've spent two years dreading Sunday night."* | Human, non-salesy payoff line. Strongest possible final spoken beat. |
| `01:02–01:35` (33 s) | — | **CUT** | *"And honestly, the QuarryHR support team is super responsive… recommend checking them out."* | Triggers ad skepticism on social, breaks the 35–45 s cap (would total 69 s), and undercuts the emotional close. Save this segment separately for a bottom-of-funnel landing page or sales follow-up clip. |
| — (New asset) | `00:36.0–00:40.0` | **ADD** | Minimal QuarryHR end card (4.0 s) | Attributes the outcome cleanly since QuarryHR isn’t named inside `00:26–01:02`. |

**Fine-cut hygiene inside `00:26–01:02`:**
* **Hard-in at `00:26`:** Start directly on the consonant/first breath of *"Every"* with zero black fade-in and zero leftover interviewer room tone.
* **Preserve the payoff pause:** Trim any dead air longer than `0.4 s` between S1–S3 to keep pace crisp, *except* leave a natural breath (`0.4–0.6 s`) right before *"That sounds small…"* so the closing line lands.
* **Clean exit at `01:02`:** Cut on the decay of *"night"* **before** the inhale for *"And honestly."* Add a `150–250 ms` audio fade (or tiny room-tone tail) to prevent an abrupt clip. If a brief pause exists before she speaks again, hold `0.3–0.5 s` visually; otherwise dissolve (`8–10 frames`) directly into the end card during the word’s tail (keeping total duration at `40 s`).

---

### 2. The 0–3 Second Muted-Feed Opening

Three distinct layers work together from frame 1 so muted scrollers grasp **who**, **what’s at stake**, and **why keep watching** without reading the same words twice:

#### A. Visual Frame (`00:00.0–00:03.0`)
* **First frame (also set manually as the custom cover/thumbnail):** Pick an open-eyed, alert, slightly leaned-in frame of Priya mid-expression right as she starts *"Every Sunday..."* — no blinking, no neutral closed-mouth rest frame, no black fade, no logo slate.
* **Subtle motion:** Slow, smooth ease-out push-in (`100% → 105%` on 4K source; cap at `100% → 103%` on 1080p) to register movement on mute without looking frantic.
* **Top/bottom soft gradient scrim:** Subtle dark vignette behind the top hook and bottom captions (`0% → 45%` black fade) solely to hold `≥ 4.5:1` text contrast while leaving Priya’s face untouched.

#### B. Short Non-Redundant On-Screen Hook (`00:00.0–00:03.0`)
* **Primary recommendation (7 words, upper safe zone `y: 265–405 px`):**
  > **Eyebrow (small caps, 24–26 px? No—use 28 px floor):** `VP OF OPS · 180-PERSON CLINIC`
  > **Headline (58–66 px bold):** **Two years of Sunday dread. One change.**
* **Why this works:**
  * **Zero redundancy** with her opening line about `8 PM`, `3 spreadsheets`, and `12 charge nurses`.
  * **Zero spoiler** — keeps the punch of *"6 AM panic text"* intact for `~00:29`.
  * **100% grounded** in the transcript (`two years dreading Sunday night` + `one shared schedule`), with no invented metrics.
  * Eyebrow instantly qualifies peer B2B buyers (healthcare/operations leadership) on mute.
* **Alternative (if you want explicit topic clarity in the hook):** *“When shift handoffs steal Sunday night”* (6 words).
* **Exit timing:** Visible on frame 1 (`0` delay). Gentle `200 ms` fade out at `00:02.8–00:03.0` so it clears before competing with the lower-third ID (`00:03.2–00:07.5`).

#### C. First Spoken Beat (`00:00.0–00:03.0`)
* **Audio (starts at `00:00.0`, verbatim from `00:26`):** *"Every Sunday around eight PM I had three spreadsheets and a group text with twelve charge nurses open on my kitchen table."*
* **First ~3 seconds of speech & burned-in caption pacing** (use numerals for faster muted scanning; calm editorial style, no bouncing word-by-word karaoke):
  * `00:00.0–00:01.6` → `Every Sunday around 8 PM`
  * `00:01.6–00:03.3` → `I had 3 spreadsheets and a group text`
  * *(Continue in 2-line, 3–6-word phrase chunks through `00:36.0`, sparingly bolding key anchors like `12 charge nurses`, `6 AM`, `1 confirmation tap`, `6 PM`, `2 years`.)*

---

### 3. Reframing & Safe-Zone Guidance (`16:9 → 9:16`)

#### Source Resolution Reality Check (check before cropping)
* **If source is 4K (`3840×2160`):** A full-height `9:16` slice is `1215×2160`, downscaling crisply to `1080×1920` with `2,625 px` of horizontal room to recenter Priya cleanly.
* **If source is 1080p (`1920×1080`):** A full-height `9:16` crop is only `608×1080` — a `1.78×` upscale to `1080×1920`, which will soften skin/background details in conference-room lighting. Apply light upscale + gentle sharpening only, cap digital zoom steps at `≤ 4%`, and—**only if the channel permits `4:5` instead of strict `9:16`** (e.g., LinkedIn main feed)—consider `1080×1350` (`864×1080` crop, only `1.25×` scale) as a sharper fallback.

#### Framing the Off-Center Conference-Room Subject
* **Horizontal recentering + gaze room:** Shift the crop horizontally to center Priya’s nose near `x = 540 px`. If she is angled slightly toward an off-camera interviewer, leave **4–8% lead room** toward her gaze direction (offsetting her center to `x ≈ 490–515 px` or `565–590 px`) so she never feels pressed against the narrow edge.
* **Eye-line height:** Lock her **eyes on the upper-third line (`y ≈ 620–700 px`, ~33–36% from top)**. That leaves room above her head (`y: 265–405 px`) for the 0–3 s hook and clear space below her chin (`y ≈ 860 px`) for lower-third ID + captions.
* **Conference-room background cleanup:** Watch the narrower background slice for vertical tangents cutting behind her head (doorframes, whiteboard edges, TV bezels, glass reflections). Shifting `±20–40 px` horizontally is often enough to clear them. Apply a gentle highlight pull (`-0.2 stop`) on bright walls/windows or a subtle vignette so attention stays on her face.
* **Three-beat reframing rhythm** *(replaces missing multi-cam cuts during a 36 s single-angle monologue — keep eyes locked at the exact same `y` on every scale shift)*:
  1. **`00:00.0–~00:18.0` (Pain setup):** `100%` base framing *(slow `100%→105%` push during `0–3 s`, or calm static `100%` after)*.
  2. **`~00:18.0–~00:31.5` (Solution shift):** Clean punch-in to **`107–108%`** (4K) / **`103–104%`** (1080p) snapped to the breath right before *"The first weekend..."*
  3. **`~00:31.5–00:36.0` (Payoff line):** Tight intimate frame **`110–112%`** (4K only; skip extra zoom on 1080p and stay at `104%`) on *"That sounds small..."*

#### Universal 9:16 Safe-Zone Blueprint (`1080×1920`)
Protects content across LinkedIn vertical video, Reels, and Shorts. All text sits inside a **symmetric rail-safe column: `x: 150–930 px` (`780 px` max width, centered on `x = 540 px`)** and vertical bounds **`y: 250–1470 px`**.

```text
+-----------------------------------+ y = 0
|   TOP UNSAFE UI (status/header)   |  0–250 px (background only)
+-----------------------------------+ y = 250
|   [x:150..930]                    |
|   0–3s EYEBROW + HOOK             |  265–405 px (clears at 00:03.0)
|                                   |
|         ( hair crown )            | ~440 px
|         [ PRIYA FACE ]            |  440–860 px — ALWAYS CLEAR
|          eyes ~650 px             |
|         ( shoulders  )            | ~940–1060 px
|                                   |
|   00:03.2–00:07.5 LOWER-THIRD     |  1070–1160 px (name + role)
|                                   |
|   BURNED-IN CAPTIONS (max 2 ln)   |  1210–1380 px (x:150..930)
|   (breathing buffer)              |  1380–1470 px
+-----------------------------------+ y = 1470   [x:930..1080 = right
|   BOTTOM UNSAFE UI                |             icon rail clear!]
|   (name, post copy, CTA, bar)     |  1470–1920 px (background only)
+-----------------------------------+ y = 1920
```

| Layer | Screen Position (`1080×1920`) | Timing | Styling Spec |
| :--- | :--- | :--- | :--- |
| **Eyebrow + Hook** | `x: 150–930`, `y: 265–405` | `00:00.0–00:03.0` | Eyebrow `28 px` medium; Hook `58–66 px` bold, tight `1.08` leading, crisp white over subtle dark scrim (`≥ 4.5:1`). |
| **Lower-Third ID** | `x: 150–930`, `y: 1070–1160` | `00:03.2–00:07.5` | Line 1: **`Priya`** (`38–42 px` semibold). Line 2: **`VP of Operations · 180-person clinic network`** (`28–30 px` regular). *(Do not leave on simultaneously with the opening hook.)* |
| **Burned-in Captions** | `x: 150–930`, `y: 1210–1380` | `00:00.0–00:36.0` | `48–54 px` semibold clean sans, max 2 lines (`~32–36 chars/line`), fixed baseline, `65–75%` dark translucent pill or soft scrim (`7:1` target contrast). |
| **Right UI Rail Buffer** | `x: 930–1080` | Always | Video background only (clears like/comment/repost/share buttons). |

*(No persistent corner logo bug during speech — keeping `00:00–00:36` unbranded strengthens peer credibility.)*

---

### 4. Clean B2B Ending & Publishing Specs (`00:36.0–00:40.0`)

#### End Card Design (4.0 s, calm & non-pushy)
* **Visual style:** Solid dark or clean neutral QuarryHR brand background (static or gentle fade-in; no flashing arrows, no whoosh SFX, no *"Book a demo today!"* urgency). Keep all content centered inside `x: 150–930`, `y: 520–1220`.
* **Minimal 3-line stack:**
  1. **Logo / wordmark:** `QuarryHR` *(modest, clean — first primary brand appearance)*
  2. **1-line positioning (mirrors her words, zero hype):** `One shared schedule for shift handoffs.`
  3. **Low-friction next step:** `Customer story · [confirm exact URL]` *(flag: keep it short and readable on mute; put the actual clickable link in the post copy or first comment rather than relying on an un-tappable video URL).*
* **Why no forced loop:** A `4 s` static card lets B2B buyers register the QuarryHR name and positioning cleanly on mute without feeling tricked by an abrupt loop cut.

#### Audio, Export & Feed Publishing Checks
* **Audio (for sound-ON viewers):** Dialogue only (skip upbeat corporate stock music; silence/clean room tone reads more credible to ops leaders). High-pass filter at `~80 Hz`, gentle conference-room de-reverb, light compression, normalized to **`-14 LUFS`** integrated (`≤ -1.0 dBTP` true peak).
* **Export:** MP4 (`H.264`), `1080×1920`, match source frame rate (`23.976` or `29.97/30 fps`), `8–12 Mbps` VBR 2-pass, Rec. 709, AAC `48 kHz` / `192 kbps`.
* **Avoid double captions:** Since styled captions are burned in, **turn off platform auto-captions** on upload so two subtitle tracks don’t collide on screen.
* **Post-caption pairing (off-video):** Put the clickable link + a simple peer prompt in the post text (e.g., *"What manual weekend check-in did your team finally retire?"*) instead of crowding the video end card.
