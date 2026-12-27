### 1. Core Architecture: One Template, Zero Redesign

To prevent editors from redesigning layouts per aspect ratio, standardize on a **1080px short-edge pixel grid** (`1920×1080` for 16:9; `1080×1920` for 9:16) and lock **identical font sizes and container max-widths** across both formats.

* **Why this works:** A fixed `840px` max content column is `43.8%` of a 16:9 frame (comfortable editorial measure) and `77.8%` of a 9:16 frame—leaving `72px` on the left and `168px` on the right (`72 + 840 + 168 = 1080px`), which completely clears TikTok/Reels/Shorts right-hand icon rails.
* **Result:** Text wraps at the exact same word in both 16:9 and 9:16. Editors type copy **once** and flip a single `Aspect` toggle (`16:9` / `9:16`) that only swaps anchor coordinates and title-card pacing.
* **Workflow rule:** Keep graphics on an independent track (responsive Premiere MOGRT, DaVinci Fusion macro, or Apple Motion template) rather than baking them into the 16:9 master before cropping.

---

### 2. Sizing & Typography Scale

Use a single geometric or neo-grotesque sans-serif (e.g., Inter, IBM Plex Sans, or Space Grotesk) paired with a monospace or uppercase semi-bold for metadata tags. All sizes below are identical in `1920×1080` and `1080×1920` (scale `2×` for 4K).

| Component | Element | Font Size | Weight / Tracking | Line Height | Max Width | Padding / Geometry |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Title Card** | Eyebrow / Series Tag | `28px` | SemiBold, ALL CAPS, `+8%` | `1.15` | `840px` | Card padding: `36px 40px` |
| | Talk / Clip Title | `68px` | Bold, `-1.5%` | `1.12` | `840px` | Gap eyebrow→title: `12px` |
| | Speaker / Context Sub | `34px` | Medium, `0%` | `1.25` | `840px` | Gap title→sub: `20px` |
| **Lower-Third** | Speaker Name | `46px` | Bold, `-1%` | `1.15` | `720px` | Box padding: `18px 28px 18px 24px` |
| | Role & Team / Company | `32px` | Regular/Medium, `0%` | `1.25` | `720px` | Gap name→role: `6px` |
| | Left Accent Bar | `4px` wide | Full container height | — | — | `12px` radius on card; `8px` on L3 |
| **Captions** *(ref)* | Burned-in Subtitles | `44px` | SemiBold, `0%` | `1.20` | `840px` (9:16) / `1200px` (16:9) | Reserved lane (see §3 & §7) |

* **Mobile legibility check:** On a 390pt-wide phone displaying 1080px width (`2.77×` scale), `32px` role text renders at `~11.5pt` and `46px` name text at `~16.6pt`—comfortable without needing separate mobile font sizes.

---

### 3. Placement Zones & Safe Grids

#### Platform Dead Zones (9:16 Shorts: `1080×1920`)
* **Top dead zone:** `Y = 0–280px` (top 14.5% — status bar, navigation tabs, search).
* **Bottom dead zone:** `Y = 1440–1920px` (bottom 25% — handle, description, audio ticker, scrubber).
* **Right dead zone:** `X = 912–1080px` (rightmost `168px` / 15.6% — avatar, like, comment, bookmark, share rail).
* **Left margin:** `X = 0–72px` (`72px` / 6.7%).
* **Usable 9:16 Safe Column:** `X = 72..912px` (`840px` wide), `Y = 280..1440px` (`1160px` tall).

#### Anchor Coordinates by Aspect Ratio

| Element | 16:9 (`1920×1080`) Anchor | 9:16 (`1080×1920`) Anchor | Alignment |
| :--- | :--- | :--- | :--- |
| **Title Card (Full / Hook)** | Centered horizontally (`X = 540..1380px`), centered vertically (`Y = 540px` mid) | `X = 72..912px`, upper-mid (`Y = 540..900px` centered at `Y = 720px`) | Left-aligned text inside `840px` block |
| **Lower-Third (Captions Off)** | Bottom-left: `X = 96px`, bottom edge `Y = 984px` | Lower-mid lane: `X = 72px`, bottom edge `Y = 1200px` | Left-aligned, hugs content up to `720px` |
| **Lower-Third (Captions On)** | Shifts up: `X = 96px`, bottom edge `Y = 856px` | Same: `X = 72px`, bottom edge `Y = 1200px` *(already above caption lane)* | Left-aligned |
| **Caption Lane *(reserved)*** | Bottom-center: `Y = 880–1016px` | `X = 72..912px`, `Y = 1220–1420px` | Center (16:9) or Left/Center (9:16) |

```text
16:9 (1920x1080)                                9:16 (1080x1920)
+--------------------------------------+        +--------------------+
|  96px margin                         |        |   TOP UI DEAD ZONE | Y=0..280
|                                      |        |--------------------|
|          [ TITLE CARD 840px ]        |        | 72 |          |168 |
|                                      |        |    | [TITLE   | R  | Y=540..900
|                                      |        |    |  CARD]   | I  |
|                                      |        |    |          | G  |
|  [ LOWER-THIRD 720px ] (shifts up    |        |    | [L3 720] | H  | Y=1060..1200
|                         if captions) |        |    |----------| T  |
|        [ CAPTION LANE ]              |        |    |[CAPTIONS]| UI | Y=1220..1420
+--------------------------------------+        |--------------------|
                                                | BOTTOM UI DEAD ZONE| Y=1440..1920
                                                +--------------------+
```

---

### 4. Line Limits & Copy Rules

| Component | Field | Max Lines | Target / Hard Char Cap | Overflow / Formatting Rule |
| :--- | :--- | :--- | :--- | :--- |
| **Title Card** | Eyebrow | `1` | `20` / `28` chars | Format: `Q3 ENG TALK · INFRA` |
| | Talk / Clip Title | `3` *(ideal: 2)* | `36` / `54` chars | Never auto-shrink below `56px`; rewrite long titles into a short hook for 9:16 |
| | Subtitle / Speaker | `2` *(ideal: 1)* | `40` / `64` chars | `Jane Doe, Staff Systems Engineer` |
| **Lower-Third** | Speaker Name | `1` | `22` / `30` chars | First + Last only (drop middle initials/credentials unless essential) |
| | Role & Team | `1` *(hard max: 2)* | `34` / `48` chars | Use `Role · Team` (e.g., `Principal Engineer · Storage`). Abbreviate `Senior → Sr.`, `Engineering → Eng.` only if line 1 wraps |

* **No widows / awkward wraps:** If a 2-line title leaves a single short word on line 2, force a balanced manual break (`Shift+Enter`).
* **Acronyms & code terms:** Keep technical terms (`gRPC`, `k8s`, `p99`) in their canonical casing—never apply CSS/template `ALL CAPS` to the Title or Role fields (only to the Eyebrow).

---

### 5. Entrance, Hold & Exit Timing

Standardized at **30fps** (double frame counts for 60fps).

| Element | Phase | 16:9 Duration | 9:16 Duration | Motion & Easing |
| :--- | :--- | :--- | :--- | :--- |
| **Title Card** | Entrance | `0.40s` (12f) | `0.20s` (6f) *or instant frame-1* | Slide up `16px` + opacity `0→100%`, `cubic-bezier(0.22, 1, 0.36, 1)` (ease-out). *For 9:16 hook cards, start visible on frame 1 (or 0.20s pop) so feed thumbnails aren't blank.* |
| | Hold | `2.5–4.5s` | `1.8–3.0s` | Formula: `1.5s + 0.25s × words` (16:9); `1.0s + 0.20s × words` (9:16) |
| | Exit | `0.30s` (9f) | `0.25s` (8f) | Opacity `100→0%` + subtle `-8px` drift, `cubic-bezier(0.4, 0, 1, 1)` (ease-in) |
| **Lower-Third** | Entrance | `0.35s` (11f) | `0.35s` (11f) | Accent bar draws vertically (`0.20s`), plate wipes right (`0.25s`), text fades/slides `10px` with `0.08s` stagger (`ease-out`) |
| | Hold | `3.5–5.0s` | `3.0–4.0s` | Formula: `2.0s + 0.25s × words` (min `2.5s`, max `5.0s`) |
| | Exit | `0.25s` (8f) | `0.25s` (8f) | Unified collapse/fade out (no stagger), `ease-in` |

#### Cut-Safety & Cadence Rules
* **Cut buffer:** Wait `0.5s–1.0s` after an incoming cut before triggering a lower-third; complete its exit at least `0.5s` before an outgoing cut or slide takeover.
* **Re-introduction cadence:**
  * *16:9 full talk:* Show on first on-camera appearance; re-show only after `>5 minutes` off-screen or after a Q&A/panelist handoff.
  * *9:16 short:* Show **once** per speaker, immediately after the hook title card exits (or at `0.5s` if there is no hook card).

---

### 6. Contrast & Legibility Treatment

Engineering talks mix dark auditorium lighting with bright white slides, terminals, and architecture diagrams. **Never place bare text or drop-shadow-only text directly over video.**

* **Universal Dark Plate (Lower-Third & Overlay Hook Cards):**
  * **Fill:** `#0B0F17` at `85%` opacity (`rgba(11, 15, 23, 0.85)`).
  * **Optional backdrop blur:** `12px` Gaussian blur behind plate (disable if render performance is a bottleneck—`85%` opacity already passes contrast on pure white `#FFFFFF` slides).
  * **Edge definition:** `1px` inner border `rgba(255, 255, 255, 0.14)` so the plate separates cleanly against dark stage backgrounds too.
  * **Brand accent:** `4px` solid left bar in your primary brand color (e.g., `#3B82F6` or `#10B981`).
* **Full-Screen Title Card (16:9 Intro / Chapter Slate):**
  * Solid dark surface (`#0B0F17` to `#131B2E` subtle radial gradient) when standalone; switches to the **85% dark plate** (or a `0%→80%` directional dark scrim) when used as an overlay hook over footage.
* **Typography Contrast & Compression Safety:**
  * Primary text (Title, Speaker Name): `#F8FAFC` (**>13:1** contrast against plate).
  * Secondary text (Role, Subtitle): `#CBD5E1` (**>9:1** contrast against plate).
  * Eyebrow tag: Desaturated light tint of brand accent (minimum **7:1** contrast).
  * **4:2:0 Chroma rule:** Never set small body/role text (`≤36px`) in saturated red, blue, or neon colors—H.264/H.265 chroma subsampling on YouTube/TikTok/Reels blurs saturated edges. Keep all readable copy neutral off-white/cool-gray.

---

### 7. Simultaneous-Text Rules

**Hard Cap:** Maximum **2 text graphic systems** on screen at any frame (e.g., `Lower-Third + Captions`). Never 3.

| Combination | Allowed? | Rule |
| :--- | :--- | :--- |
| **Title Card + Lower-Third** | **No** | Never overlap. Leave a `≥0.25s` gap between Title Card exit and Lower-Third entrance. If the Title Card already names the speaker, delay the first Lower-Third by `≥10s`. |
| **Title Card + Captions** | **No** | Suppress/hide captions while a Title Card or 9:16 Hook Card is on screen. |
| **Lower-Third + Captions** | **Yes** | Allowed because they occupy non-overlapping lanes. In 16:9, enable the template's `Captions Active` toggle to shift the L3 up to `Y = 856px`. Cap captions at **2 lines max** so they never grow into the L3 lane. |
| **Lower-Third + Code / Slide Deck** | **Avoid** | On 16:9 full-slide or dense code shots, hold the L3 until the camera cuts back to the speaker. On 9:16 split-screen (slide top / speaker bottom), the L3 at `Y = 1060–1200px` sits over the speaker's torso, keeping the slide unobstructed. |
| **Two Lower-Thirds (Panel / Q&A)** | **Sequential** | Default to showing one L3 at a time as each person speaks. Only show two simultaneously in a locked 16:9 two-shot; always stay sequential in 9:16. |
| **Corner Bug / Watermark** | **16:9 only** | Top-right (`X = 1824px`, `Y = 64px`) at `45%` opacity in 16:9. **Omit in 9:16** (platform UI already displays channel handle and avatar). |

---

### 8. Template Implementation Checklist (Editor Controls)

Expose only these 6 controls in your master MOGRT / Fusion / Motion template so editors cannot accidentally break the system:

1. `Aspect Ratio` — Dropdown: `16:9 Widescreen` | `9:16 Vertical` *(moves anchor X/Y + swaps title-card entrance speed)*
2. `Card Mode` *(Title Card only)* — Dropdown: `Full Slate (Opaque)` | `Overlay Hook (85% Plate)`
3. `Captions Active` *(Lower-Third only)* — Checkbox *(shifts 16:9 L3 from `Y=984` to `Y=856`; no-op in 9:16)*
4. `Eyebrow / Title / Subtitle` or `Name / Role` — Text inputs *(auto-clamped to `840px` / `720px` max width)*
5. `Hold Duration` — Slider (`1.8s–5.0s`, with default set to `3.5s`)
6. `Accent Color` — Swatch preset dropdown *(locks team/series colors to pre-approved brand tokens)*
