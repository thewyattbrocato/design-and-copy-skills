### Core Principle: Sequential Zone Reframing (Not Shrinking the Desktop)
Shrinking the full 16:9 desktop screen into a 9:16 frame (`1080×608 px`) makes a 12-column log table unreadable on a phone. Build on a **`1080×1920` (9:16)** canvas over a dark matte backdrop (`#0B0D12` or a softly blurred, dimmed copy of the UI) and treat the crop window like a moving camera showing **one UI zone per beat**.

*(If the source is only 1080p—not 4K—or the webcam bubble is baked into the recording over the trace inspector, see the re-capture fallback in Section 1.)*

---

### 1. Reframing the Dense 16:9 UI for Phone Legibility

Use a single rounded UI proof card (`16–24 px` corner radius, subtle border) positioned in the middle band (`y: 430–1160 px`, `730 px` tall). Never show all 12 columns, the sidebar, and the inspector at the same time.

- **Prune the 12-column table to 3–4 columns by cropping/stitching:** Keep only the columns that distinguish the failing checkout bug from noise (typically `Level`, `Service`, and `Error Message`—plus `Timestamp` only if it proves recency). If those columns sit far apart horizontally, place the left anchor column beside the high-signal columns using a **two-slice horizontal split-strip** separated by a subtle hairline divider (keep every original value intact).
- **Target readable phone scale:** Show **4–6 log rows max** per table frame so body text lands around **`34–42 px` tall on the `1080×1920` canvas** (roughly readable at arm's length without pinching).
- **Choreograph 4 focused crops** (use smooth `0.25–0.35s` ease-out moves, no whip-pans):
  1. **Noise / scale crop:** Zoom onto the `40,000` total-count badge plus 4–6 red error rows (high-signal columns only).
  2. **Left filter sidebar — Click 1:** Smooth pan left so filter labels, checkboxes, and counts fill the card. Dim inactive filters to ~40% opacity (spotlight mask), add a **`1.1×` micro-push**, and overlay a clean **click ring pulse** (+ soft subtle click SFX) because native desktop cursors vanish on mobile. Then briefly pan right (`1.5–2s`) to show the **actual intermediate count drop** so cause-and-effect reads visually.
  3. **Left filter sidebar — Click 2:** Pan back left for the second click (narrowing to checkout), repeat the spotlight + click ring, then pan to the **filtered table** collapsing down to the failing checkout rows. Hold `1.5–2s` so the viewer registers the calm result.
  4. **Right trace inspector — proof:** Hard-cut or slide straight to the **top/root-cause area of the trace inspector**, centering its text inside the horizontal safe zone (`x: 60–920 px`) rather than pinned to the right edge. Spotlight the single failing span/error line; dim surrounding metadata.
- **Resolution & baked-in webcam bubble check (before editing):**
  - **4K source (`3840×2160`):** Cleanly handles ~250–300% zoom onto a `1080 px` card.
  - **1080p source (`1920×1080`):** Text goes soft past ~180–200% zoom. If tiny log text blurs—or if a **baked-in bottom-right webcam bubble** covers the failing trace line—do a **60-second clean re-capture** of just this 35s action at `150–175%` browser zoom (`Cmd +`) with the bubble off and a larger OS cursor, rather than stacking sharpening filters or ugly blur patches.

---

### 2. The 0–3 Second Opening (Sound-Off Test)

Open mid-motion on the **problem + scale**, never on a logo card or a talking-head preamble.

- **Visual frame (`0.0–3.0s`):** Start immediately on the zoomed UI proof card showing a wall of red `ERROR` rows scrolling/flashing behind the **`40,000`** count badge. At `0.2–0.4s`, dim the outer rows slightly and pulse a clean outline around the `40,000` counter so the eye locks instantly.
- **Spoken hook (`0.0–2.8s`, ~11 words):**
  - *"40,000 errors firing at once. Two clicks finds what broke checkout."*
  - *(If the original 2-minute audio opens with throat-clearing, cut to the punchiest existing line or record a single 3-second voiceover pickup—don't keep a weak opener to save 3 seconds.)*
- **On-screen headline (`y: 250–400 px`, `64–72 px` bold sans-serif, high-contrast pill):**
  - **`40,000 error logs → 1 bug`**
  - At `1.3s`, reveal a smaller secondary pill directly beneath: **`Found in 2 clicks`**
  - Keep it **complementary** (scannable promise, not a verbatim repeat of the spoken line). Use color accent sparingly (amber/red only on `40,000`; white/neutral or green on `1 bug`).
- **Sound-off check:** Mute the timeline and play `0.0–3.0s`. Without audio, a viewer immediately grasps (1) the scale of the mess (`40,000`), (2) what's at stake (`1 bug` / error wall), and (3) the promise (`2 clicks`).

---

### 3. Exact Placement vs. Mobile Feed Overlays (`1080×1920`)

Design to the strictest universal intersection of TikTok, Instagram Reels, YouTube Shorts, and LinkedIn vertical:

| Vertical / Horizontal Zone | Pixel Band (`1080×1920`) | Purpose & Rules |
| --- | --- | --- |
| **Top overlay dead zone** | `y: 0–220 px` | Empty dark matte backdrop only (clears status bar, tabs, search/camera icons). |
| **Headline / step text** | `y: 250–400 px`, `x: 60–920 px` | Opening hook headline (`0–3s`), then short live step pills (`Click 1: [filter]`, `Click 2: checkout`, `Root cause`), max 3–6 words. |
| **UI proof window** | `y: 430–1160 px` (`730 px` tall) | Card edge may span `x: 32–1048 px`, **but keep all readable values, counts, click targets, and error lines inside `x: 60–920 px`**. |
| **Presenter + subtitles** | `y: 1190–1470 px` | See presenter rule below. Subtitles at `y: 1230–1430 px`, `42–48 px` bold, max 2 short lines (3–5 words/line). **Turn off platform auto-captions** so they don't collide with burned-in text. |
| **Bottom overlay dead zone** | `y: 1500–1920 px` (`420 px` clear) | Empty dark backdrop only (clears handle, caption, audio ticker, scrub bar). **If running paid ads, keep `y: 1440–1920 px` (`480 px`) clear** and shift the presenter/caption block up `~60 px`. |
| **Right icon rail dead zone** | `x: 920–1080 px` (esp. `y: 850–1600 px`) | Clears Like / Comment / Share / Bookmark icons. **Critical for the right-side trace inspector:** shift its frame left so text never sits behind the icon rail. |

**Handling the small bottom-right presenter bubble:**
- **If on a separate high-res webcam track:** Extract the engineer into a crisp **`250×250 px` circle/rounded card** anchored **bottom-left** at **`x: 60–310 px, y: 1190–1440 px`** (completely clear of the right icon rail). Place burned-in subtitles beside it at **`x: 335–900 px`**.
- **If baked in and low-res (e.g., ~200 px inside a 1080p capture):** Don't blow it up into a blurry face. Keep it capped at **`180–220 px`** in that same bottom-left anchor (`x: 60–280 px`), **or hide it during the dense table/filter/trace beats** (`3–31s`) and show full-width subtitles (`x: 60–900 px`) so the UI owns the screen. Only show the presenter on the hook/outro if the crop is sharp.

---

### 4. What to Cut from the 2-Minute Walkthrough (~85s Cut → ~35s Keep)

- **Cold-start preamble & app tour (`~10–20s`):** "Hey guys," login screens, explaining what CinderQuery is, reading top navigation, "Over here on the left we have…"
- **Column-by-column walkthrough (`~15–20s`):** Naming irrelevant table columns (`pod`, `region`, `env`, `host`, etc.), casually scrolling healthy/unrelated log noise, touring sidebar filters you don't click.
- **Wrong turns & trial-and-error (`~10–15s`):** Any mistyped search, cleared filter, unused date-range toggle, or exploratory hover. Keep **only the two winning clicks**.
- **Idle cursor wandering & speech filler (`~10–15s`):** Circular mouse waving while explaining, "um / so basically / like I mentioned," and breathing gaps (tighten to `0.1–0.15s` with J/L-cuts). *Honesty note:* don't silently jump-cut away real query loading time if doing so fakes instant speed—cut idle *presenter pauses*, and if filtering takes a noticeable second or two, leave it visible or label it sped up.
- **Deep trace meandering (`~15–25s`):** Expanding nested child spans, reading full JSON payloads, scrolling metadata headers, or inspecting unrelated downstream services. Keep **one** unmistakable root-cause error line.
- **Outro recap & housekeeping (`~10–15s`):** Re-explaining the two clicks you just showed, roadmap mentions, and "don't forget to like and subscribe."

---

### 5. Clean 35-Second Timeline & Ending

| Time | Visual (UI Card) | Step Text (`y: 250–400`) | Audio / Focus |
| --- | --- | --- | --- |
| `0.0–3.0s` | Red error rows + pulsing `40,000` count | `40,000 error logs → 1 bug` / `Found in 2 clicks` | Spoken hook (11 words) |
| `3.0–6.0s` | Brief scroll/hold on dense 3–4 column slice | `Unfiltered error noise` | Frame the chaos briefly |
| `6.0–13.5s` | Pan to sidebar → Click 1 pulse → pan to count drop | `Click 1: [actual filter name]` | State why this cuts the noise |
| `13.5–22.0s` | Pan to sidebar → Click 2 pulse → table collapses | `Click 2: checkout service` | Show rows drop to failing service |
| `22.0–31.0s` | Trace inspector centered (`x: 60–920`), spotlight failing line | `Root cause isolated` | Call out the exact error in 1 sentence |
| `31.0–35.0s` | **Hold** the clean single failing span (`31–33.5s`) → tight ending | `1 failing service. 2 clicks.` | Punchy close + single CTA pill or loop |

**How to end cleanly (`31.0–35.0s`):**
- **End on visual relief:** Hold the calm, isolated checkout error line—the direct visual opposite of the red chaos at `0.0s`.
- **Keep the spoken line platform-agnostic (1 short line, ~7 words):** *"Two clicks. From 40,000 errors straight to the bug."* (Avoid speaking "link in bio" if cross-posting to LinkedIn or YouTube Shorts.)
- **Pick ONE close—never stack CTAs:**
  - *Best for reach/replay (organic):* Hard-cut cleanly right after the last syllable—no fade to black, no 3-second logo sting, no mouse moving to the recorder's Stop button. Cutting from the single calm bug straight back to the red wall at `0.0s` creates a crisp loop.
  - *Best for traffic:* Flash one tiny pill (`y: 1380–1450 px`, above the bottom dead zone) during the final `2.0s` only, swapped per platform (e.g., `Full walkthrough → link below` / `Try CinderQuery → link in bio`).

---

### Quick Pre-Export QA
1. **Export:** `1080×1920`, H.264 MP4, match source fps (30 or 60 fps), **15–20 Mbps VBR** (prevents mobile compression from smearing thin monospace log text).
2. **Muted phone test:** Play the export on an actual phone at arm's length on mute—can you read `40,000`, both filter labels, the failing service name, and the root-cause error line without pinching?
3. **Platform overlay test:** Drop semi-transparent Reels/TikTok/Shorts UI template overlays on top during export review to verify nothing sits behind the top header, bottom caption block, or right icon rail.
