*Assumptions: adult technical audience, Latin script, 16:9 widescreen (`1920×1080`) for desktop/YouTube and 9:16 vertical (`1080×1920`) for mobile Shorts/Reels, sound may be off on vertical clips, frame-based NLE/motion-template workflow (30/60 fps), with a calm reduced-motion export variant.*

---

## 1. System Architecture: One Role Set, Two Format Maps

Build a single master template (e.g., Premiere MOGRT / Resolve Fusion macro) with **fixed text roles** rather than scaling 16:9 graphics down into 9:16. Editors enter copy once and switch the format preset (`16:9` or `9:16`), which remaps safe bounds, relative type size, and lower-third anchor automatically.

- **Title Card:** Optional Kicker (1 line) + Main Title (1–2 lines)
- **Speaker Lower Third:** Line 1 = Speaker Name + Line 2 = Role / Team
- **Speech Captions (separate track):** Calm 2-line speech layer, coordinated so it never collides with the other two roles

---

## 2. Placement Zones & Safe Margins

Always verify templates with platform chrome guide overlays before sign-off.

| Format | Left Margin | Right Margin | Top Margin | Bottom Margin | Usable Safe Box |
|---|---|---|---|---|---|
| **16:9** (`1920×1080`) | `8%` (`154 px`) | `8%` (`154 px`) | `8%` (`86 px`) | `10%` (`108 px`) — clears player scrub bar | `1612 × 886 px` |
| **9:16** (`1080×1920`) | `8%` (`86 px`) | **`18%` (`194 px`)** — clears right-side action rail | **`16%` (`307 px`)** — clears top header/search chrome | **`28%` (`538 px`)** — clears handle, description, audio ticker, nav | `800 × 1075 px` |

### Role Anchoring per Format

- **Title Card**
  - **16:9:** Centered (or left-aligned on split cards) inside the safe box; cap text block width at `70%` (`1344 px`) to prevent overly wide lines.
  - **9:16:** Centered or left-aligned in the upper-middle safe box (`y: 380–1100 px`, max width `800 px`), positioned clear of the speaker's face when overlaid on footage.
- **Speaker Lower Third**
  - **16:9:** Bottom-left anchored at `x: 154 px`, bottom edge at `10%` (`108 px` from bottom), staying within the bottom `10–20%` band (`max-width: 920 px`). If burned-in captions are active, raise the bottom edge to `22%` (`238 px` from bottom) for `>= 24 px` clearance.
  - **9:16:** Anchor to the **upper-left safe zone** (`x: 86 px`, top edge at `16%` / `307 px`, `max-width: 800 px`) so bottom captions can run continuously without collision or mid-sentence jumping. *(Alternative if no captions are present: bottom-left above the `28%` floor.)*
- **Calm Captions**
  - **16:9:** Prefer a toggleable WebVTT/SRT track. If burned in, bottom-center at `10%` (`108 px` from bottom).
  - **9:16:** Bottom-center inside the safe box, bottom edge at `28%` (`538 px` from bottom), occupying at most ~150 px vertically.

---

## 3. Sizing, Weights & Line Limits

Phone viewing distance requires **~30–40% larger type relative to frame width** in 9:16 and shorter line lengths—cut words rather than shrinking font sizes. Avoid ultra-light/thin weights (`100–300`) over video; compression chews up hairlines.

| Text Role | 16:9 (`1920×1080`) | 9:16 (`1080×1920`) | Weight & Line Height | Line & Character Caps |
|---|---|---|---|---|
| **Title Kicker** *(optional)* | `26 px` | `30 px` | `600`, `lh 1.2` | **1 line max** (`<= 24 chars` in 16:9; `<= 20 chars` in 9:16) |
| **Title Headline** | `80 px` (`72–88 px`) | `70 px` (`64–76 px`) | `700`, `lh 1.2` | **Max 2 lines**, 3–7 words total (`<= 32 chars/line` in 16:9; `<= 24 chars/line` in 9:16) |
| **Lower Third — Name** | `42 px` | `46 px` | `700`, `lh 1.2` | **1 line max** (`<= 35 chars` in 16:9; `<= 24 chars` in 9:16) |
| **Lower Third — Role/Org** | `28 px` | `32 px` | `500`, `lh 1.25` | **1 line max** (`<= 42 chars` in 16:9; `<= 28 chars` in 9:16 — drop org or shorten team instead of wrapping) |
| **Calm Captions** | `38 px` | `46 px` | `500–600`, `lh 1.25` | **Max 2 lines** (`37–42 chars/line` in 16:9; `24–32 chars/line` in 9:16) |

### Wrapping, Numerals & Mask Rules
- **Natural breaks:** Break lines at phrase boundaries (keep articles with nouns, numbers with units, and full names intact). Never leave an orphaned single short word on line 2.
- **Descender clearance:** Pad any reveal mask `>= 0.12em` top and `>= 0.22em` bottom (with `line-height >= 1.2`) and test against `g, j, p, q, y` and accented capitals so masks never shear glyphs.
- **Tabular figures:** Enable `tabular-nums` on any numbers, dates, or version/metric callouts.

---

## 4. Entrance, Hold & Exit Timing

Always compute reading speed on **clean hold only** (`total = enter + clean_hold + exit`). Clean hold begins only after the final line settles and ends before exit starts.

- **Minimum readable hold floor:** `0.83 s` (never flash text under 0.5 s).
- **Consecutive cue gap:** Leave `0.10–0.15 s` of visual breath (or a deliberate cut on beat) between back-to-back graphics.
- **Split granularity:** Use **whole block** (lower thirds) or **line-by-line** with `80 ms` stagger (2-line title cards). Never split by character (protects kerning, ligatures, and non-Latin/shaped names).
- **Motion mechanics:** Animate 1–2 properties only—short vertical masked rise (`0.4em`, ~16–28 px) + opacity `0 → 1` with ease-out. No bounce, spin, heavy blur, scale-from-zero, or tracking sweeps.

| Graphic | Enter | Clean Hold Target | Exit | Typical Total | Worked Example & Hold Math |
|---|---|---|---|---|---|
| **Title Card** | `0.30 s` (`+0.08 s` if 2 lines) | **`10–15 CPS`** / `100–140 WPM` (`+20–40%` margin for 9:16 sound-off or jargon) → **`2.50–3.50 s`** | `0.20 s` | `3.00–4.08 s` | `"Cutting P99 Latency by 40%"` (26 chars, 5 words): `0.30 s` enter + **`2.60 s` hold** + `0.20 s` exit = `3.10 s` (`10.0 CPS`, `115 WPM`) |
| **Speaker Lower Third** | `0.30 s` | **`8–12 CPS` + `0.5–1.0 s` buffer** (unfamiliar names/titles) → **`3.20–4.20 s`** | `0.25 s` | `3.75–4.75 s` | `"Priya Nair / Staff Systems Eng"` (30 chars total): `0.30 s` enter + **`3.45 s` hold** + `0.25 s` exit = `4.00 s` (`8.7 CPS`) |
| **Calm Captions** | `0.00 s` (crisp cut) | **`15–17 CPS`** (ceiling `20 CPS`, max `7.0 s` per cue) | `0.00 s` | Per speech | Synced to speech; break cleanly at clause boundaries |

- **Reduced-motion / calm preset:** Replace slides, staggers, and clip wipes with a clean cut or `0.15 s` opacity fade while keeping identical clean-hold durations and full-contrast plates. No flashing above 3 Hz; no looping shimmer.
- **Poster / `t=0` frame:** Never export thumbnails or `t=0` frames mid-mask or blank; provide a settled-hold frame for thumbnails.

---

## 5. Contrast Treatment

Verify contrast against the **brightest and busiest frame** behind each text block (whiteboards, slides, bright shirts, sunlit windows):
- **Minimum targets:** `>= 4.5:1` for lower-third role lines, kickers, and captions; `>= 3.0:1` minimum for large display titles (aim `>= 4.5:1` for outdoor mobile viewing).
- **No bare white text** over footage, and never rely on drop-shadow alone as the contrast fix.

| Component | Standard Treatment | Spec |
|---|---|---|
| **Title Card (full-frame / chapter)** | **Solid brand backdrop card** | Flat dark neutral or brand surface; zero footage distraction. |
| **Title Card (over opening footage)** | **Localized directional gradient scrim** | Transparent-to-dark gradient spanning `1.5–2×` the text block height; verify `>= 4.5:1` at the *weakest* (top/leading) edge where text sits. |
| **Speaker Lower Third** | **Semi-opaque backing plate** | Dark neutral plate at `85–90%` opacity (e.g., `rgba(15, 23, 42, 0.88)`), `#FFFFFF` name, `#CBD5E1` role (`>= 4.5:1`), padding `0.25–0.35em` vertical × `0.5–0.6em` horizontal, `6–8 px` radius, optional `4 px` brand accent bar on the leading edge. |
| **Burned-in Captions** | **Matching semi-opaque pill/plate** | Same dark neutral at `75–85%` opacity with `#FFFFFF` text so captions stay readable over light slides and demos. |

---

## 6. Simultaneous-Text Rules

1. **One focal graphic at a time:** Never show a Title Card and a Speaker Lower Third on screen together. Finish the Title Card exit, leave at least a `0.15 s` breath (or `0.5–1.0 s` footage beat), then enter the Lower Third.
2. **Lower Third + Captions coexistence:** Captions are the *only* layer permitted concurrently with a lower third or sparse callout. They must occupy non-overlapping bands (`>= 24 px` gap in 16:9; upper-left lower third vs. bottom-safe captions in 9:16) and never shift positions mid-sentence.
3. **No verbatim duplication:** Never mirror the full spoken script as giant bouncing center text on top of bottom captions. Keep speech in the calm caption lane and reserve kinetic titles for sparse 3–6 word hooks or key numbers at genuine topic transitions.
4. **Slide / terminal protection:** When the 16:9 talk cuts to dense code, architecture diagrams, or slides, suppress non-essential overlays and trigger speaker lower thirds only on camera-on-speaker shots.

---

## 7. Quick Editor Sign-Off Checklist

- [ ] Toggle 16:9 and 9:16 platform chrome guide layers: zero overlap on titles, lower thirds, or captions.
- [ ] Watch the 9:16 export **muted** at phone width (~360–390 pt): hook, speaker identity, and key takeaway read comfortably without audio.
- [ ] Scrub to the brightest frame behind each overlay: contrast still meets `>= 4.5:1` (small/lower third) and `>= 3.0:1` (display title).
- [ ] Check `t=0`, mid-enter, and settled hold on worst-case glyphs (`g, j, p, q, y`): no clipped descenders, no orphaned single words, and no blank first frame.
