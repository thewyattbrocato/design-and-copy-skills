*Assumptions: adult engineering audience, Latin script, 1920×1080 (16:9) desktop/laptop viewing and 1080×1920 (9:16) phone-distance viewing, sound-off capable for 9:16 Shorts, `prefers-reduced-motion` / calm-cut fallback supported.*

---

## 1. Single-Source System Architecture

Author **one set of copy and timing** per clip using four fixed text roles, then bind those roles to format-specific safe zones and scale tokens rather than shrinking 16:9 layouts into 9:16:

1. **Title Card** (optional Kicker + Headline) — establishes the clip hook or topic.
2. **Speaker Lower Third** (Name + Role/Org) — identifies the speaker once on camera.
3. **Sparse Emphasis Callout** (optional, 1–4 words or a key figure) — marks a genuine topic turn; never runs with a title card or lower third.
4. **Calm Captions** (speech track) — toggleable WebVTT/SRT on 16:9 platforms; burned into the bottom-safe lane on 9:16 Shorts.

To avoid per-format rewrites, author copy once to the **9:16 character caps** below; it will automatically fit 16:9 with zero reflow issues.

---

## 2. Placement Zones & Safe Margins

| Zone / Metric | 16:9 Widescreen (`1920×1080`) | 9:16 Vertical Short (`1080×1920`) | What It Clears |
|---|---|---|---|
| **Horizontal safe margins** | `8%` left / `8%` right (`154 px` each; usable width `1612 px`) | `8%` left (`86 px`) / **`18%` right (`194 px`)** (usable width `800 px`) | Broadcast title-safe (16:9); vertical like/comment/share action rail (9:16) |
| **Vertical safe margins** | `8%` top (`86 px`) / `10%` bottom (`108 px`) | **`16%` top (`307 px`)** / **`28%` bottom (`538 px`)** | Player scrub bar (16:9); top search/header & bottom handle/description/nav chrome (9:16) |
| **Title card zone** | Center-aligned or left-aligned inside `x: 154–1766 px`, vertically centered (`y: 360–720 px`) | Left-aligned or centered inside `x: 86–886 px`, upper-middle band (`y: 520–1080 px`) | Keeps title clear of bottom caption lane and speaker's face |
| **Caption lane** | Bottom-center, bottom edge at `10%` (`y_bottom = 972 px`, band ~`y: 860–972 px`) | Bottom-center/left within usable width, bottom edge at **`28%`** (`y_bottom = 1382 px`, band ~`y: 1220–1382 px`) | Scrub bar (16:9); Shorts/Reels description & audio ticker (9:16) |
| **Speaker lower-third zone** | Bottom-left (`x: 154 px`, `y_bottom = 972 px` when CC is off/toggleable; **`y_bottom = 828 px`** if captions are burned in) | **Stacked above caption lane** (`x: 86 px`, `y_bottom = 1180 px`, ≥`40 px` gap above 2-line captions) — **or** pinned **upper-left** (`x: 86 px`, `y_top = 307 px`) | Prevents any collision with captions or right-side action buttons |

---

## 3. Sizing, Weights & Line Limits

9:16 type is sized **~35–45% larger relative to frame width** than a scaled-down 16:9 frame so it remains legible at phone viewing distance. Shorten lines instead of shrinking font size.

| Role | 16:9 Size (`1920×1080`) | 9:16 Size (`1080×1920`) | Weight & Line-Height | Line Cap | Single-Source Copy Cap (fits both) |
|---|---|---|---|---|---|
| **Title Kicker** (optional) | `26 px` | `30 px` | `600`, `1.2` | 1 line | ≤ `24` chars (e.g., `Q4 ENGINEERING TALK`) |
| **Title Headline** | `76–84 px` | `58–66 px` | `700`, `1.18–1.22` | Max 2 lines | `3–7` words; ≤ `42` chars total (`18–24` chars/line in 9:16) |
| **Lower Third — Name** | `42–46 px` | `44–48 px` | `700`, `1.20` | 1 line | ≤ `26` chars |
| **Lower Third — Role / Org** | `26–30 px` | `28–32 px` | `500–600`, `1.25` | 1 line | ≤ `30` chars (e.g., `Staff Eng, Core Storage`) |
| **Calm Captions** | `40–44 px` | `42–46 px` | `600`, `1.25` | Max 2 lines | `37–42` chars/line (16:9); `24–32` chars/line (9:16) |

**Typography & mask safeguards:**
- **No thin weights (`100–300`)** on over-footage text; video compression and motion blur chew up hairlines.
- **Descender & diacritic clearance:** Keep `line-height ≥ 1.18` and pad every reveal mask (`+0.12em` top, `+0.22em` bottom) so `g, j, p, q, y` and accented capitals never clip.
- **Line breaks:** Break at phrase boundaries (keep names, numbers + units, and articles + nouns together). Avoid single-word orphans.
- **Numerals:** Enable `tabular-nums` on any metrics, latencies, dates, or version numbers.

---

## 4. Entrance, Hold & Exit Timing

**Core rule:** Never include entrance or exit animations in reading time. Calculate characters per second (CPS) and words per minute (WPM) on **clean hold only**:

```text
total_duration = enter + clean_hold + exit
CPS = characters_including_spaces / clean_hold_seconds
WPM = (word_count / clean_hold_seconds) * 60
```

| Component | Split Unit & Motion | Enter | Clean Hold | Exit | Total & Speed Target |
|---|---|---|---|---|---|
| **Title Card** | Whole block or 2-line stagger (`+0.08 s` on line 2). Masked rise (`0.4em` / ~`20 px`) + opacity `0→1`, ease-out. | `0.30 s` (`0.38 s` if 2-line stagger) | **Target `10–15 CPS`** (`100–140 WPM`); add `+20–40%` for jargon/sound-off. Floor: `2.0 s` (hard min `0.83 s`). | `0.20 s` (fade or quick slide-out) | Typically `2.8–4.0 s` |
| **Speaker Lower Third** | Whole block or 2-line stagger (`+0.08 s` on Role). Plate wipe/fade + `12–16 px` rise. | `0.30 s` (`0.38 s` if staggered) | **`3.20–4.20 s`** (names & roles are unpredictable: **target `8–12 CPS`** + `0.5–1.0 s` buffer). | `0.25 s` | **`3.75–4.85 s`** (never flash for `1.5 s`) |
| **Calm Captions** | Whole cue swap (no slide/bounce). | `0.00 s` | **Target `15–17 CPS`** (max `20 CPS`). Min `0.83 s`, max `7.0 s`. | `0.00 s` (`0.08–0.12 s` gap between speaker turns) | Synced to speech |

**Worked timing examples:**
- **Title Card:** `"Zero-downtime Postgres upgrades"` (`31` chars, `3` words)
  - `0.30 s` enter + **`2.80 s` clean hold** (`11.1 CPS`, `64 WPM`) + `0.20 s` exit = **`3.30 s` total**.
- **Lower Third:** `"Priya Ramanathan"` + `"Staff Eng, Core Storage"` (`39` chars total)
  - `0.30 s` enter + **`3.80 s` clean hold** (`10.3 CPS`) + `0.25 s` exit = **`4.35 s` total**.

**Motion discipline & accessibility:**
- Animate **1–2 properties max** (transform + opacity, or clip-path + transform). No bounce, spin, blur, or tracking sweeps; never character-split.
- **Reduced motion / calm fallback:** Strip slides, staggers, and clip wipes; use an instant cut or calm `0.15 s` opacity fade while keeping identical clean-hold durations and backing plates.
- **No blank `t=0`:** Ensure the exported thumbnail/poster frame shows the title fully settled, never empty or mid-mask.

---

## 5. Contrast Treatment Over Footage

Verify contrast against the **brightest and busiest frame** behind the text (projector slides, white shirts, stage spotlights): **≥ 4.5:1** for role lines, kickers, and captions; **≥ 3:1** minimum for large display titles (aim **≥ 4.5:1** for outdoor mobile viewing).

| Component | Standardized Treatment (Identical in 16:9 & 9:16) |
|---|---|
| **Opening / Section Title Card** | **Full-frame solid brand-neutral card** (e.g., `#0F1218` backdrop, `#FFFFFF` headline, `#B8C2D1` kicker) — zero footage competition. If overlaid on live video, use a **directional gradient scrim** (`1.8×` text-block height, verifying ≥ 4.5:1 at its weakest edge) or an `85%` dark plate. |
| **Speaker Lower Third** | **Semi-opaque dark neutral plate** (`#0F1218` at `85%` opacity), padding `0.30em` vertical × `0.55em` horizontal, subtle corner radius (`6–8 px`), optional `4 px` brand accent bar on the left edge. Name in `#FFFFFF`; Role/Org in `#D8DEE9` (≥ 4.5:1). |
| **Captions** | **Semi-opaque dark pill/box** (`#0F1218` at `80%` opacity), `#FFFFFF` weight-`600` text, padding `0.22em` vertical × `0.45em` horizontal. Never use bare light text or drop shadow alone. |

---

## 6. Simultaneous-Text Rules

- **One focal text zone at a time** (plus calm bottom captions when speech is active). Never display a title card, lower third, corner stat/slide callout, and captions simultaneously.
- **Clip sequencing:**
  1. **Title card (`0.0–3.3 s`):** Appears alone (no lower third). If speech starts immediately in a 9:16 Short, keep the title in the upper-middle band and captions in the bottom-safe lane—never duplicate the verbatim spoken sentence as a giant center title.
  2. **Speaker lower third (starts ≥ `0.5 s` after title exits):** Enters once the speaker is on screen in its reserved non-overlapping band (stacked ≥ `40 px` above the caption lane, or upper-left in 9:16). Never bump or shift captions mid-sentence to make room for a lower third.
  3. **Mid-clip emphasis callouts:** Only for sparse `1–4` word concepts or key numbers on genuine topic turns, with empty visual beats between them—never during a lower third.
- **Slide-heavy talks:** If an engineering slide already fills the frame with code or diagrams, pause non-essential overlays and keep only calm captions in the bottom lane.

---

## 7. Editor Sign-Off Checklist (Run Once Per Template)

1. **Chrome overlay check:** Toggle 16:9 (scrub bar) and 9:16 (top header, right rail, bottom handle/caption) guide rectangles—zero overlap on any role.
2. **Brightest-frame contrast check:** Scrub to the brightest slide/shirt frame behind the lower third and captions; verify ≥ 4.5:1 holds.
3. **Muted phone check:** Watch the 9:16 export muted at ~`360–390 pt` width; confirm the hook, speaker identity, and key point read cleanly without audio.
4. **Read-aloud & glyph check:** Read each title and lower third aloud once *after* it finishes animating (comfortably finishing before exit), and inspect worst-case glyphs (`gyjpqÉ`) for mask clipping or orphaned words.
