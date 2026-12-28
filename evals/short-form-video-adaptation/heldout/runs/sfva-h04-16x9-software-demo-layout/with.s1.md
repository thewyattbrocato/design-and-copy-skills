*Assumes a single cross-platform 1080×1920 portrait export for TikTok, Reels, Shorts, and LinkedIn vertical feeds, using only facts in the brief (bracketed placeholders mark details to pull verbatim from the raw recording).*

**Single-idea target & budget:** One 35-second clip proving one claim—filtering `40,000` noisy error logs down to the single failing checkout service in two clicks. At a natural conversational pace with reading beats around both clicks, keep spoken dialogue to **~65–85 words**. Treat this as a high-trust engineering/B2B clip: skip clickbait banners, rapid 1-second jump cuts, whoosh SFX, synthetic voiceover, and stalling teasers.

---

### 1. Reframing the 16:9 Desktop UI for Phone Legibility

A naive center crop slices off the **left filter sidebar** (where both clicks happen), the **right trace inspector** (where the proof lands), and the **bottom-right webcam bubble** (which drops straight behind feed overlays). Shrinking/letterboxing the full 12-column monitor makes every label unreadable on a phone.

**Primary layout: zoomed single-state crop + smooth animated pan** (track one control → state change → proof at a time, showing only 2–3 legible columns per frame instead of all 12):

| Clip window | Camera crop on 16:9 source | What stays legible |
|---|---|---|
| **0:00–0:03** | Table header + top rows (`40,000` counter + 2–3 key columns: `[timestamp / severity / service]`) | Wall of noisy errors + live count; sidebar and trace pane cropped out |
| **0:03–0:11** | Smooth pan/zoom to **left filter sidebar** | Cursor executes **`[click 1: exact filter label & value]`**; keep cursor movement natural and show `[intermediate log count]` updating |
| **0:11–0:19** | Hold sidebar for **`[click 2: exact filter label & value]`**, then track right to the filtered table | Table visibly collapses to the single failing checkout service (`[2–3 key columns: service / status / error message]`) |
| **0:19–0:32** | Clean cut or smooth pan into the **right slide-out trace inspector** | **`[proof shot: exact failing span / root-cause line inside checkout trace]`**, held steady—no frantic scrolling |
| **0:32–0:35** | Tight settle hold on the isolated checkout failure + count delta (`40,000` → `[final count from recording]`) | Proof reads cleanly before the cut; no outro card |

**Resolution & webcam rule:**
- Check source resolution before zooming. If the 16:9 capture is only 1080p, deep-zooming micro-text or the tiny bottom-right webcam bubble will blur. Either re-record the 35-second flow at higher DPI / ~150–175% browser zoom or rebuild crisp cropped UI captures—never ship blurry upscaled text.
- If the bottom-right webcam bubble is baked into the same layer as the UI or looks soft when enlarged, **hide/crop it out** and let the engineer's voice carry the UI. Keep a zoomed split-stack (see Section 3) *only* if the webcam is a separate high-res source layer.
- Use subtle spotlighting (slight dim on inactive rows) and natural cursor speed—skip garish neon rings.

---

### 2. The 0–3 Second Opening (Non-Redundant Triad + Sound-Off Test)

| Channel | Job in seconds 0–3 | Concrete plan |
|---|---|---|
| **Visual (Frame 1)** | Immediate action & proof (no logo fade, black frame, or breath) | Open mid-action at `0:00` on the crowded error rows with the `40,000` count legible and the cursor **already moving toward the left filter sidebar**. Keep any clean native mouse-click/key cue from the recording slightly lifted at frame 1 for sound-on viewers. |
| **Spoken hook** | Natural cadence, instant stakes (8–15 words; no greeting) | Trim forward to the engineer's first self-contained line naming the problem—never open on *"And then you..."* or *"Hey guys, today..."*. Draft template *(only if matching what is said, or record one honest 1-line take—never splice unrecorded words)*: **`"Forty thousand error logs, and the checkout outage is hiding under all of them."`** |
| **On-screen hook** | 3–6 words framing the premise (**never** repeating the spoken line verbatim) | **`40,000 logs. Two clicks.`** *(Alt: `Isolate one failing checkout service`)* — high-contrast white text on a dark translucent backing pill so it reads in under half a second over moving rows. |

**2-second sound-off test:** With audio muted, a scroller sees (1) dense error rows + visible `40,000` count, (2) a cursor already moving to filter, and (3) a 4-word safe-zone pill promising a two-click collapse to the failing checkout service.

**Honesty check:** If the two clicks depend on a pre-configured time window, saved query, or pre-indexed service tag already applied before frame 1, keep that caveat visible in a tiny label (e.g., `[caveat: exact pre-set window/tag if applicable]`) rather than implying cold-start filtering.

---

### 3. Placement Relative to Mobile Feed Overlays (1080×1920)

Use a shared cross-platform safe box so one export clears tabs, action rails, handles, expandable captions, and scrub bars across feeds:

- **Top margin clear:** `15%` (`y: 0–288 px`) — status bar, tabs, search icon
- **Bottom margin clear:** `35%` (`y: 1248–1920 px`) — handle, caption text, audio bar, scrubber
- **Left margin clear:** `10%` (`x: 0–108 px`) — edge/curved-screen clearance
- **Right margin clear:** `20%` (`x: 864–1080 px`) — like/comment/bookmark/share icon stack
- **Safe usable box:** **`756 × 960 px`** (`x: 108–864`, `y: 288–1248`)

```text
+-----------------------------------+  y = 0 px
|  TOP 15% CLEAR (tabs / search)    |
+-----+-----------------------+-----+  y = 288 px
|     |  [Hook / Step Pill]   |     |  y = 320–420 px
|     |                       |  R  |
|  L  |  Primary Zoomed UI    |  I  |  y = 440–1130 px (UI-only layout)
| 10% |  (sidebar / table /   |  G  |  (Split-stack alt: cam 288–620,
|     |   trace inspector)    |  H  |   zoomed UI 635–1130 px)
|     |                       |  T  |
|     |  [Spoken captions]    | 20% |  y = 1140–1235 px
+-----+-----------------------+-----+  y = 1248 px
|  BOTTOM 35% CLEAR                 |
|  (handle / description / scrubber)|  (DO NOT put webcam bubble here)
+-----------------------------------+  y = 1920 px
x=0  108                     864   1080
```

- **Opening hook pill (`0:00–0:03`):** `x: 120–840 px`, `y: 320–430 px`. Swap out or fade cleanly at `0:03` into a small subtle step pill (`Click 1` → `Click 2` → `Trace`) in `y: 320–390 px` only while panning between panels.
- **UI proof (Option A — recommended, UI-only crop):** All readable controls, log counts, rows, and trace lines live strictly inside **`x: 108–864 px`, `y: 440–1130 px`**. Outer frame margins can carry heavily darkened/blurred ambient UI fill purely for continuity—never put readable text, buttons, or counts there.
- **Presenter (Option B — only if webcam is a separate high-res layer):** Relocate **out of the bottom-right corner** into a **top/bottom split-stack** inside the safe box: head-and-shoulders crop at **`y: 288–620 px`** (eyes around `y: 400 px`), zoomed UI proof directly below at **`y: 635–1130 px`** (still well above `y: 1248 px`). Do not shrink the UI below legibility just to keep the presenter visible; if forced to choose, keep Option A and drop in an understated `[Name, role]` tag under the hook pill for `2s`.
- **Spoken captions:** Leave **`y: 1140–1235 px`** clear of active clicked UI rows so subtitles added in your captioning workflow never cover the log counter or root-cause trace line.

---

### 4. What to Cut from the 2-Minute Walkthrough

Cut explicitly (and leave out so nobody restores them in review):

- **Opening preamble & logo bumper:** Greetings, CinderQuery pitch, dashboard tour, or silent 1–2s lead-in before movement — causes immediate 0–3s swipe-offs.
- **Setup, ingestion, and schema context:** How logs shipped into CinderQuery or adjusting time-range pickers *(keep only a tiny caveat label if pre-filtering affects accuracy of the "two clicks" claim)*.
- **Extra facets, typos, and detours:** Hovering unrelated filters, accidental mis-clicks, or branching searches — breaks the two-click promise.
- **The other 9–10 log columns:** Horizontal panning across low-value columns creates unreadable blur and hides the single failing checkout service.
- **Downstream workflows:** Alert rules, Slack/PagerDuty integration, saving views, permissions, sharing links — **split each into its own standalone 20–40s short** rather than crowding this clip.
- **Mid-thought bridges & dead air:** *"So as we saw earlier..."*, *"um"*, page-load waits, and long silences. Trim to crisp `~0.3–0.5s` breaths around the two clicks; if the 35-second span starts on an orphaned pronoun, trim forward to the first self-contained sentence or rely on the `40,000 logs. Two clicks.` visual card. **Never** trim a qualifier that changes whether the result is true.
- **Closing sign-off & end card:** *"Thanks for watching, subscribe, check our docs"* and animated outro bumpers.

---

### 5. How to End Cleanly

- **End directly on the payoff (no forced loop):** Hold the steady zoomed **trace inspector** showing `[proof shot: single failing checkout service root-cause line]` as the final spoken line lands *(draft template matching the flow: `"Two clicks—from forty thousand errors to the checkout root cause."` — keep only if spoken or re-recorded cleanly)*.
- **Settle duration:** Hold **`0.3–0.5s`** after the final spoken word (extend to **`~1.0s`** only if a muted viewer needs one extra beat to finish reading the trace line). Cut cleanly—no fade-to-black.
- **Skip verbal CTAs and loops:** Closing cues (*"follow for part two"*, *"link in bio"*) trigger instant swipe-offs, and gimmicky sentence loops feel forced on a B2B engineering proof clip.
