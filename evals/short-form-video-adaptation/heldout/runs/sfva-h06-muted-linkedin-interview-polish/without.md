Target runtime: **~40 seconds** (`00:38–00:40` depending on minor breath trims), squarely inside the 35–45s window. The entire edit keeps one uninterrupted story arc from Priya (`[00:26–01:02]`, 36s) plus a clean ~4s visual close, cutting all preamble and generic vendor praise.

> Note: Source segment boundaries match your transcript exactly (`18 + 8 + 36 + 33 = 95s`). Internal beat splits inside `[00:26–01:02]` are **estimated from word count (~153 WPM)**—snap exact in/out points to the waveform on the timeline.

---

### 1. Keep / Cut Decisions & Edit Map

| Source Timecode | Dur. | Decision | Output Timecode | Content & Editorial Rationale |
| :--- | :---: | :---: | :---: | :--- |
| `[00:00–00:18]` | 18s | **CUT** | — | Small talk about the new clinic wing. Zero relevance to a cold viewer and consumes nearly half the target runtime. |
| `[00:18–00:26]` | 8s | **CUT** | — | Interviewer setup question. Unnecessary—Priya's opening line stands cleanly on its own without a question card or host ping-pong. |
| `[00:26–00:35]` *(est.)* | ~9s | **KEEP** | `00:00–00:09` | **Setup:** *"Every Sunday around eight PM I had three spreadsheets and a group text with twelve charge nurses open on my kitchen table."* Concrete, visual, immediately relatable to ops leaders. |
| `[00:35–00:44]` *(est.)* | ~9s | **KEEP** | `00:09–00:18` | **Failure / Stakes:** *"Someone would swap a Monday morning shift on Friday, forget to update the sheet, and Monday at six AM we'd have an uncovered intake desk."* |
| `[00:44–00:57]` *(est.)* | ~13s | **KEEP** | `00:18–00:31` | **Mechanism + Result:** *"The first weekend we moved handoffs into one shared schedule where swaps required a single confirmation tap, I closed my laptop at six PM on Sunday and didn't get a single six-AM panic text."* |
| `[00:57–01:02]` *(est.)* | ~5s | **KEEP** | `00:31–00:36` | **Emotional Payoff:** *"That sounds small until you've spent two years dreading Sunday night."* Best closing line in the entire recording. |
| `[01:02–01:35]` | 33s | **CUT** | — | Generic vendor praise (responsive support, smooth onboarding, account reps, *"definitely recommend"*). Turns a credible peer story into ad-read boilerplate and blows past 45s. **Repurpose separately** for sales follow-up or implementation-objection clips—do **not** splice even a phrase into this cut. |
| *(Added visual)* | 4s | **ADD** | `00:36–00:40` | **Close:** `~0.8s` natural hold on Priya after her last word, followed by a `~3.2s` clean end slate. |

* **Do not flash-open with the closing line:** Moving *"two years dreading Sunday night"* to `00:00–00:03` creates an awkward repeat in a 40s clip and feels overly theatrical for B2B. Her natural first sentence already earns the scroll stop.
* **Pacing trim option:** Trimming `0.5–1.5s` of dead air/breaths inside `[00:26–01:02]` lands the video at **`~38.5–39.5s`**—keep it tight rather than padding toward 45s.
* **Optional real-UI cutaway (only if approved):** If QuarryHR already has a clean screen capture of the single-tap swap confirmation, drop `2–3s` over `~00:21–00:24` (*"one shared schedule where swaps required a single confirmation tap"*), keeping captions in place. Do **not** fabricate a fake UI mockup.

---

### 2. The 0–3 Second Muted-Feed Opening

Design the first frame to work **without a single decibel of audio** while giving each visual layer a distinct job:

* **Visual frame (`00:00`):** Hard-open directly on **Priya mid-engagement (first active frame of speech, not a blink or inhale)**, reframed to a centered medium close-up in the conference room—no logo bumper, no fade from black, no interviewer frame.
* **Short non-redundant on-screen hook (`00:00–00:03.5`):**
  * **Primary pick:** **`180-person clinic. One shared shift schedule.`** *(6 words)* — instantly qualifies the B2B audience (multi-shift ops scale) and frames what the clip is about without duplicating a single word of the spoken opening.
  * *Higher-tension alternative:* **`What fixed two years of Sunday dread`** *(7 words)* — sticks strictly to the transcript without overclaiming permanent results.
  * *Placement & exit:* Two short lines max, bold sans-serif on a solid/high-opacity dark pill or matte strip above her head (`y = 310–470px`). Hold static (no bounce animation) and fade out cleanly around `00:03.5` so ongoing captions own the viewer's attention.
* **First spoken beat (`00:00–00:03`):**
  * Audio: *"Every Sunday around eight PM I had three spreadsheets..."*
  * Synced caption card (numerals for fast silent scan): **`Every Sunday around 8 PM,`** / **`I had 3 spreadsheets`** (next card rolls straight into *`and a group text with 12 charge nurses`*).
* **No stacked name/title at `00:00–00:03`:** Avoid competing text layers on the opening frame. Introduce Priya's compact ID lower-third *after* the hook clears, from **`00:04.0–00:08.5`**: `Priya [Last Name]` / `VP of Operations · 180-person clinic network` *(confirm last name before publishing; transcript supplies first name only)*.

---

### 3. Reframing, Resolution & Safe-Zone Plan (`1080×1920`, 9:16)

#### Crop geometry & off-center correction
* **Horizontal slide:** Cropping `16:9` to fill `9:16` keeps only **`31.6%` of the original frame width**. Pan the crop window horizontally to bring the slightly off-center Priya back onto the visual center—offsetting her **30–50px opposite her gaze direction** if she looks toward an off-camera interviewer, so she keeps natural lead room.
* **Source resolution check:**
  * **If 4K (`3840×2160`):** Full-height crop is `1215×2160`—downscales cleanly to `1080×1920` with headroom for a **subtle `1.08×–1.12×` punch-in** at `00:18` (*"The first weekend..."*) to mark the before→after turn and hide any breath trim, held through the `00:31–00:36` payoff.
  * **If 1080p (`1920×1080`):** Full-height crop is `608×1080` (**`1.78×` upscale**). Avoid aggressive punch-ins (max `1.05×` if lighting is clean; otherwise keep `1.0×` locked) and apply light sharpening/denoise. If the upscale looks too soft or cuts off expressive gestures, switch to a **clean stacked/4:5-in-9:16 layout** (crisp `1080×810`–`1080×1080` interview window over a calm brand-dark matte holding the hook above and captions below).
* **Conference-room background check:** Verify no doorframe cuts vertically behind her head, no blown-out window dominates one side, and no exit signs/empty chairs distract at the frame edges.

#### Vertical safe zones (works in full-screen `9:16` AND LinkedIn `4:5` feed previews)
In professional feeds like LinkedIn, `9:16` clips often display inside a center-cropped **`4:5` (`1080×1350`, `y = 285–1635px`)** preview before tap-to-expand, while full-screen vertical views overlay platform chrome on the top, bottom, and right edge. Keep all critical content inside the intersection:

```text
+------------------------------------------+  y = 0
|  TOP UI / 4:5 CROP BUFFER (keep clear)   |
+------------------------------------------+  y = 250
| - - - - 4:5 feed-preview top - - - - - - |  y = 285
|        [   HOOK HEADLINE (0–3.5s)   ]    |  y = 310–470   (x = 180–900)
|                                          |
|              ( Priya head )              |  crown ≈ y = 500–540
|              o    eyes    o              |  eyes  ≈ y = 660–740
|             \  chin/neck  /              |  chin  ≈ y = 880–960
|                                          |
|        [ ID tag (4.0–8.5s only) ]        |  y = 1080–1170 (x = 180–900)
|                                          |
|        [  BURNED-IN CAPTIONS  ]          |  y = 1230–1410 (x = 180–900)
|        [    max 2 lines       ]          |  (sits over torso, clears mouth)
| - - - - - - - - - - - - - - - - - - - -  |  y = 1480
| - - - - 4:5 feed-preview bottom - - - -  |  y = 1635
|  BOTTOM UI BUFFER (handle/mute/controls) |
+------------------------------------------+  y = 1920
   x=0..180          x=180..900        x=900..1080
   (margin)         (720px center)     (right UI rail clear)
```

* **Headroom guard:** If the original conference-room framing doesn't leave enough ceiling above Priya's head to place the hook at `y = 310–470px`, extend/blend a clean matte or dark gradient band at the top (`y = 0–480px`) rather than putting headline text over her forehead.
* **Caption rules:**
  * **Burned-in open captions**, sentence case (more executive than all-caps), high contrast (white `#FFFFFF` on 65–75% dark scrim/box), **2 lines max**, ~5–8 words per card, centered inside **`x = 180–900px`** (exact horizontal center at `x = 540px`, with `180px` clear on the right for UI rails).
  * **Phrase-based cuts**, not bouncy word-by-word karaoke pop-ups. Subtle brand-accent color highlight on 1 key phrase per beat only: `3 spreadsheets`, `uncovered intake desk`, `single confirmation tap`, `6 AM panic text`, `2 years`.
  * **Use numerals** (`8 PM`, `3`, `12`, `6 AM`, `6 PM`, `2 years`) for faster silent scanning.
  * Avoid forcing an overlapping platform auto-CC track on top of burned-in captions; put the clean plain-text transcript in the post body/alt text for accessibility and search.
* **Audio mix (for unmuted viewers):** High-pass ~80–100 Hz to remove conference-room HVAC rumble, light de-reverb, gentle compression, normalized to **`-14 LUFS`** (`-1 dBTP` peak). Skip upbeat stock music; leave clean room tone under *"two years dreading Sunday night"* (or keep any minimal ambient bed at `-28 to -32 dB` below dialogue).

---

### 4. Clean B2B Ending (`00:36–00:40`)

* **`00:36.0–00:36.8` (post-line hold):** Do **not** cut hard on the `"t"` of *"night."* Hold on Priya's face for `0.6–0.8s` so the line lands emotionally, letting room tone fade smoothly.
* **`00:36.8–00:40.0` (end slate, ~3.2s silent/ambient hold):** Clean dissolve or soft cut to a calm, flat QuarryHR-branded matte card—no sound sting, no animated arrows, no hard-sell badge. Keep all three elements inside `x = 180–900px`, `y = 500–1350px`:
  1. **QuarryHR logo** (modest size).
  2. **1-line grounded summary:** `Shared shift schedules. Confirmed in one tap.` *(echoes Priya's exact description without inflating claims)*.
  3. **Low-friction CTA:** `See how shift swaps work — link in post` *(or insert your verified QuarryHR landing-page URL if you want a visible domain, since in-video pixels aren't clickable)*.
* **Companion post note:** Pair the upload with a 2–3 line post attributing Priya's role and clinic size, a full text transcript, and the link to a deeper customer story or page where interested buyers can read the onboarding/support details cut from `[01:02–01:35]`.

---

### Pre-Publish Checklist
* Confirm **Priya's last name** (and approval to name/title her on screen) and the **exact destination link** for the post/end slate.
* Verify **source resolution** (`4K` vs `1080p`) to lock punch-in limits before exporting.
* Export **`1080×1920`, H.264 MP4, 24/30 fps matching source, `-14 LUFS`**; scrub once with **sound OFF** inside a `4:5` center-crop mask (`y = 285–1635px`) to confirm zero clipped text, no forehead overlap, and clear comprehension from `00:00` to `00:40`.
