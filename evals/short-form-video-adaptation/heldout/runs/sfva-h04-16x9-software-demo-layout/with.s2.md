Assumes a **1080×1920** cross-platform vertical master targeting TikTok, Instagram Reels, YouTube Shorts, and LinkedIn vertical feeds. All unprovided details from the recording are marked as `[placeholders]` rather than invented.

---

### 1. Reframing the 16:9 desktop UI for phone legibility

**What breaks in default crops:**
- **Letterboxing the full 16:9 recording** shrinks the 12-column log table, sidebar filters, and trace inspector into unreadable bars surrounded by dead black space.
- **A naive center crop** cuts off the left filter sidebar (where both clicks happen) and the right slide-out trace inspector, leaving only mid-table noise with zero cause and effect.
- **Leaving the webcam bubble in the bottom-right corner** buries the engineer directly behind right-edge engagement icons and bottom feed captions.

**Recommended layout: Split-stack with tracked single-state UI crops (one pane and one state change at a time)**

Never show all three desktop panes or all 12 columns together. Follow the causal chain in four tight cropped beats using smooth, restrained eased pans (no whip-pans or rapid 1-second jump cuts):

1. **Noisy baseline (opening):** Tight crop on the log-count header (`40,000` errors) and the top few noisy rows—only **2–3 decision-critical columns** (e.g., `[timestamp / service / error message column headers]`). Crop the other 9–10 metadata columns off-frame.
2. **Click 1 (`[exact filter 1 name]`):** Pan/crop onto the **left filter sidebar** control as the cursor clicks it, paired immediately with the updated count drop (`40,000` → `[post-click-1 count]`) so the viewer sees the cause-and-effect link immediately.
3. **Click 2 (`[exact filter 2 name]`):** Tight crop on the second filter control → immediate cut/pan to the narrowed table showing **only the failing checkout service** (`[post-click-2 count / exact error row]`), again holding to 2–3 legible columns.
4. **Trace proof (payoff):** Once the slide-out trace inspector opens on the right, crop tightly onto the **single culprit field/span** (`[exact trace inspector field]`) that confirms the checkout failure—not the full inspector chrome.

**Webcam bubble decision (check source resolution before keeping):**
- **Keep & relocate** the engineer's webcam bubble into the upper safe-zone band *only if* upscaling it stays sharp and unpixelated.
- **Drop the bubble** (recommended if it is a small low-res corner PiP inside a 1080p desktop capture) and run clean voiceover while expanding the zoomed UI proof panel—blurry upscaled faces hurt trust more than VO-only product proof.

**Sharpness fallback for the 12-column table:** If zooming into a 1080p desktop recording makes row text soft on a phone screen, do not leave blurry footage in place. Either re-capture just those 35 seconds at 125–150% browser zoom / higher DPI, or rebuild the zoomed row/count crop cleanly from the real exported UI values (`[exact recorded values only]`).

---

### 2. The 0–3 second opening (triad + sound-off test)

Give visual, spoken, and text three distinct jobs—no logo bumper, silent pause, or greeting preamble.

| Channel | Concrete spec | Job |
|---|---|---|
| **Visual frame 1 (`0.0s`)** | Tight zoomed crop of the **40,000-error log wall / count badge** with the cursor already moving straight into `[Click 1 control]` (plus natural diegetic mouse-click sound if cleanly recorded; no whoosh SFX). | Immediate motion, scale, and product context at frame 1. |
| **Spoken hook (`0.0–2.8s`)** | `[Use self-contained line from source audio, or record pickup]:` *"When checkout breaks, you don't have time to scroll forty thousand error logs."* (13 words, natural cadence.) | Instant stakes and problem framing. |
| **On-screen text (`0.0–3.0s`)** | **`2 clicks. 1 failing service.`** (4 words; high-contrast white text on a dark translucent backing pill.) | Frames the payoff without repeating the spoken line verbatim. |

- **Entry-context repair (if source audio starts mid-thought):** If the 35-second span begins on an orphaned bridge like *"And so once you hit this filter…"*, trim forward to the first self-contained sentence or rely on the 4-word upper setup pill—never splice recorded syllables together to invent words.
- **2-second sound-off test:** With phone audio muted, a thumb-scroller immediately sees (1) a real log tool overwhelmed by `40,000` errors, (2) active cursor motion heading into a filter (not a talking head on a blank wall or a full shrunk desktop), and (3) a high-contrast 4-word payoff promise (`2 clicks. 1 failing service.`) well clear of platform chrome.

---

### 3. Exact placement relative to mobile feed overlays (1080×1920)

Using the cross-platform starting safe-zone budget keeps one export clean across TikTok, Reels, Shorts, and LinkedIn vertical feeds:

- **Clear outer danger zones:** Top **15%** (`y = 0–288 px`: tabs/search/status), Bottom **35%** (`y = 1248–1920 px`: handle/description/audio/scrub bar), Right **20%** (`x = 864–1080 px`: like/comment/save/share icons), Left **10%** (`x = 0–108 px`: edge padding).
- **Usable safe box:** **`x = 108–864 px`** (`756 px` wide) × **`y = 288–1248 px`** (`960 px` tall).

```text
0 px    ┌───────────────────────────────────────────┐
        │   TOP 15% CLEAR (tabs / search / status)  │
288 px  ├───────┬──────────────────────────┬────────┤
        │       │ Hook / step pill         │        │  y = 296–376  (80 px)
        │       │ Presenter* (optional)    │        │  y = 392–612  (220 px)
        │ LEFT  ├──────────────────────────┤ RIGHT  │
        │  10%  │ Zoomed UI proof panel    │  20%   │  y = 628–1128 (500 px)
        │       │ (filter / 2-3 cols /     │ icons  │  [VO-only: y = 396–1124]
        │       │  trace inspector crop)   │        │
        │       ├──────────────────────────┤        │
        │       │ Spoken captions lane**   │        │  y = 1144–1236 (92 px)
1248 px ├───────┴──────────────────────────┴────────┤
        │  BOTTOM 35% CLEAR                         │
        │  (handle / expandable caption / scrubber) │
1920 px └───────────────────────────────────────────┘
        0     108                        864      1080 px
```

- **Outer matte (`y < 288`, `y > 1248`, `x < 108`, `x > 864`):** Solid dark matte or heavily dimmed/blurred extension of the CinderQuery UI background—never raw table rows, active click targets, or the original corner webcam bubble bleeding under platform buttons.
- **`*`Presenter band (only if bubble quality holds up):** `y = 392–612 px` (`220 px` tall, centered inside `x = 108–864 px`) with eyes centered and comfortable headroom. **If VO-only:** drop the presenter band and expand the UI proof panel to **`y = 396–1124 px`** (`756×728 px`, near-square `1.04:1`), maximizing table and filter legibility.
- **On-screen hook / step labels:** `y = 296–376 px`. After `0:03`, replace the opening hook with brief 2–3 word step cues synced to each action (`Click 1: [filter]`, `Click 2: [filter]`, `Trace: [cause]`).
- **`**`Spoken captions lane:** Reserve `y = 1144–1236 px` (above the `1248 px` bottom cutoff) and keep detailed subtitle timing, line-break, CPS, and SDH cues in your captioning workflow rather than cramming full transcripts into the hook pill.

---

### 4. What to cut from the 2-minute walkthrough (and what to keep)

**Cut completely (~85 seconds removed):**
- Opening logo animation, channel/product greeting, browser tabs, login/dashboard navigation, and warm-up preamble.
- Overview tours explaining all 12 columns, unrelated sidebar sections, or extra features not needed to isolate the failing checkout service.
- Mouse wandering, typing mistakes, dead air, loading pauses longer than ~0.5s, and off-topic backstory.
- Secondary capabilities (saving views, setting alerts, sharing links, integrations, pricing)—spin each worthwhile workflow into its own separate 20–45s short rather than crowding this clip.
- Closing wind-downs (*"hope that helped"*, *"comment below"*, *"follow for more"*, link-in-bio scripts) and animated outro bumpers.

**Keep intact (honest-edit guardrails):**
- **Any real qualifying condition or scope limit** that makes the 2-click claim true (e.g., an already-set time window, pre-indexed tags, or service instrumentation `[verify in source recording]`). If keeping the real qualifier pushes the cut slightly past 35 seconds (say, 40–45s), keep the qualifier and frame it honestly—never drop a caveat just to force a punchier hook.
- **Exact recorded counts and UI states**—never skip a required third click or alter numbers to make the filter look cleaner than it was.
- **Natural ~0.3–0.5s breaths** around key contrasts so clipped narration never sounds rushed or robotic.

**Target 35-second beat sheet (~70–90 spoken words max):**
- **`0:00–0:03`** — Noisy `40,000`-error log wall + cursor heading to Click 1; spoken stakes + `2 clicks. 1 failing service.` pill.
- **`0:03–0:13`** — Zoomed Click 1 on left filter sidebar → live log count drop (`[post-click-1 count]`).
- **`0:13–0:24`** — Zoomed Click 2 on left filter sidebar → narrowed 2–3 column table showing only the failing checkout service (`[post-click-2 count]`).
- **`0:24–0:33`** — Tight crop on the right slide-out trace inspector (`[culprit trace field]`) + any true precondition kept intact.
- **`0:33–0:35`** — Final payoff line on the isolated result frame + crisp settle hold.

---

### 5. How to end cleanly

- **Use a hard payoff landing, not a forced loop.** Step-by-step B2B product demos read more credibly when they finish decisively instead of looping with gimmicky phrasing.
- **Final visual frame:** Hold on the clean proof state inside `y = 628–1128` (or `y = 396–1124` in VO-only mode)—the isolated failing checkout service with the count dropped from `40,000` to `[final count]` and `[culprit trace field]` readable at a glance.
- **Closing line & hold:** Land on one crisp closing sentence matching the recording (`[verify/adapt]:` *"From forty thousand errors to the broken checkout service—in two clicks."*, 12 words), then hold **0.3–0.5 seconds** on the settled result frame and cut. Zero outro bumper, zero fade-out, zero verbal CTA.
- **Where any CTA goes:** Put product links, trial prompts, or *"Try CinderQuery"* asks in the **post caption/description**, not in the final seconds of video where closing cues trigger early swipe-offs.

---

**Pre-export check:** Once edited, inspect the final 1080×1920 file inside a mobile preview overlay muted from `0:00–0:03` to confirm no filter name, error count, or mouth is clipped by the top 15%, right 20%, or bottom 35% bands and every table cell you kept is readable at arm's length without pinching to zoom.
