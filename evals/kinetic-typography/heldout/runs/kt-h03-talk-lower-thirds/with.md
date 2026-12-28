**Assumptions:** Adult technical audience, Latin script, sound-off viewing expected on 9:16, 16:9 base canvas `1920×1080` (desktop/laptop viewing) and 9:16 base canvas `1080×1920` (phone viewing), delivered as shared editor templates (MOGRT / Fusion / After Effects Essential Graphics) with a single set of tokens.

---

### 1. System Architecture: One Hierarchy, Two Safe-Zone Maps

Never scale a 16:9 graphic down into a 9:16 frame. Instead, lock **three shared text roles** (Title Card, Speaker Lower Third, Calm Caption Track) with identical weights, contrast plates, and timing formulas, and switch only the **format preset** (`16:9` vs. `9:16`), which remaps safe-zone anchors, max line widths, and relative font sizes.

---

### 2. Placement Zones & Safe Margins

| Format | Safe Horizontal Margins | Safe Vertical Margins (Chrome Clearance) | Active Text Canvas | Title Card Zone | Speaker Lower-Third Zone | Caption Track Zone |
|---|---|---|---|---|---|---|
| **16:9** (`1920×1080`) | **10% L / 10% R** (`192 px` each) | **10% Top** (`108 px`) / **10% Bottom** (`108 px`, clears player scrub bar) | `1536 × 864 px` | Center or left-aligned inside safe box | Bottom-left (`bottom: 12%` / `130 px`) when captions are toggleable CC; stacked at `bottom: 22%` (`238 px`) if captions are burned in | Toggleable WebVTT/SRT (default) or bottom-center (`bottom: 10%`, `108 px`) |
| **9:16** (`1080×1920`) | **8% L** (`86 px`) / **18% R** (`194 px`, clears like/comment/share rail) | **16% Top** (`308 px`, clears header/search) / **28% Bottom** (`538 px`, clears handle, caption, audio ticker, nav) | `800 × 1074 px` (`x: 86–886`, `y: 308–1382`) | Upper-center / center of active canvas | **Upper-left safe band** (`top: 16–20%`, `y: 308 px`, `x: 86 px`) so it never collides with bottom captions | Calm bottom-safe lane (`bottom: 28%`, `y: 1382 px` baseline, centered in active width) |

> **Template rule:** Ship a toggleable **Chrome Guide Overlay** layer (red translucent rectangles for the 16:9 scrub bar and 9:16 top/right/bottom UI rails) inside the editor template so editors verify zero overlap before export.

---

### 3. Sizing, Typography & Line Limits

Phone viewing distance requires **~25–45% larger relative type** width-for-width in 9:16 than a scaled-down 16:9 export. Shorten lines rather than shrinking font sizes.

| Text Role | 16:9 Size (`1920×1080`) | 9:16 Size (`1080×1920`) | Weight & Line Height | Max Lines | Character / Word Cap |
|---|---|---|---|---:|---|
| **Title Kicker** *(optional)* | `24–28 px` | `28–32 px` | `600` (SemiBold), `1.2` | 1 | `≤ 24 chars` (2–4 words, e.g., `Q4 ENG TALK`) |
| **Title Headline** | `64–76 px` | `60–72 px` | `700` (Bold), `1.18–1.22` | 2 | **3–7 words total** (`≤ 34 chars/line` in 16:9; `≤ 22 chars/line` in 9:16) |
| **Lower Third — Line 1 (Name)** | `36–42 px` | `40–46 px` | `600–700`, `1.2` | 1 | `≤ 28 chars` (never wrap a speaker's name) |
| **Lower Third — Line 2 (Role / Team)** | `24–28 px` | `28–32 px` | `500`, `1.25` | 1 | `≤ 40 chars` in 16:9; `≤ 28 chars` in 9:16 *(drop company/org suffix before wrapping to a 3rd line)* |
| **Captions (Speech Track)** | `34–40 px` | `38–44 px` | `500–600`, `1.25` | 2 | `≤ 40 chars/line` in 16:9; `≤ 28 chars/line` in 9:16 |

**Layout & mask safeguards:**
- **No thin weights:** Never use `100–300` weights over video; compression and motion blur destroy hairlines.
- **Mask clearance:** Pad reveal masks by `+0.12em` top and `+0.22em` bottom (with `line-height ≥ 1.18`) so descenders (`g, j, p, q, y`) and diacritics never clip.
- **Line breaks:** Break at natural phrase boundaries (keep names, numbers + units, and short prepositional phrases together). No orphaned single-word second lines.

---

### 4. Entrance, Hold & Exit Timing

Calculate reading speed strictly on **clean hold** (after the last line/word has settled and before exit begins):

```text
total_cue = enter + clean_hold + exit
CPS = characters_with_spaces / clean_hold_seconds
WPM = (word_count / clean_hold_seconds) × 60
```

- **Minimum readable floor:** `≥ 0.83 s` clean hold for any cue.
- **Cue breath:** Leave `0.10–0.15 s` clear gap (or a deliberate beat cut) between consecutive text cues.
- **Motion mechanics:** Use **one** primary lever plus optional opacity: a masked upward rise (`0.3–0.5em` / `12–20 px`, ease-out) + opacity `0 → 1`. No bounce, spin, blur, tracking sweeps, or character-by-character splits.
- **Reduced-motion / clean-cut toggle:** Include a template switch that disables slide/mask/stagger and uses an immediate full-contrast cut (or `0.15 s` opacity fade) while keeping identical clean-hold durations.

| Element | Enter | Clean Hold Target | Exit | Total Duration | Reading Speed Benchmark |
|---|---|---|---|---|---|
| **Title Card** *(whole block or line-by-line, `80 ms` stagger)* | `0.25–0.35 s` | `2.50–3.50 s` *(add +25% for jargon or muted 9:16)* | `0.20–0.25 s` | `3.00–4.10 s` | `10–14 CPS` / `100–130 WPM` |
| **Speaker Lower Third** *(whole block or Name → Role `80 ms` stagger)* | `0.25–0.35 s` | `3.20–4.20 s` *(never flash a name for 1.5 s)* | `0.20–0.30 s` | `3.65–4.85 s` | `8–12 CPS` + `0.5–1.0 s` proper-noun buffer |
| **Captions** | `0.00 s` (crisp swap) | `0.83–7.00 s` | `0.00 s` | Matches speech | `≤ 17–20 CPS` (`≤ 15–17 CPS` over busy demos) |

#### Worked Timing Example (Reused Across Both Formats)

| Cue | Copy | Chars / Words | Enter | Clean Hold | Exit | Timeline | Clean-Hold Speed |
|---|---|---:|---:|---:|---:|---|---|
| **Title Card** | `Cutting Build Times in Half` | 27 chars / 5 words | `0.30 s` | `2.70 s` | `0.20 s` | `0.00–3.20 s` | `10.0 CPS` / `111 WPM` (Pass) |
| *Gap* | — | — | — | — | — | `3.20–3.35 s` | `0.15 s` breath |
| **Lower Third** | `Priya Nair` / `Staff Infra Eng, Core` | 31 chars / 6 words | `0.30 s` | `3.60 s` | `0.25 s` | `3.35–7.50 s` | `8.6 CPS` / `100 WPM` (Pass) |

---

### 5. Contrast Treatment Over Moving Footage

Verify contrast against the **brightest, busiest frame** behind the graphic (white shirts, sunlit rooms, light-mode code slides): **`≥ 4.5:1`** for lower thirds, kickers, and captions; **`≥ 3.1:1`** minimum for large headlines (target `≥ 4.5:1` for outdoor phone viewing).

- **Full-Frame / Cold-Open Title Cards:** Use a **100% opaque solid backdrop card** (e.g., `#111418` with `#F5F7FA` text, >15:1 contrast) so footage never competes with the opening topic.
- **In-Footage Title Overlays (9:16 hooks), Lower Thirds & Captions:** Use a **semi-opaque backing plate** (`rgba(15, 18, 24, 0.85)`, 80–90% opacity) with `#FFFFFF` primary text and `#D4DAE3` secondary role text (`≥ 4.5:1` even over pure white footage).
  - Plate padding: `0.25–0.35em` vertical, `0.45–0.60em` horizontal; subtle `4–6 px` corner radius.
  - Accent bar (optional on lower third): `3–4 px` vertical left edge inside the plate for brand identity without adding visual clutter.
- **Do not use:** Bare white text over footage, thin strokes, or drop shadows as the sole contrast mechanism.

---

### 6. Simultaneous-Text Rules

1. **One focal text zone at a time** (plus calm speech captions when required). Never show a Title Card, Speaker Lower Third, Slide Callout, and Captions simultaneously.
2. **No verbatim duplication:** Keep speech captions calm in the bottom-safe lane. Never mirror the full spoken script as giant bouncing center text on top of bottom subtitles. Reserve display titles strictly for topic hooks or sparse 1–5 word key takeaways.
3. **Standard clip sequence:**
   - **Beat 1:** Title Card plays and exits completely (`0.10–0.15 s` breath).
   - **Beat 2:** Speaker Lower Third enters on the speaker's first clean on-camera shot (upper-left safe band in 9:16; bottom-left above captions in 16:9).
   - **Beat 3:** Captions stay pinned in their single bottom-safe lane throughout; they never jump positions when a lower third enters or exits.
4. **Dense screen-share / code-slide rule:** When a slide or terminal fills the frame, suppress lower thirds and extra callouts; run only calm captions (or wait until cutting back to the speaker to introduce them).

---

### 7. Editor Pre-Export Checklist

- [ ] **Chrome guides checked:** Toggle 16:9 and 9:16 guide overlays—zero overlap with scrub bars, right-side action rails, headers, or bottom social chrome.
- [ ] **Muted phone check:** Preview 9:16 muted at actual phone width (~360–390 pt); title and speaker identity read comfortably without pausing.
- [ ] **Brightest-frame check:** Scrub to the brightest frame behind every lower third and caption; backing plate holds `≥ 4.5:1`.
- [ ] **Descender check:** Test with `gyjpq` in both lines—zero clipping at mask edges.
- [ ] **Poster frame:** Export a clean still frame showing the Title Card fully settled (never blank `t=0` or mid-reveal).
