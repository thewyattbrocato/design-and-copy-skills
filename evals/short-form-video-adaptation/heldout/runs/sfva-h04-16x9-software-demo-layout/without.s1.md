This plan adapts one 35-second CinderQuery moment into a **1080 × 1920 (9:16)** vertical cut built to survive phone-screen scaling, compression, and platform overlays.

> **Source check before editing:** Verify two things in the raw file: (a) **resolution** (4K handles tight crops cleanly; 1080p degrades fast when zoomed past ~1.5×), and (b) **audio/webcam tracks** (separate ISO webcam vs. flattened single MP4).

---

## 1. Reframing the Dense 16:9 UI for Phone Legibility

Fitting a 1920 × 1080 screen across a 1080 px-wide vertical canvas scales the UI to **0.56×**, turning 12 px table text into ~6.8 px—unreadable at arm's length after feed compression. **Never show the sidebar, 12-column table, and trace inspector at the same time.**

### Split the desktop UI into three cropped "plates"
Show one active region per beat inside a single rounded UI card (`24–32 px` corner radius, subtle 1 px border) over a calm, dark, low-contrast backdrop matching CinderQuery's chrome (or a heavily blurred, 15% opacity copy of the screen—never bare black bars).

| Plate | Crop Target | What Stays | What Gets Cropped Out |
| :--- | :--- | :--- | :--- |
| **A. Volume Proof** | Top result count + upper-left rows of the table | Error count badge (`40,000`) + **2–3 columns max** (e.g., `Severity`, `Service`, `Message`) | Remaining 9–10 columns, sidebar, trace drawer, browser chrome |
| **B. Filter Controls** | Left filter sidebar only | The exact **2 controls** clicked + surrounding label for context | Empty lower sidebar, table body, trace drawer |
| **C. Result & Trace** | Filtered header + right slide-out trace inspector | Filtered count drop, `checkout` service row, then the single failing trace/root-cause line | Unrelated trace metadata, sibling rows, sidebar |

### Legibility & motion rules
- **Text floor:** Aim for **≥ 26–30 px rendered height** for UI labels/values that viewers are meant to read on the 1080 × 1920 canvas.
- **If source is 4K (3840 × 2160):** Crop down to ~960–1150 px wide of source UI per plate for crisp, sharp magnification.
- **If source is 1080p (1920 × 1080):** Avoid zooming tighter than ~1.35–1.5× (~720–800 px source width) or feed re-encoding will smear the text. If it gets soft, spend 5 minutes doing a **UI-only re-capture** at 150–200% browser zoom with non-essential columns hidden, then lay it over the original engineer voiceover.
- **Guide the eye on every click:** Dim everything outside the target control with a **35–45% dark scrim**, add an **animated click ring** (desktop arrow cursors disappear on mobile), and apply a fast `1.08×` micro-zoom pulse on the click frame.
- **Transitions:** Use **hard cuts** or **0.25–0.35s eased pans** between plates—never slow drifting across empty whitespace.
- **Pull-out chip for dense values:** If a key figure (e.g., exact error string or `40,000` count) is still tight inside a table cell, briefly float a clean, high-contrast callout pill duplicating that **exact** on-screen value directly beside/above the UI band.

---

## 2. The 0–3 Second Opening (Sound-Off Ready)

Skip logos, fade-ins, and greetings. Frame `0.0s` must explain the stakes and promise with the phone muted.

- **Visual (Frame 0, `0.0–3.0s`):** Open *in medias res* on **Plate A**—tight crop on the `40,000` error count and scrolling wall of error rows. No wide establishing shot.
- **On-screen text (`0.0–3.0s`, snap on frame 1—no typewriter animation):**
  - Line 1 (white, bold sans, ~80–90 px): **`40,000 errors.`**
  - Line 2 (high-contrast accent pill/bar): **`1 broken service.`**
  *(5 words. Reads in under 1 second.)*
- **Spoken hook (`0.0–3.0s`, trimmed to start on frame 1, zero dead air):**
  > *"Forty thousand error logs. Two clicks to find checkout."*
  *(9 words — ~2.6–2.9s at a brisk, natural pace. Notice the complementarity: on-screen text anchors **scale + outcome**; voiceover adds **action + target service** rather than repeating the headline verbatim.)*
- **Caption rule:** Hold auto/burned-in spoken subtitles until **`t = 3.0s`** so they don't compete with the opening headline.

**Sound-off pass check:** Mute audio and freeze at `t = 0.5s`. A scrolling viewer should immediately read (1) massive error flood (`40,000`), (2) one broken service outcome, and (3) a real log UI directly underneath.

---

## 3. Exact Placement vs. Mobile Feed Overlays (`1080 × 1920`)

These conservative coordinates clear TikTok, Instagram Reels, YouTube Shorts, and LinkedIn vertical UI simultaneously.

```text
y = 0    ┌──────────────────────────────────────────┐
         │  TOP UNSAFE ZONE (0–250 px)              │  Status bar, notch, back/search, tabs
y = 250  ├──────────────────────────────────────────┤
         │  [ZONE 1: Hook / Step Pill / Wordmark]   │  y: 265–425   | x: 70–1010
y = 435  ├──────────────────────────────────────────┤
         │  ┌────────────────────────────────────┐  │
         │  │                                    │  │  UI proof card centered:
         │  │   [ZONE 2: Primary UI Proof]       │  │  y: 440–1095  | x: 60–1020
         │  │                                 ██ │  │  (Keep text/clicks left of x=890
         │  │                                 ██ │  │   below y=820 to clear the rail)
y = 1095 │  └────────────────────────────────────┘  │  ██ Right rail (~x: 890–1080,
         │                                    ██    │     avatar/like/comment/share)
y = 1125 │  ┌───────────┐  ┌───────────────┐  ██    │  [ZONE 3: Presenter + Captions]
         │  │ Presenter │  │ Captions (2L) │  ██    │  Presenter: y: 1130–1440 | x: 70–410
         │  │ (ISO only)│  │               │  ██    │  Captions:  y: 1160–1420 | x: 435–890
y = 1480 ├──────────────────────────────────────────┤
         │  BOTTOM UNSAFE ZONE (1480–1920 px)       │  Handle, caption lines, audio ticker,
         │  (Clear up to y=1420 for paid ad CTAs)   │  scrubber, CTA button bar
y = 1920 └──────────────────────────────────────────┘
```

### Handling the engineer's bottom-right webcam bubble
The original bottom-right bubble sits **directly under the right engagement rail and bottom caption chrome**. Do not leave it there.

- **Option A — You have a separate/ISO webcam track (≥ 720p):** Remove it from the desktop corner and re-composite it tight (head and shoulders) inside **Zone 3 Left (`x: 70–410, y: 1130–1440`)** as a crisp rounded card. Place **2-line max left-aligned captions** (`52–56 px`, high-contrast dark box or pill) beside it at **`x: 435–890`**.
- **Option B — The webcam is baked into a single flattened MP4 (~200–250 px wide):** **Crop it out completely.** Scaling up a tiny corner bubble looks pixelated and distracts from the UI proof. Instead:
  - Expand **Zone 2** down slightly (`y: 440–1180`, still keeping interactive targets left of `x = 890` below `y = 820`).
  - Run **voiceover-only** with burned-in captions at **`x: 80–890, y: 1210–1430`**.
  - Only add a face back if you record a fresh 2–3 second vertical phone shot for the intro or close.

---

## 4. What to Cut from the 2-Minute Walkthrough (~85s Removed)

Cut ~70% of the recording so the first click lands by **second 7**.

### Cut list
1. **Intro & framing (~15–20s):** "Hey everyone…", product overview, dashboard tour, logo reveal.
2. **Pre-filter navigation:** Logging in, switching environments, picking the time window, opening the Logs tab, resizing panes.
3. **Unused UI tour:** Explaining the other 9–10 table columns, unused sidebar facets, host/pod metadata, or keyboard shortcuts.
4. **Dead time & loading:** Every pause `> 0.25s`, filler words ("um", "so basically"), meandering mouse travel, and API spinner frames `> 0.3s` (jump-cut directly to the populated result).
5. **Deep-dive tangents:** Query syntax, indexing architecture, alert routing, Slack integrations, or pricing—save each for a separate clip.
6. **Extra verification:** Scrolling through duplicate errors or opening multiple traces. One clear trace wins.
7. **Slow goodbye:** "Hopefully that was helpful, let me know in the comments if…"

> **Honesty check on "two clicks":** If the raw demo actually required extra clicks (e.g., an **Apply** button or a 3rd filter), don't silently edit them out while keeping the "two clicks" claim. Count the **filtering clicks** accurately, and clearly show opening the trace inspector as the inspection/reveal step—or update the copy to match the real click count.

### 35-second beat sheet

| Time | Duration | Visual Plate | On-Screen Banner (Zone 1) | Purpose / Audio Focus |
| :--- | :---: | :--- | :--- | :--- |
| **0:00–0:03** | 3s | Plate A (tight `40,000` error wall) | `40,000 errors.` / `1 broken service.` | Sound-off hook + 9-word spoken opener |
| **0:03–0:07** | 4s | Plate A (fast scroll of 3 columns) | *(none — captions start at 3.0s)* | Prove manual eyeballing fails in noisy logs |
| **0:07–0:14** | 7s | Plate B (sidebar → Filter 1 + scrim/ring) | `CLICK 1 / 2` | Execute Click 1; cut spinner straight to reduced count |
| **0:14–0:21** | 7s | Plate B → Plate A (Filter 2 → filtered header) | `CLICK 2 / 2` | Execute Click 2; **hold ~2s** on `40,000 → [final count]` showing the failing `checkout` service |
| **0:21–0:31** | 10s | Plate C (trace inspector, root-cause line highlighted) | `ROOT CAUSE` | Reveal failing trace; **hold 2.5–3s** steady so viewers can read the exact error line |
| **0:31–0:35** | 4s | Plate C held (slightly dimmed if needed) | Single CTA + `CinderQuery` wordmark | Clean close (below) |

---

## 5. How to End Cleanly (`0:31–0:35`)

Avoid static black-slate logo outros and multi-ask sign-offs ("like, follow, share, and visit our site")—both trigger immediate swipe-away and hurt completion rate.

- **Keep the proof on screen:** Hold the resolved **Plate C** trace inspector view through `0:35` rather than cutting to a blank slide.
- **Show one clear action + brand attribution in Zone 1 (`y: 265–425 px`):** Place a compact `CinderQuery` wordmark paired with **one** 3–5 word CTA tailored to the platform:
  - **LinkedIn / Instagram Reels:** `Full 2-min demo in comments` (keeps traffic clear of broken in-video links).
  - **YouTube Shorts / TikTok:** `Watch full trace → pinned comment` (or bio / related video link).
- **Close on a tight, declarative line (no trailing silence > 0.15s, no upward inflection):**
  - *Conversion focus:* `"Full two-minute trace is linked below."`
  - *Retention / loop focus:* Cut the final word cleanly with no fade-out so `"Two clicks. Root cause found—zero guessing."` snaps seamlessly back to Frame 0 (`40,000 errors.`).

---

## Pre-Export QA (2 Minutes)
1. **Arm's-length phone test:** Export and watch on a real phone at normal brightness—confirm you can read the `40,000` badge, both filter names, and the root-cause trace line without pinching or squinting.
2. **Muted first-3-seconds test:** Confirm a teammate who hasn't seen the app understands the premise from Frame 0 alone.
3. **Overlay screenshot check:** Drop screenshots of TikTok/Reels/Shorts/LinkedIn UI chrome at 50% opacity over your timeline to verify zero text, click rings, or presenter chin overlap.
